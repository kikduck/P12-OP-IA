# Fiche 03 — Glossaire technique

> Chaque terme : définition **en une phrase simple**, comme si on l'expliquait au sponsor. C'est exactement ce qu'on attend en soutenance.

## Gestion de projet

| Terme | Définition simple |
|---|---|
| **POC (Proof of Concept)** | Version minimale qui **prouve que l'idée marche** (faisabilité + valeur) avant d'investir dans le produit complet. Ici : ~3 mois, ~49 k€. |
| **Cadrage** | Phase amont : définir le pourquoi, le quoi, le qui, le combien et le quand — avant de développer. |
| **Note de cadrage** | Le document qui fige vision, périmètre, objectifs, contraintes, gouvernance. |
| **User story** | Besoin exprimé du point de vue de l'utilisateur : « En tant que… je veux… afin de… », avec critères d'acceptation. |
| **Use case** | Regroupement fonctionnel de plusieurs stories (ex. UC3 = garde-robe + reco + essayage). On chiffre par use case. |
| **Backlog** | Liste ordonnée et priorisée de tout ce qu'il y a à construire. |
| **MoSCoW** | Méthode de priorisation : **M**ust (indispensable), **S**hould (important), **C**ould (optionnel), **W**on't (pas cette fois). |
| **Points Fibonacci** | Estimation **relative** de complexité (1, 3, 5, 8, 13, 20) — pas des jours. L'écart croissant force à trancher. |
| **Vélocité** | Nombre de points qu'une équipe livre par sprint (ici ~22). Sert à prévoir : 136 pts / 22 ≈ 6 sprints. |
| **Scrum** | Cadre agile : sprints courts, rôles (PO, équipe), cérémonies (planning, daily, review, rétro). |
| **Sprint** | Itération de durée fixe (ici 2 semaines) qui livre un incrément démontrable. |
| **DoR (Definition of Ready)** | Conditions pour qu'une story **entre** en sprint (critères rédigés, estimée, RGPD validé si sensible). |
| **DoD (Definition of Done)** | Conditions pour qu'une story soit **finie** (critères passants, code revu, testé, validé PO). |
| **Burndown chart** | Courbe du « reste à faire » en points pendant le sprint ; si elle reste au-dessus de l'idéale, on dérape. |
| **Kanban** | Tableau visuel À faire / En cours / Fait (ici GitHub Projects). |
| **Jalon (milestone)** | Point de passage avec décision (J0 go POC → J4 go/no-go produit). |
| **Gantt** | Diagramme calendaire des phases (fait en Mermaid, versionnable dans Git). |
| **COPIL** | Comité de pilotage : sponsor + chef de projet + DPO, mensuel, décide (go/no-go, budget, arbitrages). |
| **RACI** | Matrice des responsabilités : **R**éalise, **A** (responsable, rend des comptes — un seul par activité), **C**onsulté, **I**nformé. |
| **Matrice influence × intérêt** | Classement des parties prenantes → stratégie : gérer de près / tenir satisfait / tenir informé / surveiller. |
| **TJM** | Taux Journalier Moyen : coût d'une journée d'un profil (coût complet employeur en interne, prix de vente pour un prestataire). Chiffrage = jours × TJM. |
| **Time-to-market** | Délai pour arriver sur le marché — critique ici car un concurrent prépare la même app. |
| **AOV / panier moyen** | Montant moyen d'une commande (hypothèse : 70 €). |
| **Taux de conversion** | % d'utilisateurs qui achètent suite à une recommandation (hypothèses : 2 → 3 % selon l'année). |
| **Seuil de rentabilité** | Moment où la marge cumulée couvre les coûts (59 k€ / 7 k€ par mois ≈ 8,4 mois). |

## IA / Data

