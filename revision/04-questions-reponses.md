# Fiche 04 — Questions / réponses anticipées

> Pendant la discussion (~10 min), l'évaluateur **joue un rôle** (sponsor, Alicia, investisseur…). Réponses courtes : **position → argument → chiffre/livrable**.

## A. Périmètre & choix POC

**Q1. Pourquoi un POC et pas directement l'application complète ?**
Le brief cumule des facteurs de risque (DS junior, délais courts, équipe partagée, données sensibles). Avant d'engager un budget produit complet, on prouve pour ~49 k€ et ~3 mois que les deux briques différenciantes (reco garde-robe + essayage) fonctionnent et créent de la valeur. Le jalon J4 décide du passage à l'échelle.

**Q2. Pourquoi le tunnel d'achat est-il en option alors que le brief le demande ?**
Il est **dans le backlog** (UC7, US-15, 13 pts, chiffré 5,4 k€) mais pas dans le cœur du POC : Fashion-Insta sait déjà vendre en ligne ; ce que le POC doit prouver, c'est l'IA. Si le sponsor le veut absolument, il glisse dans S6 ou s'ajoute pour ~5,4 k€ + PSP.

**Q3. Que faites-vous si le POC échoue (essayage décevant, reco mauvaise) ?**
C'est justement l'intérêt d'un POC : échouer à 49 k€ plutôt qu'à 500 k€. Plans B prévus : affichage côte à côte pour l'essayage (US-08), reco par préférences seules (UC4) si la garde-robe n'accroche pas. Et un no-go documenté au J4 reste un résultat utile.

**Q4. Pourquoi 5 use cases MUST et pas moins/plus ?**
C'est le minimum qui fait une démo de bout en bout : compte (UC1) → préférences (UC2) → cœur IA (UC3) → reco alternative (UC4) → RGPD (UC5, non négociable vu les photos).

**Q5. Qu'est-ce qui est explicitement hors périmètre ?**
Essayage **génératif** (diffusion), fonctions sociales, déclinaisons homme/enfant, marketplace, stockage hors UE.

## B. Backlog (C2)

**Q6. Comment avez-vous recueilli les besoins ?**
Atelier métier animé par Alicia → document d'expression des besoins → relecture, reformulation et validation avec le métier → formalisation en 8 use cases / 16 stories. Chaque besoin du brief est couvert par au moins une story.

**Q7. Pourquoi des points Fibonacci et pas des jours ?**
L'estimation relative est plus fiable en équipe : on compare les complexités (« US-08 vaut 4 fois US-02 ») sans faux engagement calendaire. La conversion en temps vient de la vélocité observée.

**Q8. Pourquoi US-08 (essayage) vaut 20 points ?**
C'est la story la plus incertaine : segmentation + alignement du vêtement + rendu temps raisonnable + inférence UE. L'incertitude technique se paie en points — et elle est adossée au risque R5 avec un plan B.

**Q9. C'est quoi votre DoR / DoD ?**
DoR : format story respecté, critères d'acceptation rédigés, estimée, données identifiées, RGPD validé si sensible. DoD : critères passants, code revu, testé, sans régression, validé PO.

**Q10. 16 stories, ce n'est pas trop peu ?**
C'est un choix POC assumé (retour tuteur) : backlog **global par use case** pour faciliter le chiffrage. En build, les grosses stories (US-08 à 20 pts) seraient re-découpées en sprint planning.

## C. Risques (C1)

**Q11. Votre risque n°1 ?**
R1, l'équipe mobile partagée : impact 3 × probabilité 2 = 6. Prévention : jours dédiés engagés par la direction, MoSCoW strict, stories courtes. Correction : renfort prestataire, glissement des Should/Could, renégociation au COPIL.

**Q12. Comment cotez-vous les risques ?**
Impact (0-3) × Probabilité (0-3) = criticité : 1-2 faible, 3-4 moyen, 6 élevé, 9 critique. Revue à chaque sprint review, remontée des élevés au COPIL mensuel.

**Q13. Pourquoi aucun risque « critique » (9) ?**
Parce que la cotation intègre les mesures préventives déjà décidées (périmètre resserré, sous-traitant senior, RGPD-by-design). Sans elles, R3 (fuite photos) serait critique.

**Q14. Que se passe-t-il si le sous-traitant IA part en cours de POC ?**
R2 : le transfert de compétences est organisé dès le début (pair-programming, revues, doc), le code appartient à Fashion-Insta. En correctif : prolongation encadrée ou recrutement d'un DS confirmé.

