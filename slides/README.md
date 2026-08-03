# Support de soutenance — P12 Fashion-Insta

Présentation reveal.js du cadrage du projet Fashion-Insta pour la soutenance OpenClassrooms.

## Comment l'ouvrir

### Option 1 — Double-clic (le plus simple)

Ouvrez `slides/index.html` directement dans un navigateur récent (Chrome, Firefox, Edge).
Les dépendances reveal.js sont chargées depuis un CDN, **une connexion internet est nécessaire**.

### Option 2 — Serveur local (recommandé pour la soutenance)

Pour éviter toute dépendance réseau le jour J :

```bash
# Depuis la racine du repo
python -m http.server 8000
# puis ouvrir http://localhost:8000/slides/
```

## Navigation

| Action | Raccourci |
|---|---|
| Slide suivante | `→` ou `Espace` |
| Slide précédente | `←` |
| Vue d'ensemble | `Esc` |
| Notes de présentateur | `S` |
| Plein écran | `F` |
| Aide | `?` |

## Export PDF

Reveal.js intègre un mode d'export PDF natif via Chrome :

1. Ouvrir l'URL avec le paramètre `?print-pdf` :
   `file:///.../slides/index.html?print-pdf`
2. `Ctrl+P` (ou `Cmd+P`)
3. Destination : « Enregistrer au format PDF »
4. Mise en page : **Paysage**
5. Marges : **Aucune**
6. Options : décocher « En-têtes et pieds de page », cocher « Graphiques d'arrière-plan »
7. Enregistrer

Le fichier `livrables/soutenance-fashion-insta.pdf` peut être généré ainsi en fin de projet.

## Structure des slides (recadrage POC)

1. Couverture
2. Agenda
3-8. Contexte (constats du brief), vision, périmètre POC, choix technique **Azure (région UE)**, objectifs SMART, parties prenantes
9-12. **C2** — Backlog (démarche de recueil des besoins + 8 use cases / 16 US / 136 pts + exemple US-08)
13-15. **C1** — Risques (10 essentiels + focus données personnelles)
16-21. **C3** — Ressources (TJM, stack Azure + impact environnemental, budget par use case ~49 k€, rentabilité ~8,4 mois, projection 3 ans)
22-24. **C4** — RGPD (5 traitements / 2 AIPD + obligations « en clair ») + AI Act + charte éthique
25-27. **C5** — Planning (S0 + 6 sprints, 5 jalons, cérémonies + burndown)
28. Synthèse 5 compétences
29. Conclusion / Q&A

**Notes de présentateur** : chaque slide contient le script oral dans `<aside class="notes">` — appuyer sur `S` pour la vue présentateur (script + chrono + slide suivante).

## Durée cible

- Présentation : **~20 minutes** (vérifier la durée exacte sur la page « Livrables et soutenance » OpenClassrooms)
- Discussion / Q&A : ~10 minutes (l'évaluateur joue un rôle : répondre en restant dans le scénario Fashion-Insta)
- Débrief : ~5 minutes

Le déroulé minuté complet est dans `revision/01-script-presentation.md`.

## Modifier la présentation

Les slides sont en HTML pur dans `index.html`, avec du CSS embarqué.
Les sections sont délimitées par `<section>` (une slide chacune).
