# Éthique & RGPD — Projet Fashion-Insta

> **Version :** 1.0 — 2026-05-22
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md)
> **Documents liés :** [`livrables/registre-rgpd.xlsx`](../livrables/registre-rgpd.xlsx) (registre des traitements complet)

---

## 1. Cadre réglementaire applicable

### 1.1 Textes principaux

| Texte | Domaine | Conséquence pour le projet |
|---|---|---|
| **RGPD** (UE 2016/679) | Données personnelles | Registre des traitements, AIPD, droits utilisateurs, DPO |
| **Loi Informatique & Libertés** (FR, modifiée) | Données personnelles FR | Application nationale du RGPD |
| **AI Act** (UE 2024/1689) | Systèmes d'IA | Classification du risque, transparence, gouvernance, documentation |
| **ePrivacy** (directive 2002/58/CE) | Cookies & traceurs | Bandeau de consentement, opt-in |
| **DSP2** | Paiement | Authentification forte 3D-Secure 2 |
| **PCI-DSS** (standard) | Carte bancaire | Pas de stockage CB côté Fashion-Insta, recours à un PSP certifié |
| **NIS2** (UE 2022/2555) | Cybersécurité | Gestion d'incidents, sécurité de la chaîne d'approvisionnement |
| **DSA** (Digital Services Act) | Services numériques | Modération, transparence (la plateforme commerciale est de taille modeste mais doit anticiper) |

### 1.2 Lignes directrices CNIL & EDPB

- Position CNIL sur l'IA (recommandations 2023-2026)
- Lignes directrices EDPB sur le consentement, le profilage, le transfert international
- Recommandations CNIL sur la sécurité des données personnelles
- Guide CNIL sur les AIPD

---

## 2. Cartographie des traitements

Le projet Fashion-Insta met en œuvre **5 traitements principaux**. Chacun est documenté dans une fiche dédiée du [registre RGPD](../livrables/registre-rgpd.xlsx).

| Réf | Traitement | Finalité principale | Données sensibles ? | AIPD requise |
|---|---|---|---|---|
| **T1** | Gestion des comptes utilisatrices | Authentification, profil, gestion RGPD | Non | Non |
| **T2** | Recommandation IA basée sur photos de garde-robe | Computer Vision sur photos personnelles | **Oui** (images) | **Oui** |
| **T3** | Essayage virtuel 2D | Compositing 2D vêtement / selfie | **Oui** (images de personnes) | **Oui** |
| **T4** | Recommandation basée sur préférences | Reco par styles/marques déclarés | Non | Non |
| **T5** | Tunnel d'achat, paiement et logistique | E-commerce et obligations légales | Non | Non |

> 💡 Les 2 traitements à données sensibles (T2 et T3) imposent une **AIPD obligatoire** au titre de l'article 35 RGPD (traitement à grande échelle de données + profilage + technologie innovante).

---

## 3. Principes RGPD appliqués

### 3.1 Les 6 principes fondamentaux (art. 5 RGPD)

| Principe | Application au projet |
|---|---|
| **Licéité, loyauté, transparence** | Politique de confidentialité claire en français, consentement éclairé, communication régulière à l'utilisatrice (US-049 tableau de bord transparence) |
| **Finalité** | 5 finalités explicitement listées et distinctes, consentement granulaire par finalité |
| **Minimisation** | Pas de collecte de mensurations sans justification, photos optionnelles, géolocalisation grossière uniquement, possibilité de "mode sans recommandation IA" |
| **Exactitude** | Modifiabilité complète (US-045), correction des erreurs des modèles via feedback |
| **Conservation limitée** | Durée paramétrable par utilisatrice (30j/90j/1an/indéfini, défaut 90j) + purge automatique en inactivité (24 mois) |
| **Intégrité & confidentialité** | Chiffrement AES-256 at-rest, TLS 1.3 in-transit, RBAC, MFA admin, audit annuel |

### 3.2 Droits des personnes implémentés (chapitre III RGPD)

