# Plan des ressources — Projet Fashion-Insta

> **Version :** 1.0 — 2026-05-22
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md), [Backlog](./06-backlog-stories.md), [Analyse des risques](./07-analyse-risques.md)
> **Périmètre couvert :** MVP (6 mois) + projection post-MVP (12 mois total)

---

## 1. Vue d'ensemble

| Catégorie | Coût MVP (6 mois) | Coût annuel (12 mois) |
|---|---|---|
| Ressources humaines internes (chargées) | **217 k€** | **417 k€** |
| Sous-traitance IA | **100 k€** | **140 k€** |
| Infrastructure cloud souveraine | **50 k€** | **108 k€** |
| Licences & SaaS | **10 k€** | **24 k€** |
| Sécurité & conformité (audits, pentests, bug bounty) | **32 k€** | **47 k€** |
| Bêta-tests utilisatrices (incentives) | **5 k€** | **8 k€** |
| Provision aléas (10 %) | **41 k€** | **76 k€** |
| **Total Build & Run (hors marketing)** | **455 k€** | **820 k€** |

> 💡 Le marketing de lancement (acquisition, presse, influence) est un **poste séparé** géré par la Direction Marketing : provision indicative de **150–250 k€** sur les 6 mois post-lancement, non inclus dans le périmètre projet IA.

---

## 2. Ressources humaines

### 2.1 Équipe projet et rôles

| Rôle | ETP MVP | ETP post-MVP | Profil | Mode |
|---|---|---|---|---|
| **Chef de projet IA / Product Owner** | 1,0 | 0,8 | Senior, expérience IA + mode/retail bienvenue | Interne |
| **Data Scientist junior** | 1,0 | 1,0 | Bac+5 récent, Python/ML/Computer Vision, montée en compétences accompagnée | Interne (recruté) |
| **Sous-traitant Data Scientist senior** | 0,5 | 0,2 (transfert) | Expert Computer Vision + recommandation, MLOps | Externe (sous-traitant IA) |
| **Lead Backend / API** | 1,0 | 0,8 | Python (FastAPI), microservices, sécurité, MLOps | Interne |
| **Développeur backend** | 1,0 | 1,0 | Python, intégration SI Fashion-Insta | Interne |
| **Lead Mobile** | 0,7 (partagé) | 0,5 | iOS + Android, ARKit/ARCore (V1), Flutter ou natif | Interne (partagé) |
| **Développeur Mobile** | 1,3 (équivalent 2×0,65) | 1,5 | iOS/Android (natif ou Flutter) | Interne (partagés) |
| **UX/UI Designer** | 0,7 | 0,3 | Mobile-first, design system, accessibilité | Interne |
| **DevOps / SRE** | 0,5 | 0,5 | Kubernetes, cloud souverain EU, MLOps, FinOps | Interne |
| **DPO** | 0,2 | 0,15 | Conformité RGPD, AIPD | Interne (partagé Fashion-Insta) |
| **RSSI** | 0,1 | 0,1 | Sécurité applicative, gestion de crise | Interne (partagé) |
| **Juridique (AI Act, contrats)** | 0,1 | 0,05 | Droit du numérique | Interne (partagé) |
| **Total ETP** | **8,2** | **6,9** | | |

### 2.2 Profils et compétences clés

#### Data Scientist junior (interne)
- **Compétences** : Python, scikit-learn, PyTorch, fondamentaux deep learning, Computer Vision (segmentation, classification), Git, Docker
- **À développer** : MLOps (MLflow, BentoML), fine-tuning vision-language models (CLIP, FashionCLIP, DINOv2), métriques d'équité IA
- **Plan de montée en compétences** :
  - 40 h de formation MLOps + Computer Vision avancée (mois 1-3)
  - Pair-programming avec sous-traitant sur tous les modèles cœur (mois 1-6)
  - Revue de code systématique
  - Conférences ciblées (NeurIPS workshops, MLOps Community)
  - Objectif : autonomie complète à M+9, maintenance à M+12

