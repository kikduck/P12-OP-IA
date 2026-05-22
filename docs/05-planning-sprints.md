# Planning des sprints — Projet Fashion-Insta

> **Version :** 1.0 — 2026-05-22
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md), [Backlog produit](./06-backlog-stories.md), [Analyse des risques](./07-analyse-risques.md), [Plan des ressources](./03-ressources.md)
> **Périmètre :** MVP (6 mois, ~12 sprints de 2 semaines) + roadmap V1 / V2

---

## 1. Méthodologie

### 1.1 Cadre méthodologique : **Scrum**

| Paramètre | Choix |
|---|---|
| Durée d'un sprint | **2 semaines** (10 jours ouvrés) |
| Nombre de sprints MVP | **12 sprints** + 1 sprint zéro de cadrage |
| Vélocité cible équipe | **~37 points / sprint** (Fibonacci) |
| Total points à livrer | **444 points** (cf. backlog) |
| Capacité totale | **~444 points** (équilibre tendu, MoSCoW strict en backup) |

### 1.2 Cérémonies Scrum

| Cérémonie | Fréquence | Durée | Participants | Objectif |
|---|---|---|---|---|
| **Sprint Planning** | Début de sprint (lundi) | 2 h | Équipe + Product Owner | Sélection et engagement sur les stories du sprint |
| **Daily Stand-up** | Quotidien (10h) | 15 min | Équipe (sans externe sauf besoin) | Synchronisation, blocages |
| **Sprint Review** | Fin de sprint (vendredi S2) | 1,5 h | Équipe + PO + métier (Alicia) + sponsor parfois | Démo des incréments + feedback métier |
| **Sprint Retrospective** | Après la review | 1 h | Équipe (sans externe) | Amélioration continue |
| **Backlog Refinement** | Mi-sprint (mercredi S1) | 1 h | PO + tech leads + DS | Préparation du prochain sprint, affinage |
| **COPIL** | Bimensuel | 2 h | Sponsor, PO, leads, DPO, DSI | Décisions stratégiques, validation jalons |
| **COTECH** | Hebdomadaire | 1 h | Tech leads, DS, sous-traitant, DevOps | Décisions techniques, dépendances |

### 1.3 Definition of Ready (DoR) / Definition of Done (DoD)

Rappels (détails dans le [backlog](./06-backlog-stories.md)) :

**DoR — une user story est prête si** : format "En tant que / je veux / afin de" respecté, critères d'acceptation rédigés, pondération estimée, données nécessaires identifiées, dépendances explicitées, conformité RGPD validée par le DPO si sensibilité.

**DoD — une user story est livrée si** : critères d'acceptation passants, tests unitaires + intégration ≥ 80 %, code revu, doc à jour, pas de régression, validation PO, log d'accès traçable pour données perso.

---

## 2. Phasage macro et jalons

### 2.1 Vue d'ensemble du projet (12 mois)

```mermaid
gantt
    title Roadmap Fashion-Insta — Vue macro (12 mois)
    dateFormat YYYY-MM-DD
    excludes weekends
    
    section Phase 0 — Cadrage
    Cadrage projet (note + backlog + risques + ressources + RGPD)   :done, p0, 2026-05-15, 2026-05-31
    Sprint 0 — Setup équipe & archi                                  :s0, 2026-06-01, 14d
    
    section Phase 1 — Build MVP
    Sprints 1 à 12 (Build MVP)                                       :crit, build, after s0, 24w
    
    section Phase 2 — Pré-production
    Audit RGPD externe                                               :crit, audit, 2026-11-09, 5d
    Pentest applicatif                                                :crit, pen, 2026-11-16, 5d
    AIPD finalisées et validées                                       :aipd, 2026-11-16, 5d
    Go/No-Go MVP (COPIL)                                              :milestone, gng, 2026-11-30, 0d
    
    section Phase 3 — Lancement
    Lancement MVP (App Store + Google Play)                           :milestone, launch, 2026-12-01, 0d
    Bug bounty activé                                                 :bug, 2026-12-01, 14d
    Run + monitoring                                                  :run, after launch, 8w
    
    section Phase 4 — V1
    Roadmap V1 (essayage génératif, social, etc.)                     :v1plan, 2027-02-01, 14d
    Sprints V1 (essayage génératif diffusion + features)              :v1, after v1plan, 12w
    Release V1                                                        :milestone, v1rel, 2027-05-30, 0d
```

### 2.2 Jalons clés

