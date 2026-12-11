# Annexe D — Corpus, graphes et résultats : index et tables

Cette annexe rassemble les données quantitatives du projet. Elle est construite par **extraction
directe des artefacts**, non par recopie des journaux. Les écarts entre les deux sont signalés.

---

## D.1 Les corpus

### D.1.1 Corpus de falsification (§334, état final)

| Fichier | Contenu | Nombre |
|---|---|---|
| `nipada/corpus/signed_corpus_v271_merged.json` | textes de tradition | 149 |
| `nipada/corpus/signed_corpus_v272_references.json` | références scientifiques | 17 |
| `nipada/corpus/signed_corpus_v312_platon.json` | Platon (traduction Jowett) | 18 |
| `nipada/corpus/signed_corpus_v313_aristotle.json` | Aristote (MIT) | 14 |
| **Total signé** | | **198** |
| **Actifs dans §334** | | **114** (104 tradition + 10 références) |
| Retirés | | **84** (42 %) |

### D.1.2 Composition exacte des sections de §334

| Section | Contenu | n paires | R² |
|---|---|---|---|
| §334a | intra-tradition (104 textes) | 459 | 0,886587 |
| §334b | références × tradition (10 × 104) | 180 | 0,901374 |
| §334c | intra-références (10 textes) | 16 | 0,323987 |
| **TOTAL** | 114 textes | **655** | **0,909139** |

**Ces valeurs sont confirmées par lecture directe de
`nipada/falsification/nipada_v334_revalidation_v35.json`.**

### D.1.3 Corpus catalogué (densification du 27-30 avril)

| Élément | Valeur |
|---|---|
| Cibles planifiées | 1 670 œuvres (8 macro-cultures × 7 époques = 41 cellules) |
| Catalogues créés | **24** |
| Œuvres cataloguées | **1 680** (24 × 70) |
| Doublons croisés | 0 |

### D.1.4 Ré-acquisition des textes bruts (septembre 2026)

| Étape | Couverture |
|---|---|
| Première tentative | 59/107 |
| Après reprise | 81/107 |
| Après sources locales | 92/107 |
| Après caches HTML de références | 100/107 |
| État final | **102/107** |
| Manquants | 5 : `aristote_de_anima`, `an7_64`, `atharvaveda`, `brahma_sutra`, `plato_republic_fr` |

---

## D.2 La courbe des R², reconstruite depuis les artefacts

### D.2.0 Avertissement de méthode

Cette table a été produite en ouvrant les **65 fichiers `*revalidation*.json`** du répertoire
`research/nipada/falsification/` et en extrayant, pour chacun, la mesure de R² la plus proche d'un
« total ». Cette extraction a rencontré **trois difficultés structurelles**, qu'il faut connaître
pour lire les tables qui suivent :

**1. La dénomination des champs n'est pas normalisée.** Selon la période, la même quantité
s'appelle `r2_334_total`, `r2_merged`, `r2_266`, `total`, ou `r2`. Un script d'extraction doit
choisir ; ce choix peut être contesté, et il est documenté ici.

**2. Certains fichiers ne contiennent aucun R² total mais seulement des deltas.** Les fichiers
`nipada_v316_revalidation_v23.json` (0,010896), `nipada_v317_revalidation_v23.json` (−0,178831) et
`nipada_v318_revalidation_v23.json` (0,003757) portent en tête une valeur qui est un **Δ**, non un
R² absolu. Le journal du 22 mai présente ces nombres dans un tableau de résultats sans le préciser.
Une lecture rapide du journal conduit donc à attribuer à §318 un R² de 0,0038 au lieu de 0,4539.

**3. Deux fichiers de la famille §231 portent des valeurs hors de la distribution de leur
famille.** Vingt-quatre fichiers de la famille donnent des R² entre 0,024 et 0,190 — sauf deux
qui sont portés par des **sous-corpus de très petite taille** :

| Fichier | R² affiché | Nature réelle |
|---|---|---|
| `nipada_v231_revalidation_v226.json` | 0,7092 | sous-corpus restreint |
| `nipada_v231_revalidation_v237-fusion.json` | **0,8309** | **6 textes, 10 paires finies** |

