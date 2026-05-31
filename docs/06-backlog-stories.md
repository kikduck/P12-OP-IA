# Backlog produit — Fashion-Insta Mobile

> **Version :** 1.0 — 2026-05-22
> **Format :** User Stories Scrum + critères d'acceptation
> **Référence :** Note de cadrage [`01-note-de-cadrage.md`](./01-note-de-cadrage.md)

---

## Méthodologie

### Format des user stories

Chaque story respecte le canevas :

> **En tant que** [persona] **je veux** [action] **afin de** [bénéfice]

### Priorisation — MoSCoW

| Code | Signification | Inclusion |
|---|---|---|
| **M** | **Must Have** | Indispensable au MVP — non négociable |
| **S** | **Should Have** | Important mais peut être livré en fin de MVP ou hotfix |
| **C** | **Could Have** | Nice-to-have, livré si capacité disponible |
| **W** | **Won't Have (this time)** | Hors MVP — roadmap V1+ |

### Pondération — Fibonacci

Échelle relative `1, 3, 5, 8, 13, 20, 50, 100` selon le template Fashion-Insta :
- **1** = trivial (config / label / lien)
- **3** = simple (formulaire / écran statique)
- **5** = standard (CRUD basique sans IA)
- **8** = standard avec logique métier
- **13** = complexe avec intégration externe ou IA
- **20** = grosse feature IA + UX riche
- **50** = composant majeur multi-écrans + IA
- **100** = epic entière (à découper)

### Definition of Ready (DoR) — une story est prête si

- [x] Format "En tant que / je veux / afin de" respecté
- [x] Critères d'acceptation rédigés
- [x] Pondération estimée par l'équipe
- [x] Données nécessaires identifiées
- [x] Dépendances explicitées
- [x] Conformité RGPD validée par le DPO (pour les stories sensibles)

### Definition of Done (DoD) — une story est livrée si

- [x] Critères d'acceptation passants
- [x] Tests unitaires + intégration ≥ 80 % de couverture
- [x] Code revu (pair-review)
- [x] Documentation à jour
- [x] Pas de régression (smoke tests)
- [x] Validation Product Owner
- [x] Si donnée perso : log d'accès traçable

---

## Vue d'ensemble — Epics

| Epic | Domaine | # Stories | Poids total | Statut MVP |
|---|---|---|---|---|
| **E1** | Authentification & compte | 6 | 25 | Must |
| **E2** | Profil & préférences | 5 | 26 | Must |
| **E3** | Garde-robe digitale | 6 | 51 | Must |
| **E4** | Recommandation par garde-robe | 5 | 66 | Must |
| **E5** | Recommandation par préférences | 4 | 34 | Must |
| **E6** | Essayage virtuel 2D | 5 | 89 | Must |
| **E7** | Feedback & avis | 3 | 11 | Must |
| **E8** | Tunnel d'achat | 7 | 48 | Must |
| **E9** | Gestion RGPD utilisateur | 8 | 60 | Must |
| **E10** | Back-office & administration | 4 | 34 | Should |
| **TOTAL** | | **53** | **444** | |

> **Capacité d'équipe estimée :** ~37 points / sprint × 12 sprints = 444 points → tout juste en capacité, priorisation MoSCoW stricte pour absorber les aléas (cf. [planning des sprints](./05-planning-sprints.md)).

---

## EPIC E1 — Authentification & gestion de compte

### US-001 — Création de compte par email
| Champ | Valeur |
|---|---|
| **En tant que** | Visiteur de l'application |
| **Je veux** | créer un compte avec mon adresse email et un mot de passe |
| **Afin de** | accéder aux fonctionnalités personnalisées de l'application |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | email, mot de passe (haché bcrypt), date de création, consentement RGPD |
| **Critères d'acceptation** | (1) Email validé par regex et unicité vérifiée ; (2) Mot de passe ≥ 12 caractères avec majuscule, chiffre, caractère spécial ; (3) Email de confirmation envoyé sous 60s ; (4) Consentement RGPD coché explicitement (case non pré-cochée) ; (5) CGU acceptées ; (6) Compte créé en base avec statut "à confirmer" |
| **Dépendances** | Aucune |

