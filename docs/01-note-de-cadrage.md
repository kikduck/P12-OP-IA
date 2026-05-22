# Note de cadrage — Projet Fashion-Insta

> **Projet** : Application mobile de recommandation vestimentaire propulsée par l'IA
> **Sponsor** : Direction Générale du groupe Fashion-Insta
> **Chef de projet** : Kilian Matignon (AI Engineer)
> **Version** : 1.0 — 2026-05-22
> **Statut** : Validé pour démarrage du projet

---

## Synthèse exécutive

Fashion-Insta lance une **application mobile** qui combine **Computer Vision** et **moteurs de recommandation** pour proposer aux clientes des vêtements adaptés à leur garde-robe et à leurs goûts. La proposition de valeur repose sur trois piliers : (1) **recommandation personnalisée** à partir des photos de la garde-robe de l'utilisatrice, (2) **essayage virtuel 2D** permettant de visualiser un vêtement sur soi avant achat, (3) **confiance RGPD-by-design** comme axe de différenciation face à la concurrence.

Le MVP est planifié sur **6 mois** avec une approche IA **hybride souveraine** : APIs cloud pour les traitements non sensibles, modèles open source self-hostés en Union Européenne pour tout ce qui touche aux données personnelles (photos). Le projet vise une mise en production de la V1 en **Q4 2026**, avant le lancement annoncé du concurrent direct.

---

## 1. Contexte et enjeux

### 1.1 Contexte marché

Le secteur de la **mode en ligne** poursuit sa croissance (+8 % par an en France) avec un déplacement marqué vers le **m-commerce** (mobile-first). Les acteurs historiques font face à une attente forte de **personnalisation** et de **services à valeur ajoutée** au-delà du simple catalogue. L'**IA générative et la Computer Vision** sont identifiées comme des leviers majeurs : essayage virtuel, conseil styliste personnalisé, anti-retour (un vêtement bien recommandé est moins souvent retourné, ce qui a un impact direct sur la marge et l'empreinte logistique).

### 1.2 Contexte interne — Fashion-Insta

Fashion-Insta est un **groupe de mode multimarque** disposant :
- d'un catalogue produit important multi-marques,
- d'une base clients fidélisée,
- d'une équipe IT structurée mais sollicitée par d'autres projets en parallèle (notamment une autre application mobile en cours),
- d'un **Data Scientist junior** récemment recruté, qui s'appuiera sur un **sous-traitant IA expérimenté** pour les briques techniques pointues.

### 1.3 Pression concurrentielle

Un **concurrent direct** prépare une application similaire. Le **time-to-market** est donc un facteur de succès critique : être le premier à proposer ces services confère un avantage en termes de notoriété, d'acquisition d'utilisatrices et de stock d'apprentissage pour les modèles IA (effet boule de neige des données).

### 1.4 Enjeu éthique & légal

Les images personnelles (selfies, garde-robe) sont des **données personnelles sensibles**. La conformité **RGPD** et la prise en compte précoce de l'**AI Act européen** ne sont pas optionnelles : elles conditionnent la confiance des utilisatrices et donc l'adoption.

---

## 2. Vision produit

> **Fashion-Insta Mobile aide chaque cliente à composer la tenue qui lui ressemble, à partir de ce qu'elle possède déjà et de ce qu'elle aime, en respectant sa vie privée.**

### Proposition de valeur

| Pour qui | Quoi | Comment | Différence |
|---|---|---|---|
| Femmes 25-40 ans, urbaines, fashion-conscious | Une app mobile qui recommande des vêtements personnalisés et permet de les "essayer" virtuellement | À partir des photos de leur garde-robe et de leurs préférences, via une IA RGPD-by-design | Confiance et souveraineté des données : leurs photos ne quittent pas l'UE et ne sont jamais envoyées à des Big Tech |

---

## 3. Personas

### 3.1 Persona principal — Léa, 32 ans

