# Analyse des risques — Projet Fashion-Insta

> **Version :** 1.0 — 2026-05-22
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md)
> **Export Excel :** [`livrables/analyse-risques.xlsx`](../livrables/analyse-risques.xlsx)

---

## Méthodologie

### Démarche

L'analyse des risques suit la méthode classique projet : pour chaque risque identifié, on documente :
1. **Facteur de risque** (le contexte qui rend le risque possible)
2. **Événement redouté** (ce qui peut survenir)
3. **Conséquence** (ce qui se produit alors)
4. **Impact narratif** (effet en coût, délai, qualité, satisfaction client)
5. **Cotation Impact (0-3) et Probabilité (0-3)**
6. **Criticité = Impact × Probabilité**
7. **Actions préventives** (pour éviter l'événement)
8. **Actions correctives** (si l'événement se produit malgré tout)

### Échelles de cotation

**Impact (0-3)**
| Note | Niveau | Définition |
|---|---|---|
| 0 | Négligeable | Aucun effet notable sur le projet |
| 1 | Faible | Effet limité, absorbable dans le projet |
| 2 | Important | Effet significatif sur coût, délai ou qualité |
| 3 | Critique | Effet majeur, peut remettre en cause le projet |

**Probabilité (0-3)**
| Note | Niveau | Définition |
|---|---|---|
| 0 | Très improbable | Survenance théorique |
| 1 | Peu probable | Survenance possible mais rare |
| 2 | Probable | Survenance attendue dans le cours du projet |
| 3 | Très probable | Survenance quasi-certaine |

**Criticité (Impact × Probabilité)**
| Score | Niveau | Action requise |
|---|---|---|
| 0 | Nul | Pas d'action |
| 1-2 | Faible (vert) | Surveillance passive |
| 3-4 | Moyen (jaune) | Actions préventives standard |
| 6 | Élevé (orange) | Plan d'action dédié + suivi régulier |
| 9 | Critique (rouge) | Plan d'action prioritaire + remontée sponsor |

---

## Synthèse

**36 risques** identifiés répartis sur **10 familles**.

### Distribution par niveau

| Niveau | Nombre | % |
|---|---|---|
| 🔴 Critique | 1 | 3 % |
| 🟠 Élevé | 10 | 28 % |
| 🟡 Moyen | 23 | 64 % |
| 🟢 Faible | 2 | 5 % |

### Distribution par famille

| Famille | # Risques | Criticité moyenne | Commentaire |
|---|---|---|---|
| Équipe | 4 | 5,75 | Tension forte (DS junior + mobile partagée) |
| Délai | 3 | 5,33 | Pression concurrentielle |
| Budget | 2 | 5,00 | Surcoût souveraineté assumé |
| IA / Modèle | 6 | 5,00 | Complexité technique |
| RGPD / Légal | 5 | 4,40 | Bien maîtrisé via stratégie |
| Cybersécurité | 4 | 4,25 | Cible attractive (données sensibles) |
| Adoption | 4 | 5,25 | Persona à valider |
| Marché | 2 | 4,00 | Veille continue |
| Infrastructure | 3 | 4,00 | Cloud souverain stable |
| Éthique | 3 | 3,67 | Audit régulier prévu |

### Matrice Impact × Probabilité

```
                  Probabilité →
                  0           1           2           3
Impact ↓        Très impr.  Peu probable  Probable   Très probable
─────────────  ─────────── ─────────── ─────────── ─────────────
3 Critique     [   0  ]    [  R03,16,18,│ [ R01,10,│ [ R02      ]
               [      ]    [  20*,22,33,│ [   11,23│ [          ]
               [ Nul  ]    [  36         │ [   26,31│ [ Critique ]
                           [  Moyen     ]│ [   Élevé│
─────────────  ─────────── ─────────── ─────────── ─────────────
2 Important    [   0  ]    [   R24      ]│ [ R04,06,│ [ R13,25, ]
               [      ]    [            ]│ [  07,09,│ [   27    ]
               [ Nul  ]    [  Faible    ]│ [  12,14,│ [          ]
                                          [  15,17,│ [   Élevé  ]
                                          [  19,21,│
                                          [  28,29,│
                                          [  30,32,│
                                          [  34,35 │ Moyen
─────────────  ─────────── ─────────── ─────────── ─────────────
1 Faible       [  Nul  ]   [   0        ]│ [   0   ]│ [   0      ]
                            [  Faible    ]│ [ Faible│ [  Moyen   ]
─────────────  ─────────── ─────────── ─────────── ─────────────
0 Négligeable  [  Nul  ]   [    Nul     ]│ [  Nul  ]│ [   Nul    ]
```

*\*R20 : criticité réelle 2 (Impact 2 × Proba 1)*

> 💡 **Le détail visuel coloré est dans l'onglet "Matrice I×P" du fichier Excel.**

---

## Top 5 des risques majeurs

### 🔴 R02 — Équipe mobile partagée avec un autre projet urgent (Criticité 9 — CRITIQUE)

> *Étant donné que les développeurs de l'application mobile travaillent en parallèle sur une autre application urgente, si l'équipe mobile n'est pas suffisamment disponible pour tenir le rythme du sprint, alors le planning glissera et nous perdrons l'avantage concurrentiel.*

**Pourquoi critique** : c'est explicitement signalé dans le brief Fashion-Insta comme un facteur de risque. La probabilité est très forte (équipe déjà mobilisée ailleurs) et l'impact direct sur le délai (donc sur l'avantage concurrentiel).

**Plan d'action prioritaire** :
- Engagement formel du sponsor sur 2-3 ETP mobile dédiés dès M+1 (à inscrire au PV du COPIL de lancement)
- Backup en prestataire externe pré-identifié
- Backlog MoSCoW strict pour absorber les aléas

### 🟠 R01 — DS junior + dépendance sous-traitant (Criticité 6 — ÉLEVÉ)

**Spécifique au brief** : "Le Data Scientist est junior, il s'appuie sur un sous-traitant pour réaliser les modèles".

**Plan d'action** : transfert de compétences formalisé sur 6 mois, formation MLOps, code source intégralement détenu par Fashion-Insta.

### 🟠 R10 — Qualité IA insuffisante / CTR sous l'objectif (Criticité 6 — ÉLEVÉ)

**Spécifique IA** : la valeur business dépend de la pertinence des recos. Si le modèle sous-performe, les KPI s'écroulent.

**Plan d'action** : dataset diversifié, fine-tuning itératif, A/B testing en bêta, métriques precision@K en continu, boucle de feedback intégrée au ré-entraînement hebdomadaire.

### 🟠 R11 — Biais de représentativité dans le dataset (Criticité 6 — ÉLEVÉ)

**Enjeu éthique majeur** : un biais (sous-représentation de certaines morphologies/ethnies) entraîne discrimination → sanction AI Act + crise réputationnelle.

**Plan d'action** : audit du dataset à la conception, métriques d'équité par sous-groupe, charte éthique validée par DPO + Juridique, comité éthique trimestriel.

### 🟠 R26 — MAU réelles inférieures à 50 k à M+3 (Criticité 6 — ÉLEVÉ)

**Risque business** : si l'adoption ne suit pas, ROI du projet remis en question.

**Plan d'action** : plan marketing solide (acquisition + ASO + influence), bêta fermée pour roder l'app, programme d'ambassadrices, suivi MAU/WAU/DAU hebdo.

---

## Vue par famille

### Famille Équipe (4 risques, criticité moyenne 5,75)

| ID | Risque | Criticité |
|---|---|---|
| R01 | DS junior + dépendance sous-traitant | 🟠 6 |
| R02 | Équipe mobile partagée avec autre projet | 🔴 9 |
| R03 | Dépendance forte au sous-traitant IA | 🟡 3 |
| R04 | Bus factor faible / indispo ressource clé | 🟡 4 |

**Stratégie globale** : transfert de compétences agressif, documentation systématique, vivier de prestataires pré-qualifiés.

### Famille Délai (3 risques, criticité moyenne 5,33)

| ID | Risque | Criticité |
|---|---|---|
| R05 | Concurrent en course | 🟠 6 |
| R06 | Scope creep | 🟡 4 |
| R07 | Dépendances inter-équipes | 🟡 4 |

**Stratégie globale** : périmètre MoSCoW strict, change request formel, architecture API contractuelle pour parallélisation.

### Famille Budget (2 risques, criticité moyenne 5,00)

| ID | Risque | Criticité |
|---|---|---|
| R08 | Surcoût infra souveraine EU | 🟠 6 |
| R09 | Dépassement sous-traitance IA | 🟡 4 |

**Stratégie globale** : FinOps dès le démarrage, contrat sous-traitance au forfait, optimisation continue (quantization, cache).

### Famille IA / Modèle (6 risques, criticité moyenne 5,00)

| ID | Risque | Criticité |
|---|---|---|
| R10 | Qualité reco insuffisante (CTR < 12 %) | 🟠 6 |
| R11 | Biais dataset / discrimination | 🟠 6 |
| R12 | Hallucinations / mauvaises associations | 🟡 4 |
| R13 | Data drift en production | 🟡 6 |
| R14 | Latence inférence sous pic de charge | 🟡 4 |
| R15 | Essayage virtuel 2D jugé peu réaliste | 🟡 4 |

**Stratégie globale** : MLOps mature dès le MVP (monitoring, drift detection, ré-entraînement hebdo), métriques d'équité, contraintes métier en post-traitement.

### Famille RGPD / Légal (5 risques, criticité moyenne 4,40)

| ID | Risque | Criticité |
|---|---|---|
| R16 | Fuite de photos personnelles | 🟡 3 |
| R17 | Non-conformité RGPD détectée par CNIL | 🟡 4 |
| R18 | Non-conformité AI Act au lancement | 🟡 3 |
| R19 | Faille sous-traitant (responsabilité conjointe) | 🟡 4 |
| R20 | Cloud Act US | 🟢 2 |

**Stratégie globale** : DPO impliqué dès le cadrage, AIPD réalisée, audit RGPD pré-lancement, **uniquement** des sous-traitants européens pour les données personnelles, chiffrement at-rest et in-transit. La cotation faible reflète l'investissement préventif fort (sinon ces risques seraient bien plus élevés).

### Famille Cybersécurité (4 risques, criticité moyenne 4,25)

| ID | Risque | Criticité |
|---|---|---|
| R21 | Attaque DDoS au lancement | 🟡 4 |
| R22 | Compromission compte admin | 🟡 3 |
| R23 | Vulnérabilité applicative exploitée | 🟠 6 |
| R24 | Attaque adversariale sur modèles | 🟢 2 |

**Stratégie globale** : OWASP Top 10 par défaut, MFA admin, SAST/DAST en CI/CD, test d'intrusion avant chaque release majeure, bug bounty post-lancement.

### Famille Adoption (4 risques, criticité moyenne 5,25)

| ID | Risque | Criticité |
|---|---|---|
| R25 | UX onboarding photos jugée intrusive | 🟠 6 |
| R26 | MAU < 50 k à M+3 | 🟠 6 |
| R27 | Mauvaise rétention J+7/J+30 | 🟠 6 |
| R28 | Mauvaises notes App Store | 🟡 4 |

**Stratégie globale** : tests UX en amont (5+ rounds), bêta fermée, onboarding progressif (valeur dès J0 sans garde-robe), plan marketing solide.

### Famille Marché (2 risques, criticité moyenne 4,00)

| ID | Risque | Criticité |
|---|---|---|
| R29 | Concurrent sort une version supérieure | 🟡 4 |
| R30 | Évolution réglementaire | 🟡 4 |

**Stratégie globale** : veille concurrentielle hebdomadaire, veille juridique continue, architecture flexible sur les points sensibles.

### Famille Infrastructure (3 risques, criticité moyenne 4,00)

| ID | Risque | Criticité |
|---|---|---|
| R31 | Panne cloud souverain | 🟡 3 |
| R32 | Scaling insuffisant en pic | 🟡 4 |
| R33 | Sauvegardes corrompues | 🟡 3 |

**Stratégie globale** : architecture multi-zones, PCA testé, stratégie 3-2-1 pour les sauvegardes, tests de restauration mensuels.

### Famille Éthique (3 risques, criticité moyenne 3,67)

| ID | Risque | Criticité |
|---|---|---|
| R34 | Renforcement stéréotypes | 🟡 4 |
| R35 | Body shaming involontaire | 🟡 4 |
| R36 | Mauvaise gestion crise réputationnelle | 🟡 3 |

**Stratégie globale** : charte éthique IA, comité éthique trimestriel, plan de crise documenté, exercices de simulation annuels.

---

## Risques liés à la gestion des données personnelles (focus pédagogique)

Conformément à l'objectif pédagogique **C1 — Analyser les risques inhérents au projet et à la gestion des données personnelles**, voici une vue spécifique sur les risques touchant aux données personnelles :

| ID | Risque (données perso) | Criticité | Mesure structurante |
|---|---|---|---|
| R11 | Biais dataset → discrimination | 🟠 6 | Métriques d'équité par sous-groupe, charte éthique |
| R16 | Fuite de photos personnelles | 🟡 3 | Chiffrement at-rest + RBAC + audit |
| R17 | Non-conformité RGPD | 🟡 4 | Registre + AIPD + DPO impliqué |
| R18 | Non-conformité AI Act | 🟡 3 | Documentation modèles, explicabilité native |
| R19 | Faille sous-traitant | 🟡 4 | DPA + certifications + audits annuels |
| R20 | Cloud Act US | 🟢 2 | Zéro Big Tech US sur les données perso |
| R22 | Compromission admin | 🟡 3 | MFA + RBAC + logs d'accès |
| R23 | Vulnérabilité applicative | 🟠 6 | OWASP + SAST/DAST + pentests |
| R33 | Sauvegardes corrompues | 🟡 3 | Stratégie 3-2-1 + tests mensuels |

**La probabilité de chaque risque RGPD est volontairement maintenue à 1** car nous avons décidé de positionner le projet sur une stratégie "RGPD-by-design" avec investissement préventif fort. La cotation reflète l'efficacité attendue de ces mesures. Sans cet investissement, plusieurs de ces risques seraient cotés 6-9 (élevés à critiques).

---

## Plan de suivi des risques

### Gouvernance

- **Revue des risques en COTECH** (hebdomadaire) : nouveaux risques détectés, mises à jour de criticité, suivi des actions.
- **Revue stratégique en COPIL** (bimensuelle) : top 5 risques, plans d'action des risques élevés et critiques.
- **Risk owner** : chaque risque a un propriétaire désigné (chef de projet, DSI, DPO, tech lead) qui en assure le suivi.

### Indicateurs de pilotage

| Indicateur | Cible | Fréquence |
|---|---|---|
| Nombre de risques critiques actifs | 0 (à terme) | Hebdo |
| Nombre de risques élevés actifs | ≤ 5 | Hebdo |
| Taux d'action préventive exécutée | 100 % | Mensuel |
| Nombre d'incidents survenus | 0 majeurs | Continu |
| Délai de réaction sur incident | < 1 h | Continu |

### Mise à jour

Cette analyse est révisée :
- À chaque fin de sprint (2 semaines)
- Lors de l'identification d'un nouveau risque
- Lors de tout incident
- Avant chaque jalon majeur (revue de cadrage, fin de sprint, mise en production)

---

## Annexe — Export Excel

L'analyse complète est disponible dans [`livrables/analyse-risques.xlsx`](../livrables/analyse-risques.xlsx) avec 4 onglets :

1. **Risques** : liste détaillée des 36 risques (format Fashion-Insta enrichi)
2. **Matrice I×P** : matrice visuelle Impact × Probabilité avec les IDs des risques par cellule
3. **Synthèse familles** : agrégation par famille
4. **Légende** : guide de lecture

Pour régénérer le fichier Excel :

```bash
python scripts/generate_risques_xlsx.py
```