### US-002 — Connexion email + mot de passe
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice inscrite |
| **Je veux** | me connecter avec mon email et mon mot de passe |
| **Afin de** | accéder à mon espace personnel |
| **MoSCoW** | M |
| **Pondération** | 3 |
| **Données nécessaires** | email, mot de passe |
| **Critères d'acceptation** | (1) Authentification JWT avec refresh token ; (2) Blocage après 5 tentatives échouées (15 min) ; (3) Message d'erreur générique (ne pas révéler si l'email existe) ; (4) Log d'authentification anonymisé pour audit |
| **Dépendances** | US-001 |

### US-003 — Mot de passe oublié (réinitialisation)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice inscrite |
| **Je veux** | réinitialiser mon mot de passe par email |
| **Afin de** | reprendre l'accès à mon compte si je l'ai oublié |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | email, token de réinitialisation à usage unique |
| **Critères d'acceptation** | (1) Email avec lien sécurisé (token unique, expiration 30 min) ; (2) Validation du nouveau mot de passe ; (3) Notification email après changement ; (4) Anciens tokens invalidés |
| **Dépendances** | US-001 |

### US-004 — Déconnexion
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice connectée |
| **Je veux** | me déconnecter de l'application |
| **Afin de** | sécuriser mon compte quand je quitte le téléphone |
| **MoSCoW** | M |
| **Pondération** | 1 |
| **Données nécessaires** | session/token |
| **Critères d'acceptation** | (1) Invalidation côté serveur du JWT ; (2) Effacement du token local sécurisé (Keychain/Keystore) ; (3) Retour à l'écran d'accueil |
| **Dépendances** | US-002 |

### US-005 — Modification du mot de passe
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice connectée |
| **Je veux** | modifier mon mot de passe |
| **Afin de** | renforcer la sécurité de mon compte |
| **MoSCoW** | M |
| **Pondération** | 3 |
| **Données nécessaires** | ancien mot de passe, nouveau mot de passe |
| **Critères d'acceptation** | (1) Demande de l'ancien mot de passe ; (2) Validation des règles de complexité ; (3) Email de notification après changement |
| **Dépendances** | US-002 |

### US-006 — Authentification biométrique (Face ID / empreinte)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice connectée |
| **Je veux** | me connecter par biométrie (Face ID, empreinte) |
| **Afin de** | gagner du temps lors des connexions répétées |
| **MoSCoW** | S |
| **Pondération** | 8 |
| **Données nécessaires** | clé biométrique stockée localement (Keychain/Keystore) ; aucune donnée biométrique ne quitte le téléphone |
| **Critères d'acceptation** | (1) Activation optionnelle dans paramètres ; (2) Fallback mot de passe disponible ; (3) Réauthentification mot de passe demandée tous les 30 jours ; (4) Aucune donnée biométrique envoyée au serveur |
| **Dépendances** | US-002 |

---

## EPIC E2 — Profil & préférences

### US-007 — Saisie des informations de profil
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice inscrite |
| **Je veux** | renseigner mes informations de profil (prénom, date de naissance, ville) |
| **Afin de** | personnaliser mon expérience |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | prénom, date de naissance (consentement explicite), ville (optionnel) |
| **Critères d'acceptation** | (1) Tous les champs sont facultatifs sauf le prénom ; (2) Information claire sur l'utilisation de chaque donnée ; (3) Possibilité de modifier à tout moment ; (4) Pas de profilage involontaire |
| **Dépendances** | US-001 |

### US-008 — Sélection des styles préférés
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | sélectionner mes styles préférés parmi ceux proposés |
| **Afin de** | obtenir des recommandations alignées avec mes goûts |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | référentiel de styles Fashion-Insta (chic, casual, sportwear, bohème, streetwear...), sélection utilisatrice |
| **Critères d'acceptation** | (1) Affichage grille visuelle (image illustrative par style) ; (2) Sélection multiple (3-7 styles recommandés) ; (3) Modifiable à tout moment ; (4) Onboarding ludique |
| **Dépendances** | US-007 |

### US-009 — Référencement des marques favorites
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | sélectionner mes marques favorites parmi celles vendues par Fashion-Insta |
| **Afin de** | recevoir des recommandations issues des marques que j'aime |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | catalogue marques (sync SI Fashion-Insta), sélection utilisatrice |
| **Critères d'acceptation** | (1) Recherche par nom de marque ; (2) Affichage logo + style dominant ; (3) Sélection multiple sans limite ; (4) Modifiable à tout moment |
| **Dépendances** | US-008 |

### US-010 — Référencement de blogs / influenceurs
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | référencer les blogs/influenceurs/sites de tendance que je suis |
| **Afin de** | recevoir des recommandations inspirées de leurs publications |
| **MoSCoW** | S |
| **Pondération** | 8 |
| **Données nécessaires** | annuaire d'influenceurs partenaires Fashion-Insta, URL externes |
| **Critères d'acceptation** | (1) Annuaire interne d'influenceurs partenaires (curated) ; (2) Ajout libre d'URL (avec modération asynchrone) ; (3) Pas de scraping non consenti ; (4) Conformité copyright |
| **Dépendances** | US-008 |

### US-011 — Saisie de mensurations
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | renseigner ma taille de vêtement (S/M/L ou 36/38/40) et ma pointure |
| **Afin de** | recevoir des recommandations en stock à ma taille |
| **MoSCoW** | M |
| **Pondération** | 3 |
| **Données nécessaires** | taille haut, taille bas, pointure |
| **Critères d'acceptation** | (1) Champs optionnels ; (2) Système métrique français + équivalence internationale ; (3) Filtrage automatique des recos par stock disponible à ma taille |
| **Dépendances** | US-007 |

---

## EPIC E3 — Garde-robe digitale

### US-012 — Prendre une photo d'un vêtement
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | prendre une photo d'un vêtement de ma garde-robe |
| **Afin de** | constituer ma collection numérique |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | accès caméra (permission), image stockée chiffrée |
| **Critères d'acceptation** | (1) Demande de permission caméra avec explication claire ; (2) Cadrage assisté (overlay guide) ; (3) Compression avant upload (≤ 1 Mo) ; (4) Photo chiffrée at-rest sur serveur EU ; (5) Information explicite "vos photos restent en France" |
| **Dépendances** | US-001 |

### US-013 — Import multiple de photos depuis la galerie
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | importer plusieurs photos depuis ma galerie en une fois |
| **Afin de** | gagner du temps lors de la constitution de ma garde-robe |
| **MoSCoW** | S |
| **Pondération** | 5 |
| **Données nécessaires** | accès galerie photos (permission limitée si possible) |
| **Critères d'acceptation** | (1) Sélection multiple (jusqu'à 20 photos) ; (2) Upload en arrière-plan ; (3) Progress bar ; (4) Permission galerie limitée sur iOS (PHPicker) et Android (Photo Picker) |
| **Dépendances** | US-012 |

