# Tableau de bord — Avancement du projet P12

> Source unique de vérité pour suivre la progression de chaque livrable.
> À mettre à jour à chaque commit significatif.

**Date de démarrage :** 2026-05-22
**Échéance estimée :** 40 heures de travail effectif

---

## Vue d'ensemble

| Livrable | Compétences visées | Statut | Avancement |
|---|---|---|---|
| 1. Note de cadrage | C1, C2 | À relire | 100 % |
| 2. Backlog produit (user stories) | C2 | À relire | 100 % |
| 3. Analyse des risques | C1, C4 | À relire | 100 % |
| 4. Plan des ressources | C3 | À relire | 100 % |
| 5. Registre RGPD + éthique | C1, C4 | À relire | 100 % |
| 6. Planning des sprints | C5 | À relire | 100 % |
| 7. Support de soutenance | C1 → C5 | À relire | 100 % |
| 8. Export PDF final | — | À relire | 100 % |

**Légende statut :** À faire / En cours / À relire / Terminé

---

## Livrable 1 — Note de cadrage

**Fichiers :** `docs/01-note-de-cadrage.md`, `docs/02-parties-prenantes.md`
**Branche :** `feat/note-cadrage`

- [x] Contexte et enjeux métier
- [x] Vision produit
- [x] Persona principal défini (Léa, 32 ans)
- [x] Périmètre fonctionnel (MVP vs versions ultérieures)
- [x] Objectifs SMART (6 objectifs)
- [x] Indicateurs de succès (KPI produit, business, IA, éthique/RGPD)
- [x] Stratégie IA hybride souveraine documentée
- [x] Stratégie de différenciation
- [x] Hypothèses & contraintes
- [x] Synthèse des risques majeurs
- [x] Gouvernance projet (COPIL/COTECH)
- [x] Cartographie des parties prenantes (internes + externes)
- [x] Matrice Influence × Intérêt
- [x] Matrice RACI complète
- [x] Plan de communication

---

## Livrable 2 — Backlog produit

**Fichiers :** `livrables/backlog-fashion-insta.xlsx` (export Fashion-Insta), `docs/06-backlog-stories.md` (source narrative), `scripts/generate_backlog_xlsx.py` (source structurée)
**Branche :** `feat/backlog`

- [x] User stories — Authentification & gestion compte (6 stories, 25 pts)
- [x] User stories — Profil & préférences (5 stories, 26 pts)
- [x] User stories — Garde-robe digitale (6 stories, 51 pts)
- [x] User stories — Recommandation par garde-robe (5 stories, 66 pts)
- [x] User stories — Recommandation par préférences (4 stories, 34 pts)
- [x] User stories — Essayage virtuel 2D (5 stories, 89 pts)
- [x] User stories — Feedback / avis (3 stories, 11 pts)
- [x] User stories — Tunnel d'achat (7 stories, 48 pts)
- [x] User stories — Gestion RGPD utilisateur (8 stories, 60 pts) — différenciation forte
- [x] User stories — Back-office / admin (4 stories, 34 pts)
- [x] Priorisation MoSCoW pour chaque story (44 Must / 7 Should / 2 Could)
- [x] Estimation Fibonacci (1, 3, 5, 8, 13, 20, 50, 100)
- [x] Critères d'acceptation rédigés pour chaque story
- [x] Dépendances inter-stories explicitées
- [x] Sprint cible affecté pour chaque story
- [x] Definition of Ready / Definition of Done documentées
- [x] Export Excel à 3 onglets (Backlog, Synthèse Epics, Légende)
- [x] **TOTAL : 53 stories / 444 points / 10 epics**

---

## Livrable 3 — Analyse des risques

**Fichiers :** `livrables/analyse-risques.xlsx` (format Fashion-Insta), `docs/07-analyse-risques.md` (narratif), `scripts/generate_risques_xlsx.py` (source structurée)
**Branche :** `feat/risques`

