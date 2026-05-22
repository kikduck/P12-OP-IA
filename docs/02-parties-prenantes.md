# Parties prenantes & matrice RACI — Projet Fashion-Insta

> **Version :** 1.0 — 2026-05-22
> **Document complémentaire** de la [note de cadrage](./01-note-de-cadrage.md)

---

## 1. Identification des parties prenantes

### 1.1 Parties prenantes internes

| Partie prenante | Rôle dans le projet | Attentes principales |
|---|---|---|
| **Sponsor exécutif** (Direction Générale) | Porteur stratégique, valide le projet et arbitre les décisions majeures | ROI, time-to-market, image de marque |
| **Alicia (Direction Marketing / Mode)** | Référente métier, animatrice de l'expression de besoins | Adéquation au marché, expérience utilisatrice, marque |
| **Direction des Ventes** | Maximisation des ventes, gestion du catalogue | Conversion, AOV, retours produits |
| **Chef de projet IA** (Kilian Matignon) | Pilotage projet, cadrage, coordination équipes | Réussite globale, livrables conformes, sprints tenus |
| **Data Scientist junior** | Implémentation des modèles IA, monté en compétence | Encadrement, formation, accès aux ressources |
| **Sous-traitant IA** (prestataire externe) | Expertise IA pointue, modèles core (CV, recommandation) | Cahier des charges clair, intégration fluide, paiement |
| **Lead développeur backend** | API, microservices, intégration au SI | Architecture cohérente, dette technique maîtrisée |
| **Équipe Mobile** (iOS + Android, 2–3 devs) | Implémentation de l'app mobile | Specs claires, priorisation, charge de travail soutenable |
| **Équipe UX/UI** | Maquettes, prototypes, design system | Validation UX précoce, A/B tests |
| **DSI** | Infrastructure, sécurité, intégration au SI existant | Conformité, sécurité, exploitabilité |
| **DPO** (Délégué à la Protection des Données) | Conformité RGPD, validation des traitements, AIPD | Privacy by design, registre à jour, gestion des incidents |
| **RSSI** (Sécurité) | Sécurité opérationnelle, gestion des risques cyber | Chiffrement, audits, plan de réponse aux incidents |
| **Direction Juridique** | Conformité AI Act, contrats, CGU | Mitigation des risques légaux |
| **Direction Financière** | Budget, suivi des coûts | Respect du budget, FinOps |
| **Service Achats** | Sélection et contractualisation des prestataires (cloud souverain, sous-traitant IA) | Coût optimal, conditions contractuelles solides |
| **Service Client** | Support utilisateur, gestion des demandes RGPD opérationnelles | Outillage, formation, procédures |

### 1.2 Parties prenantes externes

| Partie prenante | Rôle / Intérêt | Attentes |
|---|---|---|
| **Utilisatrices finales** (clientes) | Bénéficiaires de l'application | Valeur d'usage, respect de la vie privée, simplicité |
| **CNIL** | Autorité de contrôle RGPD | Conformité, transparence, capacité de réponse aux contrôles |
| **Marques partenaires** | Visibilité dans le catalogue de recommandation | Présence équitable, données de performance |
| **Hébergeur cloud souverain** (OVHcloud / Scaleway) | Fournisseur d'infrastructure | Contrat clair, SLA, paiement |
| **Fournisseurs SaaS / APIs** (Google Vision, Algolia, etc.) | Briques techniques non sensibles | Volumétrie prévisible, paiement |
| **Auditeurs externes** (sécurité, RGPD, éthique IA) | Audits avant mise en production | Documentation complète, accès aux preuves |
| **Influenceurs & blogs** | Sources d'inspiration référencées dans l'app | Partenariats, sourcing éditorial |
| **Concurrents directs** | Acteurs concurrentiels (à surveiller, pas à associer) | — |
| **Investisseurs** (si Fashion-Insta est cotée) | Pilotage de la stratégie groupe | Communication financière, performance |

---

## 2. Matrice Influence × Intérêt

Cette matrice oriente la stratégie de communication et d'engagement.

```
              FAIBLE INTÉRÊT          FORT INTÉRÊT
            ┌────────────────────┬────────────────────┐
            │                    │                    │
   FORTE    │  TENIR SATISFAIT   │  GÉRER DE PRÈS     │
            │                    │                    │
INFLUENCE   │  - Direction       │  - Sponsor         │
            │    Générale (en    │  - DSI             │
            │    général)        │  - DPO             │
            │  - Investisseurs   │  - Métier (Alicia) │
            │  - CNIL            │  - Sous-traitant IA│
            │                    │  - Équipe Mobile   │
            ├────────────────────┼────────────────────┤
            │                    │                    │
   FAIBLE   │  SURVEILLER        │  TENIR INFORMÉ     │
            │                    │                    │
            │  - Concurrents     │  - Utilisatrices   │
            │  - Auditeurs       │    (bêta-testeuses)│
            │    externes        │  - Marques         │
            │  - Hébergeur cloud │    partenaires     │
            │  - Fournisseurs    │  - Service client  │
            │    SaaS            │  - Influenceurs    │
            │                    │                    │
            └────────────────────┴────────────────────┘
```

### Stratégie d'engagement par quadrant

| Quadrant | Stratégie | Fréquence | Canaux |
|---|---|---|---|
| **Gérer de près** | Implication forte aux décisions, COPIL/COTECH | Hebdo/Bimensuel | Réunions, démos, dashboards live |
| **Tenir satisfait** | Communication régulière, alertes en cas de blocage | Mensuel | Reporting, points formels |
| **Tenir informé** | Communication descendante claire, recueil de feedback | Bimensuel | Newsletter, in-app, bêta-tests |
| **Surveiller** | Veille passive, alertes événements importants | Trimestriel | Veille concurrentielle, audits planifiés |

