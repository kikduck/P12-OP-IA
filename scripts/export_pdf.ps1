<#
.SYNOPSIS
    Exporte les livrables Markdown du projet P12 Fashion-Insta en PDF.

.DESCRIPTION
    Pipeline en 2 etapes :
      1. pandoc : Markdown -> HTML standalone avec la feuille de style scripts/print.css
      2. Microsoft Edge (mode headless) : HTML -> PDF

    Genere :
      - 1 PDF par livrable dans livrables/pdf/
      - 1 PDF monolithique (tous les livrables concatenes) -> livrables/pdf/00-dossier-complet.pdf

.NOTES
    Pre-requis :
      - pandoc 3.x sur le PATH
      - Microsoft Edge installe sous "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
      - Execution depuis la racine du repo (P12)

.EXAMPLE
    pwsh ./scripts/export_pdf.ps1
#>

[CmdletBinding()]
param(
    [string]$Edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
)

$ErrorActionPreference = "Stop"

# Verification environnement
if (-not (Get-Command pandoc -ErrorAction SilentlyContinue)) {
    Write-Error "pandoc n'est pas disponible sur le PATH."
    exit 1
}
if (-not (Test-Path $Edge)) {
    Write-Error "Microsoft Edge introuvable a : $Edge"
    exit 1
}

$repoRoot   = Split-Path -Parent $PSScriptRoot
$docsDir    = Join-Path $repoRoot "docs"
$cssPath    = Join-Path $repoRoot "scripts/print.css"
$htmlDir    = Join-Path $repoRoot "livrables/html"
$pdfDir     = Join-Path $repoRoot "livrables/pdf"

New-Item -ItemType Directory -Force -Path $htmlDir, $pdfDir | Out-Null

# Liste ordonnee des livrables a exporter
$livrables = @(
    @{ Md = "01-note-de-cadrage.md";    Title = "Note de cadrage - Fashion-Insta"; }
    @{ Md = "02-parties-prenantes.md";  Title = "Parties prenantes & RACI"; }
    @{ Md = "03-ressources.md";         Title = "Ressources humaines, techniques, financieres"; }
    @{ Md = "04-ethique-rgpd.md";       Title = "Ethique & RGPD - Registre et AIPD"; }
    @{ Md = "05-planning-sprints.md";   Title = "Planning des sprints"; }
    @{ Md = "06-backlog-stories.md";    Title = "Backlog produit - User stories"; }
    @{ Md = "07-analyse-risques.md";    Title = "Analyse des risques"; }
)

function Convert-MdToHtml {
    param([string]$MdPath, [string]$HtmlPath, [string]$Title)

    Write-Host "  pandoc : " -NoNewline
    Write-Host (Split-Path $MdPath -Leaf) -ForegroundColor Cyan

    & pandoc $MdPath `
        --standalone `
        --from gfm+pipe_tables+task_lists+yaml_metadata_block `
        --to html5 `
        --css ../../scripts/print.css `
        --metadata "title=$Title" `
        --metadata "author=Projet P12 - OpenClassrooms IA Engineer" `
        --metadata "date=$(Get-Date -Format 'yyyy-MM-dd')" `
        --metadata "lang=fr" `
        --toc `
        --toc-depth=3 `
        --output $HtmlPath
}

function Convert-HtmlToPdf {
    param([string]$HtmlPath, [string]$PdfPath)

    Write-Host "  edge   : " -NoNewline
    Write-Host (Split-Path $PdfPath -Leaf) -ForegroundColor Green

    # Construction de l'URI file:/// avec encodage des espaces (sinon Edge ne charge pas le fichier)
    $encoded = ($HtmlPath -replace '\\', '/') -replace ' ', '%20'
    $uri = "file:///$encoded"

    # User-data-dir unique pour eviter les conflits entre invocations successives d'Edge headless
    $userDataDir = Join-Path $env:TEMP ("edge-p12-" + [guid]::NewGuid().ToString())

    # NB1 : --headless (ancien mode) car --headless=new est buggue sur Edge 148+ pour print-to-pdf
    # NB2 : On construit la commande en string et on la passe a cmd.exe /c pour gerer correctement
    #       les chemins avec espaces (PowerShell 5.1 n'a pas ProcessStartInfo.ArgumentList).
    $cmdLine = '"' + $Edge + '"' `
        + ' --headless' `
        + ' --disable-gpu' `
        + ' --no-sandbox' `
        + ' "--user-data-dir=' + $userDataDir + '"' `
        + ' --no-pdf-header-footer' `
        + ' --print-to-pdf-no-header' `
        + ' "--print-to-pdf=' + $PdfPath + '"' `
        + ' "' + $uri + '"'

    # Edge ecrit son message de succes ("X bytes written...") sur stderr,
    # ce qui declenche un NativeCommandError en PowerShell. On neutralise localement.
    $prevEAP = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        $output = cmd.exe /c $cmdLine 2>&1
        $exitCode = $LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $prevEAP
        Remove-Item -Recurse -Force -Path $userDataDir -ErrorAction SilentlyContinue
    }

    if (-not (Test-Path $PdfPath)) {
        Write-Host "  output Edge:`n$output" -ForegroundColor Red
        throw "Echec generation PDF pour $HtmlPath (exit code: $exitCode)"
    }
}

