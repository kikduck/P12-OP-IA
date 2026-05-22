# P12 — Cadrage d'un projet IA : Fashion-Insta

> Projet 12 du parcours **OpenClassrooms — AI Engineer**
> Objectif : cadrer de bout en bout un projet IA pour le groupe **Fashion-Insta** (application mobile de recommandation vestimentaire).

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
├── docs/                              ← Livrables au format Markdown
│   ├── 01-note-de-cadrage.md
│   ├── 02-parties-prenantes.md
│   ├── 03-ressources.md
│   ├── 04-ethique-rgpd.md
│   └── 05-planning-sprints.md
├── livrables/                         ← Livrables finaux (formats bureautiques)
│   ├── backlog-fashion-insta.xlsx
│   ├── analyse-risques.xlsx
│   ├── registre-rgpd.ods
│   └── soutenance/                    ← Slides reveal.js
└── ressources/                        ← Documents fournis (intacts)
    ├── Contexte_projet_Fashion_Insta.pdf
    ├── Expression_besoins_Fashion_Insta.pdf
    └── ...templates...
```

---

## Livrables attendus

1. **Note de cadrage** — vision, périmètre, objectifs, parties prenantes
2. **Backlog produit** — user stories priorisées (format Scrum)
3. **Analyse des risques** — matrice Impact × Probabilité × Criticité + actions
4. **Plan ressources** — équipe, stack technique, budget
5. **Registre RGPD** — modèle CNIL adapté au projet + considérations éthiques
6. **Planning des sprints** — Gantt + découpage agile
7. **Support de soutenance** — slides reveal.js

L'avancement détaillé de chaque livrable est dans [`AVANCEMENT.md`](./AVANCEMENT.md).

---

## Workflow git

- Branche principale : `main`
- Une branche par livrable : `feat/note-cadrage`, `feat/backlog`, `feat/risques`, `feat/ressources`, `feat/rgpd`, `feat/planning`, `feat/soutenance`
- Commits suivant [Conventional Commits](https://www.conventionalcommits.org/) : `feat:`, `docs:`, `chore:`, `fix:`…

---

## Auteur

**Kilian Matignon** — OpenClassrooms, parcours AI Engineer (2026)