**Q15. Et si vous vous faites pirater ?**
R10 en prévention : OWASP, revue de code, scan des dépendances, MFA + RBAC, journalisation. Si fuite avérée (R3) : plan de réponse à incident — notification **CNIL sous 72 h**, information des utilisatrices, correctifs.

**Q16. Et l'impact environnemental ?**
Juste dimensionnement via le cloud : pay-as-you-go, GPU à la demande éteints entre les usages, purge des données à 90 j, région France au mix électrique peu carboné. Pour un POC, ne pas surdimensionner limite coût **et** empreinte.

## D. Ressources & budget (C3)

**Q17. D'où sortent vos TJM ?**
Moyennes marché France : coût complet employeur pour les internes (DS junior 400, dev/UX 450, PO/DPO 600), prix de prestation pour l'externe (senior IA 800). Le détail jours × TJM par use case est dans le tableur.

**Q18. Justifiez les 24 k€ d'UC3.**
DS junior 18 j × 400 + sous-traitant 12 j × 800 + dev 12 j × 450 + UX 4 j × 450 = 7,2 + 9,6 + 5,4 + 1,8 = **24 k€**. La moitié du budget sur le cœur IA : cohérent avec l'objet du POC.

**Q19. Pourquoi seulement ~1 500 € d'Azure ?**
3 mois de services légers (App Service 90 €/mois, PostgreSQL 60, Blob 30, Vision 120, Key Vault + Insights 40) + ~500 € de GPU **à la demande**. Sur un POC, le coût est dans les humains, pas dans l'infra — c'est tout l'intérêt du cloud managé.

**Q20. Et si le budget dérape (R7) ?**
Suivi budget au fil des sprints par le PO, buffer implicite dans la vélocité prudente, et variable d'ajustement = les options (UC6-8, ~10,3 k€) qui sortent du périmètre avant qu'on touche au MUST.

**Q21. Les 20 % de maintenance, ça couvre quoi ?**
Correctifs et petites évolutions, coûts récurrents Azure post-POC, supervision/sécurité/mises à jour, ré-entraînement léger des modèles. ~10 k€/an sur le MUST.

**Q22. Votre étude de rentabilité est optimiste, non ?**
Oui, et c'est assumé et affiché : elle suppose un passage à l'échelle (10 000 MAU). L'objectif est un **ordre de grandeur** : à 2,5 % de conversion le point mort est à ~8,4 mois ; même à 2 % il reste ~10,5 mois. La projection 3 ans montre ~252 k€ de marge cumulée vs ~78 k€ de coûts.

**Q23. Pourquoi Azure et pas AWS / GCP / OVH ?**
Les trois hyperscalers se valent ; Azure offre des services vision/ML prêts à l'emploi et une région France. OVHcloud serait plus « souverain » mais avec moins de services IA managés → plus de jours-homme. Pour un POC, le pragmatisme gagne ; le choix reste réversible (l'app ne dépend pas fortement d'APIs propriétaires).

**Q24. Le cloud américain est-il compatible RGPD ? (question piège)**
Le RGPD n'interdit pas un fournisseur américain : les données restent **hébergées en région UE** (France Central), un **DPA** est signé avec Microsoft. Le débat Cloud Act/« souveraineté » existe ; pour un POC, hébergement UE + chiffrement + DPA constituent une conformité réaliste et documentée. Si l'exigence devenait « souverain », la migration serait un chantier du passage à l'échelle.

## E. RGPD & éthique (C4)

**Q25. Quelle est la base légale de vos traitements ?**
Consentement explicite pour tout ce qui touche photos et profilage (T2, T3, T4) ; exécution du contrat pour le compte (T1) et l'achat (T5).

**Q26. Pourquoi 2 AIPD et pas 5 ?**
L'AIPD (art. 35) est requise pour les traitements à **risque élevé** : T2 et T3 cumulent données sensibles (images de personnes) + IA + profilage. T1, T4, T5 sont des traitements classiques sans ce cumul.

**Q27. Que contient une AIPD ?**
Description du traitement, nécessité/proportionnalité, analyse des risques pour **les personnes** (fuite, profilage intrusif, biais) avec probabilité/gravité, mesures, et avis du DPO — ici : risque résiduel acceptable, révision à tout changement majeur.

