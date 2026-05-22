"""Génération du backlog Excel Fashion-Insta à partir de la source unique de vérité.

Le backlog est défini ici en Python (data first), puis exporté en xlsx au format
du template Fashion-Insta (Titre / En tant que / Je veux / Afin de / Pondération
/ Données nécessaires) enrichi de colonnes utiles (ID, Epic, MoSCoW, Sprint
cible, Critères d'acceptation, Dépendances).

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
    epic: str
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


EPICS = {
    "E1": "Authentification & gestion de compte",
    "E2": "Profil & préférences",
    "E3": "Garde-robe digitale",
    "E4": "Recommandation à partir de la garde-robe",
    "E5": "Recommandation à partir des préférences",
    "E6": "Essayage virtuel 2D",
    "E7": "Feedback & avis",
    "E8": "Tunnel d'achat",
    "E9": "Gestion RGPD utilisateur",
    "E10": "Back-office & administration",
}

STORIES: list[Story] = [
    # E1 — Authentification
    Story("US-001", "E1", "Création de compte par email", "Visiteur de l'application",
          "créer un compte avec mon adresse email et un mot de passe",
          "accéder aux fonctionnalités personnalisées",
          "M", 5, "S1",
          "email, mot de passe (haché bcrypt), date de création, consentement RGPD",
          "Email validé + unique ; MDP ≥12c maj/chiffre/spécial ; email confirmation <60s ; case RGPD non pré-cochée ; CGU acceptées.",
          "—"),
    Story("US-002", "E1", "Connexion email + mot de passe", "Utilisatrice inscrite",
          "me connecter avec mon email et mon mot de passe",
          "accéder à mon espace personnel",
          "M", 3, "S1",
          "email, mot de passe",
          "JWT + refresh ; blocage 5 tentatives 15min ; erreur générique ; log anonymisé.",
          "US-001"),
    Story("US-003", "E1", "Mot de passe oublié (réinitialisation)", "Utilisatrice inscrite",
          "réinitialiser mon mot de passe par email",
          "reprendre l'accès à mon compte si je l'ai oublié",
          "M", 5, "S1",
          "email, token réinitialisation usage unique",
          "Token unique exp 30min ; validation nouveau MDP ; notif email ; anciens tokens invalidés.",
          "US-001"),
    Story("US-004", "E1", "Déconnexion", "Utilisatrice connectée",
          "me déconnecter de l'application",
          "sécuriser mon compte quand je quitte le téléphone",
          "M", 1, "S1",
          "session/token",
          "Invalidation JWT serveur ; effacement token local sécurisé ; retour accueil.",
          "US-002"),
    Story("US-005", "E1", "Modification du mot de passe", "Utilisatrice connectée",
          "modifier mon mot de passe",
          "renforcer la sécurité de mon compte",
          "M", 3, "S1",
          "ancien et nouveau MDP",
          "Demande ancien MDP ; règles complexité ; email de notification.",
          "US-002"),
    Story("US-006", "E1", "Authentification biométrique (Face ID / empreinte)", "Utilisatrice connectée",
          "me connecter par biométrie",
          "gagner du temps lors des connexions répétées",
          "S", 8, "Post-MVP",
          "clé bio locale (Keychain/Keystore) — aucune donnée bio côté serveur",
          "Activation optionnelle ; fallback MDP ; réauth MDP tous les 30j ; aucune donnée bio envoyée.",
          "US-002"),
    # E2 — Profil & préférences
    Story("US-007", "E2", "Saisie des informations de profil", "Utilisatrice inscrite",
          "renseigner mes informations de profil (prénom, naissance, ville)",
          "personnaliser mon expérience",
          "M", 5, "S1",
          "prénom, naissance (consentement), ville (opt.)",
          "Tous facultatifs sauf prénom ; explication utilisation ; modif à tout moment.",
          "US-001"),
    Story("US-008", "E2", "Sélection des styles préférés", "Utilisatrice",
          "sélectionner mes styles préférés parmi ceux proposés",
          "obtenir des recommandations alignées avec mes goûts",
          "M", 5, "S2",
          "référentiel styles, sélection utilisatrice",
          "Grille visuelle ; sélection multiple ; modif à tout moment ; onboarding ludique.",
          "US-007"),
    Story("US-009", "E2", "Référencement des marques favorites", "Utilisatrice",
          "sélectionner mes marques favorites du catalogue Fashion-Insta",
          "recevoir des recommandations issues des marques que j'aime",
          "M", 5, "S2",
          "catalogue marques, sélection",
          "Recherche par nom ; logo + style ; sélection multiple ; modif à tout moment.",
          "US-008"),
    Story("US-010", "E2", "Référencement de blogs / influenceurs", "Utilisatrice",
          "référencer blogs/influenceurs/sites de tendance que je suis",
          "recevoir des recommandations inspirées de leurs publications",
          "S", 8, "S2",
          "annuaire influenceurs partenaires, URL externes",
          "Annuaire curated ; ajout libre + modération asynchrone ; pas de scraping non consenti ; copyright respecté.",
          "US-008"),
    Story("US-011", "E2", "Saisie de mensurations", "Utilisatrice",
          "renseigner ma taille de vêtement et ma pointure",
          "recevoir des recos en stock à ma taille",
          "M", 3, "S2",
          "taille haut/bas, pointure",
          "Champs optionnels ; système FR + équivalences ; filtrage des recos par taille en stock.",
          "US-007"),
    # E3 — Garde-robe
    Story("US-012", "E3", "Prendre une photo d'un vêtement", "Utilisatrice",
          "prendre une photo d'un vêtement de ma garde-robe",
          "constituer ma collection numérique",
          "M", 8, "S3",
          "accès caméra, image chiffrée EU",
          "Permission caméra avec explication ; cadrage assisté ; compression <1Mo ; chiffrement at-rest EU ; info 'photos en France'.",
          "US-001"),
    Story("US-013", "E3", "Import multiple de photos depuis la galerie", "Utilisatrice",
          "importer plusieurs photos depuis ma galerie en une fois",
          "gagner du temps lors de la constitution de ma garde-robe",
          "S", 5, "S3",
          "accès galerie (permission limitée)",
          "Sélection jusqu'à 20 photos ; upload en arrière-plan ; progress bar ; PHPicker/Photo Picker.",
          "US-012"),
    Story("US-014", "E3", "Détection et segmentation automatique du vêtement", "Utilisatrice",
          "que l'application détecte automatiquement le vêtement et l'isole du fond",
          "enregistrer une image propre sans recadrage manuel",
          "M", 20, "S3",
          "image source, modèle segmentation (SAM/YOLO) self-hosté EU",
          "Détection ≥90% ; fallback manuel ; inférence EU ; latence p95 <3s ; indicateur de confiance.",
          "US-012, infra IA self-hosted EU"),
    Story("US-015", "E3", "Catégorisation du vêtement", "Utilisatrice",
          "catégoriser mon vêtement avec suggestion automatique",
          "organiser ma garde-robe et améliorer les recos",
          "M", 8, "S4",
          "référentiel catégories, prédiction classification",
          "Catégorie pré-remplie par IA modifiable ; taxonomie alignée catalogue ; sous-catégories possibles.",
          "US-014"),
    Story("US-016", "E3", "Consultation de la garde-robe", "Utilisatrice",
          "consulter ma garde-robe sous forme de grille / liste",
          "retrouver facilement un vêtement",
          "M", 5, "S4",
          "photos + métadonnées",
          "Vue grille ; tri date/catégorie ; pagination ; lazy loading.",
          "US-012, US-015"),
    Story("US-017", "E3", "Recherche / filtrage dans la garde-robe", "Utilisatrice",
          "filtrer ma garde-robe par catégorie, couleur, saison",
          "composer une tenue rapidement",
          "S", 5, "S4",
          "métadonnées + couleur extraite par IA",
          "Filtres combinables ; couleur dominante extraite auto ; reset rapide.",
          "US-014, US-016"),
    # E4 — Reco par garde-robe
    Story("US-018", "E4", "Recommandation à partir d'un vêtement de ma garde-robe", "Utilisatrice",
          "que l'IA propose des vêtements complémentaires du catalogue à partir d'un de mes vêtements",
          "composer une tenue complète avec ce que j'aime déjà",
          "M", 20, "S6",
          "embeddings garde-robe + catalogue (FashionCLIP/DINOv2 EU), modèle matching",
          "≥5 propositions ; latence p95 <800ms ; diversité marques ; filtre stock+taille ; vêtement source cité.",
          "US-014, infra IA EU, sync catalogue"),
    Story("US-019", "E4", "Recommandation de tenue complète (outfit) à partir de la garde-robe", "Utilisatrice",
          "que l'IA propose une tenue complète cohérente avec mes goûts",
          "trouver l'inspiration pour une occasion",
          "M", 20, "S7",
          "catalogue par catégorie, modèle de cohérence outfit",
          "Tenue cohérente style+couleurs ; mix garde-robe + catalogue ; plusieurs propositions.",
          "US-018"),
    Story("US-020", "E4", "Explicabilité 'pourquoi cette recommandation'", "Utilisatrice",
          "comprendre pourquoi un vêtement m'est suggéré",
          "avoir confiance dans la recommandation et l'IA",
          "M", 13, "S6",
          "traçabilité facteurs de scoring",
          "Texte court ; ≥2 facteurs cités ; conforme AI Act (transparence).",
          "US-018"),
    Story("US-021", "E4", "Affichage du flux de recommandations", "Utilisatrice",
          "consulter mes recommandations sous forme de carrousel / feed",
          "les parcourir rapidement",
          "M", 8, "S6",
          "recommandations + images produits",
          "Scroll infini ; préchargement ; image+prix+marque visibles ; action panier/essayage rapide.",
          "US-018"),
    Story("US-022", "E4", "Sauvegarde en wishlist", "Utilisatrice",
          "enregistrer une recommandation pour y revenir plus tard",
          "constituer une liste de souhaits avant achat",
          "S", 5, "S7",
          "wishlist utilisatrice",
          "Icône cœur intuitive ; onglet wishlist ; notif baisse prix opt-in ; suppression facile.",
          "US-021"),
    # E5 — Reco par préférences
    Story("US-023", "E5", "Recommandation basée sur styles préférés", "Utilisatrice",
          "recevoir des recommandations basées sur mes styles déclarés",
          "découvrir des nouveautés conformes à mes goûts",
          "M", 8, "S5",
          "profil styles, catalogue tagué",
          "≥10 recos/jour ; variété marques ; precision@5 ≥0,65.",
          "US-008"),
    Story("US-024", "E5", "Recommandation basée sur marques favorites", "Utilisatrice",
          "recevoir des recommandations issues de mes marques favorites",
          "ne pas rater les nouveautés des marques que j'aime",
          "M", 5, "S4",
          "catalogue par marque, ranking nouveautés",
          "Section 'Mes marques' ; mise à jour par collection ; notif opt-in.",
          "US-009"),
    Story("US-025", "E5", "Recommandation basée sur tendances du moment", "Utilisatrice",
          "voir les tendances du moment au sein de l'app",
          "rester à la page sans naviguer ailleurs",
          "M", 8, "S5",
          "flux tendances curated (sans profilage tiers)",
          "Tendances curated équipe ; source explicite ; refresh hebdo.",
          "Back-office tendances"),
    Story("US-026", "E5", "Recommandations mixtes (préférences + garde-robe)", "Utilisatrice",
          "recevoir des recommandations combinant ma garde-robe et mes préférences",
          "maximiser la pertinence des suggestions",
          "M", 13, "S5",
          "embeddings combinés, scoring multi-source",
          "Pondération transparente ; diversité maintenue ; 10% d'exploration anti bulle de filtres.",
          "US-018, US-023"),
    # E6 — Essayage virtuel
    Story("US-027", "E6", "Prendre une photo selfie pour l'essayage", "Utilisatrice",
          "prendre un selfie en pied pour essayer virtuellement un vêtement",
          "visualiser le rendu avant achat",
          "M", 8, "S8",
          "caméra avant, image chiffrée EU",
          "Guide cadrage corps entier ; compression+chiffrement ; info 'photo en France' ; option photo modèle unique.",
          "US-012"),
    Story("US-028", "E6", "Affichage d'un vêtement recommandé sur ma photo (compositing 2D)", "Utilisatrice",
          "voir un vêtement recommandé superposé sur ma photo",
          "juger du rendu",
          "M", 50, "S8",
          "photo + image produit + masque seg. + warping params",
          "Pipeline SAM→warping(TPS/RAFT)→blending ; latence p95 <3s ; inférence EU souverain ; confiance affichée ; fallback affichage côte à côte.",
          "US-027, US-014, infra GPU EU"),
    Story("US-029", "E6", "Changer la couleur du vêtement à l'écran", "Utilisatrice",
          "changer la couleur du vêtement suggéré",
          "tester des variantes en stock",
          "M", 13, "S9",
          "déclinaisons couleur produit, color transfer",
          "Sélecteur palette catalogue ; aperçu <2s ; couleurs en stock uniquement.",
          "US-028"),
    Story("US-030", "E6", "Basculer T-shirt manches courtes ↔ longues / variantes", "Utilisatrice",
          "basculer entre variantes d'un même modèle",
          "tester différents styles d'un même produit",
          "S", 13, "S9",
          "variantes catalogue",
          "Switch rapide ; variantes dispo uniquement ; persistance session.",
          "US-028"),
    Story("US-031", "E6", "Sauvegarde de l'image d'essayage virtuel", "Utilisatrice",
          "sauvegarder le rendu d'un essayage virtuel",
          "comparer plusieurs tenues ou demander un avis externe",
          "C", 5, "Post-MVP",
          "image composite (local préféré, pas de cloud par défaut)",
          "Option 'enregistrer en local' ; pas de partage par défaut ; watermark discret.",
          "US-028"),
    # E7 — Feedback
    Story("US-032", "E7", "Liker / Disliker une recommandation", "Utilisatrice",
          "exprimer un avis positif ou négatif sur une recommandation",
          "affiner les futures suggestions",
          "M", 3, "S7",
          "feedback (like/dislike) horodaté",
          "Geste intuitif ; feedback immédiat ; boucle ré-entraînement hebdo.",
          "US-021"),
    Story("US-033", "E7", "Donner une note de pertinence (1-5 étoiles)", "Utilisatrice",
          "noter la pertinence d'une recommandation",
          "exprimer une appréciation nuancée",
          "S", 3, "S7",
          "note + commentaire optionnel",
          "UX rapide ; commentaire opt. ; modération a posteriori.",
          "US-032"),
    Story("US-034", "E7", "Voir l'historique de mes avis", "Utilisatrice",
          "consulter l'historique de mes likes/dislikes",
          "retrouver des produits ou revenir sur un choix",
          "C", 5, "Post-MVP",
          "historique feedback",
          "Tri chrono ; filtre like/dislike ; annulation possible.",
          "US-032"),
    # E8 — Tunnel d'achat
    Story("US-035", "E8", "Ajouter un produit au panier", "Utilisatrice",
          "ajouter un produit à mon panier",
          "regrouper mes achats",
          "M", 5, "S10",
          "panier, produit, stock temps réel",
          "Vérif stock ; choix taille obligatoire ; animation conf. ; panier persisté serveur.",
          "US-018 ou US-023"),
    Story("US-036", "E8", "Consulter le panier", "Utilisatrice",
          "consulter le contenu de mon panier",
          "vérifier mes choix avant validation",
          "M", 3, "S10",
          "panier",
          "Récap clair ; total visible ; frais de port estimés.",
          "US-035"),
    Story("US-037", "E8", "Modifier le panier", "Utilisatrice",
          "modifier les quantités ou supprimer des articles",
          "ajuster ma commande",
          "M", 3, "S10",
          "panier",
          "Inc/dec quantité ; confirmation suppression ; total temps réel.",
          "US-036"),
    Story("US-038", "E8", "Choix du mode et de l'adresse de livraison", "Utilisatrice",
          "choisir le mode de livraison et l'adresse",
          "recevoir ma commande comme je le souhaite",
          "M", 8, "S10",
          "adresses, modes livraison, frais",
          "Carnet adresses ; autocomplétion ; estimation délais.",
          "US-036"),
    Story("US-039", "E8", "Paiement bancaire", "Utilisatrice",
          "régler ma commande par CB / Apple Pay / Google Pay",
          "finaliser mon achat en sécurité",
          "M", 13, "S11",
          "PSP certifié PCI-DSS, token paiement",
          "PSP PCI-DSS ; pas de stockage CB ; 3DS2 obligatoire ; ApplePay+GooglePay dispo.",
          "US-038"),
    Story("US-040", "E8", "Confirmation et suivi de commande", "Utilisatrice",
          "recevoir confirmation et pouvoir suivre l'avancement de ma commande",
          "savoir où en est ma livraison",
          "M", 8, "S11",
          "commande, statuts, tracking transporteur",
          "Email + push à chaque étape ; tracking cliquable ; historique commandes.",
          "US-039"),
    Story("US-041", "E8", "Annulation de commande dans un délai", "Utilisatrice",
          "annuler ma commande avant expédition",
          "corriger une erreur ou changer d'avis",
          "S", 8, "Post-MVP",
          "statut commande, intégration logistique",
          "Possible tant que ≠ expédiée ; remboursement <14j ; email confirmation.",
          "US-040"),
    # E9 — RGPD utilisateur
    Story("US-042", "E9", "Consentement RGPD explicite à l'inscription", "Visiteur s'inscrivant",
          "comprendre quelles données seront collectées et donner mon consentement éclairé",
          "exercer mon droit à l'information et au consentement libre",
          "M", 8, "S2",
          "référentiel finalités, traçabilité consentement",
          "Cases non pré-cochées ; granularité par finalité ; lien politique conf. ; re-demande si changement majeur.",
          "US-001"),
    Story("US-043", "E9", "Désinscription du service de recommandation (sans suppr. compte)", "Utilisatrice",
          "désactiver les recommandations IA tout en gardant mon compte",
          "continuer à acheter sans profilage",
          "M", 5, "S2",
          "flag opt-out IA",
          "Bouton clair paramètres ; effet immédiat ; suppr. données profilage ; mode catalogue simple.",
          "US-001"),
    Story("US-044", "E9", "Accès / export portabilité (droit RGPD art. 15 & 20)", "Utilisatrice",
          "exporter toutes mes données personnelles dans un format lisible",
          "exercer mon droit d'accès et de portabilité",
          "M", 13, "S12",
          "toutes tables liées utilisatrice, ZIP JSON+médias",
          "Bouton dédié ; export <72h ; JSON+photos ; lien chiffré expirant 7j ; log demande.",
          "US-001"),
    Story("US-045", "E9", "Modification des données personnelles (art. 16)", "Utilisatrice",
          "modifier mes données personnelles (profil, préférences, photos)",
          "exercer mon droit de rectification",
          "M", 5, "S12",
          "données modifiables",
          "Données déclaratives modifiables ; photo suppr. individuellement ; propagation modèles (suppression embeddings).",
          "US-007, US-012"),
    Story("US-046", "E9", "Suppression / droit à l'effacement (art. 17)", "Utilisatrice",
          "supprimer toutes mes données personnelles et fermer mon compte",
          "exercer mon droit à l'effacement",
          "M", 8, "S12",
          "toutes données utilisatrice + dérivées",
          "Double validation ; suppr. <30j ; anonymisation logs si obligation légale ; email confirmation.",
          "US-044"),
    Story("US-047", "E9", "Paramétrage de la durée de conservation des photos", "Utilisatrice",
          "choisir la durée de conservation de mes photos (30j, 90j, 1 an, indéfini)",
          "maîtriser la durée de stockage de mes données",
          "M", 8, "S2",
          "préférence utilisatrice, job purge",
          "Choix onboarding (défaut 90j) ; modif à tout moment ; purge <24h ; notif 7j avant.",
          "US-012"),
    Story("US-048", "E9", "Purge automatique en cas d'inactivité prolongée", "Utilisatrice inactive",
          "que mes données soient automatiquement purgées après un long délai d'inactivité",
          "ne pas conserver mes données indéfiniment",
          "M", 8, "S12",
          "log dernière activité, job purge",
          "Seuil défaut 24 mois ; alerte 60/30/7 jours avant ; réactivation possible ; logs anonymisés si nécessaire.",
          "US-001"),
    Story("US-049", "E9", "Tableau de bord de transparence", "Utilisatrice",
          "voir un tableau de bord indiquant quelles données sont utilisées et comment",
          "comprendre ce qui m'est fait",
          "S", 5, "S12",
          "mapping {donnée → finalité → traitement}",
          "Vue par finalité ; données+durée+base légale ; lien vers paramètres.",
          "US-042"),
    # E10 — Back-office
    Story("US-050", "E10", "Authentification administrateur (MFA)", "Administrateur Fashion-Insta",
          "me connecter au back-office avec MFA obligatoire",
          "sécuriser les accès aux données utilisatrices",
          "M", 8, "S12",
          "comptes admin, MFA (TOTP/U2F)",
          "MFA obligatoire ; RBAC (admin, support, DPO, éditeur) ; logs accès ; accès photos brutes sur justification + log.",
          "—"),
    Story("US-051", "E10", "Tableau de bord de pilotage produit (KPI)", "Chef de projet / sponsor",
          "consulter un tableau de bord des KPI produit et IA",
          "piloter le succès du projet",
          "M", 13, "S12",
          "métriques agrégées anonymisées",
          "MAU, rétention, conversion, AOV, CTR, precision@5 ; anonymisé ; filtres période.",
          "US-001, US-018, US-035"),
    Story("US-052", "E10", "Gestion des demandes RGPD (back-office DPO)", "DPO",
          "outil pour traiter les demandes RGPD entrantes",
          "respecter les délais légaux (1 mois max, prolongeable 2 mois)",
          "M", 8, "S12",
          "demandes utilisatrices (accès, rectif, effacement, opposition)",
          "File d'attente avec SLA ; traçabilité ; export PDF ; alertes avant échéance.",
          "US-044, US-046"),
    Story("US-053", "E10", "Modération des contenus signalés", "Modérateur",
          "examiner et traiter les contenus signalés",
          "maintenir la qualité de la plateforme",
          "S", 5, "Post-MVP",
          "signalements utilisateurs, contenu",
          "File modération ; décision (valider/supprimer/bannir) ; notif utilisateur ; conservation 90j audit.",
          "US-050"),
]


def build_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    # --- Onglet 1 : Backlog (vue principale, format Fashion-Insta enrichi)
    sheet = wb.create_sheet("Backlog")

    headers = [
        "ID", "Epic", "Titre", "En tant que", "Je veux...", "...afin de...",
        "MoSCoW", "Pondération", "Sprint cible", "Données nécessaires",
        "Critères d'acceptation", "Dépendances",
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

    moscow_colors = {
        "M": "E74C3C",
        "S": "F39C12",
        "C": "3498DB",
        "W": "95A5A6",
    }

    for story in STORIES:
        row = [
            story.id, story.epic, story.titre, story.en_tant_que, story.je_veux,
            story.afin_de, story.moscow, story.ponderation, story.sprint,
            story.donnees, story.criteres, story.dependances,
        ]
        sheet.append(row)
        r = sheet.max_row
        for col_idx in range(1, len(headers) + 1):
            sheet.cell(row=r, column=col_idx).alignment = wrap
            sheet.cell(row=r, column=col_idx).border = border
        moscow_cell = sheet.cell(row=r, column=7)
        moscow_cell.fill = PatternFill("solid", fgColor=moscow_colors.get(story.moscow, "FFFFFF"))
        moscow_cell.font = Font(bold=True, color="FFFFFF")
        moscow_cell.alignment = center
        sheet.cell(row=r, column=8).alignment = center
        sheet.cell(row=r, column=9).alignment = center
        sheet.cell(row=r, column=1).alignment = center
        sheet.cell(row=r, column=2).alignment = center

    widths = [9, 6, 28, 22, 35, 30, 9, 10, 11, 30, 50, 22]
    for i, w in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(i)].width = w

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    # --- Onglet 2 : Synthèse Epics
    summary = wb.create_sheet("Synthèse Epics")
    sum_headers = ["Epic", "Domaine", "# Stories", "Points totaux",
                   "Must", "Should", "Could", "Won't"]
    summary.append(sum_headers)
    for col_idx in range(1, len(sum_headers) + 1):
        cell = summary.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center
        cell.border = border

    for epic_id, epic_name in EPICS.items():
        epic_stories = [s for s in STORIES if s.epic == epic_id]
        total = sum(s.ponderation for s in epic_stories)
        m = sum(1 for s in epic_stories if s.moscow == "M")
        s_count = sum(1 for s in epic_stories if s.moscow == "S")
        c_count = sum(1 for s in epic_stories if s.moscow == "C")
        w_count = sum(1 for s in epic_stories if s.moscow == "W")
        summary.append([epic_id, epic_name, len(epic_stories), total, m, s_count, c_count, w_count])

    total_row = [
        "TOTAL", "", len(STORIES), sum(s.ponderation for s in STORIES),
        sum(1 for s in STORIES if s.moscow == "M"),
        sum(1 for s in STORIES if s.moscow == "S"),
        sum(1 for s in STORIES if s.moscow == "C"),
        sum(1 for s in STORIES if s.moscow == "W"),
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

    sum_widths = [8, 38, 11, 16, 8, 10, 9, 9]
    for i, w in enumerate(sum_widths, start=1):
        summary.column_dimensions[get_column_letter(i)].width = w

    # --- Onglet 3 : Légende
    legend = wb.create_sheet("Légende")
    legend["A1"] = "Légende du backlog Fashion-Insta"
    legend["A1"].font = Font(bold=True, size=14, color="2C3E50")
    legend["A3"] = "Priorisation MoSCoW"
    legend["A3"].font = Font(bold=True, size=12)
    legend_rows = [
        ("M", "Must Have", "Indispensable au MVP — non négociable"),
        ("S", "Should Have", "Important, livrable en fin de MVP ou hotfix"),
        ("C", "Could Have", "Nice-to-have, si capacité disponible"),
        ("W", "Won't Have (this time)", "Hors MVP — roadmap V1+"),
    ]
    for i, (code, name, desc) in enumerate(legend_rows, start=4):
        legend.cell(row=i, column=1, value=code).font = Font(bold=True, color="FFFFFF")
        legend.cell(row=i, column=1).fill = PatternFill("solid", fgColor=moscow_colors[code])
        legend.cell(row=i, column=1).alignment = center
        legend.cell(row=i, column=2, value=name).font = Font(bold=True)
        legend.cell(row=i, column=3, value=desc)

    legend["A10"] = "Pondération (Fibonacci)"
    legend["A10"].font = Font(bold=True, size=12)
    fibo_rows = [
        (1, "Trivial (config, label, lien)"),
        (3, "Simple (formulaire / écran statique)"),
        (5, "Standard (CRUD basique sans IA)"),
        (8, "Standard avec logique métier"),
        (13, "Complexe avec intégration externe ou IA"),
        (20, "Grosse feature IA + UX riche"),
        (50, "Composant majeur multi-écrans + IA"),
        (100, "Epic entière (à découper)"),
    ]
    for i, (val, desc) in enumerate(fibo_rows, start=11):
        legend.cell(row=i, column=1, value=val).font = Font(bold=True)
        legend.cell(row=i, column=1).alignment = center
        legend.cell(row=i, column=3, value=desc)

    legend["A20"] = "Source de vérité narrative"
    legend["A20"].font = Font(bold=True, size=12)
    legend["A21"] = "docs/06-backlog-stories.md"
    legend["A22"] = "Note de cadrage : docs/01-note-de-cadrage.md"
    legend["A23"] = "Parties prenantes : docs/02-parties-prenantes.md"

    for col_idx, w in enumerate([8, 28, 60], start=1):
        legend.column_dimensions[get_column_letter(col_idx)].width = w

    wb.save(output_path)
    print(f"Backlog généré : {output_path}")
    print(f"Total stories : {len(STORIES)}")
    print(f"Total points : {sum(s.ponderation for s in STORIES)}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "backlog-fashion-insta.xlsx"
    build_workbook(output)
