# Plan des ressources & budget — Projet Fashion-Insta (POC)

> **Version :** 2.0 — POC recadré
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md), [Backlog](./06-backlog-stories.md), [Analyse des risques](./07-analyse-risques.md)
> **Périmètre :** **Proof of Concept (POC)** — durée ~3 mois
> **Méthode de chiffrage :** par **use case**, ressources humaines au **TJM** (taux journalier moyen) + part **Azure** (région **France Central**, UE), puis **+20 % de maintenance/an** et **étude de rentabilité**.

---

## 1. Cadre et méthode

Ce document chiffre un **POC** : l'objectif n'est pas de construire la plateforme finale grand public, mais de **démontrer la faisabilité et la valeur** des briques IA (recommandation à partir de la garde-robe + essayage virtuel 2D) en respectant le RGPD.

**Principes de chiffrage (validés avec le tuteur) :**

1. On raisonne **par use case** (vue globale, pas story par story) pour faciliter l'estimation.
2. Les **ressources humaines** sont estimées en **jours-homme × TJM**.
3. Les **ressources matérielles** reposent sur des **services Azure** (région France Central → données hébergées en UE).
4. On ajoute **20 % du coût total par an** au titre de la **maintenance**.
5. On termine par une **étude de rentabilité** (panier moyen × taux de conversion).
6. **Ordre de grandeur visé pour le périmètre MUST : ~50 k€.** Les fonctionnalités facultatives sont chiffrées en supplément.

---

## 2. Ressources humaines

### 2.1 Équipe POC et TJM

L'équipe est volontairement **restreinte** (logique POC) et tient compte des contraintes du brief : Data Scientist **junior** épaulé par un **sous-traitant IA senior**, développeur partagé.

| Rôle | Mode | TJM (€ HT/j) |
|---|---|---|
| Chef de projet / Product Owner | Interne | 600 |
| Data Scientist junior | Interne | 400 |
| Sous-traitant Data Scientist senior (IA) | Externe | 800 |
| Développeur (back + mobile) | Interne | 450 |
| UX/UI Designer | Interne | 450 |
| DPO (conseil ponctuel) | Interne mutualisé | 600 |