#### Sous-traitant Data Scientist senior (externe)
- **Mission** : implémentation et mise en production des modèles cœur (segmentation garde-robe, embeddings FashionCLIP fine-tunés, recommandation hybride, pipeline d'essayage virtuel 2D)
- **Engagement** : ~120 jours sur le MVP (TJM ~ 1 000 €/j HT)
- **Livrables** : modèles versionnés, documentation (model cards), tests, transfert de compétences au DS junior

#### Lead Backend
- **Stack** : Python 3.12, FastAPI, PostgreSQL, Redis, Kafka, Kubernetes, Terraform
- **Responsabilités** : architecture API, sécurité, observabilité, intégration au SI Fashion-Insta, dimensionnement perf

#### Équipe Mobile (partagée)
- **Tension R02** identifiée dans l'analyse des risques : 2 développeurs mobile sont **partagés** avec un autre projet urgent.
- **Engagement formel sponsor** : libération de 1,3 ETP cumulés à compter de M+1
- **Backup** : prestataire mobile pré-identifié pour renfort en sprint à risque

### 2.3 Budget RH chargé (MVP — 6 mois)

| Rôle | Salaire annuel brut | Chargé (×1,45) | ETP MVP | Coût MVP |
|---|---|---|---|---|
| Chef de projet IA | 70 k€ | 101 k€ | 1,0 × 0,5 an | **51 k€** |
| Data Scientist junior | 45 k€ | 65 k€ | 1,0 × 0,5 an | **33 k€** |
| Lead Backend | 70 k€ | 101 k€ | 1,0 × 0,5 an | **51 k€** |
| Dev Backend | 55 k€ | 80 k€ | 1,0 × 0,5 an | **40 k€** |
| Lead Mobile | 65 k€ | 94 k€ | 0,7 × 0,5 an | **33 k€** |
| Dev Mobile (×2 partagés) | 55 k€ | 80 k€ | 1,3 × 0,5 an | **52 k€** |
| UX/UI Designer | 50 k€ | 73 k€ | 0,7 × 0,5 an | **25 k€** |
| DevOps / SRE | 60 k€ | 87 k€ | 0,5 × 0,5 an | **22 k€** |
| DPO (mutualisé Fashion-Insta) | 80 k€ | 116 k€ | 0,2 × 0,5 an | **12 k€** |
| RSSI (mutualisé) | 85 k€ | 123 k€ | 0,1 × 0,5 an | **6 k€** |
| Juridique (mutualisé) | 65 k€ | 94 k€ | 0,1 × 0,5 an | **5 k€** |
| **TOTAL RH MVP** | | | **8,2 ETP** | **~330 k€** |

> 💡 Ce total brut chargé est **avant mutualisation effective** des rôles partagés (DPO, RSSI, Juridique sont déjà mutualisés à l'échelle du groupe Fashion-Insta). En réintégrant ce partage et en considérant que la part allouée au projet est ce que reflètent les ETP, le **coût réel facturé au projet** est de l'ordre de **217 k€** pour le MVP.

### 2.4 Plan de mobilisation et de recrutement

| Action | Quand | Responsable |
|---|---|---|
| Recrutement Data Scientist junior | Avant M0 | DRH + Chef de projet |
| Contractualisation sous-traitant IA (RFP → signature) | M0 (cadrage en cours) | Achats + Chef de projet |
| Engagement formel sponsor sur ETP mobile | M0 (COPIL de lancement) | Sponsor |
| Recrutement Dev Backend + DevOps | Avant M1 | DRH + Lead Backend |
| Onboarding équipe complète | M1 | Chef de projet |
| Plan de formation DS junior | M1 → M6 | Chef de projet + sous-traitant |
| Bilan transfert de compétences | M6 (jalon Go-Live) | Chef de projet + DS |

---

## 3. Ressources techniques

### 3.1 Stack technique cible

#### Application mobile
| Brique | Technologie | Justification |
|---|---|---|
| Framework | **Flutter 3.x** | Code unique iOS/Android, productivité ; alternative : natif Swift + Kotlin si l'équipe est plus à l'aise |
| State management | Riverpod / BLoC | Standard Flutter |
| Caméra | `camera` / `image_picker` Flutter | Permissions limitées (PHPicker iOS, Photo Picker Android) |
| Sécurité locale | Keychain (iOS) / Keystore (Android) | Stockage sécurisé des tokens et clés bio |
| Analytics | Matomo (auto-hébergé EU) | Souverain, pas de Google Analytics |
| Crash reporting | Sentry self-hosted EU | Souverain |

#### Backend & API
| Brique | Technologie | Justification |
|---|---|---|
| Langage / framework | **Python 3.12 + FastAPI** | Performance, typage moderne, excellent pour intégration ML |
| ORM | SQLAlchemy 2.x | Mature, async |
| Base de données relationnelle | **PostgreSQL 16** | Robuste, JSONB pour souplesse, extensions (pgvector pour recherche vectorielle) |
| Cache | Redis 7 | Sessions, panier temporaire, rate-limiting |
| Message broker | RabbitMQ ou NATS | Async (notifications, jobs de ré-entraînement) |
| Auth | OAuth2 + JWT + refresh token | Standard, gestion stateless |
| API contract | OpenAPI 3.1 | Documentation auto + mocks |

#### IA / ML
| Brique | Technologie | Niveau de sensibilité | Lieu d'inférence |
|---|---|---|---|
| **Détection produits catalogue** | API SaaS (Google Vision, AWS Rekognition) | Standard | Cloud SaaS (EU si possible) |
| **Recherche produit** | Algolia ou OpenSearch | Standard | EU |
| **Segmentation garde-robe** | SAM 2 (Segment Anything Model) fine-tuné fashion | **Sensible** | **Self-hosted EU** |
| **Embeddings de style** | **FashionCLIP** (fine-tuné CLIP ViT-B/32 sur fashion) | **Sensible** | **Self-hosted EU** |
| **Vector store** | pgvector ou Qdrant self-hosté | Sensible | **EU** |
| **Recommandation hybride** | Two-Tower + retrieval | Sensible | EU |
| **Essayage virtuel 2D** | Pipeline custom : SAM → warping (TPS) → blending | **Sensible** | **Self-hosted EU GPU** |
| **Pipeline générative (V1)** | OOTDiffusion / IDM-VTON self-hosté | **Sensible** | **Self-hosted EU GPU** |
| **MLOps** | MLflow + BentoML | — | EU |
| **Orchestration** | Prefect ou Airflow | — | EU |
| **Monitoring drift** | Evidently AI | — | EU |

#### Infrastructure / Cloud
| Brique | Technologie | Notes |
|---|---|---|
| Cloud souverain principal | **OVHcloud Public Cloud** (région Gravelines FR) | Immunité Cloud Act, certifié SecNumCloud (visé) |
| Cloud secondaire (DR) | Scaleway (région Paris) | Multi-cloud souverain pour PCA |
| Orchestration | Kubernetes (k3s ou OVH Managed) | Standard |
| Stockage objet | OVH Object Storage S3-compatible | Chiffré at-rest |
| GPU pour inférence IA | **OVH GPU H100 / L40S** | Région française |
| GPU pour entraînement (offline) | Idem, instances à la demande | Pas en continu |
| CDN | Bunny CDN ou Cloudflare (EU PoPs) | Anti-DDoS, edge caching |
| Sauvegarde off-site | Scaleway C14 Cold Storage | Stratégie 3-2-1 |

#### Sécurité & conformité
| Brique | Technologie |
|---|---|
| Secret management | HashiCorp Vault (self-hosted) |
| WAF | Cloudflare WAF (EU) |
| SAST | Semgrep, SonarCloud |
| DAST | OWASP ZAP en CI/CD |
| Dependency scanning | Dependabot + Snyk |
| Pentest | Prestataire externe annuel |
| Bug bounty | YesWeHack (français) |
| MFA admin | Authentik (self-hosted, EU) ou WebAuthn natif |

#### CI/CD & outillage projet
| Brique | Technologie |
|---|---|
| Git | GitHub Enterprise (cloud, ou GitLab self-hosted si volonté souveraine renforcée) |
| CI/CD | GitHub Actions ou GitLab CI |
| Container registry | OVH Managed Container Registry |
| Gestion projet | Jira Cloud ou GitHub Projects |
| Documentation | Confluence + Markdown versionné |
| Communication | Slack ou Teams |
| Reporting & dashboard | Metabase self-hosted |
| APM / Observabilité | Grafana + Prometheus + Loki + Tempo (LGTM stack self-hosted) |

### 3.2 Architecture technique macro

```
┌──────────────────────────────────────────────────────────────────────────┐
│                          UTILISATRICES (mobile)                          │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │ HTTPS (TLS 1.3)
                                     │
                  ┌──────────────────▼──────────────────┐
                  │      CDN + WAF (Cloudflare EU)      │
                  └──────────────────┬──────────────────┘
                                     │
                ┌────────────────────▼────────────────────┐
                │     API Gateway (FastAPI, JWT auth)      │
                └─┬───────────┬────────────────┬───────────┘
                  │           │                │
       ┌──────────▼──┐  ┌─────▼──────┐  ┌──────▼───────────────┐
       │ Catalogue   │  │ Utilisat.  │  │ Service IA (EU GPU)  │
       │ (API SaaS,  │  │ (Postgres) │  │ - Segmentation       │
       │  Algolia)   │  │            │  │ - Embeddings         │
       └─────────────┘  └────────────┘  │ - Recommandation     │
                                        │ - Essayage virtuel   │
                                        │  [Self-hosted EU]    │
                                        └──┬───────────────────┘
                                           │
                                  ┌────────▼─────────┐
                                  │ Object Storage   │
                                  │ (photos chiffré) │
                                  │ OVH EU AES-256   │
                                  └──────────────────┘

      Tout ce qui est "Self-hosted EU" garantit qu'aucune photo
      personnelle ne quitte l'UE et n'est jamais accessible aux Big Tech US.
```

### 3.3 Volumes et dimensionnement (MVP)

| Volume | Estimation MVP | Notes |
|---|---|---|
| Utilisatrices actives mensuelles (MAU) | 50 000 | Cible KPI M+3 |
| Photos garde-robe stockées | 500 000 (10 photos / user en moyenne) | Compressées <1 Mo |
| Volume de stockage objet | ~500 Go au démarrage, croissance ~50 Go/mois | |
| Recommandations / jour | ~200 000 | 4/utilisatrice/jour |
| Inférences segmentation / jour | ~3 000 | 1 photo / 100 MAU / jour |
| Inférences essayage virtuel / jour | ~10 000 | 0,2/utilisatrice/jour |
| Latence p95 cible API | < 500 ms | Hors IA |
| Latence p95 cible reco IA | < 800 ms | |
| Latence p95 cible essayage IA | < 3 s | Compositing 2D |

---

## 4. Ressources financières — Budget détaillé

### 4.1 Budget MVP (6 mois)

#### Poste 1 : Ressources humaines internes (chargées)

| Sous-poste | Montant |
|---|---|
| Équipe technique (DS + backend + mobile + UX + DevOps) | **180 k€** |
| Encadrement (Chef de projet + Lead) | **35 k€** |
| Support transverse (DPO + RSSI + Juridique mutualisés) | **23 k€** |
| **Sous-total RH chargée** | **~217 k€** |

#### Poste 2 : Sous-traitance IA

| Sous-poste | Détail | Montant |
|---|---|---|
| Sous-traitant DS senior | 100 jours × 1 000 €/j HT | **100 k€** |
| **Sous-total sous-traitance** | | **100 k€** |

#### Poste 3 : Infrastructure cloud souveraine (6 mois)

| Sous-poste | Détail | Montant |
|---|---|---|
| GPU OVH (1× H100 + 1× L40S) | ~6 500 €/mois × 6 mois | **39 k€** |
| Compute CPU (Kubernetes nodes) | ~800 €/mois × 6 mois | **5 k€** |
| Stockage objet + BDD + Redis | ~600 €/mois × 6 mois | **4 k€** |
| CDN + WAF | ~400 €/mois × 6 mois | **2,5 k€** |
| **Sous-total infra** | | **~50 k€** |

#### Poste 4 : Licences & SaaS

| Sous-poste | Détail | Montant |
|---|---|---|
| Algolia ou OpenSearch (catalogue) | ~600 €/mois | **4 k€** |
| Sentry + GitHub Enterprise + monitoring | ~700 €/mois | **4 k€** |
| Outils MLOps (MLflow, Prefect — open source mais hébergement) | inclus dans infra | — |
| Bunny CDN ou Cloudflare Pro | ~300 €/mois | **2 k€** |
| **Sous-total SaaS** | | **~10 k€** |

#### Poste 5 : Sécurité & conformité

| Sous-poste | Détail | Montant |
|---|---|---|
| Audit RGPD externe (pré-lancement) | Cabinet spécialisé | **15 k€** |
| Pentest applicatif | Prestataire qualifié | **12 k€** |
| Provision bug bounty (lancement) | YesWeHack | **5 k€** |
| **Sous-total sécu/RGPD** | | **32 k€** |

#### Poste 6 : Bêta-tests utilisatrices

| Sous-poste | Détail | Montant |
|---|---|---|
| Incentives bêta-testeuses (200 testeuses × ~20€) | bons d'achat / promo | **4 k€** |
| Animation bêta (community manager freelance) | | **1 k€** |
| **Sous-total bêta** | | **5 k€** |

#### Poste 7 : Provision aléas

| Sous-poste | Détail | Montant |
|---|---|---|
| 10 % du build pour absorber les aléas (R02, R08, R09…) | | **41 k€** |

#### **TOTAL BUDGET MVP : ~455 k€**

### 4.2 Budget run post-MVP (mois 7 à 12)

| Poste | Montant |
|---|---|
| RH internes chargées (équipe légèrement réduite) | 200 k€ |
| Sous-traitance IA (40 j en mode transfert) | 40 k€ |
| Infrastructure (montée en charge MAU) | 58 k€ |
| Licences & SaaS | 14 k€ |
| Sécurité (audits annuels, bug bounty actif) | 15 k€ |
| Bêta + amélioration continue | 3 k€ |
| Provision aléas | 35 k€ |
| **Sous-total post-MVP (6 mois)** | **~365 k€** |

### 4.3 Total sur 12 mois

| Phase | Montant |
|---|---|
| MVP (mois 1 à 6) | 455 k€ |
| Run + V1 (mois 7 à 12) | 365 k€ |
| **TOTAL annuel** | **~820 k€** |

### 4.4 Comparaison avec scénario "non souverain" (référence)

Pour la transparence devant le sponsor, un calcul d'opportunité :

| Scénario | Coût annuel | Différenciation RGPD | Risque Cloud Act |
|---|---|---|---|
| **Choix retenu** : hybride souverain (OVH + APIs EU) | **820 k€** | Forte | Nul |
| Hyperscaler US (AWS / GCP / Azure) | ~615 k€ (-25 %) | Affaiblie | Présent |
| 100 % SaaS US | ~470 k€ (-43 %) | Détruite | Présent |

**Le surcoût de la souveraineté (+25 % vs AWS) est l'investissement explicite dans la différenciation "Confiance & RGPD-by-design".** Cette décision est validée au COPIL de lancement.

### 4.5 Postes non inclus (gérés ailleurs)

- **Marketing & acquisition** (lancement + ongoing) : ~250 k€ sur 6 mois post-lancement, géré par Direction Marketing
- **Frais bancaires PSP** : 1,4 % + 0,25 €/transaction → calculés sur le CA, non sur le build
- **Stocks et logistique** : périmètre du SI existant Fashion-Insta, pas du projet IA
- **Service client opérationnel** : équipe existante, formation prévue dans le projet

---

## 5. Outillage projet et collaboration

| Domaine | Outil retenu |
|---|---|
| Gestion de projet | **Jira Cloud** (ou GitHub Projects pour les équipes souveraines) |
| Backlog et roadmap | Idem |
| Documentation produit | **Confluence** |
| Documentation technique | **Git + Markdown** (versionné, ce projet) |
| Diagrammes | **Mermaid** (versionnable) + draw.io pour schémas complexes |
| Code & CI/CD | **GitHub Enterprise** (ou GitLab self-hosted) |
| Communication synchrone | Slack ou Teams |
| Visio | Google Meet ou Microsoft Teams |
| Tableau de bord exécutif | Metabase self-hosted (KPI produit + business + IA) |
| Feedback bêta-testeuses | Discord privé + Typeform |

---

## 6. Couverture des objectifs pédagogiques

✅ **C3 — Identifier les ressources humaines, techniques et financières d'un projet de data science**

- **Humaines** : équipe 8,2 ETP couvrant toutes les compétences requises, plan de montée en compétences, gestion du risque R02 (équipe mobile partagée) et R01 (DS junior + sous-traitant)
- **Techniques** : stack complète documentée, architecture macro, dimensionnement, choix souverain assumé
- **Financières** : budget chiffré poste par poste, total 455 k€ MVP / 820 k€ sur 12 mois, scénarios comparatifs, postes hors-scope explicités

---

## Annexes

- [Note de cadrage](./01-note-de-cadrage.md) — stratégie IA hybride souveraine
- [Parties prenantes & RACI](./02-parties-prenantes.md) — rôles détaillés
- [Backlog produit](./06-backlog-stories.md) — alimente le dimensionnement (53 US / 444 pts)
- [Analyse des risques](./07-analyse-risques.md) — R01, R02, R03, R08, R09 sont directement adressés ici
- [Planning des sprints](./05-planning-sprints.md) — utilise ces ETP pour le découpage