### US-014 — Détection et segmentation automatique du vêtement
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | que l'application détecte automatiquement le vêtement sur ma photo et l'isole du fond |
| **Afin de** | enregistrer une image propre sans avoir à la recadrer manuellement |
| **MoSCoW** | M |
| **Pondération** | 20 |
| **Données nécessaires** | image source, modèle de segmentation (SAM ou YOLO fine-tuné fashion) self-hosté EU |
| **Critères d'acceptation** | (1) Détection ≥ 90 % en conditions normales (lumière, fond uni) ; (2) Mode manuel de fallback si l'IA échoue ; (3) Inférence locale ou serveur EU (jamais hors UE) ; (4) Latence p95 < 3 s ; (5) Indicateur de confiance affiché si bas |
| **Dépendances** | US-012, infra IA self-hosted |

### US-015 — Catégorisation du vêtement
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | catégoriser mon vêtement (haut, bas, robe, chaussures, accessoire) avec suggestion automatique |
| **Afin de** | organiser ma garde-robe et améliorer les recommandations |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | référentiel de catégories Fashion-Insta, prédiction du modèle de classification |
| **Critères d'acceptation** | (1) Catégorie pré-remplie par IA, modifiable ; (2) Taxonomie alignée avec le catalogue Fashion-Insta ; (3) Possibilité de sous-catégories (ex : T-shirt → manches courtes / longues) |
| **Dépendances** | US-014 |

### US-016 — Consultation de la garde-robe
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | consulter ma garde-robe sous forme de grille / liste |
| **Afin de** | retrouver facilement un vêtement |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | photos de garde-robe, métadonnées (catégorie, couleur, ajout date) |
| **Critères d'acceptation** | (1) Vue grille ; (2) Tri par date d'ajout / catégorie ; (3) Pagination performante ; (4) Lazy loading des images |
| **Dépendances** | US-012, US-015 |

### US-017 — Recherche / filtrage dans la garde-robe
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | filtrer ma garde-robe par catégorie, couleur, saison |
| **Afin de** | composer une tenue rapidement |
| **MoSCoW** | S |
| **Pondération** | 5 |
| **Données nécessaires** | métadonnées (couleur dominante extraite par IA, catégorie, saison) |
| **Critères d'acceptation** | (1) Filtres combinables ; (2) Extraction automatique de la couleur dominante ; (3) Reset rapide des filtres |
| **Dépendances** | US-014, US-016 |

---

## EPIC E4 — Recommandation à partir de la garde-robe

### US-018 — Recommandation à partir d'un vêtement de ma garde-robe
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | qu'à partir d'un vêtement de ma garde-robe, l'IA me propose des vêtements complémentaires du catalogue |
| **Afin de** | composer une tenue complète avec ce que j'aime déjà |
| **MoSCoW** | M |
| **Pondération** | 20 |
| **Données nécessaires** | embeddings garde-robe (FashionCLIP/DINOv2 self-hosted), catalogue Fashion-Insta avec embeddings, modèle de matching style/couleur |
| **Critères d'acceptation** | (1) Min. 5 propositions par requête ; (2) Latence p95 < 800 ms ; (3) Diversité des marques ; (4) Filtrage produits en stock à la bonne taille ; (5) Reasoning : indiquer le vêtement source de la suggestion |
| **Dépendances** | US-014, infra IA self-hosted, sync catalogue |

