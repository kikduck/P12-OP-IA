# Éthique & RGPD — Projet Fashion-Insta (POC)

> **Version :** 2.0 — POC recadré
> **Référence :** [Note de cadrage](./01-note-de-cadrage.md)
> **Registre détaillé :** [`livrables/registre-rgpd.xlsx`](../livrables/registre-rgpd.xlsx)

---

## 1. Cadre réglementaire applicable

| Texte | Conséquence pour le projet |
|---|---|
| **RGPD** (UE 2016/679) | Registre des traitements, AIPD, droits des personnes, DPO |
| **Loi Informatique & Libertés** | Application nationale du RGPD |
| **AI Act** (UE 2024/1689) | Transparence sur l'usage de l'IA, documentation des modèles |
| **ePrivacy** | Consentement aux traceurs (opt-in) |
| **DSP2 / PCI-DSS** | Paiement sécurisé (3D-Secure 2, PSP certifié) — concerne l'option tunnel d'achat |

> On s'appuie sur les **lignes directrices de la CNIL** (IA, sécurité, AIPD) et de l'**EDPB**.

### 1.1 Nos obligations RGPD expliquées simplement (pour tous)

Sans jargon, voici les principales **obligations** que le projet doit respecter :

1. **Demander l'accord avant de collecter** — On ne prend les photos d'une utilisatrice que si **elle a coché elle-même** une case de consentement (jamais pré-cochée). Elle peut **retirer son accord** quand elle veut.
2. **Ne collecter que le nécessaire** — On ne demande **que** les données utiles au service (les photos sont **optionnelles**), et on les **supprime** au bout d'un temps défini (90 jours par défaut).
3. **Laisser l'utilisatrice maîtresse de ses données** — Elle peut à tout moment **voir, corriger, exporter ou supprimer** ses données et ses photos.
4. **Protéger les données** — Les photos sont **chiffrées**, hébergées **en Europe (Azure région France)**, et accessibles seulement par les personnes autorisées.
5. **Prévenir en cas de problème** — En cas de fuite, on **alerte la CNIL sous 72 h** et on informe les utilisatrices concernées.

> 💡 Pour ce projet étudiant (POC), on retient surtout les obligations **1, 3 et 4** : consentement clair, droits de l'utilisatrice, et sécurité/hébergement en UE.

---

## 2. Cartographie des traitements

Le projet met en œuvre **5 traitements**, documentés dans le [registre RGPD](../livrables/registre-rgpd.xlsx).

| Réf | Traitement | Données sensibles ? | AIPD |
|---|---|---|---|
| **T1** | Gestion des comptes utilisatrices | Non | Non |
| **T2** | Recommandation IA basée sur photos de garde-robe | **Oui** (images) | **Oui** |
| **T3** | Essayage virtuel 2D (selfie) | **Oui** (images de personnes) | **Oui** |
| **T4** | Recommandation basée sur préférences déclaratives | Non | Non |
| **T5** | Tunnel d'achat, paiement et logistique *(option)* | Non | Non |

> Les traitements **T2 et T3** (photos + IA + profilage) déclenchent une **AIPD obligatoire** (art. 35 RGPD).

---

## 3. Principes RGPD appliqués

| Principe (art. 5) | Application |
|---|---|
| Licéité, transparence | Politique de confidentialité claire, consentement éclairé |
| Finalité | Finalités explicites et distinctes, consentement par finalité |
| Minimisation | Photos optionnelles, pas de collecte non justifiée, mode « sans IA » possible |
| Exactitude | Données modifiables, correction via feedback |
| Conservation limitée | Durée paramétrable (défaut 90j) + purge automatique en inactivité |
| Intégrité & confidentialité | Chiffrement, accès restreint, hébergement Azure région UE |

### Droits des personnes implémentés (UC5)

| Droit | Implémentation |
|---|---|
| Information | Politique de confidentialité, à l'inscription |
| Accès & portabilité (art. 15, 20) | Export des données (US-12) |
| Rectification (art. 16) | Modification des données et photos (US-12) |
| Effacement (art. 17) | Suppression du compte et des données dérivées (US-12) |
| Opposition / retrait du consentement (art. 7, 21) | Désactivation des recommandations, retrait à tout moment |
| Conservation | Durée paramétrable + purge auto (US-11, US-13) |

### Privacy by Design / by Default