**Q28. Concrètement, quels droits pour Léa ?**
Voir, corriger, exporter (portabilité) et supprimer ses données et photos — y compris les embeddings dérivés (US-12) ; retirer son consentement par finalité ; durée de conservation paramétrable (défaut 90 j) et purge automatique en inactivité (US-13).

**Q29. Le selfie de l'essayage, c'est de la biométrie ?**
Non : pas d'**identification** par les caractéristiques du visage, on superpose un vêtement. Mesures renforcées quand même (AIPD T3) : rendu stocké en local par défaut, une seule photo modèle, information claire avant activation.

**Q30. Où se situe votre app dans l'AI Act ?**
**Risque limité** : recommandation + vision, pas d'évaluation/notation de personnes, pas de biométrie d'identification, pas de catégorie interdite. Obligations : transparence (informer que c'est de l'IA, marquer l'essayage « aperçu indicatif ») et documentation (model cards).

**Q31. Comment gérez-vous les biais du modèle ?**
Charte éthique : datasets variés (morphologies, carnations), suivi d'équité, possibilité de signaler une reco problématique, supervision humaine (l'IA suggère, l'utilisatrice décide), pas de body shaming.

**Q32. Un concurrent scrape vos données / revend des profils, vous feriez pareil ?**
Non : pas de revente de données, pas de profilage tiers (les tendances sont éditoriales, pas issues de trackers). C'est un choix éthique **et** un axe de différenciation : la confiance fait adopter l'app — c'est même l'un des constats du brief.

## F. Planning & pilotage (C5)

**Q33. Pourquoi des sprints de 2 semaines ?**
Assez court pour un feedback rapide du métier (review avec Alicia), assez long pour livrer des stories IA. 6 sprints + S0 ≈ 3 mois, calibré POC.

**Q34. Comment savez-vous que 136 points tiennent en 6 sprints ?**
Vélocité cible prudente ~22 pts (136/6 ≈ 22,7 — les sprints font 21-28). Si la vélocité réelle est plus basse, le plan de glissement sort les Should/Could de S6 ; le MUST reste protégé.

**Q35. Pourquoi l'essayage arrive-t-il en S4 seulement ?**
Dépendances : il faut la garde-robe (S2) et la reco (S3) avant d'essayer un vêtement recommandé. S4 est identifié **sprint critique** (28 pts) : sous-traitant mobilisé, tests utilisateurs en parallèle, plan B prêt.

**Q36. Comment suivez-vous l'avancement au quotidien ?**
Daily 15 min, Kanban GitHub Projects, **burndown chart** par sprint (reste à faire → 0 ; s'il stagne, alerte dès le daily), review + rétro à chaque sprint, COPIL mensuel avec revue des risques élevés.

**Q37. Un sprint échoue (stories non finies) : que faites-vous ?**
Les stories non « Done » retournent en haut du backlog, la rétro cherche la cause (estimation ? blocage ? dépendance ?), la vélocité se recale, et si la tendance menace le MUST → arbitrage COPIL sur les options.

## G. Questions générales / déstabilisantes

**Q38. Qu'est-ce qui vous a semblé le plus difficile dans ce cadrage ?**
Le calibrage POC : passer d'une vision « plateforme complète » à un périmètre qui tient en 50 k€ / 3 mois sans perdre la valeur démontrable (le backlog est passé de 53 à 16 stories). Trancher, c'est le cœur du métier de PO.

**Q39. Que feriez-vous différemment ?**
Impliquer des utilisatrices testeuses encore plus tôt (dès S1-S2 sur maquettes UX) pour dé-risquer l'acceptation des photos (R6) avant de construire l'essayage.

**Q40. Et après le POC, quelles suites ?**
Si J4 = go : industrialisation (app stores, montée en charge, sécurité renforcée), essayage génératif en R&D, élargissement des options (paiement intégré), AIPD révisées, budget produit complet à construire sur les métriques réelles du POC.

**Q41. En quoi ce projet valide-t-il votre rôle d'AI Engineer (et pas juste de chef de projet) ?**
Le cadrage d'un projet **IA** exige de comprendre les modèles pour estimer et dé-risquer : savoir qu'un essayage 2D = segmentation + compositing (20 pts, GPU, plan B), qu'une reco = embeddings + precision@5, que les embeddings sont des données personnelles dérivées à purger. Sans cette culture technique, ni le chiffrage, ni les risques, ni le RGPD ne seraient justes.