- [x] Famille Équipe — 4 risques (R01 DS junior, R02 mobile partagée [CRITIQUE], R03 sous-traitant IA, R04 bus factor)
- [x] Famille Délai — 3 risques (R05 concurrence, R06 scope creep, R07 interdépendances)
- [x] Famille Budget — 2 risques (R08 surcoût souveraineté, R09 sous-traitance)
- [x] Famille IA/Modèle — 6 risques (R10 qualité, R11 biais, R12 hallucinations, R13 drift, R14 latence, R15 essayage)
- [x] Famille RGPD/Légal — 5 risques (R16 fuite photos, R17 RGPD, R18 AI Act, R19 sous-traitants, R20 Cloud Act)
- [x] Famille Cybersécurité — 4 risques (R21 DDoS, R22 admin compromis, R23 vulnérabilité applicative, R24 adversarial ML)
- [x] Famille Adoption — 4 risques (R25 UX intrusive, R26 MAU, R27 rétention, R28 App Store reviews)
- [x] Famille Marché — 2 risques (R29 concurrent, R30 régulation)
- [x] Famille Infrastructure — 3 risques (R31 panne cloud, R32 scaling, R33 sauvegardes)
- [x] Famille Éthique — 3 risques (R34 stéréotypes, R35 body shaming, R36 crise réput.)
- [x] Cotation Impact × Probabilité × Criticité (échelle 0-3)
- [x] Niveau (Faible/Moyen/Élevé/Critique) avec code couleur
- [x] Actions préventives détaillées pour chaque risque
- [x] Actions correctives détaillées pour chaque risque
- [x] Risk owner désigné implicitement par famille
- [x] Matrice visuelle Impact × Probabilité avec localisation des risques
- [x] Synthèse par famille avec criticité moyenne
- [x] Focus pédagogique "risques données personnelles" (C1)
- [x] Plan de suivi (gouvernance + indicateurs + revue)
- [x] **TOTAL : 36 risques / 1 critique / 10 élevés / 23 moyens / 2 faibles**

---

## Livrable 4 — Plan des ressources

**Fichiers :** `docs/03-ressources.md` (narratif détaillé), `livrables/budget-fashion-insta.xlsx` (pilotage), `scripts/generate_budget_xlsx.py` (source structurée)
**Branche :** `feat/ressources`

- [x] Vue d'ensemble budgétaire (MVP + run + total annuel)
- [x] Ressources humaines détaillées (11 rôles, 8,2 ETP MVP, ~217 k€ chargés)
- [x] Profils et compétences clés (DS junior, sous-traitant senior, équipe complète)
- [x] Plan de montée en compétences du DS junior (40h formation + pair-programming + mentorat)
- [x] Engagement formel sponsor sur ETP mobile (atténuation R02 critique)
- [x] Stack technique complète (mobile Flutter, backend Python/FastAPI/PostgreSQL, IA self-hosted EU)
- [x] Architecture macro souveraine (schéma)
- [x] Volumes et dimensionnement (MAU, photos, inférences/jour, SLO latence)
- [x] Budget MVP poste par poste (7 postes, total 455 k€)
- [x] Budget run post-MVP 6 mois (365 k€)
- [x] **Total annuel : 820 k€**
- [x] Comparaison scénarios cloud (souverain vs AWS vs SaaS US) avec écart chiffré
- [x] Postes hors-scope explicités (marketing, PSP, stocks, service client)
- [x] Outillage projet et collaboration
- [x] Export Excel 4 onglets (Synthèse, Détail RH, Détail infra, Scénarios cloud)
- [x] Plan de mobilisation et de recrutement avec jalons

---

## Livrable 5 — Registre RGPD + éthique