### US-019 — Recommandation tenue complète "outfit" à partir de la garde-robe
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | que l'IA me propose une **tenue complète** (haut + bas + chaussures + accessoires) cohérente avec mes goûts |
| **Afin de** | trouver l'inspiration pour une occasion |
| **MoSCoW** | M |
| **Pondération** | 20 |
| **Données nécessaires** | catalogue par catégorie, modèle de cohérence d'outfit |
| **Critères d'acceptation** | (1) Tenue cohérente (style + couleurs) ; (2) Mix garde-robe + catalogue (montrer ce qu'on a déjà) ; (3) Plusieurs propositions de tenues |
| **Dépendances** | US-018 |

### US-020 — Explicabilité "pourquoi cette recommandation"
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | comprendre pourquoi un vêtement m'est suggéré |
| **Afin de** | avoir confiance dans la recommandation et l'IA |
| **MoSCoW** | M |
| **Pondération** | 13 |
| **Données nécessaires** | traçabilité des facteurs de scoring (style, couleur, garde-robe source, tendance, marque) |
| **Critères d'acceptation** | (1) Texte court : "Suggéré car coordonné avec votre [vêtement X] et issu de votre marque favorite [Y]" ; (2) Au moins 2 facteurs cités ; (3) Conforme AI Act (transparence) |
| **Dépendances** | US-018 |

### US-021 — Affichage du flux de recommandations
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | consulter mes recommandations sous forme de carrousel / feed |
| **Afin de** | les parcourir rapidement |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | recommandations + images produits |
| **Critères d'acceptation** | (1) Scroll infini ; (2) Préchargement intelligent ; (3) Image, prix, marque visibles ; (4) Action rapide "ajouter au panier" / "essayer virtuellement" |
| **Dépendances** | US-018 |

### US-022 — Sauvegarde d'une recommandation en wishlist
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | enregistrer une recommandation pour y revenir plus tard |
| **Afin de** | constituer une liste de souhaits avant achat |
| **MoSCoW** | S |
| **Pondération** | 5 |
| **Données nécessaires** | wishlist utilisatrice |
| **Critères d'acceptation** | (1) Icône cœur intuitive ; (2) Onglet wishlist accessible ; (3) Notification baisse de prix (opt-in) ; (4) Suppression facile |
| **Dépendances** | US-021 |

---

## EPIC E5 — Recommandation à partir des préférences

### US-023 — Recommandation basée sur styles préférés
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | recevoir des recommandations basées sur mes styles déclarés |
| **Afin de** | découvrir des nouveautés conformes à mes goûts sans avoir photographié ma garde-robe |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | profil styles, catalogue tagué par style |
| **Critères d'acceptation** | (1) Au moins 10 recommandations par jour ; (2) Variété (pas que la même marque) ; (3) Précision @5 ≥ 0,65 |
| **Dépendances** | US-008 |

### US-024 — Recommandation basée sur marques favorites
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | recevoir des recommandations issues de mes marques favorites |
| **Afin de** | ne pas rater les nouveautés des marques que j'aime |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | catalogue par marque, ranking nouveautés |
| **Critères d'acceptation** | (1) Section dédiée "Mes marques" ; (2) Mise à jour à chaque nouvelle collection ; (3) Notification opt-in nouveautés |
| **Dépendances** | US-009 |

### US-025 — Recommandation basée sur tendances du moment
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | voir les tendances du moment au sein de l'app |
| **Afin de** | rester à la page sans naviguer ailleurs |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | flux tendances curated (par éditeur), pas de profilage tiers |
| **Critères d'acceptation** | (1) Tendances curated par l'équipe éditoriale (pas par algorithme opaque) ; (2) Source de la tendance explicite ; (3) Refresh hebdomadaire |
| **Dépendances** | back-office tendances (US-049) |

### US-026 — Recommandations mixtes (préférences + garde-robe)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | recevoir des recommandations combinant ma garde-robe et mes préférences |
| **Afin de** | maximiser la pertinence des suggestions |
| **MoSCoW** | M |
| **Pondération** | 13 |
| **Données nécessaires** | embeddings combinés, fonction de scoring multi-source |
| **Critères d'acceptation** | (1) Pondération transparente des facteurs ; (2) Diversité maintenue ; (3) Pas de bulle de filtres : 10 % d'exploration en plus des exploits |
| **Dépendances** | US-018, US-023 |

---

## EPIC E6 — Essayage virtuel 2D

