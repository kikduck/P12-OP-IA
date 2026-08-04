# Guide de soutenance — P12 Cadrage du projet IA Fashion-Insta

Ce guide suit l'ordre exact du support `slides/index.html` (29 slides, identique à `Matignon_Kilian_3_presentation_052026.html`). Les slides 1 à 28 couvrent les ~20 minutes de présentation ; la slide 29 sert à conclure et ouvrir la discussion.

> **Comment l'utiliser** : les phrases entre guillemets sont à dire **mot à mot** (ou presque) — c'est le script. Les puces sont des rappels de ce qu'il faut faire ou avoir en tête. Le même texte est intégré dans les slides en notes de présentateur (touche `S`).
> Version condensée pour les dernières répétitions : [`01-script-presentation.md`](./01-script-presentation.md).

## Déroulé global

| Slides | Partie évaluée | Durée | Chrono |
|---|---|---:|---|
| 1 à 2 | Introduction | 1 min 30 | 0:00 → 1:30 |
| 3 à 8 | Contexte & décisions de cadrage | 4 min 30 | 1:30 → 6:00 |
| 9 à 12 | **C2** — Besoins métiers & backlog | 3 min | 6:00 → 9:00 |
| 13 à 15 | **C1** — Analyse des risques | 2 min 30 | 9:00 → 11:30 |
| 16 à 21 | **C3** — Ressources RH / tech / financières | 3 min 30 | 11:30 → 15:00 |
| 22 à 24 | **C4** — Cadre légal & éthique | 2 min 30 | 15:00 → 17:30 |
| 25 à 27 | **C5** — Planning & pilotage | 1 min 30 | 17:30 → 19:00 |
| 28 à 29 | Synthèse & conclusion | 1 min | 19:00 → 20:00 |

