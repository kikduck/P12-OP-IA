# Note de cadrage — Projet Fashion-Insta (POC)

> **Projet** : Application mobile de recommandation vestimentaire propulsée par l'IA
> **Nature** : **Proof of Concept (POC)** — durée ~3 mois
> **Sponsor** : Direction Générale du groupe Fashion-Insta
> **Chef de projet** : Kilian Matignon (AI Engineer)
> **Version** : 2.0 — recadrage POC

---

## Synthèse exécutive

Fashion-Insta souhaite une **application mobile** qui combine **Computer Vision** et **recommandation** pour proposer aux clientes des vêtements adaptés à leur garde-robe et à leurs goûts.

Cette note cadre un **POC** dont l'objectif est de **démontrer la faisabilité et la valeur** des briques IA clés — recommandation à partir de la garde-robe photographiée et **essayage virtuel 2D** — tout en respectant le **RGPD** (les photos sont des données personnelles).

Le POC s'appuie sur les services **Microsoft Azure** déployés en **région France Central (UE)** : mise en route rapide, coût maîtrisé à l'usage, et données hébergées en Union Européenne (argument RGPD réaliste). Un **concurrent direct** prépare une application similaire : le **time-to-market** est un enjeu fort.

---

## 1. Contexte et enjeux

### 1.1 Contexte marché

Le secteur de la **mode en ligne** poursuit sa croissance avec un déplacement vers le **m-commerce**. Les clientes attendent davantage de **personnalisation** et de services à valeur ajoutée (essayage virtuel, conseil). Une bonne recommandation réduit aussi les **retours produits**, ce qui a un impact direct sur la marge.

### 1.2 Contexte interne — Fashion-Insta

Fashion-Insta est un groupe de mode multimarque disposant d'un catalogue important et d'une base clients fidélisée. Côté équipe :

- un **Data Scientist junior** récemment recruté,
- qui s'appuie sur un **sous-traitant IA expérimenté** pour les briques techniques pointues,
- une équipe mobile **partagée** avec un autre projet en cours.

### 1.3 Pression concurrentielle

