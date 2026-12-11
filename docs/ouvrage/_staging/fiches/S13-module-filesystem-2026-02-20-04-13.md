# FICHE — Versant lexicographique PanLang / dhātu du module *filesystem* (2026-02-20 → 2026-04-13)

> **Note de format** : le gabarit du README impose simultanément ~45 champs chiffrés et une citation
> `fichier:ligne` pour chaque chiffre, théorie et revirement. Sur 44 fichiers et 34 versions, cela
> produit mécaniquement ~10 000 mots. Aucun chiffre exact, aucune citation et aucune section du
> gabarit n'ont été sacrifiés : la fiche dépasse donc la fourchette indicative de 2 000-4 500 mots.
> Cette tension est signalée au commanditaire plutôt que résolue par troncature.
>
> **Note de citation** : toute référence `clé:LLL` désigne la **ligne LLL** du fichier
> `modules/core/filesystem/Copilotage/journal/2026-<date>-hauru-<clé>.md`, sauf pour les
> journaux du 03-06 (`pr82`, `pr89`, `pr92`, `puml`, `pumlm`, `home`) qui sont
> `2026-03-06-github-copilot-<clé>.md`, et `cq` = `2026-04-13-hauru-workflow-codeql-dispatch-validation.md`.
> Les clés apparaissent en §0 et sont rappelées par date entre parenthèses dans le corps.
> `INDEX:NN` = `INDEX.md` ligne NN. Un `(?)` signale une valeur ambiguë dans la source ; un renvoi
> hors périmètre est marqué `[HP]`.

---

## 0. Identité de session

| Item | Valeur |
|---|---|
| Dépôt | Module **filesystem** (Panini-FS) — **pas** le dépôt *hub* `docs/journal-de-bord/` |
| Périmètre dépouillé | **44 fichiers = 4 010 lignes** : 02-20 (10 fichiers), 02-21 (13), 02-22 (5), 02-23 (2), 03-02 (2), 03-06 (6), 04-13 (1), + `INDEX.md` (102 l.) |
| Distribution | 34 fichiers sur 2026-02-20→02-29 (3 169 l.) ; 8 sur 2026-03 (617 l.) ; 1 sur 04-13 (122 l.) |
| Trous | **Aucun journal** du 02-24→02-28, 03-01, 03-03→03-05, 03-07→04-12 (saut de **38 jours** entre 03-06 et 04-13). 34 jours couverts sur 53. |
| Clés de citation | **02-20** (10 f.) : `v431` nl+pt, `v44` hi+sa, `v45` Wikipedia, `v46` fidélité E2, `v47v` vocab+DB, `v47p` préambules, `v472` trigrammes, `v473` perte d'info, `v474` schema v1.2, `v48` couverture 77 %. **02-21** (13 f.) : `normes`, `roadmap`, `norm` = text-normalizer, `v481a` voikko, `v481b` stemmer R7, `v482`…`v4811`, `wdumps` = wikipedia-dumps. **02-22** (5 f.) : `v4812` corpus élargi, `zh` mur du mandarin, `diachro` règles diachroniques, `jarnl` ja/ru/nl. **02-23** (2 f.) : `v4815` expansion EU (+ v4.8.17), `v4816` pré-réforme ru/nl. **03-02** (2 f.) : `web` site bilingue, `rdet` universaux. **03-06** (6 f.) : `pr89`, `pr92`, `pr82`, `puml`, `pumlm`, `home`. **04-13** (1 f.) : `cq`. |
| Date du nom vs date réelle | **Discordance structurelle.** Aucun horodatage n'existe dans ces journaux. Plusieurs fichiers sont **multi-versions** : `v4815` contient v4.8.15 **et** v4.8.17 (« même session, suite après redémarrage VSCode », v4815:119) ; `v47p` contient v4.7 et v4.7.1 (v47p:111) ; `v483` contient R1+R2. La **numérotation n'est pas l'ordre d'exécution** : v4.8.13 figure sur un fichier daté 02-22, v4.8.16 (« travail parallèle » postérieur à v4.8.15) sur un fichier 02-23. |
| Concurrence d'agents | **Explicite** : « Session en parallèle avec **2 autres chats actifs** sur le même codebase » (zh:10) ; « v4.8.15 (expansion européenne ciblée **par un autre chat**) » (v4816:3). |
| Commits cités (hashes) | **13 seulement** : `25757ba` (v45:7), `422b497` (v431:6), `a501c3e` (v473:6), `f3abc3d` (v474:6), `4045352` (v481a:6), `94075c6` + `fa1da1a` (v481b:6,10), `7df7692` (v483:10), `9a75d77` (v484:10), `5b62db6` (v486:10), `ba45b05` (v487:6), `3b7e9e7` (v4815:8), `c1ceb76` (pr89:15,38). |
| Versions **sans** hash | ~45 versions revendiquées (v4.3.1 → v4.8.17) majoritairement marquées « (ce commit) » ou « (à venir) » (ex. v46:6 : « Commit : (à venir) »). **Ancrage git très faible.** |
| Agents / machines | `GitHub Copilot` (Claude **Opus 4.6**) sauf : `Claude Opus 4` (v431, /v48), `claude-sonnet(-4-5)` sur **tous** les journaux 03-06. Décideur humain **`stephanedenis`** (pr89:26 ; pumlm:17). Machine `hauru` (Xeon E5-2650 v2, 8c/16t @ 2.00 GHz, 62 Go, openSUSE Tumbleweed) et hôte `github-copilot`. |
| Volumétrie traversée | 11 textes (v47v:12) → 51 textes / 10 langues (v45:13) → **62 fichiers / 12 langues / 5,9 M mots** (jarnl:102) ; **14 langues** déclarées (normes:44) ; Wikipedia 973 articles / 2 217 650 mots (v45:91) ; dumps **63,62 Go** compressé (wdumps:72). |

---

## 1. Fil chronologique dense

### 1.A — 2026-02-20 : 10 → 14 langues, puis bascule vers la couverture lexicale

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| v4.3.1 nl+pt | Réparer nl (1 atome) et pt (3 atomes) | Fichier **séparé** `supplementary_keywords.py` ≠ `exotic_keywords.py` (CJK/cyrillique) | nl **593** kw, pt **594** ; **34/34 atomes sur 10 langues = 100 %** ; pg18066 34 atomes / 65 250 mots / 38,0 s ; pg29668 32 ; pg17525 21. Cosinus NL↔DE **0.817**, NL↔EN 0.824, PT↔ES 0.707 | COMPLET (préc. `422b497`) | v431:96-112 |
| v4.4 hi+sa | « Et Panini qui est indien, l'a-t-on oublié ? » | Sanskrit en **double encodage** Devanagari **+ ITRANS** ; pas de tokeniseur spécial (Devanagari = espaces, pas de casse) ; inclure les **dhātu** (10 gaṇa) | hi **538** kw (**0 texte**), sa **885** kw (**1 texte** pg9000) ; **30/34** atomes (31/34 par substring), 375 détections, 56 WSD, 1,8 s ; **14 langues, 5 écritures** | ACCEPTÉ (corpus quasi nul) | v44:88 |
| v4.5 Wikipedia | Obtenir des **articles parallèles** via Wikidata | 30 QID curatés + 50 aléatoires/langue ; API `action=parse` ; remplace `wikipedia_corpus_loader.py` (« dhatu **simulé** », « inutilisable ») | **973 articles / 2 217 650 mots / 14 langues** ; **34/34, universalité 100 %** ; cosinus moy **0.8016** (min 0.5095 de-hi ; max **0.9417 ja-zh**) ; résolution **408/420 = 97 %** ; 57,9 min | COMPLET (parent `25757ba`) | v45:32-98 |
| v4.5 Gutenberg vs Wikipedia | — | — | Gutenberg 10 langues / 51 textes / ~3 M mots / cosinus **0.7476** → Wikipedia **0.8016 (+7,2 %)** : l'encyclopédique homogénéise | ACCEPTÉ | v45:118 |
| v4.6 fidélité E2 | « Que manque-t-il pour restituer à l'identique ? » | 7 métriques par couche + score composite `reconstruction_readiness` ; round-trip 3 modes (`full`/`atoms`/`semantic`) | 8 langues : moy **0.615** ; EN 0.792, DE 0.781, ES 0.742, FR 0.741, HI 0.555, RU 0.482, ZH 0.434, JA 0.397 ; **L2 Atoms = goulot (38,7 %)** ; L1/L3/L6 = **100 %** partout ; **discourse CJK = 0 %** ; EU ≈0.76 vs non-Latin ≈0.47 | NEUTRE (diagnostic) ; round-trip FR **F1 51,3 %**, EN **60,6 %** @ **précision 100 %** → « résultat publiable » (v46:167) | v46:68-102 |
| v4.7 vocab | Baseline fiable | `vocabulary_audit.py` avec `LANG_MAP` forcé (la détection auto échouait sur **4/11** : eo, it, fr, sa → « en ») | baseline **44,7 %**, **36 410** non couverts uniques, 313 548 mots, 8 langues → après `vocabulary_expansion_v47.py` : **71,0 % (+26,3 pp)** ; DE 92,1, EN 85,8, FR 71,8, IT 71,3, EO 68,0, ES 60,6, FI 55,4, SA 31,1 % | ACCEPTÉ | v47v:40,110 |
| v4.7 DB | Rendre les analyses persistantes | `panini-interpretations-db/` (Dolt), **7 tables** (`corpora`, `works`, `structural_units` auto-référencée, `atom_profiles`, `concepts`, `rich_layers`, `fidelity_metrics`) | 11 ouvrages, **7 712** unités, **7 588** paragraphes, **118 670** alignements, **31 625** concepts ; couverture DB 67,9 %, readiness DB 77,5 % ; ingestion **15,3 min** (« batch 12× plus rapide ») | COMPLET | v47v:59-93 |
| v4.7 préambules | Kafka DE a un header **EN** intégral | `gutenberg_preamble_normalizer.py` (~1 160 l.) : **9 types de zones**, fingerprints 9 langues, citations par **4 méthodes en cascade** | pg55456 FR header EN **0.750**, body 88,5 %, 41 illustrations ; pg11 EN body **99,9 %** ; pg2229 DE footer EN **1.000**. **v4.7.1** : faux positifs EN 12→**4** (−67 %), FR 32→**3** (−91 %), DE 21→**1** (−95 %) | COMPLET | v47p:36-53,133-138 |
| v4.7.2 | Étendre les trigrammes aux non-latins | 36 trigrams russes (normalisation `ё→е`), 32 hiragana, **32 bigrammes** CJK (`LANGUAGE_NGRAM_CONFIG`, `"zh": 2`), 4 regex d'extraction, détection en 3 phases | **26/26** tests ; RU pg14741 header 0.90 / footer 1.00 ; re-synthèse Alice EN : TXT 26 508 / HTML 53 773 / EPUB 28 742 mots (**CV=0.34**) | COMPLET | v472:20-95 |
| v4.7.3 perte d'info | **Renversement** : ne pas gonfler le TXT vers le HTML, mais mesurer la **perte** du riche vers le pauvre | Insight utilisateur : « panini doit viser le **bit perfect** » ; `FORMAT_RICHNESS = {html:100, epub:80, docx:70, md:50, txt:10}` ; `InformationLayer` **15 dimensions** | Alice EN : EPUB perte **8,3 %** / TXT **66,7 %** ; text_fidelity 89,5 % (EN), 99,3 % (Germinal FR), 99,8 % (Anna Karenina RU) ; `strong_spans`, `links`, `tables` = **100 % perdus** | ACCEPTÉ (parent `a501c3e`) | v473:14-73 |
| v4.7.4 | Propager la perte dans l'export | Schema **v1.2** : `information_layers` + `format_consistency` ; `ILLUSTRATION_PATTERN` **8 variantes** (Illustration, Illustrazione, Ilustrajxo, Abbildung, Ilustración, Figura, Gravure, Illustratie) | **39/39** tests (49,43 s) ; pg11exporté : 30 headings, 235 emphasis, 1 image ; canonical=html | COMPLET (parent `f3abc3d`) | v474:22-72 |
| v4.8 | **Changement de paradigme** | Test des mots non couverts contre l'index global → **93,8 %** ne sont dans **AUCUNE** liste : la lacune est **réelle**, pas un bug ; 7 stratégies dans `_is_covered_enhanced()` | **67,6 % → 77,4 % (+9,8 pp)** ; weighted **77,4 %** vs avg/doc **75,3 %** ; 130 963 mots de contenu, 101 337 couverts, 29 626 non, **19 599 uniques**, alignements **133 718**, densité **102,1 %** ; ventilation par stratégie : direct 70,9 / global_kw 1,0 / apostrophe 0,4 / suffix 0,4 / hyphen 0,2 / **aucune 27,2 %** | ACCEPTÉ (« à venir ») | v48:19-32,90-117,151 |

