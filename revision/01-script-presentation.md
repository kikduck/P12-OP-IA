# Fiche 01 — Script de présentation minuté (~20 min, 29 slides)

> Le même script est intégré dans les slides (`<aside class="notes">`) : touche **`S`** pour la vue présentateur.
> Cible : **18-19 min** en répétition, pour garder une marge le jour J.

## Vue d'ensemble du chrono

| Bloc | Slides | Durée | Chrono cumulé |
|---|---|---|---|
| Introduction | 1-2 | 1 min 30 | 0:00 → 1:30 |
| Contexte & cadrage | 3-8 | 4 min 30 | 1:30 → 6:00 |
| **C2** — Backlog | 9-12 | 3 min | 6:00 → 9:00 |
| **C1** — Risques | 13-15 | 2 min 30 | 9:00 → 11:30 |
| **C3** — Ressources | 16-21 | 3 min 30 | 11:30 → 15:00 |
| **C4** — Légal & éthique | 22-24 | 2 min 30 | 15:00 → 17:30 |
| **C5** — Planning | 25-27 | 1 min 30 | 17:30 → 19:00 |
| Synthèse & conclusion | 28-29 | 1 min | 19:00 → 20:00 |

---

## Bloc 1 — Introduction (1 min 30)

**Slide 1 — Couverture.** « Bonjour, je suis Kilian Matignon, AI Engineer. Je vous présente le cadrage d'un projet IA pour le groupe Fashion-Insta : un POC d'application mobile de recommandation vestimentaire. J'ai tenu le rôle de chef de projet / Product Owner : le livrable n'est pas du code, c'est un **dossier de cadrage complet**. »

**Slide 2 — Agenda.** « Je commence par le contexte et les choix structurants, puis je déroule le cadrage **compétence par compétence** : les besoins et le backlog, les risques, les ressources, le cadre légal et éthique, et le planning. Chaque partie s'appuie sur un livrable remis. »

## Bloc 2 — Contexte & cadrage (4 min 30)

**Slide 3 — Fashion-Insta.** Présenter le client (groupe de mode multimarque) et le besoin (app IA : reco garde-robe + préférences, essayage virtuel, e-commerce). **Insister sur les 5 constats du brief** : DS junior + sous-traitant, délais courts (concurrent), devs mobiles partagés, photos = données sensibles, sécurité = confiance. « Ces constats structurent tout mon cadrage : on les retrouvera dans les risques, l'équipe et le planning. » Finir sur la question du POC.

**Slide 4 — Vision & persona.** La vision en une phrase (compagnon mode personnel, RGPD-by-design). Léa, 32 ans : pressée, achète en ligne, doute avant d'acheter, attentive à ses données. « Toutes les user stories sont écrites de son point de vue. »

**Slide 5 — Périmètre POC.** « Décision structurante : raisonner par **use case** — 8 au total. Le POC se concentre sur les **5 MUST**, dont UC3, le cœur IA : garde-robe + recommandation + essayage 2D. Le tunnel d'achat est en **option** : le POC doit prouver la valeur de l'IA, pas refaire un e-commerce que Fashion-Insta maîtrise déjà. »

**Slide 6 — Azure UE.** Les 3 arguments : rapidité (services managés), coût à l'usage (~1,5 k€ sur le POC), **données hébergées en UE** (France Central) = argument RGPD réaliste sans surcoût d'auto-hébergement.

**Slide 7 — Objectifs SMART.** Faisabilité (precision@5 ≥ 0,60 ; essayage convaincant ≥ 70 % du panel), valeur business (conversion 2,5 %, panier 70 €, rentabilité ~8,4 mois), conformité (validation DPO avant démo).

**Slide 8 — Parties prenantes.** Équipe restreinte. 3 points : sponsor géré via COPIL mensuel ; binôme DS junior + sous-traitant senior avec **transfert de compétences** ; DPO avec **droit de veto**. Mentionner le RACI (12 activités).

## Bloc 3 — C2 : Backlog (3 min)

**Slide 9 — Header C2.** Une phrase de transition : « Première compétence : partir des besoins métiers pour construire le backlog. »

**Slide 10 — Du besoin au backlog.** La démarche en 4 étapes : atelier métier animé par Alicia → document d'expression des besoins → **reformulation et validation** → formalisation en use cases puis user stories. Rappeler le format (« En tant que… je veux… afin de… »), MoSCoW, Fibonacci, DoR/DoD.

**Slide 11 — Backlog en chiffres.** « **8 use cases, 16 user stories, 136 points** — 11 Must, 4 Should, 1 Could. UC3 concentre 62 points : c'est normal, c'est l'objet du POC. Le fichier Excel reprend les 6 colonnes du template fourni plus 3 colonnes de pilotage. »

**Slide 12 — Exemple US-08.** Dérouler la story essayage 2D : format complet, critères d'acceptation, 20 points, sprint 4, **liée au risque R5** avec plan B (affichage côte à côte). « C'est cette traçabilité besoins → story → risque → sprint qui fait un backlog utile. »

## Bloc 4 — C1 : Risques (2 min 30)

**Slide 13 — Header C1.** Transition.

**Slide 14 — 10 risques.** La méthode : facteur → événement → conséquence → cotation **Impact (0-3) × Probabilité (0-3)**, actions préventives et correctives. « 10 risques essentiels ; les **4 élevés viennent tous du brief** : équipe mobile partagée, DS junior dépendant du sous-traitant, fuite de photos, concurrent plus rapide. Chacun a un plan d'action. » Donner un exemple : R1 → jours mobile dédiés engagés par la direction ; en correctif, renfort prestataire ou glissement des Should/Could.

