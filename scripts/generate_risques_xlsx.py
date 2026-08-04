"""Génération de l'analyse des risques Fashion-Insta (POC) au format du template fourni.

Colonnes : Facteurs de risque / Risque / Conséquence / Impact narratif /
Impact 0-3 / Probabilité 0-3 / Criticité / Actions préventives / Actions
correctives, avec coloration de la criticité.

Version POC : ~10 risques essentiels (vs une cartographie exhaustive).
Source de vérité narrative : docs/07-analyse-risques.md
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


@dataclass
class Risk:
    id: str
    famille: str
    facteur: str
    risque: str
    consequence: str
    impact_narratif: str
    impact: int
    probabilite: int
    actions_preventives: str
    actions_correctives: str

    @property
    def criticite(self) -> int:
        return self.impact * self.probabilite

    @property
    def niveau(self) -> str:
        c = self.criticite
        if c == 0:
            return "Nul"
        if c <= 2:
            return "Faible"
        if c <= 4:
            return "Moyen"
        if c <= 6:
            return "Élevé"
        return "Critique"


RISKS: list[Risk] = [
    Risk(
        "R1", "Équipe",
        "Les développeurs mobile travaillent en parallèle sur une autre application urgente",
        "L'équipe mobile n'est pas assez disponible pour tenir le rythme du POC",
        "Glissement du planning, perte de l'avantage 'premier sur le marché'",
        "Délai : POC repoussé",
        3, 2,
        "Engagement de la direction sur des jours dédiés ; backlog priorisé MoSCoW strict ; stories de petite taille.",
        "Renfort prestataire externe ; décalage des fonctionnalités Should/Could ; renégociation des dates au COPIL.",
    ),
    Risk(
        "R2", "Équipe",
        "Le Data Scientist est junior et s'appuie sur un sous-traitant pour les modèles",
        "Le DS junior reste dépendant du sous-traitant, faible autonomie",
        "Maintenance plus coûteuse et capacité d'itération réduite après le POC",
        "Coût × autonomie : dépendance externe sur le cœur IA",
        3, 2,
        "Plan de transfert de compétences (pair-programming, revue de code) ; code détenu par Fashion-Insta ; documentation systématique.",
        "Prolonger le contrat de sous-traitance avec transfert renforcé ; recruter un DS confirmé si besoin.",
    ),
    Risk(
        "R3", "RGPD / Légal",
        "Les photos sont des données personnelles, traitées par l'IA",
        "Fuite ou mauvaise gestion des photos d'utilisatrices",
        "Perte de confiance, sanction CNIL possible, arrêt du produit",
        "Critique pour l'image et le légal",
        3, 2,
        "Chiffrement at-rest/in-transit ; hébergement en région UE (Azure France Central) ; accès restreint + journalisation ; pas de données réelles en test.",
        "Plan de réponse à incident : notification CNIL < 72 h, information des utilisatrices, correctifs.",
    ),
    Risk(
        "R4", "IA / Modèle",
        "La qualité des recommandations dépend du dataset et du fine-tuning",
        "Recommandations peu pertinentes (precision@5 sous l'objectif)",
        "Faible adoption, désengagement des utilisatrices",
        "Business : valeur du POC non démontrée",
        2, 2,
        "Dataset varié ; validation humaine (PO + métier) ; boucle de feedback (likes/dislikes) ; suivi des métriques precision@K.",
        "Ré-entraînement avec données enrichies ; fallback recommandation par marque/style seul.",
    ),
    Risk(
        "R5", "IA / Modèle",
        "L'essayage virtuel 2D (compositing) a un rendu approximatif",
        "Les utilisatrices jugent l'essayage virtuel peu réaliste",
        "Déception sur la fonction phare, perception 'gadget'",
        "Adoption × image",
        2, 2,
        "Communication honnête ('aperçu indicatif') ; UX qui valorise couleur/coupe ; tests utilisateurs pour calibrer la perception.",
        "Désactiver l'essayage sur les produits au rendu médiocre ; accélérer la piste générative après le POC.",
    ),
    Risk(
        "R6", "Adoption",
        "L'app demande de photographier sa garde-robe (effort + intime)",
        "Onboarding jugé intrusif ou trop long → abandon",
        "Peu de garde-robes constituées, valeur IA réduite",
        "Adoption : activation insuffisante",
        2, 2,
        "Onboarding progressif (recos sans photo dès le départ) ; message 'photos hébergées en UE, supprimables' ; UX testée.",
        "Augmenter la part de recommandations par préférences ; incitations à photographier.",
    ),
    Risk(
        "R7", "Budget",
        "Estimation POC réalisée en amont, périmètre susceptible d'évoluer",
        "Dépassement du budget POC (~50 k€ MUST)",
        "Arbitrage nécessaire, options reportées",
        "Coût : enveloppe dépassée",
        2, 2,
        "Suivi du budget par use case ; paiement Azure à l'usage surveillé ; sous-traitance au forfait sur les livrables clés.",
        "Reporter les use cases facultatifs ; renégocier le périmètre au COPIL.",
    ),
    Risk(
        "R8", "Marché",
        "Un concurrent prépare le même type d'application",
        "Le concurrent sort son application avant Fashion-Insta",
        "Perte de l'avantage du premier entrant",
        "Business : adoption et ROI dégradés",
        3, 2,
        "Périmètre MUST resserré ; veille concurrentielle ; différenciation RGPD-by-design difficilement copiable.",
        "Lancer une version réduite ; renforcer la communication sur la confiance / hébergement UE.",
    ),
    Risk(
        "R9", "RGPD / Légal",
        "Obligations RGPD et AI Act à respecter",
        "Non-conformité (registre, droits, transparence IA) au moment de la démo/mise en service",
        "Avertissement, obligation de mise en conformité",
        "Légal × image",
        2, 2,
        "DPO impliqué dès le cadrage ; registre des traitements à jour ; droits implémentés (UC5) ; transparence des recommandations.",
        "Plan de mise en conformité piloté par le DPO ; accompagnement juridique.",
    ),
    Risk(
        "R10", "Cybersécurité",
        "APIs exposées et données sensibles attractives",
        "Vulnérabilité applicative exploitée (accès non autorisé)",
        "Accès ou exfiltration de données",
        "Légal × image : équivalent fuite",
        2, 2,
        "Bonnes pratiques OWASP ; revue de code ; scan des dépendances ; MFA + RBAC sur le back-office.",
        "Correctif d'urgence ; mitigation ; notification CNIL si données touchées.",
    ),
]


CRITICITY_COLORS = {
    "Nul": "FFFFFF",
    "Faible": "A9DFBF",
    "Moyen": "F9E79F",
    "Élevé": "F5B041",
    "Critique": "E74C3C",
}

FAMILY_COLORS = {
    "Équipe": "D5DBDB",
    "Budget": "FDEBD0",
    "IA / Modèle": "E8DAEF",
    "RGPD / Légal": "FADBD8",
    "Cybersécurité": "F2D7D5",
    "Adoption": "D4E6F1",
    "Marché": "FCF3CF",
}


def add_risques_sheets(wb: Workbook) -> None:
    """Ajoute les onglets d'analyse des risques au classeur fourni."""
    # === Onglet 1 : Risques ===
    sheet = wb.create_sheet("Risques")
    headers = [
        "ID", "Famille",
        "Facteurs de risque\n(Étant donné que ...)",
        "Risque\n(Si ... événement redouté)",
        "Conséquence\n(Alors ...)",
        "Impact narratif",
        "Impact\n(0 à 3)",
        "Probabilité\n(0 à 3)",
        "Criticité\n(impact × prob)",
        "Niveau",
        "Actions de prévention",
        "Actions de correction",
    ]
    sheet.append(headers)

    header_fill = PatternFill("solid", fgColor="2C3E50")
    header_font = Font(bold=True, color="FFFFFF", size=10)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)
    thin = Side(border_style="thin", color="999999")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col_idx in range(1, len(headers) + 1):
        c = sheet.cell(row=1, column=col_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = center
        c.border = border
    sheet.row_dimensions[1].height = 50

    for risk in RISKS:
        row = [
            risk.id, risk.famille, risk.facteur, risk.risque, risk.consequence,
            risk.impact_narratif, risk.impact, risk.probabilite,
            risk.criticite, risk.niveau,
            risk.actions_preventives, risk.actions_correctives,
        ]
        sheet.append(row)
        r = sheet.max_row
        for col_idx in range(1, len(headers) + 1):
            sheet.cell(row=r, column=col_idx).alignment = wrap
            sheet.cell(row=r, column=col_idx).border = border
        for centered_col in (1, 2, 7, 8, 9, 10):
            sheet.cell(row=r, column=centered_col).alignment = center
        sheet.cell(row=r, column=2).fill = PatternFill("solid", fgColor=FAMILY_COLORS.get(risk.famille, "FFFFFF"))
        for cc in (9, 10):
            cell = sheet.cell(row=r, column=cc)
            cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[risk.niveau])
            cell.font = Font(bold=True)

    widths = [6, 15, 30, 28, 28, 24, 8, 10, 9, 10, 48, 44]
    for i, w in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(i)].width = w
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    # === Onglet 2 : Matrice Impact × Probabilité ===
    matrix = wb.create_sheet("Matrice I×P")
    matrix["A1"] = "Matrice Impact × Probabilité"
    matrix["A1"].font = Font(bold=True, size=14)
    matrix.merge_cells("A1:E1")
    matrix["A3"] = "Impact ↓ \\ Probabilité →"
    matrix["A3"].font = Font(bold=True)
    matrix["A3"].alignment = center

    for col, prob_label in enumerate(
            ["0 - Très improbable", "1 - Peu probable", "2 - Probable", "3 - Très probable"], start=2):
        c = matrix.cell(row=3, column=col, value=prob_label)
        c.alignment = center
        c.fill = PatternFill("solid", fgColor="2C3E50")
        c.font = Font(bold=True, color="FFFFFF")

    impact_labels = {3: "3 - Critique", 2: "2 - Important", 1: "1 - Faible", 0: "0 - Négligeable"}
    for row_idx, impact in enumerate([3, 2, 1, 0], start=4):
        c = matrix.cell(row=row_idx, column=1, value=impact_labels[impact])
        c.font = Font(bold=True, color="FFFFFF")
        c.alignment = center
        c.fill = PatternFill("solid", fgColor="2C3E50")
        for col_idx, prob in enumerate(range(0, 4), start=2):
            cell = matrix.cell(row=row_idx, column=col_idx)
            crit = impact * prob
            if crit == 0:
                niveau = "Nul"
            elif crit <= 2:
                niveau = "Faible"
            elif crit <= 4:
                niveau = "Moyen"
            elif crit <= 6:
                niveau = "Élevé"
            else:
                niveau = "Critique"
            risks_in_cell = [r.id for r in RISKS if r.impact == impact and r.probabilite == prob]
            label = f"{crit}\n{niveau}"
            if risks_in_cell:
                label += "\n" + ", ".join(risks_in_cell)
            cell.value = label
            cell.alignment = center
            cell.border = border
            cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[niveau])
            cell.font = Font(bold=True, size=10)

    for col in range(1, 6):
        matrix.column_dimensions[get_column_letter(col)].width = 22
    for row in range(4, 8):
        matrix.row_dimensions[row].height = 70
    matrix["A9"] = "Critique = 9 (rouge) | Élevé = 6 (orange) | Moyen = 3-4 (jaune) | Faible = 1-2 (vert) | Nul = 0"
    matrix["A9"].font = Font(italic=True, size=9)
    matrix.merge_cells("A9:E9")

    # === Onglet 3 : Synthèse par famille ===
    summary = wb.create_sheet("Synthèse familles")
    sum_headers = ["Famille", "# Risques", "Criticité moyenne", "Élevé", "Moyen", "Faible"]
    summary.append(sum_headers)
    for col_idx in range(1, len(sum_headers) + 1):
        c = summary.cell(row=1, column=col_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = center
        c.border = border

    families = sorted({r.famille for r in RISKS})
    for fam in families:
        fam_risks = [r for r in RISKS if r.famille == fam]
        moyenne = sum(r.criticite for r in fam_risks) / len(fam_risks)
        eleve = sum(1 for r in fam_risks if r.niveau == "Élevé")
        moyen = sum(1 for r in fam_risks if r.niveau == "Moyen")
        faible = sum(1 for r in fam_risks if r.niveau == "Faible")
        summary.append([fam, len(fam_risks), round(moyenne, 2), eleve, moyen, faible])
        r = summary.max_row
        summary.cell(row=r, column=1).fill = PatternFill("solid", fgColor=FAMILY_COLORS.get(fam, "FFFFFF"))
        for col_idx in range(1, len(sum_headers) + 1):
            summary.cell(row=r, column=col_idx).border = border
            summary.cell(row=r, column=col_idx).alignment = center

    total_row = ["TOTAL", len(RISKS),
                 round(sum(r.criticite for r in RISKS) / len(RISKS), 2),
                 sum(1 for r in RISKS if r.niveau == "Élevé"),
                 sum(1 for r in RISKS if r.niveau == "Moyen"),
                 sum(1 for r in RISKS if r.niveau == "Faible")]
    summary.append(total_row)
    last = summary.max_row
    for col_idx in range(1, len(sum_headers) + 1):
        c = summary.cell(row=last, column=col_idx)
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="ECF0F1")
        c.border = border
        c.alignment = center

    for i, w in enumerate([22, 12, 18, 9, 9, 9], start=1):
        summary.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 4 : Légende ===
    legend = wb.create_sheet("Légende")
    legend["A1"] = "Légende — Analyse des risques Fashion-Insta (POC)"
    legend["A1"].font = Font(bold=True, size=14, color="2C3E50")

    legend["A3"] = "Cotation Impact (0-3)"
    legend["A3"].font = Font(bold=True, size=12)
    for i, (v, name, desc) in enumerate([
        (0, "Négligeable", "Aucun effet notable"),
        (1, "Faible", "Effet limité, absorbable"),
        (2, "Important", "Effet significatif sur coût, délai ou qualité"),
        (3, "Critique", "Effet majeur pouvant remettre en cause le projet"),
    ], start=4):
        legend.cell(row=i, column=1, value=v).font = Font(bold=True)
        legend.cell(row=i, column=1).alignment = center
        legend.cell(row=i, column=2, value=name).font = Font(bold=True)
        legend.cell(row=i, column=3, value=desc)

    legend["A10"] = "Cotation Probabilité (0-3)"
    legend["A10"].font = Font(bold=True, size=12)
    for i, (v, name, desc) in enumerate([
        (0, "Très improbable", "Survenance théorique"),
        (1, "Peu probable", "Possible mais rare"),
        (2, "Probable", "Attendue dans le projet"),
        (3, "Très probable", "Quasi-certaine"),
    ], start=11):
        legend.cell(row=i, column=1, value=v).font = Font(bold=True)
        legend.cell(row=i, column=1).alignment = center
        legend.cell(row=i, column=2, value=name).font = Font(bold=True)
        legend.cell(row=i, column=3, value=desc)

    legend["A17"] = "Niveaux de criticité (Impact × Probabilité)"
    legend["A17"].font = Font(bold=True, size=12)
    for i, (name, val, desc) in enumerate([
        ("Nul", "0", "Pas d'action"),
        ("Faible", "1-2", "Surveillance passive"),
        ("Moyen", "3-4", "Actions préventives standard"),
        ("Élevé", "6", "Plan d'action dédié + suivi"),
        ("Critique", "9", "Plan prioritaire + remontée sponsor"),
    ], start=18):
        cell = legend.cell(row=i, column=1, value=name)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[name])
        cell.alignment = center
        legend.cell(row=i, column=2, value=val).font = Font(bold=True)
        legend.cell(row=i, column=2).alignment = center
        legend.cell(row=i, column=3, value=desc)

    for col_idx, w in enumerate([20, 22, 60], start=1):
        legend.column_dimensions[get_column_letter(col_idx)].width = w


def build_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)
    add_risques_sheets(wb)
    wb.save(output_path)
    print(f"Analyse des risques (POC) générée : {output_path}")
    print(f"Total risques : {len(RISKS)}")
    print(f"Élevé  : {sum(1 for r in RISKS if r.niveau == 'Élevé')}")
    print(f"Moyen  : {sum(1 for r in RISKS if r.niveau == 'Moyen')}")
    print(f"Faible : {sum(1 for r in RISKS if r.niveau == 'Faible')}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "analyse-risques.xlsx"
    build_workbook(output)
