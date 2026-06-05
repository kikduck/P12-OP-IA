# Exports PDF des livrables P12 Fashion-Insta

Ce dossier contient les **versions PDF** de tous les livrables Markdown du projet, générées
automatiquement par le pipeline `scripts/export_pdf.ps1`.

## Contenu

| Fichier | Description | Compétences |
|---|---|---|
| `00-dossier-complet.pdf` | **Dossier monolithique** regroupant tous les livrables avec TOC global. À remettre au mentor. | toutes |
| `01-note-de-cadrage.pdf` | Note de cadrage POC (contexte, vision, persona, périmètre, objectifs, stratégie Azure UE, gouvernance) | C1, C2 |
| `02-parties-prenantes.pdf` | Parties prenantes (équipe POC) + matrice Influence × Intérêt + RACI simplifié | C1, C2 |
| `03-ressources.pdf` | Plan des ressources : RH au TJM, stack Azure (UE), budget par use case + rentabilité | C3 |
| `04-ethique-rgpd.pdf` | Registre des 5 traitements + 2 AIPD + charte éthique IA + AI Act | C1, C4 |
| `05-planning-sprints.pdf` | Planning POC (S0 + 6 sprints) + Gantt Mermaid + jalons + cérémonies | C5 |
| `06-backlog-stories.pdf` | Backlog narratif (16 user stories sur 8 use cases, 136 pts Fibonacci) | C2 |
| `07-analyse-risques.pdf` | 10 risques + matrice Impact × Probabilité + top 4 + plan de monitoring | C1 |

> Les versions Excel complémentaires (backlog, risques, registre RGPD, budget) sont dans
> le dossier parent `livrables/`.

## Comment ils sont générés

Pipeline `scripts/export_pdf.ps1` :

1. **Pandoc** transforme chaque Markdown en HTML5 standalone + table des matières, en
   appliquant la feuille de style d'impression `scripts/print.css`.
2. **Microsoft Edge** (mode `--headless`) imprime chaque HTML en PDF respectant les marges,
   en-têtes, sauts de page et coloration définis par la CSS.

## Régénérer les PDF

Depuis la racine du repo :

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File ./scripts/export_pdf.ps1
```

Pré-requis :
- **Pandoc 3.x** sur le PATH (vérifier avec `pandoc --version`)
- **Microsoft Edge** installé (présent par défaut sur Windows 10/11)
- Si Edge n'est pas au chemin standard, passer le paramètre `-Edge "chemin\msedge.exe"`

Durée typique : ~15 secondes pour les 7 PDFs + le dossier complet sur une machine récente.

## Sources

Les fichiers HTML intermédiaires sont conservés dans `livrables/html/` pour relecture rapide
sans re-exécution du pipeline.

Les sources Markdown se trouvent dans `docs/`.
