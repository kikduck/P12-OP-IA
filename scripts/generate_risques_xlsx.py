"""Génération de l'analyse des risques Fashion-Insta au format du template fourni.

Le fichier est généré au format Modèle_analyse_des_risques.xlsx fourni par
Fashion-Insta (colonnes : Facteurs de risque / Risque / Conséquence / Impact
narratif / Impact 0-3 / Probabilité 0-3 / Criticité / Actions préventives /
Actions correctives), avec coloration de la criticité.

Source de vérité narrative : docs/07-analyse-risques.md
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


@dataclass
class Risk:
    id: str
    famille: str
    facteur: str
    risque: str
    consequence: str
    impact_narratif: str
    impact: int
    probabilite: int
    actions_preventives: str
    actions_correctives: str

    @property
    def criticite(self) -> int:
        return self.impact * self.probabilite

    @property
    def niveau(self) -> str:
        c = self.criticite
        if c == 0:
            return "Nul"
        if c <= 2:
            return "Faible"
        if c <= 4:
            return "Moyen"
        if c <= 6:
            return "Élevé"
        return "Critique"


RISKS: list[Risk] = [
    # === ÉQUIPE / RESSOURCES HUMAINES ===
    Risk(
        "R01", "Équipe",
        "Le Data Scientist est junior et s'appuie sur un sous-traitant pour les modèles IA",
        "Le DS junior ne monte pas en compétence assez vite et reste dépendant du sous-traitant à long terme",
        "Perte d'autonomie sur la maintenance et l'évolution des modèles ; coûts de sous-traitance qui ne baissent pas ; dépendance externe sur le cœur métier",
        "Coût × délai × autonomie : maintenance plus chère, capacité d'itération réduite après le MVP",
        3, 2,
        "1) Plan de transfert de compétences formalisé sur 6 mois (pair programming, code review, documentation) ; "
        "2) Formation DS junior MLOps/Computer Vision (40 h sur 3 mois) ; "
        "3) Mentorat hebdomadaire DS senior interne ou freelance ; "
        "4) Code source intégralement détenu par Fashion-Insta (clause IP dans le contrat sous-traitant)",
        "1) Recrutement d'un DS confirmé en CDI si le transfert échoue à mi-parcours ; "
        "2) Maintien temporaire de la sous-traitance avec engagement de transfert renforcé ; "
        "3) Prolonger le contrat de sous-traitance jusqu'au passage de relais",
    ),
    Risk(
        "R02", "Équipe",
        "Les développeurs de l'application mobile travaillent en parallèle sur une autre application urgente",
        "L'équipe mobile n'est pas suffisamment disponible pour tenir le rythme du sprint",
        "Glissement du planning, perte d'avantage concurrentiel, sprints partiellement livrés",
        "Délai × qualité : MVP repoussé, dette technique pour rattraper",
        3, 3,
        "1) Engagement formel de la direction sur l'allocation de 2-3 ETP mobile dédiés dès M+1 ; "
        "2) Synchronisation hebdomadaire avec le chef de projet de l'autre application mobile ; "
        "3) Backlog priorisé en MoSCoW strict pour absorber les aléas ; "
        "4) Découpage en stories de petite taille pour fluidifier les livraisons",
        "1) Recours à un prestataire externe en renfort sur les sprints à risque ; "
        "2) Décalage des Should/Could vers post-MVP ; "
        "3) Renégociation des dates avec le COPIL et le sponsor",
    ),
    Risk(
        "R03", "Équipe",
        "Dépendance forte au sous-traitant IA pour les modèles cœur",
        "Le sous-traitant ne livre pas en temps voulu, livre une qualité insuffisante, ou met fin au contrat",
        "Blocage du projet sur la brique IA ; obligation de re-développer en interne",
        "Délai × coût × qualité : retard majeur, surcoût de re-développement",
        3, 1,
        "1) SLA précis dans le contrat (délais, qualité, pénalités) ; "
        "2) Modèles open source en backup (CLIP, DINOv2) avec POC interne ; "
        "3) Livrables intermédiaires hebdomadaires + démos ; "
        "4) Clause de réversibilité (code + documentation à Fashion-Insta)",
        "1) Activation du backup open source self-hosté ; "
        "2) Bascule sur un autre sous-traitant pré-sélectionné en plan B ; "
        "3) Re-priorisation du périmètre IA pour le MVP",
    ),
    Risk(
        "R04", "Équipe",
        "Faible taille de l'équipe et compétences clés portées par peu de personnes",
        "Indisponibilité prolongée (maladie, départ) d'une ressource clé (DS, lead mobile, DPO)",
        "Activité bloquée le temps de remplacer ou de transmettre",
        "Délai : retard de plusieurs semaines selon la ressource impactée",
        2, 2,
        "1) Documentation systématique (code, décisions d'architecture, choix de modèles) ; "
        "2) Pair programming et code reviews pour partager les connaissances ; "
        "3) Aucun savoir-faire critique tenu par une seule personne (règle 'bus factor ≥ 2') ; "
        "4) Vivier de prestataires pré-qualifiés",
        "1) Mobilisation d'un freelance ou prestataire en relais court terme ; "
        "2) Re-priorisation du sprint en cours pour absorber l'absence",
    ),

    # === DÉLAI / PILOTAGE ===
    Risk(
        "R05", "Délai",
        "Un concurrent prépare le même type d'application — course au time-to-market",
        "Le concurrent sort son application avant nous",
        "Perte de l'avantage du first mover, plus grande difficulté d'acquisition d'utilisatrices",
        "Délai × business : moins d'adoption, ROI du projet à la baisse",
        3, 2,
        "1) Périmètre MVP strictement priorisé MoSCoW ; "
        "2) Veille concurrentielle hebdomadaire ; "
        "3) Communication marketing préparée en parallèle pour un lancement éclair ; "
        "4) Bêta-tests fermés dès M+4 pour valider l'adéquation produit",
        "1) Lancement anticipé d'une version réduite (auth + recos préférences + back-office) si le MVP complet glisse ; "
        "2) Stratégie de différenciation marketing 'RGPD' renforcée ; "
        "3) Adaptation prix / promo de lancement",
    ),
    Risk(
        "R06", "Délai",
        "Périmètre vaste avec des demandes métier qui peuvent évoluer",
        "Scope creep : ajout de fonctionnalités non prévues qui retarde le MVP",
        "Glissement du planning, dette technique, démotivation de l'équipe",
        "Délai × qualité : MVP livré en retard et/ou incomplet",
        2, 2,
        "1) Definition of Ready stricte (toute nouvelle US passe par le PO + chef de projet) ; "
        "2) Change request process formel pour toute modification de scope ; "
        "3) Backlog gelé à chaque sprint planning ; "
        "4) Métrique 'scope creep ratio' suivie en sprint review",
        "1) Reporter toute évolution non-MVP en post-MVP ; "
        "2) Arbitrage explicite au COPIL si pression métier forte",
    ),
    Risk(
        "R07", "Délai",
        "Forte interdépendance entre les briques (mobile / backend / IA / catalogue)",
        "Une équipe est bloquée en attente d'une autre",
        "Cycle d'attente, productivité réduite, sprints incomplets",
        "Délai × productivité : -20 % de vélocité possible",
        2, 2,
        "1) Architecture orientée API contractuelle (OpenAPI/Protobuf) figée tôt ; "
        "2) Mock servers pour permettre le développement en parallèle ; "
        "3) Synchronisation COTECH hebdomadaire ; "
        "4) Daily stand-up cross-équipe",
        "1) Re-priorisation pour qu'une équipe bloquée travaille sur des stories indépendantes ; "
        "2) Renforcement temporaire de l'équipe bloquante",
    ),

    # === BUDGET / FINANCIER ===
    Risk(
        "R08", "Budget",
        "Choix d'une infrastructure cloud souveraine européenne (plus chère que les hyperscalers US)",
        "Dépassement du budget infra IA (GPU EU plus chers, mutualisation moindre)",
        "Le ROI se dégrade ; le COPIL pourrait remettre en cause le choix de souveraineté",
        "Coût : surcoût de 30 à 60 % sur le poste cloud IA vs option hyperscaler US",
        2, 3,
        "1) FinOps dès le démarrage (tagging cloud, dashboards de coût) ; "
        "2) Quantification du surcoût et acceptation explicite par le COPIL en début de projet ; "
        "3) Optimisation continue (autoscaling, instances spot/préemptibles, distillation modèle) ; "
        "4) Cache agressif des inférences récurrentes ; "
        "5) Comparaison régulière OVH vs Scaleway vs on-premise GPU",
        "1) Re-négociation tarifaire avec le fournisseur ; "
        "2) Optimisation modèle (quantization, ONNX, batching) ; "
        "3) Dégradation contrôlée : ralentir la latence sur les pics pour économiser ; "
        "4) Hybridation : repli partiel sur instances EU d'hyperscaler si le surcoût est intenable, en assumant un message marketing révisé",
    ),
    Risk(
        "R09", "Budget",
        "Sous-traitance IA facturée au temps passé",
        "Dépassement budgétaire de la sous-traitance IA",
        "Le ROI se dégrade, marges de manœuvre réduites",
        "Coût : +20 à +50 % possibles sur le poste sous-traitance",
        2, 2,
        "1) Contrat au forfait sur les livrables clés (pas régie pure) ; "
        "2) Suivi mensuel des heures consommées vs budget ; "
        "3) Définition claire des périmètres (ne pas demander hors-scope) ; "
        "4) Réversibilité dans le contrat",
        "1) Re-négocier le périmètre en cours ; "
        "2) Internaliser les tâches restantes dès que le DS junior est autonome ; "
        "3) Recourir à un autre prestataire moins cher pour les tâches non critiques",
    ),

    # === IA / MODÈLE ===
    Risk(
        "R10", "IA / Modèle",
        "Qualité des recommandations dépend du dataset et du fine-tuning",
        "Le CTR sur recommandations est inférieur à l'objectif (12 %)",
        "Adoption en deçà des prévisions, désengagement utilisatrices, KPI manqués",
        "Business × adoption : conversion réduite, churn élevé",
        3, 2,
        "1) Dataset diversifié (multi-marques, multi-styles, multi-morphologies) ; "
        "2) Fine-tuning itératif avec validation humaine (Product Owner + métier) ; "
        "3) A/B testing en bêta sur plusieurs variantes du modèle ; "
        "4) Boucle de feedback utilisatrice (likes/dislikes) intégrée au ré-entraînement hebdo ; "
        "5) Métriques precision@K, recall@K, NDCG suivies en continu",
        "1) Ré-entraînement avec dataset enrichi (acquisition complémentaire) ; "
        "2) Bascule sur un modèle de retrieval plus fort (Two-Tower, ColBERT) ; "
        "3) Heuristiques de fallback (recommandation par marque/style seul si le modèle hybride sous-performe)",
    ),
    Risk(
        "R11", "IA / Modèle",
        "Le dataset d'entraînement peut être biaisé (sous-représentation de certaines morphologies, ethnies, âges)",
        "Le modèle discrimine certaines utilisatrices (recos pauvres ou inadaptées)",
        "Réputation, sanction AI Act, perte d'utilisatrices issues des sous-groupes mal servis",
        "Réputation × légal × adoption : très grave si médiatisé",
        3, 2,
        "1) Audit du dataset dès la conception (représentativité morphologies, ethnies, âges) ; "
        "2) Modèles équitables ou contraintes d'équité (fairness constraints) ; "
        "3) Métriques de performance par sous-groupes (parité démographique, equalized odds) ; "
        "4) Diversification proactive du dataset (sourcing partenaire) ; "
        "5) Charte éthique IA validée par le DPO et le Juridique",
        "1) Ré-équilibrage du dataset (oversampling) ; "
        "2) Correction post-hoc (re-ranking avec contraintes d'équité) ; "
        "3) Communication transparente, plan de remédiation publié",
    ),
    Risk(
        "R12", "IA / Modèle",
        "Modèles probabilistes peuvent produire des sorties absurdes",
        "Hallucinations / mauvaises associations (T-shirt rose + pantalon orange suggéré)",
        "Crédibilité de la recommandation entamée, désengagement",
        "Qualité × adoption : baisse du CTR, mauvais bouche-à-oreille",
        2, 2,
        "1) Contraintes métiers en post-traitement (matching couleur, cohérence style) ; "
        "2) Seuil de confiance minimum avant affichage ; "
        "3) Tests d'acceptation avec un panel de stylistes ; "
        "4) Filtrage explicite des associations interdites par la marque",
        "1) Désactivation temporaire de la fonction concernée ; "
        "2) Patch de règles métiers en urgence ; "
        "3) Ré-entraînement avec exemples négatifs",
    ),
    Risk(
        "R13", "IA / Modèle",
        "Distribution des données évolue dans le temps (nouvelles tendances, saisons)",
        "Data drift / concept drift non détecté → dégradation silencieuse du modèle",
        "Recommandations de moins en moins pertinentes",
        "Qualité × business : KPI qui se dégradent lentement, difficile à attribuer",
        2, 3,
        "1) Monitoring drift (KL divergence, PSI, performance @ K) en continu ; "
        "2) Alerting automatique sur seuils ; "
        "3) Ré-entraînement programmé (hebdomadaire) + à la demande ; "
        "4) MLOps avec versioning de modèles (MLflow ou équivalent)",
        "1) Ré-entraînement urgence avec données fraîches ; "
        "2) Rollback à un modèle stable précédent",
    ),
    Risk(
        "R14", "IA / Modèle",
        "Inférence IA coûteuse, latence sensible aux pics de charge",
        "Latence p95 dépasse 800 ms / 3 s (selon brique) lors de pics utilisatrices",
        "Mauvaise expérience utilisatrice → désengagement",
        "Qualité × adoption : crash app store, churn",
        2, 2,
        "1) Tests de charge dès M+4 ; "
        "2) Auto-scaling et caching agressif ; "
        "3) Modèles distillés / quantization pour les inférences temps réel ; "
        "4) SLO définis et observabilité (Prometheus, Grafana)",
        "1) Dégradation gracieuse (fallback simpler model) ; "
        "2) Cache pré-calculé enrichi ; "
        "3) Scaling vertical d'urgence",
    ),
    Risk(
        "R15", "IA / Modèle",
        "L'essayage virtuel 2D (compositing) a un rendu approximatif vs un modèle génératif",
        "Les utilisatrices jugent l'essayage virtuel peu réaliste",
        "Désengagement sur la fonction phare, déception",
        "Adoption × image : 'gadget' au lieu de différenciateur",
        2, 2,
        "1) Communication honnête : 'aperçu indicatif' ; "
        "2) UX qui valorise l'utilité (couleur, coupe) plus que le photoréalisme ; "
        "3) Bêta-tests pour calibrer la perception ; "
        "4) Roadmap génératif (V1) communiquée",
        "1) Accélérer la roadmap génératif si la perception est trop négative ; "
        "2) Désactiver l'essayage pour les produits où le rendu est mauvais ; "
        "3) Compenser par une fonction 'voir sur mannequin' photoréaliste",
    ),

    # === RGPD / LÉGAL ===
    Risk(
        "R16", "RGPD / Légal",
        "Les données image sont des données personnelles sensibles, traitées en masse",
        "Fuite de photos personnelles d'utilisatrices (compromission BDD ou stockage objet)",
        "Sanction CNIL, perte de confiance massive, plainte collective, fin du produit",
        "Critique : amende RGPD (jusqu'à 4 % du CA mondial), atteinte de réputation irréversible",
        3, 1,
        "1) Chiffrement at-rest (AES-256) et in-transit (TLS 1.3) ; "
        "2) Séparation logique des photos par compartiment chiffré (key per user envisageable) ; "
        "3) Accès strictement limité (RBAC + log d'accès systématique) ; "
        "4) Pas de copie en environnement de dev/preprod ; données synthétiques pour les tests ; "
        "5) Audit de sécurité externe avant mise en production ; "
        "6) Bug bounty post-lancement ; "
        "7) Tests d'intrusion réguliers",
        "1) Activation du plan de réponse à incident (PRI) : notification CNIL < 72 h, notification utilisatrices, communication crise ; "
        "2) Isolation et forensic ; "
        "3) Révocation des clés de chiffrement compromises ; "
        "4) Indemnisation des utilisatrices ; "
        "5) Plan de remédiation public",
    ),
    Risk(
        "R17", "RGPD / Légal",
        "Multiplicité des traitements et obligations RGPD à tenir à jour",
        "Non-conformité RGPD détectée par la CNIL (registre, AIPD, droits non respectés…)",
        "Avertissement ou sanction CNIL, obligation de mise en conformité urgente",
        "Légal × image : amende possible, perte de confiance",
        2, 2,
        "1) DPO impliqué dès le cadrage ; "
        "2) Registre des traitements tenu à jour (cf. registre-rgpd.ods) ; "
        "3) AIPD réalisée et révisée annuellement ; "
        "4) Tous les droits utilisateurs implémentés (US-042 à US-049) ; "
        "5) Audit RGPD externe pré-lancement ; "
        "6) Politique de confidentialité claire (en français, langage non juridique) ; "
        "7) Formation RGPD pour toute l'équipe",
        "1) Plan de mise en conformité urgent piloté par le DPO ; "
        "2) Coopération transparente avec la CNIL ; "
        "3) Communication mesurée vers les utilisatrices",
    ),
    Risk(
        "R18", "RGPD / Légal",
        "L'AI Act européen entre en application progressive avec des obligations pour les systèmes IA",
        "Non-conformité AI Act au lancement (transparence, gouvernance, documentation)",
        "Sanctions (jusqu'à 35 M€ ou 7 % du CA mondial), obligation de retrait du marché",
        "Légal × business : amende et arrêt commercialisation",
        3, 1,
        "1) Classification du système IA (probablement 'risque limité' → obligation de transparence) ; "
        "2) Documentation des modèles (model cards, datasheets) ; "
        "3) Explicabilité native (US-020) ; "
        "4) Système de gouvernance IA (charte éthique, comité) ; "
        "5) Veille juridique régulière sur l'AI Act ; "
        "6) Audit AI Act pré-lancement par le Juridique",
        "1) Mise en conformité urgente avec accompagnement Juridique ; "
        "2) Retrait temporaire des fonctions concernées si nécessaire ; "
        "3) Communication transparente",
    ),
    Risk(
        "R19", "RGPD / Légal",
        "Recours à des sous-traitants (sous-traitant IA, hébergeur, PSP)",
        "Faille / non-conformité chez un sous-traitant entraîne une responsabilité conjointe",
        "Sanction CNIL contre Fashion-Insta même si la faute est externe",
        "Légal × image : amende et perte de confiance",
        2, 2,
        "1) DPA (Data Processing Agreement) signés avec chaque sous-traitant ; "
        "2) Vérification des certifications (ISO 27001, HDS, SOC 2) ; "
        "3) Audit annuel des sous-traitants ; "
        "4) Liste des sous-traitants publiée (transparence) ; "
        "5) Clause de notification d'incident < 24 h",
        "1) Activation du DPA (responsabilité du sous-traitant) ; "
        "2) Bascule vers un autre sous-traitant ; "
        "3) Notification CNIL + utilisatrices",
    ),
    Risk(
        "R20", "RGPD / Légal",
        "Cloud Act US et lois extraterritoriales sur les fournisseurs cloud",
        "Réquisition judiciaire US sur un fournisseur US (même région EU) → accès à nos données",
        "Atteinte directe à la promesse de souveraineté, perte de crédibilité",
        "Image × légal : positionnement RGPD-by-design détruit, perte d'utilisatrices",
        2, 1,
        "1) **Aucune** dépendance Big Tech US pour les données personnelles (cf. stratégie IA hybride souveraine) ; "
        "2) Cloud souverain européen (OVHcloud / Scaleway / Outscale) ; "
        "3) Audit annuel de la chaîne d'approvisionnement cloud ; "
        "4) Chiffrement de bout en bout côté client là où c'est possible",
        "1) Communication transparente immédiate ; "
        "2) Bascule vers un fournisseur alternatif sous 30 jours ; "
        "3) Coopération transparente CNIL + EDPB",
    ),

    # === CYBERSÉCURITÉ ===
    Risk(
        "R21", "Cybersécurité",
        "Visibilité forte du produit + données sensibles = cible attractive",
        "Attaque DDoS lors du lancement",
        "Indisponibilité de service, mauvaise expérience de lancement",
        "Image × business : effet 'rate de lancement', mauvais buzz",
        2, 2,
        "1) Anti-DDoS managé chez l'hébergeur ; "
        "2) CDN (anti-flood, geo-blocking) ; "
        "3) Rate limiting applicatif ; "
        "4) Auto-scaling élastique ; "
        "5) Plan de communication crise pré-rédigé",
        "1) Activation de la protection renforcée ; "
        "2) Bascule sur infrastructure de secours ; "
        "3) Communication temps réel statut transparent",
    ),
    Risk(
        "R22", "Cybersécurité",
        "Comptes admin avec accès aux données utilisatrices",
        "Compromission d'un compte admin (phishing, fuite credentials)",
        "Accès non autorisé aux données sensibles, exfiltration possible",
        "Critique : équivalent fuite de données massives",
        3, 1,
        "1) MFA obligatoire (US-050) ; "
        "2) RBAC granulaire (least privilege) ; "
        "3) Logs d'accès complets + détection d'anomalie ; "
        "4) Rotation périodique des credentials ; "
        "5) Formation phishing pour les admins ; "
        "6) Zero Trust",
        "1) Révocation immédiate de l'accès compromis ; "
        "2) Analyse forensic ; "
        "3) Notification CNIL si données exfiltrées ; "
        "4) Audit post-incident et durcissement",
    ),
    Risk(
        "R23", "Cybersécurité",
        "APIs exposées à Internet, complexité du code",
        "Vulnérabilité applicative exploitée (injection SQL, IDOR, etc.)",
        "Accès non autorisé à des données ou actions privilégiées",
        "Légal × image : équivalent fuite",
        3, 2,
        "1) OWASP Top 10 traité par défaut ; "
        "2) Code review systématique ; "
        "3) SAST/DAST dans la CI/CD ; "
        "4) Dépendances scannées (Snyk, Dependabot) ; "
        "5) Test d'intrusion avant chaque release majeure ; "
        "6) Bug bounty",
        "1) Patch d'urgence ; "
        "2) Mitigation WAF si patch impossible immédiatement ; "
        "3) Communication CNIL si données touchées",
    ),
    Risk(
        "R24", "Cybersécurité",
        "Modèles IA exposés via API",
        "Attaque adversariale (prompt injection, adversarial inputs, vol de modèle)",
        "Recommandations biaisées, modèle exfiltré, déni de service",
        "Image × business : recos absurdes, IP volée",
        2, 1,
        "1) Validation/sanitization des inputs ; "
        "2) Rate limiting + détection d'anomalies ; "
        "3) Monitoring des sorties anormales ; "
        "4) Pas d'exposition directe des embeddings ; "
        "5) Veille recherche adversarial ML",
        "1) Blocage temporaire de l'endpoint ; "
        "2) Ré-entraînement avec exemples adversariaux ; "
        "3) Filtre de sortie renforcé",
    ),

    # === ADOPTION / PRODUIT ===
    Risk(
        "R25", "Adoption",
        "L'app demande aux utilisatrices de photographier leur garde-robe (effort + intime)",
        "UX d'onboarding jugée intrusive ou trop chronophage → abandon",
        "Conversion onboarding faible, peu de garde-robes constituées, valeur IA réduite",
        "Adoption × business : taux d'activation insuffisant",
        2, 3,
        "1) UX étudiée et testée en amont (5+ rounds de tests utilisateurs) ; "
        "2) Onboarding progressif (recos sans garde-robe possibles dès J0) ; "
        "3) Gamification (vis 5/20 vêtements de ta garde-robe) ; "
        "4) Communication 'photos en France, supprimables à tout moment' ; "
        "5) Import depuis Instagram (V1) pour faciliter",
        "1) Refonte onboarding ; "
        "2) Augmenter la part de recos par préférences (sans photos) ; "
        "3) Incentives (réduction, badge) pour photographier",
    ),
    Risk(
        "R26", "Adoption",
        "Marché compétitif, attention des utilisatrices limitée",
        "MAU réelles inférieures à l'objectif de 50 k à M+3 post-lancement",
        "ROI projet remis en question, valeurs business non atteintes",
        "Business : adoption insuffisante, KPI manqués",
        3, 2,
        "1) Plan marketing solide (acquisition + ASO + influence) ; "
        "2) Bêta fermée pour roder l'app avant le lancement ; "
        "3) Bouche-à-oreille via fonction 'partage tenue' ; "
        "4) Programme d'ambassadrices ; "
        "5) Suivi MAU/WAU/DAU hebdomadaire",
        "1) Boost marketing (paid acquisition) ; "
        "2) Pivot sur le persona V1 (Gen Z) si la cible 25-40 sous-performe ; "
        "3) Promotions sur les premiers achats",
    ),
    Risk(
        "R27", "Adoption",
        "Recommandations ne convergent qu'avec un volume minimal de données utilisatrice",
        "Mauvaise rétention J+7 / J+30 (utilisatrices testent une fois et reviennent peu)",
        "Pas de boucle vertueuse, churn élevé",
        "Business : churn, faible LTV",
        2, 3,
        "1) Onboarding qui démontre la valeur dès J0 (5 recos précises immédiatement) ; "
        "2) Notifications push intelligentes (pas spam, nouveautés marques favorites) ; "
        "3) Programme de fidélité (points par feedback IA) ; "
        "4) Newsletter style 'votre semaine de Fashion-Insta'",
        "1) Re-engagement campaign ciblée ; "
        "2) Audit UX en profondeur ; "
        "3) Incentives produits pour le retour",
    ),
    Risk(
        "R28", "Adoption",
        "App store reviews influencent fortement l'acquisition organique",
        "Mauvaises notes (< 3,5) sur App Store / Google Play",
        "Acquisition organique en chute, image dégradée",
        "Business : CAC explose, croissance ralentie",
        2, 2,
        "1) Bêta-tests intensifs pour traquer les bugs avant release ; "
        "2) Demande de review intelligente (utilisatrices satisfaites uniquement) ; "
        "3) Service client réactif (réponse < 24 h) ; "
        "4) Roadmap publique des correctifs",
        "1) Hotfix urgent pour les bugs majeurs ; "
        "2) Réponse personnalisée aux reviews négatives ; "
        "3) Mise à jour fréquente pour montrer la dynamique",
    ),

    # === MARCHÉ / EXTERNE ===
    Risk(
        "R29", "Marché",
        "Marché de la mode en mouvement, plusieurs acteurs investissent en IA",
        "Le concurrent direct sort une version supérieure / plus tôt que prévu",
        "Perte de l'avantage compétitif, repositionnement difficile",
        "Business : ROI dégradé, repositionnement nécessaire",
        2, 2,
        "1) Veille concurrentielle continue ; "
        "2) Différenciation forte (RGPD-by-design) difficilement copiable ; "
        "3) Capacité d'itération rapide (CI/CD, A/B test) ; "
        "4) Partenariats exclusifs avec marques",
        "1) Accélérer la roadmap V1 (essayage génératif) ; "
        "2) Renforcer la promesse RGPD (audit public, certification) ; "
        "3) Communiquer la souveraineté comme barrière",
    ),
    Risk(
        "R30", "Marché",
        "Cadre légal mouvant (CNIL, AI Act, ePrivacy)",
        "Évolution réglementaire impose un changement majeur dans l'app",
        "Refonte de fonctionnalités, retard et surcoût",
        "Légal × coût : refonte partielle, surcoût",
        2, 2,
        "1) Veille juridique continue (Juridique + DPO) ; "
        "2) Architecture flexible (paramétrable) sur les points sensibles (consentement, durée conservation) ; "
        "3) Participation à des consultations publiques",
        "1) Sprint dédié à la mise en conformité ; "
        "2) Accompagnement par un cabinet juridique spécialisé",
    ),

    # === INFRASTRUCTURE ===
    Risk(
        "R31", "Infrastructure",
        "Dépendance à un cloud souverain européen unique",
        "Indisponibilité majeure du cloud (panne OVH/Scaleway type SBG)",
        "App indisponible plusieurs heures à plusieurs jours",
        "Business × image : revenu perdu, App Store reviews négatives",
        3, 1,
        "1) Architecture multi-zones / multi-régions chez le même fournisseur ; "
        "2) Évaluation d'une stratégie multi-cloud souverain (OVH + Scaleway pour le critique) ; "
        "3) Sauvegardes off-site testées régulièrement ; "
        "4) Plan de continuité d'activité (PCA) documenté et testé",
        "1) Activation du PCA (bascule sur région secondaire) ; "
        "2) Communication transparente (statut page) ; "
        "3) Sortie d'incident avec post-mortem public",
    ),
    Risk(
        "R32", "Infrastructure",
        "Pic de charge inattendu (buzz marketing, mention presse)",
        "Scaling insuffisant lors d'un pic, app ralentie/inaccessible",
        "Mauvaise expérience sur un moment d'opportunité",
        "Image × business : effet 'rate'",
        2, 2,
        "1) Auto-scaling configuré et testé ; "
        "2) Tests de charge réguliers ; "
        "3) Pré-scaling avant événements prévisibles ; "
        "4) Architecture cloud-native (statelessness, async)",
        "1) Scaling manuel d'urgence ; "
        "2) Mode dégradé (désactivation des fonctions coûteuses) ; "
        "3) File d'attente avec communication transparente",
    ),
    Risk(
        "R33", "Infrastructure",
        "Sauvegardes nécessaires mais souvent non testées",
        "Sauvegardes corrompues ou non restaurables découvertes au moment du besoin",
        "Perte de données utilisatrices",
        "Critique : perte de données = perte de confiance majeure",
        3, 1,
        "1) Stratégie 3-2-1 (3 copies, 2 supports, 1 off-site) ; "
        "2) Tests de restauration mensuels documentés ; "
        "3) Backups chiffrés ; "
        "4) Sauvegardes immuables (anti-ransomware)",
        "1) Restauration depuis off-site ; "
        "2) Communication CNIL + utilisatrices si perte avérée",
    ),

    # === ÉTHIQUE / RÉPUTATION ===
    Risk(
        "R34", "Éthique",
        "Recommandations IA peuvent involontairement renforcer des stéréotypes",
        "Stéréotypes de genre, de morphologie, de classe sociale dans les recos",
        "Bad buzz, articles de presse, perte d'utilisatrices sensibles",
        "Image × adoption : crise réputationnelle",
        2, 2,
        "1) Charte éthique IA partagée par toute l'équipe ; "
        "2) Audit des sorties par un panel diversifié de stylistes ; "
        "3) Métriques d'équité par sous-groupe (cf. R11) ; "
        "4) Comité éthique trimestriel",
        "1) Communication transparente, plan correctif ; "
        "2) Ré-entraînement avec exemples équilibrants ; "
        "3) Possibilité pour les utilisatrices de signaler une reco problématique",
    ),
    Risk(
        "R35", "Éthique",
        "Affichage de tailles / suggestions liées au corps",
        "Risque de body shaming involontaire (affichage de tailles, suggestions inadaptées à la morphologie)",
        "Critiques médiatiques, retrait App Store, perte d'utilisatrices",
        "Image × adoption : crise réputationnelle",
        2, 2,
        "1) Revue UX par des experts inclusivité ; "
        "2) Pas d'affichage des tailles dans les visuels (juste sélection au moment de l'achat) ; "
        "3) Visuels de mannequins diversifiés ; "
        "4) Test utilisateur avec un panel inclusif",
        "1) Modification UX urgente ; "
        "2) Communication d'excuses et plan d'action ; "
        "3) Partenariat avec association",
    ),
    Risk(
        "R36", "Éthique",
        "Crise pouvant survenir (fuite, biais, plainte)",
        "Mauvaise gestion d'un incident réputationnel",
        "Aggravation de la crise, perte de confiance durable",
        "Image : effet 'cover-up' désastreux",
        3, 1,
        "1) Plan de crise documenté (PRI) ; "
        "2) Porte-parole identifié ; "
        "3) Templates de communication ; "
        "4) Exercices de simulation annuels",
        "1) Activation du PRI ; "
        "2) Transparence radicale (communication ouverte, post-mortem public) ; "
        "3) Mesures correctives rapides et visibles",
    ),
]


CRITICITY_COLORS = {
    "Nul": "FFFFFF",
    "Faible": "A9DFBF",     # vert clair
    "Moyen": "F9E79F",      # jaune
    "Élevé": "F5B041",      # orange
    "Critique": "E74C3C",   # rouge
}

FAMILY_COLORS = {
    "Équipe": "D5DBDB",
    "Délai": "D6EAF8",
    "Budget": "FDEBD0",
    "IA / Modèle": "E8DAEF",
    "RGPD / Légal": "FADBD8",
    "Cybersécurité": "F2D7D5",
    "Adoption": "D4E6F1",
    "Marché": "FCF3CF",
    "Infrastructure": "D1F2EB",
    "Éthique": "FAE5D3",
}


def build_workbook(output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    # === Onglet 1 : Risques (format Fashion-Insta) ===
    sheet = wb.create_sheet("Risques")

    headers = [
        "ID", "Famille",
        "Facteurs de risque\n(Etant donné que ...)",
        "Risque\n(Si ... événement redouté)",
        "Conséquence\n(Alors ...)",
        "Impact narratif\n(coût, délai, qualité, satisfaction client)",
        "Impact\n(0 à 3)",
        "Probabilité\n(0 à 3)",
        "Criticité\n(impact × prob)",
        "Niveau",
        "Actions de prévention\n(pour éviter l'événement)",
        "Actions de correction\n(si événement avéré)",
    ]
    sheet.append(headers)

    header_fill = PatternFill("solid", fgColor="2C3E50")
    header_font = Font(bold=True, color="FFFFFF", size=10)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)
    thin = Side(border_style="thin", color="999999")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col_idx in range(1, len(headers) + 1):
        c = sheet.cell(row=1, column=col_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = center
        c.border = border
    sheet.row_dimensions[1].height = 50

    for risk in RISKS:
        row = [
            risk.id, risk.famille, risk.facteur, risk.risque, risk.consequence,
            risk.impact_narratif, risk.impact, risk.probabilite,
            risk.criticite, risk.niveau,
            risk.actions_preventives, risk.actions_correctives,
        ]
        sheet.append(row)
        r = sheet.max_row

        for col_idx in range(1, len(headers) + 1):
            sheet.cell(row=r, column=col_idx).alignment = wrap
            sheet.cell(row=r, column=col_idx).border = border

        for centered_col in (1, 2, 7, 8, 9, 10):
            sheet.cell(row=r, column=centered_col).alignment = center
        sheet.cell(row=r, column=2).fill = PatternFill("solid", fgColor=FAMILY_COLORS.get(risk.famille, "FFFFFF"))

        crit_cell = sheet.cell(row=r, column=9)
        crit_cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[risk.niveau])
        crit_cell.font = Font(bold=True)
        niv_cell = sheet.cell(row=r, column=10)
        niv_cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[risk.niveau])
        niv_cell.font = Font(bold=True)

    widths = [6, 15, 30, 28, 30, 30, 8, 10, 9, 10, 50, 45]
    for i, w in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(i)].width = w

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    # === Onglet 2 : Matrice Impact × Probabilité ===
    matrix = wb.create_sheet("Matrice I×P")
    matrix["A1"] = "Matrice Impact × Probabilité"
    matrix["A1"].font = Font(bold=True, size=14)
    matrix.merge_cells("A1:E1")

    matrix["A3"] = "Impact ↓ \\ Probabilité →"
    matrix["A3"].font = Font(bold=True)
    matrix["A3"].alignment = center

    for col, prob_label in enumerate(["0 - Très improbable", "1 - Peu probable", "2 - Probable", "3 - Très probable"], start=2):
        c = matrix.cell(row=3, column=col, value=prob_label)
        c.font = Font(bold=True)
        c.alignment = center
        c.fill = PatternFill("solid", fgColor="2C3E50")
        c.font = Font(bold=True, color="FFFFFF")

    impact_labels = {
        3: "3 - Critique",
        2: "2 - Important",
        1: "1 - Faible",
        0: "0 - Négligeable",
    }

    for row_idx, impact in enumerate([3, 2, 1, 0], start=4):
        c = matrix.cell(row=row_idx, column=1, value=impact_labels[impact])
        c.font = Font(bold=True, color="FFFFFF")
        c.alignment = center
        c.fill = PatternFill("solid", fgColor="2C3E50")
        for col_idx, prob in enumerate(range(0, 4), start=2):
            cell = matrix.cell(row=row_idx, column=col_idx)
            crit = impact * prob
            if crit == 0:
                niveau = "Nul"
            elif crit <= 2:
                niveau = "Faible"
            elif crit <= 4:
                niveau = "Moyen"
            elif crit <= 6:
                niveau = "Élevé"
            else:
                niveau = "Critique"

            risks_in_cell = [r.id for r in RISKS if r.impact == impact and r.probabilite == prob]
            label = f"{crit}\n{niveau}"
            if risks_in_cell:
                label += "\n" + ", ".join(risks_in_cell)
            cell.value = label
            cell.alignment = center
            cell.border = border
            cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[niveau])
            cell.font = Font(bold=True, size=10)

    for col in range(1, 6):
        matrix.column_dimensions[get_column_letter(col)].width = 22
    for row in range(4, 8):
        matrix.row_dimensions[row].height = 80

    matrix["A9"] = "Cotation : Critique = 9 (rouge) | Élevé = 6 (orange) | Moyen = 3-4 (jaune) | Faible = 1-2 (vert) | Nul = 0"
    matrix["A9"].font = Font(italic=True, size=9)
    matrix.merge_cells("A9:E9")

    # === Onglet 3 : Synthèse par famille ===
    summary = wb.create_sheet("Synthèse familles")
    sum_headers = ["Famille", "# Risques", "Criticité moyenne",
                   "Critique", "Élevé", "Moyen", "Faible"]
    summary.append(sum_headers)
    for col_idx in range(1, len(sum_headers) + 1):
        c = summary.cell(row=1, column=col_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = center
        c.border = border

    families = sorted({r.famille for r in RISKS}, key=lambda x: x)
    for fam in families:
        fam_risks = [r for r in RISKS if r.famille == fam]
        moyenne = sum(r.criticite for r in fam_risks) / len(fam_risks)
        critique = sum(1 for r in fam_risks if r.niveau == "Critique")
        eleve = sum(1 for r in fam_risks if r.niveau == "Élevé")
        moyen = sum(1 for r in fam_risks if r.niveau == "Moyen")
        faible = sum(1 for r in fam_risks if r.niveau == "Faible")
        summary.append([fam, len(fam_risks), round(moyenne, 2),
                        critique, eleve, moyen, faible])
        r = summary.max_row
        summary.cell(row=r, column=1).fill = PatternFill("solid", fgColor=FAMILY_COLORS.get(fam, "FFFFFF"))
        for col_idx in range(1, len(sum_headers) + 1):
            summary.cell(row=r, column=col_idx).border = border
            summary.cell(row=r, column=col_idx).alignment = center

    total_row = ["TOTAL", len(RISKS),
                 round(sum(r.criticite for r in RISKS) / len(RISKS), 2),
                 sum(1 for r in RISKS if r.niveau == "Critique"),
                 sum(1 for r in RISKS if r.niveau == "Élevé"),
                 sum(1 for r in RISKS if r.niveau == "Moyen"),
                 sum(1 for r in RISKS if r.niveau == "Faible")]
    summary.append(total_row)
    last = summary.max_row
    for col_idx in range(1, len(sum_headers) + 1):
        c = summary.cell(row=last, column=col_idx)
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="ECF0F1")
        c.border = border
        c.alignment = center

    widths = [22, 12, 18, 11, 9, 9, 9]
    for i, w in enumerate(widths, start=1):
        summary.column_dimensions[get_column_letter(i)].width = w

    # === Onglet 4 : Légende ===
    legend = wb.create_sheet("Légende")
    legend["A1"] = "Légende — Analyse des risques Fashion-Insta"
    legend["A1"].font = Font(bold=True, size=14, color="2C3E50")

    legend["A3"] = "Cotation Impact (0-3)"
    legend["A3"].font = Font(bold=True, size=12)
    impact_legend = [
        (0, "Négligeable", "Aucun effet notable"),
        (1, "Faible", "Effet limité, absorbable dans le projet"),
        (2, "Important", "Effet significatif sur coût, délai ou qualité"),
        (3, "Critique", "Effet majeur pouvant remettre en cause le projet"),
    ]
    for i, (v, name, desc) in enumerate(impact_legend, start=4):
        legend.cell(row=i, column=1, value=v).font = Font(bold=True)
        legend.cell(row=i, column=1).alignment = center
        legend.cell(row=i, column=2, value=name).font = Font(bold=True)
        legend.cell(row=i, column=3, value=desc)

    legend["A10"] = "Cotation Probabilité (0-3)"
    legend["A10"].font = Font(bold=True, size=12)
    proba_legend = [
        (0, "Très improbable", "Survenance théorique"),
        (1, "Peu probable", "Survenance possible mais rare"),
        (2, "Probable", "Survenance attendue dans le projet"),
        (3, "Très probable", "Survenance quasi-certaine"),
    ]
    for i, (v, name, desc) in enumerate(proba_legend, start=11):
        legend.cell(row=i, column=1, value=v).font = Font(bold=True)
        legend.cell(row=i, column=1).alignment = center
        legend.cell(row=i, column=2, value=name).font = Font(bold=True)
        legend.cell(row=i, column=3, value=desc)

    legend["A17"] = "Niveaux de criticité (Impact × Probabilité)"
    legend["A17"].font = Font(bold=True, size=12)
    crit_legend = [
        ("Nul", "0", "Pas d'action requise"),
        ("Faible", "1-2", "Surveillance passive"),
        ("Moyen", "3-4", "Actions préventives standard"),
        ("Élevé", "6", "Plan d'action dédié + suivi régulier"),
        ("Critique", "9", "Plan d'action prioritaire + remontée sponsor"),
    ]
    for i, (name, val, desc) in enumerate(crit_legend, start=18):
        cell = legend.cell(row=i, column=1, value=name)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=CRITICITY_COLORS[name])
        cell.alignment = center
        legend.cell(row=i, column=2, value=val).font = Font(bold=True)
        legend.cell(row=i, column=2).alignment = center
        legend.cell(row=i, column=3, value=desc)

    legend["A25"] = "Sources de vérité"
    legend["A25"].font = Font(bold=True, size=12)
    legend["A26"] = "Source narrative : docs/07-analyse-risques.md"
    legend["A27"] = "Source structurée : scripts/generate_risques_xlsx.py"
    legend["A28"] = "Référence cadrage : docs/01-note-de-cadrage.md"

    for col_idx, w in enumerate([20, 22, 60], start=1):
        legend.column_dimensions[get_column_letter(col_idx)].width = w

    wb.save(output_path)
    print(f"Analyse des risques générée : {output_path}")
    print(f"Total risques : {len(RISKS)}")
    print(f"Critique : {sum(1 for r in RISKS if r.niveau == 'Critique')}")
    print(f"Élevé   : {sum(1 for r in RISKS if r.niveau == 'Élevé')}")
    print(f"Moyen   : {sum(1 for r in RISKS if r.niveau == 'Moyen')}")
    print(f"Faible  : {sum(1 for r in RISKS if r.niveau == 'Faible')}")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    output = here.parent / "livrables" / "analyse-risques.xlsx"
    build_workbook(output)
