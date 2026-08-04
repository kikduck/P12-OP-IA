"""Génération du backlog Excel Fashion-Insta (POC) — source unique de vérité.

Le backlog est volontairement **global** : il est organisé par **use case**
(UC1 à UC8) avec un nombre réduit de user stories adapté à un POC.

Les 6 colonnes du template fourni sont reprises à l'identique
(Titre / En tant que / Je veux / Afin de / Pondération / Données nécessaires)
et complétées par 3 colonnes utiles au pilotage :
MoSCoW, Sprint cible, Critères d'acceptation.

Source de vérité narrative : docs/06-backlog-stories.md
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


@dataclass
class Story:
    id: str
    uc: str
    titre: str
    en_tant_que: str
    je_veux: str
    afin_de: str
    moscow: str
    ponderation: int
    sprint: str
    donnees: str
    criteres: str
    dependances: str


USE_CASES = {
    "UC1": "Compte & connexion",
    "UC2": "Profil & préférences",
    "UC3": "Garde-robe + recommandation + essayage 2D",
    "UC4": "Recommandation par préférences",
    "UC5": "Gestion des données personnelles (RGPD)",
    "UC6": "Avis / feedback",
    "UC7": "Tunnel d'achat + paiement",
    "UC8": "Back-office & administration",
}

STORIES: list[Story] = [
    # UC1 — Compte & connexion
    Story("US-01", "UC1", "Création de compte", "Visiteuse",
          "créer un compte avec mon email et un mot de passe",
          "accéder aux fonctionnalités personnalisées",
          "M", 5, "S1",
          "email, mot de passe haché, consentement RGPD",
          "Email unique ; mot de passe robuste ; case RGPD non pré-cochée ; email de confirmation.",
          "—"),
    Story("US-02", "UC1", "Connexion & récupération du mot de passe", "Utilisatrice inscrite",
          "me connecter et réinitialiser mon mot de passe si besoin",
          "accéder à mon espace en sécurité",
          "M", 3, "S1",
          "email, mot de passe, token de réinitialisation",
          "Connexion par token (JWT) ; blocage après plusieurs échecs ; lien de réinitialisation à durée limitée.",
          "US-01"),
    # UC2 — Profil & préférences
    Story("US-03", "UC2", "Styles & marques préférés", "Utilisatrice",
          "renseigner mes styles et marques favorites",
          "obtenir des recommandations alignées avec mes goûts",
          "M", 5, "S1",
          "référentiel styles/marques, sélection utilisatrice",
          "Sélection multiple visuelle ; modifiable à tout moment ; alimente le moteur de recommandation.",
          "US-01"),
    Story("US-04", "UC2", "Sources d'inspiration & tendances", "Utilisatrice",
          "référencer des blogs/influenceurs et voir les tendances",
          "découvrir des nouveautés au-delà de mes habitudes",
          "S", 3, "S6",
          "annuaire d'influenceurs partenaires, flux tendances curated",
          "Annuaire interne ; tendances éditoriales (pas de profilage tiers) ; refresh régulier.",
          "US-03"),
    # UC3 — Garde-robe + reco + essayage 2D (cœur IA)
    Story("US-05", "UC3", "Constituer ma garde-robe (photos)", "Utilisatrice",
          "photographier mes vêtements et constituer ma collection",
          "préparer des recommandations basées sur ce que je possède",
          "M", 8, "S2",
          "accès caméra/galerie, images chiffrées (Blob Storage UE)",
          "Permission expliquée ; compression ; chiffrement at-rest en région UE ; info 'photos hébergées en UE'.",
          "US-01"),
    Story("US-06", "UC3", "Détection & catégorisation automatique du vêtement (IA)", "Utilisatrice",
          "que l'app isole et catégorise automatiquement mon vêtement",
          "enregistrer une garde-robe propre sans saisie manuelle",
          "M", 13, "S2",
          "image source, Azure AI Vision / modèle de segmentation",
          "Détection fiable en conditions normales ; catégorie modifiable ; fallback manuel ; inférence en région UE.",
          "US-05"),
    Story("US-07", "UC3", "Recommandation à partir de ma garde-robe", "Utilisatrice",
          "que l'IA propose des vêtements complémentaires du catalogue",
          "composer une tenue avec ce que j'aime déjà",
          "M", 13, "S3",
          "embeddings garde-robe + catalogue, modèle de matching",
          "≥5 propositions pertinentes ; filtre stock/taille ; le vêtement à l'origine de la suggestion est indiqué.",
          "US-06"),
    Story("US-08", "UC3", "Essayage virtuel 2D", "Utilisatrice",
          "voir un vêtement recommandé superposé sur ma photo",
          "juger du rendu avant d'acheter",
          "M", 20, "S4",
          "selfie + image produit + masque de segmentation (Azure ML)",
          "Compositing 2D ; rendu en quelques secondes ; inférence en région UE ; fallback affichage côte à côte.",
          "US-06, US-07"),
    Story("US-09", "UC3", "Changer la couleur / la variante du vêtement", "Utilisatrice",
          "changer la couleur ou la variante du vêtement essayé",
          "tester des options disponibles en stock",
          "S", 8, "S4",
          "déclinaisons couleur/variante du produit",
          "Sélecteur de couleurs du catalogue ; variantes en stock uniquement ; aperçu rapide.",
          "US-08"),
    # UC4 — Reco par préférences
    Story("US-10", "UC4", "Recommandation par préférences & tendances", "Utilisatrice",
          "recevoir des recommandations basées sur mes styles, marques et tendances",
          "découvrir des nouveautés sans avoir photographié ma garde-robe",
          "M", 8, "S3",
          "profil styles/marques, catalogue tagué, flux tendances",
          "Recommandations variées ; precision@5 ≥ 0,60 ; section 'mes marques' ; tendances curated.",
          "US-03"),
    # UC5 — RGPD socle
    Story("US-11", "UC5", "Consentement & durée de conservation", "Visiteuse / utilisatrice",
          "donner un consentement éclairé et choisir la durée de conservation de mes photos",
          "garder la maîtrise de mes données dès le départ",
          "M", 8, "S1",
          "finalités, traçabilité du consentement, préférence de conservation",
          "Cases non pré-cochées ; consentement par finalité ; durée paramétrable (défaut 90j) ; politique de confidentialité claire.",
          "US-01"),
    Story("US-12", "UC5", "Accès, modification & suppression de mes données", "Utilisatrice",
          "consulter, modifier et supprimer mes données personnelles",
          "exercer mes droits RGPD (accès, rectification, effacement, portabilité)",
          "M", 13, "S5",
          "ensemble des données utilisatrice + données dérivées (embeddings)",
          "Export lisible ; modification/suppression de photos ; effacement complet du compte ; suppression des données dérivées.",
          "US-05, US-11"),
    Story("US-13", "UC5", "Purge automatique en cas d'inactivité", "Utilisatrice inactive",
          "que mes données soient purgées après une longue inactivité",
          "ne pas conserver mes données indéfiniment",
          "M", 5, "S5",
          "date de dernière activité, tâche de purge planifiée",
          "Seuil d'inactivité défini ; e-mails d'alerte avant purge ; réactivation possible avant échéance.",
          "US-01"),
    # UC6 — Avis (option)
    Story("US-14", "UC6", "Avis sur une recommandation (like / note)", "Utilisatrice",
          "liker/disliker ou noter une recommandation",
          "affiner les futures suggestions",
          "S", 3, "S5",
          "feedback horodaté",
          "Geste simple ; feedback immédiat ; utilisé pour améliorer le modèle.",
          "US-07"),
    # UC7 — Tunnel d'achat (option)
    Story("US-15", "UC7", "Panier, commande & paiement", "Utilisatrice",
          "ajouter au panier, choisir la livraison et payer",
          "finaliser mon achat dans l'application",
          "S", 13, "S6",
          "panier, adresse, mode de livraison, PSP certifié PCI-DSS",
          "Panier persistant ; choix de livraison ; paiement via PSP (pas de stockage CB) ; confirmation & suivi.",
          "US-07 ou US-10"),
    # UC8 — Back-office (option)
    Story("US-16", "UC8", "Back-office admin (KPI + demandes RGPD)", "Administrateur / DPO",
          "administrer la plateforme, suivre les KPI et traiter les demandes RGPD",
          "piloter le POC et respecter les obligations légales",
          "C", 8, "S6",
          "comptes admin (MFA), métriques anonymisées, demandes RGPD",
          "Accès sécurisé MFA + RBAC ; tableau de bord KPI anonymisé ; suivi des demandes RGPD avec délais.",
          "US-01, US-12"),
]


def build_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    sheet = wb.create_sheet("Backlog")
    headers = [
        "Titre", "En tant que", "Je veux...", "...afin de...",
        "Pondération", "Données nécessaires",
        "MoSCoW", "Sprint cible", "Critères d'acceptation",
    ]
    sheet.append(headers)

    header_fill = PatternFill("solid", fgColor="2C3E50")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)
    thin = Side(border_style="thin", color="999999")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col_idx, _ in enumerate(headers, start=1):
        cell = sheet.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center
        cell.border = border

    moscow_colors = {"M": "E74C3C", "S": "F39C12", "C": "3498DB", "W": "95A5A6"}

    for story in STORIES:
        row = [
            story.titre, story.en_tant_que, story.je_veux, story.afin_de,
            story.ponderation, story.donnees,
            story.moscow, story.sprint, story.criteres,
        ]
        sheet.append(row)
        r = sheet.max_row
        for col_idx in range(1, len(headers) + 1):
            sheet.cell(row=r, column=col_idx).alignment = wrap
            sheet.cell(row=r, column=col_idx).border = border
        sheet.cell(row=r, column=5).alignment = center
        moscow_cell = sheet.cell(row=r, column=7)
        moscow_cell.fill = PatternFill("solid", fgColor=moscow_colors.get(story.moscow, "FFFFFF"))
        moscow_cell.font = Font(bold=True, color="FFFFFF")
        moscow_cell.alignment = center
        sheet.cell(row=r, column=8).alignment = center

    widths = [30, 22, 38, 32, 11, 32, 9, 12, 55]
    for i, w in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(i)].width = w

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    # --- Onglet 2 : Synthèse use cases
    summary = wb.create_sheet("Synthèse use cases")
    sum_headers = ["Use case", "Domaine", "# Stories", "Points",
                   "Must", "Should", "Could"]
    summary.append(sum_headers)
    for col_idx in range(1, len(sum_headers) + 1):
        cell = summary.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center
        cell.border = border

    for uc_id, uc_name in USE_CASES.items():
        uc_stories = [s for s in STORIES if s.uc == uc_id]
        total = sum(s.ponderation for s in uc_stories)
        m = sum(1 for s in uc_stories if s.moscow == "M")
        s_count = sum(1 for s in uc_stories if s.moscow == "S")
        c_count = sum(1 for s in uc_stories if s.moscow == "C")
        summary.append([uc_id, uc_name, len(uc_stories), total, m, s_count, c_count])

    total_row = [
        "TOTAL", "", len(STORIES), sum(s.ponderation for s in STORIES),
        sum(1 for s in STORIES if s.moscow == "M"),
        sum(1 for s in STORIES if s.moscow == "S"),
        sum(1 for s in STORIES if s.moscow == "C"),
    ]
    summary.append(total_row)
    last = summary.max_row
    for col_idx in range(1, len(sum_headers) + 1):
        c = summary.cell(row=last, column=col_idx)
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="ECF0F1")

    for col_idx in range(1, len(sum_headers) + 1):
        for r in range(1, summary.max_row + 1):
            summary.cell(row=r, column=col_idx).border = border
            summary.cell(row=r, column=col_idx).alignment = (
                Alignment(horizontal="left", vertical="center", wrap_text=True)
                if col_idx == 2 else center
            )

    sum_widths = [10, 42, 11, 10, 8, 10, 9]
    for i, w in enumerate(sum_widths, start=1):
        summary.column_dimensions[get_column_letter(i)].width = w

    wb.save(output_path)
    print(f"Backlog POC généré : {output_path}")
    print(f"Total stories : {len(STORIES)}")
    print(f"Total points  : {sum(s.ponderation for s in STORIES)}")
    print(f"MUST: {sum(1 for s in STORIES if s.moscow=='M')} | "
          f"Should: {sum(1 for s in STORIES if s.moscow=='S')} | "
          f"Could: {sum(1 for s in STORIES if s.moscow=='C')}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "backlog-fashion-insta.xlsx"
    build_workbook(output)