Un **concurrent direct** prépare une application similaire. Être le premier à proposer ces services est un avantage (notoriété, acquisition, données d'apprentissage).

### 1.4 Enjeu éthique & légal

Les photos (garde-robe, selfies) sont des **données personnelles**. La conformité **RGPD** et la prise en compte de l'**AI Act** conditionnent la confiance des utilisatrices et donc l'adoption.

---

## 2. Vision produit

> **Aider chaque cliente à composer la tenue qui lui ressemble, à partir de ce qu'elle possède déjà et de ce qu'elle aime, en respectant sa vie privée.**

| Pour qui | Quoi | Comment | Différence |
|---|---|---|---|
| Femmes 25-40 ans, urbaines, sensibles à la mode | Une app qui recommande des vêtements personnalisés et permet de les « essayer » virtuellement | À partir des photos de leur garde-robe et de leurs préférences | Recommandation utile **+ RGPD-by-design** (données hébergées en UE) |

---

## 3. Persona principal — Léa, 32 ans

| Caractéristique | Détail |
|---|---|
| Profil | Cadre en ville, achète surtout en ligne |
| Pain points | (1) Manque de temps, (2) « rien à se mettre » malgré une garde-robe pleine, (3) achats en ligne avec essayage hasardeux → retours, (4) recommandations génériques |
| Attentes | Conseil personnalisé, gain de temps, vêtements assortis à ce qu'elle a déjà, photos qui restent privées |

---

## 4. Périmètre fonctionnel

Le périmètre est exprimé sous forme de **use cases**, priorisés en **MoSCoW**. Le POC se concentre sur le **MUST** (cœur de la preuve de concept). Les autres use cases sont **facultatifs** et chiffrés en supplément (cf. [plan des ressources](./03-ressources.md)).

### 4.1 Use cases du POC (MUST)

| # | Use case | Description |
|---|---|---|
| **UC1** | Compte & connexion | Création de compte email + mot de passe, connexion sécurisée |
| **UC2** | Profil & préférences | Styles préférés, marques favorites, sources d'inspiration |
| **UC3** | Garde-robe + recommandation + essayage 2D | Photographier ses vêtements, recevoir des recommandations complémentaires, et visualiser un vêtement sur sa photo (compositing 2D) — **cœur IA** |
| **UC4** | Recommandation par préférences | Suggestions basées sur styles / marques / tendances |
| **UC5** | Gestion des données personnelles | Consentement, accès, modification, suppression, durée de conservation, purge auto |

### 4.2 Use cases facultatifs (Should / Could)

| # | Use case | Priorité |
|---|---|---|
| UC6 | Avis / feedback sur les recommandations | Should |
| UC7 | Tunnel d'achat + paiement | Should |
| UC8 | Back-office & gestion RGPD avancée | Could |

### 4.3 Hors périmètre POC

- Essayage virtuel **génératif** (diffusion) — envisagé après le POC.
- Fonctions sociales/communautaires, déclinaisons homme/enfant, marketplace.
- Vente d'articles hors catalogue du groupe ; stockage des photos hors UE.

---

## 5. Objectifs SMART (POC)

| ID | Objectif | Mesure | Échéance |
|---|---|---|---|
| O1 | Livrer un POC fonctionnel couvrant UC1 à UC5 | Démo de bout en bout sur un jeu de test | Fin du POC (~M+3) |
| O2 | Valider la qualité de la recommandation | Precision@5 ≥ 0,60 sur l'échantillon de test | Fin POC |
| O3 | Valider l'essayage virtuel 2D | Rendu jugé « convaincant » par ≥ 70 % d'un panel de testeuses | Fin POC |
| O4 | Respecter le RGPD sur les données photos | Consentement + droits + hébergement UE validés par le DPO | Avant la démo |
| O5 | Tenir le budget POC | ≤ ~50 k€ pour le périmètre MUST | Fin POC |

---

## 6. Indicateurs de succès (KPI)

### 6.1 KPI produit & business (projection si passage à l'échelle)

| Indicateur | Hypothèse de projection |
|---|---|
| Taux de conversion (recommandation → achat) | ~2,5 % |
| Panier moyen (AOV) | ~70 € |
| Marge commerciale nette | ~40 % |
| Réduction du taux de retour | objectif à confirmer en pilote |

> Ces valeurs alimentent l'**étude de rentabilité** du [plan des ressources](./03-ressources.md).

### 6.2 KPI qualité IA (POC)

| Indicateur | Cible POC |
|---|---|
| Precision@5 sur recommandations | ≥ 0,60 |
| Latence d'une recommandation | < 1,5 s |
| Latence de l'essayage 2D | < 4 s |

---

## 7. Stratégie technique — Azure, région UE

Le choix structurant pour un POC : **rapidité de mise en œuvre + coût maîtrisé + conformité RGPD réaliste**.

- **Services managés Azure** (région **France Central**) : App Service, PostgreSQL, Blob Storage, Azure AI Vision, Azure Machine Learning.
- **Données personnelles hébergées en UE** : les photos restent en région française → soutient l'engagement RGPD sans le coût d'une infrastructure 100 % auto-hébergée.
- **Chiffrement** at-rest (stockage) et in-transit (TLS), secrets dans **Key Vault**.

> Détails et chiffrage dans le [plan des ressources](./03-ressources.md).

---

## 8. Stratégie de différenciation

Face au concurrent, on ne se bat **pas** sur la puissance brute des modèles mais sur :

1. **Utilité de la recommandation** à partir de la garde-robe réelle de l'utilisatrice (pas seulement le catalogue).
2. **RGPD-by-design** : consentement clair (cases non pré-cochées), données hébergées en UE, droits faciles à exercer.
3. **Transparence** : « pourquoi cette recommandation ? » expliqué simplement.

---

## 9. Hypothèses & contraintes

### 9.1 Hypothèses

- Le catalogue produit expose une API utilisable pour le POC.
- Le **sous-traitant IA** est mobilisable sur la durée du POC.
- L'utilisatrice cible **accepte de photographier** sa garde-robe (à valider en test).

### 9.2 Contraintes

| Contrainte | Type | Conséquence |
|---|---|---|
| POC ~3 mois, budget ~50 k€ (MUST) | Délai / coût | Périmètre MUST strict, MoSCoW |
| Data Scientist junior | Compétence | Sous-traitance + transfert de compétences |
| Équipe mobile partagée | Ressource | Synchronisation avec l'autre projet |
| Photos = données personnelles | Réglementaire | RGPD, hébergement UE, chiffrement |
| Concurrent direct | Marché | Discipline de portée |

---

## 10. Risques majeurs — synthèse

Vue d'ensemble (détail dans [`07-analyse-risques.md`](./07-analyse-risques.md)).

| ID | Famille | Risque | Criticité |
|---|---|---|---|
| R1 | Équipe | Équipe mobile partagée → glissement | Élevée |
| R2 | Équipe | DS junior + dépendance au sous-traitant | Élevée |
| R3 | RGPD | Fuite / mauvaise gestion des photos | Élevée |
| R4 | Modèle IA | Qualité de recommandation insuffisante | Moyenne |
| R5 | Modèle IA | Essayage 2D jugé peu réaliste | Moyenne |
| R6 | Adoption | Onboarding photos jugé intrusif | Moyenne |
| R7 | Budget | Dépassement du budget POC | Moyenne |

---

## 11. Gouvernance projet (POC)

| Instance | Fréquence | Participants | Décisions |
|---|---|---|---|
| Comité de pilotage (COPIL) | Mensuel | Sponsor, Chef de projet, DPO | Go/No-Go, arbitrages, budget |
| Point d'équipe | Hebdomadaire | Équipe + sous-traitant | Avancement, blocages, technique |
| Revue de sprint | Toutes les 2 semaines | Équipe + métier | Validation des incréments |

→ Détails dans [`02-parties-prenantes.md`](./02-parties-prenantes.md) et [`05-planning-sprints.md`](./05-planning-sprints.md).

---

## Annexes

- [Parties prenantes & RACI](./02-parties-prenantes.md)
- [Plan des ressources & budget](./03-ressources.md)
- [Éthique & RGPD](./04-ethique-rgpd.md)
- [Planning des sprints](./05-planning-sprints.md)
- [Backlog produit](./06-backlog-stories.md)
- [Analyse des risques](./07-analyse-risques.md)