---

## 3. Matrice RACI

**Légende :**
- **R** = Responsible (réalise)
- **A** = Accountable (rend des comptes, une seule personne)
- **C** = Consulted (consulté)
- **I** = Informed (informé)

| Activité projet | Sponsor | Chef de projet | Métier (Alicia) | DS junior | Sous-trait. IA | Lead Backend | Lead Mobile | UX/UI | DSI | DPO | RSSI | Juridique | Finance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Définir la vision produit** | **A** | R | C | I | I | I | I | C | I | C | I | I | I |
| **Rédiger la note de cadrage** | **A** | **R** | C | I | I | I | I | I | C | C | I | C | C |
| **Définir le backlog produit** | I | **A** | **R** | C | C | C | C | C | I | C | I | I | I |
| **Prioriser les user stories** | C | **A** | **R** | C | I | C | C | C | I | C | I | I | I |
| **Concevoir l'architecture technique** | I | **A** | I | C | C | **R** | C | I | **R** | C | C | I | I |
| **Choisir les briques IA (build/buy)** | I | **A** | I | **R** | C | C | I | I | C | C | C | I | C |
| **Sélectionner le cloud souverain** | I | **A** | I | I | I | C | I | I | **R** | C | C | C | C |
| **Implémenter les modèles IA core** | I | A | I | C | **R** | C | I | I | I | I | I | I | I |
| **Fine-tuner les modèles open source** | I | A | I | **R** | C | I | I | I | I | I | I | I | I |
| **Développer les APIs backend** | I | A | I | I | I | **R** | C | I | C | I | C | I | I |
| **Développer l'application mobile** | I | A | C | I | I | C | **R** | C | I | I | I | I | I |
| **Concevoir l'UX/UI** | I | A | C | I | I | I | C | **R** | I | C | I | I | I |
| **Sécuriser le système** | I | A | I | I | I | C | C | I | C | C | **R** | I | I |
| **Rédiger le registre RGPD** | I | A | C | C | C | C | C | I | C | **R** | C | C | I |
| **Réaliser l'AIPD** | I | A | C | C | C | I | I | I | C | **R** | C | C | I |
| **Valider la conformité AI Act** | I | A | C | I | I | I | I | I | I | C | I | **R** | I |
| **Définir la charte éthique IA** | C | **A** | C | C | C | I | I | I | I | C | I | C | I |
| **Mesurer biais dataset** | I | A | I | **R** | C | I | I | I | I | C | I | I | I |
| **Suivre le budget** | C | **A** | I | I | I | I | I | I | C | I | I | I | **R** |
| **Recruter / mobiliser ressources** | C | **A** | I | I | I | I | I | I | C | I | I | I | C |
| **Animer le COPIL** | C | **R/A** | C | I | I | I | I | I | C | C | C | C | C |
| **Animer le COTECH** | I | **R/A** | I | C | C | C | C | C | C | I | I | I | I |
| **Bêta-tests utilisateurs** | I | A | **R** | I | I | I | C | C | I | C | I | I | I |
| **Mise en production** | I | **A** | C | C | C | C | C | I | **R** | C | C | I | I |
| **Communication / Lancement** | C | A | **R** | I | I | I | I | C | I | I | I | C | I |

---

## 4. Communication

### 4.1 Plan de communication

| Audience | Canal | Fréquence | Contenu type |
|---|---|---|---|
| Sponsor | COPIL + slide deck | Bimensuel | Avancement, jalons, risques, décisions à prendre |
| COTECH | Visio + tableau Kanban | Hebdomadaire | Dépendances, blocages, qualité, dette technique |
| Équipe projet | Daily stand-up + Slack | Quotidien | Synchronisation rapide |
| DSI/DPO | Réunion ciblée | Mensuel | Conformité, sécurité, choix techniques |
| Métier (Alicia) | Sprint review + démos | Bi-hebdomadaire | Validation incrément produit |
| Direction Générale | Tableau de bord | Mensuel | KPI macro, alertes |
| Utilisatrices bêta | In-app + email | Hebdomadaire en bêta | Nouveautés, recueil feedback |

### 4.2 Outillage de communication

- **Chat** : Slack / Teams — canaux dédiés (`#projet-fi-mobile`, `#projet-fi-ia`, `#projet-fi-rgpd`)
- **Gestion** : Jira ou GitHub Projects (backlog, sprints, burndown)
- **Documentation** : Git (markdowns versionnés) + Confluence pour la doc produit utilisatrice
- **Reporting** : Dashboard Metabase / Looker Studio (KPI produit + business)
- **Modélisation diagrammes** : Mermaid (versionnable dans Git)

---

## 5. Cadre de prise de décision

| Type de décision | Qui décide | Délai max |
|---|---|---|
| Vision, périmètre majeur, budget global | Sponsor (validation COPIL) | 2 semaines |
| Priorisation backlog | Chef de projet + Métier (Product Owner conjoint) | Sprint planning |
| Choix techniques structurants | Chef de projet + DSI + Tech leads | 1 semaine |
| Choix techniques opérationnels | Tech leads | Quotidien |
| Conformité RGPD / éthique | DPO + Juridique (veto possible) | 1 semaine |
| Communication externe | Direction Marketing + Sponsor | Avant tout post |
| Réponse incident sécurité | RSSI (autorité immédiate) | Temps réel |