| Caractéristique | Détail |
|---|---|
| Profil | Cadre dans une grande ville française, célibataire, vit en couple |
| Revenu | 45–60 k€/an |
| Habitudes shopping | 70 % en ligne, 30 % en magasin, budget mode ~2 000 €/an |
| Pain points | (1) Manque de temps pour faire les magasins, (2) garde-robe pleine mais "rien à se mettre", (3) achats en ligne avec essayage hasardeux → beaucoup de retours, (4) saturation de recommandations génériques sur les sites e-commerce |
| Attentes | Conseil personnalisé, gain de temps, vêtements assortis à ce qu'elle a déjà, garantie que ses photos restent privées |
| Tech | Utilisatrice avancée d'Instagram, Pinterest, applications de productivité |

### 3.2 Personas secondaires (Roadmap V1+)

- **Sarah, 26 ans** — Gen Z, sensible aux tendances, viralité réseaux sociaux
- **Camille, 42 ans** — Mère active, recherche un dressing fonctionnel + capsule wardrobe

---

## 4. Périmètre fonctionnel

### 4.1 Périmètre du MVP (6 mois)

Doit faire **MUST HAVE** :

| # | Fonctionnalité | Description courte |
|---|---|---|
| F1 | Authentification | Création de compte par email + mot de passe, connexion sécurisée |
| F2 | Profil & préférences | Saisie des styles préférés, marques favorites, blogs/influenceurs |
| F3 | Garde-robe digitale | Photographier des vêtements et constituer une collection |
| F4 | Recommandation à partir de la garde-robe | Suggestions de vêtements complémentaires à partir des photos |
| F5 | Recommandation à partir des préférences | Suggestions basées sur styles/marques/sources d'inspiration |
| F6 | Essayage virtuel 2D | Compositing 2D : afficher le vêtement suggéré sur une photo de l'utilisatrice |
| F7 | Personnalisation visuelle | Changer la couleur du vêtement suggéré, basculer T-shirt MC ↔ ML |
| F8 | Avis sur recommandations | Like / Dislike / Note → feedback loop pour le modèle |
| F9 | Tunnel d'achat | Panier, commande, choix livraison, paiement |
| F10 | Gestion RGPD utilisateur | Accès, modification, suppression des données ; choix durée conservation ; purge auto en cas d'inactivité ; désinscription des recommandations |
| F11 | Back-office produit minimal | Catalogue, stocks, marques, gestion contenus (sera principalement intégré au SI existant) |

### 4.2 Hors périmètre MVP (Roadmap V1 / V2)

