"""Génération du registre RGPD Fashion-Insta (inspiré du modèle CNIL).

Version volontairement SIMPLE et compréhensible (projet étudiant / POC) :
on garde la structure du modèle CNIL mais on évite le jargon technique.

5 traitements documentés, dont 2 traitements basés sur l'IA (T2 et T3).

Source narrative : docs/04-ethique-rgpd.md
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


HEADER_FILL = PatternFill("solid", fgColor="2C3E50")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=10)
SECTION_FILL = PatternFill("solid", fgColor="34495E")
SECTION_FONT = Font(bold=True, color="FFFFFF", size=11)
SUB_FILL = PatternFill("solid", fgColor="ECF0F1")
SENSITIVE_FILL = PatternFill("solid", fgColor="FADBD8")
THIN = Side(border_style="thin", color="999999")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)


@dataclass
class Donnee:
    categorie: str
    description: str
    duree_conservation: str
    sensible: bool = False


@dataclass
class Destinataire:
    nom: str
    type: str
    precision: str


@dataclass
class Mesure:
    nom: str
    type: str
    precision: str


@dataclass
class TransfertHorsUE:
    destinataire: str
    pays: str
    garantie: str
    documentation: str


@dataclass
class Traitement:
    ref: str
    nom: str
    date_creation: str
    derniere_maj: str
    finalite_principale: str
    sous_finalites: list[str]
    base_legale: str
    categories_personnes: str
    donnees: list[Donnee]
    destinataires: list[Destinataire]
    mesures_securite: list[Mesure]
    transferts_hors_ue: list[TransfertHorsUE] = field(default_factory=list)
    aipd_requise: bool = False
    aipd_realisee: Optional[str] = None


# Données du responsable de traitement (constantes Fashion-Insta)
RT_NAME = "Fashion-Insta SA"
RT_REPRESENTANT = "La Directrice Générale"
RT_ADDRESS = "[Siège social Fashion-Insta] — France"
DPO_NAME = "[DPO Fashion-Insta]"
DPO_EMAIL = "dpo@fashion-insta.fr"

AZURE = Destinataire(
    "Hébergeur Microsoft Azure (région France)", "Sous-traitant",
    "Données hébergées en Europe, contrat de sous-traitance signé",
)

TRAITEMENTS: list[Traitement] = [
    Traitement(
        ref="T1",
        nom="Gestion des comptes utilisatrices",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Créer et gérer le compte de l'utilisatrice (inscription, connexion, profil).",
        sous_finalites=[
            "Inscription et connexion",
            "Gestion du profil",
            "Exercice des droits RGPD (accès, suppression, etc.)",
        ],
        base_legale="Exécution du contrat (acceptation des conditions d'utilisation à l'inscription).",
        categories_personnes="Utilisatrices de l'application Fashion-Insta.",
        donnees=[
            Donnee("Identité",
                   "Email, prénom, mot de passe (stocké de façon sécurisée)",
                   "Tant que le compte existe, puis suppression"),
            Donnee("Données de connexion",
                   "Adresse IP, journaux de connexion",
                   "12 mois"),
            Donnee("Consentement",
                   "Date et choix de consentement de l'utilisatrice",
                   "Tant que le compte existe (preuve)"),
        ],
        destinataires=[
            Destinataire("Équipe Fashion-Insta", "Interne", "Accès limité aux personnes autorisées"),
            AZURE,
        ],
        mesures_securite=[
            Mesure("Mot de passe sécurisé", "Sécurité", "Mot de passe chiffré, jamais stocké en clair"),
            Mesure("Chiffrement", "Sécurité", "Données chiffrées (stockage et transmission)"),
            Mesure("Accès limité", "Sécurité", "Seules les personnes autorisées y ont accès"),
            Mesure("Hébergement en Europe", "Localisation", "Serveurs Azure en région France"),
        ],
        transferts_hors_ue=[],
        aipd_requise=False,
    ),
    Traitement(
        ref="T2",
        nom="Recommandation par IA à partir des photos",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Recommander des vêtements à partir des photos de la garde-robe, analysées par une intelligence artificielle.",
        sous_finalites=[
            "Analyse automatique des photos de vêtements (IA)",
            "Recommandation de vêtements qui vont ensemble",
            "Amélioration des recommandations grâce aux retours",
        ],
        base_legale="Consentement de l'utilisatrice (case à cocher non pré-cochée, retirable à tout moment).",
        categories_personnes="Utilisatrices ayant accepté la recommandation à partir de leurs photos.",
        donnees=[
            Donnee("Photos (donnée personnelle)",
                   "Photos des vêtements de la garde-robe",
                   "Durée choisie par l'utilisatrice (90 jours par défaut), puis suppression automatique",
                   sensible=True),
            Donnee("Résultats de l'analyse IA",
                   "Informations extraites des photos par l'IA (type de vêtement, couleur…)",
                   "Supprimés en même temps que la photo",
                   sensible=True),
        ],
        destinataires=[
            Destinataire("Équipe IA Fashion-Insta", "Interne", "Accès limité ; photos consultées seulement si nécessaire"),
            AZURE,
        ],
        mesures_securite=[
            Mesure("Photos chiffrées", "Sécurité", "Les photos sont chiffrées sur le stockage"),
            Mesure("Analyse en Europe", "Localisation", "L'IA s'exécute sur Azure en région France"),
            Mesure("Suppression facile", "Droits", "L'utilisatrice peut supprimer ses photos à tout moment"),
            Mesure("Attention aux biais", "Éthique IA", "Vérifier que l'IA ne défavorise personne (morphologies variées)"),
        ],
        transferts_hors_ue=[],
        aipd_requise=True,
        aipd_realisee="Oui — voir docs/04-ethique-rgpd.md §4",
    ),
    Traitement(
        ref="T3",
        nom="Essayage virtuel 2D (IA)",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Afficher un vêtement sur la photo (selfie) de l'utilisatrice pour qu'elle voie le rendu avant d'acheter.",
        sous_finalites=[
            "Réception du selfie",
            "Superposition du vêtement sur la photo (IA)",
            "Enregistrement du rendu sur le téléphone (optionnel)",
        ],
        base_legale="Consentement de l'utilisatrice (case à cocher, retirable à tout moment).",
        categories_personnes="Utilisatrices ayant choisi d'essayer un vêtement virtuellement.",
        donnees=[
            Donnee("Selfie (donnée personnelle)",
                   "Photo de l'utilisatrice (visage et corps)",
                   "90 jours par défaut, puis suppression automatique",
                   sensible=True),
            Donnee("Image d'essayage",
                   "Image du vêtement superposé sur le selfie",
                   "Enregistrée sur le téléphone de l'utilisatrice, pas conservée sur le serveur"),
        ],
        destinataires=[
            Destinataire("Équipe IA Fashion-Insta", "Interne", "Accès limité"),
            AZURE,
        ],
        mesures_securite=[
            Mesure("Selfie chiffré", "Sécurité", "Le selfie est chiffré"),
            Mesure("Traitement en Europe", "Localisation", "Azure région France"),
            Mesure("Pas de conservation serveur", "Minimisation", "Le rendu reste sur le téléphone de l'utilisatrice"),
        ],
        transferts_hors_ue=[],
        aipd_requise=True,
        aipd_realisee="Oui — voir docs/04-ethique-rgpd.md §4",
    ),
    Traitement(
        ref="T4",
        nom="Recommandation à partir des préférences",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Recommander des vêtements à partir des goûts déclarés (styles, marques, tendances).",
        sous_finalites=[
            "Recommandation selon les styles et marques préférés",
            "Recommandation selon les tendances",
        ],
        base_legale="Consentement + exécution du contrat (service de recommandation).",
        categories_personnes="Utilisatrices ayant renseigné leurs préférences.",
        donnees=[
            Donnee("Préférences",
                   "Styles, marques et tailles déclarés",
                   "Tant que le compte existe + 3 ans"),
            Donnee("Interactions",
                   "Likes et clics sur les recommandations",
                   "13 mois"),
        ],
        destinataires=[
            Destinataire("Équipe Fashion-Insta", "Interne", "Accès limité"),
            AZURE,
        ],
        mesures_securite=[
            Mesure("Chiffrement", "Sécurité", "Données chiffrées"),
            Mesure("Accès limité", "Sécurité", "Personnes autorisées uniquement"),
        ],
        transferts_hors_ue=[],
        aipd_requise=False,
    ),
    Traitement(
        ref="T5",
        nom="Achat et paiement (option)",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Permettre de commander et de payer un article dans l'application.",
        sous_finalites=[
            "Gestion du panier et de la commande",
            "Paiement sécurisé via un prestataire",
            "Livraison",
        ],
        base_legale="Exécution du contrat (achat) + obligations légales (comptabilité).",
        categories_personnes="Utilisatrices qui passent commande.",
        donnees=[
            Donnee("Identité et adresse",
                   "Nom, adresse de livraison, email",
                   "10 ans (obligation comptable)"),
            Donnee("Paiement",
                   "Géré par le prestataire de paiement (le numéro de carte n'est pas stocké chez Fashion-Insta)",
                   "10 ans (factures)"),
            Donnee("Commande",
                   "Articles, dates, montant",
                   "10 ans"),
        ],
        destinataires=[
            Destinataire("Service comptabilité / client Fashion-Insta", "Interne", "Accès limité"),
            Destinataire("Prestataire de paiement (ex. Stripe)", "Sous-traitant", "Certifié paiement sécurisé, en Europe"),
            Destinataire("Transporteur", "Sous-traitant", "Adresse de livraison uniquement"),
        ],
        mesures_securite=[
            Mesure("Paiement sécurisé", "Sécurité", "Prestataire certifié, aucune carte stockée chez Fashion-Insta"),
            Mesure("Chiffrement", "Sécurité", "Données chiffrées"),
        ],
        transferts_hors_ue=[],
        aipd_requise=False,
    ),
]


def write_traitement_sheet(wb: Workbook, traitement: Traitement) -> None:
    sheet = wb.create_sheet(f"{traitement.ref} - {traitement.nom[:25]}")

    def write_section_header(row: int, text: str) -> int:
        sheet.cell(row=row, column=1, value=text)
        sheet.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4)
        c = sheet.cell(row=row, column=1)
        c.fill = SECTION_FILL
        c.font = SECTION_FONT
        c.alignment = Alignment(horizontal="left", vertical="center")
        c.border = BORDER
        sheet.row_dimensions[row].height = 22
        return row + 1

    def write_kv(row: int, key: str, value: str, sensible: bool = False) -> int:
        k = sheet.cell(row=row, column=1, value=key)
        k.font = Font(bold=True)
        k.alignment = LEFT_WRAP
        k.fill = SUB_FILL
        k.border = BORDER
        sheet.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
        v = sheet.cell(row=row, column=2, value=value)
        v.alignment = LEFT_WRAP
        v.border = BORDER
        if sensible:
            v.fill = SENSITIVE_FILL
        return row + 1

    r = 1
    # En-tête
    sheet.cell(row=r, column=1, value=f"Fiche de registre RGPD — {traitement.ref} : {traitement.nom}")
    sheet.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    c = sheet.cell(row=r, column=1)
    c.font = Font(bold=True, size=14, color="2C3E50")
    c.alignment = Alignment(horizontal="left", vertical="center")
    sheet.row_dimensions[r].height = 30
    r += 1
    r += 1

    # Identification
    r = write_section_header(r, "1. Identification du traitement")
    r = write_kv(r, "Nom du traitement", traitement.nom)
    r = write_kv(r, "Référence", traitement.ref)
    r = write_kv(r, "Date de création de la fiche", traitement.date_creation)
    r = write_kv(r, "Dernière mise à jour", traitement.derniere_maj)
    r = write_kv(r, "Analyse d'impact (AIPD)", "Oui — réalisée : " + traitement.aipd_realisee if traitement.aipd_requise else "Non nécessaire")
    r += 1

    # Acteurs
    r = write_section_header(r, "2. Qui est responsable ?")
    r = write_kv(r, "Responsable du traitement", RT_NAME)
    r = write_kv(r, "Représentant", RT_REPRESENTANT + " — " + RT_ADDRESS)
    r = write_kv(r, "Délégué à la protection des données (DPO)", f"{DPO_NAME} — {DPO_EMAIL}")
    r += 1

    # Finalités
    r = write_section_header(r, "3. Pourquoi ce traitement ? (finalités)")
    r = write_kv(r, "Objectif principal", traitement.finalite_principale)
    for i, sf in enumerate(traitement.sous_finalites, start=1):
        r = write_kv(r, f"Détail {i}", sf)
    r = write_kv(r, "Sur quelle base légale ?", traitement.base_legale)
    r += 1

    # Personnes concernées
    r = write_section_header(r, "4. Qui est concerné ?")
    r = write_kv(r, "Personnes concernées", traitement.categories_personnes)
    r += 1

    # Données
    r = write_section_header(r, "5. Quelles données et combien de temps ?")
    headers = ["Donnée", "Description", "Durée de conservation", "Sensible ?"]
    for col_idx, h in enumerate(headers, start=1):
        c = sheet.cell(row=r, column=col_idx, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = CENTER
        c.border = BORDER
    sheet.row_dimensions[r].height = 25
    r += 1
    for d in traitement.donnees:
        cells = [
            sheet.cell(row=r, column=1, value=d.categorie),
            sheet.cell(row=r, column=2, value=d.description),
            sheet.cell(row=r, column=3, value=d.duree_conservation),
            sheet.cell(row=r, column=4, value="OUI ⚠" if d.sensible else "Non"),
        ]
        for c in cells:
            c.alignment = LEFT_WRAP
            c.border = BORDER
            if d.sensible:
                c.fill = SENSITIVE_FILL
        cells[3].alignment = CENTER
        if d.sensible:
            cells[3].font = Font(bold=True, color="C0392B")
        r += 1
    r += 1

    # Destinataires
    r = write_section_header(r, "6. Qui a accès aux données ?")
    headers = ["Destinataire", "Type", "Précisions", ""]
    for col_idx, h in enumerate(headers, start=1):
        c = sheet.cell(row=r, column=col_idx, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = CENTER
        c.border = BORDER
    sheet.row_dimensions[r].height = 25
    r += 1
    for d in traitement.destinataires:
        cells = [
            sheet.cell(row=r, column=1, value=d.nom),
            sheet.cell(row=r, column=2, value=d.type),
            sheet.cell(row=r, column=3, value=d.precision),
            sheet.cell(row=r, column=4, value=""),
        ]
        for c in cells:
            c.alignment = LEFT_WRAP
            c.border = BORDER
        r += 1
    r += 1

    # Mesures de sécurité
    r = write_section_header(r, "7. Comment les données sont-elles protégées ?")
    headers = ["Mesure", "Type", "Précisions", ""]
    for col_idx, h in enumerate(headers, start=1):
        c = sheet.cell(row=r, column=col_idx, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = CENTER
        c.border = BORDER
    sheet.row_dimensions[r].height = 25
    r += 1
    for m in traitement.mesures_securite:
        cells = [
            sheet.cell(row=r, column=1, value=m.nom),
            sheet.cell(row=r, column=2, value=m.type),
            sheet.cell(row=r, column=3, value=m.precision),
            sheet.cell(row=r, column=4, value=""),
        ]
        for c in cells:
            c.alignment = LEFT_WRAP
            c.border = BORDER
        r += 1
    r += 1

    # Transferts hors UE
    r = write_section_header(r, "8. Les données sortent-elles d'Europe ?")
    if not traitement.transferts_hors_ue:
        sheet.cell(row=r, column=1, value="NON — toutes les données restent en Europe (Azure région France).")
        sheet.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        c = sheet.cell(row=r, column=1)
        c.fill = PatternFill("solid", fgColor="A9DFBF")
        c.alignment = LEFT_WRAP
        c.border = BORDER
        c.font = Font(bold=True)
        r += 1
    else:
        headers = ["Destinataire", "Pays", "Garantie", "Documentation"]
        for col_idx, h in enumerate(headers, start=1):
            c = sheet.cell(row=r, column=col_idx, value=h)
            c.font = HEADER_FONT
            c.fill = HEADER_FILL
            c.alignment = CENTER
            c.border = BORDER
        r += 1
        for t in traitement.transferts_hors_ue:
            cells = [
                sheet.cell(row=r, column=1, value=t.destinataire),
                sheet.cell(row=r, column=2, value=t.pays),
                sheet.cell(row=r, column=3, value=t.garantie),
                sheet.cell(row=r, column=4, value=t.documentation),
            ]
            for c in cells:
                c.alignment = LEFT_WRAP
                c.border = BORDER
            r += 1

    # Largeurs colonnes
    widths = [30, 40, 35, 20]
    for i, w in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(i)].width = w


def add_registre_sheets(wb: Workbook) -> None:
    """Ajoute les onglets du registre RGPD au classeur fourni."""
    # === Onglet 1 : Présentation ===
    tuto = wb.create_sheet("Présentation")
    tuto["A1"] = "Registre des traitements — Fashion-Insta"
    tuto["A1"].font = Font(bold=True, size=16, color="2C3E50")
    tuto.merge_cells("A1:E1")

    tuto["A3"] = "Ce registre liste, simplement, comment Fashion-Insta utilise les données personnelles."
    tuto["A4"] = "Il suit le modèle simplifié de la CNIL (un tableau par traitement)."
    tuto["A6"] = "Responsable du traitement"
    tuto["A6"].font = Font(bold=True, size=12)
    tuto["A7"] = RT_NAME
    tuto["A8"] = RT_REPRESENTANT
    tuto["A9"] = RT_ADDRESS
    tuto["A11"] = "Délégué à la protection des données (DPO)"
    tuto["A11"].font = Font(bold=True, size=12)
    tuto["A12"] = DPO_NAME
    tuto["A13"] = DPO_EMAIL

    tuto["A15"] = "Comment lire ce registre"
    tuto["A15"].font = Font(bold=True, size=12)
    tuto["A16"] = "- Onglet « Liste des traitements » : vue d'ensemble."
    tuto["A17"] = "- Onglets T1 à T5 : une fiche par traitement (T2 et T3 utilisent l'IA)."

    tuto["A19"] = "Pour en savoir plus"
    tuto["A19"].font = Font(bold=True, size=12)
    tuto["A20"] = "docs/04-ethique-rgpd.md"

    for col_idx, w in enumerate([70, 20, 20, 20, 20], start=1):
        tuto.column_dimensions[get_column_letter(col_idx)].width = w

    # === Onglet 2 : Liste consolidée ===
    consolide = wb.create_sheet("Liste des traitements")
    consolide["A1"] = "Liste des traitements"
    consolide["A1"].font = Font(bold=True, size=16, color="2C3E50")
    consolide.merge_cells("A1:F1")

    consolide.append([])
    headers = ["Réf", "Traitement", "Pourquoi (finalité)",
               "Base légale", "Données sensibles ?", "IA ?"]
    consolide.append(headers)
    for col_idx in range(1, len(headers) + 1):
        c = consolide.cell(row=consolide.max_row, column=col_idx)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = CENTER
        c.border = BORDER
    consolide.row_dimensions[consolide.max_row].height = 30

    ia_refs = {"T2", "T3"}
    for t in TRAITEMENTS:
        has_sensitive = any(d.sensible for d in t.donnees)
        consolide.append([
            t.ref, t.nom, t.finalite_principale,
            t.base_legale.split("(")[0].strip(),
            "OUI ⚠" if has_sensitive else "Non",
            "Oui" if t.ref in ia_refs else "Non",
        ])
        r = consolide.max_row
        for col_idx in range(1, len(headers) + 1):
            c = consolide.cell(row=r, column=col_idx)
            c.alignment = LEFT_WRAP
            c.border = BORDER
        consolide.cell(row=r, column=5).alignment = CENTER
        consolide.cell(row=r, column=6).alignment = CENTER
        if has_sensitive:
            consolide.cell(row=r, column=5).fill = SENSITIVE_FILL
            consolide.cell(row=r, column=5).font = Font(bold=True, color="C0392B")

    widths = [8, 38, 50, 32, 18, 8]
    for i, w in enumerate(widths, start=1):
        consolide.column_dimensions[get_column_letter(i)].width = w

    # === Onglets de chaque traitement ===
    for traitement in TRAITEMENTS:
        write_traitement_sheet(wb, traitement)


def build_registre_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)
    add_registre_sheets(wb)
    wb.save(output_path)
    print(f"Registre RGPD généré : {output_path}")
    print(f"Total traitements : {len(TRAITEMENTS)}")
    print(f"Traitements avec données sensibles : {sum(1 for t in TRAITEMENTS if any(d.sensible for d in t.donnees))}")
    print(f"AIPD requises : {sum(1 for t in TRAITEMENTS if t.aipd_requise)}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "registre-rgpd.xlsx"
    build_registre_workbook(output)
