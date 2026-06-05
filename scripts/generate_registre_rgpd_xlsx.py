"""Génération du registre RGPD Fashion-Insta (inspiré du modèle CNIL).

Ce registre suit la structure du modèle CNIL (registre-traitement-simplifie.ods
fourni en ressources) mais est livré en xlsx pour faciliter le versioning et la
génération programmatique.

5 traitements documentés couvrant tout le périmètre fonctionnel du POC.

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
RT_NAME = "Direction Générale Fashion-Insta SA"
RT_REPRESENTANT = "Madame la Directrice Générale"
RT_ADDRESS = "[Siège social Fashion-Insta] — France"
DPO_NAME = "[DPO Fashion-Insta]"
DPO_EMAIL = "dpo@fashion-insta.fr"

TRAITEMENTS: list[Traitement] = [
    Traitement(
        ref="T1",
        nom="Gestion des comptes utilisatrices",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Permettre la création, l'authentification et la gestion du compte utilisatrice de l'application Fashion-Insta",
        sous_finalites=[
            "Authentification (email + mot de passe + biométrie opt-in)",
            "Gestion du profil personnel",
            "Réinitialisation des accès",
            "Gestion des droits RGPD (accès, rectification, effacement, portabilité, opposition)",
            "Détection de fraude et sécurité du compte",
        ],
        base_legale="Exécution du contrat (CGU acceptées à l'inscription) + intérêt légitime pour la sécurité",
        categories_personnes="Utilisatrices de l'application Fashion-Insta Mobile (B2C, France et Europe)",
        donnees=[
            Donnee("État civil, identité, données d'identification",
                   "Email (identifiant), prénom, date de naissance (optionnel), ville (optionnel), photo de profil (optionnel)",
                   "Durée de la relation contractuelle + 3 ans à compter de la dernière activité (purge automatique)",
                   sensible=False),
            Donnee("Données d'identification techniques",
                   "Mot de passe haché (bcrypt), tokens JWT, refresh tokens, clés biométriques (stockées localement uniquement)",
                   "Durée de la relation contractuelle"),
            Donnee("Données de connexion",
                   "Adresse IP (anonymisée après 7 jours), user-agent, logs d'authentification, géolocalisation grossière",
                   "12 mois (logs d'authentification) — obligation L34-1 CPCE adaptée RGPD"),
            Donnee("Données de consentement",
                   "Horodatage du consentement, version des CGU/PdC acceptée, granularité par finalité",
                   "Durée de la relation + 5 ans (preuve)"),
        ],
        destinataires=[
            Destinataire("Service Produit Fashion-Insta", "Service interne", "Habilitation RBAC stricte"),
            Destinataire("Service Sécurité Fashion-Insta", "Service interne", "Pour investigation incidents — log d'accès"),
            Destinataire("Hébergeur Azure (région France Central)", "Sous-traitant", "DPA signé, données hébergées en UE"),
            Destinataire("Service email transactionnel (localisé UE)", "Sous-traitant", "Localisation UE, DPA signé"),
        ],
        mesures_securite=[
            Mesure("Chiffrement at-rest", "Chiffrement", "AES-256 sur BDD + stockage objet"),
            Mesure("Chiffrement in-transit", "Chiffrement", "TLS 1.3 obligatoire"),
            Mesure("Mots de passe hachés", "Authentification", "bcrypt cost ≥12"),
            Mesure("MFA admin", "Authentification", "TOTP ou WebAuthn obligatoire pour les admins"),
            Mesure("Contrôle d'accès RBAC", "Contrôle d'accès", "Least privilege, audit régulier"),
            Mesure("Mesures de traçabilité", "Traçabilité", "Logs d'accès aux comptes + alerting anomalie"),
            Mesure("Sauvegardes", "Sauvegarde", "Stratégie 3-2-1, tests de restauration mensuels"),
            Mesure("Contrôle des sous-traitants", "Gouvernance", "DPA + audit annuel"),
        ],
        transferts_hors_ue=[],
        aipd_requise=False,
    ),
    Traitement(
        ref="T2",
        nom="Recommandation IA basée sur photos de garde-robe (Computer Vision)",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Recommander des vêtements complémentaires à la garde-robe de l'utilisatrice à partir d'analyses par intelligence artificielle de ses photos de vêtements",
        sous_finalites=[
            "Segmentation et classification automatique des vêtements photographiés",
            "Extraction d'embeddings de style (FashionCLIP / DINOv2 fine-tuné)",
            "Calcul de similarité entre garde-robe et catalogue",
            "Génération de recommandations personnalisées",
            "Amélioration continue des modèles (ré-entraînement hebdomadaire avec feedbacks)",
        ],
        base_legale="**Consentement explicite** (RGPD art. 6.1.a + art. 9.2.a) — case non pré-cochée à l'inscription, granularité par finalité, retrait possible à tout moment",
        categories_personnes="Utilisatrices ayant opté pour la fonction de recommandation IA basée sur leurs photos",
        donnees=[
            Donnee("Images (photos personnelles)",
                   "Photos des vêtements de la garde-robe de l'utilisatrice (et de manière indirecte, son environnement personnel)",
                   "**Durée paramétrable par l'utilisatrice (30j / 90j / 1 an / indéfini, défaut 90j)** — purge automatique au seuil. En cas d'inactivité prolongée, purge après 24 mois.",
                   sensible=True),
            Donnee("Embeddings (représentations vectorielles)",
                   "Vecteurs de style extraits via Azure Machine Learning (modèles type FashionCLIP/DINOv2) — non-réversibles vers l'image originale dans une mesure raisonnable",
                   "Idem photos source — supprimés à la suppression de la photo"),
            Donnee("Métadonnées de garde-robe",
                   "Catégorie, sous-catégorie, couleur dominante, ajout date, tags utilisatrice",
                   "Idem photos source"),
            Donnee("Historique des recommandations affichées",
                   "Quel vêtement, quand, quelle source (vêtement de la garde-robe ayant déclenché), quel score",
                   "13 mois (pour analyse drift et reproductibilité audit)"),
        ],
        destinataires=[
            Destinataire("Service IA Fashion-Insta (interne)", "Service interne", "DS junior + développeur — habilitation RBAC, logs d'accès photos uniquement sur justification"),
            Destinataire("Sous-traitant DS (cabinet français)", "Sous-traitant", "DPA + clause de non-recopie + travail uniquement sur l'environnement Azure de Fashion-Insta"),
            Destinataire("Hébergeur Azure (région France Central)", "Sous-traitant", "DPA, données hébergées en UE"),
        ],
        mesures_securite=[
            Mesure("Chiffrement at-rest AES-256", "Chiffrement", "Photos stockées chiffrées dans Azure Blob Storage"),
            Mesure("Chiffrement in-transit TLS 1.3", "Chiffrement", "Aucune photo en clair sur le réseau"),
            Mesure("Inférence en région UE", "Localisation", "Modèles exécutés sur Azure Machine Learning en région France Central (UE)"),
            Mesure("Aucune donnée de production en dev/preprod", "Isolation", "Données synthétiques pour les tests"),
            Mesure("Contrôle d'accès strict avec log", "Contrôle d'accès", "Accès photo brute = action loguée + justifiée pour audit"),
            Mesure("Suppression des embeddings au retrait du consentement", "Effacement", "Job de purge déclenché par opt-out"),
            Mesure("Audit biais dataset", "Éthique IA", "Métriques d'équité par sous-groupe (morphologie, ethnie, âge)"),
            Mesure("Versioning des modèles", "Gouvernance IA", "Model cards documentées, MLflow"),
        ],
        transferts_hors_ue=[],
        aipd_requise=True,
        aipd_realisee="2026-05 — voir docs/04-ethique-rgpd.md §4",
    ),
    Traitement(
        ref="T3",
        nom="Essayage virtuel 2D",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Permettre à l'utilisatrice de visualiser un vêtement recommandé superposé sur sa photo (selfie) avant achat",
        sous_finalites=[
            "Acquisition de la photo selfie utilisatrice (corps entier)",
            "Segmentation du corps (modèle exécuté sur Azure ML, région UE)",
            "Compositing 2D du vêtement sur la silhouette (warping TPS + blending)",
            "Variation couleur du vêtement (color transfer)",
            "Sauvegarde locale optionnelle du rendu (côté appareil utilisateur)",
        ],
        base_legale="**Consentement explicite** (RGPD art. 6.1.a + art. 9.2.a) — case non pré-cochée, finalité distincte des autres traitements, retrait à tout moment",
        categories_personnes="Utilisatrices ayant opté pour l'essayage virtuel et fourni un selfie",
        donnees=[
            Donnee("Images (photos personnelles)",
                   "Selfie en pied de l'utilisatrice (visage + corps) — donnée biométrique au sens large, traitée comme telle",
                   "**Durée paramétrable par l'utilisatrice (30j / 90j / 1 an / indéfini, défaut 90j)** — purge automatique au seuil. Option recommandée : 'conserver une seule photo modèle'.",
                   sensible=True),
            Donnee("Masques de segmentation",
                   "Masques binaires extraits de la photo, identifiant les zones du corps",
                   "Idem photo source — supprimés à la suppression"),
            Donnee("Rendus d'essayage virtuel",
                   "Images composites générées (selfie + vêtement superposé)",
                   "Non stockés serveur par défaut — option 'sauvegarder en local' sur l'appareil uniquement"),
        ],
        destinataires=[
            Destinataire("Service IA Fashion-Insta", "Service interne", "RBAC strict, log d'accès aux selfies"),
            Destinataire("Hébergeur Azure (région France Central)", "Sous-traitant", "DPA, données hébergées en UE"),
        ],
        mesures_securite=[
            Mesure("Chiffrement at-rest AES-256", "Chiffrement", "Selfies dans un conteneur dédié (Azure Blob Storage)"),
            Mesure("Chiffrement in-transit TLS 1.3", "Chiffrement", ""),
            Mesure("Inférence en région UE", "Localisation", "Azure Machine Learning, région France Central — aucun envoi du selfie hors UE"),
            Mesure("Sauvegarde locale par défaut", "Minimisation", "Le rendu reste sur l'appareil ; le serveur ne conserve pas"),
            Mesure("Watermark discret sur les rendus", "Provenance", "Identifie l'origine Fashion-Insta"),
            Mesure("Audit annuel du pipeline", "Gouvernance", "Vérification absence de fuite"),
        ],
        transferts_hors_ue=[],
        aipd_requise=True,
        aipd_realisee="2026-05 — voir docs/04-ethique-rgpd.md §4 (traitement à fort risque pour les droits et libertés : image + IA + profilage)",
    ),
    Traitement(
        ref="T4",
        nom="Recommandation basée sur préférences déclaratives",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Recommander des vêtements à partir des préférences déclarées par l'utilisatrice (styles, marques, blogs/influenceurs, tendances)",
        sous_finalites=[
            "Recommandation par styles préférés",
            "Recommandation par marques favorites",
            "Recommandation par sources d'inspiration (blogs, influenceurs)",
            "Recommandation par tendances curated",
            "Recommandation mixte (préférences + garde-robe si autorisée)",
        ],
        base_legale="**Consentement explicite** + exécution du contrat (service de recommandation = bénéfice convenu)",
        categories_personnes="Utilisatrices ayant renseigné leurs préférences",
        donnees=[
            Donnee("Données déclaratives",
                   "Styles préférés (référentiel Fashion-Insta), marques favorites, blogs/influenceurs suivis, mensurations (taille vêtement, pointure)",
                   "Durée de la relation contractuelle + 3 ans (sans activité)"),
            Donnee("Données d'interaction recommandation",
                   "Likes, dislikes, notes, sauvegardes en wishlist, clics, durée de consultation",
                   "13 mois pour audit + ré-entraînement modèles"),
            Donnee("Historique des recommandations affichées",
                   "Idem T2",
                   "13 mois"),
        ],
        destinataires=[
            Destinataire("Service IA Fashion-Insta", "Service interne", "RBAC"),
            Destinataire("Service Marketing (données agrégées anonymisées uniquement)", "Service interne", "Aucune donnée individuelle"),
            Destinataire("Hébergeur Azure (région France Central)", "Sous-traitant", "DPA, données hébergées en UE"),
            Destinataire("Azure AI Search (recherche catalogue)", "Sous-traitant", "Région UE, données catalogue uniquement (pas de profil utilisatrice transmis)"),
        ],
        mesures_securite=[
            Mesure("Chiffrement at-rest AES-256", "Chiffrement", "PostgreSQL chiffré"),
            Mesure("Chiffrement in-transit TLS 1.3", "Chiffrement", ""),
            Mesure("Pseudonymisation pour ré-entraînement", "Pseudonymisation", "Identifiants utilisatrice remplacés par hash dans les datasets d'entraînement"),
            Mesure("Contrôle d'accès RBAC", "Contrôle d'accès", "Service marketing ne voit que des données agrégées"),
            Mesure("Audit biais dataset", "Éthique IA", "Métriques d'équité"),
        ],
        transferts_hors_ue=[],
        aipd_requise=False,
    ),
    Traitement(
        ref="T5",
        nom="Tunnel d'achat, paiement et logistique",
        date_creation="2026-05-22",
        derniere_maj="2026-05-22",
        finalite_principale="Permettre à l'utilisatrice de passer commande, payer et recevoir ses achats",
        sous_finalites=[
            "Gestion du panier",
            "Saisie / gestion des adresses de livraison",
            "Paiement bancaire sécurisé (CB, Apple Pay, Google Pay)",
            "Suivi de la livraison et confirmation",
            "Gestion des annulations et remboursements",
            "Comptabilité et obligations légales",
        ],
        base_legale="Exécution du contrat (vente à distance) + obligations légales (comptabilité, lutte anti-blanchiment)",
        categories_personnes="Utilisatrices clientes (effectuant un achat)",
        donnees=[
            Donnee("État civil",
                   "Nom, prénom, civilité",
                   "10 ans (obligations comptables)"),
            Donnee("Coordonnées",
                   "Adresse(s) de livraison et de facturation, téléphone, email",
                   "10 ans pour comptabilité ; supprimables des envois marketing à tout moment"),
            Donnee("Données financières",
                   "Token de paiement (PSP — pas le numéro CB en clair), historique des transactions, montants",
                   "10 ans (obligations comptables)"),
            Donnee("Données de commande",
                   "Articles achetés, dates, mode de livraison, statut",
                   "10 ans"),
            Donnee("Données de fraude",
                   "Score de risque PSP, historique des litiges, IP de transaction",
                   "5 ans"),
        ],
        destinataires=[
            Destinataire("Service Comptabilité Fashion-Insta", "Service interne", "Accès limité, RBAC"),
            Destinataire("Service Client Fashion-Insta", "Service interne", "Pour traitement des demandes utilisateur"),
            Destinataire("PSP — Stripe France ou Adyen NL ou PayPlug FR", "Sous-traitant", "PSP certifié PCI-DSS, DPA signé, localisation EU. Le numéro CB en clair NE TRANSITE PAS par Fashion-Insta."),
            Destinataire("Transporteurs (Colissimo, Mondial Relay, Chronopost)", "Destinataire/Sous-traitant", "Données livraison uniquement, DPA"),
            Destinataire("Administration fiscale (réquisition)", "Tiers", "Sur demande légale"),
        ],
        mesures_securite=[
            Mesure("PSP certifié PCI-DSS", "Sécurité paiement", "Pas de stockage CB côté Fashion-Insta"),
            Mesure("3D-Secure 2 obligatoire", "Authentification forte", "Conformité DSP2"),
            Mesure("Chiffrement at-rest et in-transit", "Chiffrement", ""),
            Mesure("Détection de fraude", "Sécurité", "PSP + règles métier internes"),
            Mesure("Sauvegarde longue conservation", "Sauvegarde", "Chiffrée, off-site, immuable"),
            Mesure("Anonymisation des données expirées", "Effacement", "Conservation de l'agrégat statistique, suppression des identifiants individuels au-delà de 10 ans"),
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
    r = write_kv(r, "AIPD requise", "Oui — réalisée : " + traitement.aipd_realisee if traitement.aipd_requise else "Non requise (évalué par DPO)")
    r += 1

    # Acteurs
    r = write_section_header(r, "2. Acteurs")
    r = write_kv(r, "Responsable du traitement", RT_NAME)
    r = write_kv(r, "Représentant", RT_REPRESENTANT + " — " + RT_ADDRESS)
    r = write_kv(r, "Délégué à la protection des données (DPO)", f"{DPO_NAME} — {DPO_EMAIL}")
    r = write_kv(r, "Société du DPO (si externe)", "N/A (DPO interne Fashion-Insta)")
    r += 1

    # Finalités
    r = write_section_header(r, "3. Finalités")
    r = write_kv(r, "Finalité principale", traitement.finalite_principale)
    for i, sf in enumerate(traitement.sous_finalites, start=1):
        r = write_kv(r, f"Sous-finalité {i}", sf)
    r = write_kv(r, "Base légale (RGPD art. 6 et 9 si applicable)", traitement.base_legale)
    r += 1

    # Personnes concernées
    r = write_section_header(r, "4. Catégories de personnes concernées")
    r = write_kv(r, "Catégorie 1", traitement.categories_personnes)
    r += 1

    # Données
    r = write_section_header(r, "5. Catégories de données personnelles et durée de conservation")
    # En-têtes du tableau
    headers = ["Catégorie", "Description", "Durée de conservation", "Sensible ?"]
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
    r = write_section_header(r, "6. Destinataires")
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
    r = write_section_header(r, "7. Mesures de sécurité")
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
    r = write_section_header(r, "8. Transferts hors Union Européenne")
    if not traitement.transferts_hors_ue:
        sheet.cell(row=r, column=1, value="AUCUN — toutes les données restent dans l'Union Européenne (Azure région France Central, sous-traitants EU uniquement)")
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


def build_registre_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    # === Onglet 1 : Tutoriel / Présentation ===
    tuto = wb.create_sheet("Présentation")
    tuto["A1"] = "Registre des traitements — Fashion-Insta"
    tuto["A1"].font = Font(bold=True, size=16, color="2C3E50")
    tuto.merge_cells("A1:E1")

    tuto["A3"] = "Ce registre est tenu en application des articles 30 et suivants du RGPD."
    tuto["A4"] = "Il est inspiré du modèle simplifié de la CNIL (template fourni en ressources/)."
    tuto["A6"] = "Responsable du traitement"
    tuto["A6"].font = Font(bold=True, size=12)
    tuto["A7"] = RT_NAME
    tuto["A8"] = RT_REPRESENTANT
    tuto["A9"] = RT_ADDRESS
    tuto["A11"] = "Délégué à la protection des données (DPO)"
    tuto["A11"].font = Font(bold=True, size=12)
    tuto["A12"] = DPO_NAME
    tuto["A13"] = DPO_EMAIL

    tuto["A15"] = "Structure du registre"
    tuto["A15"].font = Font(bold=True, size=12)
    tuto["A16"] = "- Onglet 2 : Liste consolidée des traitements"
    tuto["A17"] = "- Onglets suivants : 1 onglet par traitement (T1 à T5), suivant le modèle CNIL"

    tuto["A19"] = "Source narrative complète"
    tuto["A19"].font = Font(bold=True, size=12)
    tuto["A20"] = "docs/04-ethique-rgpd.md"

    for col_idx, w in enumerate([60, 20, 20, 20, 20], start=1):
        tuto.column_dimensions[get_column_letter(col_idx)].width = w

    # === Onglet 2 : Liste consolidée ===
    consolide = wb.create_sheet("Liste des traitements")
    consolide["A1"] = "Liste consolidée des traitements"
    consolide["A1"].font = Font(bold=True, size=16, color="2C3E50")
    consolide.merge_cells("A1:F1")

    consolide.append([])
    headers = ["Réf", "Nom du traitement", "Finalité principale",
               "Base légale", "Données sensibles ?", "AIPD"]
    consolide.append(headers)
    for col_idx in range(1, len(headers) + 1):
        c = consolide.cell(row=consolide.max_row, column=col_idx)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = CENTER
        c.border = BORDER
    consolide.row_dimensions[consolide.max_row].height = 30

    for t in TRAITEMENTS:
        has_sensitive = any(d.sensible for d in t.donnees)
        consolide.append([
            t.ref, t.nom, t.finalite_principale,
            t.base_legale.split(" — ")[0] if " — " in t.base_legale else t.base_legale,
            "OUI ⚠" if has_sensitive else "Non",
            "Requise" if t.aipd_requise else "Non requise"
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

    widths = [8, 40, 50, 35, 18, 14]
    for i, w in enumerate(widths, start=1):
        consolide.column_dimensions[get_column_letter(i)].width = w

    # === Onglets de chaque traitement ===
    for traitement in TRAITEMENTS:
        write_traitement_sheet(wb, traitement)

    wb.save(output_path)
    print(f"Registre RGPD généré : {output_path}")
    print(f"Total traitements : {len(TRAITEMENTS)}")
    print(f"Traitements avec données sensibles : {sum(1 for t in TRAITEMENTS if any(d.sensible for d in t.donnees))}")
    print(f"AIPD requises : {sum(1 for t in TRAITEMENTS if t.aipd_requise)}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "registre-rgpd.xlsx"
    build_registre_workbook(output)