La lecture directe du second fichier établit que le R² de 0,8309 porte sur **6 textes et
10 paires**, tandis que le corpus fusionné de 81 textes donne **0,1701** (Δ = +0,0225 par rapport
à la référence de 0,1476). C'est cette dernière valeur que le journal commente. **Le 0,8309 est un
artefact de petit échantillon**, non un résultat ; il figure néanmoins dans les artefacts et sera
donc cité par quiconque les ouvre sans lire la structure du fichier.

### D.2.1 Mesures par section

| § | Date | Fichier d'artefact | R² total | Δ | Graphe | Verdict |
|---|---|---|---:|---:|---|---|
| §231 | 2026-05-02 | `nipada_v231_revalidation_v225b.json` | 0,0474 | −0,1002 | graph v13 | — |
| §231 | 2026-05-02 | `nipada_v231_revalidation_v225c_curated.json` | 0,0761 | −0,0715 | graph v13 | — |
| §231 | 2026-05-03 | `nipada_v231_revalidation_v225d.json` | 0,0718 | −0,0758 | graph v13 | — |
| §231 | 2026-05-03 | `nipada_v231_revalidation_v225e.json` | 0,1107 | −0,0369 | graph v13 | — |
| §231 | 2026-05-03 | `nipada_v231_revalidation_v226.json` | 0,0589 | −0,0887 | graph v13 | — |
| §231 | 2026-05-04 | `…v233-presocratics-curated.json` | 0,1586 | +0,0110 | graph v13 | — |
| §231 | 2026-05-05 | `…v234-plato-aristotle.json` | 0,0994 | −0,0482 | graph v13 | — |
| §231 | 2026-05-05 | `…v234_curated.json` | 0,1114 | −0,0362 | graph v13 | — |
| §231 | 2026-05-05 | `…v235-individual-suttas.json` | 0,1242 | −0,0234 | graph v13 | — |
| §231 | 2026-05-05 | `…v235-suttacentral-collections.json` | 0,0239 | −0,1237 | graph v13 | — |
| §231 | 2026-05-05 | `…v236-chinese-classics.json` | 0,1594 | +0,0118 | graph v13 | — |
| §231 | 2026-05-05 | `…v237-fusion.json` | 0,1701 | +0,0225 | graph v13 | — |
| §231 | 2026-05-05 | `…v238-analects.json` | 0,1417 | −0,0059 | graph v13 | — |
| §231 | 2026-05-05 | `…v238b-v237-analects.json` | 0,1629 | +0,0153 | graph v13 | — |
| §231 | 2026-05-05 | `…v239-koran.json` | 0,1569 | +0,0093 | graph v13 | — |
| §231 | 2026-05-05 | `…v239b-v237-koran.json` | 0,1784 | +0,0308 | graph v13 | — |
| §231 | 2026-05-05 | `…v240-lucretius.json` | 0,1573 | +0,0097 | graph v13 | — |
| §231 | 2026-05-05 | `…v240b-v239b-lucretius.json` | 0,1865 | +0,0389 | graph v13 | — |
| §231 | 2026-05-05 | `…v241-laozi.json` | 0,1453 | −0,0023 | graph v13 | — |
| §231 | 2026-05-05 | `…v242-spinoza.json` | 0,1524 | +0,0048 | graph v13 | — |
| §231 | 2026-05-05 | `…v242b-v240b-spinoza.json` | 0,1890 | +0,0414 | graph v13 | — |
| §231 | 2026-05-06 | `…v225.json` | 0,0688 | −0,0788 | graph v13 | — |
| §264 | 2026-05-06 | `nipada_v264_revalidation.json` | 0,5980 | — | v16p | — |
| §265 | 2026-05-06 | `nipada_v265_revalidation.json` | 0,5814 | −0,0166 | v17p | — |
| §266 | 2026-05-07 | `nipada_v266_revalidation.json` | 0,6248 | +0,0268 | v18p | — |
| §268 | 2026-05-07 | `nipada_v268_revalidation_v18p.json` | 0,4615 | −0,1633 | v18p | — |
| §268b | — | `nipada_v268b_revalidation_v18p.json` | 0,2623 | −0,3625 | v18p | — |
| §268c | — | `nipada_v268c_revalidation_v18p.json` | 0,6261 | +0,0013 | v18p | — |
| §270 | 2026-05-07 | `nipada_v270_revalidation_v18p.json` | — | −0,0395 | v18p | — |
| §271 | 2026-05-07 | `nipada_v271_revalidation_v19.json` | 0,4751 *(?)* | −0,0001 | v18p→v19 | *voir note* |
| §272 | 2026-05-21 | `nipada_v272_revalidation_v20.json` | 0,3970 | −0,1295 | graph v20 | — |
| §272 | 2026-05-22 | `nipada_v297b_revalidation_v21.json` | 0,4083 | −0,1083 | graph v21 | — |
| §273 | 2026-05-21 | `nipada_v273_revalidation_v20.json` | 0,2325 | −0,0270 | graph v20 | — |
| §276 | 2026-05-21 | `nipada_v276_revalidation_v21.json` | 0,2129 | −0,2510 | v21 | — |
| §306 | 2026-05-22 | `nipada_v306_revalidation_v22.json` | 0,3228 | −0,1437 | v22 | — |
| §308 | 2026-05-22 | `nipada_v308_revalidation_v23.json` | 0,4055 | −0,0090 | v23 | — |
| §308 | 2026-05-22 | `nipada_v311_revalidation_v24.json` | 0,3879 | −0,0248 | v24 | — |
| §308 | 2026-05-22 | `nipada_v312_revalidation_v23.json` | 0,4329 | +0,0044 | v24 | — |
| §313 | 2026-05-22 | `nipada_v313_revalidation_v23.json` | 0,4292 | −0,0102 | v23 | — |
| §314 | 2026-05-22 | `nipada_v314_revalidation_v23.json` | 0,4292 | +0,0077 | v23 | — |
| §315 | 2026-05-22 | `nipada_v315_revalidation_v23.json` | 0,3096 | −0,1410 | v23 | **REJETÉ** |
| §316 | 2026-05-22 | `nipada_v316_revalidation_v23.json` | 0,4394 | +0,0109 | v23 | — |
| §317 | 2026-05-22 | `nipada_v317_revalidation_v23.json` | 0,3063 | −0,1788 | v23 | — |
| §318 | 2026-05-22 | `nipada_v318_revalidation_v23.json` | 0,4539 | +0,0038 | v23 | — |
| §323 | 2026-05-24 | `nipada_v323_revalidation_v24.json` | **0,4706** | +0,0167 | graph v24 | **ACCEPTÉ** |
| §324 | 2026-05-22 | `nipada_v324_revalidation_v25.json` | 0,5257 | +0,0551 | graph v25 | **ACCEPTÉ** |
| §325 | 2026-05-23 | `nipada_v325_revalidation_v26.json` | 0,5401 | +0,0145 | graph v26 | **ACCEPTÉ** |
| §326 | 2026-05-23 | `nipada_v326_revalidation_v27.json` | 0,5518 | +0,0116 | graph v27 | **ACCEPTÉ** |
| §327 | 2026-05-25 | `nipada_v327_revalidation_v28.json` | 0,5635 | +0,0118 | v28 | ACCEPTÉ |
| §328 | 2026-05-25 | `nipada_v328_revalidation_v29.json` | 0,5952 | +0,0317 | v29 | ACCEPTÉ |
| §329 | — | `nipada_v329_revalidation_v30.json` | 0,6067 | +0,0115 | v30 | ACCEPTÉ |
| §330 | — | `nipada_v330_revalidation_v31.json` | **0,7116** | **+0,1049** | v31 | ACCEPTÉ |
| §330 | 2026-05-23 | `nipada_v330_revalidation_v30.json` | 0,6067 | 0 | v30 | (contrôle) |
| §331 | — | `nipada_v331_revalidation_v32.json` | 0,7710 | +0,0595 | graph v32 | ACCEPTÉ |
| §332 | — | `nipada_v332_revalidation_v33.json` | 0,8078 | +0,0367 | graph v33 | ACCEPTÉ |
| §333 | — | `nipada_v333_revalidation_v34.json` | 0,8983 | +0,0905 | v34 | ACCEPTÉ |
| **§334** | — | `nipada_v334_revalidation_v35.json` | **0,909139** | +0,0109 | **v35** | **ACCEPTÉ** |
| §349 | 2026-05-24 | `nipada_v349_revalidation_v35.json` | **0,907849** | −0,0013 | v35 | CONFIRMÉ (stable) |

