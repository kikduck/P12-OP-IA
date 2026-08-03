# Backlog produit — Fashion-Insta (POC)

> **Version :** 2.0 — POC recadré
> **Format :** user stories regroupées par **use case**
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md)
> **Export Excel :** [`livrables/backlog-fashion-insta.xlsx`](../livrables/backlog-fashion-insta.xlsx)

---

## Démarche de recueil des besoins

Avant d'écrire le backlog, les besoins métiers ont été recueillis puis formalisés :

| Étape | Comment | Résultat |
|---|---|---|
| **1. Atelier de cadrage** | Atelier / brainstorming avec le métier (équipe Fashion-Insta) pour exprimer les attentes | **Document d'expression des besoins** (brief) |
| **2. Récupération du brief** | Le document d'expression des besoins issu de l'atelier a été **récupéré et relu** | Liste des fonctionnalités attendues |
| **3. Vérification de la compréhension** | Reformulation des besoins, questions de clarification, validation avec le PO/métier | Besoins **compris et partagés** |
| **4. Formalisation** | Traduction des besoins en **use cases** puis en **user stories** priorisées | Le présent backlog |

> En clair : on part du **document d'expression des besoins** (réalisé en atelier), on s'assure de l'avoir bien compris, puis on le transforme en user stories estimées et priorisées.

---

## Méthodologie

### Format des user stories

> **En tant que** [persona] **je veux** [action] **afin de** [bénéfice]

### Priorisation MoSCoW

| Code | Signification | Inclusion |
|---|---|---|
| **M** | Must Have | Cœur du POC — non négociable |
| **S** | Should Have | Important, livré si capacité disponible |
| **C** | Could Have | Optionnel |

### Pondération (Fibonacci)

Échelle relative `1, 3, 5, 8, 13, 20` (du plus simple au plus complexe / IA riche).

### Definition of Ready / Definition of Done (rappel)

- **DoR** : format respecté, critères d'acceptation rédigés, pondération estimée, données identifiées, conformité RGPD validée si données sensibles.
- **DoD** : critères d'acceptation passants, code revu, testé, sans régression, validé par le Product Owner.

---

## Vue d'ensemble — Use cases

Le backlog est volontairement **global** (logique POC) : 8 use cases, 16 user stories, 136 points.

| Use case | Domaine | # Stories | Points | Priorité |
|---|---|---|---|---|
| **UC1** | Compte & connexion | 2 | 8 | MUST |
| **UC2** | Profil & préférences | 2 | 8 | MUST / Should |
| **UC3** | Garde-robe + recommandation + essayage 2D *(cœur IA)* | 5 | 62 | MUST / Should |
| **UC4** | Recommandation par préférences | 1 | 8 | MUST |
| **UC5** | Gestion des données personnelles (RGPD) | 3 | 26 | MUST |
| **UC6** | Avis / feedback | 1 | 3 | Should |
| **UC7** | Tunnel d'achat + paiement | 1 | 13 | Should |
| **UC8** | Back-office & administration | 1 | 8 | Could |
| **TOTAL** | | **16** | **136** | 11 Must / 4 Should / 1 Could |

---

## UC1 — Compte & connexion

### US-01 — Création de compte (M, 5)
**En tant que** visiteuse, **je veux** créer un compte avec mon email et un mot de passe, **afin d'**accéder aux fonctionnalités personnalisées.
**Critères :** email unique ; mot de passe robuste ; case RGPD non pré-cochée ; email de confirmation.

### US-02 — Connexion & récupération du mot de passe (M, 3)
**En tant qu'**utilisatrice inscrite, **je veux** me connecter et réinitialiser mon mot de passe si besoin, **afin d'**accéder à mon espace en sécurité.
**Critères :** connexion par token (JWT) ; blocage après plusieurs échecs ; lien de réinitialisation à durée limitée.

---

## UC2 — Profil & préférences

### US-03 — Styles & marques préférés (M, 5)
**En tant qu'**utilisatrice, **je veux** renseigner mes styles et marques favorites, **afin d'**obtenir des recommandations alignées avec mes goûts.
**Critères :** sélection multiple visuelle ; modifiable à tout moment ; alimente le moteur de recommandation.

### US-04 — Sources d'inspiration & tendances (S, 3)
**En tant qu'**utilisatrice, **je veux** référencer des blogs/influenceurs et voir les tendances, **afin de** découvrir des nouveautés.
**Critères :** annuaire interne d'influenceurs ; tendances éditoriales (pas de profilage tiers) ; refresh régulier.

---

## UC3 — Garde-robe + recommandation + essayage 2D *(cœur IA)*

### US-05 — Constituer ma garde-robe (photos) (M, 8)
**En tant qu'**utilisatrice, **je veux** photographier mes vêtements et constituer ma collection, **afin de** préparer des recommandations basées sur ce que je possède.
**Critères :** permission expliquée ; compression ; chiffrement at-rest en région UE (Blob Storage) ; info « photos hébergées en UE ».

### US-06 — Détection & catégorisation automatique (IA) (M, 13)
**En tant qu'**utilisatrice, **je veux** que l'app isole et catégorise automatiquement mon vêtement, **afin d'**enregistrer une garde-robe propre sans saisie manuelle.
**Critères :** détection fiable en conditions normales (Azure AI Vision) ; catégorie modifiable ; fallback manuel ; inférence en région UE.