### US-027 — Prendre une photo selfie pour l'essayage
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | prendre un selfie en pied pour essayer virtuellement un vêtement |
| **Afin de** | visualiser le rendu avant d'acheter |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | accès caméra avant, image stockée chiffrée EU |
| **Critères d'acceptation** | (1) Guide visuel de cadrage corps entier ; (2) Compression et chiffrement avant stockage ; (3) Information : "Cette photo reste en France et peut être supprimée à tout moment" ; (4) Option : conserver une seule photo "modèle" et la réutiliser |
| **Dépendances** | US-012 |

### US-028 — Affichage d'un vêtement recommandé sur ma photo (compositing 2D)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | voir un vêtement recommandé superposé sur ma photo |
| **Afin de** | juger du rendu |
| **MoSCoW** | M |
| **Pondération** | 50 |
| **Données nécessaires** | photo utilisatrice + image produit + masque de segmentation + paramètres de warping |
| **Critères d'acceptation** | (1) Pipeline : segmentation corps (SAM) → warping (TPS / RAFT) → blending → compositing ; (2) Latence p95 < 3 s ; (3) Inférence sur serveur EU souverain ; (4) Indicateur de confiance affiché si rendu douteux ; (5) Mode "fallback" : afficher le produit à côté si l'IA échoue |
| **Dépendances** | US-027, US-014, infra GPU EU |

### US-029 — Changer la couleur du vêtement à l'écran
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | changer la couleur du vêtement suggéré |
| **Afin de** | tester des variantes (si disponibles en stock) |
| **MoSCoW** | M |
| **Pondération** | 13 |
| **Données nécessaires** | déclinaisons couleur du produit, transfert de teinte (color transfer ou re-render) |
| **Critères d'acceptation** | (1) Sélecteur de couleurs (palette catalogue) ; (2) Aperçu en < 2 s ; (3) Affichage uniquement des couleurs en stock |
| **Dépendances** | US-028 |

### US-030 — Basculer T-shirt manches courtes ↔ manches longues
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | basculer entre variantes (manches courtes/longues, col rond/V…) |
| **Afin de** | tester différents styles d'un même modèle |
| **MoSCoW** | S |
| **Pondération** | 13 |
| **Données nécessaires** | variantes du produit dans le catalogue |
| **Critères d'acceptation** | (1) Switch rapide ; (2) Affichage des variantes disponibles uniquement ; (3) Persistance du choix dans la session |
| **Dépendances** | US-028 |

### US-031 — Sauvegarde de l'image d'essayage virtuel
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | sauvegarder le rendu d'un essayage virtuel |
| **Afin de** | comparer plusieurs tenues ou demander un avis externe |
| **MoSCoW** | C |
| **Pondération** | 5 |
| **Données nécessaires** | image composite, stockage chiffré EU ou local appareil |
| **Critères d'acceptation** | (1) Option "enregistrer en local" (préféré, pas de stockage cloud) ; (2) Pas de partage par défaut ; (3) Watermark discret "Fashion-Insta" |
| **Dépendances** | US-028 |

---

## EPIC E7 — Feedback & avis

### US-032 — Liker / Disliker une recommandation
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | exprimer un avis positif ou négatif sur une recommandation |
| **Afin de** | affiner les futures suggestions |
| **MoSCoW** | M |
| **Pondération** | 3 |
| **Données nécessaires** | utilisatrice, recommandation, valeur (like/dislike), timestamp |
| **Critères d'acceptation** | (1) Geste intuitif (swipe ou icônes) ; (2) Feedback immédiat (animation) ; (3) Boucle de feedback intégrée au ré-entraînement modèle (batch hebdomadaire) |
| **Dépendances** | US-021 |

### US-033 — Donner une note de pertinence (1-5 étoiles)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | noter la pertinence d'une recommandation de 1 à 5 étoiles |
| **Afin de** | exprimer une appréciation nuancée |
| **MoSCoW** | S |
| **Pondération** | 3 |
| **Données nécessaires** | note + commentaire optionnel |
| **Critères d'acceptation** | (1) UX rapide ; (2) Commentaire texte optionnel ; (3) Modération a posteriori si commentaire |
| **Dépendances** | US-032 |

### US-034 — Voir l'historique de mes avis
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | consulter l'historique de mes likes/dislikes |
| **Afin de** | retrouver des produits ou revenir sur un choix |
| **MoSCoW** | C |
| **Pondération** | 5 |
| **Données nécessaires** | historique feedback utilisatrice |
| **Critères d'acceptation** | (1) Tri chronologique ; (2) Filtre like/dislike ; (3) Possibilité d'annuler un dislike |
| **Dépendances** | US-032 |

---

## EPIC E8 — Tunnel d'achat

### US-035 — Ajouter un produit au panier
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | ajouter un produit (depuis fiche, reco ou wishlist) à mon panier |
| **Afin de** | regrouper mes achats |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | panier utilisatrice, produit (ID, taille, couleur, quantité), stock temps réel |
| **Critères d'acceptation** | (1) Vérification du stock à l'ajout ; (2) Choix taille obligatoire ; (3) Animation de confirmation ; (4) Panier persisté serveur |
| **Dépendances** | US-018 ou US-023 |