| Version | Fonctionnalités envisagées |
|---|---|
| **V1** (M+9 à M+12) | Essayage virtuel **génératif** (diffusion type IDM-VTON), recommandation multi-utilisatrices (looks d'amies, communauté), intégration Pinterest/Instagram |
| **V2** (M+12+) | Conseil styliste IA conversationnel (LLM agentique), styling pour événements ("tenue pour mariage"), capsule wardrobe automatique, déclinaisons hommes & enfants, marketplace seconde main |

### 4.3 Hors scope durable (non envisagé)

- Vente d'articles hors catalogue du groupe Fashion-Insta
- Stockage des photos hors UE
- Revente de données à des tiers (engagement de différenciation)

---

## 5. Objectifs SMART

| ID | Objectif | Mesure | Échéance |
|---|---|---|---|
| O1 | Mettre en production une application mobile (iOS + Android) intégrant les fonctions F1 à F10 | Application disponible sur App Store et Google Play, taux de crash < 1 % | **M+6** (fin Q4 2026) |
| O2 | Atteindre 50 000 inscriptions actives mensuelles (MAU) à 3 mois post-lancement | Reporting analytics MAU | M+9 |
| O3 | Atteindre un Click-Through Rate (CTR) de ≥ 12 % sur les recommandations | Telemetry produit | M+9 |
| O4 | Atteindre 100 % de conformité RGPD validée par le DPO et un audit externe | Rapport d'audit | M+5 (avant mise en production) |
| O5 | Maintenir un coût d'infrastructure IA ≤ 0,15 € par utilisatrice active mensuelle | FinOps reporting | M+9 |
| O6 | Aucune fuite de données personnelles, aucune sanction CNIL | Suivi incidents sécurité | Continu |

---

## 6. Indicateurs de succès (KPI)

### 6.1 KPI produit & business

| Indicateur | Cible MVP | Cible V1 (M+12) |
|---|---|---|
| Inscriptions actives mensuelles (MAU) | 50 k | 250 k |
| Rétention J+30 | ≥ 35 % | ≥ 45 % |
| Sessions par utilisatrice par semaine | ≥ 3 | ≥ 5 |
| Taux de conversion (recommandation → achat) | ≥ 2,5 % | ≥ 4 % |
| Panier moyen (AOV) | ≥ 70 € | ≥ 85 € |
| Taux de retour produit | ≤ 18 % (vs ~24 % marché) | ≤ 15 % |

### 6.2 KPI qualité IA

| Indicateur | Cible MVP |
|---|---|
| Precision@5 sur recommandations | ≥ 0,65 |
| CTR sur recommandations affichées | ≥ 12 % |
| Latence p95 de l'essayage virtuel 2D | < 3 s |
| Latence p95 d'une recommandation | < 800 ms |
| Drift du modèle (mensuel) | À surveiller, déclencheur de ré-entraînement |

### 6.3 KPI éthique & RGPD

| Indicateur | Cible |
|---|---|
| % d'utilisatrices ayant compris les paramètres RGPD (test UX) | ≥ 80 % |
| Délai moyen de réponse à une demande RGPD | < 72 h |
| Représentativité du dataset d'entraînement (morphologies, ethnies) | Audit annuel + correction |
| Demandes de suppression honorées dans les 30 jours | 100 % |

---

## 7. Stratégie IA — Hybride souveraine

Le choix structurant : **les photos personnelles ne quittent jamais l'UE et ne transitent jamais par des Big Tech US**. C'est la condition de notre positionnement "Confiance & RGPD-by-design".

### 7.1 Briques techniques par type de donnée

| Brique | Donnée traitée | Sensibilité | Approche | Fournisseur cible |
|---|---|---|---|---|
| Détection/classification vêtements du **catalogue** | Photos produit du groupe | Standard | API SaaS | Google Vision / AWS Rekognition / Azure CV |
| Recherche produit | Catalogue + requêtes | Standard | API SaaS / vector DB managé | Algolia / OpenSearch |
| **Segmentation de la garde-robe utilisatrice** | **Photos perso** | **Sensible** | **Open source self-hosté** | Segment Anything (SAM), YOLO fine-tuné |
| **Embeddings de style** sur photos perso | **Photos perso** | **Sensible** | **Open source self-hosté** | FashionCLIP / DINOv2 |
| Recommandation (matching style / catalogue) | Embeddings + préférences | Sensible | Self-hosté | LightGBM / Two-Tower / Retrieval |
| **Essayage virtuel 2D** (compositing) | **Photos perso** | **Sensible** | **Self-hosté** | Pipeline custom : SAM + warping + blending |
| Conseil texte (V1+) | Préférences + catalogue | Sensible | API EU souveraine | Mistral AI / OVH AI Endpoints |

### 7.2 Infrastructure souveraine

- **Cloud souverain européen** pour les traitements sur données personnelles : **OVHcloud** ou **Scaleway**, en région française, garantissant l'immunité au Cloud Act.
- **Chiffrement at-rest et in-transit** (TLS 1.3, AES-256), gestion des secrets via Vault.
- **Pas de transfert hors UE**, validé contractuellement par DPA (Data Processing Agreements) avec chaque fournisseur.

### 7.3 Roadmap d'évolution

- **MVP** : compositing 2D pour l'essayage (faible coût, déploiement rapide, qualité "bonne").
- **V1** : passage à un modèle génératif (diffusion) self-hosté sur GPU dédié pour l'essayage virtuel photo-réaliste.

---

## 8. Stratégie de différenciation

Face au concurrent direct, nous ne nous battrons **pas sur la qualité brute de l'IA** (course aux GPU coûteuse) mais sur **la confiance et la transparence**.

### Promesses de différenciation

1. **"Vos photos ne quittent pas la France"** — argument marketing fort, vérifiable techniquement, opposable à toute Big Tech.
2. **Paramétrage RGPD granulaire** dès l'onboarding : pas de cases pré-cochées, choix transparents.
3. **Explicabilité** : "Pourquoi cette recommandation ?" → l'app indique le ou les vêtements de la garde-robe qui ont guidé la suggestion.
4. **Bien-être** : éviter le body shaming, ne pas afficher de tailles vexantes, représentativité des morphologies dans les visuels.
5. **Sobriété** : option "moins d'IA, plus simple" pour les utilisatrices qui veulent un usage frugal et basse-conso.

---

## 9. Hypothèses & contraintes

### 9.1 Hypothèses validantes

- Le catalogue produit existant (multi-marques) expose une **API stable** et alimente quotidiennement les stocks.
- Le **sous-traitant IA** est mobilisable dès le démarrage et sur la durée du projet.
- Le **budget** est sécurisé pour les 6 mois du MVP + 6 mois post-MVP.
- L'équipe mobile actuelle libère **2 à 3 développeurs** sur le projet à compter de M+1.
- L'utilisatrice cible **accepte de photographier** sa garde-robe (UX à valider en bêta-test).

### 9.2 Contraintes structurantes

| Contrainte | Type | Conséquence |
|---|---|---|
| Délai : 6 mois pour le MVP | Délai | Périmètre MVP strict, discipline MoSCoW |
| Data Scientist junior | Compétence | Sous-traitance + transfert de compétences planifié |
| Équipe mobile partagée | Ressource | Synchronisation forte avec l'autre projet mobile |
| Données photos = sensibles | Réglementaire | Souveraineté EU, AIPD obligatoire, chiffrement |
| Concurrent direct | Marché | Discipline de portée, pas de scope creep |
| Conformité AI Act | Réglementaire | Documentation modèles, audit biais, mécanismes de recours |

---

## 10. Risques majeurs — synthèse

Vue d'ensemble (l'analyse détaillée se trouve dans [`livrables/analyse-risques.xlsx`](../livrables/analyse-risques.xlsx)).

