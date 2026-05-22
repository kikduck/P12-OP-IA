"""Génération du fichier Excel budget Fashion-Insta (vue de pilotage).

Synthèse chiffrée pour le COPIL/sponsor à partir des données du document
docs/03-ressources.md (source narrative).
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill("solid", fgColor="2C3E50")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
TOTAL_FILL = PatternFill("solid", fgColor="ECF0F1")
HIGHLIGHT_FILL = PatternFill("solid", fgColor="FCF3CF")
THIN = Side(border_style="thin", color="999999")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_WRAP = Alignment(horizontal="left", vertical="center", wrap_text=True)
RIGHT = Alignment(horizontal="right", vertical="center")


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


def build_budget_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    # === Onglet 1 : Synthèse budget ===
    syn = wb.create_sheet("Synthèse budget")
    syn["A1"] = "Synthèse budgétaire — Fashion-Insta Mobile"
    syn["A1"].font = Font(bold=True, size=16, color="2C3E50")
    syn.merge_cells("A1:D1")

    headers = ["Poste", "MVP 6 mois (k€)", "Run 6 mois post-MVP (k€)", "Total annuel (k€)"]
    syn.append([])
    syn.append(headers)
    header_row = syn.max_row
    for col in range(1, len(headers) + 1):
        style_header(syn.cell(row=header_row, column=col))

    items = [
        ("Ressources humaines internes (chargées)", 217, 200, 417),
        ("Sous-traitance IA", 100, 40, 140),
        ("Infrastructure cloud souveraine", 50, 58, 108),
        ("Licences & SaaS", 10, 14, 24),
        ("Sécurité & conformité (audits, pentests, bug bounty)", 32, 15, 47),
        ("Bêta-tests utilisatrices", 5, 3, 8),
        ("Provision aléas (10 %)", 41, 35, 76),
    ]
    for poste, mvp, run, total in items:
        syn.append([poste, mvp, run, total])
        r = syn.max_row
        style_cell(syn.cell(row=r, column=1), alignment=LEFT_WRAP)
        for col in (2, 3, 4):
            style_cell(syn.cell(row=r, column=col), alignment=RIGHT)

    syn.append(["TOTAL Build & Run (hors marketing)",
                sum(i[1] for i in items),
                sum(i[2] for i in items),
                sum(i[3] for i in items)])
    r = syn.max_row
    for col in range(1, 5):
        style_cell(syn.cell(row=r, column=col),
                   alignment=LEFT_WRAP if col == 1 else RIGHT,
                   fill=TOTAL_FILL, bold=True)

    syn.append([])
    syn.append(["Marketing & acquisition (Direction Marketing)", "—", 250, 250])
    r = syn.max_row
    for col in range(1, 5):
        style_cell(syn.cell(row=r, column=col),
                   alignment=LEFT_WRAP if col == 1 else RIGHT,
                   fill=HIGHLIGHT_FILL)

    widths = [55, 18, 25, 20]
    for i, w in enumerate(widths, start=1):
        syn.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 2 : Détail RH ===
    rh = wb.create_sheet("Détail RH")
    rh["A1"] = "Détail des ressources humaines — Budget MVP (6 mois)"
    rh["A1"].font = Font(bold=True, size=14, color="2C3E50")
    rh.merge_cells("A1:F1")

    rh_headers = ["Rôle", "Salaire annuel brut (€)", "Chargé ×1,45 (€)",
                  "ETP MVP", "Durée MVP (an)", "Coût MVP (€)"]
    rh.append([])
    rh.append(rh_headers)
    for col in range(1, len(rh_headers) + 1):
        style_header(rh.cell(row=rh.max_row, column=col))

    rh_items = [
        ("Chef de projet IA", 70000, 101500, 1.0, 0.5),
        ("Data Scientist junior", 45000, 65250, 1.0, 0.5),
        ("Lead Backend", 70000, 101500, 1.0, 0.5),
        ("Dev Backend", 55000, 79750, 1.0, 0.5),
        ("Lead Mobile", 65000, 94250, 0.7, 0.5),
        ("Dev Mobile (équivalent ×2 partagés)", 55000, 79750, 1.3, 0.5),
        ("UX/UI Designer", 50000, 72500, 0.7, 0.5),
        ("DevOps / SRE", 60000, 87000, 0.5, 0.5),
        ("DPO (mutualisé)", 80000, 116000, 0.2, 0.5),
        ("RSSI (mutualisé)", 85000, 123250, 0.1, 0.5),
        ("Juridique (mutualisé)", 65000, 94250, 0.1, 0.5),
    ]
    total_etp = 0.0
    total_cost = 0.0
    for role, salaire, charge, etp, duree in rh_items:
        cost = charge * etp * duree
        total_etp += etp
        total_cost += cost
        rh.append([role, salaire, charge, etp, duree, round(cost)])
        r = rh.max_row
        style_cell(rh.cell(row=r, column=1), alignment=LEFT_WRAP)
        for col in range(2, 7):
            style_cell(rh.cell(row=r, column=col), alignment=RIGHT)

    rh.append(["TOTAL", "", "", round(total_etp, 1), "", round(total_cost)])
    r = rh.max_row
    for col in range(1, 7):
        style_cell(rh.cell(row=r, column=col),
                   alignment=LEFT_WRAP if col == 1 else RIGHT,
                   fill=TOTAL_FILL, bold=True)

    rh.append([])
    rh.append(["Note", "Coût brut chargé avant mutualisation effective", "", "", "", ""])
    rh.append(["Coût réel facturé au projet (après mutualisation DPO/RSSI/Juridique)",
               "", "", "", "", 217000])
    r = rh.max_row
    rh.cell(row=r, column=6).fill = HIGHLIGHT_FILL
    rh.cell(row=r, column=6).font = Font(bold=True)

    rh_widths = [45, 22, 22, 12, 18, 18]
    for i, w in enumerate(rh_widths, start=1):
        rh.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 3 : Détail infra ===
    infra = wb.create_sheet("Détail infrastructure")
    infra["A1"] = "Détail infrastructure cloud souveraine — Budget MVP (6 mois)"
    infra["A1"].font = Font(bold=True, size=14, color="2C3E50")
    infra.merge_cells("A1:D1")

    infra_headers = ["Brique", "Coût mensuel (€)", "Mois", "Total MVP (€)"]
    infra.append([])
    infra.append(infra_headers)
    for col in range(1, len(infra_headers) + 1):
        style_header(infra.cell(row=infra.max_row, column=col))

    infra_items = [
        ("GPU OVH (1× H100 + 1× L40S inférence)", 6500, 6),
        ("Compute CPU Kubernetes (3-5 nodes)", 800, 6),
        ("Stockage objet (photos chiffrées) + PostgreSQL + Redis", 600, 6),
        ("CDN + WAF (Cloudflare EU)", 400, 6),
        ("Monitoring (Grafana + Loki + Sentry)", 250, 6),
        ("Backup Scaleway C14 (off-site)", 150, 6),
    ]
    total_infra = 0
    for brique, mois, n in infra_items:
        cost = mois * n
        total_infra += cost
        infra.append([brique, mois, n, cost])
        r = infra.max_row
        style_cell(infra.cell(row=r, column=1), alignment=LEFT_WRAP)
        for col in (2, 3, 4):
            style_cell(infra.cell(row=r, column=col), alignment=RIGHT)

    infra.append(["TOTAL infrastructure MVP", "", "", total_infra])
    r = infra.max_row
    for col in range(1, 5):
        style_cell(infra.cell(row=r, column=col),
                   alignment=LEFT_WRAP if col == 1 else RIGHT,
                   fill=TOTAL_FILL, bold=True)

    infra_widths = [55, 20, 10, 18]
    for i, w in enumerate(infra_widths, start=1):
        infra.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 4 : Comparaison scénarios ===
    comp = wb.create_sheet("Scénarios cloud")
    comp["A1"] = "Comparaison scénarios cloud — Coût annuel (k€)"
    comp["A1"].font = Font(bold=True, size=14, color="2C3E50")
    comp.merge_cells("A1:D1")

    comp_headers = ["Scénario", "Coût annuel (k€)", "Différenciation RGPD", "Risque Cloud Act"]
    comp.append([])
    comp.append(comp_headers)
    for col in range(1, len(comp_headers) + 1):
        style_header(comp.cell(row=comp.max_row, column=col))

    comp_items = [
        ("CHOIX RETENU : hybride souverain (OVH + APIs EU)", 837, "Forte", "Nul"),
        ("Hyperscaler US (AWS / GCP / Azure)", 610, "Affaiblie", "Présent"),
        ("100 % SaaS US (Big Tech)", 480, "Détruite", "Présent"),
    ]
    for scenario, cost, diff, cloud_act in comp_items:
        comp.append([scenario, cost, diff, cloud_act])
        r = comp.max_row
        if "CHOIX RETENU" in scenario:
            for col in range(1, 5):
                style_cell(comp.cell(row=r, column=col),
                           alignment=LEFT_WRAP if col == 1 else CENTER,
                           fill=HIGHLIGHT_FILL, bold=True)
        else:
            for col in range(1, 5):
                style_cell(comp.cell(row=r, column=col),
                           alignment=LEFT_WRAP if col == 1 else CENTER)

    comp.append([])
    comp.append(["Note : le surcoût de la souveraineté (+25 % vs AWS) est l'investissement explicite dans la différenciation 'Confiance & RGPD-by-design'.", "", "", ""])
    comp.cell(row=comp.max_row, column=1).font = Font(italic=True)
    comp.merge_cells(start_row=comp.max_row, start_column=1,
                     end_row=comp.max_row, end_column=4)

    comp_widths = [50, 18, 22, 18]
    for i, w in enumerate(comp_widths, start=1):
        comp.column_dimensions[get_column_letter(i)].width = w

    wb.save(output_path)
    print(f"Budget généré : {output_path}")
    print(f"Total MVP   : {sum(i[1] for i in items)} k€")
    print(f"Total run   : {sum(i[2] for i in items)} k€")
    print(f"Total annuel : {sum(i[3] for i in items)} k€")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "budget-fashion-insta.xlsx"
    build_budget_workbook(output)