**Fichiers :** `livrables/registre-rgpd.xlsx` (xlsx généré, 7 onglets), `docs/04-ethique-rgpd.md` (narratif complet), `scripts/generate_registre_rgpd_xlsx.py` (source structurée), `ressources/registre-traitement-simplifie.ods` (modèle CNIL d'origine conservé)
**Branche :** `feat/rgpd`

- [x] Cadre réglementaire complet (RGPD, AI Act, Loi I&L, ePrivacy, DSP2, PCI-DSS, NIS2, DSA)
- [x] Cartographie des 5 traitements (T1-T5) avec données sensibles + AIPD identifiées
- [x] Fiche T1 — Gestion des comptes utilisatrices
- [x] Fiche T2 — Recommandation IA basée sur photos de garde-robe (avec AIPD)
- [x] Fiche T3 — Essayage virtuel 2D (avec AIPD)
- [x] Fiche T4 — Recommandation basée sur préférences
- [x] Fiche T5 — Tunnel d'achat, paiement et logistique
- [x] DPO identifié, mesures de sécurité techniques (12) et organisationnelles (12) listées
- [x] AIPD complète pour T2 (7 risques, 7 mitigations, avis DPO)
- [x] AIPD complète pour T3 (spécificités selfie + visage)
- [x] Principes RGPD (les 6) appliqués au projet
- [x] Tous les droits utilisateurs (9 droits) implémentés et mappés aux user stories
- [x] Charte éthique IA (8 principes : bénéfice, équité, transparence, supervision, robustesse, souveraineté, sobriété, bien-être)
- [x] Gouvernance éthique (comité trimestriel, audit annuel, signalement)
- [x] Conformité AI Act (classification "risque limité", obligations applicables, mesures volontaires)
- [x] Plan d'action en 4 phases (M-1, M0-M6, M5-M6 pré-prod, M6+)
- [x] **TOTAL : 5 traitements / 2 AIPD réalisées / 0 transferts hors UE / Cadre AI Act analysé**

---

## Livrable 6 — Planning des sprints

**Fichier :** `docs/05-planning-sprints.md`
**Branche :** `feat/planning`

- [x] Méthodologie Scrum cadrée (sprints de 2 semaines, cérémonies)
- [x] Cérémonies (Sprint Planning, Daily, Review, Retro, Refinement, COPIL, COTECH)
- [x] DoR / DoD rappelés
- [x] Roadmap macro 12 mois avec 7 jalons (J0 cadrage → J7 release V1)
- [x] Gantt Mermaid macro (vue 12 mois)
- [x] Gantt Mermaid détaillé (vue sprints)
- [x] Découpage en 13 sprints (S0 + S1 à S12) avec capacité, thème, US ciblées
- [x] Détail sprint par sprint (objectif, stories, points, risques surveillés)
- [x] Sprint critique S8 identifié (essayage virtuel — 58 pts hors norme)
- [x] Vélocité, capacité buffer (15%) documentés
- [x] Plan de glissement (Should → post-MVP) et plan d'accélération
- [x] Calendrier-type hebdomadaire détaillé
- [x] Cadence des revues stakeholders
- [x] Indicateurs de pilotage (vélocité, burndown, dette, qualité, latence)
- [x] Couverture exhaustive des 444 points du backlog

---

## Livrable 7 — Support de soutenance

**Fichier :** `slides/index.html` (reveal.js auto-suffisant via CDN) + `slides/README.md`
**Branche :** `feat/soutenance`

- [x] Structure reveal.js initialisée (CDN, theme black + couleurs custom)
- [x] Couverture + Agenda (slides 1-2)
- [x] Contexte Fashion-Insta + vision + persona Léa (slides 3-4)
- [x] Périmètre MVP 6 piliers + KPI SMART (slides 5-6)
- [x] Décision stratégique souveraine hybride (slides 7-8)
- [x] Parties prenantes (slide 9)
- [x] **C2** — Backlog : chiffres-clés + exemple US-028 (slides 10-12)
- [x] **C1** — Risques : matrice + top 5 + focus données perso (slides 13-16)
- [x] **C3** — Ressources : RH + stack + budget (slides 17-20)
- [x] **C4** — RGPD : registre + AI Act + charte éthique (slides 21-23)
- [x] **C5** — Planning : timeline jalons + sprints + cérémonies (slides 24-27)
- [x] Synthèse 5 compétences (slide 28)
- [x] Risques résiduels + V1/V2 (slide 29)
- [x] Conclusion + Q&A (slide 30)
- [x] README slides (instructions ouverture + export PDF)
- [ ] Répétition / chronométrage (à faire avant le jour J)

---

## Livrable 8 — Export PDF final

**Fichiers :** `livrables/pdf/*.pdf` + `livrables/html/*.html` + `scripts/export_pdf.ps1` + `scripts/print.css`
**Branche :** `feat/export-pdf`

- [x] Feuille de style `print.css` (A4, marges, couleurs, sauts de page, tableaux, etc.)
- [x] Pipeline PowerShell `export_pdf.ps1` (Pandoc → HTML → Edge headless → PDF)
- [x] Gestion robuste des chemins Windows avec espaces (URL-encoding)
- [x] User-data-dir unique par invocation pour paralléliser sans conflit
- [x] 7 PDFs individuels générés (1 par livrable Markdown)
- [x] PDF monolithique `00-dossier-complet.pdf` (2,1 Mo, regroupe tous les livrables avec TOC global)
- [x] `livrables/pdf/README.md` (description des PDFs + procédure de régénération)
- [x] Pipeline reproductible : `./scripts/export_pdf.ps1` en ~15 secondes

---

## Journal de bord

| Date | Action / décision |
|---|---|
| 2026-05-22 | Initialisation du dépôt git, mise en place de l'arborescence, lecture des documents de contexte |
| 2026-05-22 | **Décisions de cadrage** : persona = femmes 25-40 urbaines, MVP = 6 mois, stratégie IA = hybride souveraine (APIs cloud non sensibles + open source self-hosté EU pour photos perso), essayage = compositing 2D au MVP / génératif en V1, différenciation = Confiance & RGPD-by-design |
| 2026-05-22 | Note de cadrage v1 + cartographie des parties prenantes + RACI rédigés (branche `feat/note-cadrage`) |
| 2026-05-22 | Note de cadrage mergée dans `main` |
| 2026-05-22 | Backlog produit complet : 53 user stories, 10 epics, 444 points (branche `feat/backlog`). Format Fashion-Insta enrichi (xlsx) + version narrative (md) + script Python source de vérité |
| 2026-05-22 | Backlog mergé dans `main` |
| 2026-05-22 | Analyse des risques complète : 36 risques sur 10 familles, 1 critique (R02 équipe mobile partagée), 10 élevés. Matrice I×P + plan d'actions préventives/correctives. Branche `feat/risques` |
| 2026-05-22 | Analyse des risques mergée dans `main` |
| 2026-05-22 | Plan des ressources complet : RH (8,2 ETP), stack technique (Flutter/Python/IA self-hosted EU), budget MVP 455 k€ / annuel 820 k€, comparaison scénarios cloud. Branche `feat/ressources` |
| 2026-05-22 | Plan des ressources mergé dans `main` |
| 2026-05-22 | Registre RGPD + éthique complet : 5 traitements (T1-T5), 2 AIPD (T2 et T3), charte éthique IA en 8 principes, conformité AI Act analysée, mesures techniques + organisationnelles (12+12), plan d'action en 4 phases. Branche `feat/rgpd` |
| 2026-05-22 | RGPD mergé dans `main` |
| 2026-05-22 | Planning des sprints complet : Scrum 13 sprints (S0+S1-S12), 7 jalons, Gantt Mermaid macro + détaillé, vélocité 37 pts/sprint, buffer 15%, S8 essayage critique identifié. Branche `feat/planning` |
| 2026-05-22 | Planning mergé dans `main` |
| 2026-05-22 | Support de soutenance reveal.js : 30 slides couvrant les 5 compétences (C1-C5) avec matrice risques visuelle, timeline jalons, synthèse compétences, conclusion. Branche `feat/soutenance` |
| 2026-05-22 | Soutenance mergée dans `main` |
| 2026-05-22 | Pipeline export PDF Pandoc + Edge headless : 7 PDFs individuels + 1 dossier monolithique (2,1 Mo). Génération en ~15s. CSS d'impression A4 avec couleurs, tableaux, sauts de page. Branche `feat/export-pdf` |
| 2026-05-22 | Export PDF mergé dans `main` |
| 2026-05-22 | Création du dépôt GitHub public [kikduck/P12-OP-IA](https://github.com/kikduck/P12-OP-IA) et push de `main` + 8 branches `feat/*` (17 commits, historique complet préservé) |

---

## Liens utiles

- [Site CNIL — RGPD](https://www.cnil.fr/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Reveal.js](https://revealjs.com/)
- [Mermaid Gantt syntax](https://mermaid.js.org/syntax/gantt.html)
