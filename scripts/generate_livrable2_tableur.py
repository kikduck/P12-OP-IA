"""Livrable 2 — Tableur unique Fashion-Insta (POC).

Regroupe en UN seul fichier Excel, conformément aux consignes de rendu, un
onglet (ou groupe d'onglets) pour chacun des éléments demandés :

  1. Dimensionnement : chiffrage détaillé + estimation de la rentabilité
     (+ projection 3 ans avec graphique)      -> generate_budget_xlsx
  2. Registre des traitements CNIL (>= 1 traitement orienté IA)
                                               -> generate_registre_rgpd_xlsx
  3. Identification et évaluation des risques + plan d'action (modèle fourni)
                                               -> generate_risques_xlsx

Le premier onglet est un sommaire qui oriente le lecteur.
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from generate_budget_xlsx import add_budget_sheets
from generate_registre_rgpd_xlsx import add_registre_sheets
from generate_risques_xlsx import add_risques_sheets

TITLE_FONT = Font(bold=True, size=16, color="2C3E50")
SECTION_FONT = Font(bold=True, size=12, color="FFFFFF")
SECTION_FILL = PatternFill("solid", fgColor="2C3E50")
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)


def add_sommaire(wb: Workbook) -> None:
    s = wb.create_sheet("Sommaire")
    s["A1"] = "Livrable 2 — Tableur de pilotage du POC Fashion-Insta"
    s["A1"].font = TITLE_FONT
    s.merge_cells("A1:C1")

    s["A3"] = ("Ce classeur regroupe les trois éléments demandés. "
               "Les onglets sont regroupés par thème ci-dessous.")
    s["A3"].alignment = LEFT
    s.merge_cells("A3:C3")

    rows = [
        ("1. DIMENSIONNEMENT (chiffrage + rentabilité)", True),
        ("Synthèse budget", False),
        ("Détail RH par use case", False),
        ("Détail Azure", False),
        ("Rentabilité", False),
        ("Projection 3 ans (graphique coûts vs marge)", False),
        ("2. REGISTRE DES TRAITEMENTS RGPD (modèle CNIL — T2/T3 = IA)", True),
        ("Présentation", False),
        ("Liste des traitements", False),
        ("T1 à T5 — une fiche par traitement", False),
        ("3. RISQUES (identification, évaluation, plan d'action)", True),
        ("Risques", False),
        ("Matrice I×P", False),
        ("Synthèse familles", False),
        ("Légende", False),
    ]
    r = 5
    for label, is_section in rows:
        c = s.cell(row=r, column=1, value=label)
        if is_section:
            c.font = SECTION_FONT
            c.fill = SECTION_FILL
            s.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        else:
            c.alignment = LEFT
            c.value = "   • " + label
        r += 1

    for i, w in enumerate([60, 20, 20], start=1):
        s.column_dimensions[get_column_letter(i)].width = w


def build_tableur(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)
    add_sommaire(wb)
    add_budget_sheets(wb)
    add_registre_sheets(wb)
    add_risques_sheets(wb)
    wb.save(output_path)
    print(f"Tableur (livrable 2) généré : {output_path}")
    print(f"  Onglets : {len(wb.sheetnames)}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "tableur-fashion-insta.xlsx"
    build_tableur(output)