- **By Design** : conformité revue par le DPO sur les use cases touchant des données personnelles.
- **By Default** : durée de conservation par défaut **90 jours**, opt-in désactivés par défaut, consentement par finalité.

---

## 4. Analyse d'impact (AIPD) — T2 et T3

> Une AIPD est réalisée pour les traitements à risque élevé (photos + IA + profilage).

### 4.1 T2 — Recommandation à partir des photos de garde-robe

- **Description :** collecte de photos de vêtements, extraction de représentations (embeddings) via Azure Machine Learning (région UE), recommandation de produits du catalogue.
- **Nécessité / proportionnalité :** finalité explicite (recommandation), base légale = consentement explicite, photos optionnelles et supprimables, conservation paramétrable.

| Risque pour la personne | Probabilité | Gravité | Mitigation |
|---|---|---|---|
| Fuite de photos | Faible | Grave | Chiffrement, hébergement UE, accès restreint + logs, audit |
| Profilage commercial intrusif | Faible | Modérée | Consentement par finalité, opt-out, pas de revente de données |
| Décision biaisée / discriminante | Modérée | Modérée | Dataset varié, suivi de l'équité, supervision humaine |

**Avis du DPO :** risque résiduel **acceptable** sous réserve de l'application des mesures ; AIPD révisée à tout changement majeur.

### 4.2 T3 — Essayage virtuel 2D

Spécificité : le selfie contient le **visage**. Mesures complémentaires : option « conserver une seule photo modèle », rendu **stocké en local par défaut** (pas côté serveur), inférence en région UE, information claire avant activation.

**Avis du DPO :** risque résiduel **acceptable** à condition d'informer clairement et de privilégier le stockage local du rendu.

---

## 5. Charte éthique IA (synthèse)

| Principe | Engagement |
|---|---|
| **Bénéfice & non-manipulation** | L'IA aide, sans dark patterns ni dépendance |
| **Équité** | Dataset varié, suivi de l'équité, signalement possible d'une reco problématique |
| **Transparence** | « Pourquoi cette recommandation ? » expliqué (US-07) |
| **Supervision humaine** | Les recommandations sont des suggestions ; l'achat reste libre |
| **Confidentialité** | Données hébergées en UE, privacy by design |
| **Bien-être** | Pas de body shaming, visuels diversifiés |

Gouvernance : revue éthique périodique, signalement interne, charte partagée à l'équipe.

---

## 6. Conformité AI Act

| Critère | Évaluation |
|---|---|
| Niveau de risque | **Risque limité** (recommandation + vision, pas d'évaluation de personnes) |
| Pratiques interdites | Aucune |
| Obligations applicables | **Transparence** : informer que les recommandations sont propulsées par IA ; mention « aperçu indicatif » sur l'essayage virtuel ; documentation simple des modèles (model cards) |

---

## 7. Mesures techniques & organisationnelles (synthèse)

**Techniques :** chiffrement at-rest (AES-256) et in-transit (TLS 1.3), accès restreint (RBAC), MFA admin, journalisation des accès aux photos, pas de données réelles en environnement de test, secrets dans Azure Key Vault.

**Organisationnelles :** DPO impliqué dès le cadrage, registre des traitements tenu à jour, AIPD pour T2/T3, politique de confidentialité claire, formation RGPD de l'équipe, DPA signés avec les sous-traitants (dont Microsoft Azure).

---

## 8. Plan d'action conformité (POC)

| Phase | Actions |
|---|---|
| Avant le POC | DPO désigné, registre initialisé, AIPD T2/T3 lancées, charte éthique rédigée |
| Pendant le POC | Revue DPO sur les use cases sensibles, documentation des modèles, politique de confidentialité rédigée |
| Avant la démo / mise en service | AIPD finalisées, test des droits utilisateurs, validation DPO |

---

## 9. Couverture des objectifs pédagogiques

✅ **C1** — Risques liés aux données personnelles (cf. [analyse des risques](./07-analyse-risques.md), focus dédié)
✅ **C4** — Contraintes légales et éthiques : 5 traitements, 2 AIPD, charte éthique, conformité AI Act, mesures techniques et organisationnelles, hébergement **Azure région UE**.

---

## Annexes

- [`livrables/registre-rgpd.xlsx`](../livrables/registre-rgpd.xlsx) — registre des traitements (5 fiches)
- [`scripts/generate_registre_rgpd_xlsx.py`](../scripts/generate_registre_rgpd_xlsx.py) — source structurée
