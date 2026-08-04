# Planning des sprints — Projet Fashion-Insta (POC)

> **Version :** 2.0 — POC recadré
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md), [Backlog](./06-backlog-stories.md), [Risques](./07-analyse-risques.md), [Ressources](./03-ressources.md)
> **Périmètre :** POC ~3 mois — 1 sprint de setup + 6 sprints de 2 semaines

---

## 1. Méthodologie

### 1.1 Cadre : **Scrum**

| Paramètre | Choix |
|---|---|
| Durée d'un sprint | **2 semaines** (10 jours ouvrés) |
| Nombre de sprints | **S0 (setup) + 6 sprints** |
| Vélocité cible | **~22 points / sprint** |
| Total à livrer | **136 points** (cf. backlog) |

### 1.2 Cérémonies

| Cérémonie | Fréquence | Durée | Objectif |
|---|---|---|---|
| **Sprint Planning** | Début de sprint | 1–2 h | Sélection des stories |
| **Daily** | Quotidien | 15 min | Synchronisation, blocages |
| **Sprint Review** | Fin de sprint | 1 h | Démo + feedback métier (Alicia) |
| **Rétrospective** | Fin de sprint | 45 min | Amélioration continue |
| **COPIL** | Mensuel | 1 h | Validation des jalons (sponsor, DPO) |

### 1.3 Definition of Ready / Done (rappel)

- **DoR :** format respecté, critères d'acceptation rédigés, pondération estimée, données identifiées, conformité RGPD validée par le DPO si données sensibles.
- **DoD :** critères d'acceptation passants, code revu, testé, sans régression, validé par le Product Owner.

---

## 2. Phasage et jalons

```mermaid
gantt
    title POC Fashion-Insta — Planning (~3 mois)
    dateFormat YYYY-MM-DD
    excludes weekends

    section Cadrage
    Cadrage (note, backlog, risques, RGPD, budget)  :done, cad, 2026-06-01, 2026-06-12
    section Setup
    S0 Setup (Azure, CI/CD, design)                  :s0, 2026-06-15, 10d
    section Build POC
    S1 Compte + préférences + consentement           :s1, after s0, 10d
    S2 Garde-robe + IA segmentation                  :s2, after s1, 10d
    S3 Recommandations                               :s3, after s2, 10d
    S4 Essayage virtuel 2D (critique)                :crit, s4, after s3, 10d
    S5 RGPD complet + feedback                       :s5, after s4, 10d
    S6 Options (tendances, achat, back-office)       :s6, after s5, 10d
    section Clôture
    Validation DPO + démo POC                        :milestone, demo, after s6, 0d
```

| Jalon | Quand | Décision attendue |
|---|---|---|
| **J0 — Cadrage validé** | Fin cadrage | Go POC (COPIL) |
| **J1 — Archi Azure prête** | Fin S0 | Go build |
| **J2 — Cœur IA fonctionnel** | Fin S4 | Validation qualité essayage / reco |
| **J3 — RGPD validé** | Fin S5 | Validation DPO |
| **J4 — Démo POC** | Fin S6 | Go / No-Go produit (COPIL) |

---

## 3. Découpage en sprints

| Sprint | Objectif | User stories | Points |
|---|---|---|---|
| **S0** | Setup : archi Azure (App Service, PostgreSQL, Blob, AI Vision/ML), CI/CD, design system, contrat d'API | — | — |
| **S1** | Compte, préférences et consentement RGPD socle | US-01, US-02, US-03, US-11 | 21 |
| **S2** | Garde-robe + détection/catégorisation IA | US-05, US-06 | 21 |
| **S3** | Moteur de recommandation (garde-robe + préférences) | US-07, US-10 | 21 |
| **S4** | **Essayage virtuel 2D (sprint critique)** | US-08, US-09 | 28 |
| **S5** | Droits RGPD complets + feedback | US-12, US-13, US-14 | 21 |
| **S6** | Options : tendances, tunnel d'achat, back-office | US-04, US-15, US-16 | 24 |
| **TOTAL** | | **16 stories** | **136** |