| Droit | Article | Implémentation |
|---|---|---|
| Information | 13-14 | Politique de confidentialité, in-app, lors de l'inscription |
| Accès | 15 | US-044 — export portabilité sous 72h |
| Rectification | 16 | US-045 — modification toutes données |
| Effacement ("droit à l'oubli") | 17 | US-046 — suppression sous 30j |
| Limitation | 18 | Possible via gel des recommandations, opt-out IA (US-043) |
| Portabilité | 20 | US-044 — export JSON + photos |
| Opposition | 21 | US-043 — désinscription du service de recommandation |
| Non-soumission à décision automatisée | 22 | Possibilité de désactiver toute IA (US-043), mode catalogue simple |
| Retrait du consentement | 7.3 | À tout moment dans les paramètres |

### 3.3 Privacy by Design / by Default

- **By Design** : chaque user story passant par le DPO en revue Definition of Ready si elle touche des données perso
- **By Default** : durée de conservation par défaut **90 jours** (et non "infini"), tous les opt-in désactivés par défaut, consentement granulaire par finalité

---

## 4. Analyse d'Impact (AIPD)

> Conformément à l'article 35 RGPD, **une AIPD doit être réalisée** lorsque le traitement est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques. Les traitements T2 et T3 (photos + IA + profilage) déclenchent les critères CNIL de l'AIPD obligatoire (cf. liste CNIL du 06/11/2018).

### 4.1 AIPD du traitement T2 — Recommandation IA basée sur photos de garde-robe

#### 4.1.1 Description

Le traitement consiste à collecter des photos prises par l'utilisatrice de ses vêtements, à en extraire des représentations vectorielles (embeddings) via un modèle de Computer Vision, et à utiliser ces représentations pour recommander des vêtements complémentaires issus du catalogue Fashion-Insta. Tous les traitements (segmentation, classification, embeddings, matching) s'effectuent sur une infrastructure souveraine européenne (OVHcloud, région FR).

#### 4.1.2 Nécessité et proportionnalité

| Critère | Évaluation |
|---|---|
| Finalité spécifique, explicite, légitime | ✅ Recommandation personnalisée — service convenu, distinct du simple catalogue |
| Base légale | ✅ Consentement explicite (case non pré-cochée, granulaire) |
| Minimisation | ✅ Pas de photo de visage requise pour cette fonction, photos supprimables individuellement |
| Exactitude | ✅ L'utilisatrice peut corriger la catégorisation auto, supprimer des photos erronées |
| Durée de conservation | ✅ Paramétrable (30/90/1an/indéfini), défaut conservateur 90j |
| Droits des personnes | ✅ Tous implémentés (T1) — opt-out fonctionnel (US-043) |
| Sous-traitance | ✅ DPA signés, sous-traitants français/UE uniquement, code détenu par Fashion-Insta |

#### 4.1.3 Risques pour les personnes

| # | Risque pour la personne | Probabilité | Gravité | Mitigation |
|---|---|---|---|---|
| 1 | Fuite de photos → vie privée exposée | Faible | Grave | Chiffrement AES-256 at-rest, isolation par compartiment, accès logué, audit annuel, pentests, bug bounty |
| 2 | Profilage abusif / commercial intrusif | Faible | Modérée | Consentement granulaire, opt-out total, pas de revente de données |
| 3 | Décision automatisée discriminante (biais) | Modérée | Modérée | Audit biais dataset, métriques d'équité par sous-groupe, comité éthique |
| 4 | Inférence non consentie d'attributs (santé, etc.) | Très faible | Modérée | Modèles fine-tunés sur la mode uniquement, pas d'inférence santé, audit annuel |
| 5 | Réquisition gouvernementale étrangère (Cloud Act) | Très faible | Grave | Cloud souverain EU exclusivement, aucun fournisseur soumis au Cloud Act |
| 6 | Réversibilité des embeddings vers la photo originale | Très faible | Modérée | Embeddings non stockés en clair, suppression à la suppression photo |
| 7 | Atteinte à l'image (réutilisation interne non consentie) | Très faible | Modérée | Aucun usage marketing des photos sans consentement supplémentaire, pas de copie en dev/preprod |