| ID | Famille | Risque | Criticité |
|---|---|---|---|
| R1 | Équipe | Sous-dimensionnement IA (DS junior) | Élevée |
| R2 | Délai | Glissement par concurrence d'autres projets mobiles | Élevée |
| R3 | RGPD | Fuite de photos personnelles | Critique |
| R4 | Modèle IA | Biais de représentativité (morphologies/ethnies) | Élevée |
| R5 | Adoption | UX d'onboarding photos jugée intrusive | Moyenne |
| R6 | Financier | Dépassement budgétaire infra IA (GPU EU plus chers) | Moyenne |
| R7 | Légal | Non-conformité AI Act au lancement | Moyenne |

---

## 11. Gouvernance projet

| Instance | Fréquence | Participants | Décisions |
|---|---|---|---|
| Comité de pilotage (COPIL) | Bimensuel | Sponsor, Chef de projet, DSI, DPO, métier | Go/No-Go, arbitrages stratégiques, budget |
| Comité technique (COTECH) | Hebdomadaire | Chef de projet, leads tech, DS, sous-traitant | Arbitrages techniques, dépendances, qualité |
| Sprint review | Toutes les 2 semaines | Équipe + métier | Validation incréments produit |
| Daily stand-up | Quotidien | Équipe | Synchronisation |

→ Détails dans [`02-parties-prenantes.md`](./02-parties-prenantes.md) et [`05-planning-sprints.md`](./05-planning-sprints.md).

---

## 12. Validation de cadrage

Cette note de cadrage doit être validée par :

- [ ] **Sponsor exécutif** (Direction Générale Fashion-Insta)
- [ ] **Métier** (Direction Marketing / Direction Mode)
- [ ] **DSI**
- [ ] **DPO** (sur la stratégie RGPD)
- [ ] **Direction juridique** (sur la conformité AI Act)

Le COPIL de lancement officialise le **Go projet**.

---

## Annexes

- [Liste détaillée des parties prenantes et matrice RACI](./02-parties-prenantes.md)
- [Plan des ressources](./03-ressources.md)
- [Note éthique & RGPD](./04-ethique-rgpd.md)
- [Planning des sprints](./05-planning-sprints.md)
- [Backlog produit](../livrables/backlog-fashion-insta.xlsx)
- [Analyse des risques](../livrables/analyse-risques.xlsx)
- [Registre RGPD](../livrables/registre-rgpd.ods)