> Les TJM sont des **moyennes marché** (coût complet employeur pour les internes, prix de prestation pour l'externe). Ils servent de base au chiffrage par use case.

### 2.2 Compétences clés et montée en compétences

- **DS junior** : Python, ML, fondamentaux Computer Vision. Encadré par le sous-traitant senior sur les modèles cœur (segmentation, embeddings, recommandation) → transfert de compétences progressif.
- **Sous-traitant IA senior** : Computer Vision + recommandation, mobilisé ponctuellement sur le use case cœur (UC3).
- **Développeur** : intégration de l'app et du backend sur Azure, branchement des services IA.

---

## 3. Ressources techniques (Azure, région UE)

### 3.1 Stack retenue

| Besoin | Service Azure (région France Central) | Rôle |
|---|---|---|
| Application & API | **Azure App Service** / Container Apps | Héberger le backend de l'app mobile |
| Base de données | **Azure Database for PostgreSQL** (Flexible Server) | Comptes, préférences, métadonnées |
| Stockage des photos | **Azure Blob Storage** (chiffré) | Photos garde-robe / selfies (données personnelles) |
| Vision par ordinateur | **Azure AI Vision** / Custom Vision | Détection & catégorisation des vêtements |
| Modèles IA & essayage 2D | **Azure Machine Learning** (compute GPU à la demande) | Segmentation, embeddings, compositing 2D |
| Secrets & supervision | **Azure Key Vault** + **Application Insights** | Sécurité des clés, monitoring |

> 🔒 **Argument RGPD :** tous les services sont déployés en **région France Central**. Les données personnelles (photos) **restent hébergées en UE**, ce qui soutient l'engagement « RGPD-by-design » du projet sans surcoût d'une infrastructure 100 % auto-hébergée.

### 3.2 Pourquoi Azure pour un POC

- Mise en route rapide (services managés → pas d'infrastructure à administrer).
- **Paiement à l'usage** : coût maîtrisé sur une courte durée de POC.
- Services IA prêts à l'emploi (Vision) qui accélèrent la preuve de concept.
- Région UE disponible → conformité RGPD réaliste.

---

## 4. Budget par use case

### 4.1 Détail des use cases MUST (cœur du POC)

| Use case | Détail RH (jours × TJM) | Coût RH |
|---|---|---|
| **UC1 — Compte & connexion** | Dev 6j ; PO 1j | **3 300 €** |
| **UC2 — Profil & préférences** | Dev 5j ; UX 2j | **3 150 €** |
| **UC3 — Garde-robe + recommandation + essayage 2D** *(cœur IA)* | DS junior 18j ; Sous-traitant IA 12j ; Dev 12j ; UX 4j | **24 000 €** |
| **UC4 — Recommandation par préférences / tendances** | DS junior 6j ; Dev 4j | **4 200 €** |
| **UC5 — Gestion des données personnelles (RGPD socle)** | Dev 5j ; DPO 2j | **3 450 €** |
| **Transverse** (gestion projet, archi, intégration, tests, déploiement) | PO 10j ; Dev 4j ; UX 3j | **9 150 €** |
| **Sous-total RH (MUST)** | | **47 250 €** |

### 4.2 Part Azure (MUST, POC ~3 mois)

| Service | Coût mensuel | Mois | Total |
|---|---|---|---|
| App Service / Container Apps | 90 € | 3 | 270 € |
| PostgreSQL Flexible (B-series) | 60 € | 3 | 180 € |
| Blob Storage (photos chiffrées) | 30 € | 3 | 90 € |
| Azure AI Vision / Custom Vision | 120 € | 3 | 360 € |
| Azure ML — compute GPU essayage 2D (à la demande) | — | ponctuel | ~500 € |
| Key Vault + Application Insights | 40 € | 3 | 120 € |
| **Sous-total Azure (MUST)** | | | **~1 520 €** |

### 4.3 Total MUST

| Poste | Montant |
|---|---|
| Ressources humaines (MUST) | 47 250 € |
| Azure (MUST) | 1 520 € |
| **TOTAL POC MUST** | **~49 k€** |

> ✅ **Ordre de grandeur respecté : ~49 k€ (< 50 k€)** pour le périmètre MUST.

### 4.4 Fonctionnalités facultatives (chiffrées en supplément)

| Use case | Priorité | Détail RH | Coût |
|---|---|---|---|
| **UC6 — Avis / feedback sur les recommandations** | Should | Dev 4j | 1 800 € |
| **UC7 — Tunnel d'achat + paiement** | Should | Dev 12j (+ intégration PSP en bac à sable) | 5 400 € |
| **UC8 — Back-office & gestion RGPD avancée** | Could | Dev 6j | 2 700 € |
| **Sous-total options (RH)** | | | 9 900 € |
| Part Azure additionnelle | | | ~400 € |
| **Sous-total options** | | | **~10,3 k€** |

> 💡 Le **tunnel d'achat/paiement** est volontairement classé en option : pour un POC, la priorité est de prouver la valeur de l'IA, pas de rejouer un e-commerce déjà existant chez Fashion-Insta. Les **frais bancaires PSP** (≈ 1,4 % + 0,25 €/transaction) sont calculés sur le chiffre d'affaires réel, hors budget de build.

### 4.5 Synthèse budgétaire

| Scénario | Build | Maintenance (20 %/an) | **Coût total an 1** |
|---|---|---|---|
| **POC MUST seul** | ~49 k€ | ~10 k€ | **~59 k€** |
| **POC complet (MUST + options)** | ~60 k€ | ~12 k€ | **~72 k€** |

---

## 5. Maintenance

Une **provision de maintenance de 20 % du coût de build par an** est prévue :

- corrections et évolutions mineures,
- coûts récurrents Azure (hébergement, IA, stockage) au-delà du POC,
- supervision (monitoring, sécurité, mises à jour de dépendances),
- ré-entraînement périodique léger des modèles.

→ **~10 k€/an** pour le périmètre MUST, **~12 k€/an** pour le périmètre complet.

---

## 6. Étude de rentabilité

Objectif : estimer en combien de temps le POC se rembourse, à partir du **panier moyen** et du **taux de conversion**.

### 6.1 Hypothèses (projection post-POC)

| Hypothèse | Valeur |
|---|---|
| Utilisateurs actifs mensuels (cible pilote) | 10 000 |
| Taux de conversion via recommandation | 2,5 % |
| Panier moyen (AOV) | 70 € |
| Marge commerciale nette moyenne | 40 % |

### 6.2 Calcul

- Commandes attribuées / mois = 10 000 × 2,5 % = **250 commandes**
- Chiffre d'affaires additionnel / mois = 250 × 70 € = **17 500 €**
- Marge dégagée / mois = 17 500 € × 40 % = **7 000 €**
- Coût total an 1 (POC MUST) ≈ **59 k€**
- **Seuil de rentabilité ≈ 59 000 / 7 000 ≈ 8,4 mois**

### 6.3 Sensibilité au taux de conversion

| Conversion | Commandes/mois | Marge/mois | Seuil de rentabilité |
|---|---|---|---|
| 2,0 % | 200 | 5 600 € | ~10,5 mois |
| **2,5 %** | **250** | **7 000 €** | **~8,4 mois** |
| 3,0 % | 300 | 8 400 € | ~7,0 mois |

> 📌 Estimation **d'ordre de grandeur** : le POC se rembourse en **environ 8 à 9 mois** dans l'hypothèse médiane, ce qui valide l'intérêt d'un passage à l'échelle si la preuve de concept est concluante.

### 6.4 Projection sur 3 ans (coûts vs rentabilité)

Le **taux de conversion progresse avec l'adoption** du produit. On projette donc 3 années avec un taux croissant, des coûts récurrents limités à la maintenance après l'an 1, et on compare les **coûts cumulés** à la **marge cumulée**.

| Année | Taux de conversion | Coût de l'année | Coût cumulé | Marge de l'année | Marge cumulée |
|---|---|---|---|---|---|
| **An 1** | 2,0 % | ~58,5 k€ (build + maint.) | ~58,5 k€ | ~67 k€ | ~67 k€ |
| **An 2** | 2,5 % | ~9,8 k€ (maintenance) | ~68,3 k€ | ~84 k€ | ~151 k€ |
| **An 3** | 3,0 % | ~9,8 k€ (maintenance) | ~78 k€ | ~101 k€ | ~252 k€ |

> 📈 La **marge cumulée dépasse les coûts cumulés dès la 1ʳᵉ année** (hypothèse de passage à l'échelle), puis l'écart se creuse fortement grâce à la montée du taux de conversion et à des coûts récurrents faibles. Le **graphique « Coûts cumulés vs marge cumulée »** est disponible dans l'onglet **Projection 3 ans** du fichier [`livrables/budget-fashion-insta.xlsx`](../livrables/budget-fashion-insta.xlsx).
>
> ⚠️ Hypothèse volontairement optimiste d'un déploiement à l'échelle (10 000 MAU) : à l'échelle réduite d'un POC, la marge réelle serait moindre — l'objectif ici est de **démontrer l'ordre de grandeur de la rentabilité** sur 3 ans.

---

## 7. Couverture de l'objectif pédagogique

✅ **C3 — Identifier les ressources humaines, techniques et financières d'un projet de data science**

- **Humaines** : équipe POC restreinte (DS junior + sous-traitant IA + dev + PO + UX + DPO), chiffrée au **TJM**.
- **Techniques** : stack **Azure** (région UE) adaptée à un POC, services managés et IA prêts à l'emploi.
- **Financières** : budget **par use case** (MUST ~49 k€ < 50 k€, complet ~60 k€), **+20 % de maintenance/an**, et **étude de rentabilité** (seuil ~8,4 mois).

---

## Annexes

- [Note de cadrage](./01-note-de-cadrage.md)
- [Backlog produit](./06-backlog-stories.md) — use cases détaillés en user stories
- [Analyse des risques](./07-analyse-risques.md)
- [Planning des sprints](./05-planning-sprints.md)
- Fichier de pilotage : [`livrables/budget-fashion-insta.xlsx`](../livrables/budget-fashion-insta.xlsx)