**Slide 15 — Focus données perso.** R3, R9, R10. Mesures : chiffrement at-rest/in-transit, hébergement UE, RBAC + journalisation, pas de données réelles en test, DPO + 2 AIPD. « Ces risques restent moyens **parce qu'on** investit en prévention. En cas de fuite : notification CNIL sous 72 h. »

## Bloc 5 — C3 : Ressources (3 min 30)

**Slide 16 — Header C3.** « Méthode validée avec le tuteur : chiffrage **par use case**, RH au **TJM**, +20 % de maintenance par an, étude de rentabilité. »

**Slide 17 — TJM.** Expliquer TJM. Passer en revue : PO 600, DS junior 400, **sous-traitant senior 800** (mobilisé ponctuellement sur UC3), dev 450, UX 450, DPO 600.

**Slide 18 — Stack Azure.** Dérouler la chaîne : App Service (backend), PostgreSQL (données), Blob chiffré (photos), AI Vision (détection vêtements), Azure ML + GPU à la demande (segmentation, embeddings, compositing 2D), Key Vault + App Insights. Point 🌱 : **juste dimensionnement** = coût et empreinte limités.

**Slide 19 — Budget.** « Chaque montant = jours × TJM. UC3 : 24 k€, la moitié du budget — logique, c'est le cœur. **Total MUST ~49 k€**, sous les 50 k€ visés, dont ~1,5 k€ d'Azure seulement. Maintenance : +20 %/an ≈ 10 k€ → **an 1 ≈ 59 k€**. Options : +10,3 k€. »

**Slide 20 — Rentabilité.** Dérouler le calcul à voix haute : « 10 000 utilisateurs × 2,5 % = 250 commandes × 70 € = 17 500 € de CA × 40 % de marge = **7 000 €/mois** → 59 k€ / 7 k€ ≈ **8,4 mois** pour rembourser. À 2 % : 10,5 mois ; à 3 % : 7 mois. »

**Slide 21 — Projection 3 ans.** « Le taux de conversion croît avec l'adoption : 2 % → 2,5 % → 3 %. Après l'an 1, il ne reste que ~10 k€/an de maintenance : en an 3, **~252 k€ de marge cumulée contre ~78 k€ de coûts**. Hypothèse volontairement optimiste — l'objectif est l'ordre de grandeur. Le graphique est dans le tableur. »

## Bloc 6 — C4 : Légal & éthique (2 min 30)

**Slide 22 — Header C4.** Citer les textes : RGPD, Loi I&L, AI Act, ePrivacy, DSP2/PCI-DSS (option paiement).

**Slide 23 — Registre.** « Le registre est une obligation de l'**article 30** — modèle CNIL. **5 traitements**, dont T2 (photos garde-robe) et T3 (essayage avec selfie, donc visage) : données sensibles + IA + profilage → **AIPD obligatoire (article 35)**, les deux concluent à un risque résiduel acceptable. » Redonner 2-3 obligations « en clair » : consentement jamais pré-coché, minimisation + purge 90 j, droits, chiffrement UE, CNIL < 72 h.

**Slide 24 — Éthique & AI Act.** Charte en 6 principes (en citer 3 : transparence, équité, pas de body shaming). AI Act : **risque limité** (recommandation + vision, pas d'évaluation de personnes) → obligations de **transparence** (dire que c'est de l'IA, marquer l'essayage « simulation ») et model cards.

## Bloc 7 — C5 : Planning (1 min 30)

**Slide 25 — Header C5.** Transition.

**Slide 26 — Sprints.** « **S0 de setup + 6 sprints de 2 semaines ≈ 3 mois**, vélocité ~22 points pour 136. L'ordre suit valeur et dépendances ; **S4, l'essayage, est le sprint critique** (28 points, plan B). 5 jalons de J0 à J4 (démo + go/no-go). Si la capacité manque, les Should/Could de S6 glissent hors POC. »

**Slide 27 — Cérémonies & pilotage.** Daily 15 min, review + rétro par sprint, COPIL mensuel. Outils : Kanban + **burndown chart** (si la courbe reste au-dessus de l'idéale → alerte dès le daily). Revue des risques à chaque review.

## Bloc 8 — Synthèse & conclusion (1 min)

**Slide 28 — Synthèse.** Une phrase par compétence (voir le tableau de la fiche 00).

**Slide 29 — Conclusion.** « Le cadrage montre qu'un POC à **~49 k€ sur ~3 mois** peut prouver la valeur de la recommandation IA et de l'essayage virtuel, dans un cadre RGPD solide. Les risques majeurs du brief sont couverts par des plans d'action. **Ma recommandation : lancer le POC — jalon J0.** Merci, je suis à votre disposition pour les questions. »

---

## Conseils de rythme

- **Ne pas lire les slides** : elles sont denses pour appuyer, pas pour être récitées. Une idée par slide, dite avec vos mots.
- Points de contrôle chrono : slide 9 à **6 min**, slide 16 à **11 min 30**, slide 25 à **17 min 30**. En retard de +1 min à un point de contrôle → compresser le bloc suivant (C5 et la synthèse se compressent bien, le budget non).
- Les transitions entre compétences sont des respirations : une phrase, pas plus.