**Note sur §271.** Le fichier déclare une valeur de 0,475115 dans un champ racine, mais elle
correspond exactement au R² du §272 (fichier `nipada_v272_revalidation_v20.json`), et la valeur
`r2_total` du même fichier est **−0,111497**. La valeur de 0,4751 est donc très probablement une
**référence de comparaison**, non le résultat. Cette ambiguïté n'est pas levée par le fichier, et
elle est signalée comme telle. `(?)`

### D.2.2 Fichiers sans section déclarée

| Date | Fichier d'artefact | R² total | Δ | Note |
|---|---|---:|---:|---|
| — | `nipada_v170_revalidation.json` | 0,0605 | — | — |
| — | `nipada_v172_revalidation.json` | 0,0995 | — | — |
| — | `nipada_v176_revalidation.json` | 0,0645 | — | — |
| 2026-04-27 | `nipada_v186_revalidation.json` | 0,0302 | — | — |
| 2026-04-27 | `nipada_v190_revalidation_v9.json` | 0,0984 | — | — |
| — | `nipada_v209_revalidation_v_opt_v2.json` | **0,000274** | — | V_OPT v2 : R² ≈ 0,0003, p = 0,6645 |
| — | `nipada_v263_revalidation.json` | 0,6137 | −0,0581 | — |

