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
| 2. Backlog produit (user stories) | C2 | À faire | 0 % |
| 3. Analyse des risques | C1, C4 | À faire | 0 % |
| 4. Plan des ressources | C3 | À faire | 0 % |
| 5. Registre RGPD + éthique | C1, C4 | À faire | 0 % |
| 6. Planning des sprints | C5 | À faire | 0 % |
| 7. Support de soutenance | C1 → C5 | À faire | 0 % |
| 8. Export PDF final | — | À faire | 0 % |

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

**Fichier :** `livrables/backlog-fashion-insta.xlsx`
**Branche :** `feat/backlog`

- [ ] User stories — Authentification & gestion compte
- [ ] User stories — Recommandation par garde-robe (Computer Vision)
- [ ] User stories — Essayage virtuel
- [ ] User stories — Recommandation par préférences
- [ ] User stories — Feedback / avis
- [ ] User stories — Tunnel d'achat (panier / commande / paiement)
- [ ] User stories — Gestion RGPD côté utilisateur
- [ ] User stories — Back-office / admin
- [ ] Priorisation MoSCoW
- [ ] Estimation Fibonacci (1, 3, 5, 8, 13, 20, 50, 100)
- [ ] Critères d'acceptation (Definition of Done)

---

## Livrable 3 — Analyse des risques

**Fichier :** `livrables/analyse-risques.xlsx`
**Branche :** `feat/risques`

- [ ] Risque équipe (Data Scientist junior + sous-traitance)
- [ ] Risque délai (concurrence)
- [ ] Risque ressources (dev mobile partagés)
- [ ] Risque RGPD (images = données sensibles)
- [ ] Risque cybersécurité (fuite de données)
- [ ] Risque modèle IA (biais, qualité des recommandations)
- [ ] Risque éthique (discrimination, body shaming)
- [ ] Risque financier
- [ ] Risque adoption utilisateur
- [ ] Risque infrastructure / scaling
- [ ] Cotation Impact × Probabilité × Criticité
- [ ] Plan d'actions préventives et correctives

---

## Livrable 4 — Plan des ressources

**Fichier :** `docs/03-ressources.md`
**Branche :** `feat/ressources`

- [ ] Ressources humaines (rôles, compétences, ETP, sous-traitance)
- [ ] Ressources techniques (stack mobile, backend, IA/ML, cloud, MLOps)
- [ ] Ressources financières (estimation par poste + total)
- [ ] Outillage de gestion (Jira, Git, CI/CD, monitoring)

---

## Livrable 5 — Registre RGPD + éthique

**Fichiers :** `livrables/registre-rgpd.ods`, `docs/04-ethique-rgpd.md`
**Branche :** `feat/rgpd`

- [ ] Fiche de traitement #1 — Compte utilisateur
- [ ] Fiche de traitement #2 — Recommandation IA (photos garde-robe)
- [ ] Fiche de traitement #3 — Préférences / styles
- [ ] Fiche de traitement #4 — Commandes & paiements
- [ ] Fiche de traitement #5 — Avis / feedback
- [ ] DPO identifié, mesures de sécurité listées
- [ ] Analyse d'impact (AIPD) — nécessité évaluée
- [ ] Charte éthique IA (biais, transparence, explicabilité)
- [ ] Conformité AI Act (classification du risque IA)

---

## Livrable 6 — Planning des sprints

**Fichier :** `docs/05-planning-sprints.md` + `livrables/planning-sprints.mmd`
**Branche :** `feat/planning`

- [ ] Découpage en sprints (durée, objectifs)
- [ ] Roadmap macro (release MVP, release V1, V2)
- [ ] Gantt (Mermaid)
- [ ] Jalons clés (go/no-go, livraisons intermédiaires)
- [ ] Cérémonies Scrum (sprint planning, daily, review, rétro)

---

## Livrable 7 — Support de soutenance

**Dossier :** `livrables/soutenance/`
**Branche :** `feat/soutenance`

- [ ] Structure reveal.js initialisée
- [ ] Slide d'introduction / contexte
- [ ] Slides note de cadrage
- [ ] Slides backlog (extraits + démarche)
- [ ] Slides analyse des risques (matrice)
- [ ] Slides ressources et planning
- [ ] Slides RGPD / éthique
- [ ] Slide conclusion / questions
- [ ] Répétition / chronométrage

---

## Journal de bord

| Date | Action / décision |
|---|---|
| 2026-05-22 | Initialisation du dépôt git, mise en place de l'arborescence, lecture des documents de contexte |
| 2026-05-22 | **Décisions de cadrage** : persona = femmes 25-40 urbaines, MVP = 6 mois, stratégie IA = hybride souveraine (APIs cloud non sensibles + open source self-hosté EU pour photos perso), essayage = compositing 2D au MVP / génératif en V1, différenciation = Confiance & RGPD-by-design |
| 2026-05-22 | Note de cadrage v1 + cartographie des parties prenantes + RACI rédigés (branche `feat/note-cadrage`) |

---

## Liens utiles

- [Site CNIL — RGPD](https://www.cnil.fr/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Reveal.js](https://revealjs.com/)
- [Mermaid Gantt syntax](https://mermaid.js.org/syntax/gantt.html)