| Jalon | Date cible | Description | Décision attendue |
|---|---|---|---|
| **J0 — Validation du cadrage** | 2026-05-31 | Note de cadrage, backlog, risques, ressources, RGPD validés en COPIL | **Go projet** |
| **J1 — Architecture validée** | 2026-06-14 (fin S0) | Choix techniques validés, environnement opérationnel, équipe onboardée | **Go build** |
| **J2 — MVP fonctionnel** | 2026-09-30 (fin S7) | Auth + reco par préférences + reco par garde-robe + feedback opérationnels en environnement de test | **Go essayage virtuel** (sprint critique 8) |
| **J3 — Beta interne** | 2026-10-31 (fin S10) | Tout le MVP est fonctionnel en interne, démarrage de la bêta fermée | **Go bêta externe** |
| **J4 — Audit + pentest OK** | 2026-11-23 | Audit RGPD et pentest validés, AIPD finalisées | **Go publication** |
| **J5 — Lancement MVP** | 2026-12-01 | App publiée sur App Store et Google Play | **Lancement marketing** |
| **J6 — Bilan post-lancement** | 2027-01-31 | Bilan KPI à 2 mois, leçons apprises | **Go V1** ou pivot |
| **J7 — Release V1** | 2027-05-30 | Essayage génératif + features V1 en production | — |

---

## 3. Découpage en sprints (MVP — 6 mois)

### 3.1 Vue d'ensemble — 12 sprints

| Sprint | Période | Thème | Capacité (pts) | Stories cibles |
|---|---|---|---|---|
| **S0** | 2026-06-01 → 06-14 | **Setup** | — | Onboarding équipe, choix tech finaux, design system, OpenAPI, CI/CD, environnements |
| **S1** | 2026-06-15 → 06-28 | Comptes & onboarding | 22 | US-001 à US-005, US-007 |
| **S2** | 2026-06-29 → 07-12 | Préférences + RGPD socle | 26 | US-008, US-009, US-010, US-011, US-042, US-043, US-047 |
| **S3** | 2026-07-13 → 07-26 | Garde-robe + IA segmentation | 33 | US-012, US-013, US-014 |
| **S4** | 2026-07-27 → 08-09 | Garde-robe suite + catalogue | 23 | US-015, US-016, US-017, US-024 |
| **S5** | 2026-08-10 → 08-23 | Reco préférences | 29 | US-023, US-025, US-026 |
| **S6** | 2026-08-24 → 09-06 | Reco garde-robe + explicabilité | 41 | US-018, US-020, US-021 |
| **S7** | 2026-09-07 → 09-20 | Outfits + wishlist + feedback | 31 | US-019, US-022, US-032, US-033 |
| **S8** | 2026-09-21 → 10-04 | **Essayage virtuel (clé du MVP)** | 58 | US-027, US-028 |
| **S9** | 2026-10-05 → 10-18 | Essayage suite + variantes | 26 | US-029, US-030 |
| **S10** | 2026-10-19 → 11-01 | Tunnel d'achat | 19 | US-035, US-036, US-037, US-038 |
| **S11** | 2026-11-02 → 11-15 | Paiement + tracking | 21 | US-039, US-040 |
| **S12** | 2026-11-16 → 11-29 | **RGPD final + back-office + hardening** | 56 | US-044 à US-049, US-050, US-051, US-052 |
| **TOTAL** | 6 mois | | **385** | (444 - stretch glissés) |

> 🎯 La capacité réelle livrée (~385 pts) intègre le glissement des US Should/Could non critiques (US-006, US-031, US-034, US-041, US-053 = ~30 pts) en post-MVP. Le buffer de capacité de 15 % absorbe les aléas.

### 3.2 Détail sprint par sprint

#### Sprint 0 — Setup équipe & architecture (2 semaines)

**Objectif :** poser toutes les fondations pour démarrer le build au sprint 1.

**Livrables :**
- Équipe onboardée et opérationnelle
- Repository Git initialisé, branches conventionnées
- Pipeline CI/CD opérationnel
- 3 environnements provisionnés (dev, staging, prod EU)
- Design system Flutter initialisé
- OpenAPI 3.1 du backend rédigé (contrat figé pour parallélisation mobile/back)
- Modèles SAM et FashionCLIP self-hostés sur GPU OVH (POC initial)
- Politique RGPD initiale rédigée
- Plan de tests fonctionnels et de performance défini

**Jalons :** **J1 — Architecture validée** (en COPIL fin S0)

---

#### Sprint 1 — Comptes & onboarding (S1)

**Objectif :** une utilisatrice peut créer un compte, se connecter, gérer son profil basique.

**User stories :**
- US-001 (5 pts) — Création de compte
- US-002 (3 pts) — Connexion
- US-003 (5 pts) — Mot de passe oublié
- US-004 (1 pt) — Déconnexion
- US-005 (3 pts) — Modification mot de passe
- US-007 (5 pts) — Profil utilisateur

