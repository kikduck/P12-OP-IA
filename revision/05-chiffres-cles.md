# Fiche 05 — Chiffres clés (à connaître par cœur)

> 5 minutes par jour. Se tester en cachant la colonne de droite.

## Périmètre & backlog

| Question | Réponse |
|---|---|
| Durée du POC | **~3 mois** (S0 + 6 sprints de 2 semaines) |
| Use cases | **8** (5 MUST + 2 Should + 1 Could) |
| User stories | **16** |
| Points au total | **136** |
| Répartition MoSCoW | **11 Must / 4 Should / 1 Could** |
| Poids d'UC3 (cœur IA) | **5 stories, 62 points** |
| Story la plus lourde | **US-08 essayage 2D : 20 points** (sprint S4) |
| Échelle Fibonacci utilisée | 1, 3, 5, 8, 13, 20 |

## Budget (C3)

| Question | Réponse |
|---|---|
| Build MUST | **~49 k€** (exactement 48 770 €) |
| — dont RH | 47 250 € |
| — dont Azure (3 mois) | ~1 520 € |
| UC3 seul | **24 k€** (DS 18 j, sous-traitant 12 j, dev 12 j, UX 4 j) |
| Transverse (PO, archi, tests) | 9 150 € |
| Options UC6-8 | **~10,3 k€** (feedback 1,8 + tunnel 5,4 + back-office 2,7 + Azure 0,4) |
| Build complet | ~60 k€ (59 070 €) |
| Maintenance | **+20 %/an ≈ 10 k€** (MUST) |
| Coût total an 1 (MUST) | **~59 k€** (58 524 €) |

## TJM (€ HT/jour)

| Profil | TJM |
|---|---|
| Chef de projet / PO | **600** |
| Data Scientist junior | **400** |
| Sous-traitant DS senior (IA) | **800** |
| Développeur (back + mobile) | **450** |
| UX/UI Designer | **450** |
| DPO (ponctuel, mutualisé) | **600** |

## Rentabilité

| Question | Réponse |
|---|---|
| Hypothèses | **10 000 MAU · conversion 2,5 % · panier 70 € · marge 40 %** |
| Commandes/mois | 250 |
| CA additionnel/mois | 17 500 € |
| Marge/mois | **7 000 €** |
| Seuil de rentabilité | **~8,4 mois** (59 k€ ÷ 7 k€) |
| Sensibilité | 2,0 % → ~10,5 mois · 3,0 % → ~7,0 mois |
| Projection 3 ans (conversion) | An 1 : 2 % · An 2 : 2,5 % · An 3 : 3 % |
| An 3 cumulé | Coûts **~78 k€** vs marge **~252 k€** |

## Risques (C1)

| Question | Réponse |
|---|---|
| Nombre de risques | **10** (resserrés depuis 36) |
| Répartition | **4 élevés / 6 moyens / 0 faible-critique** |
| Cotation | Impact (0-3) × Probabilité (0-3) ; 6 = élevé, 9 = critique |
| Les 4 élevés (tous criticité 6) | **R1** équipe mobile partagée · **R2** DS junior/sous-traitant · **R3** fuite photos · **R8** concurrent |
| Risques données perso | **R3, R9, R10** |
| Notification fuite | CNIL sous **72 h** |

## RGPD (C4)

| Question | Réponse |
|---|---|
| Traitements | **5** (T1 comptes, T2 reco photos, T3 essayage, T4 reco préférences, T5 achat-option) |
| AIPD | **2** (T2 et T3) — art. 35 ; registre = art. 30 |
| Transferts hors UE | **0** — Azure région **France Central** |
| Durée de conservation par défaut | **90 jours** (paramétrable) + purge auto en inactivité |
| Bases légales | Consentement (T2-T4) · Contrat (T1, T5) |
| AI Act | Classification **« risque limité »** → transparence + model cards |

## Planning (C5)

| Question | Réponse |
|---|---|
| Structure | **S0 setup + 6 sprints de 2 semaines** |
| Vélocité cible | **~22 points/sprint** |
| Sprint critique | **S4 — essayage virtuel (28 pts)** |
| Points par sprint | S1: 21 · S2: 21 · S3: 21 · **S4: 28** · S5: 21 · S6: 24 |
| Jalons | **5** : J0 cadrage/go POC → J1 archi → J2 cœur IA (fin S4) → J3 RGPD (fin S5) → J4 démo/go-no-go |
| Cérémonies | Planning · Daily 15 min · Review · Rétro · COPIL mensuel |

## Objectifs qualité (SMART)

| Question | Réponse |
|---|---|
| Qualité reco | **precision@5 ≥ 0,60** |
| Essayage jugé convaincant | par **≥ 70 %** d'un panel de testeuses |
| Latence reco / essayage | < 1,5 s / < 4 s |

## Moyen mnémotechnique « la ligne du POC »

> **8** UC → **16** US → **136** pts → **6** sprints → **~49 k€** MUST → **+20 %** maint. → **~8,4 mois** de point mort → **5** traitements → **2** AIPD → **10** risques.