### US-036 — Consulter le panier
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | consulter le contenu de mon panier |
| **Afin de** | vérifier mes choix avant validation |
| **MoSCoW** | M |
| **Pondération** | 3 |
| **Données nécessaires** | panier |
| **Critères d'acceptation** | (1) Récap clair (image, marque, taille, couleur, prix) ; (2) Total visible en permanence ; (3) Indicateur frais de port estimés |
| **Dépendances** | US-035 |

### US-037 — Modifier le panier
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | modifier les quantités ou supprimer des articles |
| **Afin de** | ajuster ma commande |
| **MoSCoW** | M |
| **Pondération** | 3 |
| **Données nécessaires** | panier |
| **Critères d'acceptation** | (1) Incrément/décrément quantité ; (2) Confirmation suppression ; (3) Mise à jour totale en temps réel |
| **Dépendances** | US-036 |

### US-038 — Choix du mode et de l'adresse de livraison
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | choisir le mode de livraison (standard, express, point relais) et l'adresse |
| **Afin de** | recevoir ma commande comme je le souhaite |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | adresse(s) utilisatrice, modes de livraison disponibles, frais |
| **Critères d'acceptation** | (1) Carnet d'adresses utilisatrice ; (2) Validation autocomplétion d'adresse ; (3) Estimation de délai par mode |
| **Dépendances** | US-036 |

### US-039 — Paiement bancaire
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | régler ma commande par CB, Apple Pay ou Google Pay |
| **Afin de** | finaliser mon achat en sécurité |
| **MoSCoW** | M |
| **Pondération** | 13 |
| **Données nécessaires** | intégration PSP certifié PCI-DSS (Stripe / Adyen / PayPlug), token de paiement |
| **Critères d'acceptation** | (1) PSP certifié PCI-DSS ; (2) Pas de stockage des numéros CB côté Fashion-Insta ; (3) 3D-Secure 2 obligatoire ; (4) Apple Pay + Google Pay disponibles |
| **Dépendances** | US-038 |

### US-040 — Confirmation et suivi de commande
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | recevoir confirmation et pouvoir suivre l'avancement de ma commande |
| **Afin de** | savoir où en est ma livraison |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | commande, statuts (validée, préparée, expédiée, livrée), tracking transporteur |
| **Critères d'acceptation** | (1) Email + push notif à chaque étape ; (2) Numéro de suivi cliquable ; (3) Historique des commandes accessible |
| **Dépendances** | US-039 |

### US-041 — Annulation de commande dans un délai
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | annuler ma commande avant expédition |
| **Afin de** | corriger une erreur ou changer d'avis |
| **MoSCoW** | S |
| **Pondération** | 8 |
| **Données nécessaires** | statut commande, intégration logistique |
| **Critères d'acceptation** | (1) Possible tant que statut ≠ "expédiée" ; (2) Remboursement automatique sous 14 jours ; (3) Email de confirmation |
| **Dépendances** | US-040 |

---

## EPIC E9 — Gestion RGPD utilisateur

> ⚠️ **Cet epic est central pour notre positionnement de différenciation "Confiance & RGPD-by-design".** Toutes les stories sont Must Have.

### US-042 — Consentement RGPD explicite à l'inscription
| Champ | Valeur |
|---|---|
| **En tant que** | Visiteur s'inscrivant |
| **Je veux** | comprendre clairement quelles données seront collectées et donner mon consentement éclairé |
| **Afin de** | exercer mon droit à l'information et au consentement libre |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | référentiel des finalités, traçabilité du consentement (horodatage, version CGU/PdC) |
| **Critères d'acceptation** | (1) Cases **non pré-cochées** (jurisprudence Planet49) ; (2) Granularité par finalité (recommandation IA, marketing, partage influenceurs) ; (3) Lien direct vers politique de confidentialité (court + lisible) ; (4) Consentement re-demandé en cas de changement majeur |
| **Dépendances** | US-001 |

### US-043 — Désinscription du service de recommandation (sans suppression compte)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | désactiver les recommandations IA tout en gardant mon compte |
| **Afin de** | continuer à acheter sans profilage |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | flag opt-out IA |
| **Critères d'acceptation** | (1) Bouton clair dans paramètres ; (2) Effet immédiat ; (3) Confirmation de la suppression des données de profilage liées ; (4) App reste utilisable en mode "catalogue simple" |
| **Dépendances** | US-001 |