| Terme | Définition simple |
|---|---|
| **Computer Vision** | IA qui « comprend » les images — ici : détecter et catégoriser les vêtements sur les photos. |
| **Segmentation** | Isoler précisément l'objet (le vêtement) du reste de l'image, pixel par pixel. |
| **Embedding** | Représentation d'une image/objet en **vecteur de nombres** ; deux vêtements similaires ont des vecteurs proches → c'est ce qui permet de recommander. Ce sont des **données dérivées** : on les supprime aussi lors de l'effacement RGPD. |
| **Système de recommandation** | Algorithme qui propose des articles pertinents à partir de la garde-robe (similarité d'embeddings) et/ou des préférences déclarées. |
| **Compositing 2D** | Superposer l'image du vêtement sur la photo de l'utilisatrice (essayage virtuel « simple », par opposition à la génération d'image par IA générative — hors périmètre POC). |
| **Precision@5** | Sur les 5 premières recommandations, proportion de pertinentes. Objectif POC : ≥ 0,60 (3 sur 5). |
| **Model card** | Fiche d'identité d'un modèle : ce qu'il fait, données d'entraînement, limites — demandée par la transparence AI Act. |
| **Ré-entraînement** | Mettre à jour le modèle avec de nouvelles données (prévu en maintenance, léger). |
| **MAU** | Monthly Active Users — utilisateurs actifs par mois (hypothèse de projection : 10 000). |

## RGPD / Légal

| Terme | Définition simple |
|---|---|
| **RGPD** | Règlement européen (2016/679) qui encadre les données personnelles : base légale, droits, sécurité, responsabilité. |
| **Donnée personnelle / sensible** | Toute info sur une personne identifiable. Les **photos** (garde-robe, selfie avec visage) en font partie et sont traitées ici comme sensibles. |
| **Traitement** | Toute opération sur des données personnelles (collecte, stockage, analyse IA…). Le projet en a **5** (T1-T5). |
| **Registre des traitements** | Inventaire obligatoire (**article 30**) de tous les traitements — modèle CNIL utilisé dans le tableur. |
| **AIPD / DPIA** | Analyse d'Impact relative à la Protection des Données (**article 35**) : obligatoire pour les traitements à risque élevé. Ici **2** : T2 (photos garde-robe) et T3 (essayage selfie). Conclusion : risque résiduel acceptable. |
| **Base légale** | Justification du traitement : **consentement** (T2, T3, T4), **contrat** (T1, T5). |
| **Consentement** | Libre, spécifique, éclairé, univoque : case **jamais pré-cochée**, par finalité, retirable à tout moment. |
| **Minimisation** | Ne collecter que le nécessaire : photos optionnelles, mode « sans IA » possible. |
| **Droits des personnes** | Accès (art. 15), rectification (16), effacement (17), portabilité (20), opposition/retrait (7, 21) — tous implémentés dans UC5 (US-12). |
| **Purge automatique** | Suppression automatique après inactivité ; durée de conservation paramétrable, défaut **90 jours** (US-13). |
| **Privacy by design / by default** | Conformité pensée dès la conception / réglages les plus protecteurs par défaut. |
| **DPO** | Délégué à la Protection des Données : conseille, valide (AIPD), droit de veto dans le projet. |
| **CNIL** | Autorité française de contrôle. En cas de fuite : **notification sous 72 h** + information des personnes. |
| **DPA** | Data Processing Agreement : contrat avec un sous-traitant de données (signé avec Microsoft Azure). |
| **AI Act** | Règlement européen sur l'IA (2024/1689), classe les systèmes par risque : interdit / haut risque / **risque limité** (nous) / minimal. Pour nous : obligations de **transparence** (dire que c'est de l'IA, marquer l'essayage « simulation », model cards). |
| **ePrivacy** | Règles sur cookies/traceurs : opt-in. |
| **DSP2 / PCI-DSS** | Sécurité des paiements (3D-Secure 2) / norme carte bancaire — via un **PSP certifié**, on ne stocke jamais les numéros de carte (concerne l'option UC7). |
| **PSP** | Prestataire de Services de Paiement (ex. Stripe, Adyen). Frais ≈ 1,4 % + 0,25 €/transaction. |

## Technique / Azure

| Terme | Définition simple |
|---|---|
| **Azure App Service / Container Apps** | Hébergement managé du backend (l'API de l'app mobile). |
| **Azure Database for PostgreSQL** | Base de données relationnelle managée : comptes, préférences, métadonnées. |
| **Azure Blob Storage** | Stockage d'objets (les photos), chiffré. |
| **Azure AI Vision / Custom Vision** | Service de vision prêt à l'emploi : détection/catégorisation des vêtements. |
| **Azure Machine Learning** | Plateforme pour entraîner/déployer nos modèles (segmentation, embeddings, essayage), **GPU à la demande**. |
| **Azure Key Vault** | Coffre-fort des secrets (clés, mots de passe d'API). |
| **Application Insights** | Supervision : latence, erreurs, usage. |
| **Région France Central** | Datacenters Azure en France → données personnelles **hébergées en UE**. |
| **Chiffrement at-rest / in-transit** | Données chiffrées stockées (AES-256) / en transit (TLS 1.3). |
| **RBAC** | Contrôle d'accès par rôles : chacun n'accède qu'à ce dont il a besoin. |
| **MFA** | Authentification multi-facteurs (imposée aux admins). |
| **JWT** | Jeton signé pour authentifier les requêtes de l'app (US-02). |
| **OWASP** | Référentiel des vulnérabilités web majeures — base de la revue sécurité (R10). |
| **CI/CD** | Intégration/déploiement continus : tests et mises en production automatisés (monté en S0). |
| **Pay-as-you-go** | Facturation à l'usage — clé pour un POC court et pour le juste dimensionnement environnemental. |
