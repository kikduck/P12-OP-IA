"""Génération du fichier Excel budget Fashion-Insta (POC).

Vue de pilotage chiffrée par use case (méthode TJM + Azure), à partir des
données du document docs/03-ressources.md (source narrative).

Onglets produits :
  1. Synthèse budget (MUST / options / maintenance / total an 1)
  2. Détail RH (jours-homme x TJM par use case)
  3. Détail Azure (services, coût mensuel, durée POC)
  4. Rentabilité (panier moyen x taux de conversion -> seuil)
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference, Series
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill("solid", fgColor="2C3E50")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
TOTAL_FILL = PatternFill("solid", fgColor="ECF0F1")
HIGHLIGHT_FILL = PatternFill("solid", fgColor="FCF3CF")
MUST_FILL = PatternFill("solid", fgColor="D5F5E3")
THIN = Side(border_style="thin", color="999999")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_WRAP = Alignment(horizontal="left", vertical="center", wrap_text=True)
RIGHT = Alignment(horizontal="right", vertical="center")

# --- TJM (€ HT / jour) ---
TJM = {
    "PO": 600,
    "DS": 400,          # Data Scientist junior
    "IA": 800,          # Sous-traitant Data Scientist senior
    "DEV": 450,
    "UX": 450,
    "DPO": 600,
}

# --- Use cases : (libellé, priorité, {profil: jours}) ---
USE_CASES = [
    ("UC1 — Compte & connexion", "MUST", {"DEV": 6, "PO": 1}),
    ("UC2 — Profil & préférences", "MUST", {"DEV": 5, "UX": 2}),
    ("UC3 — Garde-robe + recommandation + essayage 2D (cœur IA)", "MUST",
     {"DS": 18, "IA": 12, "DEV": 12, "UX": 4}),
    ("UC4 — Recommandation par préférences / tendances", "MUST", {"DS": 6, "DEV": 4}),
    ("UC5 — Gestion des données personnelles (RGPD socle)", "MUST", {"DEV": 5, "DPO": 2}),
    ("Transverse (gestion projet, archi, intégration, déploiement)", "MUST",
     {"PO": 10, "DEV": 4, "UX": 3}),
    ("UC6 — Avis / feedback", "Should", {"DEV": 4}),
    ("UC7 — Tunnel d'achat + paiement", "Should", {"DEV": 12}),
    ("UC8 — Back-office & RGPD avancée", "Could", {"DEV": 6}),
]

# --- Azure (service, coût mensuel €, mois) ; coût ponctuel via mois=None ---
AZURE_MUST = [
    ("App Service / Container Apps", 90, 3),
    ("PostgreSQL Flexible (B-series)", 60, 3),
    ("Blob Storage (photos chiffrées)", 30, 3),
    ("Azure AI Vision / Custom Vision", 120, 3),
    ("Azure ML — compute GPU essayage 2D (à la demande)", 500, None),
    ("Key Vault + Application Insights", 40, 3),
]
AZURE_OPTIONS_EXTRA = 400  # part Azure additionnelle pour les options

MAINTENANCE_RATE = 0.20

# --- Rentabilité ---
MAU = 10_000
AOV = 70          # panier moyen €
MARGE = 0.40      # marge commerciale nette
CONVERSIONS = [0.020, 0.025, 0.030]

# --- Projection sur 3 ans (le taux de conversion évolue par année) ---
# Hypothèse d'adoption progressive du POC une fois passé à l'échelle.
PROJECTION_CONV = {1: 0.020, 2: 0.025, 3: 0.030}  # taux de conversion par année


def style_header(cell):
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = CENTER
    cell.border = BORDER


def style_cell(cell, alignment=LEFT_WRAP, fill=None, bold=False):
    cell.alignment = alignment
    cell.border = BORDER
    if fill is not None:
        cell.fill = fill
    if bold:
        cell.font = Font(bold=True)


def uc_cost(profils: dict) -> int:
    return sum(TJM[p] * j for p, j in profils.items())


def azure_total(items) -> int:
    total = 0
    for _, mensuel, mois in items:
        total += mensuel * (mois if mois else 1)
    return total


def add_budget_sheets(wb: Workbook) -> None:
    """Ajoute les onglets de dimensionnement (budget + rentabilité) au classeur."""
    rh_must = sum(uc_cost(p) for _, prio, p in USE_CASES if prio == "MUST")
    rh_opt = sum(uc_cost(p) for _, prio, p in USE_CASES if prio != "MUST")
    az_must = azure_total(AZURE_MUST)
    az_opt = AZURE_OPTIONS_EXTRA

    build_must = rh_must + az_must
    build_full = build_must + rh_opt + az_opt
    maint_must = round(build_must * MAINTENANCE_RATE)
    maint_full = round(build_full * MAINTENANCE_RATE)

    # === Onglet 1 : Synthèse ===
    syn = wb.create_sheet("Synthèse budget")
    syn["A1"] = "Synthèse budgétaire — Fashion-Insta (POC)"
    syn["A1"].font = Font(bold=True, size=16, color="2C3E50")
    syn.merge_cells("A1:C1")

    syn.append([])
    syn.append(["Poste", "Détail", "Montant (€)"])
    for col in range(1, 4):
        style_header(syn.cell(row=syn.max_row, column=col))

    rows = [
        ("Ressources humaines — MUST", "use cases UC1-UC5 + transverse", rh_must, MUST_FILL),
        ("Azure — MUST", "POC ~3 mois, région France Central", az_must, MUST_FILL),
        ("BUILD MUST", "", build_must, TOTAL_FILL),
        ("Ressources humaines — options", "UC6, UC7, UC8 (Should/Could)", rh_opt, None),
        ("Azure — options", "part additionnelle", az_opt, None),
        ("BUILD COMPLET (MUST + options)", "", build_full, TOTAL_FILL),
        ("Maintenance MUST (20 %/an)", "provision annuelle", maint_must, None),
        ("Maintenance complète (20 %/an)", "provision annuelle", maint_full, None),
        ("COÛT TOTAL AN 1 — POC MUST", "build MUST + maintenance", build_must + maint_must, HIGHLIGHT_FILL),
        ("COÛT TOTAL AN 1 — POC COMPLET", "build complet + maintenance", build_full + maint_full, HIGHLIGHT_FILL),
    ]
    for poste, detail, montant, fill in rows:
        syn.append([poste, detail, montant])
        r = syn.max_row
        bold = fill in (TOTAL_FILL, HIGHLIGHT_FILL)
        style_cell(syn.cell(row=r, column=1), LEFT_WRAP, fill, bold)
        style_cell(syn.cell(row=r, column=2), LEFT_WRAP, fill)
        style_cell(syn.cell(row=r, column=3), RIGHT, fill, bold)

    for i, w in enumerate([40, 38, 16], start=1):
        syn.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 2 : Détail RH par use case ===
    rh = wb.create_sheet("Détail RH par use case")
    rh["A1"] = "Détail RH — jours-homme × TJM"
    rh["A1"].font = Font(bold=True, size=14, color="2C3E50")
    rh.merge_cells("A1:D1")

    rh.append([])
    rh.append(["TJM (€ HT/jour)", "", "", ""])
    rh.append(["Chef de projet/PO", TJM["PO"], "Data Scientist junior", TJM["DS"]])
    rh.append(["Sous-traitant IA senior", TJM["IA"], "Développeur", TJM["DEV"]])
    rh.append(["UX/UI", TJM["UX"], "DPO (conseil)", TJM["DPO"]])
    rh.append([])

    rh.append(["Use case", "Priorité", "Détail (jours × TJM)", "Coût RH (€)"])
    for col in range(1, 5):
        style_header(rh.cell(row=rh.max_row, column=col))

    for libelle, prio, profils in USE_CASES:
        detail = " ; ".join(f"{p} {j}j" for p, j in profils.items())
        cost = uc_cost(profils)
        rh.append([libelle, prio, detail, cost])
        r = rh.max_row
        fill = MUST_FILL if prio == "MUST" else None
        style_cell(rh.cell(row=r, column=1), LEFT_WRAP, fill)
        style_cell(rh.cell(row=r, column=2), CENTER, fill)
        style_cell(rh.cell(row=r, column=3), LEFT_WRAP, fill)
        style_cell(rh.cell(row=r, column=4), RIGHT, fill)

    rh.append(["TOTAL RH MUST", "", "", rh_must])
    for col in range(1, 5):
        style_cell(rh.cell(row=rh.max_row, column=col),
                   RIGHT if col == 4 else LEFT_WRAP, TOTAL_FILL, True)
    rh.append(["TOTAL RH options", "", "", rh_opt])
    for col in range(1, 5):
        style_cell(rh.cell(row=rh.max_row, column=col),
                   RIGHT if col == 4 else LEFT_WRAP, TOTAL_FILL, True)

    for i, w in enumerate([52, 12, 38, 16], start=1):
        rh.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 3 : Détail Azure ===
    az = wb.create_sheet("Détail Azure")
    az["A1"] = "Détail Azure — région France Central (UE), POC ~3 mois"
    az["A1"].font = Font(bold=True, size=14, color="2C3E50")
    az.merge_cells("A1:D1")

    az.append([])
    az.append(["Service", "Coût mensuel (€)", "Mois", "Total (€)"])
    for col in range(1, 5):
        style_header(az.cell(row=az.max_row, column=col))

    for service, mensuel, mois in AZURE_MUST:
        total = mensuel * (mois if mois else 1)
        az.append([service, mensuel, mois if mois else "ponctuel", total])
        r = az.max_row
        style_cell(az.cell(row=r, column=1), LEFT_WRAP)
        for col in (2, 3, 4):
            style_cell(az.cell(row=r, column=col), RIGHT)

    az.append(["TOTAL Azure MUST", "", "", az_must])
    for col in range(1, 5):
        style_cell(az.cell(row=az.max_row, column=col),
                   RIGHT if col == 4 else LEFT_WRAP, TOTAL_FILL, True)

    for i, w in enumerate([48, 18, 12, 16], start=1):
        az.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 4 : Rentabilité ===
    re = wb.create_sheet("Rentabilité")
    re["A1"] = "Étude de rentabilité — panier moyen × taux de conversion"
    re["A1"].font = Font(bold=True, size=14, color="2C3E50")
    re.merge_cells("A1:E1")

    re.append([])
    re.append(["Hypothèse", "Valeur"])
    for col in (1, 2):
        style_header(re.cell(row=re.max_row, column=col))
    for label, val in [
        ("Utilisateurs actifs mensuels", MAU),
        ("Panier moyen (AOV)", f"{AOV} €"),
        ("Marge commerciale nette", f"{int(MARGE*100)} %"),
        ("Coût total an 1 (POC MUST)", f"{build_must + maint_must} €"),
    ]:
        re.append([label, val])
        style_cell(re.cell(row=re.max_row, column=1), LEFT_WRAP)
        style_cell(re.cell(row=re.max_row, column=2), RIGHT)

    re.append([])
    re.append(["Taux de conversion", "Commandes/mois", "CA add./mois (€)",
               "Marge/mois (€)", "Seuil de rentabilité (mois)"])
    for col in range(1, 6):
        style_header(re.cell(row=re.max_row, column=col))

    cout_an1 = build_must + maint_must
    for conv in CONVERSIONS:
        cmd = round(MAU * conv)
        ca = cmd * AOV
        marge = ca * MARGE
        seuil = round(cout_an1 / marge, 1)
        re.append([f"{conv*100:.1f} %", cmd, ca, round(marge), seuil])
        r = re.max_row
        fill = HIGHLIGHT_FILL if abs(conv - 0.025) < 1e-9 else None
        style_cell(re.cell(row=r, column=1), CENTER, fill, fill is not None)
        for col in (2, 3, 4, 5):
            style_cell(re.cell(row=r, column=col), RIGHT, fill, fill is not None)

    for i, w in enumerate([20, 18, 20, 18, 26], start=1):
        re.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 5 : Projection 3 ans (coûts vs rentabilité) + graphique ===
    pr = wb.create_sheet("Projection 3 ans")
    pr["A1"] = "Projection sur 3 ans — coûts cumulés vs marge cumulée"
    pr["A1"].font = Font(bold=True, size=14, color="2C3E50")
    pr.merge_cells("A1:F1")

    pr.append([])
    pr.append([
        "Le taux de conversion progresse avec l'adoption : "
        f"An 1 {PROJECTION_CONV[1]*100:.1f} % · An 2 {PROJECTION_CONV[2]*100:.1f} % "
        f"· An 3 {PROJECTION_CONV[3]*100:.1f} %."
    ])
    pr.merge_cells(f"A{pr.max_row}:F{pr.max_row}")
    pr.cell(row=pr.max_row, column=1).alignment = LEFT_WRAP

    pr.append([])
    header = ["Année", "Taux de conversion", "Coût de l'année (€)",
              "Coût cumulé (€)", "Marge de l'année (€)", "Marge cumulée (€)"]
    pr.append(header)
    header_row = pr.max_row
    for col in range(1, len(header) + 1):
        style_header(pr.cell(row=header_row, column=col))

    cout_cumule = 0
    marge_cumule = 0
    for annee in (1, 2, 3):
        conv = PROJECTION_CONV[annee]
        # Coût : an 1 = build MUST + maintenance ; années suivantes = maintenance seule.
        cout_annee = (build_must + maint_must) if annee == 1 else maint_must
        marge_annee = round(MAU * conv * AOV * MARGE * 12)
        cout_cumule += cout_annee
        marge_cumule += marge_annee
        pr.append([f"An {annee}", f"{conv*100:.1f} %", cout_annee,
                   cout_cumule, marge_annee, marge_cumule])
        r = pr.max_row
        style_cell(pr.cell(row=r, column=1), CENTER, bold=True)
        style_cell(pr.cell(row=r, column=2), CENTER)
        for col in (3, 4, 5, 6):
            style_cell(pr.cell(row=r, column=col), RIGHT)
    last_row = pr.max_row

    for i, w in enumerate([12, 20, 20, 20, 20, 20], start=1):
        pr.column_dimensions[get_column_letter(i)].width = w

    chart = LineChart()
    chart.title = "Coûts cumulés vs marge cumulée sur 3 ans"
    chart.style = 12
    chart.y_axis.title = "€"
    chart.x_axis.title = "Année"
    chart.height = 9
    chart.width = 18

    cats = Reference(pr, min_col=1, min_row=header_row + 1, max_row=last_row)
    cout_ref = Reference(pr, min_col=4, min_row=header_row, max_row=last_row)
    marge_ref = Reference(pr, min_col=6, min_row=header_row, max_row=last_row)
    chart.add_data(cout_ref, titles_from_data=True)
    chart.add_data(marge_ref, titles_from_data=True)
    chart.set_categories(cats)
    chart.series[0].graphicalProperties.line.solidFill = "C0392B"  # coûts (rouge)
    chart.series[0].graphicalProperties.line.width = 28000
    chart.series[1].graphicalProperties.line.solidFill = "27AE60"  # marge (vert)
    chart.series[1].graphicalProperties.line.width = 28000
    pr.add_chart(chart, f"A{last_row + 3}")

    print(f"  Build MUST    : {build_must} €  (RH {rh_must} + Azure {az_must})")
    print(f"  Build complet : {build_full} €")
    print(f"  Maintenance MUST/an : {maint_must} €")
    print(f"  Coût total an 1 (MUST) : {build_must + maint_must} €")
    print("  + Onglet 'Projection 3 ans' avec graphique coûts vs marge cumulés")


def build_budget_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)
    add_budget_sheets(wb)
    wb.save(output_path)
    print(f"Budget POC généré : {output_path}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "budget-fashion-insta.xlsx"
    build_budget_workbook(output)
