# Fiche 00 — Déroulé de la soutenance

## Format attendu (standard OpenClassrooms)

| Phase | Durée | Ce qui se passe |
|---|---|---|
| **Présentation** | **~20 min** | Vous déroulez les slides, sans interruption. L'évaluateur écoute et note. |
| **Discussion** | **~10 min** | L'évaluateur **joue un rôle** (client / sponsor Fashion-Insta) et challenge vos choix : budget, risques, RGPD, planning. |
| **Débrief** | **~5 min** | On sort du rôle. Retour de l'évaluateur sur la prestation. |

> ⚠️ **À vérifier avant le jour J** : la durée exacte de chaque phase est indiquée sur la page « Livrables et soutenance » du projet OpenClassrooms (et dans l'e-mail de convocation). Ajuster le script si la présentation dure 25 ou 30 min (dans ce cas : détailler davantage US par US et les plans d'action risques).

## Ce que l'évaluateur évalue (les 5 compétences)

| Compétence | Ce qu'il faut démontrer | Où c'est prouvé |
|---|---|---|
| **C1** | Analyser les risques du projet **et** ceux liés aux données personnelles | 10 risques cotés I×P, top 4 avec plans d'action, focus R3/R9/R10 (photos) |
| **C2** | Identifier les besoins métiers et les formaliser en **user stories** | Démarche de recueil (atelier → brief → validation) + backlog 16 US / 136 pts |
| **C3** | Identifier les ressources **humaines, techniques et financières** | TJM, stack Azure UE, budget par use case ~49 k€, maintenance +20 %, rentabilité |
| **C4** | Intégrer les contraintes **légales et éthiques** de la collecte de données | Registre CNIL 5 traitements, 2 AIPD, droits RGPD, AI Act, charte éthique |
| **C5** | **Piloter** le projet en planifiant les sprints | Scrum, S0 + 6 sprints, vélocité ~22, 5 jalons, burndown, plan de glissement |

## Les 3 livrables déposés

1. `Matignon_Kilian_1_backlog_052026.xlsx` — le backlog produit
2. `Matignon_Kilian_2_tableur_052026.xlsx` — tableur unique : dimensionnement + registre RGPD + risques (17 onglets)
3. `Matignon_Kilian_3_presentation_052026.html` — les slides (reveal.js)

Zip de dépôt : `FashionInsta_Matignon_Kilian.zip` (dans `livrables/rendu/`).

## Checklist matérielle — jour J

- [ ] **Tester la visio** (micro, caméra, partage d'écran) 15 min avant.
- [ ] Slides ouvertes **avant** la soutenance : `slides/index.html` (ou la copie de rendu) dans Chrome/Edge — connexion internet nécessaire (reveal.js en CDN). Plan B : lancer `python -m http.server 8000` depuis la racine et ouvrir `http://localhost:8000/slides/`.
- [ ] Mode présentateur testé : touche **`S`** (notes + chrono). Partager la fenêtre des slides, garder les notes sur l'autre écran.
- [ ] Avoir **les 2 xlsx ouverts** en arrière-plan : si une question porte sur un chiffre, montrer l'onglet plutôt que réciter.
- [ ] Avoir le PDF `00-dossier-complet.pdf` sous la main (recherche Ctrl+F rapide).
- [ ] Un verre d'eau, téléphone en silencieux, notifications désactivées (mode Ne pas déranger).
- [ ] Chrono visible (le mode présentateur en affiche un).

## Posture

- Parler **au présent du chef de projet** : « j'ai cadré », « j'ai priorisé », « je recommande le go ».
- Pendant la discussion : l'évaluateur incarne un rôle (souvent le sponsor ou Alicia). **Rester dans le jeu** : répondre comme si le POC allait vraiment se lancer lundi.
- Si une question déstabilise : reformuler (« si je comprends bien, la question porte sur… »), ça donne 10 secondes de réflexion.
- Une erreur détectée en live ne coûte presque rien si on la reconnaît : « bonne remarque, ce point mériterait d'être ajusté ainsi… ».
