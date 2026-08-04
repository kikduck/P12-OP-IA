# Tableau de bord — Avancement du projet P12

> Source unique de vérité pour suivre la progression de chaque livrable.
> À mettre à jour à chaque commit significatif.

**Date de démarrage :** 2026-05-22
**Recadrage POC :** 2026-06-05 (alignement sur le retour tuteur — voir `note.md`)
**Échéance estimée :** 40 heures de travail effectif (projet étudiant)

---

## Cadre du projet (important)

Ce dossier cadre un **Proof of Concept (POC)**, pas une plateforme grand public.
Décisions structurantes issues du retour tuteur :

- Chiffrage **par use case**, ressources humaines au **TJM** (jours-homme × taux journalier).
- Infrastructure **Microsoft Azure** en **région France Central (UE)** → argument RGPD réaliste, sans surcoût d'auto-hébergement.
- **+20 % de maintenance par an** + **étude de rentabilité** (panier moyen × conversion).
- **Ordre de grandeur visé : ~50 k€** pour le périmètre MUST.

---

## Vue d'ensemble

| Livrable | Compétences visées | Statut | Avancement |
|---|---|---|---|
| 1. Note de cadrage | C1, C2 | Recadré POC | 100 % |
| 2. Parties prenantes & RACI | C1, C2 | Recadré POC | 100 % |
| 3. Backlog produit (user stories) | C2 | Recadré POC | 100 % |
| 4. Analyse des risques | C1, C4 | Recadré POC | 100 % |
| 5. Plan des ressources | C3 | Recadré POC | 100 % |
| 6. Registre RGPD + éthique | C1, C4 | Recadré POC | 100 % |
| 7. Planning des sprints | C5 | Recadré POC | 100 % |
| 8. Support de soutenance | C1 → C5 | Enrichi (audit + notes) | 100 % |
| 9. Export PDF final | — | Terminé | 100 % |

**Légende statut :** À faire / En cours / Recadré POC / À régénérer / Terminé

---

## Livrable 1 — Note de cadrage

**Fichiers :** `docs/01-note-de-cadrage.md`
**Version :** 2.0 — recadrage POC

- [x] Contexte et enjeux métier (resserrés)
- [x] Vision produit + persona (Léa, 32 ans)
- [x] Périmètre POC : 5 use cases MUST (UC1-UC5) + 3 options (UC6-UC8)
- [x] Objectifs SMART de niveau POC
- [x] Stratégie technique **Azure (région UE)** + justification RGPD
- [x] Synthèse des risques majeurs
- [x] Gouvernance projet allégée

---

## Livrable 2 — Parties prenantes & RACI

**Fichier :** `docs/02-parties-prenantes.md`
**Version :** 2.0 — recadrage POC

- [x] Parties prenantes internes (équipe POC restreinte) + externes
- [x] Matrice Influence × Intérêt
- [x] Matrice RACI **simplifiée** (12 activités)
- [x] Plan de communication + prise de décision

---

## Livrable 3 — Backlog produit

**Fichiers :** `livrables/backlog-fashion-insta.xlsx`, `docs/06-backlog-stories.md`, `scripts/generate_backlog_xlsx.py`
**Version :** 2.0 — POC recadré

- [x] Backlog **global par use case** (logique POC)
- [x] UC1 Compte & connexion → UC8 Back-office
- [x] Priorisation MoSCoW (11 Must / 4 Should / 1 Could)
- [x] Estimation Fibonacci + critères d'acceptation
- [x] Roadmap 6 sprints proposée
- [x] **TOTAL : 16 stories / 136 points / 8 use cases**

---

## Livrable 4 — Analyse des risques

**Fichiers :** `livrables/analyse-risques.xlsx`, `docs/07-analyse-risques.md`, `scripts/generate_risques_xlsx.py`
**Version :** 2.0 — POC recadré

- [x] **10 risques essentiels** (resserrés, logique POC)
- [x] Familles : Équipe, IA/Modèle, RGPD/Légal, Adoption, Budget, Marché, Cybersécurité
- [x] Cotation Impact (0-3) × Probabilité (0-3) = Criticité
- [x] Focus pédagogique « risques données personnelles » (R3, R9, R10)
- [x] Plans d'action pour le Top 4 (risques élevés)
- [x] **TOTAL : 10 risques / 4 élevés / 6 moyens**

---

## Livrable 5 — Plan des ressources

**Fichiers :** `docs/03-ressources.md`, `livrables/budget-fashion-insta.xlsx`, `scripts/generate_budget_xlsx.py`
**Version :** 2.0 — POC recadré

- [x] RH au **TJM** (PO 600, DS junior 400, sous-traitant IA 800, Dev 450, UX 450, DPO 600 €/j)
- [x] Stack **Azure région UE** (App Service, PostgreSQL, Blob, AI Vision, ML, Key Vault, App Insights)
- [x] Budget **par use case** (MUST ~49 k€ < 50 k€ ; complet ~60 k€)
- [x] **Maintenance +20 %/an** (~10 k€ MUST)
- [x] **Étude de rentabilité** (seuil ~8,4 mois, sensibilité au taux de conversion)
- [x] **Projection 3 ans** (taux de conversion croissant) + **graphique coûts cumulés vs marge cumulée**
- [x] Export Excel 5 onglets (Synthèse, Détail RH par use case, Détail Azure, Rentabilité, Projection 3 ans)

---

## Livrable 6 — Registre RGPD + éthique

**Fichiers :** `livrables/registre-rgpd.xlsx`, `docs/04-ethique-rgpd.md`, `scripts/generate_registre_rgpd_xlsx.py`
**Version :** 2.0 — POC recadré

