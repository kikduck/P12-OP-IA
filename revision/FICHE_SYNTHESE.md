# Fiche Synthèse — Cadrage du projet IA Fashion-Insta (P12)

Ce document synthétise l'ensemble du projet : du besoin métier au plan de lancement du POC. Il est structuré pour servir de base à la soutenance (équivalent de la « fiche technique » du P10, adapté à un projet de cadrage).

---

## 1. Mission & problématique

**Mission :** en tant qu'AI Engineer chez Fashion-Insta (groupe de mode multimarque), cadrer le projet d'application mobile de **recommandation vestimentaire par IA** : reco à partir de la garde-robe photographiée + des préférences, essayage virtuel, e-commerce, dans un strict respect du RGPD.

**Problématique retenue :** *peut-on prouver, via un POC de ~3 mois et ~50 k€, qu'une recommandation IA basée sur la garde-robe et un essayage virtuel apportent de la valeur, dans un cadre RGPD ?*

**Les 5 constats du brief** (à connaître par cœur — ils justifient tout le cadrage) :
1. Data Scientist **junior**, appuyé par un sous-traitant → risque R2, TJM différenciés, transfert de compétences.
2. **Délais courts** : un concurrent prépare la même app → risque R8, périmètre MUST resserré.
3. Développeurs mobiles **partagés** sur une autre app urgente → risque R1, jours dédiés négociés.
4. Les images sont des **données personnelles sensibles** → risque R3, AIPD, hébergement UE.
5. La **sécurité des données** conditionne la confiance des clientes → RGPD-by-design comme axe de différenciation.

---

## 2. Démarche de cadrage (la méthode, de bout en bout)

| Étape | Ce qui a été fait | Livrable |
|---|---|---|
| 1. Recueil des besoins | Atelier métier (Alicia) → document d'expression des besoins → reformulation → validation | — |
| 2. Vision & périmètre | Vision produit, persona (Léa, 32 ans), 8 use cases, MoSCoW, hors-périmètre explicite | Note de cadrage |
| 3. Formalisation | 16 user stories estimées (Fibonacci) avec critères d'acceptation, DoR/DoD | **Backlog (livrable 1)** |
| 4. Organisation | Parties prenantes, matrice influence×intérêt, RACI 12 activités, gouvernance (COPIL) | Doc parties prenantes |
| 5. Dimensionnement | Chiffrage **par use case** au **TJM** + stack Azure UE + 20 %/an maintenance + rentabilité | **Tableur (livrable 2)** — bloc 1 |
| 6. Conformité | Registre CNIL 5 traitements, 2 AIPD, charte éthique, AI Act | **Tableur** — bloc 2 |
| 7. Risques | 10 risques cotés I×P, plans d'action top 4, focus données perso | **Tableur** — bloc 3 |
| 8. Planification | Scrum : S0 + 6 sprints, 5 jalons, vélocité ~22, burndown | Doc planning |
| 9. Communication | Support de soutenance 29 slides organisé par compétence | **Présentation (livrable 3)** |

> Fil conducteur à vendre en soutenance : la **traçabilité** — chaque besoin devient une story, chaque story a un coût, un sprint et, si besoin, un risque et un traitement RGPD associés.

---

## 3. Le produit cadré

### Use cases (périmètre POC = les 5 MUST)

| UC | Contenu | Priorité | Points | Coût RH |
|---|---|---|---:|---:|
| UC1 | Compte & connexion | Must | 8 | 3 300 € |
| UC2 | Profil & préférences | Must/Should | 8 | 3 150 € |
| **UC3** | **Garde-robe + reco + essayage 2D (cœur IA)** | Must/Should | **62** | **24 000 €** |
| UC4 | Reco par préférences | Must | 8 | 4 200 € |
| UC5 | Gestion données personnelles (RGPD) | Must | 26 | 3 450 € |
| UC6 | Avis / feedback | Should | 3 | 1 800 € |
| UC7 | Tunnel d'achat + paiement | Should | 13 | 5 400 € |
| UC8 | Back-office admin | Could | 8 | 2 700 € |
| — | Transverse (PO, archi, tests, déploiement) | — | — | 9 150 € |

**Hors périmètre POC :** essayage génératif (diffusion), fonctions sociales, homme/enfant, marketplace, stockage hors UE.

### Objectifs SMART du POC

- Démo de bout en bout UC1→UC5 à M+3.
- Reco : **precision@5 ≥ 0,60** (≥ 3 propositions pertinentes sur 5) ; latence < 1,5 s.
- Essayage 2D : convaincant pour **≥ 70 %** d'un panel ; latence < 4 s.
- RGPD validé par le DPO **avant** la démo ; budget MUST ≤ ~50 k€.

---

## 4. Les briques IA (savoir les expliquer simplement)

| Brique | Comment ça marche | Service |
|---|---|---|
| **Détection / catégorisation** | La photo est analysée ; le vêtement est isolé (**segmentation**) et classé (robe, t-shirt…) | Azure AI Vision |
| **Recommandation garde-robe** | Chaque vêtement devient un **embedding** (vecteur de nombres) ; on propose les articles du catalogue dont les vecteurs sont **proches** de ceux de la garde-robe | Azure ML |
| **Recommandation préférences** | Filtrage sur styles/marques déclarés + tendances éditoriales (pas de profilage tiers) | Backend |
| **Essayage virtuel 2D** | **Compositing** : superposer l'image détourée du vêtement sur la photo de l'utilisatrice (≠ IA générative, hors POC) | Azure ML (GPU à la demande) |

⚠️ Point souvent challengé : les **embeddings sont des données personnelles dérivées** → ils sont supprimés lors de l'effacement du compte (US-12).