### US-044 — Accès à toutes mes données personnelles (export portabilité)
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | exporter toutes mes données personnelles dans un format lisible |
| **Afin de** | exercer mon droit d'accès et de portabilité (RGPD art. 15 & 20) |
| **MoSCoW** | M |
| **Pondération** | 13 |
| **Données nécessaires** | toutes les tables liées à l'utilisatrice, format ZIP (JSON + médias) |
| **Critères d'acceptation** | (1) Bouton dédié dans paramètres ; (2) Export généré sous 72 h ; (3) Format JSON + photos en pièces jointes ; (4) Lien de téléchargement chiffré expirant en 7 jours ; (5) Log de la demande |
| **Dépendances** | US-001 |

### US-045 — Modification des données personnelles
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | modifier mes données personnelles (profil, préférences, photos) |
| **Afin de** | exercer mon droit de rectification (RGPD art. 16) |
| **MoSCoW** | M |
| **Pondération** | 5 |
| **Données nécessaires** | toutes les données modifiables |
| **Critères d'acceptation** | (1) Toutes les données déclaratives modifiables ; (2) Photo de garde-robe supprimable individuellement ; (3) Propagation immédiate aux modèles (suppression des embeddings associés) |
| **Dépendances** | US-007, US-012 |

### US-046 — Suppression de toutes mes données personnelles
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | supprimer toutes mes données personnelles et fermer mon compte |
| **Afin de** | exercer mon droit à l'effacement (RGPD art. 17) |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | toutes les données utilisatrice + dérivées (embeddings, logs) |
| **Critères d'acceptation** | (1) Confirmation forte (double validation) ; (2) Suppression sous 30 jours max ; (3) Anonymisation des logs au lieu de suppression si obligation légale (commandes payées) ; (4) Email de confirmation post-suppression |
| **Dépendances** | US-044 |

### US-047 — Paramétrage de la durée de conservation des photos
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | choisir la durée de conservation de mes photos (30j, 90j, 1 an, indéfini) |
| **Afin de** | maîtriser combien de temps mes données sont stockées |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | préférence utilisatrice, job de purge planifié |
| **Critères d'acceptation** | (1) Choix dès l'onboarding (proposition par défaut conservative : 90 jours) ; (2) Modifiable à tout moment ; (3) Purge effective dans les 24 h du seuil ; (4) Notification 7 jours avant purge |
| **Dépendances** | US-012 |

### US-048 — Purge automatique en cas d'inactivité prolongée
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice inactive |
| **Je veux** | que mes données soient automatiquement purgées après un long délai d'inactivité |
| **Afin de** | ne pas conserver mes données indéfiniment |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | log de dernière activité, job de purge |
| **Critères d'acceptation** | (1) Seuil par défaut : 24 mois d'inactivité ; (2) Email d'alerte 60, 30, 7 jours avant ; (3) Réactivation possible avant purge ; (4) Conformité à la recommandation CNIL ; (5) Logs anonymisés conservés si nécessaire (comptabilité) |
| **Dépendances** | US-001 |

### US-049 — Tableau de bord de transparence
| Champ | Valeur |
|---|---|
| **En tant que** | Utilisatrice |
| **Je veux** | voir un tableau de bord qui m'indique quelles de mes données sont utilisées et comment |
| **Afin de** | comprendre ce qui m'est fait |
| **MoSCoW** | S |
| **Pondération** | 5 |
| **Données nécessaires** | mapping {donnée → finalité → traitement} |
| **Critères d'acceptation** | (1) Vue claire par finalité (recommandation IA, fidélité, paiement) ; (2) Pour chaque finalité : données utilisées + durée + base légale ; (3) Lien vers les paramètres correspondants |
| **Dépendances** | US-042 |

---

## EPIC E10 — Back-office & administration

### US-050 — Authentification administrateur (MFA)
| Champ | Valeur |
|---|---|
| **En tant que** | Administrateur Fashion-Insta |
| **Je veux** | me connecter au back-office avec MFA obligatoire |
| **Afin de** | sécuriser les accès aux données utilisatrices |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | comptes admin, MFA (TOTP / clé U2F) |
| **Critères d'acceptation** | (1) MFA obligatoire ; (2) Rôles RBAC (admin, support, DPO, éditeur) ; (3) Logs d'accès complets ; (4) Pas d'accès aux photos brutes des utilisatrices sans justification + log |
| **Dépendances** | — |

### US-051 — Tableau de bord de pilotage produit (KPI)
| Champ | Valeur |
|---|---|
| **En tant que** | Chef de projet / sponsor |
| **Je veux** | consulter un tableau de bord des KPI produit et IA |
| **Afin de** | piloter le succès du projet |
| **MoSCoW** | M |
| **Pondération** | 13 |
| **Données nécessaires** | métriques agrégées anonymisées |
| **Critères d'acceptation** | (1) MAU, rétention, conversion, AOV, CTR recos, precision@5 ; (2) Données anonymisées (aucune donnée individuelle) ; (3) Filtrage par période |
| **Dépendances** | US-001, US-018, US-035, etc. |