- [x] Cadre réglementaire (RGPD, AI Act, Loi I&L, ePrivacy, DSP2/PCI-DSS)
- [x] 5 traitements (T1-T5), 2 sensibles (T2, T3)
- [x] 2 AIPD (T2 photos garde-robe, T3 essayage virtuel) — hébergement **Azure UE**
- [x] Principes RGPD + droits utilisateurs mappés à UC5
- [x] Charte éthique IA (synthèse) + conformité AI Act (risque limité)
- [x] Mesures techniques & organisationnelles + plan d'action POC
- [x] **TOTAL : 5 traitements / 2 AIPD / 0 transfert hors UE**

---

## Livrable 7 — Planning des sprints

**Fichier :** `docs/05-planning-sprints.md`
**Version :** 2.0 — POC recadré

- [x] Méthodologie Scrum (sprints de 2 semaines, cérémonies allégées, DoR/DoD)
- [x] Planning **S0 + 6 sprints (~3 mois)**, vélocité ~22 pts
- [x] 5 jalons (J0 cadrage → J4 démo POC)
- [x] Gantt Mermaid POC
- [x] Sprint critique **S4 (essayage virtuel)**
- [x] Gestion de capacité (plan de glissement des options) + indicateurs de suivi

---

## Livrable 8 — Support de soutenance

**Fichiers :** `slides/index.html` (reveal.js via CDN) + `slides/README.md`
**Version :** 2.0 — POC recadré

- [x] Couverture + agenda
- [x] Contexte + vision + persona + périmètre POC + choix Azure UE
- [x] **C2** — Backlog (8 UC / 16 US / 136 pts) + exemple US-08
- [x] **C1** — Risques (10 essentiels) + focus données perso
- [x] **C3** — Ressources (TJM, Azure, budget ~49 k€, rentabilité)
- [x] **C4** — RGPD (5 traitements / 2 AIPD) + AI Act
- [x] **C5** — Planning (S0 + 6 sprints, 5 jalons)
- [x] Synthèse 5 compétences + conclusion
- [ ] Répétition / chronométrage (avant le jour J)

---

## Livrable 9 — Export PDF final

**Fichiers :** `livrables/pdf/*.pdf` + `scripts/export_pdf.ps1` + `scripts/print.css`

- [x] Régénéré le 2026-08-03 (docs de l'audit référentiel inclus : projection 3 ans, RGPD vulgarisé, burndown, recueil des besoins, impact environnemental)

---

## Journal de bord

| Date | Action / décision |
|---|---|
| 2026-05-22 | Initialisation, arborescence, version initiale (échelle entreprise) de tous les livrables |
| 2026-06-05 | **Recadrage POC** (retour tuteur) sur branche `fix/cadrage-poc` : chiffrage par use case au TJM, Azure région UE, +20 % maintenance, étude de rentabilité, ordre de grandeur ~50 k€ MUST |
| 2026-06-05 | Livrable 4 (ressources) réécrit + `generate_budget_xlsx.py` (TJM, use cases, Azure, rentabilité) |
| 2026-06-05 | Note de cadrage (01) recadrée POC + Azure UE |
| 2026-06-05 | Backlog ramené de 53 US / 444 pts à **16 US / 136 pts** (8 use cases) |
| 2026-06-05 | Risques ramenés de 36 à **10 risques essentiels** (4 élevés / 6 moyens) |
| 2026-06-05 | RGPD allégé (04 + script) : OVH/souverain → **Azure région UE**, 5 traitements / 2 AIPD conservés |
| 2026-06-05 | Parties prenantes (02) : équipe POC réduite + RACI simplifié |
| 2026-06-05 | Planning (05) : **S0 + 6 sprints (~3 mois)**, 5 jalons, S4 critique |
| 2026-06-05 | Slides recadrées POC (nouveaux chiffres) + README/AVANCEMENT mis à jour |
| 2026-06-12 | Budget : ajout onglet **Projection 3 ans** + **graphique** coûts cumulés vs marge cumulée (taux de conversion croissant) ; `docs/03-ressources.md` complété (§6.4). Risques & RGPD déjà couverts. |
| 2026-06-12 | Audit référentiel : comblé 4 manques — **C2** démarche de recueil des besoins (06), **C4** obligations RGPD vulgarisées (04), **C1** impact environnemental / juste dimensionnement Azure (07), **C5** burndown chart + suivi SCRUM (05). |
| 2026-06-12 | Mise au format de rendu : **livrable 2 = tableur unique** (`generate_livrable2_tableur.py` regroupe budget + registre RGPD + risques, 17 onglets) ; `build_rendu.py` produit les 3 livrables nommés `Nom_Prénom_n°_..._052026` dans `livrables/rendu/`. |
| 2026-06-12 | **Registre RGPD simplifié** (niveau étudiant / lisible) : suppression du jargon technique, libellés de sections en langage clair, colonne « IA ? » dans la liste. 5 traitements (T2/T3 = IA, AIPD). |
| 2026-08-03 | **Préparation soutenance** : slides enrichies (contexte aligné sur le brief officiel, slide « Du besoin au backlog » C2, slide « Projection 3 ans », obligations RGPD en clair, burndown, impact environnemental) + **notes de présentateur** sur chaque slide (touche `S`). |
| 2026-08-03 | Régénération complète : 4 xlsx sources, 8 PDF (`export_pdf.ps1`), 3 livrables de rendu (`build_rendu.py`) + zip `FashionInsta_Matignon_Kilian.zip`. |
| 2026-08-03 | **Fiches de révision** créées dans `revision/` (déroulé minuté, script par slide, fiches livrables, glossaire, Q&A anticipées, chiffres clés). |

---

## Liens utiles

- [Site CNIL — RGPD](https://www.cnil.fr/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Reveal.js](https://revealjs.com/)
- [Mermaid Gantt syntax](https://mermaid.js.org/syntax/gantt.html)