#### 4.1.4 Mesures pour réduire les risques

- **Techniques :** chiffrement at-rest et in-transit, RBAC strict, logs d'accès, isolation par compartiment chiffré, sauvegardes immuables, MFA admin
- **Organisationnelles :** DPO impliqué dès le cadrage, formation RGPD obligatoire de l'équipe, comité éthique trimestriel, plan de réponse à incident testé
- **Souveraineté :** infrastructure 100 % EU, sous-traitants français/UE uniquement
- **Auditabilité :** audits annuels (RGPD + sécurité + biais), pentests, bug bounty
- **Consentement :** explicite, granulaire, retrait facile, traçabilité du consentement

#### 4.1.5 Avis du DPO

L'AIPD du traitement T2 conclut à un niveau de **risque résiduel acceptable**, sous réserve de l'application effective de toutes les mesures listées. L'AIPD sera **révisée annuellement** et **lors de tout changement majeur** (nouveau modèle, nouveau sous-traitant, nouveau type de donnée).

### 4.2 AIPD du traitement T3 — Essayage virtuel 2D

#### 4.2.1 Description

Le traitement consiste à utiliser un selfie en pied de l'utilisatrice (image incluant le visage et le corps), à en extraire un masque de segmentation corporelle, et à composer une image montrant un vêtement du catalogue superposé sur la silhouette. Aucune fonction d'identification biométrique n'est mise en œuvre : nous n'utilisons pas les caractéristiques du visage pour identifier la personne.

#### 4.2.2 Spécificités vs T2

L'image contient le visage de l'utilisatrice, ce qui ajoute :
- Un risque de réutilisation hors contexte (face swap, deepfake) → mitigé par **watermark discret**, **stockage local du rendu par défaut**, **chiffrement**, **pas de copie en dev/preprod**
- Une donnée potentiellement plus sensible (le visage) → l'option **"conserver une seule photo modèle"** est recommandée dans l'onboarding, et l'**inférence se fait 100% en EU souverain**

#### 4.2.3 Avis du DPO

Risque résiduel acceptable **à condition** :
- Que les utilisatrices soient informées clairement du caractère sensible avant l'activation de la fonction
- Que l'option "stockage local uniquement" soit présentée par défaut
- Que la conservation côté serveur soit limitée et explicite

---

## 5. Charte éthique IA

> Cette charte engage tous les contributeurs au projet Fashion-Insta. Elle est partagée à l'embauche et révisée annuellement.

### 5.1 Principes directeurs

#### 5.1.1 Bénéfice humain
L'IA est au service de l'expérience d'achat de l'utilisatrice. Elle ne vise pas à manipuler, créer de la dépendance ou exploiter des vulnérabilités psychologiques. **Pas de dark patterns. Pas de gamification addictive.**

#### 5.1.2 Équité et non-discrimination
- Représentativité du dataset d'entraînement (morphologies, ethnies, âges).
- Métriques d'équité par sous-groupe mesurées et publiées (parité démographique, equalized odds).
- Comité éthique trimestriel pour examiner les sorties du modèle sur des cas représentatifs.
- Mécanisme de signalement d'une recommandation problématique par l'utilisatrice.

#### 5.1.3 Transparence
- Politique de confidentialité claire en français.
- Explicabilité native : pour chaque recommandation, indiquer pourquoi elle est suggérée (US-020).
- Documentation publique des modèles (model cards) et de leurs limites.
- Tableau de bord de transparence pour l'utilisatrice (US-049).

#### 5.1.4 Supervision humaine
- Pas de décision automatisée engageante sans supervision humaine.
- Les recommandations sont des **suggestions** ; l'achat est toujours une décision libre.
- Les filtres "interdits" (associations inappropriées) sont définis manuellement et révisés.

#### 5.1.5 Robustesse et sécurité
- Tests rigoureux avant déploiement.
- Monitoring continu (drift, performance, équité).
- Détection des attaques adversariales.
- Plan de réponse à incident.