**Total : 22 pts** — Sprint léger pour absorber l'onboarding de l'équipe.

**Risques surveillés :** R02 (équipe mobile partagée)

---

#### Sprint 2 — Préférences + RGPD socle (S2)

**Objectif :** l'utilisatrice peut renseigner ses préférences et exerce ses droits RGPD de base.

**User stories :**
- US-008 (5 pts) — Styles préférés
- US-009 (5 pts) — Marques favorites
- US-010 (8 pts) — Blogs/influenceurs (Should)
- US-011 (3 pts) — Mensurations
- US-042 (8 pts) — Consentement RGPD explicite
- US-043 (5 pts) — Opt-out recommandation
- US-047 (8 pts) — Durée de conservation paramétrable

**Total : 42 pts** — un peu chargé, à ajuster avec PO. **US-010 (Should) déplaçable en cas de besoin.**

**Risques surveillés :** R17 (non-conformité RGPD) → DPO en revue de sprint

---

#### Sprint 3 — Garde-robe + IA segmentation (S3)

**Objectif :** l'utilisatrice peut photographier ses vêtements et l'IA les segmente automatiquement.

**User stories :**
- US-012 (8 pts) — Prendre photo vêtement
- US-013 (5 pts) — Import multiple (Should)
- US-014 (20 pts) — Segmentation auto (IA)

**Total : 33 pts**

**Risques surveillés :** R10 (qualité IA), R16 (fuite photos), R25 (UX intrusive)

---

#### Sprint 4 — Garde-robe suite + catalogue (S4)

**Objectif :** la garde-robe est navigable, le catalogue est intégré.

**User stories :**
- US-015 (8 pts) — Catégorisation vêtement
- US-016 (5 pts) — Consultation garde-robe
- US-017 (5 pts) — Filtres garde-robe (Should)
- US-024 (5 pts) — Reco par marques favorites

**Total : 23 pts**

---

#### Sprint 5 — Reco préférences (S5)

**Objectif :** premières recommandations basées sur les préférences déclarées.

**User stories :**
- US-023 (8 pts) — Reco styles préférés
- US-025 (8 pts) — Reco tendances
- US-026 (13 pts) — Reco mixtes

**Total : 29 pts**

**Risques surveillés :** R10 (qualité IA), R11 (biais)

---

#### Sprint 6 — Reco garde-robe + explicabilité (S6)

**Objectif :** la recommandation IA basée sur la garde-robe fonctionne avec explicabilité.

**User stories :**
- US-018 (20 pts) — Reco à partir d'un vêtement de la garde-robe
- US-020 (13 pts) — Explicabilité "pourquoi cette reco"
- US-021 (8 pts) — Affichage flux de recommandations

**Total : 41 pts** — Sprint dense, IA critique.