Write-Host ""
Write-Host "=== Etape 1/2 : Markdown -> HTML ===" -ForegroundColor Yellow
foreach ($livrable in $livrables) {
    $mdPath   = Join-Path $docsDir $livrable.Md
    if (-not (Test-Path $mdPath)) {
        Write-Warning "Fichier introuvable : $mdPath"
        continue
    }
    $htmlPath = Join-Path $htmlDir ($livrable.Md -replace '\.md$', '.html')
    Convert-MdToHtml -MdPath $mdPath -HtmlPath $htmlPath -Title $livrable.Title
}

Write-Host ""
Write-Host "=== Etape 2/2 : HTML -> PDF ===" -ForegroundColor Yellow
foreach ($livrable in $livrables) {
    $htmlPath = Join-Path $htmlDir ($livrable.Md -replace '\.md$', '.html')
    if (-not (Test-Path $htmlPath)) { continue }
    $pdfPath  = Join-Path $pdfDir ($livrable.Md -replace '\.md$', '.pdf')
    Convert-HtmlToPdf -HtmlPath $htmlPath -PdfPath $pdfPath
}

# Generation du PDF monolithique : on concatene tous les MD en un seul gros HTML
Write-Host ""
Write-Host "=== Bonus : dossier complet monolithique ===" -ForegroundColor Yellow

$concatPath = Join-Path $env:TEMP "p12-dossier-complet.md"
$combined = New-Object System.Text.StringBuilder
[void]$combined.AppendLine("---")
[void]$combined.AppendLine("title: Dossier de cadrage complet - Fashion-Insta")
[void]$combined.AppendLine("subtitle: Projet 12 - Parcours OpenClassrooms IA Engineer")
[void]$combined.AppendLine("author: Mission de cadrage projet IA")
[void]$combined.AppendLine("date: $(Get-Date -Format 'yyyy-MM-dd')")
[void]$combined.AppendLine("lang: fr")
[void]$combined.AppendLine("---")
[void]$combined.AppendLine("")

foreach ($livrable in $livrables) {
    $mdPath = Join-Path $docsDir $livrable.Md
    if (-not (Test-Path $mdPath)) { continue }
    [void]$combined.AppendLine("")
    [void]$combined.AppendLine('<div class="page-break"></div>')
    [void]$combined.AppendLine("")
    # Lecture explicite en UTF-8 : sinon Windows PowerShell 5.1 lit en ANSI (Windows-1252)
    # et corrompt les accents des fichiers Markdown encodes en UTF-8.
    [void]$combined.AppendLine((Get-Content -Raw -Encoding UTF8 -Path $mdPath))
    [void]$combined.AppendLine("")
}

# Ecriture en UTF-8 SANS BOM : un BOM en tete empeche pandoc de detecter le bloc YAML
# initial et peut perturber l'encodage. Set-Content -Encoding UTF8 (PS 5.1) ajoute un BOM.
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($concatPath, $combined.ToString(), $utf8NoBom)

$bigHtml = Join-Path $htmlDir "00-dossier-complet.html"
$bigPdf  = Join-Path $pdfDir  "00-dossier-complet.pdf"

Write-Host "  pandoc : 00-dossier-complet.md" -ForegroundColor Cyan
& pandoc $concatPath `
    --standalone `
    --from gfm+pipe_tables+task_lists+yaml_metadata_block+raw_html `
    --to html5 `
    --css ../../scripts/print.css `
    --toc `
    --toc-depth=2 `
    --output $bigHtml

Convert-HtmlToPdf -HtmlPath $bigHtml -PdfPath $bigPdf

Remove-Item $concatPath -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "=== Resume ===" -ForegroundColor Magenta
Get-ChildItem $pdfDir -Filter *.pdf | Sort-Object Name | Format-Table Name, @{N="Taille (Ko)"; E={[math]::Round($_.Length / 1KB, 1)}}, LastWriteTime
Write-Host ""
Write-Host "PDF disponibles dans : livrables/pdf/" -ForegroundColor Green
Write-Host "HTML intermediaires : livrables/html/ (utiles pour relecture/modification rapide avant re-export)" -ForegroundColor Gray