### US-052 — Gestion des demandes RGPD (back-office DPO)
| Champ | Valeur |
|---|---|
| **En tant que** | DPO |
| **Je veux** | un outil pour traiter les demandes RGPD entrantes |
| **Afin de** | respecter les délais légaux (1 mois max, prolongeable 2 mois) |
| **MoSCoW** | M |
| **Pondération** | 8 |
| **Données nécessaires** | demandes utilisatrices (accès, rectification, effacement, opposition) |
| **Critères d'acceptation** | (1) File d'attente avec SLA ; (2) Traçabilité complète des actions ; (3) Export PDF de la réponse ; (4) Alertes avant échéance |
| **Dépendances** | US-044, US-046 |

### US-053 — Modération des contenus signalés (commentaires, avis, URL externes)
| Champ | Valeur |
|---|---|
| **En tant que** | Modérateur |
| **Je veux** | examiner et traiter les contenus signalés |
| **Afin de** | maintenir la qualité de la plateforme |
| **MoSCoW** | S |
| **Pondération** | 5 |
| **Données nécessaires** | signalements utilisateurs, contenu objet |
| **Critères d'acceptation** | (1) File de modération ; (2) Décision (valider / supprimer / bannir) ; (3) Notification utilisateur(rice) signalée si suppression ; (4) Conservation 90 jours pour audit |
| **Dépendances** | US-050 |

---

## Roadmap de sprints proposée

> **Synchro avec [`05-planning-sprints.md`](./05-planning-sprints.md)** — capacité estimée 30 pts/sprint × ~12 sprints.

| Sprint | Période | Objectif principal | User stories cibles | Points |
|---|---|---|---|---|
| S0 | M0 | Cadrage, archi, design system, onboarding équipe | — | — |
| S1 | M1 | Compte + onboarding | US-001 à US-005, US-007 | 22 |
| S2 | M1.5 | Préférences + RGPD socle | US-008 à US-011, US-042, US-043 | 26 |
| S3 | M2 | Garde-robe + segmentation IA | US-012, US-013, US-014 | 33 |
| S4 | M2.5 | Garde-robe suite + catalogue | US-015, US-016, US-017, US-024 | 23 |
| S5 | M3 | Recommandations préférences | US-023, US-025, US-026 | 29 |
| S6 | M3.5 | Recommandation par garde-robe | US-018, US-020, US-021 | 41 |
| S7 | M4 | Outfit + wishlist + feedback | US-019, US-022, US-032, US-033 | 31 |
| S8 | M4.5 | Essayage virtuel (clé du MVP) | US-027, US-028 | 58 |
| S9 | M5 | Essayage suite + variantes | US-029, US-030 | 26 |
| S10 | M5.5 | Tunnel d'achat | US-035 à US-038 | 19 |
| S11 | M5.7 | Paiement + tracking | US-039, US-040 | 21 |
| S12 | M6 | RGPD complet + back-office + hardening | US-044 à US-049, US-050 à US-052 | 56 |

**Stretch (S/C) glissés en post-MVP si nécessaire :** US-006, US-031, US-034, US-041, US-053.

---

## Synthèse

- **53 user stories** réparties en **10 epics**
- **444 points** de complexité estimés
- **Capacité équipe** ≈ 37 pts/sprint × 12 sprints = 444 points → en tension, MoSCoW strict pour absorber les aléas (US-006, US-031, US-034, US-041, US-053 sont déjà glissés en S/C pour donner de la marge)
- **Couverture des besoins métiers** (cf. expression des besoins Fashion-Insta) : ✅ 100 %
- **Couverture RGPD** : ✅ Tous les droits utilisateurs implémentés en Must Have

---

## Annexe — Export Excel

Le backlog complet est également disponible dans [`livrables/backlog-fashion-insta.xlsx`](../livrables/backlog-fashion-insta.xlsx) (2 onglets : Backlog, Synthèse Epics).

L'onglet **Backlog** reprend les **6 colonnes du template fourni** à l'identique (Titre, En tant que, Je veux…, …afin de…, Pondération, Données nécessaires) et y ajoute **3 colonnes** utiles à la priorisation et au pilotage : **MoSCoW**, **Sprint cible**, **Critères d'acceptation**. Le présent document Markdown conserve, lui, le détail complet (epic, dépendances story par story) pour la lecture humaine.

Pour régénérer le fichier Excel à partir de la source Python :

```bash
python scripts/generate_backlog_xlsx.py
```

Le script `scripts/generate_backlog_xlsx.py` est la source de vérité pour le contenu structuré (priorisation, pondération, dépendances) ; ce fichier Markdown reste la source narrative pour la lecture humaine.
