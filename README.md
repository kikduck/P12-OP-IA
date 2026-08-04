# P12 — Cadrage d'un projet IA : Fashion-Insta

> Projet 12 du parcours **OpenClassrooms — AI Engineer**
> Objectif : cadrer un **Proof of Concept (POC)** de projet IA pour le groupe **Fashion-Insta** (application mobile de recommandation vestimentaire).
> Périmètre volontairement resserré (projet étudiant) : chiffrage **par use case au TJM**, infrastructure **Azure (région UE)**, budget MUST **~49 k€ (< 50 k€)**.
>
> **Dépôt GitHub :** [kikduck/P12-OP-IA](https://github.com/kikduck/P12-OP-IA)

---

## Contexte projet

Le groupe **Fashion-Insta** souhaite lancer une application mobile innovante qui s'appuie sur l'intelligence artificielle pour proposer des **recommandations vestimentaires personnalisées** :

- À partir de la **garde-robe** photographiée de l'utilisateur (Computer Vision).
- À partir de ses **préférences** (styles, marques, influenceurs).
- Avec une fonctionnalité d'**essayage virtuel** (afficher le vêtement proposé sur la photo de l'utilisateur).
- Intégrant le **e-commerce** complet (panier, commande, paiement).
- Dans un **respect strict du RGPD** (les images étant des données personnelles sensibles).

Un **concurrent direct** prépare une application similaire : le **time-to-market** est critique.

---

## Objectifs pédagogiques du projet

| # | Compétence visée |
|---|------------------|
| C1 | Analyser les risques inhérents au projet et à la gestion des données personnelles |
| C2 | Identifier les besoins métiers et les formaliser sous forme de **user stories** |
| C3 | Identifier les ressources **humaines, techniques et financières** |
| C4 | Intégrer le respect des contraintes **légales et éthiques** relatives à la collecte de données |
| C5 | **Piloter** ou participer au pilotage du projet en planifiant les différents sprints |

---

## Structure du dépôt

```
P12/
├── README.md                          ← Ce fichier
├── AVANCEMENT.md                      ← Tableau de bord de progression
├── docs/                              ← 7 livrables narratifs au format Markdown
│   ├── 01-note-de-cadrage.md
│   ├── 02-parties-prenantes.md
│   ├── 03-ressources.md
│   ├── 04-ethique-rgpd.md
│   ├── 05-planning-sprints.md
│   ├── 06-backlog-stories.md
│   └── 07-analyse-risques.md
├── livrables/                         ← Livrables finaux (Excel + PDF)
│   ├── backlog-fashion-insta.xlsx     ← 16 user stories / 8 use cases / 136 pts
│   ├── analyse-risques.xlsx           ← 10 risques / matrice I×P
│   ├── budget-fashion-insta.xlsx      ← POC ~49 k€ MUST + maintenance + rentabilité
│   ├── registre-rgpd.xlsx             ← 5 traitements + 2 AIPD
│   └── pdf/                           ← PDFs (dossier complet monolithique inclus)
├── slides/                            ← Support de soutenance reveal.js (29 slides + notes présentateur)
│   ├── index.html
│   └── README.md
├── revision/                          ← Préparation de la soutenance
│   ├── GUIDE_SOUTENANCE.md            ← Script mot à mot slide par slide (0:00 → 20:00)
│   ├── FICHE_SYNTHESE.md              ← Synthèse complète du projet en un document
│   ├── 00-deroule-soutenance.md       ← Format, timing, checklist jour J
│   ├── 01-script-presentation.md      ← Script minuté slide par slide (~20 min)
│   ├── 02-fiches-livrables.md         ← Chaque livrable : contenu, méthode, preuve
│   ├── 03-glossaire.md                ← Termes techniques expliqués simplement
│   ├── 04-questions-reponses.md       ← ~40 Q&A anticipées pour la discussion
│   └── 05-chiffres-cles.md            ← Les chiffres à connaître par cœur
├── scripts/                           ← Générateurs reproductibles
│   ├── generate_backlog_xlsx.py
│   ├── generate_risques_xlsx.py
│   ├── generate_budget_xlsx.py
│   ├── generate_registre_rgpd_xlsx.py
│   ├── export_pdf.ps1                 ← Pipeline MD → PDF (Pandoc + Edge)
│   └── print.css                      ← Feuille de style d'impression
└── ressources/                        ← Documents fournis (intacts)
    ├── Contexte_projet_Fashion_Insta.pdf
    ├── Expression_besoins_Fashion_Insta.pdf
    └── ...templates...
```

---

## Livrables produits (mappage compétences)

| # | Livrable | Format | Compétence(s) |
|---|---|---|---|
| 1 | **Note de cadrage** — vision, périmètre POC, persona, objectifs, gouvernance | MD + PDF | C1, C2 |
| 2 | **Parties prenantes & RACI** — équipe POC + matrice influence × intérêt | MD + PDF | C1, C2 |
| 3 | **Backlog produit** — 16 user stories / 8 use cases priorisées MoSCoW + Fibonacci | MD + XLSX + PDF | **C2** |
| 4 | **Analyse des risques** — 10 risques / matrice I×P / top 4 / focus données perso | MD + XLSX + PDF | **C1** |
| 5 | **Plan ressources** — équipe au TJM, stack Azure (UE), budget par use case + rentabilité | MD + XLSX + PDF | **C3** |
| 6 | **Registre RGPD + Éthique IA** — 5 traitements / 2 AIPD / charte / AI Act | MD + XLSX + PDF | C1, **C4** |
| 7 | **Planning des sprints** — Gantt Mermaid + S0 et 6 sprints + 5 jalons | MD + PDF | **C5** |
| 8 | **Support de soutenance** — slides reveal.js | HTML | toutes |

L'avancement détaillé de chaque livrable est dans [`AVANCEMENT.md`](./AVANCEMENT.md).

Pour la **soutenance**, le document à remettre au mentor est `livrables/pdf/00-dossier-complet.pdf` (2,1 Mo, TOC global).

---

## Workflow git

- Branche principale : `main` (toutes les fonctionnalités y sont mergées)
- Une branche par livrable : `feat/note-cadrage`, `feat/backlog`, `feat/risques`, `feat/ressources`, `feat/rgpd`, `feat/planning`, `feat/soutenance`, `feat/export-pdf`
- Chaque livrable : 1 commit `feat()` détaillé + 1 commit `merge()` no-ff vers `main` (préservation de la traçabilité)
- Commits suivant [Conventional Commits](https://www.conventionalcommits.org/) : `feat:`, `docs:`, `chore:`, `fix:`, `merge:`…

```bash
git log --oneline --graph --all   # pour visualiser l'historique complet
```

---

## Auteur

**Kilian Matignon** — OpenClassrooms, parcours AI Engineer (2026)
