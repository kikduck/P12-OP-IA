# Analyse des risques — Projet Fashion-Insta (POC)

> **Version :** 2.0 — POC recadré
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md)
> **Export Excel :** [`livrables/analyse-risques.xlsx`](../livrables/analyse-risques.xlsx)

---

## Méthode

Pour chaque risque on documente : le **facteur** (contexte), le **risque** (événement redouté), la **conséquence**, une cotation **Impact (0-3) × Probabilité (0-3) = Criticité**, puis des **actions préventives** et **correctives**.

| Criticité | Niveau | Action |
|---|---|---|
| 1-2 | Faible | Surveillance |
| 3-4 | Moyen | Actions préventives standard |
| 6 | Élevé | Plan d'action dédié + suivi |
| 9 | Critique | Plan prioritaire + remontée sponsor |

L'analyse est volontairement **resserrée** (logique POC) : **10 risques essentiels** couvrant les familles équipe, modèle IA, RGPD/légal, adoption, budget, marché et cybersécurité.

---

## Synthèse

| Niveau | Nombre |
|---|---|
| 🟠 Élevé | 4 |
| 🟡 Moyen | 6 |

Les **risques élevés** sont ceux directement issus du brief Fashion-Insta : équipe mobile partagée, dépendance au sous-traitant IA, sensibilité des photos personnelles, et pression concurrentielle.

---

## Tableau des risques

| ID | Famille | Risque | I | P | Criticité | Niveau |
|---|---|---|---|---|---|---|
| **R1** | Équipe | Équipe mobile partagée → indisponibilité | 3 | 2 | 6 | 🟠 Élevé |
| **R2** | Équipe | DS junior dépendant du sous-traitant IA | 3 | 2 | 6 | 🟠 Élevé |
| **R3** | RGPD / Légal | Fuite / mauvaise gestion des photos | 3 | 2 | 6 | 🟠 Élevé |
| **R8** | Marché | Concurrent plus rapide (time-to-market) | 3 | 2 | 6 | 🟠 Élevé |
| **R4** | IA / Modèle | Recommandations peu pertinentes | 2 | 2 | 4 | 🟡 Moyen |
| **R5** | IA / Modèle | Essayage virtuel 2D jugé peu réaliste | 2 | 2 | 4 | 🟡 Moyen |
| **R6** | Adoption | Onboarding photos jugé intrusif | 2 | 2 | 4 | 🟡 Moyen |
| **R7** | Budget | Dépassement du budget POC | 2 | 2 | 4 | 🟡 Moyen |
| **R9** | RGPD / Légal | Non-conformité RGPD / AI Act | 2 | 2 | 4 | 🟡 Moyen |
| **R10** | Cybersécurité | Vulnérabilité applicative / accès non autorisé | 2 | 2 | 4 | 🟡 Moyen |

> 💡 La matrice visuelle Impact × Probabilité et le détail des actions préventives/correctives sont dans le fichier [`analyse-risques.xlsx`](../livrables/analyse-risques.xlsx).

---

## Focus — Risques liés aux données personnelles (objectif C1)

Trois risques touchent directement les **données personnelles** (photos) :

| ID | Risque | Mesure structurante |
|---|---|---|
| **R3** | Fuite / mauvaise gestion des photos | Chiffrement, hébergement **Azure région UE**, accès restreint + journalisation, pas de données réelles en test |
| **R9** | Non-conformité RGPD / AI Act | DPO impliqué, registre à jour, droits utilisateurs (UC5), transparence des recommandations |
| **R10** | Vulnérabilité applicative | OWASP, revue de code, scan des dépendances, MFA + RBAC sur le back-office |

Ces risques sont maintenus à une probabilité modérée **grâce à l'investissement préventif** (RGPD-by-design). Sans ces mesures, leur criticité serait nettement plus élevée.

---

## Top 4 (risques élevés) — plans d'action

### 🟠 R1 — Équipe mobile partagée
*Issu du brief.* L'équipe mobile travaille en parallèle sur une autre app urgente.
**Prévention :** jours mobile dédiés engagés par la direction, backlog MoSCoW strict, stories courtes.
**Correction :** renfort prestataire, décalage des Should/Could, renégociation des dates au COPIL.

### 🟠 R2 — DS junior + dépendance au sous-traitant
*Issu du brief.* Le DS est junior et s'appuie sur un sous-traitant.
**Prévention :** transfert de compétences (pair-programming, revue de code), code détenu par Fashion-Insta, documentation.
**Correction :** prolonger la sous-traitance avec transfert renforcé, recruter un DS confirmé si besoin.

### 🟠 R3 — Fuite / mauvaise gestion des photos
*Issu du brief* (données sensibles).
**Prévention :** chiffrement, hébergement Azure région UE, accès restreint + logs, pas de données réelles en test.
**Correction :** plan de réponse à incident (notification CNIL < 72 h, information des utilisatrices, correctifs).

### 🟠 R8 — Concurrent plus rapide
*Issu du brief* (time-to-market).
**Prévention :** périmètre MUST resserré, veille concurrentielle, différenciation RGPD difficilement copiable.
**Correction :** lancer une version réduite, renforcer la communication sur la confiance / hébergement UE.

---

## Impact environnemental — infrastructure au juste besoin

Le projet prend en compte son **empreinte environnementale** en dimensionnant l'infrastructure **au plus près du besoin réel**, grâce au cloud **Azure** :

| Levier | Mise en œuvre | Bénéfice environnemental |
|---|---|---|
| **Pay-as-you-go** | On ne paie/consomme que les ressources réellement utilisées (pas de serveurs allumés en permanence) | Moins d'énergie gaspillée |
| **GPU à la demande** | Le calcul IA lourd (essayage 2D, entraînement) tourne **ponctuellement**, puis s'éteint | Pas de GPU qui tourne pour rien |
| **Services managés** | Mutualisation des serveurs Azure (datacenters optimisés) plutôt qu'un parc auto-hébergé | Meilleur taux d'utilisation matériel |
| **Stockage maîtrisé** | Purge automatique des données après 90 j, photos optionnelles | Moins de stockage = moins de ressources |
| **Région France Central** | Datacenters Azure avec un **mix électrique peu carboné** | Émissions de CO₂ réduites |

> 🌱 Pour un POC, ce **« juste dimensionnement »** évite d'investir dans une infrastructure surdimensionnée : on consomme uniquement ce qui est nécessaire à la démonstration de faisabilité, ce qui limite à la fois le **coût** et l'**impact environnemental**.

---

## Suivi des risques

- **Revue des risques** à chaque revue de sprint (toutes les 2 semaines).
- **Remontée au COPIL** (mensuel) des risques élevés.
- Mise à jour à tout nouvel événement ou risque détecté.

Régénération du fichier : `python scripts/generate_risques_xlsx.py`
