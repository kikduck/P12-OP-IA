# Fiche 02 — Fiches livrables

> Pour chaque livrable : **ce que c'est → comment il a été construit → ce qu'il prouve**. Savoir présenter chacun en ~1 minute.

---

## Livrable 1 — Backlog (`Matignon_Kilian_1_backlog_052026.xlsx`)

**Ce que c'est.** Le backlog produit : **16 user stories** réparties en **8 use cases**, **136 points**, priorisées MoSCoW (11 Must / 4 Should / 1 Could). Format du template fourni (Titre, En tant que, Je veux, Afin de, Pondération, Données nécessaires) + 3 colonnes de pilotage (MoSCoW, Sprint cible, Critères d'acceptation).

**Comment il a été construit.**
1. Atelier métier (animé par Alicia) → document d'expression des besoins.
2. Relecture, reformulation, validation de la compréhension.
3. Traduction en 8 use cases, puis en user stories estimées (Fibonacci 1-20) et priorisées.

**Structure des use cases** (à savoir redonner) :

| UC | Contenu | Stories | Points | Priorité |
|---|---|---|---|---|
| UC1 | Compte & connexion | US-01, US-02 | 8 | Must |
| UC2 | Profil & préférences | US-03, US-04 | 8 | Must/Should |
| UC3 | **Garde-robe + reco + essayage 2D (cœur IA)** | US-05 → US-09 | **62** | Must/Should |
| UC4 | Reco par préférences | US-10 | 8 | Must |
| UC5 | Données personnelles (RGPD) | US-11, US-12, US-13 | 26 | Must |
| UC6 | Avis / feedback | US-14 | 3 | Should |
| UC7 | Tunnel d'achat + paiement | US-15 | 13 | Should |
| UC8 | Back-office admin | US-16 | 8 | Could |

**Stories à connaître en détail** :
- **US-08 Essayage 2D (M, 20)** — la plus lourde ; critères : compositing Azure ML, rendu en quelques secondes, inférence UE, fallback côte à côte, image marquée « simulation ». Liée au risque R5, sprint S4.
- **US-06 Détection IA (M, 13)** — Azure AI Vision, catégorie modifiable, fallback manuel.
- **US-12 Droits RGPD (M, 13)** — accès/rectification/effacement/portabilité, y compris les **embeddings** (données dérivées).
- **US-01 Création de compte (M, 5)** — case RGPD non pré-cochée.

**Ce qu'il prouve (C2).** Besoins recueillis → compris → formalisés → priorisés → estimés → rattachés aux sprints et aux risques.

---

## Livrable 2 — Tableur unique (`Matignon_Kilian_2_tableur_052026.xlsx`, 17 onglets)

Un seul classeur, 3 blocs + sommaire :

### Bloc 1 — Dimensionnement (C3)

| Onglet | Contenu |
|---|---|
| Synthèse budget | Build MUST **48 770 €** (RH 47 250 + Azure 1 520), complet 59 070 €, maintenance 9 754 €/an, an 1 : 58 524 € |
| Détail RH par use case | Jours × TJM par profil et par UC (UC3 = 24 k€) |
| Détail Azure | 6 services, ~1 520 € sur 3 mois (GPU essayage ~500 € ponctuel) |
| Rentabilité | 250 cmd/mois × 70 € × 40 % = 7 000 €/mois → seuil **~8,4 mois** + sensibilité |
| Projection 3 ans | Conversion 2 %→2,5 %→3 %, **graphique coûts cumulés vs marge cumulée** (an 3 : ~78 k€ vs ~252 k€) |

### Bloc 2 — Registre RGPD, modèle CNIL (C4)

| Onglet | Contenu |
|---|---|
| Présentation | Organisme, DPO, cadre |
| Liste des traitements | 5 traitements avec colonne « IA ? » |
| Fiches T1 → T5 | Une fiche par traitement : finalité, base légale, données, durées, destinataires, mesures de sécurité |

- **T1** comptes (base légale : contrat) · **T2** reco photos garde-robe (**IA, AIPD**, consentement) · **T3** essayage 2D selfie (**IA, AIPD**, consentement) · **T4** reco préférences (consentement) · **T5** achat/paiement — option (contrat).

### Bloc 3 — Risques (C1) — modèle fourni

| Onglet | Contenu |
|---|---|
| Risques | 10 risques : facteur, événement, conséquence, I×P, actions préventives/correctives |
| Matrice I×P | Visualisation impact × probabilité |
| Synthèse familles | Équipe, IA/Modèle, RGPD/Légal, Adoption, Budget, Marché, Cybersécurité |
| Légende | Échelles de cotation (criticité 1-2 faible, 3-4 moyen, 6 élevé, 9 critique) |

**Les 10 risques** (à savoir citer) : R1 équipe mobile partagée (6), R2 DS junior/sous-traitant (6), R3 fuite photos (6), R8 concurrent (6) — puis R4 reco peu pertinente, R5 essayage peu réaliste, R6 onboarding intrusif, R7 dépassement budget, R9 non-conformité RGPD/AI Act, R10 vulnérabilité applicative (tous 4 = moyens).

---

## Livrable 3 — Présentation (`Matignon_Kilian_3_presentation_052026.html`)

29 slides reveal.js, organisées par compétence (C2 → C1 → C3 → C4 → C5), notes de présentateur intégrées (touche `S`). Structure détaillée : fiche 01.

---

## Documents d'appui (non déposés mais montrables)

| Document | Utilité en soutenance |
|---|---|
| `livrables/pdf/00-dossier-complet.pdf` | Le dossier de cadrage complet (7 documents), Ctrl+F pendant la discussion |
| `docs/01` note de cadrage | Vision, périmètre, SMART, gouvernance |
| `docs/02` parties prenantes | Matrice influence×intérêt, RACI 12 activités, plan de communication |
| `docs/05` planning | Gantt Mermaid, jalons, burndown |
| `scripts/*.py` | Preuve de rigueur : tous les xlsx sont **générés par scripts Python reproductibles** (openpyxl), versionnés Git |