### US-07 — Recommandation à partir de ma garde-robe (M, 13)
**En tant qu'**utilisatrice, **je veux** que l'IA propose des vêtements complémentaires du catalogue, **afin de** composer une tenue avec ce que j'aime déjà.
**Critères :** ≥ 5 propositions pertinentes ; filtre stock/taille ; le vêtement à l'origine de la suggestion est indiqué (explicabilité).

### US-08 — Essayage virtuel 2D (M, 20)
**En tant qu'**utilisatrice, **je veux** voir un vêtement recommandé superposé sur ma photo, **afin de** juger du rendu avant d'acheter.
**Critères :** compositing 2D (Azure ML) ; rendu en quelques secondes ; inférence en région UE ; fallback affichage côte à côte si échec.

### US-09 — Changer la couleur / la variante (S, 8)
**En tant qu'**utilisatrice, **je veux** changer la couleur ou la variante du vêtement essayé, **afin de** tester des options disponibles en stock.
**Critères :** sélecteur de couleurs du catalogue ; variantes en stock uniquement ; aperçu rapide.

---

## UC4 — Recommandation par préférences

### US-10 — Recommandation par préférences & tendances (M, 8)
**En tant qu'**utilisatrice, **je veux** des recommandations basées sur mes styles, marques et tendances, **afin de** découvrir des nouveautés sans avoir photographié ma garde-robe.
**Critères :** recommandations variées ; precision@5 ≥ 0,60 ; section « mes marques » ; tendances curated.

---

## UC5 — Gestion des données personnelles (RGPD)

### US-11 — Consentement & durée de conservation (M, 8)
**En tant que** visiteuse/utilisatrice, **je veux** donner un consentement éclairé et choisir la durée de conservation de mes photos, **afin de** garder la maîtrise de mes données dès le départ.
**Critères :** cases non pré-cochées ; consentement par finalité ; durée paramétrable (défaut 90j) ; politique de confidentialité claire.

### US-12 — Accès, modification & suppression (M, 13)
**En tant qu'**utilisatrice, **je veux** consulter, modifier et supprimer mes données personnelles, **afin d'**exercer mes droits RGPD (accès, rectification, effacement, portabilité).
**Critères :** export lisible ; modification/suppression de photos ; effacement complet du compte ; suppression des données dérivées (embeddings).

### US-13 — Purge automatique en cas d'inactivité (M, 5)
**En tant qu'**utilisatrice inactive, **je veux** que mes données soient purgées après une longue inactivité, **afin de** ne pas les conserver indéfiniment.
**Critères :** seuil d'inactivité défini ; e-mails d'alerte avant purge ; réactivation possible avant échéance.

---

## UC6 — Avis / feedback *(option)*

### US-14 — Avis sur une recommandation (like / note) (S, 3)
**En tant qu'**utilisatrice, **je veux** liker/disliker ou noter une recommandation, **afin d'**affiner les futures suggestions.
**Critères :** geste simple ; feedback immédiat ; utilisé pour améliorer le modèle.

---

## UC7 — Tunnel d'achat + paiement *(option)*

### US-15 — Panier, commande & paiement (S, 13)
**En tant qu'**utilisatrice, **je veux** ajouter au panier, choisir la livraison et payer, **afin de** finaliser mon achat dans l'application.
**Critères :** panier persistant ; choix de livraison ; paiement via PSP certifié PCI-DSS (pas de stockage CB) ; confirmation & suivi.

---

## UC8 — Back-office & administration *(option)*

### US-16 — Back-office admin (KPI + demandes RGPD) (C, 8)
**En tant qu'**administrateur/DPO, **je veux** administrer la plateforme, suivre les KPI et traiter les demandes RGPD, **afin de** piloter le POC et respecter les obligations légales.
**Critères :** accès sécurisé MFA + RBAC ; tableau de bord KPI anonymisé ; suivi des demandes RGPD avec délais.

---

## Roadmap de sprints proposée (POC)

> Synchro avec [`05-planning-sprints.md`](./05-planning-sprints.md) — POC ~6 sprints de 2 semaines.

| Sprint | Objectif | User stories | Points |
|---|---|---|---|
| S0 | Setup (archi Azure, CI/CD, design) | — | — |
| S1 | Compte + préférences + consentement | US-01, US-02, US-03, US-11 | 21 |
| S2 | Garde-robe + IA segmentation | US-05, US-06 | 21 |
| S3 | Recommandations | US-07, US-10 | 21 |
| S4 | Essayage virtuel 2D | US-08, US-09 | 28 |
| S5 | RGPD complet + feedback | US-12, US-13, US-14 | 21 |
| S6 | Options (tendances, achat, back-office) | US-04, US-15, US-16 | 24 |

---

## Synthèse

- **16 user stories** réparties en **8 use cases**, **136 points**.
- **Couverture des besoins métiers** (expression des besoins Fashion-Insta) : ✅ complète.
- **Couverture RGPD** : ✅ consentement, accès, rectification, effacement, conservation, purge.

Le fichier [`livrables/backlog-fashion-insta.xlsx`](../livrables/backlog-fashion-insta.xlsx) reprend les **6 colonnes du template fourni** (Titre, En tant que, Je veux…, …afin de…, Pondération, Données nécessaires) + 3 colonnes de pilotage (MoSCoW, Sprint cible, Critères d'acceptation).

Régénération : `python scripts/generate_backlog_xlsx.py`