### Points d'attention par sprint

- **S2–S3 (IA) :** dépendance au sous-traitant IA ; suivre la qualité des modèles (R sur qualité IA).
- **S4 (essayage) :** sprint le plus lourd (28 pts) ; plan B = affichage côte à côte si le compositing n'est pas assez réaliste ; tests utilisateurs en parallèle.
- **S5 (RGPD) :** revue DPO obligatoire avant la démo.
- **S6 (options) :** stories Should/Could — déplaçables hors POC si la capacité manque.

---

## 4. Gestion de capacité

| Levier | Application |
|---|---|
| Buffer | Vélocité cible volontairement prudente (~22 pts) |
| Si retard | Décaler les Should/Could de S6 (US-04, US-15, US-16) hors POC |
| Si avance | Renforcer les tests et la qualité des modèles IA |

---

## 5. Suivi et pilotage du projet

### 5.1 Outils de suivi SCRUM

| Cérémonie / outil | Rôle dans le pilotage |
|---|---|
| **Daily Scrum** (15 min/jour) | Synchroniser l'équipe, remonter les blocages au plus tôt |
| **Sprint Review** (fin de sprint) | Démontrer l'incrément au métier et recueillir le feedback |
| **Rétrospective** (fin de sprint) | Améliorer la façon de travailler sprint après sprint |
| **Tableau Kanban** (GitHub Projects) | Visualiser l'avancement des stories (À faire / En cours / Fait) |
| **Burndown chart** | Suivre le « reste à faire » en points et anticiper les dérapages |

### 5.2 Burndown chart (exemple — sprint à 22 points)

Le **burndown chart** compare l'**idéal** (consommation régulière des points) au **réel** : si la courbe réelle reste au-dessus de l'idéale, le sprint est en retard.

```mermaid
xychart-beta
    title "Burndown — Sprint type (22 points sur 10 jours)"
    x-axis "Jours du sprint" [J1, J2, J3, J4, J5, J6, J7, J8, J9, J10]
    y-axis "Points restants" 0 --> 22
    line "Idéal" [22, 19.8, 17.6, 15.4, 13.2, 11, 8.8, 6.6, 4.4, 2.2]
    line "Réel" [22, 22, 20, 18, 16, 15, 12, 8, 5, 0]
```

> 📉 Lecture : ici l'équipe démarre un peu lentement (courbe réelle au-dessus de l'idéale jusqu'à J6) puis **rattrape** pour livrer les 22 points à J10. Un burndown qui ne descend pas = alerte à traiter en daily.

### 5.3 Indicateurs de suivi

| Indicateur | Cible | Outil |
|---|---|---|
| Vélocité (pts / sprint) | ~22 | Tableau Kanban (GitHub Projects) |
| Reste à faire (par sprint) | → 0 à la fin du sprint | **Burndown chart** |
| Stories livrées | 100 % des MUST | Dashboard |
| Qualité reco (precision@5) | ≥ 0,60 | Évaluation sur jeu de test |
| Latence essayage | quelques secondes | Application Insights |
| Conformité RGPD | Validation DPO | Registre + AIPD |

---

## 6. Couverture des objectifs pédagogiques

✅ **C5 — Piloter le projet en planifiant les sprints**

- Méthodologie Scrum cadrée (sprint, cérémonies, DoR/DoD).
- Planning POC réaliste : S0 + 6 sprints, 136 points, 5 jalons.
- Gantt Mermaid versionnable.
- Gestion de capacité (buffer, plan de glissement).
- Suivi/pilotage : daily, review, rétrospective, Kanban et **burndown chart**.
- Indicateurs de suivi chiffrés.

---

## Annexes

- [Note de cadrage](./01-note-de-cadrage.md)
- [Parties prenantes & RACI](./02-parties-prenantes.md)
- [Plan des ressources](./03-ressources.md)
- [Éthique & RGPD](./04-ethique-rgpd.md)
- [Backlog produit](./06-backlog-stories.md)
- [Analyse des risques](./07-analyse-risques.md)