### 1.B — 2026-02-21 : la course au seuil de 90 % (série v4.8.x)

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| Audit normatif | Conformité ISO/Unicode | `LANGUAGE_STANDARDS_ISO_UNICODE.md` (ISO 639-1/2/3/5, ISO 15924, BCP 47, CLDR 48.1, Unicode 16.0, UAX #15/#29) | **10 écarts** (3 critiques, 4 doc, 3 archi) ; **risque critique NFC** ; **3 regex incomplètes** (Latin étendu, CJK Ext A/B, Arabic Extended) ; **0,2 % des langues mais 60 % des locuteurs** (~4,8 Md) | ACCEPTÉ | normes:20-46 |
| Normalisation | Fermer le risque NFC | `text_normalizer.py` (~600 l.) : `normalize_nfc()` (chaud) vs `normalize_text()` (complet) ; NFC injecté en **4 fichiers** | **15/15** tests ; époque : de-1901 **0.89**, fr-1694 **1.00**, en-early_modern **0.53** ; fallback `pt→es`, `nl→de` **supprimé**, remplacé par `af→nl`, `gl→pt` | COMPLET | norm:18-77 |
| v4.8.1 voikko | Casser le mur du finnois | `libvoikko1` 4.3.3 + `malaga-suomi 2.5` + `voikkospell` (5 paquets) → **stratégie #9** ; cache `_COVERAGE_CACHE[(word,lang)]` + `_MERGED_KEYWORDS/STEMS` | FI **65,8 → 78,1 % (+12,3 pp)** ; global **77,4 → 81,8 % (+4,4)** ; **191/200 = 96 %** des non-couverts FI résolus ; Phase 2 **~50 s → 0,1 s** (810 paragraphes) ; FI = **21,2 %** du corpus (27 768/130 963) | ACCEPTÉ | v481a:20-53,98-99 |
| R7 + ré-ingestion | Combler les irréguliers que Snowball rate (`said`≠`say`, `befand`≠`finden`) | ~200 sw / ~200 kw / ~10 pn ; `--force` avec **cascade-delete** (enfants d'abord, FK auto-référente `parent_id`) | **80,3 → 81,8 % (+1,5)** ; ES **+9,1 pp**, FI +12,3, EO +4,7, EN +3,3 ; **SA −0,2** ; ré-ingestion **21,3 min** (vs 47) ; **143 015** atomes vs 128 612 (**+11,2 %**) ; 16 716 uniques non couverts (vs 19 599) | ACCEPTÉ (`94075c6`) | v481b:18-32,47-61 |
| v4.8.2 | « 14 mots anglais basiques testés : **TOUS** absents » | `vocabulary_expansion_v482.py` : ~3 300 kw / 23 atomes × 7 langues ; stratégie **0** (numérique auto-couvert), `_deep_check()`, stratégies 3/4 renforcées | **81,9 → 85,1 % (+3,2)** ; EN 91,9, EO 87,6, DE 85,2, ES 85,5, FR 85,5, FI 81,9, IT 81,9, **SA 43,8** ; unique 12 842 → **16 148 (+3 306)** ; 71 pytest passed | ACCEPTÉ (`7df7692`) | v482:16-75 |
| v4.8.3 | Viser FI/IT (81,9 %) | `vocabulary_expansion_v483.py` R1 (421 kw + 94 sw + 15 pn + 29 af = **557**) puis R2 (+183 kw + 22 sw + 7 pn) | **85,1 → 87,4 % (+2,3)** ; R1 86,7 (+1,6) puis R2 87,4 (+0,7) ; total R1+R2 **771** ; FR élisions **15/15**, IT 9/9, ES 8/8, FI 8/8, R2 **48/48** | ACCEPTÉ | v483:24-79 |
| v4.8.4 baseforms | **Faiblesse structurelle EN** : « le stemmer Snowball produit les bonnes racines mais ne trouvait **aucune correspondance** dans l'index pré-stemmé » | Injection massive des baseforms EN + variantes fléchies | **87,4 → 88,8 % (+1,4)** ; EN 93,3 → **94,0** ; IT +2,2, DE +2,1 ; 584 entrées ; résolution **175/175** | ACCEPTÉ (`9a75d77`) | v484:19-71 |
| v4.8.5 algorithme | **Bug critique** : `_deep_check()` ne testait pas les stop words | D1 stop words ; D2 suffixes FR `s/x/es/é`, ES `s/es/os/as`, IT `i/e/o/a` ; D3 **décomposition binaire DE** (stratégie 6b, split à chaque position, liaisons `-s-/-n-/-en-/-er-`) ; D4 préfixe `un` ; D5 élision monocaractère (`d'y`) | **88,8 → 89,0 %** ; D1 seul = **+0,8 pp immédiat** ; DE **+4,3 pp cumulé** ; v483 ventilé : R1 421+100, R2 184+22, R3 267+65, R4 86+34 = **958 kw + 265 sw = 1 305** (+41 pn +41 af) | ACCEPTÉ | v485:17-98 |
| v4.8.6 | Franchir 90 % « tous azimuts » | 400 entrées, mots de fréquence **≥4** | **89,0 → 89,4** ; **DE 90,1 — 1er non-EN ≥90 %** ; résolution **178/178** ; « rendements décroissants : +0,6 pp avec 400 entrées (vs +1,4 pp/584) » | ACCEPTÉ | v486:15-63 |
| v4.8.7 | Pousser FR/IT/FI | **voikko lemmatise mais les lemmes manquent dans l'index** → 35 lemmes FI comme keywords ; IT/ES formes irrégulières **directes** ; EO **x-notation** | **90,1 % 🎯 OBJECTIF ATTEINT** ; EN 94,8, EO 93,2, DE 91,1, **ES 90,1 (4e)** ; FR 89,7, IT 88,2, FI 87,7 ; 308 entrées ; Top40 « **280/280** (99,6 % → 100 % après `zauberland`) » | ACCEPTÉ (préc. `ba45b05`) | v487:18-76 |
| v4.8.8 | FR à 0,3 pp du seuil | 45 kw FR (freq ≥4) + 5 sw ; 34 lemmes voikko FI + 15 sw ; 21 kw IT + 10 sw apocopés + 3 archaïques | **90,1 → 90,5** ; **FR 90,1 (5e ≥90 %)** ; FI +0,8, IT +0,6 ; 136 entrées. « 136 entrées pour +0,4 pp (vs 307→+0,7) » | ACCEPTÉ | v488:18-80 |
| v4.8.9 | Dernière ligne droite IT/FI | 35 lemmes voikko FI + 40 kw IT + 12 sw + 7 archaïques IT + 10 pn (Carroll, Tenniel, Macmillan, Pietrocòla-Rossetti, Ruotolo) | **90,5 → 90,8** ; IT **89,6**, FI **89,2** ; 123 450 mots / 112 043 couverts / 628,9 s | ACCEPTÉ | v489:16-57 |
| v4.8.10 | +0,2 pp sur chacune | 110 entrées (79 kw + 26 sw + 3 pn + 2 af) | **90,8 → 91,0** ; IT et FI convergent à **89,8** | ACCEPTÉ | v4810:10-25 |
| v4.8.11 | **Milestone 7/7** | FI : 50 lemmes voikko — « les participes passés FI sont des **adjectifs** en voikko dont les lemmes n'étaient pas dans l'index » → débloque la stratégie 9 ; IT : 35 kw freq 1-2 | **91,0 → 91,2** ; **FI 90,6 (+0,8)**, **IT 90,1 (+0,3)** → **7/7 langues EU ≥ 90 %** ; 123 373 mots / 112 467 / 627,5 s ; cumul v4.8.2→v4.8.11 = **+6,1 pp / ~2 550 entrées** | ACCEPTÉ (milestone) | v4811:15-78 |
| Wikipedia dumps | Corpus encyclopédique pour **PanLang** | `aria2c` (8 conn./fichier, auto-resume, SHA1), SAX streaming + `mwparserfromhell`, ordre *small-first* | **14 dumps, 63,62 Go compressé, ~250 Go décompressé, ~65 M articles** ; filtres `MIN_ARTICLE_BYTES=500`, `MIN_ARTICLE_WORDS=50`, namespace 0 ; 10-12 MB/s ; ancien corpus = **0,0015 %** de Wikipedia | COMPLET (téléchargement en cours) | wdumps:11-121 |
| Roadmap | Auditer la vision vs le disque | « **0 Rust**, 29/31 CI désactivés, 10 submodules inexistants » → **Python d'abord**, monorepo sans submodules | 133 idées inventoriiées ; 6 phases ; **2 649 fichiers** analysés ; **0/10** submodules clonés | ACCEPTÉ (arbitrage) | roadmap:15-36 |

### 1.C — 2026-02-22 : changement d'échelle (11 → 62 fichiers)

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| v4.8.12 | Élargir le corpus | `pathlib.Path.rglob("*.txt")` (l'audit ne scannait que la racine) ; `detect_lang_from_gutenberg_metadata()` ; `strip_boilerplate=True` | **11 → 62 fichiers, 5,9 M mots, 12 langues, 166 min** ; global pondéré **50,5 %** ; EU : DE 81,5, EN 83,8, EO 93,2, ES 78,7, FI 90,6, FR 85,6, IT 82,0 ; 544 entrées (**164 pn**) ; **les noms propres = 45-54 % des top-50 non couverts** | ACCEPTÉ (recalibrage) | v4812:18-83 |
| v4.8.13 zh | **Mur du mandarin** | Diagnostic 3 couches : trad/simp **+8 pp**, pas de stop words CJK **+3**, ponctuation CJK qui fuit **+2** → « **pas un problème d'atomes insuffisants mais un problème de pipeline** » ; OpenCC `t2s` en try/except | zh **33,8 → 48,0 % (+14,2)** par OpenCC, puis 3 vagues (347 kw/64 sw/60 pn = **471**) → **73,9 % (+40,1)** ; progression détaillée **33,8 → ~42 → ~48 → ~60 → ~68 → 73,9 %** ; meilleur fichier pg24264 (水滸傳) **77,2 %** | ACCEPTÉ | zh:33-86,169 |
| v4.8.13 — aveu | Retour sur 2025 | « L'article Medium de 2025 contenait des affirmations excessives (couverture à **92 %**, 7 langues maîtrisées) qui ne résistent pas à l'épreuve du corpus complet » | Partie II « L'Épreuve du Réel » : **528 lignes**, ch. 5-13 ; « pas de publication avant l'été » | ACCEPTÉ (désaveu) | zh:22-31 |
| v4.8.13 diachronie | Question : « connaître l'histoire des langues permettrait-il de combler les gaps ? » | **OUI** : passer du **koṣa** (liste) au **sūtra** (règle générative) — « l'approche de **Pāṇini lui-même** » ; `diachronic_rules.py` (**94 mappings + 23 regex + 43 cognates**) ; **stratégies 10-11** ; `detect_epoch_lightweight()` → `_DOC_EPOCH` ; strip diacritiques (`ï→i`) pour Dante | Gains **modestes** : IT Dante 81,2→**81,9**, DE Zarathustra 89,1→89,8, FR Verne 90,1→90,3, ES Quijote 86,0→86,1, EN 86,2→86,2 ; **DE croise 90 %** (90,1 %, 4 fichiers) ; self-test **24/24**, époque 4/4 | ACCEPTÉ mais **requalifié** (« pourquoi c'est quand même important » : génératif, infrastructure, Pāṇinien) diachro:101-107 | préc. `3b7e9e7` |
| v4.8.14 ja | ja bloqué à 18,8 % | Corpus annoté **furigana `《》`** ; « un hiragana seul **n'est PAS** un morphème en japonais (contrairement au chinois où chaque caractère **EST** un morphème) » → `strip_furigana()` + tokenisation **kanji-only** + katakana + OpenCC kyūjitai | **20 113** annotations dans pg31617 ; **67 873/85 062 = 80 %** des non-couverts = hiragana isolés ; corps **183 K → 92 K** caractères (−50 %) ; **ja 18,8 → 74,1 % (+55,3 pp)** | ACCEPTÉ (percée) | jarnl:18-37 |
| v4.8.14 ru/nl | ru 16,5 %, nl 28,4 % | Le stemmer **existait** (PyStemmer 3.0.0 gère `russian`/`dutch`) mais `_SNOWBALL_LANG_MAP` n'avait que **7 langues** ; nl : `had` (95 occ.), `zich` (85), `of` (64), `zou` (58), `mijn` (27), `der` (25) **n'étaient pas des stop words** | **ru → 40,4 % (+23,9)** ; **nl → 38,7 % (+10,3)** ; pg16527 61,5 % ; pg30774 **13,6 %** ; global 70,6 → **76,0 % (+5,4)** | ACCEPTÉ | jarnl:41-69 |
| Insight | Formaliser l'effet kanji↔hanzi | « **l'atome sémantique est indépendant de l'écriture** — un principe fondamental de PaniniFS » ; OpenCC normalise 旧字体 ja et 繁體字 zh vers les mêmes formes → **+9,2 pp** sur le kanji ja | Retombées via `_all` : eo +5,9, fi +5,7, de +2,8, zh +2,7, fr +2,6, it +2,4, es/en +0,8 | ACCEPTÉ (théorisation) | jarnl:85-86,112-117 |
| Incident de mesure | sa 28,0 → 10,7 % | Le journal tranche : « **PAS une régression**… changement de méthodologie d'audit (extraction body START/END vs texte complet). Aucun code sa n'a été modifié. » | — | NEUTRE, **non réconcilié** (cf. §9 T-2) | jarnl:137-141 |

### 1.D — 2026-02-23 : orthographes pré-réforme, deux versionnements parallèles

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| v4.8.15 | Mots **courants** manquants (FR pirogue, fabriquer, cratère ; EN warrior, reputation, citizen) | 560 entrées (348 kw dont FR 143, DE 77, EN 77, ES 29, IT 22 ; 88 sw ; 104 pn ; 20 af) ; format `{lang:{atom:[words]}}` | DE 90,2→**90,6**, EN 86,5→**87,3**, ES 77,0→**77,2**, FR 89,2→**89,8**, IT 82,0→**82,8** ; audit **35 fichiers** ; pg1232 (The Prince) 81,3→83,6, pg16328 (Beowulf) 78,8→81,6 | ACCEPTÉ | v4815:19-104 |
| Règle d'aphérèse IT | L'élision de Dante produit `nferno` au lieu de `inferno` | **2 règles génératives** dans `GENERATIVE_RULES["it"]["letterario"]` : `^n(consonne) → in\1`, `^m([bp]) → im\1` | **+0,8 %** sur IT (Dante) ; plafond estimé « **~85 % sans expansion massive du lexique médiéval italien** » | ACCEPTÉ | v4815:34-43,114 |
| v4.8.17 (même session) | « 31 testés → 31 absents » (FR), « 41 → 41 » (EN) | 494 entrées (381 kw, 39 sw, 74 pn) ; FR 174 mots/13 atomes, EN 125/10 | **FR 89,8 → 90,6 % ✅**, **EN 87,3 → 88,2 % ✅** ; DE 90,7, ES 77,3, IT 83,0 | ACCEPTÉ (objectifs atteints) | v4815:119-147 |
| v4.8.16 (autre chat) | ru 40,4 / nl 38,8 : **orthographe pré-réforme** | `normalize_prereform_ru(word)` — « **analogue à OpenCC pour le chinois** » : `ъ` final supprimé, `ѣ→е`, `і→и`, `ѳ→ф`, `-аго→-ого` ; NL : `OLD_DUTCH_SPELLING` **48 paires** (pré-1947) | pg30774 : `ъ` **35,3 %** des mots, `ѣ` 11,8 %, `і` 11,7 % ; **ru 40,4 → 56,3 % (+15,9)**, **nl 38,8 → 55,9 % (+17,1)** ; pg30774 13,6→**41,8** (+28,2), pg14741 21,8→48,9, pg18066 37,9→**56,8** ; global 76,3→**76,8 %** ; **aucune régression sur 12 langues** | ACCEPTÉ | v4816:19-123 |
| Limites v4.8.16 | — | — | **sa 10,7 %** = « problème **structurel** non résolu » (IAST) ; cible 80 % global « nécessiterait des gains sur les langues de volume » | NEUTRE (blocage) | v4816:132-135 |

### 1.E — 2026-03-02 : mise en ligne (aucune mesure nouvelle)

| § | Décision | Résultat chiffré | Verdict | Fichier:ligne |
|---|---|---|---|---|
| i18n du site | `mkdocs-static-i18n` v1.3.1 en mode `suffix` ignorait `docs/en/` → `docs_structure: folder` ; suppression d'un include cassé (`cloud-free-compute.md` → sous-module RESEARCH non initialisé) | **34 pages anglaises** servies à `/en/<page>/` ; build **2,84 s**, 0 erreur | COMPLET | web:9-44,92 |
| Contenu du site | 8 pages clés FR+EN figées depuis sept. 2025 → réécrites avec « 34 atomes sur **14 langues** ; **7/7 EU ≥ 90 %** ; percées ja (+55 pp), zh (+40 pp), ru (+40 pp), nl (+28 pp) ; couverture globale **76,8 % sur ~8 M mots** ; PaniniWeb Rust v0.1 (4 crates, 71 tests, P2P libp2p) ; roadmap 6 phases » | — | COMPLET | web:51-55 |
| Pages de recherche | 4 nouvelles pages (FR+EN) : `resultats-couverture.md`, `atomes-universaux.md` | Tables par **couche** (3a prédicats, 3c émotions, 4 abstraits, 5 entités, 6 qualités) ; **7 opérateurs dhātu** mappés sur les 34 atomes ; correspondances **NSM / Jackendoff / Pustejovsky / Pāṇini** ; exemple d'encodage « Le chat chasse la souris » | COMPLET | rdet:30-41 |

### 1.F — 2026-03-06 et 2026-04-13 : infra/CI, **aucun signal lexical**

Conformément à la règle 5 du README (journaux d'outillage → signaux seulement) : **non-versionnement intentionnel des sauvegardes** tranché par l'humain — « Accept current state (backups intentionally untracked) » (pr89:26), formalisé dans `.gitignore` ; PR #82 fermée **obsolète**, ses apports extraits à la main, **26 workflows** `.yml.disabled → .yml` réactivés (pr82:27) ; **PlantUML** : `fence_prefix` par défaut `"kroki-"` (mkdocs-kroki-plugin v1.3.0) empêchait la reconnaissance des blocs ` ```plantuml ` → `fence_prefix: ""` + `enable_mermaid: false`, validé par l'humain « OK » (puml:17-42 ; pumlm:19) ; **bug YAML** `  - docs/**` à 2 espaces au lieu de 6 → le workflow de déploiement ne se déclenchait pas (home:24-33) ; **CodeQL** : `autobuild` **non supporté pour Rust** → `build-mode: none` (cq:29-31), conflit **Default Setup vs Advanced Setup** (cq:35-37), puis **Rust retiré de la matrice** faute de code Rust sur la branche distante (cq:117) ; assertions E2E rendues tolérantes `200|404` (cq:65-67).

---

## 2. Registre des théories

**Avertissement de fidélité (règle 2)** : les sections 1-2 des journaux **ne contiennent aucun développement
théorique**. Les cadres entrent par le **code** et par les **pages de documentation du 03-02**. Trois statuts
coexistent et ne doivent pas être confondus : (a) **cadres empruntés** à la linguistique ; (b) **mécanismes
internes nommés** ; (c) **énoncés propres au projet** — dont **un seul** est érigé en principe.

| Théorie / formalisme | Origine | Où elle entre | Ce qu'elle sert à faire | Statut en fin de périmètre | Fichier:ligne (1re mention) |
|---|---|---|---|---|---|
| **34 atomes universels** | Interne (hérité v2.x, `[HP]`) | Partout ; explicité 03-02 | Unité sémantique minimale ; vecteur de distribution par unité structurelle | **ACCEPTÉ, central** : « 34 atomes × 14 langues = 100 % » ; un fichier isolé peut n'en couvrir que **21** (pg17525) ou **30** (pg9000). **Contredit localement par « 36 atomes » (zh:79) et « 37 atomes » (zh:147)** | v44:88 |
| **7 opérateurs dhātu** — COMM, ITER, TRANS, DECIDE, LOCATE, GROUP, SEQ | Interne / Pāṇini | 03-02, 03-06 | Grammaire informationnelle mappée sur les 34 atomes | **ACCEPTÉ** (documentation) ; promu en page d'accueil (home:45) | rdet:39 |
| **NSM (primitives sémantiques)** | Wierzbicka / Goddard (non nommés : « primitives NSM ») | 03-02 | Fonder chaque atome sur des primitives irréductibles | **ACCEPTÉ** comme référence de documentation | rdet:36 |
| **Jackendoff (sémantique conceptuelle)** | R. Jackendoff | 03-02 ; v2.7 `[HP]` | Correspondance atome ↔ structure conceptuelle | **ACCEPTÉ** (référence) | rdet:38 |
| **Pustejovsky (qualia)** | J. Pustejovsky | 03-02 | Décrire les entités par leurs rôles | **ACCEPTÉ** (référence) | rdet:38 |
| **Pāṇini — Aṣṭādhyāyī** | Pāṇini (~IVe s. av. J.-C.) | 02-20, 02-22, 03-02 | (i) justification de l'ajout hi/sa ; (ii) **sūtra génératif** opposé au **koṣa lexical** | **ACCEPTÉ comme principe méthodologique** : 160 règles remplacent ~200 entrées manuelles | v44:12-16 ; diachro:15-17 |
| **Dhātu (racines verbales, 10 gaṇa)** | Grammaire sanscrite | 02-20 | Base du système verbal ; inclus dans les keywords (`गम् gam`, `दृश् dRsh`, `भू bhuu`) | **ACCEPTÉ** | v44:49-54 |
| **Règles diachroniques** (94 mappings + 23 regex + 43 cognates) | Interne `diachronic_rules.py` | 02-22 (stratégie 10 : `diachronic_modernize()`) ; 02-23 enrichi | Moderniser une forme selon l'**époque détectée** du document ; `cognate_bridge()` (stratégie 11) | **ACCEPTÉ mais à gain faible** (+0,1 à +0,7 pp) ; explications : 45-54 % des non-couverts sont des **noms propres** ; les stemmers capturent déjà beaucoup | diachro:26-32 |
| **Détection d'époque** (`detect_epoch` / `_DOC_EPOCH`) | `text_normalizer.py` | 02-22 | Choisir le jeu de règles applicable | **ACCEPTÉ** (version *lightweight*) ; marqueurs : de-1901 **0.89**, fr-1694 **1.00**, en-early_modern **0.53** | norm:65 |
| **Lois d'évolution phonologique** | Phonétique historique | 02-22, 02-23 | Dériver les formes modernes | **PARTIELLEMENT LIVRÉ** : `-аго→-ого`, `ѣ→е`, `і→и`, `ѳ→ф` (ru) ; `^nC→inC`, `^m[bp]→im[bp]` (it). **Non couvert, seulement souhaité** : f-→h- espagnol (diachro:111) ; -oit/-oient FR (diachro:115) | v4816:25-28 |
| **Orthographe pré-réforme russe 1918** (`ъ`,`ѣ`,`і`,`ѳ`) | Histoire de l'orthographe | 02-23 | Normaliser avant stemming | **ACCEPTÉ** (+28,2 pp sur le fichier cible) ; méthode explicitement « **analogue à OpenCC** » | v4816:11-13,24 |
| **Orthographe néerlandaise pré-1947** (`zoo`, `groote`, `schoone`) | Histoire de l'orthographe | 02-23 | Même rôle | **ACCEPTÉ** (`OLD_DUTCH_SPELLING`, **48 paires**) | v4816:64-70 |
| **OpenCC** (`t2s`) | Projet OpenCC (opencc-python-reimplemented 0.1.7) | 02-22 (zh puis ja) | Normaliser 繁體字 zh **et** 旧字体 ja vers les mêmes formes | **ACCEPTÉ, requalifié « pansement efficace »** : « l'ambiguïté 著→著 (zhù/zhe) n'est pas traitée. Solution propre = **segmenteur contextuel** » | zh:50,159 |
| **Furigana `《》`** | Typographie japonaise | 02-22 | Retirer les lectures phonétiques parasitant la tokenisation | **ACCEPTÉ** : 20 113 annotations ; **80 %** des non-couverts étaient des hiragana isolés | jarnl:18,27 |
| **Typologie : typo isolante vs morphème** | Linguistique typologique | 02-22 | Justifier deux traitements opposés : « chaque caractère **EST** un morphème » (zh classique) vs « un hiragana seul **n'est PAS** un morphème » (ja) | **ACCEPTÉ** comme principe de conception | jarnl:22 ; zh:150 |
| **Familles et typologie des langues** | Linguistique comparée | Transversal (implicite) | Lire les proximités : « ja-zh 0.9417 — **proximité typologique CJK** », « en-fr 0.9296 — lien historique », « es-it romanes sœurs », « **nl-sa 0.9416 — Surprise !** », « **pt-zh 0.9401 — Inattendu** » | **ACCEPTÉ comme lecture, non formalisé** ; seule **règle** implémentée : filtre de famille (Romance→Romance 0.40, Germanic→Germanic 0.65) | v45:100-109 ; v47p:127 |
| **Morphologie flexionnelle** | Grammaire descriptive | 02-20 (stratégies 5, 7) ; 02-21 D2 | `MORPHO_SUFFIXES` (~250 suffixes, 8 langues) ; `_MIN_STEM_LEN` = **2** pour FI/EO/SA vs 3 ailleurs ; D2 débloque « le pluriel de TOUT keyword existant » | **ACCEPTÉ** ; refonte en **regex** souhaitée en v4.9 (v485:106) | v48:70-77 |
| **Morphologie dérivationnelle / composition** | Grammaire descriptive | 02-20 (composés à tiret), 02-21 (stratégie 6b), 02-23 | Décomposer `rabbit-hole`, `kunststücke`, `erzbischof` | **ACCEPTÉ** (split binaire DE ≥6 chars) ; **échec résiduel** : « beaucoup de composés sanskrits **non-segmentés** » (v483:90) | v48:44 |
| **Lemmatisation voikko** | `libvoikko` 4.3.3 + `malaga-suomi 2.5` | 02-21 (stratégie 9) | Résoudre les milliers de formes agglutinées finnoises | **ACCEPTÉ, décisif** (+12,3 pp) ; **plafond révisé trois fois** (« ~75 % », v48:159 → 78,1 % → objectif 85 %+ → 90,6 %) ; boucle constatée : « voikko **lemmatise** mais les lemmes **manquent dans l'index** » (v487:18) | v481a:20-29 |
| **Stemming Snowball** | Projet Snowball (PyStemmer 3.0.0) | 02-21 (stratégie 8) ; **ru/nl activés 02-22** | Ramener les formes fléchies à une racine | **ACCEPTÉ pour 9 langues** ; **échoue sur les irréguliers** (`said`≠`say`, `befand`≠`finden`, IT `successe`/`uscì`, nl `kwamen`→`kwaam`≠`kom`) → injection **directe** des irréguliers | v481a:111 ; jarnl:41-50 |
| **Baseforms** | Interne (diagnostic v4.8.4) | 02-21 | « Le stemmer Snowball produit les bonnes racines mais ne trouvait **aucune correspondance** dans l'index pré-stemmé » ; 12/13 mots fréquents EN échouaient | **ACCEPTÉ** | v484:19-25 |
| **Zipf / couverture lexicale** | Loi de Zipf | 02-20 (hapax), 02-22 (zh) | Économie de l'expansion : 80 % ⇐ **top 2 191** mots, 100 % ⇐ **23 453** ; **67 %** des non-couverts uniques sont des **hapax legomena** ; zh : « les **top-350 caractères** couvrent le gros du corpus » — « **Le Zipf est notre ami** » (zh:154) | **ACCEPTÉ comme loi structurante, non formalisée** (aucun exposant α estimé) ; loi inverse invoquée aussi : « après les top 100 chars… **5 438 caractères uniques** à ~700 occurrences… le coût marginal par pourcent augmente **exponentiellement** » | v48:54-55 ; zh:152-163 |
| **Seuil 90 %** (et 92 %) | Interne | 02-21 puis 03-02 | Critère de succès | **ATTEINT 7/7 le 02-21** sur 11 fichiers ; **invalidé** par le changement d'échelle du 02-22 (50,5 %) ; objectif 92 % dormant (v4811:86) | v481a:8 |
| **« L'atome sémantique est indépendant de l'écriture »** | Interne — **seule théorisation explicite** | 02-22 | Expliquer que les kanji ja bénéficient des keywords zh : « Cela confirme que l'atome sémantique est indépendant de l'écriture — **un principe fondamental** de PaniniFS » | **ACCEPTÉ** ; appuyé par cosinus ja-zh **0.9417** et gain OpenCC **+9,2 pp** sur le kanji ja | jarnl:85-86 |
| **Modèle de perte d'information** (`InformationLayer`, 15 dim.) | Interne (insight utilisateur) | 02-20 | Mesurer la dégradation par conversion, « viser le **bit perfect** » | **ACCEPTÉ** : `FORMAT_RICHNESS`, `loss_vs()` ; EPUB 8,3 % vs TXT 66,7 % | v473:24 |
| **Fidélité de reconstruction E2** (`∀f, reconstruct(decompose(f)) ≈ f`) | Interne | 02-20 | Mesurer ce qui est préservé | **ACCEPTÉ** (7 niveaux, score composite) ; devient `fidelity_metrics` en DB (v47v:67) | v46:15 |
| **Statut global des cadres (a)** | — | — | — | **Aucune publication, aucune bibliographie, aucun développement discursif** dans tout le périmètre : NSM / Jackendoff / Pustejovsky / typologie / familles / Zipf n'existent que comme **lignes de tableau de documentation (03-02)** et comme modules de code | rdet:36-41 |

---

## 4. Résultats empiriques (chiffres exacts)

### 4.A — Régime « corpus calibré » 11 fichiers (métrique **pondérée**)

| Mesure | Valeur | Contexte | Fichier:ligne |
|---|---|---|---|
| Baseline → post-expansion v4.7 | **44,7 % → 71,0 % (+26,3 pp)** | 11 textes, 313 548 mots, 8 langues ; 36 410 non couverts uniques | v47v:11,40 |
| DE/EN/FR/IT/EO/ES/FI/SA (v4.7) | **92,1 / 85,8 / 71,8 / 71,3 / 68,0 / 60,6 / 55,4 / 31,1 %** | même corpus | v47v:46-53 |
| Audit corrigé v4.8 | **67,6 %** (vs 71,0 annoncé) — « **gap** entre le rapport d'expansion et la mesure effective » | 11 fichiers | v48:10-13 |
| Non-couverts hors de toute liste | **93,8 %** | test contre l'index ATOM_KEYWORDS | v48:25 |
| Couverture v4.8 | **77,4 %** weighted / **75,3 %** avg/doc | 130 963 mots de contenu | v48:90-91 |
| Totaux v4.8 | **279 495** mots / **130 963** contenu / **101 337** couverts / **29 626** non / **19 599** uniques / **133 718** alignements / densité **102,1 %** / **67 % d'hapax** | — | v48:111-117,162 |
| Seuils Zipf | 80 % ⇐ **2 191** mots ; 100 % ⇐ **23 453** | — | v48:54-55 |
| FI v4.8 → v4.8.1 | **65,8 → 78,1 % (+12,3)** ; FI = **21,2 %** du corpus (27 768 mots) | 191/200 = **96 %** résolus par voikko | v481a:88,99 |
| Global v4.8 → v4.8.1 | **77,4 → 81,8 % (+4,4)** | Phase 2 : ~50 s → **0,1 s** | v481a:98 |
| v4.8.1 R7 | **80,3 → 81,8 %** ; 16 716 uniques non couverts (vs 19 599) | 279 495 mots / 128 612 contenu / 105 192 couverts / 630 s | v481b:23,59-61 |
| Ré-ingestion | **143 015** atomes (vs 128 612, **+11,2 %**) en **21,3 min** | 11 œuvres | v481b:32 |
| Métriques DB v4.7 | couverture **67,9 %**, readiness **77,5 %** ; DE 89,1 % lex / 83,8 % RR | 7 588 paragraphes | v47v:91-93 |

### 4.B — Course au seuil : v4.8.2 → v4.8.11 (corpus 11 fichiers, métrique pondérée)

| Version | Entrées | Global | EN | EO | DE | ES | FR | IT | FI | SA | Δ global |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v4.8.2 (`7df7692`) | ~3 306 kw | **85,1 %** | 91,9 | 87,6 | 85,2 | 85,5 | 85,5 | 81,9 | 81,9 | 43,8 | — |
| v4.8.3 R2 | 771 | **87,4 %** | 93,3 | 90,4 | 87,2 | 87,5 | 87,4 | 84,4 | 84,9 | 43,9 | +2,3 |
| v4.8.4 | 584 | **88,8 %** | 94,0 | 91,8 | 89,4 | 89,0 | 88,4 | 86,6 | 86,2 | 43,9 | +1,4 |
| v4.8.5 | algo (R3+R4 : 353 kw + 67 sw) | **89,0 %** | 94,0 | 91,8 | 89,5 | 89,4 | 88,8 | 87,2 | 86,3 | (?) | +0,2 |
| v4.8.6 | 400 | **89,4 %** | 94,4 | 92,4 | **90,1** | 89,5 | 89,0 | 87,5 | 86,8 | (?) | +0,4 |
| v4.8.7 (`ba45b05` préc.) | 308 | **90,1 % 🎯** | 94,8 | 93,2 | 91,1 | 90,1 | 89,7 | 88,2 | 87,7 | 43,9 | +0,7 |
| v4.8.8 | 136 | **90,5 %** | 94,8 | 93,2 | 91,1 | 90,2 | **90,1** | 88,8 | 88,5 | (?) | +0,4 |
| v4.8.9 | 113 | **90,8 %** | 94,8 | 93,2 | 91,1 | 90,2 | 90,1 | 89,6 | 89,2 | (?) | +0,3 |
| v4.8.10 | 110 | **91,0 %** | 94,8 | 93,2 | 91,1 | 90,2 | 90,1 | 89,8 | 89,8 | (?) | +0,2 |
| v4.8.11 | 124 | **91,2 %** | 94,8 | 93,2 | 91,1 | 90,2 | 90,1 | **90,1** | **90,6** | 43,9 | +0,2 |
| **Cumul** | **~2 550** | **+6,1 pp** | +2,9 | +5,6 | +5,9 | +4,7 | +4,6 | +8,2 | +8,7 | +0,1 | — |

*`(?)` : la ligne SA n'est pas reportée dans les tableaux de v4.8.5 à v4.8.11 (cf. §9 T-4). Rendements :
v4.8.4 **584 entrées → +1,4 pp** vs v4.8.6 **400 → +0,6 pp** (v486:63) ; v4.8.8 **136 → +0,4 pp** (v488:30).*

| Mesure | Valeur | Contexte | Fichier:ligne |
|---|---|---|---|
| Mots non couverts avant v4.8.11 | **2 917** FI (freq souvent ≥4) / **688** IT (freq 1-2) | — | v4811:17-22 |
| Audit final v4.8.11 | 123 373 mots / **112 467** couverts / **627,5 s** | vs v4.8.9 : 123 450 / 112 043 / 628,9 s | v4811:78 |

### 4.C — Changement d'échelle : 62 fichiers / 12 langues (métrique **brute mot-par-mot**)

| Mesure | Valeur | Contexte | Fichier:ligne |
|---|---|---|---|
| Global v4.8.12 | **50,5 %** (pondéré) | 62 fichiers, 5,9 M mots, 12 langues, 166 min | v4812:82 |
| Global v4.8.13 | **70,6 %** (brut) | 3,2 M mots, 62 fichiers, 12 langues | zh:110 |
| zh détaillé | **33,8 → ~42 (OpenCC) → ~48 (sw) → ~60 (W1) → ~68 (W2) → 73,9 % (W3)** | +8/+6/+12/+8/+6 pp ; non-couverts après OpenCC **52 %** ; meilleur fichier pg24264 **77,2 %** ; test non-régression FR **90,9 %**, EN **96,3 %** | zh:66,112,141,169-175 |
| Plafond zh estimé | **~80-82 %** en char-by-char ; au-delà **jieba** (segmentation multi-caractères) | longue traîne : top 100 chars = **19 %** des restants, puis **5 438** caractères à ~700 occ. | zh:162-165 |
| Percée ja | **18,8 → 74,1 % (+55,3)** | pg1982 74,0 ; pg31617 71,9 ; pg31757 78,4 | jarnl:107,124-126 |
| Percée ru / nl | **16,5 → 40,4 %** / **28,4 → 38,7 %** | pg14741 21,8 ; pg16527 61,5 ; pg30774 13,6 ; pg17525 41,7 ; pg18066 37,9 | jarnl:108-109,129-135 |
| Global v4.8.14 | **70,6 → 76,0 % (+5,4)** | 62 fichiers / 12 langues / **5,8 M mots** | jarnl:120 |
| Retombées v4.8.14 | eo +5,9 ; fi +5,7 ; de +2,8 ; zh +2,7 ; fr +2,6 ; it +2,4 ; es +0,8 ; en +0,8 | via `_all` + index de stems | jarnl:112-117 |
| Gain OpenCC kanji | **+9,2 pp** | 旧字体 ja + 繁體字 zh → mêmes formes | jarnl:90-91 |
| ru v4.8.16 | **40,4 → 56,3 % (+15,9)** | pg30774 13,6→**41,8** (+28,2) ; pg14741 21,8→48,9 (+27,1) | v4816:97,115-116 |
| nl v4.8.16 | **38,8 → 55,9 % (+17,1)** | pg18066 37,9→**56,8** (+18,9) ; pg17525 41,7→52,5 | v4816:98,118-119 |
| Global v4.8.16 | **76,3 → 76,8 % (+0,5)** ; **aucune régression sur 12 langues** | 62 fichiers / 12 langues | v4816:109,122 |
| Fichiers EU | v4.8.15 : DE **90,6** / EN **87,3** / ES **77,2** / FR **89,8** / IT **82,8** → v4.8.17 : **90,7 / 88,2 / 77,3 / 90,6 / 83,0** | objectifs FR≥90 et EN≥88 **atteints** | v4815:93-97,141-145 |
| Fichiers difficiles | Zarathustra 81,5→**89,1** ; Don Quijote 78,7→**86,4** ; Verne pg17989 ~85,6→**90,1** ; Dante pg1012 82,0→**81,2 (−0,8)** puis 82,8 (v4.8.15) | — | v4812:50-54 |
| Fichier bilingue | pg15532 (ES) **67,9 %** — « fichier **bilingue EN/ES**, pas un bug de code » | — | v4815:115 |
| sa translittéré IAST | **28,0 %** (v4.8.13) → **10,7 %** (v4.8.14/16) — « changement de méthodologie d'audit », **aucun code sa modifié** | vs **43,9 %** (v4.8.8, corpus 11 : 1 368 mots, **752 hapax**, « 2,6 % des non-couverts ») | jarnl:137-141 ; v48:106,160-161 |
| Taux pré-réforme | `ъ` **35,3 %** des mots de pg30774 ; `ѣ` 11,8 % ; `і` 11,7 % | — | v4816:21 |

### 4.D — Corpus et autres mesures

| Mesure | Valeur | Contexte | Fichier:ligne |
|---|---|---|---|
| Wikipedia v4.5 | **973 articles / 2 217 650 mots / 14 langues** ; **34/34 atomes** ; cosinus **0.8016** (min **0.5095** de-hi, max **0.9417** ja-zh ; nl-sa 0.9416, pt-zh 0.9401, en-fr 0.9296, es-it 0.9164) ; **57,9 min** | vs Gutenberg 0.7476 (**+7,2 %**) | v45:91-109,118 |
| Atomes les moins stables | TEDIUM **CV 2.032** (moy 0,7 %), RAGE **1.433** (0,5 %), FEAR **1.043**, DISGUST **0.958** (0,2 %), DUALITÉ **0.762**, PLAY **0.720** | note : « universels (CV < 0.3 **dans la définition du seuil de la matrice**) » alors que ces CV sont > 0.7 | v45:135-144 |
| Profils atomiques dominants | de EXISTENCE 25,7 % ; **eo AGENT 13,7 % (unique)** ; **hi PERCEPTION 10,3 % (unique)** ; **ru STRUCTURE 9,5 % (unique)** ; sa EXISTENCE 21,1 % ; es MOUVEMENT 12,0 ; it MOUVEMENT 14,3 ; fi CHOSE 12,6 ; zh LIEU 8,0 | — | v45:77-90 |
| Fidélité 8 langues | moy **0.615** ; **L2 38,7 %** ; EU ≈**0.76** vs non-Latin ≈**0.47** (gap **0.29**) ; L1/L3/L6 = **100 %** ; discourse CJK = **0 %** | round-trip atoms : FR **R 34,5 / P 100 / F1 51,3** ; EN **R 43,4 / P 100 / F1 60,6** ; **57-66 %** des tokens sans correspondance atomique | v46:68-102,131 |
| Export riche | **13 999 vs 1 197 octets = ×11,7** | 3 paragraphes FR, schema v1.1 | v46:29 |
| Perte d'information | EPUB **8,3 %** / TXT **66,7 %** (Alice EN) ; dims perdues **7-8/13** ; text_fidelity 89,5-99,8 % | `strong_spans`, `links`, `tables` = 100 % perdus | v473:61-73 |
| Dumps Wikipedia | **63,62 Go** compressé / ~250 Go décompressé / ~65 M articles (en 23,17 Go ; sa 0,01 Go) | 14 langues | wdumps:56-72 |
| Couverture vs locuteurs | 14 langues / ~7 168 vivantes = **0,2 %** mais **~4,8 Md** locuteurs = **~60 %** ; cible « ko, ar, bn, tr → 75 % » | — | normes:42-46 |
| Audit infra | **2 649 fichiers** ; **29/31** workflows désactivés ; **0 Rust** ; **10 submodules / 0 clonés** ; **133 idées** | — | roadmap:15-47 |
| PlantUML / i18n | build MkDocs **2,99 s** (0 erreur) ; balises `<img src="https://kroki.io/plantuml/svg/...">` vérifiées ; **34 pages EN** | — | pumlm:37 ; web:15 |

---

## 5. Décisions et renversements

| # | Décision | Statut | Dissonance / annulation |
|---|---|---|---|
| D-1 | **Tester les bugs avant d'ajouter du vocabulaire** (v48:19-32) | ACCEPTÉ, **structurante** : « chercher le bug → ajouter du vocabulaire + algorithmes » | Aucune. Geste fondateur : la lacune est **réelle** (93,8 % hors de toute liste). |
| D-2 | **Deux métriques** (weighted + avg/doc) au lieu d'une (v48:81-91) | ACCEPTÉ | **Non tenue** : avg/doc disparaît ; au 02-22 le débat resurgit (« weighted avg paragraphs vs raw word count ») et **n'est pas tranché** (« Choisir une convention unique », zh:187). |
| D-3 | **Cache mot-niveau + unions pré-calculées** (v481a:30-42) | ACCEPTÉ | Aucune. Phase 2 : **~50 s → 0,1 s**. |
| D-4 | **Lemmatiseur voikko pour le finnois** (v481a:15-28) | ACCEPTÉ | **Plafond révisé trois fois** : « dépasser ~75 % » (v48:159) → 78,1 % → « 85 %+ » (v48:168) → 90,6 % (v4811:41). |
| D-5 | **Vocabulaire massif plutôt que NLP complet** | ACCEPTÉ implicitement | **Contredite par les faits** : chaque mur tombe par un **algorithme** (voikko, Snowball ru/nl, OpenCC, pré-réforme), jamais par le vocabulaire seul. Le journal le reconnaît : « Stratégie voikko FI **décisive** » (v4811:27) ; « Ce n'est pas un problème ontologique » (zh:148). |
| D-6 | **« Python d'abord, Rust ensuite »** + monorepo sans submodules (roadmap:21-36) | ACCEPTÉ | **Partiellement annulée** : « **Rust a été retiré de la matrice** CodeQL après constat d'absence de code Rust détecté sur la branche distante » (cq:117), alors que le site annonce « PaniniWeb Rust v0.1 (4 crates, 71 tests) » (web:54). |
| D-7 | **NFC au point de passage unique** `_clean_paragraphs` + double NFC (norm:24-32) | ACCEPTÉ | Aucune. Présentée comme « 2 lignes de code, impact maximal » (normes:38). |
| D-8 | **Suppression du fallback `pt→es`, `nl→de`** (norm:34-37) | ACCEPTÉ | Aucune ; cohérent avec le roadmap normes (normes:69). |
| D-9 | **Inverser le modèle de perte : HTML = référence canonique bit-perfect** (v473:14-24) | **RENVERSEMENT EXPLICITE** | Annule la décision implicite de « gonfler le word count TXT » (v473:14-16). Motif : insight utilisateur. |
| D-10 | **Tokenizer ja kanji-only + strip furigana** (jarnl:30-37) | ACCEPTÉ | **Assumé provisoire** : « tester avec MeCab/Janome… **au-delà du kanji-only** » (jarnl:151). |
| D-11 | **Activer les stemmers ru/nl existants** (jarnl:41-50) | ACCEPTÉ | Aucune. Décision à coût nul : le stemmer était **déjà** disponible, la map n'avait que 7 langues. |
| D-12 | **Élargir le corpus avant de toucher au code** (rglob + métadonnées + strip_boilerplate) (v4812:18-33) | ACCEPTÉ | **Effet collatéral non anticipé** : 91,2 % → **50,5 %**, ce qui **détruit rétroactivement le « 7/7 ≥ 90 % »** (cf. §9 T-1). |
| D-13 | **Koṣa → sūtra** (listes → règles génératives) (diachro:15-32) | ACCEPTÉ | **Requalifiée** : maintenue pour raisons « génératives / infrastructure / Pāṇiniennes », **pas** pour le gain mesuré (+0,1 à +0,7 pp) (diachro:101-107). |
| D-14 | **OpenCC t2s comme correctif du mur du mandarin** (zh:50) | ACCEPTÉ | **Requalifiée en « pansement »** dans le même journal (zh:159). |
| D-15 | **Priorité au pipeline, pas aux atomes, pour le zh** (zh:46) | ACCEPTÉ | Immédiatement suivie de **471 entrées de vocabulaire** (zh:76) — retour partiel à l'approche « atomes ». |
| D-16 | **Normaliseur d'orthographe pré-réforme** (ru 1918, nl 1947), « analogue à OpenCC » (v4816:24) | ACCEPTÉ | Aucune. Généralisation : **normaliser l'orthographe historique avant de stemmer**. |
| D-17 | **`--force` avec cascade-delete** pour ré-ingérer (v481b:26-32) | ACCEPTÉ | Aucune ; ordre enfants→parents imposé par la **FK auto-référente** `parent_id`. |
| D-18 | **Non-versionnement intentionnel des sauvegardes** (décision **humaine**) (pr89:26) | ACCEPTÉ par le mainteneur | **Annule la PR #89** qui proposait de restaurer `SYNCHRONISATION_MEDIUM_2025.md` et de corriger une date (20 août → 6 septembre 2025). |
| D-19 | **PR #82 fermée obsolète** : extraction manuelle de ses apports (pr82:13) | ACCEPTÉ | Annule le merge d'une branche divergente de « 30+ commits ». |
| D-20 | **`enable_mermaid: false` dans Kroki** (puml:40) | ACCEPTÉ | Aucune ; délègue Mermaid à `pymdownx.superfences` (rendu client). |
| D-21 | **CodeQL `build-mode: none` pour Rust** puis **retrait de Rust** (cq:29-31,117) | ACCEPTÉ puis **ANNULÉE** | Motif : « `autobuild` n'est pas supporté pour Rust », puis « absence de code Rust détecté sur la branche distante analysée ». |
| D-22 | **Assertions E2E tolérantes `200\|404`** (cq:65-67) | ACCEPTÉ | **Annule** une assertion `status === 200` antérieure, jugée « **contradictoire** avec la politique explicite de tolérance des 404 research ». |

---

## 6. Artefacts produits

Chemins relatifs à `SANDBOX/dolt-concept-store/` sauf mention (les journaux portent ces chemins littéralement, ex. v482:55).

- `reconstruction_fidelity.py` (~950 l.) — **cœur du périmètre** : `_is_covered_enhanced()` (stratégies 0-11), `MORPHO_SUFFIXES` (~250 suffixes/8 langues), `_DE_PREFIXES` (21), `_MIN_STEM_LEN`, `_COVERAGE_CACHE`, `_MERGED_KEYWORDS/STEMS`, `get_stop_words()`, `get_content_words()`, `analyze_document_fidelity()`, `_DOC_EPOCH` (v48:134-139).
- **Modules d'expansion lexicale** : `vocabulary_expansion_v47.py` (~1 200 l.), `_v48.py` (~2 200 l., rounds R3-R7), `_v481.py` (44 sw + 178 kw FI + 14 pn + filtre voikko), `_v482.py` (~1 400 l., ~3 300 kw), `_v483.py` (**1 305** entrées R1-R4), `_v484.py` (584), `_v486.py` (400), `_v487.py` (308), `_v488.py` (136), `_v489.py` (113), `_v4810.py` (110), `_v4811.py` (124), `_v4812.py` (544), `_v4813.py` (471 zh en 3 vagues), `_v4814.py` (470+ kanji, 300+ ru, 250+ nl, 149+150 sw, `strip_furigana()`), `_v4815.py` (560), `_v4816.py` (~550 l., `normalize_prereform_ru()`, `OLD_DUTCH_SPELLING`), `_v4817.py` (494).
- `diachronic_rules.py` — `DIACHRONIC_RULES` (94), `GENERATIVE_RULES` (23 regex), `COGNATE_CORRESPONDENCES` (43) ; self-test 24/24 (diachro:65).
- `text_normalizer.py` (~600 l.) — `normalize_nfc()`, `normalize_text()`, scripts, époque, BCP 47, mojibake, `detect_epoch_lightweight()` (norm:53).
- `gutenberg_preamble_normalizer.py` (~1 160 l.) — classifieur 9 zones, fingerprints 9 langues, **4 méthodes de citation**, `FORMAT_RICHNESS`, `InformationLayer` (15 dim.), `UnifiedWork`/`EditionFormat`, `ILLUSTRATION_PATTERN` (8 variantes) (v47p:75).
- `test_gutenberg_preamble.py` (~400 l.) — 21 → 26 → 32 → **39 tests** (v47p:76 ; v472:81 ; v473:82 ; v474:64).
- `indic_keywords.py` — 34 atomes × hi/sa, **538 + 885** kw, `LANGUAGE_PROFILES`, NEG/QUANT/MOD (v44:60).
- `supplementary_keywords.py` (~400 l.) — nl (**593** kw, SOV/V2, 24 prép., 23 conj., 31 pronoms) + pt (**594**, SVO, infinitif personnel, futur subjonctif, ser/estar) (v431:60-63).
- `wikipedia_ingest.py` (~600 l.), `wikipedia_dump_downloader.py` (~300 l.), `wikipedia_dump_extractor.py` (~380 l.).
- `interpretation_ingest.py` (~490 l.) — détection de chapitres 7 langues, batch SQL **12× plus rapide**, `--force` (v47v:99 ; v481b:40).
- `panini-interpretations-db/` (Dolt) — **7 tables** hiérarchiques (v47v:59-66).
- `vocabulary_audit.py` (~250 l.) — `LANG_MAP`, `rglob`, métadonnée Gutenberg, `strip_boilerplate`, métrique weighted (v48:141-144 ; v4812:62).
- Pipeline modifié : `document_analyzer.py`, `semantic_serializer.py` (schema 1.0→1.1→1.2), `round_trip_reconstruction.py`, `seven_layers_engine.py`, `text_extractor.py`, `gutenberg_ingest.py` (v46:141-144).
- JSON : `vocabulary_audit_results_v482…v4813.json`, `vocabulary_audit_v481_r7.json`, `interpretation_ingestion_summary.json` ; sidecar corpus `<texte>.meta.json` (scripts, époque, BCP 47) (norm:46).
- Documents : `Copilotage/knowledge/LANGUAGE_STANDARDS_ISO_UNICODE.md` (**9 sections + 2 annexes**), `Copilotage/ROADMAP_PANINI_FS.md` (6 phases + annexes).
- Site : `docs/research/resultats-couverture.md`, `docs/en/research/coverage-results.md`, `docs/research/atomes-universaux.md`, `docs/en/research/universal-atoms.md`, `mkdocs.yml` (rdet:76-81).
- **Hors dépôt** : `~/GitHub/Panini-Research/publications/books/french/PARTIE_II_EPREUVE_DU_REEL_2026.md` (**528 lignes**) (zh:30-31,132-133).

---

## 7. Vocabulaire introduit / abandonné

### 7.A — Introduit et conservé

| Terme | Sens | Fichier:ligne |
|---|---|---|
| **Mur du mandarin** / **mur de langue** / *wall breakthrough* | Blocage structurel propre à une langue, dont la cause n'est pas ontologique | zh:1 ; jarnl:1 |
| **Koṣa** vs **Sūtra** | Dictionnaire (liste) vs règle générative — opposition empruntée à Pāṇini | diachro:15-17 |
| **Stratégie N** (0→11) | 0 numérique, 1-2 direct/global, 3 composés tiret, 4 élisions, 5 suffixes, 6/6b préfixes + composés DE, 7 double suffixe, 8 Snowball, 9 voikko, 10 diachronique, 11 cognates | v48:39-49 ; diachro:40-43 |
| **`_deep_check()`** | Helper réappliquant keyword+stemmer+voikko+suffixe aux sous-parties | v482:34 ; corrigé v485:17-24 |
| **Weighted coverage / avg-doc / raw word count** | Trois conventions de mesure qui **ne convergent pas** | v48:81-91 ; zh:105-108 |
| **Baseform injection** | Injection des formes de base pour activer le stemmer | v484:21 |
| **Cognate bridge** | Résolution par correspondances suffixales entre langues sœurs | diachro:42 |
| **`_DOC_EPOCH` / `detect_epoch_lightweight`** | Époque du document en variable module | diachro:50 |
| **Aphérèse italienne** | `nferno → inferno`, `mpero → impero` | v4815:36-42 |
| **Normaliseur pré-réforme** | « analogue à OpenCC pour le chinois » | v4816:24 |
| **`OLD_DUTCH_SPELLING`** | 48 paires ancien→moderne (pré-1947) | v4816:70 |
| **`FORMAT_RICHNESS` / `InformationLayer` / `loss_vs()`** | Hiérarchie de richesse et perte par dimension | v473:24-32 |
| **`reconstruction_readiness`** | Score composite des 7 couches (≠ « readiness » DB) | v46:49 |
| **`≡IDENTICAL_SENSE` / `equivalent_across_languages` / `semantic_id = GUTENBERG_PREAMBLE_LICENCE`** | Marquage des zones boilerplate identiques entre langues | v47p:42-44 |
| **« L'atome sémantique est indépendant de l'écriture »** | Principe fondamental revendiqué | jarnl:85-86 |
| **Spillover** / effets de bord croisés | Gains induits sur d'autres langues via `_all` | jarnl:71 ; rdet:24 |
| **Pansement (OpenCC)** | Qualification d'un correctif non structurel | zh:159 |
| **Four Classiques (zh)** | Corpus des 4 grands romans classiques en traditionnel | zh:81 |

### 7.B — Abandonné, déprécié ou renversé

| Terme / artefact | Sort | Fichier:ligne |
|---|---|---|
| `wikipedia_corpus_loader.py` (cirrussearch + **dhatu simulé**) | **ABANDONNÉ** : « entièrement remplacé », « inutilisable pour une vraie validation » ; « archiver l'ancien loader (obsolète) » | v45:22-32,173 |
| `strip_gutenberg_header_footer()` (2 copies dupliquées) | **DÉPRÉCIÉ**, conservé en façade, délègue au normalizer | v47p:27-34 |
| Fallback `pt→es`, `nl→de` | **SUPPRIMÉ** (dead code) | norm:34-37 |
| « Gonfler le word count TXT vers le HTML » | **RENVERSÉ** (modèle de perte) | v473:14-16 |
| « Objectif 100 % de couverture » | **ABANDONNÉ** : « **irréaliste** sans NLP morphologique complet » | v48:15,163 |
| Objectif 92 % global | **DORMANT** (jamais mesuré après le changement d'échelle) | v4811:86 |
| `crates/panini-core`, `crates/panini-api` (Rust) | **JAMAIS EXISTÉS** | roadmap:15 |
| 10 submodules déclarés | **ABANDONNÉS** au profit du monorepo | roadmap:34-36 |
| `cleanup/backup_*/`, `backup_*/` | **EXCLUS intentionnellement** du versionnement | pr89:29-32 |
| PR #82 | **FERMÉE obsolète** | pr82:48 |
| Tokenisation hiragana caractère par caractère | **ABANDONNÉE** au profit de kanji-only | jarnl:30-34 |
| Rust dans la matrice CodeQL | **RETIRÉ** | cq:117 |

---

## 9. Contradictions ou tensions repérées

**T-1 — Le « 7/7 ≥ 90 % » est invalidé par le fichier du lendemain, sans que personne ne le dise.** Le 02-21, v4.8.11 célèbre « 🎯 **7/7** LANGUES EUROPÉENNES ≥ 90 % — 91,2 % global » (v4811:1,62). Le 02-22, l'élargissement du corpus fait tomber la mesure à **50,5 %** (v4812:82). Le franchissement du seuil est donc **artefactuel** (corpus de 11 fichiers choisis). Or la page de site du 03-02 affiche encore « **7/7 EU ≥ 90 %** » (web:51) **à côté** de « couverture globale **76,8 %** » (web:53) sans signaler que les deux chiffres ne portent pas sur le même corpus.

**T-2 — La métrique change au moins quatre fois, et le journal le sait.** (i) `avg/doc` 75,3 % vs weighted 77,4 % (v48:90-91) ; (ii) moyenne pondérée par paragraphe vs comptage brut mot-par-mot, baisses présentées comme « **artefact de mesure** » (zh:105-108) ; (iii) extraction « body START/END » vs « texte complet » (jarnl:137-141) ; (iv) « **Choisir une convention unique** » (zh:187) et « Harmonisation métrique » en prochaine étape (jarnl:154). **Le périmètre se termine sans convention unique** : les journaux du 02-23 utilisent encore des bases différentes.

**T-3 — Les totaux EU ne recoupent pas d'une série à l'autre.** Série v4.8.x (11 fichiers) : DE 91,1 / EN 94,8 / ES 90,2 / FI 90,6 / FR 90,1 / IT 90,1 / EO 93,2 (v4811:37-44). Série v4.8.12 (62 fichiers) : DE 81,5 / EN 83,8 / ES 78,7 / FI **90,6** / FR 85,6 / IT 82,0 / EO **93,2** (v4812:83) — **FI et EO identiques au dixième**, tous les autres chutant de 5 à 10 pp. Puis v4.8.13 (zh:93-103) : DE 77,8 / EN 79,8 / FR 75,8 / IT 67,8 / ES **67,5** / EO 67,3 / FI 66,0, la note attribuant l'écart à la métrique — alors que la même journée donne ailleurs « ES **68,4 %** (2 fichiers, dont 1 à 50,7 %) » (diachro:89). **Trois valeurs pour ES au même moment.**

**T-4 — La ligne Sanskrit disparaît des tableaux quand elle ne progresse plus.** SA figure à 43,8-43,9 % dans les tableaux de v4.8.2, v4.8.3, v4.8.4, puis est **absente** de v4.8.5 à v4.8.11, tout en restant citée dans les « prochaines étapes » (« Sanskrit (SA) reste à 43,9 % — chantier distinct », v4811:85). Le fond du problème est pourtant posé : « beaucoup de composés sanskrits **non-segmentés** » (v483:90).

**T-5 — Deux notions de « readiness ».** `reconstruction_readiness` = score composite de fidélité E2, moyenne **0.615** (v46:49,76). `readiness moyenne (DB)` = **77,5 %** (v47v:92). Les deux cohabitent dans deux fichiers du même jour, sans passerelle ni note.

**T-6 — Le nombre d'atomes oscille entre 34, 36 et 37.** « 36 atomes » dans les libellés de vagues zh (zh:73-80), « **37 atomes** » dans l'analyse conclusive du **même** journal (zh:147), partout ailleurs **34** (v431:101 ; v4811:63). Aucune réconciliation.

**T-7 — Le comptage « 99,6 % → 100 % » de v4.8.7 est arithmétiquement fragile.** « Top40 mots cibles : **280/280 (99,6 % → 100 % après ajout `zauberland`)** » (v487:59) : 280 items ne peuvent donner 99,6 % **avant** d'être à 280/280 (279/280 = 99,64 %). Les deux chiffres décrivent vraisemblablement deux périmètres (Top40 × 7 langues) non explicités.

**T-8 — Les totaux d'entrées ne s'additionnent pas visiblement.** v4.8.5 annonce « **1 305 entrées** » pour le seul fichier `v483` (v485:98), alors que v4.8.3 annonçait **771** pour le même fichier (v483:35). Les deux sont vrais (R1+R2 vs R1-R4) mais **jamais présentés ensemble** ; le lecteur ne peut pas reconstituer le total réel (~2 550 annoncé en v4.8.11).

**T-9 — Décisions concurrentes non arbitrées.** v4.8.15 et v4.8.16 modifient le même `reconstruction_fidelity.py` le même jour, l'un notant « Committer v4.8.16 (RU/NL, travail parallèle) **si pas déjà fait** » (v4815:163). Aucun journal ne consigne la résolution. De même, « 2 autres chats actifs sur le même codebase » (zh:10).

**T-10 — Le versionnement n'est pas monotone dans le temps.** v4.8.13 est enregistré sur un fichier daté 02-22, v4.8.14 également, v4.8.15 et v4.8.16 sur des fichiers datés 02-23, et v4.8.17 **dans** le fichier de v4.8.15. La numérotation n'est donc pas l'ordre d'exécution — ce que le journal admet en s'interrogeant sur l'état de commit d'une version parallèle.

**T-11 — Les noms propres, identifiés comme 45-54 % des non-couverts, ne sont jamais traités par un outil.** Constat posé deux fois (v4812:38 ; diachro:95) avec la solution recommandée : « un module de **noms propres universels — NER ou gazetteer** » (diachro:119). Or la réponse effective est toujours une **liste manuelle** (164 pn en v4.8.12, 104 en v4.8.15, 74 en v4.8.17, 60 zh…). Le module NER n'apparaît dans **aucun** artefact de §6.

**T-12 — La même cause racine est rediagnostiquée quatre fois sans correction structurelle.** « Le pipeline est **eurocentriste** : conçu pour des langues à espaces, avec stemming morphologique. **Aucune normalisation d'écriture initiale** » (zh:157-158). Constat identique pour ru (« les stop words manquaient », jarnl:45), nl, ja (hiragana traités comme mots). Chaque cas est corrigé **localement** (OpenCC, pré-réforme, furigana) alors que `text_normalizer.py` existait depuis le 02-21.

**T-13 — Confusion sur la cible de 90 %.** v4.8.5 conclut « Cible 90 % — écart restant **1,0 pp** » (v485:105) mais se présente comme « corrections algorithmiques **+ expansion R3/R4** » avec un gain de **+0,2 pp** (v485:1) : la part algorithmique et la part lexicale du gain **ne sont pas isolées**, contrairement à v4.8.4 où elles l'étaient.

**T-14 — Le volume du corpus Gutenberg décroît sans explication.** ~3 M mots / 51 textes (v45:118) → **5,9 M mots / 62 fichiers** (v4812:82) → **5,8 M** (jarnl:102) → **3,2 M** (zh:110), le nombre de fichiers restant 62.

**T-15 — Rupture de convention de journalisation au 04-13.** Ce journal est en **ASCII non accentué** (« Decisions cles », « langages », « echec »), là où tous les autres sont en français accentué, et il utilise des préfixes `D1…D12` au lieu du schéma `Constat → Décision → Impact`. Un `AGENT_CONVENTION.md` est pourtant invoqué comme norme (pr89:56).

---

## 10. Synthèse en 15 lignes

1. Le périmètre (44 fichiers, 4 010 lignes + INDEX, 02-20 → 04-13) est le **versant lexicographique** de PaniniFS — couverture lexicale par mapping mot→atome — et **non** le graphe sémantique du *hub*.
2. Il couvre **deux régimes incompatibles** : corpus calibré de 11 fichiers / 7 langues EU (v4.3.1 → v4.8.11) et corpus élargi de 62 fichiers / 12 langues (v4.8.12 → v4.8.17).
3. **Résultat majeur n° 1** : la couverture pondérée passe de **44,7 % à 91,2 %** sur le corpus calibré par **~2 550 entrées** plus des correctifs algorithmiques ; 90 % franchi en v4.8.7, **7/7 langues EU** en v4.8.11.
4. **Résultat majeur n° 2** : chaque mur de langue tombe par un **algorithme**, pas par du vocabulaire — voikko FI **+12,3 pp**, Snowball ru/nl **+23,9 / +10,3**, OpenCC zh **+40,1**, kanji-only + furigana ja **+55,3**, pré-réforme ru **+15,9**.
5. **Résultat majeur n° 3** : le changement d'échelle du 02-22 fait chuter la mesure de **91,2 % à 50,5 %**, puis la remonte à **76,8 %** (v4.8.16) — révélant que le « 90 % » du 02-21 était un artefact de corpus, sans que les journaux ne le formulent.
6. **Cadres empruntés recensés** : NSM (Wierzbicka/Goddard), Jackendoff, Pustejovsky, Pāṇini (Aṣṭādhyāyī, sūtra vs koṣa, dhātu/10 gaṇa), Zipf, OpenCC, Snowball, voikko.
7. **Cadres internes** : 34 atomes, 7 opérateurs dhātu, 4 catégories ontologiques, 11 stratégies de matching, règles diachroniques (94+23+43), `InformationLayer` (15 dim.), fidélité E2 en 7 niveaux.
8. **Théorisation propre** : une seule, érigée en principe — « **l'atome sémantique est indépendant de l'écriture** » (jarnl:85-86), appuyée par le cosinus ja-zh **0.9417** et le gain OpenCC **+9,2 pp** sur le kanji ja.
9. Blocages identifiés : mur du mandarin (pipeline, non ontologique), du finnois (agglutination), du russe/néerlandais (stemmers non activés + orthographes pré-1918/1947), du japonais (furigana, hiragana non-morphèmes).
10. Blocages **non résolus** en fin de périmètre : sanskrit translittéré IAST (**10,7 %**) ; noms propres (**45-54 %** des non-couverts, jamais traités par NER) ; harmonisation des métriques ; segmentation chinoise (plafond **~80-82 %** sans jieba) ; composés sanskrits non segmentés.
11. Revirements nets : modèle de perte **inversé** (HTML canonique bit-perfect) ; **koṣa → sūtra** ; OpenCC requalifié de correctif en « **pansement efficace** » ; rupture 11 → 62 fichiers ; non-versionnement des sauvegardes (humain) ; **annulation** de l'ajout de Rust.
12. Rendements décroissants quantifiés : 584 entrées → **+1,4 pp** vs 400 → **+0,6** ; 136 → **+0,4** ; **~160 règles** diachroniques → **+0,1 à +0,7 pp**.
13. Le périmètre se termine **sans convention métrique unique**, avec des totaux EU qui ne recoupent pas et un nombre d'atomes oscillant entre **34, 36 et 37**.
14. **34 jours couverts sur 53** ; les journaux du 03-06 et 04-13 sont purement CI/outillage (PlantUML/Kroki, CodeQL, YAML, Playwright) — **aucun signal lexical** — et **13 hashes** seulement pour ~45 versions revendiquées.
15. Verdict : campagne de mesure **honnête et instrumentée** (audits reproductibles, self-tests systématiques), dont la faiblesse structurelle est l'**instabilité de la définition du succès** (corpus et métrique) plutôt que la technique.