**Points de contrôle chrono** (regarder l'horloge à ces 3 moments seulement) :
- slide 9 (header C2) → vous devez être à **~6:00**
- slide 16 (header C3) → **~11:30**
- slide 25 (header C5) → **~17:30**

En retard de plus d'une minute à un point de contrôle → compresser C5 et la synthèse (ils se résument bien). **Ne jamais compresser le budget (C3)** : c'est la partie la plus challengée ensuite.

---

## Slides 1 à 2 — Introduction (0:00 → 1:30)

### Slide 1 — Couverture — 0:00 à 0:40

> « Bonjour. Je suis Kilian Matignon, AI Engineer. Je vais vous présenter le cadrage d'un projet d'intelligence artificielle pour le groupe Fashion-Insta : une application mobile de recommandation vestimentaire. Sur cette mission, j'ai tenu le rôle de chef de projet et Product Owner : le livrable n'est pas une application, c'est un dossier de cadrage complet d'un Proof of Concept. »

- Débit calme ; c'est la phrase d'ouverture, elle donne le ton.

### Slide 2 — Agenda — 0:40 à 1:30

> « Je commencerai par le contexte et les décisions structurantes du cadrage, puis je déroulerai le dossier compétence par compétence : les besoins métiers et le backlog, l'analyse des risques, le dimensionnement des ressources, le cadre légal et éthique, et enfin la planification des sprints. Chaque partie s'appuie sur un livrable que je vous ai remis. »

- Ne pas détailler ici : l'agenda s'annonce, il ne se commente pas.

---

## Slides 3 à 8 — Contexte & décisions de cadrage (1:30 → 6:00)

### Slide 3 — Fashion-Insta : qui & quoi — 1:30 à 2:40

> « Fashion-Insta est un groupe de mode multimarque, avec un catalogue riche et une base de clientes fidélisée. Le groupe veut lancer une application mobile qui recommande des vêtements grâce à l'IA : à partir de la garde-robe photographiée par l'utilisatrice, et de ses préférences. Avec deux fonctionnalités différenciantes : l'essayage virtuel, et à terme le parcours d'achat complet. Les besoins ont été recueillis lors d'un atelier métier animé par Alicia. »

> « Le brief pose aussi cinq constats, qui sont autant de facteurs de risque : le Data Scientist est junior et s'appuie sur un sous-traitant ; les délais sont courts car un concurrent prépare la même application ; les développeurs mobiles sont partagés avec un autre projet urgent ; les photos sont des données personnelles sensibles ; et la sécurité de ces données est l'enjeu majeur de confiance. Ces cinq constats structurent tout mon cadrage : on va les retrouver dans les risques, dans la composition de l'équipe et dans le planning. »

- Finir en lisant la question en bas de slide : c'est la problématique du POC.

### Slide 4 — Vision & persona — 2:40 à 3:20

> « La vision produit tient en une phrase : aider chaque cliente à composer la tenue qui lui ressemble, à partir de ce qu'elle possède déjà et de ce qu'elle aime, en respectant sa vie privée. Pour l'incarner, j'ai défini un persona : Léa, 32 ans, cadre urbaine, qui achète en ligne, manque de temps, doute avant d'acheter, et se soucie de l'usage de ses données. Toutes les user stories du backlog sont écrites de son point de vue. »

### Slide 5 — Périmètre POC — 3:20 à 4:10

> « Première décision structurante : raisonner par use case plutôt que par longue liste de fonctionnalités — huit use cases au total. Le POC se concentre sur les cinq MUST : compte, profil et préférences, le cœur IA — garde-robe, recommandation et essayage 2D —, la recommandation par préférences, et la gestion des données personnelles. »

> « Le tunnel d'achat est volontairement en option : le POC doit prouver la valeur de l'IA, pas refaire un e-commerce que Fashion-Insta maîtrise déjà. Les trois options restent chiffrées en supplément. »

- Si le regard de l'évaluateur s'attarde : préciser aussi le hors-périmètre (essayage génératif, fonctions sociales).

### Slide 6 — Choix technique Azure UE — 4:10 à 4:50

> « Deuxième décision : une infrastructure Microsoft Azure, avec tous les services déployés en région France Central. Trois raisons : des services managés qui se mettent en route vite — indispensable sur un POC de trois mois ; un paiement à l'usage, soit environ mille cinq cents euros d'infrastructure sur tout le POC ; et surtout, les photos restent hébergées en Union européenne. C'est un argument RGPD réaliste, sans le surcoût d'une infrastructure auto-hébergée. »

### Slide 7 — Objectifs SMART — 4:50 à 5:25

> « Le POC a des objectifs mesurables. Côté faisabilité IA : une precision at 5 d'au moins zéro virgule soixante sur la recommandation — c'est-à-dire au moins trois propositions pertinentes sur les cinq premières — et un essayage jugé convaincant par au moins soixante-dix pour cent d'un panel de testeuses. Côté business : une projection à deux et demi pour cent de conversion et soixante-dix euros de panier moyen, soit une rentabilité en environ huit mois et demi. Côté conformité : la validation du DPO avant la démo. »

### Slide 8 — Parties prenantes — 5:25 à 6:00

> « L'équipe est volontairement restreinte. Trois points : le sponsor est géré de près via un comité de pilotage mensuel ; le binôme Data Scientist junior plus sous-traitant senior organise un transfert de compétences — c'est la réponse directe à un constat du brief ; et le DPO dispose d'un droit de veto sur la conformité. Une matrice RACI de douze activités précise qui réalise, qui rend des comptes, qui est consulté et informé. »

---

## Slides 9 à 12 — C2 : Backlog (6:00 → 9:00)

### Slide 9 — Header C2 — 6:00 à 6:10

> « Première compétence : identifier les besoins métiers et les formaliser en user stories. »

### Slide 10 — Du besoin métier au backlog — 6:10 à 7:10

> « Ma démarche en quatre étapes. Un : un atelier métier, animé par Alicia, a fait émerger les attentes. Deux : j'ai récupéré le document d'expression des besoins issu de cet atelier. Trois : j'ai reformulé chaque besoin et validé ma compréhension avec le métier. Quatre : j'ai formalisé le tout en use cases, puis en user stories. »

> « Chaque story suit le format standard — en tant que, je veux, afin de — avec des critères d'acceptation et les données nécessaires. La priorisation est faite en MoSCoW et l'estimation en points Fibonacci : une échelle relative de complexité, pas des jours. J'ai aussi défini une Definition of Ready et une Definition of Done. »

### Slide 11 — Backlog en chiffres — 7:10 à 8:00

> « Le résultat : huit use cases, seize user stories, cent trente-six points. Onze Must, quatre Should, un Could. Le use case trois — le cœur IA — concentre à lui seul cinq stories et soixante-deux points : c'est normal, c'est l'objet même du POC. Le fichier Excel remis reprend les six colonnes du template fourni, plus trois colonnes de pilotage : MoSCoW, sprint cible et critères d'acceptation. »

### Slide 12 — Exemple : US-08 — 8:00 à 9:00

> « Un exemple concret : la story US-08, l'essayage virtuel. En tant que Léa, je veux voir un vêtement recommandé superposé sur ma photo, afin de juger du rendu avant d'acheter. Ses critères d'acceptation : un compositing 2D via Azure Machine Learning, un rendu en quelques secondes, une inférence en région européenne, une image marquée comme simulation, et un plan B — l'affichage côte à côte — si le rendu n'est pas convaincant. »

> « C'est la story la plus lourde du backlog : vingt points. Elle est planifiée au sprint quatre et rattachée au risque R5. C'est cette traçabilité — du besoin à la story, de la story au risque et au sprint — qui fait un backlog utile. »

---

## Slides 13 à 15 — C1 : Risques (9:00 → 11:30)

### Slide 13 — Header C1 — 9:00 à 9:10

> « Deuxième compétence : analyser les risques du projet, et en particulier ceux liés aux données personnelles. »

### Slide 14 — 10 risques essentiels — 9:10 à 10:30

> « La méthode : pour chaque risque, je documente le facteur, l'événement redouté, la conséquence, puis une cotation impact fois probabilité — chacun de zéro à trois — qui donne la criticité. Et pour chaque risque, des actions préventives et correctives. »

> « J'ai retenu dix risques essentiels. Les quatre risques élevés viennent tous directement du brief : l'équipe mobile partagée, le Data Scientist junior dépendant du sous-traitant, la fuite de photos, et le concurrent plus rapide. Chacun a un plan d'action. Par exemple, pour l'équipe mobile partagée : en prévention, des jours dédiés engagés par la direction et un backlog MoSCoW strict ; en correction, un renfort prestataire ou le glissement des fonctionnalités optionnelles. »

### Slide 15 — Focus données personnelles — 10:30 à 11:30

> « Le focus demandé par la compétence : trois risques touchent les données personnelles. R3, la fuite ou la mauvaise gestion des photos ; R9, la non-conformité RGPD ou AI Act ; R10, une vulnérabilité applicative. En face, des mesures structurantes : chiffrement au repos et en transit, hébergement en région européenne, accès restreints avec journalisation, aucune donnée réelle en environnement de test, et un DPO impliqué avec deux analyses d'impact. »

> « Le message important : ces risques restent à un niveau moyen précisément parce qu'on investit en prévention — c'est le RGPD by design. Et si une fuite survenait malgré tout : notification à la CNIL sous soixante-douze heures et information des utilisatrices concernées. »

---

## Slides 16 à 21 — C3 : Ressources (11:30 → 15:00)

### Slide 16 — Header C3 — 11:30 à 11:45

> « Troisième compétence : identifier les ressources humaines, techniques et financières. Ma méthode, validée avec mon mentor : un chiffrage par use case, des ressources humaines au taux journalier moyen, vingt pour cent de maintenance par an, et une étude de rentabilité. »

### Slide 17 — RH & TJM — 11:45 à 12:25

> « Le TJM, c'est le coût d'une journée d'un profil : coût complet employeur pour les internes, prix de prestation pour l'externe. L'équipe : un Product Owner à six cents euros, le Data Scientist junior à quatre cents, le sous-traitant senior à huit cents — c'est le profil le plus cher, mobilisé ponctuellement sur le cœur IA —, un développeur et une UX à quatre cent cinquante, et un DPO mutualisé à six cents. »

### Slide 18 — Stack Azure — 12:25 à 13:05

> « La chaîne technique : App Service héberge le backend ; PostgreSQL les données structurées ; les photos vont dans un Blob Storage chiffré ; Azure AI Vision détecte et catégorise les vêtements ; Azure Machine Learning porte la segmentation, les embeddings et le compositing de l'essayage, avec des GPU à la demande ; Key Vault et Application Insights assurent secrets et supervision. »

> « Un mot sur l'impact environnemental : l'infrastructure est dimensionnée au juste besoin. On ne paie et on ne consomme que ce qui sert : les GPU s'éteignent entre deux usages, les données sont purgées à quatre-vingt-dix jours, et les datacenters français ont un mix électrique peu carboné. »

### Slide 19 — Budget — 13:05 à 13:55

> « Chaque montant est le produit des jours par les TJM. Le use case trois coûte vingt-quatre mille euros — la moitié du budget, cohérent avec l'objet du POC. Au total, le périmètre MUST revient à environ quarante-neuf mille euros, sous l'ordre de grandeur de cinquante mille validé avec le mentor — dont seulement mille cinq cents euros d'Azure : sur un POC, le coût est dans les humains, pas dans l'infrastructure. »

> « J'ajoute vingt pour cent de maintenance par an, soit environ dix mille euros : le coût total de l'année un est d'environ cinquante-neuf mille euros. Les trois options ajouteraient dix mille euros de plus. »

### Slide 20 — Rentabilité — 13:55 à 14:30

> « L'étude de rentabilité croise panier moyen et taux de conversion. Dix mille utilisatrices actives, deux et demi pour cent de conversion : deux cent cinquante commandes par mois. Fois soixante-dix euros de panier : dix-sept mille cinq cents euros de chiffre d'affaires. Fois quarante pour cent de marge : sept mille euros de marge mensuelle. Rapporté aux cinquante-neuf mille euros de l'année un, le POC se rembourse en environ huit mois et demi. Et la sensibilité est raisonnable : à deux pour cent, dix mois et demi ; à trois pour cent, sept mois. »

### Slide 21 — Projection 3 ans — 14:30 à 15:00

> « En projetant sur trois ans avec un taux de conversion qui progresse avec l'adoption — deux, puis deux et demi, puis trois pour cent — et plus que la maintenance après l'année un : la marge cumulée dépasse les coûts dès la première année, et atteint environ deux cent cinquante mille euros en année trois, contre moins de quatre-vingt mille de coûts cumulés. J'assume que c'est une hypothèse de passage à l'échelle : l'objectif est de démontrer l'ordre de grandeur. Le graphique est dans le tableur remis. »

---

## Slides 22 à 24 — C4 : Légal & éthique (15:00 → 17:30)

### Slide 22 — Header C4 — 15:00 à 15:15

> « Quatrième compétence : intégrer les contraintes légales et éthiques. Le cadre applicable : le RGPD et la loi Informatique et Libertés, l'AI Act, ePrivacy pour les traceurs, et DSP2 pour l'option paiement. »

### Slide 23 — Registre des traitements — 15:15 à 16:30

> « Le registre des traitements est une obligation de l'article 30 du RGPD ; j'ai utilisé le modèle CNIL. Le projet compte cinq traitements. Deux sont sensibles car ils appliquent de l'IA à des images de personnes : T2, la recommandation à partir des photos de garde-robe, et T3, l'essayage virtuel — le selfie contient le visage. Ces deux-là cumulent données sensibles, IA et profilage : l'analyse d'impact, l'AIPD de l'article 35, est donc obligatoire. Les deux concluent à un risque résiduel acceptable, avec une mesure spécifique pour l'essayage : le rendu est stocké en local sur le téléphone, pas sur nos serveurs. »

> « En clair, nos obligations tiennent en cinq points : demander l'accord — la case n'est jamais pré-cochée ; ne collecter que le nécessaire — les photos sont optionnelles et purgées à quatre-vingt-dix jours ; laisser l'utilisatrice maîtresse de ses données — accès, rectification, export, suppression ; protéger — chiffrement et hébergement européen ; et prévenir la CNIL sous soixante-douze heures en cas d'incident. »

### Slide 24 — Éthique & AI Act — 16:30 à 17:30

> « Côté éthique, une charte en six principes — j'en cite trois : la transparence, avec le "pourquoi cette recommandation" expliqué dans l'app ; l'équité, avec des jeux de données variés et un mécanisme de signalement ; et le bien-être, pas de body shaming, des visuels diversifiés. »

> « Côté AI Act, notre système relève du risque limité : c'est de la recommandation et de la vision, pas d'évaluation de personnes ni de biométrie d'identification. Nos obligations sont donc la transparence — dire que les recommandations sont produites par une IA, marquer l'essayage comme un aperçu indicatif — et la documentation des modèles, sous forme de model cards. »

---

## Slides 25 à 27 — C5 : Planning (17:30 → 19:00)

### Slide 25 — Header C5 — 17:30 à 17:40

> « Dernière compétence : piloter le projet en planifiant les sprints. Cadre Scrum, sprints de deux semaines. »

### Slide 26 — Planning des sprints — 17:40 à 18:25

> « Un sprint zéro de setup — architecture Azure, intégration continue, design system — puis six sprints de deux semaines : environ trois mois. La vélocité cible est prudente : vingt-deux points par sprint pour cent trente-six points à livrer. L'ordre suit la valeur et les dépendances : compte et consentement d'abord, puis la garde-robe et l'IA, la recommandation, l'essayage — le sprint quatre, critique, vingt-huit points, avec son plan B —, le RGPD complet, et les options en dernier. Cinq jalons ponctuent le POC, du go initial à la démo finale qui décide du passage à l'échelle. Si la capacité manque, les options du sprint six glissent hors POC : le MUST est protégé. »

### Slide 27 — Cérémonies & pilotage — 18:25 à 19:00

> « Le pilotage au quotidien : un daily de quinze minutes, une revue de sprint avec le métier et une rétrospective toutes les deux semaines, un COPIL mensuel avec le sponsor et le DPO. Les outils : un tableau Kanban et un burndown chart — la courbe du reste à faire ; si elle ne descend pas, on le voit dès le daily, pas à la fin du sprint. La revue des risques est intégrée à chaque revue de sprint. »

---

## Slides 28 à 29 — Synthèse & conclusion (19:00 → 20:00)

### Slide 28 — Synthèse des 5 compétences — 19:00 à 19:40

> « En synthèse : les besoins métiers sont formalisés en seize user stories priorisées ; les risques sont analysés avec un focus données personnelles ; les ressources sont dimensionnées — quarante-neuf mille euros pour le MUST ; le cadre légal et éthique est couvert — cinq traitements, deux AIPD, AI Act ; et le pilotage est planifié — six sprints, cinq jalons. »

### Slide 29 — Conclusion — 19:40 à 20:00

> « En conclusion : ce cadrage démontre qu'avec environ quarante-neuf mille euros et trois mois, Fashion-Insta peut prouver la valeur de la recommandation IA et de l'essayage virtuel, dans un cadre RGPD solide. Les risques majeurs du brief sont identifiés et couverts. Ma recommandation : lancer le POC. Merci de votre attention — je suis à votre disposition pour les échanges. »

---

## Phase de discussion (~10 minutes)

L'évaluateur **sort de la posture d'examinateur et joue un rôle** : le sponsor, Alicia, un investisseur ou le DPO. Règles :

1. **Rester dans le scénario** : répondre comme le chef de projet qui lance le POC lundi, pas comme un étudiant qui défend sa copie.
2. **Structure de réponse** : position → argument → chiffre ou livrable. Exemple : « Le tunnel d'achat est en option **parce que** le POC doit prouver l'IA — **il est chiffré** : cinq mille quatre cents euros s'il devient prioritaire. »
3. **Gagner 10 secondes** en reformulant : « Si je comprends bien, votre question porte sur… »
4. **Montrer les livrables** : si une question porte sur un chiffre, ouvrir le tableur (onglets Rentabilité, Risques, fiches T2/T3) plutôt que réciter.
5. **Réponse de secours** (jamais inventer) : « Je n'ai pas la valeur exacte en tête, elle est dans le livrable X ; l'ordre de grandeur est… »
6. Si l'évaluateur **conteste un choix** : reconnaître la limite, montrer que le choix est réversible ou couvert (plan B, option chiffrée, jalon de décision). Un choix argumenté n'est jamais « faux ».

Les ~40 questions probables avec réponses complètes : [`04-questions-reponses.md`](./04-questions-reponses.md). Le **top 5** à maîtriser absolument :

| Question | Cœur de la réponse |
|---|---|
| Pourquoi un POC ? | Facteurs de risque du brief → prouver la valeur pour ~49 k€ avant d'investir ; jalon J4 = go/no-go |
| Justifiez les 24 k€ d'UC3 | DS 18 j × 400 + ST 12 j × 800 + Dev 12 j × 450 + UX 4 j × 450 = 7,2 + 9,6 + 5,4 + 1,8 = 24 k€ |
| Pourquoi 2 AIPD seulement ? | Art. 35 : requise si risque élevé ; seuls T2/T3 cumulent images de personnes + IA + profilage |
| Azure américain et RGPD ? | Données en région UE + DPA signé = conforme ; le débat souveraineté existe, migration possible à l'échelle |
| Et si l'essayage déçoit ? | Risque R5 anticipé : plan B côte à côte, tests utilisateurs dès S4, et un no-go documenté reste un résultat de POC |

## Phase de débrief (~5 minutes)

On sort du rôle. L'évaluateur donne son retour ; vous pouvez faire une **auto-évaluation courte** si sollicité :
- un point fort assumé (ex. : la traçabilité besoins → stories → risques → sprints → budget) ;
- un axe d'amélioration lucide (ex. : impliquer des testeuses dès les maquettes pour dé-risquer l'acceptation des photos plus tôt) ;
- remercier, ne pas rouvrir le débat sur une question ratée.

## À éviter

- **Lire les slides** : elles appuient, le discours explique. Les chiffres sont affichés, votre valeur ajoutée est le *pourquoi*.
- Réciter le glossaire : ne définir un terme que si l'évaluateur le demande — mais alors le définir **simplement** ([`03-glossaire.md`](./03-glossaire.md)).
- Présenter la projection 3 ans comme une certitude : c'est un **ordre de grandeur assumé** (le dire avant qu'on vous le reproche).
- Dire « on n'a pas eu le temps » : tout ce qui n'est pas fait est un **choix de périmètre POC** chiffré en option.
- Dépasser 21 minutes : l'évaluateur doit pouvoir dérouler sa grille ; la marge se construit en répétition (viser 18-19 min).
- Improviser la logistique : dérouler la checklist de [`00-deroule-soutenance.md`](./00-deroule-soutenance.md) (visio, vue présentateur `S`, tableurs ouverts, plan B serveur local).