**Risques surveillés :** R10, R11, R18 (AI Act — l'explicabilité y répond)

---

#### Sprint 7 — Outfits + wishlist + feedback (S7)

**Objectif :** boucle de feedback complète, recommandation tenue complète.

**User stories :**
- US-019 (20 pts) — Reco outfit complet
- US-022 (5 pts) — Wishlist (Should)
- US-032 (3 pts) — Like/Dislike
- US-033 (3 pts) — Note 1-5 (Should)

**Total : 31 pts**

**Jalon J2 — MVP fonctionnel** : à la fin du sprint 7, toutes les fonctions hors essayage et e-commerce sont opérationnelles. C'est un point Go/No-Go avant d'attaquer l'essayage virtuel (sprint critique 8).

---

#### Sprint 8 — Essayage virtuel (clé du MVP) (S8)

**Objectif :** différenciation produit livrée.

**User stories :**
- US-027 (8 pts) — Selfie pour essayage
- US-028 (50 pts) — Compositing 2D vêtement sur photo

**Total : 58 pts** — Sprint HORS NORME en termes de points.

⚠️ **Sprint critique** :
- La story US-028 (50 pts) est la plus grosse du backlog.
- Présence renforcée du sous-traitant IA sur ce sprint.
- Tests utilisateurs en parallèle pour valider la perception du rendu.
- Plan B activé si la qualité n'est pas suffisante : décaler une partie au sprint 9.

**Risques surveillés :** R10 (qualité IA), R14 (latence), R15 (essayage jugé peu réaliste)

---

#### Sprint 9 — Essayage suite + variantes (S9)

**Objectif :** finaliser l'essayage virtuel avec les variantes.

**User stories :**
- US-029 (13 pts) — Changer couleur
- US-030 (13 pts) — Basculer variantes (Should)

**Total : 26 pts** — Sprint plus léger pour absorber un éventuel report du sprint 8.

---

#### Sprint 10 — Tunnel d'achat (S10)

**Objectif :** l'utilisatrice peut acheter un produit.

**User stories :**
- US-035 (5 pts) — Ajouter au panier
- US-036 (3 pts) — Consulter panier
- US-037 (3 pts) — Modifier panier
- US-038 (8 pts) — Livraison

**Total : 19 pts** — Sprint léger, intégration SI existant.

---

#### Sprint 11 — Paiement + tracking (S11)

**Objectif :** paiement bancaire et suivi de commande opérationnels.

**User stories :**
- US-039 (13 pts) — Paiement bancaire
- US-040 (8 pts) — Confirmation et suivi

**Total : 21 pts**

**Risques surveillés :** intégration PSP, conformité PCI-DSS, 3D-Secure 2

**Jalon J3 — Beta interne** : à la fin du sprint 11, l'app est complète. Bêta-test interne (employés Fashion-Insta) démarre.

---

#### Sprint 12 — RGPD final + back-office + hardening (S12)

**Objectif :** finalisation RGPD, back-office DPO, durcissement avant audit.

**User stories :**
- US-044 (13 pts) — Export portabilité
- US-045 (5 pts) — Modification données perso
- US-046 (8 pts) — Suppression / effacement
- US-048 (8 pts) — Purge automatique inactivité
- US-049 (5 pts) — Tableau de bord transparence (Should)
- US-050 (8 pts) — Auth admin MFA
- US-051 (13 pts) — Dashboard KPI
- US-052 (8 pts) — Back-office DPO

**Total : 68 pts** — Sprint chargé mais critique.

**Activités parallèles à ce sprint** :
- Audit RGPD externe (5 jours)
- Pentest applicatif (5 jours)
- Finalisation AIPD T2 et T3

**Jalon J4 — Audit + pentest OK** + **Go/No-Go MVP** : COPIL fin S12 valide le lancement.

---

### 3.3 Diagramme Gantt détaillé (sprints MVP)

```mermaid
gantt
    title Sprints détaillés — MVP Fashion-Insta
    dateFormat YYYY-MM-DD
    excludes weekends
    
    section Setup
    S0 Setup équipe & archi              :s0, 2026-06-01, 14d
    
    section Auth & Profil
    S1 Comptes & onboarding              :active, s1, 2026-06-15, 14d
    S2 Préférences + RGPD socle          :s2, after s1, 14d
    
    section Garde-robe & IA
    S3 Garde-robe + segmentation IA      :s3, after s2, 14d
    S4 Garde-robe suite + catalogue      :s4, after s3, 14d
    
    section Recommandations
    S5 Reco préférences                  :s5, after s4, 14d
    S6 Reco garde-robe + explicabilité   :s6, after s5, 14d
    S7 Outfits + wishlist + feedback     :s7, after s6, 14d
    J2 MVP fonctionnel hors essayage     :milestone, after s7, 0d
    
    section Essayage virtuel
    S8 Essayage virtuel (CRITIQUE)       :crit, s8, after s7, 14d
    S9 Essayage suite + variantes        :s9, after s8, 14d
    
    section E-commerce
    S10 Tunnel d'achat                   :s10, after s9, 14d
    S11 Paiement + tracking              :s11, after s10, 14d
    J3 Bêta interne démarre              :milestone, after s11, 0d
    
    section Finalisation
    S12 RGPD final + back-office         :crit, s12, after s11, 14d
    Audit RGPD externe                   :crit, audit, 2026-11-16, 5d
    Pentest applicatif                   :crit, pen, 2026-11-23, 5d
    J4 Audit OK + Go/No-Go               :milestone, jng, 2026-11-30, 0d
    
    section Lancement
    J5 Lancement MVP                     :milestone, launch, 2026-12-01, 0d
```

---

## 4. Stratégies de gestion du planning

### 4.1 Buffer et capacité

| Indicateur | Valeur |
|---|---|
| Capacité brute (37 pts × 12 sprints) | 444 pts |
| Capacité réellement engagée en MVP | 385 pts |
| Buffer disponible | 59 pts (~15 %) |
| Utilisation prévue du buffer | Glissement US Should/Could non critiques + absorption risques R02, R10, R28 |

### 4.2 Plan de glissement (si retard)

En cas de retard à mi-parcours (revue après S6), trois leviers d'action dans l'ordre :

1. **Décaler les Should en post-MVP** : US-006, US-013, US-017, US-022, US-031, US-033, US-034, US-041, US-049, US-053 → ~50 pts récupérés
2. **Demander un renfort prestataire mobile** (atténuation R02) — budget aléas prévu (41 k€)
3. **Recadrer le sponsor** au COPIL pour décaler le lancement (à éviter — perte d'avantage concurrentiel)

### 4.3 Plan d'accélération (si avance)

Si le projet avance plus vite que prévu (revue après S6) :

1. **Anticiper les V1** : démarrer le POC essayage génératif sur GPU dédié en parallèle
2. **Renforcer la qualité** : augmenter la couverture de tests, fine-tuner les modèles
3. **Étendre la bêta** : démarrer plus tôt la bêta externe pour collecter plus de feedback

---

## 5. Cérémonies — Calendrier détaillé

### 5.1 Rythme hebdomadaire-type (en sprint)

| Jour | 09:00 | 10:00 | 14:00 | 16:00 |
|---|---|---|---|---|
| **Lundi S1** | — | Daily | Sprint Planning (2h) | Travail |
| **Mardi S1** | — | Daily | — | Travail |
| **Mercredi S1** | — | Daily | Backlog Refinement (1h) | Travail |
| **Jeudi S1** | — | Daily | — | COTECH (1h) |
| **Vendredi S1** | — | Daily | — | Travail |
| **Lundi S2** | — | Daily | — | COPIL (1×/2) |
| **Mardi S2** | — | Daily | — | Travail |
| **Mercredi S2** | — | Daily | DPO Review (sprint sensibilités) | Travail |
| **Jeudi S2** | — | Daily | — | Préparation démo |
| **Vendredi S2** | — | Daily | Sprint Review (1,5h) | Retro (1h) |

### 5.2 Cadence des revues stakeholders

| Audience | Format | Fréquence |
|---|---|---|
| Équipe interne | Daily | Quotidien |
| Tech leads + DS | COTECH | Hebdo (jeudi) |
| Sponsor + DSI + DPO + métier | COPIL | Bimensuel |
| Direction Générale | Slide deck via sponsor | Mensuel |
| Bêta-testeuses (en bêta) | In-app + newsletter | Hebdo |

---

## 6. Suivi et indicateurs de pilotage

### 6.1 Indicateurs d'avancement

| Indicateur | Cible | Fréquence | Outil |
|---|---|---|---|
| Vélocité (pts livrés / sprint) | ≥ 37 | Par sprint | Jira / GitHub Projects |
| Burndown sprint | Convergence | Quotidien | Idem |
| % stories MVP livrées | 100 % à S12 | Par sprint | Dashboard |
| Dette technique (issues open) | < 50 | Hebdo | GitHub |
| Couverture tests | ≥ 80 % | Continu | CI/CD |
| Bugs critiques ouverts | 0 | Continu | Idem |

### 6.2 Indicateurs qualité (à partir de bêta)

| Indicateur | Cible MVP | Source |
|---|---|---|
| Crash rate | < 1 % | Sentry |
| Latence p95 API | < 500 ms | Grafana |
| Latence p95 reco IA | < 800 ms | Grafana |
| Latence p95 essayage IA | < 3 s | Grafana |
| CTR recommandation | ≥ 12 % | Matomo |
| Conversion bêta | ≥ 2,5 % | Matomo |
| Score App Store (interne) | ≥ 4,0 | Apple Connect |

---

## 7. Couverture des objectifs pédagogiques

✅ **C5 — Piloter ou participer au pilotage du projet en planifiant les différents sprints**

**Preuves du livrable :**

- Méthodologie Scrum cadrée (durée sprint, cérémonies, DoR/DoD)
- Roadmap macro sur 12 mois avec 7 jalons explicites
- Découpage détaillé en 13 sprints (S0 + S1 à S12) couvrant les 444 points du backlog
- Vélocité calculée et capacité buffer documentée
- Gantt Mermaid (versionnable) pour les vues macro et détaillée
- Plan de glissement et plan d'accélération
- Cadence des cérémonies + calendrier-type hebdomadaire
- Indicateurs de pilotage (avancement + qualité) chiffrés

---

## Annexes

- [Note de cadrage](./01-note-de-cadrage.md) — Vision, objectifs, KPI
- [Parties prenantes & RACI](./02-parties-prenantes.md) — Qui décide quoi
- [Plan des ressources](./03-ressources.md) — Équipe, stack, budget
- [Éthique & RGPD](./04-ethique-rgpd.md) — Revues DPO en sprint
- [Backlog produit](./06-backlog-stories.md) — Source des stories à planifier
- [Analyse des risques](./07-analyse-risques.md) — R02 surveillé en continu
