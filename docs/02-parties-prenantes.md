# Parties prenantes & matrice RACI — Projet Fashion-Insta (POC)

> **Version :** 2.0 — POC recadré
> **Complément** de la [note de cadrage](./01-note-de-cadrage.md)

---

## 1. Parties prenantes

### 1.1 Internes

| Partie prenante | Rôle dans le POC | Attentes |
|---|---|---|
| **Sponsor** (Direction Générale) | Valide le projet, arbitre, finance | ROI, time-to-market |
| **Chef de projet / Product Owner** (Kilian) | Pilotage, priorisation, coordination | Livrables conformes, budget tenu |
| **Métier** (Alicia, Marketing/Mode) | Expression des besoins, validation produit | Adéquation au marché |
| **Data Scientist junior** | Implémentation des modèles IA | Encadrement, montée en compétences |
| **Sous-traitant IA** | Expertise IA (vision, recommandation) | Cahier des charges clair |
| **Développeur** | App mobile + backend sur Azure | Specs claires, périmètre maîtrisé |
| **UX/UI Designer** | Maquettes, parcours, tests utilisateurs | Validation UX précoce |
| **DPO** | Conformité RGPD, AIPD | Privacy by design, registre à jour |
| **DSI** | Intégration au SI, sécurité | Conformité, exploitabilité |

### 1.2 Externes

| Partie prenante | Rôle / Intérêt | Attentes |
|---|---|---|
| **Utilisatrices testeuses** | Bénéficiaires, retours du POC | Valeur d'usage, respect de la vie privée |
| **CNIL** | Autorité de contrôle RGPD | Conformité, transparence |
| **Microsoft Azure** | Hébergeur cloud (région France Central) | Contrat, DPA, SLA |
| **PSP** (option tunnel d'achat) | Paiement sécurisé certifié PCI-DSS | Volumétrie, paiement |

---

## 2. Matrice Influence × Intérêt

```
              FAIBLE INTÉRÊT          FORT INTÉRÊT
            ┌────────────────────┬────────────────────┐
   FORTE    │  TENIR SATISFAIT   │  GÉRER DE PRÈS     │
INFLUENCE   │  - CNIL            │  - Sponsor         │
            │                    │  - DSI / DPO       │
            │                    │  - Métier (Alicia) │
            │                    │  - Sous-traitant IA│
            ├────────────────────┼────────────────────┤
   FAIBLE   │  SURVEILLER        │  TENIR INFORMÉ     │
            │  - Azure (hébergeur)│ - Utilisatrices    │
            │  - PSP             │    testeuses       │
            └────────────────────┴────────────────────┘
```

| Quadrant | Stratégie | Fréquence |
|---|---|---|
| Gérer de près | Implication aux décisions (COPIL) | Mensuel + revues |
| Tenir satisfait | Communication régulière | Selon jalons |
| Tenir informé | Communication descendante + feedback | En continu pendant les tests |
| Surveiller | Suivi contractuel | Ponctuel |

---

## 3. Matrice RACI (POC)

**R** = Réalise · **A** = Responsable (rend des comptes) · **C** = Consulté · **I** = Informé

| Activité | Sponsor | Chef de projet/PO | Métier | DS junior | Sous-trait. IA | Dev | UX | DPO | DSI |
|---|---|---|---|---|---|---|---|---|---|
| Définir la vision & le périmètre | **A** | R | C | I | I | I | C | C | I |
| Rédiger la note de cadrage | A | **R** | C | I | I | I | I | C | C |
| Définir & prioriser le backlog | I | **A/R** | C | C | C | C | C | C | I |
| Concevoir l'architecture (Azure) | I | A | I | C | C | **R** | I | C | **C** |
| Implémenter les modèles IA | I | A | I | **R** | **C** | C | I | I | I |
| Développer l'app & le backend | I | A | I | I | I | **R** | C | I | C |
| Concevoir l'UX/UI | I | A | C | I | I | C | **R** | C | I |
| Registre RGPD & AIPD | I | A | C | C | C | C | I | **R** | C |
| Conformité AI Act / éthique | C | A | C | C | I | I | I | **R** | I |
| Suivre le budget | C | **A/R** | I | I | I | I | I | I | I |
| Animer le COPIL | C | **R/A** | C | I | I | I | I | C | C |
| Tests utilisateurs | I | A | **R** | I | I | C | C | C | I |

---

## 4. Communication

| Audience | Canal | Fréquence |
|---|---|---|
| Sponsor | COPIL + point de synthèse | Mensuel |
| Équipe | Point d'équipe + chat | Hebdomadaire |
| Métier (Alicia) | Revue de sprint / démo | Toutes les 2 semaines |
| DPO / DSI | Point ciblé conformité & sécurité | Selon jalons |
| Utilisatrices testeuses | In-app / e-mail | Pendant la phase de test |

Outils : gestion de projet (tableau Kanban), documentation versionnée (Git + Markdown), diagrammes Mermaid.

---

## 5. Prise de décision

| Type de décision | Qui décide |
|---|---|
| Périmètre, budget global | Sponsor (COPIL) |
| Priorisation du backlog | Chef de projet + Métier |
| Choix techniques | Chef de projet + DSI + sous-traitant IA |
| Conformité RGPD / éthique | DPO (veto possible) |
