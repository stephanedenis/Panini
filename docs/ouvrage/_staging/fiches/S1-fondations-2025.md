# FICHE — Fondations pré-NIPADa (septembre 2025 → décembre 2025)

> Dépouillement intégral des 14 fichiers listés en §0. Statuts employés : **mesuré** / **conjecturé** / **rejeté** / **promis mais non fait**.

## 0. Identité de session

| # | Fichier (sous `docs/journal-de-bord/`) | Lignes | Date déclarée | Couverture réelle |
|---|---|---|---|---|
| 1 | `2025-09-07.md` | 245 | « 2025-09-07 » | **rétrospective rédigée en mai 2026** couvrant sept. 2025 → 21 avr. 2026 (`:3`) |
| 2 | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md` | 168 | **19 janv. 2025** (`:2`) | même session que #3, commit `30916a2` (`:4`,`:164`) |
| 3 | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md` | 139 | 19 sept. 2025 (`:2`) | 19 sept. 2025 |
| 4 | `JOURNAL_MISSION_AUTONOMIE_20250920.md` | 64 | 20 sept. 2025, 10:21 (`:63`) | 20 sept., ~2 h (`:53`) |
| 5 | `session_onboarding_ecosysteme_20250920.md` | 160 | 20 sept. 2025 | 20 sept., 10:19 (`:123`) |
| 6 | `rapport_rattrapage_20250920.md` | 145 | 20 sept. 2025 | 20 sept. |
| 7 | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md` | 139 | 28 sept. 2025, 1 h 40 (`:5`) | 28 sept. (contexte « hier » = 27 sept., `:12`) |
| 8 | `lessons_learned.md` | 42 | 20 sept. 2025 (`:4`) | mission `mission_20250920_110201`, issue #10 |
| 9 | `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md` | 541 | 11 nov. 2025, ~2 h 30 (`:532`) | 8 → 11 nov. 2025 |
| 10 | `JOURNAL_AUTO_2025-11-11_hauru.md` | 5 558 | 11 nov., 21:42:42 | 4 commits, 21:42 → 22:30 |
| 11 | `JOURNAL_AUTO_2025-11-12_hauru.md` | **104 946** | 12 nov., 09:01:27 | 10 commits, 09:01 → 20:42 |
| 12 | `JOURNAL_AUTO_2025-11-13_hauru.md` | 1 565 | 13 nov., 00:27:31 | 24 commits, 00:27 → 23:59 |
| 13 | `JOURNAL_AUTO_2025-11-14_hauru.md` | 480 | 14 nov., 00:00:35 | 5 commits, 00:00 → 14:32 |
| 14 | `JOURNAL_AUTO_2025-12-24_hauru.md` | 776 | 24 déc., 11:05:10 | 18 commits, 11:05 → 14:20 |

**Anomalies de datation** : (a) #2 est daté « 19 Janvier 2025 » dans son en-tête alors qu'il décrit la même session que #3 (mêmes distances cosinus, mêmes fichiers `tech/*`, même commit `30916a2`) — artefact de nommage (`JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md:2` vs `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:2`) ; (b) #1, rédigé en mai 2026, narre des faits **postérieurs au périmètre** (22 avr. 2026, V14, H₀) : ils sont enregistrés ici comme *annonces* ; (c) #4/#5/#6/#8 sont tous du 20 sept. et se recouvrent (mêmes 478 corpus, 2 654 atomes, 84 % CPU) ; (d) #12 est à 99,7 % une liste de fichiers par commit — seuls les 10 blocs narratifs ont été lus (`:10`,`:104249`,`:104291`,`:104422`,`:104505`,`:104587`,`:104730`,`:104776`,`:104820`,`:104866`) ; (e) **contradiction FEEL/Panksepp** : #7 date la migration du 28 sept. 2025 (`RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:3`), #1 la place en déc. 2025 (`2025-09-07.md:120`).

**Commits cités** : 4 + 10 + 24 + 5 + 18 = **61 commits** journalisés automatiquement, plus 4 cités manuellement (`30916a2`, `53c536eb`, `c6df96c1`, `b0a9fc3`/`fff2376`/`d9ff4d1`). La séquence `53c536eb` figure dans deux sources (#9:107 et #10:10). **Host** : `hauru` pour tous les journaux automatiques (`JOURNAL_AUTO_2025-11-11_hauru.md:3`).

---

## 1. Fil chronologique dense

### §001-§010 — Septembre 2025 : dhātu et géométrie

`§001 | minimiser les atomes sémantiques | optimisation combinatoire, `dhatu_set_optimizer.py`, 1000+ combinaisons | 9 dhātu ; couverture 66.7 % → 71.7 % (+5 %) ; 10e dhātu : Δ=0 % | ACCEPTÉ | 2025-09-07.md:27,36,50`

`§002 | situer le travail | analyse concurrentielle NSM / déduplication sémantique (Abbas 2023) / UG / sémantique computationnelle | « aucune approche combinant primitives sanskrites + optimisation combinatoire + systèmes informatiques » ; fenêtre de priorité 6-12 mois | ACCEPTÉ (conjecture) | 2025-09-07.md:53-63`

`§003 | remplacer les relations dhātu discrètes (≤, ⊆, ∈) | objets géométriques en espace vectoriel 9D ; seuils auto inclusion <0.3 / exclusion >0.7 | EXIST⊆RELATE 0.248 ; COMM⊆EVAL 0.108 ; DECIDE⊆EVAL 0.052 ; EXIST∩FLOW 0.762 ; EXIST∩ITER 0.709 | ACCEPTÉ | `30916a2`, JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:16-27`

`§004 | accélérer sur GPU | pipeline OpenGL 4.6 + compute shaders, RX 480 (Polaris, 36 CU, 2304 SP, 8 Go GDDR5, 5.83 TFLOPS FP32) | CPU 5 764 texts/sec (Xeon E5-2650) → GPU 69 168 = **12×** ; RGBA32F 99.8 % de précision vs 89.2 % INT32 | projection (cf. §9) | JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md:30-33`

`§005 | qualifier la classification | mesures internes | inclusion 99.2 %, exclusion 97.8 %, égalité 99.5 %, confiance 94.3 % ; ~556k relations/sec ; 45M+ tests | ACCEPTÉ (non recoupable) | JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:41,105-111`

`§006 | tester l'universalité | 20 langues | « patterns géométriques universels confirmés » | conjecturé (aucune table) | JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:81-83`

`§007 | onboarder un agent | formation 10 étapes, quiz 6/6, sous-module `PaniniFS-CopilotageShared` | conformité 95 %, doc 100 %, 4/5 outils | COMPLET | JOURNAL_MISSION_AUTONOMIE_20250920.md:60`

`§008 | rattraper l'état du système | DatabaseTools sur `real_corpus_analysis.db` / `real_dhatu_analysis.db` | **478 documents** (en 256/54 %, es 68/14 %, de 48/10 %, fr 38/8 %, ru 14/3 %) ; **2 654 atomes** ; **108 patterns** ; qualité ~93.6 % | ACCEPTÉ (mesuré) | rapport_rattrapage_20250920.md:22-49`

`§009 | diagnostiquer le workspace | `health_check.py` | santé **25 % (critique)** ; 29 fichiers racine (règle 5) et 61 dossiers racine (règle ~15) | ACCEPTÉ | JOURNAL_MISSION_AUTONOMIE_20250920.md:25,33 ; JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:36-37`

`§010 | trouver les goulots | AnalyticsTools + SystemTools | CPU ~8-16 % (**84 % gaspillé**), RAM ~11 % (**89 %**), GPU (**90 %**) ; PID 250678 à 97-102 % CPU ; potentiel 82k → **400k+ atomes/min** | ACCEPTÉ (mesuré) ; 9 actions | rapport_rattrapage_20250920.md:20,57-64`

### §011-§014 — 28 septembre 2025 : migration émotionnelle

`§011 | lever l'ambiguïté de FEEL | 9 modèles comparés, 12 concepts FEEL-dépendants transformés | Panksepp #1 (9.0) vs Ekman 8.14, Russell 7.71 ; 7 dhātu (SEEK, RAGE, FEAR, LUST, CARE, GRIEF, PLAY) + 6 fonctionnels = **13** ; scores migration 1.000, concepts critiques 0.980, créativité 1.000, cohérence architecturale 0.952, composabilité 0.835, overall 0.961 | ACCEPTÉ — `FEEL` (√spṛś) disparaît | RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:19-44,69-77`

`§012 | vérifier la composabilité | 91 combinaisons | 83.5 % valides ; FEAR↔SEEK 0.72, LUST↔GRIEF 0.55, RAGE↔CARE 0.47 (« pas 1.0 comme attendu ») ; 6 antagonismes dont 1 fort | ACCEPTÉ | :43-50`

`§013 | exploiter les antagonismes | insight utilisateur « antagonistes gérables = oxymores ? » | zone créative optimale **0.3-0.5** ; tendresse sauvage, joie amère, curiosité destructrice, mélancolie ludique ; 85 % de potentiel créatif | conjecturé | :52-60,81-91`

`§014 | auditer la conformité | audit copilotage | **75.0 %**, 2 violations (pas de journalisation temps réel, doc post-session manquante) | ACCEPTÉ (négatif) | :103-114`

### §015-§025 — 11-14 novembre 2025 : perte, journalisation, réorganisation

`§015 | reprendre après sinistre | audit post-panne | **5+ jours perdus** (8-10 nov.), coupure de courant le 11 ; survivent 2 fichiers (259 et 315 lignes), 31 scripts Python, Wikipedia 228 GB | COMPLET | JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:16-31`

`§016 | rendre la perte impossible | hooks Git `post-commit`, snapshot horaire, backup discussions Copilot, scripts start/end | `b0a9fc3` 21:00:22, `fff2376` 21:01:21, `d9ff4d1` 21:16:30, installation `53c536eb` 21:42:42 | ACCEPTÉ | :107-118 ; JOURNAL_AUTO_2025-11-11_hauru.md:10-12`

`§017 | restaurer la discipline | nettoyage racine | **28 → 1 fichiers** (10 .md → `docs/rapports/`, 12 .sh → `tools/`, 1 .rs → `tech/rust/fuse/`, 2 temp supprimés) | ACCEPTÉ (`7cb51661`) | JOURNAL_AUTO_2025-11-11_hauru.md:158-169`

`§018 | consolider les sauvegardes | suppression du duplicata `sauvegarde_172522`, archivage de `172503` | 31 fichiers Python (815 KB) : 7 recherche, 4 Wikipedia, 4 validation, 3 optimisation, 13 PanLang ; **156 M libérés** | ACCEPTÉ (`a61efae9`) | :290-298`

`§019 | réorganiser le projet | PanLang 21 dossiers → `research/panlang/`, Wikipedia externalisé, research consolidé, legacy archivé | **59 → 17 dossiers (−71 %)** ; Wikipedia 228 GB → `data/external/` (65 GB dumps + 163 GB décompressé) puis `.gitignore` | ACCEPTÉ (`c6df96c1`) | JOURNAL_AUTO_2025-11-12_hauru.md:12-44`

`§020 | passer aux sous-modules | 9 nouveaux modules | **3 → 12 actifs**, **12/14 repos intégrés (86 %)** ; `projects/` → `modules/` ; 2 modules manquants (réseau) | ACCEPTÉ (`3a4af794`) | :104291-104330`

`§021 | réduire encore | `agents/` → `config/agents/` | 17 → **15** dossiers ; plan de dispatch de 100+ fichiers ; objectif 12 dossiers, 0 code parent ; progression globale ~70 %, nettoyage code parent 10 % | ACCEPTÉ (`31b37510`) | :104422-104530`

`§022 | généraliser la journalisation | hooks dans 12 sous-modules | **cohérence 17 % → 47 %** | ACCEPTÉ (`b9b2b187`) | :104589`

`§023 | outiller le calcul lourd | doc Google One + Colab Pro ; compression sémantique asynchrone | pipeline Local → GitHub → Colab Pro → Google One ; bit-perfect SHA-256 + recipes | ACCEPTÉ (620 lignes de doc) | :104730-104735,104820-104831`

`§024 | vérifier la consolidation | 7 tâches | **5/7** ; réduction racine 71 % ; 51 GB de Google Takeout ; restant : sous-modules + 17 → ≤15 | ACCEPTÉ (`20b19574`) | :104866-104898`

`§025 | finaliser la racine | `panini-fs-web-ui` → sous-module Panini-FS ; `corpus/`+`references/` → `data/` | 17 → 16 → **14 dossiers (−76 %)** | ACCEPTÉ (`a77e3b50`, `df3f5a90`) | JOURNAL_AUTO_2025-11-13_hauru.md:216-225,272-285`

### §026-§035 — 13-14 novembre 2025 : formats, sous-modules, GPU distant

`§026 | étendre le décomposeur | MP4, MOV, WebM, MKV, AVI | 5 formats ; `_chunk_isobmff()` partagé MP4/MOV, `_chunk_ebml()` WebM/MKV, `_chunk_avi()` RIFF | ACCEPTÉ (`8469e50e`) | JOURNAL_AUTO_2025-11-13_hauru.md:12-24`

`§027 | parsing vidéo avancé | décodeur VINT (1/2/4 octets), keyframes via table `stss` | tests **3/3** ; ~400 LOC ; v0.2.1 | ACCEPTÉ (`5a891660`,`fd84d941`,`dba91260`) | :663-670,741-750`

`§028 | identifier l'audio | `AudioFingerprintExtractor` (carte de constellation + paires de hachage), `AudioSimilarityIndex` (index inversé O(1)) | tests **5/5** ; WAV 1000 ms @ 44.1 kHz ; unicité <1 % ; score 1.0 si identiques ; SNR 20 dB ; compression sémantique 10-40 % ; v0.3.0 | ACCEPTÉ (`6e3ff4ae`) | :953-985`

`§029 | documenter l'architecture v2.0 | README v2.0 + `CHUNKER_API.md`, `COLAB_PRO_SETUP.md`, `GITHUB_ACTIONS_SETUP.md`, `RECONSTRUCTION_RECIPES.md` | 8 rapports | ACCEPTÉ (`463ba22c`,`931b5d92`) | :465-476,603-616`

`§030 | réduire les erreurs CI | désactivation de workflows | **27/29 workflows désactivés** (`.yml.disabled`) ; seuls CodeQL + minimal-status actifs ; compression asynchrone désactivée sur `push` (Colab Pro non implémenté) | ACCEPTÉ (`87b5daf4`,`39290bf4`) | :1039-1052,1091-1098`

`§031 | arbitrer local vs distant | « Solution 2 » : dev 100 % local, exécution Colab, workflow Git sans SSH | `colab_daemon_setup.py` (400+ l.), `gpu_mock.py` (300+ l.), `colab_gpu_daemon.ipynb` | ACCEPTÉ (`f067befd`) | :1197-1225`

`§032 | tester la solution 2 | `experiments.json` + benchmark 100 fichiers | résultats attendus annoncés : tests ~30 s, benchmark ~2 min | **promis mais non fait** | :1361-1385`

`§033 | comparer tunnel vs daemon | « Solution 1 » : VSCode Remote Tunnel (`colab_vscode_tunnel.ipynb`, 13 cellules ; `debug_gpu_example.py`, 400+ l. ; 6 configs `launch.json`) | recommandation : les deux (tunnel = debug, daemon = batch) | ACCEPTÉ (`6a4e2a57`) | :1435-1470`

`§034 | accès immédiat à Colab | badges « Open in Colab » + `COLAB_DIRECT_LINKS.md` | 2 URLs directes (branche `gpu-experiments`) | ACCEPTÉ (`93334e02`) | JOURNAL_AUTO_2025-11-14_hauru.md:346-375`

`§035 | récapituler l'infrastructure | `INFRASTRUCTURE_RECAP.md`, matrice Solution 1 vs 2, cheat sheet, index | 4 commits 00:00:35 → 00:04:05 | COMPLET | JOURNAL_AUTO_2025-11-14_hauru.md:12,78,172,258`

### §036-§042 — 24 décembre 2025 : expérience E1

`§036 | nettoyer les artefacts | suppression snapshots/backups, sous-modules sur `main` | — | ACCEPTÉ (`29d6667e`,`9752ab76`) | JOURNAL_AUTO_2025-12-24_hauru.md:10-12,230-232`

`§037 | préparer Q1 2026 | sous-module research | **5 expériences + roadmap**, **7 workflows GitHub Actions (E1-E5 + hub + reporting)**, consolidation hebdomadaire, GitHub Pages | ACCEPTÉ (`248c5cbf`,`f7ed8866`) | :260-296`

`§038 | accélérer le clone Colab | « Colab Lite daemon », sparse checkout | **95 % plus rapide** | ACCEPTÉ (`dbe08f42`) | :332-334`

`§039 | exécuter E1 sans intervention | exécuteur autonome T4 GPU | corpus annoncé **450 fichiers, 46 MB**, « <5 min/exécution » | ACCEPTÉ puis **ANNULÉ 4 min plus tard** (`e1_colab_runner.py` 433 l. et `e1_launcher.sh` 294 l. supprimés) | :364-370 puis :658-676`

`§040 | rebasculer sur le daemon | `experiments/e1_format_decomposition.py` (370 l.) piloté par `experiments.json` | 4 phases : STRUCTURE ANALYSIS, INTEGRITY HASHING, DECOMPOSITION TIMING, VALIDATION | ACCEPTÉ (`0b2ba4ee`,`9568c155`) | :628-643`

`§041 | corriger le corpus | chemin corrigé pour le daemon ; génération auto d'un corpus minimal si absent | 2 correctifs | ACCEPTÉ (`9bcf46c2`,`e1c4036b`) | :694-736`

`§042 | falsifier l'universalité | E1 « FORMAT_DECOMPOSITION » via daemon | `hypothesis_verified = True`, `overall_status = ✅ PASS` ; 4 phases `pass` ; **phase 1 : 100 fichiers / 0.00562 MB** ; **phase 2 : 50 fichiers / 0.00266 MB** | verdict de l'auteur (« FORMAT-SEMANTIC UNIVERSALITY ✅ ») — cf. §9 | :750-753 ; données : `outputs/e1_results.json` (artefact du commit `7d9700ac`)`

---

## 2. Registre des théories

Statut en fin de périmètre = fin déc. 2025 (et non avr. 2026, cf. §9).

| Théorie / formalisme | Auteur ou origine | Où elle entre | Ce qu'elle sert à faire | Statut en fin de périmètre | Devient quoi plus tard | Fichier:ligne |
|---|---|---|---|---|---|---|
| **Dhātu (racines sanskrites)** | Pāṇini, *Ashtādhyāyī*, IVe s. av. J.-C. | fondation : transposition aux formats binaires | fournir l'inventaire d'atomes ; ~2000 racines dont ~40 fondamentales | **structurant, mesuré** (9 puis 13 dhātu) | base de V9 puis V14 | `2025-09-07.md:16-21` |
| **Optimisation combinatoire (hill-climbing)** | interne | 7 sept. 2025, `dhatu_set_optimizer.py` | sélectionner le jeu minimal couvrant le sens | **mesuré** : 1000+ combinaisons, plateau à 9 | `optimisation_hillclimbing/` dans `research/` | `2025-09-07.md:36,50` |
| **Géométrie vectorielle / distance cosinus** | interne (« sémantique vectorielle moderne ») | 19 sept. 2025 | convertir les relations linguistiques en propriétés géométriques mesurables (9D) | **mesuré puis non répliqué** ; seuils <0.3 / >0.7 / <0.1 | signature de texte = projection 9D → signatures V14 | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:5-27` |
| **NSM — Natural Semantic Metalanguage** | Anna Wierzbicka (1972) | analyse concurrentielle 7 sept. ; comparaison 8 nov. (`PANINI_VS_NSM_COMPARISON.md`) | étalon : 65 primitives jugées non-computables (Nirenburg) et instables cross-linguistiquement (Levinson) | **rejeté comme base**, gardé comme **étalon** | comparaison PanLang (10 atomes) vs NSM (65), plan 10 langues | `2025-09-07.md:56` |
| **Grammaire universelle (UG)** | Chomsky ; Baker, Goddard, Pereira | 19 sept. (« contraintes géométriques ») ; concurrence 7 sept. | concurrent jugé purement syntaxique | **rejeté comme base** | — | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:77` |
| **Fonctions lexicales / compositionnalité** | Igor Mel'čuk (1996) | 7 sept. (filiation revendiquée) | primitives sémantiques + fonctions lexicales : ancêtre de la composition d'atomes | **filiation revendiquée**, non opérationnalisée | inscrit dans la généalogie V14 | `2025-09-07.md:212` |
| **Émotions de base (concurrents)** | Paul Ekman ; James Russell | 28 sept., 9 modèles comparés | écarter les modèles moins compositionnels | **rejetés** : 8.14 et 7.71 contre 9.0 | — | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:19` |
| **Systèmes émotionnels de Panksepp** | Jaak Panksepp | 28 sept., migration FEEL→Panksepp (12 concepts) | remplacer FEEL par 7 atomes neurobiologiquement fondés | **adopté, mesuré** : overall 0.961 ; conformité « Miller 7±2 » revendiquée | 7 des 13 dhātu ; extension multimodale émotionnelle | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:22,64-67` |
| **Oxymores / zone d'antagonisme 0.3-0.5** | interne, sur insight utilisateur | 28 sept. | produire des émotions composées créatives | **conjecturé** (85 % de potentiel revendiqué, sans corpus) | piste « IA émotionnelle » | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:52-60,81` |
| **H₀ — distance lexicale ∝ distance topologique** | interne | 19 sept. + graphe de transmission philosophique | énoncé falsifiable : « la distance lexicale V14 est proportionnelle à la distance topologique dans le graphe de transmission philosophique documenté » | **annoncée**, non testée (graphe « embryonnaire ») | hypothèse principale de NIPADa | `2025-09-07.md:87-91` ; `:131` |
| **V9 → V14 (vocabulaire d'atomes)** | interne | V9 = 9 dhātu (7 sept.) ; V14 = 14 primitives | fixer et versionner l'inventaire des atomes | **V9 mesuré** ; **V14 annoncé** (14 nombres premiers) | V14 = socle de NIPADa | V9 `2025-09-07.md:51` ; V14 `:186-192` |
| **Leibniz — *Characteristica Universalis*** | G. W. Leibniz (1679) | 22 avr. 2026 (annoncé en #1) | assigner chaque primitive à un nombre premier ; concepts = produits (BOUNDARY=2, SEQUENCE=3, VALUE=5, REFERENCE=7, REPETITION=11 ; PNG header = 2×3×5×19 = 570) | **annoncé, hors périmètre** | cœur du pivot NIPADa | `2025-09-07.md:140-161` |
| **Gödel — numérotation / incomplétude** | Kurt Gödel (1931) | 22 avr. 2026 (annoncé) | fonder l'encodage premier ; l'incomplétude devient « une feature, pas un bug » | **annoncé, hors périmètre** | argument épistémique de NIPADa | `2025-09-07.md:163-166` |
| **Spencer-Brown — *Laws of Form*** | G. Spencer-Brown (1969) ; maxime de Bateson citée | 22 avr. 2026 (annoncé) | fonder le triangle irréductible ÊTRE ←→ DIFFÉRENCE ←→ RAPPORT (3 premiers nombres premiers) | **annoncé, hors périmètre** | nœud fondationnel de V14 | `2025-09-07.md:168-182` |
| **Łukasiewicz — logique trivaluée** | Jan Łukasiewicz (1920) | 22 avr. 2026 (annoncé) | autoriser des degrés d'appartenance (vrai/faux/indéterminé) au lieu de présence/absence | **annoncé, hors périmètre** | justifie des signatures non binaires | `2025-09-07.md:198-201` |
| **Zadeh — logique floue** | Lotfi Zadeh (1965) | PDF `zadeh_1965_fuzzy_sets.pdf` présent au cache dès nov. 2025 ; rôle théorique annoncé pour avr. 2026 | faire des signatures des vecteurs réels normalisés | **annoncé** ; seule trace du périmètre = référence conservée | fondement des signatures vectorielles V14 | `JOURNAL_AUTO_2025-11-12_hauru.md:7424` ; rôle `2025-09-07.md:200-202` |
| **Information / complexité / MDL** | Shannon (1948), Kolmogorov (1965), Rissanen (1978) | nov.-déc. 2025 : cache de références ; architecture de compression | fonder le chunking sémantique et la garantie bit-perfect | **références conservées**, pas encore théorisées | — | `JOURNAL_AUTO_2025-11-12_hauru.md:7419-7421` |
| **Compression ↔ modélisation linguistique** | Deletang et al. (2024) | nov. 2025, cache | légitimer l'assimilation compression/sémantique | **référence conservée**, non exploitée | — | idem |
| **Embeddings / attention** | Mikolov et al. (2013) ; Vaswani et al. (2017) | nov. 2025, cache | situer la géométrie dhātu face à la sémantique vectorielle | **référence conservée**, non exploitée | — | idem |
| **LLM few-shot** | Brown et al. (2020, GPT-3) | nov. 2025, cache | situer le projet face aux LLM | **référence conservée** | « Analyse modèles locaux (DeepSeek, session 12 nov.) » | `2025-09-07.md:121` |
| **Corpus non savants (baby sign, préscolaire, trinaire)** | corpus documentaires au cache | nov. 2025 : `ANALYSE_BABY_SIGN_9_DHATU.md`, `RAPPORT_INTEGRATION_TRINAIRE_PRESCOLAIRE_v0.0.1.md`, `INVENTAIRE_OPPOSITIONS_TRINAIRES_v0.0.1.md` | chercher des universaux hors corpus savants | **corpus d'analyse présent** | — | `JOURNAL_AUTO_2025-11-12_hauru.md:57946-57948` |

**Absents du périmètre** (recherche plein texte sur les 14 fichiers, résultat nul) : Peirce, Bergson, Whitehead, Rovelli, Grassmann, Cayley-Dickson, Yoneda, von Foerster, Kant, Hegel, « théorie des catégories ». Aucune entrée correspondante n'est donc enregistrée ici ; leur arrivée éventuelle est postérieure à déc. 2025.

---

## 4. Résultats empiriques (chiffres exacts)

| Mesure | Valeur | Contexte | § | Fichier:ligne |
|---|---|---|---|---|
| Dhātu optimaux | **9** | 1000+ combinaisons | §001 | `2025-09-07.md:36,50` |
| Couverture sémantique | **66.7 % → 71.7 %** | avant/après les 9 dhātu | §001 | `:50` |
| Rendement du 10e dhātu | **Δ = 0 %** | plateau | §001 | `:50` |
| Distances cosinus | EXIST⊆RELATE **0.248** ; COMM⊆EVAL **0.108** ; DECIDE⊆EVAL **0.052** ; EXIST∩FLOW **0.762** ; EXIST∩ITER **0.709** | espace 9D | §003 | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:17-23` |
| CPU baseline | **5 764 texts/sec** | Xeon E5-2650 | §004 | `:102` |
| GPU RX 480 | **69 168 texts/sec**, speedup **12×** | Polaris, 5.83 TFLOPS FP32 | §004 | `:34-35,103-104` |
| Précision de format | **99.8 %** (RGBA32F) vs **89.2 %** (INT32) | float vs integer | §004 | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md:33` |
| Débit géométrique | **~556k relations/sec** ; **45M+** tests | pipeline | §004 | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:41,105` |
| Précision de classification | inclusion **99.2 %**, exclusion **97.8 %**, égalité **99.5 %**, confiance **94.3 %** | — | §005 | `:108-111` |
| Langues testées | **20** | « universalité confirmée » | §006 | `:81` |
| Corpus | **478 documents** : en **256** (54 %), es **68** (14 %), de **48** (10 %), fr **38** (8 %), ru **14** (3 %) | `real_corpus_analysis.db` | §008 | `rapport_rattrapage_20250920.md:33-38` |
| Atomes / patterns / qualité | **2 654** atomes (top : the, and, for, tha, thi) ; **108** patterns ; **~93.6 %** | `real_dhatu_analysis.db` | §008 | `:41-48` |
| Santé workspace | **25 % (critique)** | `health_check.py` | §009 | `JOURNAL_MISSION_AUTONOMIE_20250920.md:25` |
| Violations de discipline | **29 fichiers racine** (+480 % vs règle 5) ; **61 dossiers racine** (+300 % vs ~15) | audit 11 nov. | §009 | `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:36-37` |
| Sous-utilisation | CPU **~8-16 %** (84 % gaspillé), RAM **~11 %** (89 %), GPU **90 %** du potentiel perdu | 15+ processus Python | §010 | `rapport_rattrapage_20250920.md:57-59` |
| Processus critique | PID **250678**, **97-102 % CPU** ; 3 dashboards inactifs (ports 8081-8085) | — | §010 | `:20,68` |
| Objectifs d'optimisation | **82k → 400k+ atomes/min** ; CPU 16 % → **90 %** ; ROI **5×** ; **2-3 h** estimées | plan d'action | §010 | `:64,129-132` |
| Modèles émotionnels | Panksepp **9.0** vs Ekman **8.14**, Russell **7.71** | 9 modèles | §011 | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:19` |
| Concepts FEEL transformés | **12** (AMOUR→CARE+RELAT+EXIST, JOIE→PLAY+CREAT+EXIST) | — | §011 | `:23-24` |
| Total dhātu | **13** (7 Panksepp + 6 fonctionnels) | « Miller 7±2 » | §011 | `:39,66-67` |
| Scores | migration **1.000**, concepts critiques **0.980**, créativité **1.000**, cohérence **0.952**, composabilité **0.835**, overall **0.961** | 28 sept. | §011 | `:71-77` |
| Combinaisons émotionnelles | **91**, dont **83.5 %** valides ; FEAR↔SEEK **0.72**, LUST↔GRIEF **0.55**, RAGE↔CARE **0.47** ; 6 antagonismes (1 fort) | — | §012 | `:43-50` |
| Zone créative | **0.3-0.5** ; **85 %** de potentiel créatif revendiqué | oxymores | §013 | `:54,60` |
| Conformité copilotage | **75.0 %**, 2 violations | 28 sept. | §014 | `:105-109` |
| Travail perdu | **5+ jours** (8-10 nov.) | coupure de courant 11 nov. | §015 | `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:16-18` |
| Fichiers récupérés / code survivant | **2** fichiers (259, 315 l.) ; **31** scripts Python (815 KB) ; **228 GB** Wikipedia (65 + 163), 5 langues | submodule research | §015/§018 | `:27-31` ; `JOURNAL_AUTO_2025-11-11_hauru.md:294-295` |
| Nettoyage racine | **28 → 1** fichier ; **156 M** libérés | 11 nov. | §017/§018 | `JOURNAL_AUTO_2025-11-11_hauru.md:158,296` |
| Dossiers racine | **59 → 17 (−71 %)** → **15 (−75 %)** → **14 (−76 %)** | cible ≤15 puis 12 | §019/§021/§025 | `JOURNAL_AUTO_2025-11-12_hauru.md:12` ; `JOURNAL_AUTO_2025-11-13_hauru.md:410` |
| Sous-modules | **3 → 12 actifs** ; **12/14 (86 %)** | 2 manquants (réseau) | §020 | `JOURNAL_AUTO_2025-11-12_hauru.md:104293,104505` |
| Cohérence projet | **17 % → 47 %** | hooks dans 12 sous-modules | §022 | `:104589` |
| Google Takeout | **51 GB** | doc cloud | §024 | `:104893` |
| Avancement réorganisation | **5/7** tâches ; global ~**70 %** ; nettoyage code parent **10 %** | — | §021/§024 | `:104505,104866` |
| Formats vidéo | **5** (MP4, MOV, WebM, MKV, AVI) | décomposeur | §026 | `JOURNAL_AUTO_2025-11-13_hauru.md:14-19` |
| Tests vidéo avancé | **3/3** ; **~400 LOC** | VINT + `stss` | §027 | `:666-670` |
| Tests audio | **5/5** ; unicité **<1 %** ; score **1.0** (identiques) ; SNR **20 dB** ; WAV 1000 ms @ **44.1 kHz** ; compression **10-40 %** | v0.3.0 | §028 | `:962-982` |
| Workflows désactivés | **27/29** | CodeQL + minimal-status seuls actifs | §030 | `:1095-1096` |
| Clone Colab Lite | **95 % plus rapide** | sparse checkout | §038 | `JOURNAL_AUTO_2025-12-24_hauru.md:332` |
| Corpus E1 annoncé | **450 fichiers, 46 MB** | avant correctif | §039 | `:368` |
| **E1 phase 1 — STRUCTURE ANALYSIS** | `pass` ; **100 fichiers** ; **0.00562 MB** (≈ **56 octets/fichier**) | corpus réellement traité | §042 | `outputs/e1_results.json` (commit `7d9700ac`) |
| **E1 phase 2 — INTEGRITY HASHING** | `pass` ; **50 fichiers** ; **0.00266 MB** (≈ **53 octets/fichier**) | idem | §042 | idem |
| E1 phases 3-4 | `pass` (DECOMPOSITION TIMING, VALIDATION) | aucune métrique enregistrée | §042 | idem |
| Verdict E1 | `hypothesis_verified = True` ; `overall_status = ✅ PASS` | intitulé du commit : « hypothesis VERIFIED: FORMAT-SEMANTIC UNIVERSALITY ✅ » | §042 | `JOURNAL_AUTO_2025-12-24_hauru.md:752` |
| Programme Q1 2026 | **5 expériences**, **7 workflows (E1-E5 + hub + reporting)** | sous-module research | §037 | `:262-290` |

---

## 5. Décisions et renversements

**Décisions tenues**

| # | Décision | Justification | Acte |
|---|---|---|---|
| D1 | Fixer l'inventaire à **9 dhātu** (V9) | plateau : Δ=0 % au 10e | `2025-09-07.md:50-51` |
| D2 | Relations dhātu **géométriques** et non discrètes | mesure automatique des relations | `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:5-11` |
| D3 | **Journalisation = priorité #1** ; « la traçabilité > le code » | 5 jours perdus ; « Nos discussions sont plus importantes que le produit lui-même » | `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:42-45` |
| D4 | Hooks + snapshots + backups, **100 % automatiques** | « pas de dépendance volonté humaine » | `:175-179` |
| D5 | Cible **≤15 dossiers racine**, à terme **12**, 0 code parent | 61 dossiers observés | `JOURNAL_AUTO_2025-11-12_hauru.md:104422-104460` |
| D6 | Architecture **100 % sous-modules** (12/14) | alléger le parent ; 230 GB → 2 GB annoncés | `:104291-104300` |
| D7 | Remplacer `FEEL` par **7 dhātu Panksepp** | limites du FEEL générique (ambiguïtés du 27 sept.) | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:12,64` |
| D8 | Stratégie **hybride local/distant** (Colab, Git sans SSH) | « zéro SSH fragile » ; GPU local non saturé | `JOURNAL_AUTO_2025-11-13_hauru.md:1197-1200` |
| D9 | Utiliser **Solution 1 (tunnel) ET 2 (daemon)** | debug interactif + batch asynchrone | `:1461-1465` |

**Décisions annulées ou renversées**

| # | Décision initiale | Renversement | Raison | Acte |
|---|---|---|---|---|
| R1 | E1 exécuté par un **exécuteur Colab dédié** (`e1_colab_runner.py` 433 l., `e1_launcher.sh` 294 l.) | fichiers **supprimés 4 minutes plus tard** | rebascule sur le daemon `experiments.json` | `JOURNAL_AUTO_2025-12-24_hauru.md:364-370` → `:658-676` |
| R2 | Workflow de compression asynchrone actif sur `push` | désactivé | « Infrastructure Colab Pro not yet implemented », erreur YAML, `pending_compression/` absent | `JOURNAL_AUTO_2025-11-13_hauru.md:1039-1052` |
| R3 | Tous les workflows CI actifs | **27/29 désactivés** | dépendances manquantes | `:1091-1098` |
| R4 | Nettoyage racine **28 → 1** fichier | retour à 29 fichiers puis 59 dossiers | la règle est re-violée entre le 11 et le 12 nov. | `JOURNAL_AUTO_2025-11-11_hauru.md:158` vs `JOURNAL_AUTO_2025-11-12_hauru.md:12` |
| R5 | `FEEL` (√spṛś) atome unique | **disparaît** au profit de 7 atomes | ambiguïté sémantique | `2025-09-07.md:48` vs `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:64` |
| R6 | `panini-fs-web-ui` à la racine | migré dans le sous-module Panini-FS | cohésion UI/backend, versionnage unifié | `JOURNAL_AUTO_2025-11-13_hauru.md:216-227` |
| R7 | Charger le **corpus réel** (450 fichiers, 46 MB) | génération auto d'un corpus minimal | compatibilité Colab ; corpus réellement traité : 100 fichiers / 0.00562 MB | `JOURNAL_AUTO_2025-12-24_hauru.md:368` → `:722-736` |
| R8 | `sauvegarde_projets_reels_20251014_172503` conservée | archivée en `legacy/backups/` | duplicata exact (`172522`) | `JOURNAL_AUTO_2025-11-11_hauru.md:290-298` |

---

## 6. Artefacts produits

| Chemin | Rôle |
|---|---|
| `dhatu_set_optimizer.py` | optimisation combinatoire du jeu de dhātu (`2025-09-07.md:36`) |
| `tech/dhatu_geometric_simple.py`, `tech/dhatu_geometric_pipeline.cpp`, `tech/shaders/dhatu_geometric_relations.glsl` | analyseur Python, pipeline C++/GPU (textures 3D RGBA32F, `glDispatchCompute`), compute shader OpenGL 4.6 (`JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md:132-134`) |
| `.git/hooks/post-commit`, `tools/snapshot_auto.sh`, `tools/backup_copilot_discussions.sh`, `tools/start_session.sh`, `tools/end_session.sh` | journalisation automatique (`JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:227,263,327` ; `JOURNAL_AUTO_2025-11-11_hauru.md:25-27`) |
| `tools/add_submodules.sh` | intégration des sous-modules (`JOURNAL_AUTO_2025-11-12_hauru.md:104317`) |
| `utils/gpu_mock.py` (300+ l.), `tools/colab_daemon_setup.py` (400+ l.), `notebooks/colab_gpu_daemon.ipynb`, `notebooks/colab_vscode_tunnel.ipynb` (13 cellules) | développement local CPU / exécution GPU distante (`JOURNAL_AUTO_2025-11-13_hauru.md:1207-1208,1441`) |
| `experiments/e1_format_decomposition.py` (370 l.), `experiments/benchmark_audio_fingerprinting.py` (279 l.), `experiments/debug_gpu_example.py` (271 l.), `experiments.json` | expériences pilotées par le daemon (`JOURNAL_AUTO_2025-12-24_hauru.md:646` ; `JOURNAL_AUTO_2025-11-13_hauru.md:1374`) |
| `tests/test_audio_fingerprinting.py` (279 l.) | 5 tests audio (`JOURNAL_AUTO_2025-11-13_hauru.md:983`) |
| `copilotage/utilities/tools/` (SystemTools, DatabaseTools, WebTools, AnalyticsTools, ReportingTools) ; `health_check.py` ; `real_corpus_analysis.db` ; `real_dhatu_analysis.db` | outils d'efficacité (4/5 utilisés) ; diagnostic santé ; bases corpus/atomes (`session_onboarding_ecosysteme_20250920.md:53-58` ; `JOURNAL_MISSION_AUTONOMIE_20250920.md:25` ; `rapport_rattrapage_20250920.md:32,40`) |
| `RESUME_SESSION_RECHERCHE_20250907.md` ; `tech/RX480_PRECISION_ANALYSIS.md`, `tech/DHATU_GEOMETRIC_RELATIONS.md`, `tech/DHATU_GEOMETRY_OPENCOLAB_STRATEGY.md`, `tech/OPPORTUNITE_GPU_IMMEDIAT.md` | documentation dhātu/géométrie/GPU (`JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:45-57`) |
| `research/semantic-primitives/docs/PANINI_VS_NSM_COMPARISON.md` (259 l.), `research/panini-fs/docs/DHATUS_INVENTORY.md` (315 l.) | seuls fichiers récupérés du 8 nov. : comparaison NSM, inventaire de 60+ dhātus |
| `copilotage/journal/JOURNAL_AUTO_<date>_hauru.md` ; `copilotage/snapshots/snapshot_*` (15+/jour) | journaux et snapshots horaires automatiques (`JOURNAL_AUTO_2025-11-11_hauru.md:240`) |
| `docs/rapports/` : `REORGANISATION_PROJET_2025-11-12.md`, `SYNTHESE_ARCHITECTURE_SUBMODULES_2025-11-12.md`, `PLAN_NETTOYAGE_PARENT_2025-11-12.md`, `INVENTAIRE_REPOS_SUBMODULES_2025-11-12.md`, `VERIFICATION_PANLANG_CONSOLIDATION_2025-11-12.md`, `ANALYSE_PANINI_FS_WEB_UI_2025-11-12.md`, `AUDIT_DISCIPLINE_2025-11-11.md`, `INVENTAIRE_CODE_FONCTIONNEL_2025-11-11.md`, `SYSTEME_JOURNALISATION_INSTALLATION_2025-11-11.md`, `GOOGLE_TAKEOUT_DOWNLOAD_2025-11-12.md` | rapports de réorganisation, audit (29 violations), inventaire (31 fichiers), installation journalisation |
| `docs/architecture/ASYNC_SEMANTIC_COMPRESSION_PIPELINE.md` (620 l.) | pipeline Local → GitHub → Colab Pro → Google One |
| `docs/guides/` : `CHUNKER_API.md`, `COLAB_PRO_SETUP.md`, `GITHUB_ACTIONS_SETUP.md`, `RECONSTRUCTION_RECIPES.md`, `AUDIO_FINGERPRINTING.md` (415 l.) ; `docs/infrastructure/DEBUG_GPU_GUIDE.md` (390 l.), `SOLUTION_COMPARISON.md` (309 l.) | guides techniques v0.2.1/v0.3.0 ; debugging Colab ; arbitrage tunnel/daemon |
| `E1_COLAB_SETUP.md`, `E1_QUICK_START.md`, `E1_STATUS_DASHBOARD.md`, `E1_INDEX.md`, `E1_COMPLETION_REPORT.md`, `README_E1_COLAB.md` ; `outputs/e1_results.json` (319 l.) | infrastructure et résultats E1 (5 docs supprimées au commit `9568c155`) |
| `copilotage/knowledge/ESSENCE_PANINIFS.md`, `RESSOURCES_CLOUD_DISPONIBLES.md` (185 l.) | contexte et ressources cloud |
| `docs/panini/references/cache/*.pdf` | 8 références : brown_2020, deletang_2024, kolmogorov_1965, mikolov_2013, rissanen_1978, shannon_1948, vaswani_2017, zadeh_1965 |

---

## 7. Vocabulaire introduit / abandonné

| Terme | Statut | Sens / devenir | Source |
|---|---|---|---|
| **dhātu** | introduit (fondation) | racine sanskrite transposée en primitive sémantique | `2025-09-07.md:16-21` |
| **V9**, **PaniniFS/Panini-FS**, **espace 9D / distance cosinus** (seuils inclusion <0.3, exclusion >0.7, égalité <0.1) | introduits | vocabulaire d'atomes ; système d'extraction ; métrique de similarité | `:51` ; `:14` ; `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:5-27` |
| **PanLang** | introduit puis réorganisé | langage de primitives ; 21 dossiers → `research/panlang/` | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:84` ; `JOURNAL_AUTO_2025-11-12_hauru.md:14` |
| **7 dhātu Panksepp** (SEEK, RAGE, FEAR, LUST, CARE, GRIEF, PLAY) | introduits | remplacent FEEL | `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:65` |
| **FEEL** (√spṛś) | **abandonné** | remplacé par 7 atomes spécialisés | `2025-09-07.md:48` → `…_PANKSEPP_20250928.md:64` |
| **oxymore émotionnel**, **zone créative 0.3-0.5** | introduits | composition d'antagonismes gérables | `…_PANKSEPP_20250928.md:52-55` |
| **journalisation infaillible** | introduit | système 100 % automatique | `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:171` |
| **H₀**, **V14**, **V_OPT**, **triangle irréductible ÊTRE/DIFFÉRENCE/RAPPORT**, **NIPADa** (orthographe « NIPADa » / « NIPADA » instable) | introduits (annoncés) | hypothèse principale ; 14 primitives ; solveur de calibrage ; nœud spencer-brownien ; nom du programme | `2025-09-07.md:88-91` ; `:186` ; `:132` ; `:177` ; `:4,126,144` |
| **chunking sémantique**, **compression sémantique asynchrone**, **bit-perfect via SHA-256 + recipes** | introduits | pipeline de compression | `JOURNAL_AUTO_2025-11-12_hauru.md:104824-104828` |
| **audio fingerprinting / carte de constellation**, **index inversé O(1)**, **Jaccard similarity** | introduits | identification audio | `JOURNAL_AUTO_2025-11-13_hauru.md:957-970` |
| **Solution 1 (Tunnel)** / **Solution 2 (Daemon)**, **Colab Lite**, **sparse checkout**, **gpu_mock** | introduits | exécution GPU distante | `:1203` ; `JOURNAL_AUTO_2025-12-24_hauru.md:332` |
| **E1…E5**, **hub**, **reporting**, **FORMAT-SEMANTIC UNIVERSALITY** | introduits | programme d'expériences Q1 2026 ; intitulé de l'hypothèse E1 | `JOURNAL_AUTO_2025-12-24_hauru.md:288,752` |
| **« pré-NIPADa »** | introduit (rétrospectivement) | période sept. 2025 → 21 avr. 2026 | `2025-09-07.md:221` |
| **Characteristica Universalis**, **numérotation de Gödel**, **logique trivaluée/floue** | introduits (annoncés, hors périmètre) | socle du pivot d'avril 2026 | `:149-201` |
| **OntoWave** | hors projet (mentionné comme travail parallèle du 8 nov.) | fixes PlantUML, markdown-it | `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:74-77` |

---

## 9. Contradictions ou tensions repérées

1. **Datation impossible de `…_20250119.md`** : en-tête « 19 Janvier 2025 » (`:2`) pour une session décrite identiquement dans le fichier du 19 sept. 2025 et portant le même commit `30916a2`. Traités ici comme **une seule session** ; la source ne tranche pas.
2. **La « performance validée » ne l'est pas** : la page annonce « Métriques de succès — Performance Validée » (`…_20250919.md:99-104`) alors qu'elle liste « Validation performance 69k texts/sec » comme étape à venir (`:91`). Le même chiffre est projection, cible et acquis selon les lignes : 69 168 texts/sec et 12× sont **conjecturés**.
3. **Le même lot de mesures est recopié sans nouvelle expérience** : 0.248 / 0.108 / 0.762 en `…_20250119.md:15-17` et `…_20250919.md:17-22` ; `2025-09-07.md:77-80` y ajoute DECIDE⊆EVAL = 0.052 absent du premier. Le nombre de relations mesurées n'est jamais donné ; les 20 langues « validées » (§006) n'ont aucune table.
4. **Distances incohérentes** : DECIDE⊆EVAL = 0.052 est classé **inclusion** (`< 0.3`, `:19`) *et* **égalité** (`< 0.1`, `:26`) avec deux interprétations différentes (« Décision implique évaluation » / « Évaluation ≈ Décision cognitive »).
5. **« 45M+ geometric tests » vs « ~556k relations/sec »** : aucune durée, aucun corpus de 45M de relations décrit — les deux valeurs ne recoupent pas.
6. **E1 « universalité format-sémantique » repose sur un corpus minuscule** : infrastructure annonçant « 450 files, 46MB » (`JOURNAL_AUTO_2025-12-24_hauru.md:368`), puis génération auto d'un **corpus minimal** (`:722`). Résultat effectif : **100 fichiers / 0.00562 MB ≈ 56 octets par fichier**, 50 fichiers échantillonnés / 0.00266 MB. Les phases 3 et 4 ne consignent **aucune valeur de test**. À traiter comme **conjecture non étayée**, pas comme découverte.
7. **Contradiction de datation FEEL/Panksepp** : 28 sept. 2025 selon son propre rapport (`:3`), déc. 2025 selon `2025-09-07.md:120`.
8. **Promesses non tenues** : (a) `nsm_to_panlang_mapper.py` « Action requise » le 8 nov. (`JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:59`) puis « Recréer » le 11 nov. (`:525`) — jamais produit ; (b) sur 6 items de checklist « Immédiat », **1 seul coché** (`:357-362`), tous les jalons 24 h et semaine décochés (`:364-378`) ; (c) cron de snapshot `0 * * * *` reporté (`:319-323`, `:461`) puis seulement « Ajouté » (`JOURNAL_AUTO_2025-11-11_hauru.md:165`), sans preuve d'activation ; (d) benchmarks CPU vs GPU et tests corpus réels annoncés le 19 sept. (`…_20250919.md:143,146-148`) jamais exécutés ; (e) benchmark audio Colab (100 fichiers) : résultats attendus annoncés (`JOURNAL_AUTO_2025-11-13_hauru.md:1379-1381`), **aucune sortie** ensuite ; (f) objectifs du 20 sept. (400k+ atomes/min, 90 % CPU, ROI 5×) jamais remesurés.
9. **Deux scores de discipline contradictoires la même semaine** : 29 fichiers + 61 dossiers racine (audit, `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md:36-37`) ; « 28 → 1 fichiers » le même jour (`JOURNAL_AUTO_2025-11-11_hauru.md:158`) ; 59 dossiers le 12 nov. La même grandeur vaut 61, 28 et 59 sans périmètre de comptage explicité.
10. **Trois valeurs pour les sous-modules** : « 12/14 intégrés » (`JOURNAL_AUTO_2025-11-12_hauru.md:104293`), « 12 actifs » (`:104890`), puis « 3 → 12 » et « 12 → 14 » (`JOURNAL_AUTO_2025-11-13_hauru.md:340,413`). Statut des 2 modules « problèmes réseau » jamais clos.
11. **« 84 % de ressources gaspillées »** est repris quatre fois (`JOURNAL_MISSION_AUTONOMIE_20250920.md:31` ; `rapport_rattrapage_20250920.md:12,58,124` ; `session_onboarding_ecosysteme_20250920.md:137`) à partir d'une seule observation instantanée (« CPU ~8-16 % utilisé ») sur une machine exécutant par ailleurs un processus à 97-102 % CPU.
12. **Conformité copilotage 75 % vs 95 %** (`RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:105` vs `JOURNAL_MISSION_AUTONOMIE_20250920.md:54`) : aucune grille commune, donc non comparables.
13. **« Miller 7±2 » obtenu par réduction** : la conformité est revendiquée (`…_PANKSEPP_20250928.md:67`) alors que l'utilisateur signalait que « Panksepp allait jusqu'à 11 systèmes » (`:13`) — la réduction n'est pas discutée comme perte.
14. **Portée du mot « NIPADa »** : #1 se présente comme une entrée datée « 2025-09-07 » (`:1`) alors qu'il est rédigé en mai 2026 (`:3`). S'y appuyer seul confondrait **date de rédaction** et **date des faits** — d'où le marquage « annoncé, hors périmètre » au §2.

---

## 10. Synthèse en 15 lignes

1. Périmètre : 14 fichiers (114 968 lignes au total, dont 110 504 pour les deux journaux automatiques volumineux `JOURNAL_AUTO_2025-11-11_hauru.md` et `JOURNAL_AUTO_2025-11-12_hauru.md`, soit ≈ 4 464 lignes de prose), **61 commits** journalisés automatiquement, tous sur `hauru`.
2. Ouvre sur un résultat quantitatif net : **9 dhātu** suffisent, couverture **66.7 % → 71.7 %**, 10e atome **Δ=0 %** (`2025-09-07.md:50`).
3. Puis une hypothèse géométrique : relations dhātu = distances cosinus en 9D, seuils inclusifs <0.3 / exclusifs >0.7 — **six valeurs seulement**, recopiées d'un fichier à l'autre sans réplication.
4. Le GPU RX 480 (5.83 TFLOPS) est convoqué pour passer de 5 764 à **69 168 texts/sec (12×)** : chiffre resté **projection** alors qu'il est présenté comme validé.
5. Le 20 sept. 2025 livrent les premiers chiffres réels : **478 documents** multilingues, **2 654 atomes**, **108 patterns**, qualité ~93.6 % — et le constat d'une machine sous-employée (84 % CPU, 89 % RAM, 90 % GPU) avec un workspace à **25 % de santé**.
6. Le 28 sept., `FEEL` est démembré en **7 dhātu Panksepp** + 6 fonctionnels = **13** ; score global revendiqué **0.961** ; découverte incidente de la zone créative d'antagonisme **0.3-0.5**.
7. Le 11 nov., une panne coûte **5+ jours** de travail et déclenche la décision la plus durable du périmètre : « la traçabilité > le code », journalisation automatique obligatoire.
8. Les 11-13 nov. sont une séquence architecturale : racine **59 → 17 → 15 → 14**, **3 → 12 sous-modules**, Wikipedia 228 GB externalisé, cohérence 17 % → 47 %.
9. Fin nov., déplacement vers les formats : vidéo (5 formats, VINT/keyframes 3/3), puis audio fingerprinting « Shazam-like » (5/5, compression 10-40 %).
10. L'infrastructure GPU bascule vers Colab Pro avec deux stratégies concurrentes (tunnel/daemon) et **27/29 workflows CI désactivés**.
11. Le 24 déc., E1 « FORMAT_DECOMPOSITION » conclut `hypothesis_verified = True` / « FORMAT-SEMANTIC UNIVERSALITY ✅ ».
12. **Mais la conclusion ne résiste pas à ses propres chiffres** : 100 fichiers pour 0.00562 MB (~56 octets/fichier) après génération d'un corpus de secours — tension majeure du périmètre.
13. Le registre §2 recense **22 entrées théoriques** présentes : **11 adoptées ou mesurées**, **5 rejetées ou rétrogradées au rang d'étalon**, **6 annoncées** pour avril 2026 (Leibniz, Gödel, Spencer-Brown, Łukasiewicz, Zadeh, filiation V14).
14. Les théories souvent associées à NIPADa (Peirce, Bergson, Whitehead, Rovelli, Grassmann, Cayley-Dickson, Yoneda, von Foerster, Kant, Hegel, théorie des catégories) sont **totalement absentes** des journaux de cette période.
15. Ce qui passe à la suite : un vocabulaire (dhātu, V9, PanLang, H₀, V_OPT), des chiffres fragiles, 478 documents de corpus, un graphe de transmission encore **« embryonnaire »** (`2025-09-07.md:131`) et un système de journalisation qui, lui, a tenu.