#### 5.1.6 Souveraineté et confidentialité
- Les données personnelles ne quittent pas l'UE.
- Pas de dépendance Big Tech US sur les données sensibles.
- Privacy by design / by default.

#### 5.1.7 Sobriété
- Mode "léger" pour les utilisatrices souhaitant un usage frugal.
- Empreinte carbone monitorée (Green AI : SMI, GreenAlgorithms).
- Modèles distillés / quantifiés pour réduire la conso énergétique en inférence.

#### 5.1.8 Bien-être
- Pas de promotion de comportements préjudiciables (body shaming, hyperconsumérisme).
- Visuels de mannequins diversifiés.
- Pas d'affichage de tailles dans les visuels (uniquement au moment de l'achat).

### 5.2 Gouvernance éthique

- **Comité éthique** trimestriel : DPO, Juridique, Métier, Chef de projet, panel diversifié de stylistes, représentant utilisatrices (panel bêta-testeuses).
- **Audit éthique annuel** par un cabinet externe.
- **Signalement** : tout employé peut signaler une dérive éthique en confiance.
- **Charte signée** à l'arrivée de chaque collaborateur ou prestataire.

---

## 6. Conformité AI Act

### 6.1 Classification du système IA

| Critère AI Act | Évaluation Fashion-Insta |
|---|---|
| Type d'IA | Système d'IA général de recommandation + Computer Vision |
| Niveau de risque | **Risque limité** (interaction avec personnes physiques, contenu généré) — pas de **risque élevé** car pas d'évaluation de personnes, pas d'accès à des services essentiels |
| Pratiques interdites (art. 5) | ❌ Aucune (pas de manipulation subliminale, pas de notation sociale, pas d'identification biométrique en temps réel en espace public, etc.) |

### 6.2 Obligations applicables (risque limité)

| Obligation AI Act | Implémentation |
|---|---|
| **Transparence sur l'interaction avec un système d'IA** | Information claire à l'utilisatrice ("Recommandations propulsées par IA") |
| **Transparence sur le contenu généré** | L'essayage virtuel comporte un watermark "rendu indicatif" |
| **Information sur les fonctionnalités IA dans la documentation** | Politique de confidentialité + tableau de bord transparence (US-049) |
| **Documentation des modèles (model cards)** | Modèles versionnés avec MLflow, model cards rédigées |

### 6.3 Mesures volontaires complémentaires (anticipation)

Bien que classés en risque limité, nous appliquons certaines mesures du risque élevé pour renforcer la conformité :
- **Système de gouvernance IA** documenté
- **Datasheet for datasets** (Gebru et al.) pour chaque dataset utilisé
- **Audit annuel** par un cabinet spécialisé
- **Comité éthique trimestriel**
- **Mécanisme de plainte** pour les utilisatrices

---

## 7. Mesures techniques et organisationnelles (synthèse)

### 7.1 Techniques

| Mesure | Description |
|---|---|
| Chiffrement at-rest | AES-256 sur BDD + stockage objet + sauvegardes |
| Chiffrement in-transit | TLS 1.3 obligatoire partout |
| Authentification forte admin | MFA (TOTP / WebAuthn) obligatoire |
| Contrôle d'accès | RBAC granulaire, principe de moindre privilège |
| Logs d'accès | Toute lecture de donnée perso loguée, alerting sur anomalie |
| Sauvegardes | Stratégie 3-2-1, immuables, tests de restauration mensuels |
| Pseudonymisation | Pour les datasets d'entraînement |
| Isolation environnements | Pas de données réelles en dev/preprod, datasets synthétiques |
| Détection d'intrusion | Monitoring, alerting, SOC managé |
| Patch management | Mise à jour mensuelle des dépendances, scan continu |
| Bug bounty | YesWeHack post-lancement |
| Pentest | Annuel + avant chaque release majeure |

### 7.2 Organisationnelles

| Mesure | Description |
|---|---|
| DPO désigné | Interne Fashion-Insta, déclaré CNIL |
| Formation RGPD | Obligatoire pour toute l'équipe à l'arrivée + recyclage annuel |
| Politique de confidentialité | Claire, en français, accessible in-app |
| Comité éthique IA | Trimestriel |
| Plan de réponse à incident (PRI) | Documenté, testé annuellement, équipe de crise identifiée |
| Notification CNIL | Procédure < 72h en cas de violation |
| Audit annuel | RGPD + sécurité + biais IA par cabinet externe |
| Registre des traitements | Tenu à jour ([fichier dédié](../livrables/registre-rgpd.xlsx)) |
| AIPD | Réalisée pour T2 et T3, révisée annuellement |
| Charte éthique IA | Signée par tous les collaborateurs |
| DPA sous-traitants | Tous les sous-traitants signent un DPA |
| Audit sous-traitants | Annuel |

---

## 8. Plan d'action — Conformité

### 8.1 Avant le démarrage du projet (M-1 à M0)

- [x] Désignation du DPO
- [x] Cadrage RGPD intégré à la note de cadrage
- [x] Stratégie IA hybride souveraine validée
- [x] Registre des traitements initialisé (T1 à T5)
- [x] AIPD initialisées pour T2 et T3
- [x] Charte éthique IA rédigée

### 8.2 Pendant le projet (M0 à M6)

- [ ] DPO en revue de chaque sprint touchant des données perso
- [ ] Comité éthique trimestriel
- [ ] Documentation des modèles (model cards)
- [ ] Datasheets pour les datasets
- [ ] Politique de confidentialité rédigée puis testée en UX
- [ ] CGU rédigées par le Juridique
- [ ] DPA signés avec tous les sous-traitants
- [ ] Formation RGPD de l'équipe

### 8.3 Avant la mise en production (M5-M6)

- [ ] **Audit RGPD externe** (cabinet spécialisé) — 15 k€
- [ ] **Pentest** applicatif — 12 k€
- [ ] **AIPD finalisées et validées** par le DPO
- [ ] **Tests des droits utilisateurs** (export, modification, suppression — en environnement de test)
- [ ] **Plan de réponse à incident** testé (exercice de simulation)
- [ ] **Politique de confidentialité publiée** sur le site Fashion-Insta + in-app
- [ ] **Déclaration CNIL** (si nécessaire — la simple tenue du registre suffit pour la plupart des traitements)
- [ ] **Validation Juridique** sur conformité AI Act
- [ ] **Bug bounty** activé

### 8.4 Après le lancement (M6+)

- [ ] Audit annuel RGPD + sécurité + biais
- [ ] Revue AIPD annuelle ou à tout changement majeur
- [ ] Comité éthique trimestriel
- [ ] Mise à jour du registre des traitements en continu
- [ ] Reporting des demandes RGPD au COPIL trimestriel

---

## 9. Couverture des objectifs pédagogiques

✅ **C1 — Analyser les risques liés à la gestion des données personnelles** (complété par la matrice [`07-analyse-risques.md`](./07-analyse-risques.md), focus dédié)
✅ **C4 — Intégrer le respect des contraintes légales et éthiques relatives à la collecte de données**

**Preuves du livrable :**

- 5 traitements identifiés et documentés conformément au modèle CNIL
- 2 AIPD réalisées sur les traitements à fort risque
- Charte éthique IA complète couvrant 8 principes
- Conformité AI Act analysée (classification + obligations + mesures volontaires)
- Mesures techniques (12) et organisationnelles (12) listées
- Plan d'action en 4 phases avec budget intégré (audit, pentest)
- Souveraineté assumée comme axe de différenciation (cohérence avec la note de cadrage)

---

## Annexes

- [`livrables/registre-rgpd.xlsx`](../livrables/registre-rgpd.xlsx) — Registre des traitements complet (xlsx généré)
- [`ressources/registre-traitement-simplifie.ods`](../ressources/registre-traitement-simplifie.ods) — Modèle CNIL d'origine (conservé pour traçabilité)
- [`scripts/generate_registre_rgpd_xlsx.py`](../scripts/generate_registre_rgpd_xlsx.py) — Source structurée du registre