### D.2.3 La courbe des graphes

| Version | Nœuds | Arêtes | R² associé | Section |
|---|---:|---:|---:|---|
| v9 | — | 180 | 0,0984 | §190 |
| v12 | 1 764 | **26 112** | — | §210a (inférence d'arêtes) |
| v13 | — | — | 0,1476 | §231 |
| v18p | 1 781 | 22 956 | 0,6248 | §266 |
| v19 | 1 781 | 22 971 (+15) | 0,4751 *(?)* | §271 |
| v23 | — | 23 292 | 0,4055 | §308 |
| **v24** | **1 830** | **23 291** | 0,4706 | **§323** |
| v25-v30 | — | — | 0,5257 → 0,6067 | §324-§329 |
| v31 | 1 828 | 23 230 | 0,7116 | §330 |
| v34 | **1 755** | **20 096** | 0,8983 | §333 |
| **v35** | **1 753** | **19 967** | **0,909139** | **§334** |

**Vérification indépendante** : le fichier `nipada_v334_graph_v35.json` contient bien 1 753 nœuds
et 19 967 arêtes (comptage direct des entrées). Le fichier de revalidation de la même section
enregistre **19 951** arêtes — écart de 16 non expliqué. `(?)`

---

## D.3 Réglages et hyperparamètres

### D.3.1 Les poids `V_OPT` successifs

| Version | direct | translation | indirect | other | R² obtenu | Statut |
|---|---:|---:|---:|---:|---:|---|
| v1 | 0,45 | 0,15 | 0,01 | — | 0,0984 | référence |
| **v2** | 0,80 | 0,50 | 0,0001 | — | 0,1354 | accepté puis **effondré** (0,0003) |
| **v3** | 0,45 | 0,05 | 0,05 | — | 0,0343 / 0,0797 | accepté |
| **v4** | 0,1 | 0,1 | 1,0 | — | 0,0482 | accepté (« +113 % ») |
| **v5** | 0,05 | 0,05 | 1,0 | — | 0,1476 | accepté |
| **v6** | **0,01** | **0,01** | **1,0** | **1,8** | — | **version définitive** |

**Le renversement est total** : le rapport `direct`/`indirect` passe de 45 (en v1) à **0,01**
(en v6), soit un rapport de 1 à 100 en faveur de l'indirect.

### D.3.2 Autres constantes

| Constante | Valeur | Portée |
|---|---|---|
| α (exposant de la loi) | **0,67** | §318, plateau 0,65-0,70 |
| Métrique de `d_lex` | L2 (conservée après rejet de Hellinger) | décision du 8 septembre |
| Seuil d'acceptation d'une modification | Δ R² > **+0,01** | sprint ISO/ADD |
| Seuil de stabilité §349 | |Δ| < 0,002 | 0,00129 constaté |
| Graine du hold-out v1 | 20260908 | 23/114 textes = 20,2 % |
| Graine du hold-out v2 | 20260909 | 9/45 nœuds couverts |

---

## D.4 Vocabulaires successifs des atomes

| Version | Atomes | ω (produit des premiers) | Période |
|---|---|---|---|
| pré-V6 | 4-5 ({2,3,5,7} puis + SUJET 11) | 210 → 2 310 | §79-§86 |
| **V6** | + TEMPS(13) | **30 030** | §87-§100 |
| **V7** | + MODALITÉ(17) | **510 510** | §102-§119 |
| **V8_math / V14** | + 7 atomes mathématiques (19 → 43) | **13 082 547 408 856 533 030** | §120 et suivants |
| V15-τ (proposé) | + TRANSMISSION(47) | 614 879 728 216 257 052 410 | proposition |

**Les quatorze atomes de V14 et leurs codes :**

| Atome | Code | Atome | Code |
|---|---:|---|---:|
| ÊTRE | 2 | ESPACE | 23 |
| DIFFÉRENCE | 3 | OPÉRATION | 29 |
| RAPPORT | 5 | FONCTION | 31 |
| ORIENTATION | 7 | STRUCTURE | 37 |
| SUJET | 11 | SYMÉTRIE | 41 |
| TEMPS | 13 | ÉQUATION | 43 |
| MODALITÉ | 17 | — | — |
| NOMBRE | 19 | — | — |

---

## D.5 Scores non corrélationnels

### D.5.1 Discrimination des actes de langage

| Étape | Exactitude | Protocole |
|---|---:|---|
| §86 | 33,5 % | 245 phrases, prototypes synthétisés |
| §96 | 53,2 % | 630 phrases, prototypes synthétisés |
| **§97** | **97,6 %** | prototypes calculés sur corpus, logreg 395-dim, CV k=5 |
| §98 [A] | 96,7 % | CV 910 phrases, 11 langues |
| §98 [B] | **76,4 %** | **hold-out pur, familles de langues jamais vues** |
| §98 [B], `définition` | **0 %** | copule indo-européenne |
| §119 | **96,58 % ± 0,84** | borne empirique, pas 99 % |
| §116, few-shot k=2 | 89,21 % | +12,81 pp |
| §116, few-shot k=5 | 92,89 % | +16,49 pp |

### D.5.2 Restitution

| Mesure | Valeur | Requalification |
|---|---|---|
| DTP 48/48, WER = 0 % | 1,0 (`dtp_identity_rate`) | **contrôle de compilation** |
| R1-EN | 339 extraits, 0 % WER | estimation, non benchmark officiel |
| R2 — technique | 18/18, 0 % WER | 3 domaines validés |
| R2 — fiction EN | 24/24 | idem |
| R2 — fiction FR | 18/18 | idem |
| Fidélité §723-§728 | 0,977 | plafond |
| Percée texte continu §765 | 5 955/6 000 = 99 % | chemin continu |
| Décodeur génératif | cosinus V14 0,67-0,80 | **sans copie** — critère G4 |

### D.5.3 Ambiguïté intentionnelle (§343, §347, §348)

| Tradition | n | Ratio d'ambiguïté |
|---|---:|---:|
| BUDDHIST_AXIAL | 1 | **0,969** |
| GRECO_STOIC | 1 | 0,963 |
| CHINESE_AXIAL | 2 | 0,960 |
| GRECO_PLATONIC | 18 | 0,938 |
| ISLAMIC_AXIAL | 1 | 0,926 |
| ENLIGHTENMENT_EMPIRICIST | 2 | 0,913 |
| NIETZSCHE | 3 | 0,874 |
| RATIONALIST | 2 | 0,822 |
| GRECO_AXIAL (Aristote) | 7 | **0,665** |
| GRECO_PRESOCRATIC | 1 | **0,269** |

---

## D.6 La mesure décisive : signature historique contre signature moderne

| Signature | R² | Contexte |
|---|---:|---|
| **stockée** (outillage v2xx-v3xx) | **0,898** | 234 paires §334 identiques |
| **moderne** (pipeline de septembre 2026) | **0,089** | mêmes 234 paires |

Et la tentative de re-fondation :

| Représentation moderne | R² in-sample | R² hors échantillon |
|---|---:|---:|
| 14-dim L2, voie dégradée ('en') | 0,078 – 0,186 | — |
| 14-dim Hellinger, voie complète ('eng') | 0,226 | — |
| 56-dim (supersenses POS-aware) | 0,319 | **0,030** (hold-out v1) |
| analytique (WordNet → supersense → E-V14 → V14) | 0,441 – 0,445 | **0,068** (hold-out v2) |

**Verdict : aucune représentation moderne ne se généralise au niveau texte.**

---

## D.7 Noyau formel : inventaire des modules

| Module | Taille | Rôle |
|---|---:|---|
| `cic.py` | 64 778 o | noyau de vérification (syntaxe, substitutions, conversions, typage) |
| `cic_named.py` | 27 791 o | vérificateur à variables nommées (validation croisée) |
| `theoremes.py` | 96 601 o | bibliothèque de théorèmes |
| `entiers.py` | 78 070 o | entiers ℤ (setoïde ℕ×ℕ) |
| `rationnels.py` | 73 471 o | rationnels ℚ (corps) |
| `reels.py` | 43 925 o | réels ℝ (coupures de Dedekind) |
| `reflexion_sound.py` | 31 618 o | tactique réflexive, lemmes de sonorité |
| `tactique.py` | 19 341 o | tactiques de preuve |
| `logic_core.py` | 16 170 o | surface : unification, SLD, tri-état |
| `exploit_grammar.py` | 16 908 o | grammaire logique bidirectionnelle FR/EN |
| `core.py` | 15 957 o | noyau unifié |
| `certitudes.py` | 13 480 o | registre des certitudes |
| `reflexion.py` | 11 777 o | type `Expr`, évaluation, réification |
| `demonstrations.py` | 11 364 o | 27 certitudes / 13 domaines |
| `golden_corpus.py` | 9 676 o | corpus d'or (45 entrées) |
| `structures.py` | 7 142 o | structures algébriques |
| `extraction.py` | 5 415 o | extraction du contenu calculatoire |
| `elaboration.py` | 15 520 o | élaboration noms → de Bruijn (non fiable) |
| `verification.py` | 7 001 o | vérificateur Horn |
| `hypotheses.py` | 2 797 o | registre d'hypothèses NIPADA |
| `sorts.py` | 2 292 o | signatures de prédicats, typage many-sorted |
| `trinary_link.py` | 1 265 o | pont Ł3 |
| `sat_bridge.py` | 2 544 o | pont TrinarySAT |
| `parallele.py` | 1 826 o | file de travail parallèle |
| `exploitation.py` | 2 143 o | exploitation (analyse de corpus) |
| `container_language.py` | — | profilage des langages conteneurs |
| **Total** | **≈ 13 474 lignes** | **27 modules** |

**Mesure de vérification indépendante** (13 septembre 2026) :
`PYTHONPATH=src python -m pytest tests/` → **1 047 tests passent, 14 ignorés, 0 échec**
(25 min 9 s ; 1 061 tests collectés).

---

## D.8 Repères de volume

| Indicateur | Valeur |
|---|---:|
| Journaux de bord (4 gisements) | ≈ 165 fichiers, ≈ 130 000 lignes |
| Artefacts de falsification | 345 fichiers JSON |
| Commits — dépôt hub | 641 |
| Commits — dépôt `research` | 1 362 |
| Modules Python — `research/src/nipada` | 203 |
| Documents de doctrine | ≈ 25 |
| Notes de passation `REPRISE_*` | 9 |
| Rapports de session | 35 |