---

## 5. Dimensionnement (C3)

### Équipe & TJM (€ HT/j)

PO **600** · DS junior **400** · Sous-traitant DS senior **800** · Dev **450** · UX **450** · DPO **600** (ponctuel).
Chiffrage = **jours-homme × TJM**, use case par use case (détail : Q18 de la fiche Q&A — UC3 : 18j×400 + 12j×800 + 12j×450 + 4j×450 = 24 k€).

### Stack Azure (région France Central — UE)

App Service (backend) · PostgreSQL (données) · Blob Storage chiffré (photos) · AI Vision (détection) · Azure ML + GPU à la demande (segmentation, embeddings, essayage) · Key Vault + Application Insights.
**Impact environnemental** : juste dimensionnement (pay-as-you-go, GPU éteints entre usages, purge 90 j, datacenters FR peu carbonés).

### Budget

| Poste | Montant |
|---|---:|
| RH MUST | 47 250 € |
| Azure (3 mois) | ~1 520 € |
| **Build MUST** | **~49 k€** (48 770 €) |
| Maintenance (20 %/an) | ~10 k€ |
| **Coût total an 1 (MUST)** | **~59 k€** (58 524 €) |
| Options UC6-8 | +10,3 k€ (build complet ~60 k€) |

### Rentabilité

10 000 MAU × 2,5 % conversion = 250 commandes/mois × 70 € panier = 17 500 € CA × 40 % marge = **7 000 €/mois** → point mort **~8,4 mois** (sensibilité : 2 % → 10,5 mois ; 3 % → 7 mois).
**Projection 3 ans** (conversion 2 % → 2,5 % → 3 %) : an 3 cumulé = **~78 k€ de coûts vs ~252 k€ de marge** — hypothèse de passage à l'échelle assumée, graphique dans le tableur.

---

## 6. Conformité (C4)

- **Registre CNIL (art. 30)** : 5 traitements — T1 comptes (contrat), **T2 reco photos (consentement, IA, AIPD)**, **T3 essayage selfie (consentement, IA, AIPD)**, T4 reco préférences (consentement), T5 achat *(option, contrat)*.
- **AIPD (art. 35)** : T2 et T3 seulement (cumul images de personnes + IA + profilage). Conclusion : risque résiduel **acceptable**. Mesure clé T3 : rendu stocké **en local** par défaut.
- **Droits (UC5)** : accès, rectification, effacement (embeddings inclus), portabilité, retrait par finalité ; conservation paramétrable (défaut **90 j**) + purge auto ; case **jamais pré-cochée**.
- **Sécurité** : AES-256 at-rest, TLS 1.3, RBAC, MFA admin, journalisation, pas de données réelles en test, DPA signé avec Microsoft. Fuite → **CNIL < 72 h**.
- **AI Act** : classification **risque limité** → transparence (IA déclarée, essayage marqué « simulation », model cards).
- **Éthique** : charte 6 principes (non-manipulation, équité, transparence, supervision humaine, confidentialité, bien-être).

---

## 7. Pilotage (C5)

- **Scrum** : S0 setup + **6 sprints × 2 semaines** (~3 mois), vélocité cible **~22 pts** (136 à livrer).
- **Sprints** : S1 compte/consentement (21) · S2 garde-robe + IA (21) · S3 recommandations (21) · **S4 essayage — critique (28)** · S5 RGPD complet (21) · S6 options (24).
- **Jalons** : J0 go POC → J1 archi → J2 cœur IA (fin S4) → J3 validation DPO (fin S5) → J4 démo + go/no-go.
- **Cérémonies** : planning, daily 15 min, review (démo à Alicia), rétro, COPIL mensuel (sponsor + DPO).
- **Indicateurs** : vélocité, **burndown chart**, % MUST livrés, precision@5, latence, validation DPO.
- **Capacité** : vélocité prudente = buffer ; si retard → les Should/Could de S6 glissent hors POC (MUST protégé).

---

## 8. Risques (C1)

Méthode : facteur → événement → conséquence → **Impact (0-3) × Probabilité (0-3)** = criticité (6 = élevé, 9 = critique) → actions préventives/correctives. Revue à chaque sprint review, remontée COPIL.

| Niveau | Risques |
|---|---|
| 🟠 Élevés (crit. 6) | **R1** équipe mobile partagée · **R2** DS junior/sous-traitant · **R3** fuite photos · **R8** concurrent plus rapide |
| 🟡 Moyens (crit. 4) | R4 reco peu pertinente · R5 essayage peu réaliste · R6 onboarding intrusif · R7 budget · R9 non-conformité · R10 vulnérabilité |

Les 4 élevés = les 4 constats projet du brief (cohérence à souligner). Données perso = R3/R9/R10, maintenues « moyennes » par l'investissement préventif.

---

## 9. Résumé express

- **Livrables déposés** : backlog xlsx · tableur unique 17 onglets (dimensionnement + registre CNIL + risques) · présentation 29 slides.
- **La ligne du POC** : 8 UC → 16 US → 136 pts → 6 sprints → ~49 k€ MUST → +20 % maint. → ~8,4 mois de point mort → 5 traitements → 2 AIPD → 10 risques.
- **Outillage projet** : Markdown + Git (conventional commits, branche par livrable), xlsx générés par **scripts Python (openpyxl) reproductibles**, slides reveal.js, Gantt/burndown Mermaid.

*Projet réalisé dans le cadre de la formation IA Engineer — OpenClassrooms. Guide mot à mot : [`GUIDE_SOUTENANCE.md`](./GUIDE_SOUTENANCE.md).*
