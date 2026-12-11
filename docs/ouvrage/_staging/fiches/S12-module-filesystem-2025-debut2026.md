# FICHE — Module `filesystem` (Panini-FS) : genèse du pipeline sémantique, couche de concepts, atomes ABS/ENT/QUAL, WSD et sérialisation (2025-09-02 → 2026-02-19)

Périmètre : `modules/core/filesystem/Copilotage/journal/`, **20 journaux**, 2025-09-02 → 2026-02-19.
Gabarit : `docs/ouvrage/_staging/README.md` (sections 0, 1, 2, 4, 5, 6, 7, 9, 10).

**Convention de citation** (chemins exacts déclarés une fois, abrégés ensuite) :

- `J/<fichier>` = `modules/core/filesystem/Copilotage/journal/<fichier>`
- `S/<fichier>` = `modules/core/filesystem/SANDBOX/dolt-concept-store/<fichier>`
- Les chemins **relatifs** des §5/§6/§7 (`scripts/`, `e2e/`, `cleanup/`, `Copilotage/`, `.github/`, `src/`, `web-ui/`, `experiments/`) sont relatifs à la **racine du module** `modules/core/filesystem/` (vérifié : ces répertoires y existent tous).

---

## 0. Identité de session

| Fichier source dépouillé (`J/…`) | Lignes | Nature | Date revendiquée par le fichier |
|---|---:|---|---|
| `2025-09-02-reconstitue-copilotage-ci.md` | 54 | reconstitué depuis `git log` | 2025-09-02 |
| `2025-09-03-reconstitue-pages-mkdocs-massif.md` | 70 | reconstitué | 2025-09-03 |
| `2025-09-04-reconstitue-ontowave-playwright-dhatu.md` | 63 | reconstitué | 2025-09-04 |
| `2025-09-05-reconstitue-ontowave-submodule.md` | 51 | reconstitué | 2025-09-05 |
| `2025-09-06-reconstitue-cleanup-3-phases.md` | 61 | reconstitué | 2025-09-06 |
| `2025-11-12-reconstitue-journalisation-reorg.md` | 47 | reconstitué | 2025-11-12 |
| `2025-11-13-reconstitue-video-audio-v020.md` | 60 | reconstitué | 2025-11-13 |
| `2026-02-16-reconstitue-dolt-concept-store.md` | 48 | reconstitué | 2026-02-16 |
| `2026-02-17-reconstitue-pipeline-semantique-complet.md` | 98 | reconstitué | 2026-02-17 |
| `2026-02-18-hauru-session-atoms-abs.md` | 121 | **journal de session live** | 2026-02-18 (début 15:27:24−05:00, `:5`) |
| `2026-02-18-hauru-v23-concept-revision.md` | 82 | journal de version live | 2026-02-18 |
| `2026-02-18-hauru-v24-abs-activation.md` | 90 | journal de version live | 2026-02-18 (Phase 36, `:3`) |
| `2026-02-18-reconstitue-seven-layers-100pct.md` | 56 | reconstitué (commits) | 2026-02-18 |
| `2026-02-19-hauru-doltdb-optimization.md` | 117 | journal de version live | 2026-02-19 (commit « à venir », `:5`) |
| `2026-02-19-hauru-experiment-registry.md` | 444 | journal composite, **§1→§14** | 2026-02-19 (+ §14 horodaté ~22:00 UTC, `:373`) |
| `2026-02-19-hauru-gutenberg-corpus-ingestion.md` | 128 | journal d'exécution | 2026-02-19 **16:40–17:32 EST** (`:3`) |
| `2026-02-19-hauru-v26-qual-atoms.md` | 117 | journal de version live | 2026-02-19 |
| `2026-02-19-hauru-v27-wsd-structural-ops.md` | 98 | journal de version live | 2026-02-19 (durée ~45 min, `:6`) |
| `2026-02-19-hauru-v40-v41-text-media-bridge.md` | 132 | journal de version live | 2026-02-19 |
| `2026-02-19-hauru-v42-semantic-serializer.md` | 117 | journal de version live | 2026-02-19 |

**Total : 2 054 lignes dépouillées intégralement.**

### Signaux de datation à ne pas manquer

- **Partage à parts égales : 10 journaux reconstitués** rétrospectivement depuis `git log` le 2026-02-18 (2025-09-02 → 2026-02-17, plus `2026-02-18-reconstitue-seven-layers-100pct.md`) **et 10 journaux de session/version écrits en direct** (2026-02-18 ×3, 2026-02-19 ×7). Les reconstitués ne portent pas de réflexion en temps réel mais des faits enregistrés, et l'avertissement est explicite (`J/2025-09-02-…:4`, `:7-8` ; `J/2026-02-17-…:4`). Le compte interne du registre le confirme : « 11 fichiers journal (1 session + 10 reconstitués) » au 2026-02-18 (`J/2026-02-19-hauru-experiment-registry.md:156`). Un seul cas mixte : `J/2025-11-12-…:8` et `J/2025-11-13-…:8` signalent l'existence d'un **journal automatique partiel** `copilotage/journal/JOURNAL_AUTO_<date>_hauru.md` en plus du reconstitué.
- Le journal du 2026-02-18 se **dédouble** : `J/2026-02-18-reconstitue-seven-layers-100pct.md:7-9` déclare couvrir les *commits Git* du 18 et renvoyer la session interactive à `J/2026-02-18-hauru-session-atoms-abs.md`. Deux régimes d'écriture coexistent donc le même jour (auto/reconstitué vs manuel/live).
- Le 2026-02-18 comporte **trois** journaux de version successifs (session, v2.3, v2.4) et le 2026-02-19 **sept** (optimisation DoltDB, registre §1-14, ingestion Gutenberg, v2.6, v2.7, v4.0-v4.1, v4.2) : le fichier daté d'un jour agrège des séquences distinctes.
- **Machines** : `totoro` pour tout septembre 2025 (`J/2025-09-02-…:3` → `J/2025-09-06-…:3`), puis `hauru` à partir du 2025-11-12 (`J/2025-11-12-…:3`), décrit comme Intel Xeon E5-2650, 8c/16t, 62 GB RAM (`J/2026-02-19-hauru-v26-qual-atoms.md:3`). Le 2025-11-12 note le « premier commit depuis hauru (nouveau host) » (`:15`).
- **Deux trous annoncés** : « Pause de ~2 mois (aucun commit entre sept 6 et nov 12) » (`J/2025-09-06-…:60`) et « Pause de ~3 mois (aucun commit entre nov 13 et fév 16) » (`J/2025-11-13-…:59`). Le 2026-02-17 qualifie la reprise de « journée la plus dense du projet : 15 commits » (`:13`) — confirmé par `git log` (15 commits le 2026-02-17).
- **Agent** : jusqu'au 2026-02-16 les commits sont de Stéphane Denis ; le 2026-02-16 marque le « premier commit dont l'auteur Git est “Copilot” » (`J/2026-02-16-…:32`). À partir du 2026-02-18, l'agent est identifié nommément : « GitHub Copilot (Claude Opus 4.6) » (`J/2026-02-18-hauru-session-atoms-abs.md:4`).

### Commits / PR cités (recensement)

| Date | Références citées | Source |
|---|---|---|
| 2025-09-02 | **PR #52** (workflows CI copilotage, owner-labeler, sous-module `copilotage/shared`) | `J/2025-09-02-…:20`, `:25`, `:30`, `:48` |
| 2025-09-03 | **24 commits** revendiqués ; **PR #72** (stabilité terminaux) | `J/2025-09-03-…:13`, `:45` |
| 2025-09-04 | **#75** (Dhātu v0.1) | `J/2025-09-04-…:18` |
| 2025-09-06 | **PR #77, #78, #79, #80** — « toutes mergées » | `J/2025-09-06-…:19`, `:28`, `:33`, `:38`, `:54` |
| 2025-11-13 | tags **v0.2.0 → v0.2.2** | `J/2025-11-13-…:15`, `:54` |
| 2026-02-16 | **PR #88** | `J/2026-02-16-…:14`, `:43` |
| 2026-02-17 | **15 commits** (aucun hash) | `J/2026-02-17-…:13` |
| 2026-02-18 | **`0a52283`** (7 atomes ABS, cité dans le journal v2.3) ; commit message cité en clair « feat: 100% paragraph coverage — 0 orphans remaining (87→0) » | `J/2026-02-18-hauru-v23-…:8` ; `J/2026-02-18-reconstitue-seven-layers-100pct.md:34` |
| 2026-02-19 | **`8691188`** (commit consolidé session 18+19 : 16 fichiers, +2 229 lignes) ; HEAD Dolt **`hdc7787s`** ; optimisation DoltDB « commit à venir » | `J/2026-02-19-hauru-experiment-registry.md:313`, `:288` ; `J/2026-02-19-hauru-doltdb-optimization.md:5` |

Volume de référence revendiqué : « **494 commits dans Panini-FS** » au 2026-02-19 (`J/2026-02-19-hauru-experiment-registry.md:162`, `:269`). (Contrôle sur l'arbre courant : `git rev-list HEAD --count` = **472**, `--all` = **571** — voir §9.)

### Hors périmètre mais nécessaire au cadrage

Le dossier `J/` contient **62 journaux au total** : les **20 du périmètre** (plus haut) et **42 autres, tous postérieurs** (de `2026-02-19-hauru-v43-exotic-languages-cjk-cyrillic.md` à `2026-04-13-hauru-workflow-codeql-dispatch-validation.md`), auxquels s'ajoute `J/INDEX.md` (102 lignes, généré le 2026-03-06T22:42:35Z). Ces fichiers **ne sont pas dépouillés ici** ; `J/INDEX.md` n'est utilisé qu'en §2 (colonne « devient quoi plus tard »), où cela est signalé.

---

## 1. Fil chronologique dense

Format : `§NNN | intent | décision | résultat chiffré | verdict | commit`.

### A. Septembre 2025 — totoro : gouvernail documentaire et CI (avant toute sémantique)

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| §001 | Automatiser le copilotage et tracer les journaux dans les PR | 4 workflows : `copilotage-journal-check.yml`, `copilotage-journal-index.yml`, `owner-labeler.yml`, `validate-agent-session.yml` + `copilotage/config.yml` + sous-module `copilotage/shared` | — | **ACCEPTÉ** | PR #52 (`J/2025-09-02-…:20-33`) |
| §002 | Distinguer PR humaines vs PR d'agents | `owner-labeler.yml` par « labels de provenance » | — | **ACCEPTÉ** | `J/2025-09-02-…:25-28` |
| §003 | Migrer la doc vers GitHub Pages | Abandon de tous les workflows **Peaceiris** legacy → `actions/deploy-pages` avec `build_type=workflow` ; suppression des `*.disabled` | 24 commits revendiqués | **ACCEPTÉ** | `J/2025-09-03-…:19-23`, `:13` |
| §004 | Intégrer le livre Leanpub au site | Wrappers FR/EN à includes relatifs, slug unifié `lecture-integrale` ; flux RSS RESEARCH + page HTML dynamique | — | **ACCEPTÉ** | `J/2025-09-03-…:25-33` |
| §005 | Nettoyage CI radical | Suppression `deploy-docs-auto.yml`, `auto-pr-merge`, tous `*.disabled`, workflows Peaceiris | « Ne reste que le Pages officiel » | **ACCEPTÉ (destructif)** | `J/2025-09-03-…:35-38` |
| §006 | Recherche sur la typologie **Dhātu v0.1** | Génération automatique + « mode autopilote » ; `experiments/dhatu/report.py`, `validator.py` | — | **ACCEPTÉ** | #75 (`J/2025-09-04-…:18-21`, `:47`) |
| §007 | Rebrand **mdwiki-next → OntoWave** | Renommage dossier, package et labels UI ; « SPA wiki sémantique » | — | **ACCEPTÉ** | `J/2025-09-04-…:29-32`, `:50` |
| §008 | Premiers tests e2e Playwright | `e2e/playwright.config.js`, `tests/smoke.spec.js`, `tests/research.spec.js` ; CI intégrée | `research/whats-new` et `feed.xml` → **200** | **ACCEPTÉ** | `J/2025-09-04-…:34-37`, `:55` |
| §009 | Unifier la doc multi-dépôts | OntoWave en sous-module `modules/ontowave-app` ; `scripts/aggregate_submodule_docs.py` + `generate_modules_docs_index.py` ; CI Pages initialise les sous-modules via HTTPS | — | **ACCEPTÉ** | `J/2025-09-05-…:18-31` |
| §010 | Grand nettoyage en 3 phases + triage auto | Externalisation `ECOSYSTEM/`, puis DevOps/publications/architecture/scaffolds, puis purge des MAJUSCULES ; label `[agent:auto]` | Backups horodatés `cleanup/backup_20250906_140652/` et `cleanup/backup_20250906_143516/` | **ACCEPTÉ** | #77/#78/#79/#80 (`J/2025-09-06-…:18-42`) |

### B. Novembre 2025 — hauru : journalisation automatique, réorg, PaniniFS v0.2.x

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| §011 | Reprendre après ~2 mois **et ne plus perdre la mémoire des décisions** | **Hooks Git** de journalisation automatique → `copilotage/journal/JOURNAL_AUTO_*.md` ; réorganisation de l'arborescence des modules ; ajout de `Cargo.toml` (Rust) au root | 1 commit (`git log` du jour = 1) | **ACCEPTÉ** | `J/2025-11-12-…:14-27` |
| §012 | PaniniFS core : vidéo & audio | v0.2.0 : chunking vidéo multi-format, extraction de **keyframes**, parsing **EBML Variable Integer** (Matroska/WebM), **fingerprinting audio « type Shazam »**, web UI de déduplication | **v0.2.0 puis v0.2.2 taggées** ; **25 workflows passés en `.disabled`** | **ACCEPTÉ** (mais CI neutralisée — voir §5) | `J/2025-11-13-…:19-42`, `:54` |

### C. 2026-02-16 → 2026-02-17 — le concept store Dolt et le pipeline sémantique

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| §013 | Stocker les concepts de façon versionnée | Création de `SANDBOX/dolt-concept-store/` sur **Dolt (« Git-for-data »)** : `schema.sql`, `init_dolt.py`, `demo_workflow.py`, `rust_bridge_stub.py` | — | **ACCEPTÉ** | PR #88 (`J/2026-02-16-…:18-27`) |
| §014 | Infrastructure corpus multilingue | Téléchargement automatique Gutenberg (**Alice + Candide**) en **7 langues** | 7 langues | **ACCEPTÉ** | `J/2026-02-17-…:19-22` |
| §015 | Stockage unifié | Architecture 3 couches dans Dolt, isolation par **branches** vérifiée ; doc `ARCHITECTURE_UNIFIED_DOLT.md` | **17 tables** | **ACCEPTÉ** | `J/2026-02-17-…:24-27` |
| §016 | Modèles d'accès Dolt : fork vs branches vs `dolt_branch_control` | Implémentation ACL via `sql-server` (`setup_dolt_acl.py`) | **14/14 tests** | **ACCEPTÉ** | `J/2026-02-17-…:29-32`, `:89` |
| §017 | Distribution entre nœuds | POC de **topologie de distribution cascade** | **20/20 tests** | **ACCEPTÉ** | `J/2026-02-17-…:34-36`, `:90` |
| §018 | Fonder les universaux hors informatique | Revue interdisciplinaire linguistique / neurosciences / philosophie / informatique | **72 références** | **ACCEPTÉ** | `J/2026-02-17-…:38-41` |
| §019 | Refonte du modèle conceptuel | Architecture v2 : **23 primitifs universels** + **107 concepts** importés du dictionnaire PanLang (`import_panlang_v2.py`) | **38/38 tests** | **ACCEPTÉ** | `J/2026-02-17-…:43-46` |
| §020 | Assainir l'import | Revalidation : **retrait de 3 substantifs**, **mise en quarantaine de 10 concepts douteux** (`quarantine_tier_c.py`) | **44/44 tests** | **ACCEPTÉ** | `J/2026-02-17-…:48-51`, `:88` |
| §021 | Valider les concepts sur corpus réel | Validation Gutenberg avec provenance **édition / traducteur / époque** ; correction de **46 mappings** v2 IDs + marqueurs FI/EO | 46 corrections | **ACCEPTÉ** | `J/2026-02-17-…:53-56` |
| §022 | Modéliser l'affect | **8 axes émotionnels Panksepp** (SEEKING, FEAR, CARE, GRIEF, RAGE, DISGUST, PLAY, TEDIUM) en remplacement de l'atome unique EMOTION → **v2.2** | 8 axes | **ACCEPTÉ** | `J/2026-02-17-…:58-62` |
| §023 | Préparer le moteur 7 couches | v3-alpha : analyse des gaps de reconstruction + POC d'analyse **phrase-level** | — | **ACCEPTÉ** | `J/2026-02-17-…:64-67` |

### D. 2026-02-18 — moteur 7 couches, atomes ABS, journal obligatoire, v2.3 / v2.4

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| §024 | Couvrir 100 % des paragraphes | `S/seven_layers_engine.py` (**2 296 lignes**), 7 couches : syntax, alignment, morphology, register, discourse, prosody, cultural referents ; `S/morpho_semantic_bridge.py` | **87 → 0 paragraphes orphelins** | **COMPLET** | commit message cité (`J/2026-02-18-reconstitue-seven-layers-100pct.md:20-38`) |
| §025 | Décider si la base Dolt doit être sauvegardée | Constat : `panini-unified-db` (**2,6 Mo, 42 tables**) et `panini-concepts-db` (**84 Mo**) sont **entièrement reconstructibles en 3 commandes** ; pipeline **100 % déterministe (règles, pas de ML/LLM)**, corpus auto-téléchargeable, `INSERT IGNORE` pour l'idempotence | 3 commandes ; « Pas besoin de backup DB. **Le code EST la source de vérité** » | **ACCEPTÉ** | `J/2026-02-18-hauru-session-atoms-abs.md:18-33` |
| §026 | Combler l'absence d'atomes abstraits | Les **17 atomes existants étaient TOUS de catégorie PROC** et `compute_primary_category()` était hardcodé à `return "PROC"` → ajout de **7 atomes ABS** : RELATION (√bandh), STRUCTURE (√dhā), INVARIANCE (√sthā), RÉCURRENCE (√vṛt), DUALITÉ (√dvā), MESURE (√mā), ORDRE (√kram) | **25 atomes** (17 PROC + 1 EMOTION + 7 ABS) ; **+608 mots-clés** (7 atomes × 7 langues) ; **162/162 tests** (90 bridge + 72 engine), 0 régression | **ACCEPTÉ** | `J/2026-02-18-hauru-session-atoms-abs.md:35-53`, `:98-105` ; `0a52283` |
| §027 | Sortir du codage en dur de la catégorie | `compute_primary_category()` réécrit en **dominance dimensionnelle** (agrégation des scores de dimensions, catégorie au score max) | Validations : MOUVEMENT+COGNITION→**PROC** ✓ ; RELATION+STRUCTURE→**ABS** ✓ ; FEAR+GRIEF→**QUAL** ✓ ; EXISTENCE→**ENT** ✓ | **ACCEPTÉ** | `J/2026-02-18-hauru-session-atoms-abs.md:55-66` |
| §028 | Étendre hors lettres | RFC mathématiques/physique : décompositions ENSEMBLE, FONCTION, PREUVE, GROUPE, ÉNERGIE, FORCE, CHAMP ; validation par le **théorème de Noether** ; lien **Curry-Howard-Lambek** | — | **ACCEPTÉ** | `J/2026-02-18-hauru-session-atoms-abs.md:68-74` |
| §029 | **Rendre la journalisation infaillible** | Constat : dernière entrée manuelle 1er sept 2025, dernière auto 13 nov 2025 → **3 mois de décisions architecturales non documentées**. Décision : règle dans `Copilotage/AGENT_CONVENTION.md`, instruction dans `.github/copilot-instructions.md`, **git hook `pre-commit` qui refuse le commit sans entrée journal du jour** | Hook fonctionnel (refuse le commit) | **ACCEPTÉ** | `J/2026-02-18-hauru-session-atoms-abs.md:76-84`, `:94`, `:105` |
| §030 | Corriger un bug bloquant d'insertion | `REPLACE INTO concepts` fait DELETE+INSERT et violait la FK `composition_rules_ibfk_1` → **104/104 concepts échouaient silencieusement** ; ajout de `DELETE FROM composition_rules/dimension_coverage/quality_audit` + **retry individuel** sur échec de batch | 104/104 insérés | **ACCEPTÉ** | `J/2026-02-18-hauru-v23-concept-revision.md:16-21` |
| §031 | Supprimer les formules dupliquées | `FORMULA_OVERRIDES_V23` : ajout d'overrides (BEAUTÉ→PERCEPTION+SEEKING+INVARIANCE ; ENTENDRE→PERCEPTION+COMMUNICATION ; INVENTER→COGNITION+CREATION+SEEKING ; MUR→EXISTENCE+STRUCTURE+DESTRUCTION) | **9 groupes de doublons → 0** ; overrides **4 (v2.2) → 27 (v2.3) = +575 %** | **ACCEPTÉ** | `J/2026-02-18-hauru-v23-…:23-31`, `:65`, `:71` |
| §032 | Le moteur ne détectait que 29 concepts sur 104 | `CONCEPT_MAPPINGS` hardcodé **29 → 78** (concepts à atom-set unique, 0 doublon) | **76 concepts activés dans le corpus (vs 29), +262 %** ; tiers **A=49, B=46, C=9** (les 10 Q reconvertis en C=9) ; **Atomes ABS utilisés : 0 → 6/7** | **ACCEPTÉ** | `J/2026-02-18-hauru-v23-…:33-45`, `:66-71` |
| §033 | **Réfutation d'une hypothèse inscrite dans le code** | Le commentaire affirmait que les atomes ABS « ne sont pas détectés dans les corpus littéraires » — **c'était faux** : « encore »→RÉCURRENCE, « même »→INVARIANCE, « entre »→RELATION, « forme »→STRUCTURE, « avant/après »→ORDRE, « taille »→MESURE. Suppression de l'exclusion ABS | Détections ABS : **ORDRE=148, MESURE=63, STRUCTURE=28, INVARIANCE=21, RELATION=17, RÉCURRENCE=14 (total 291)** ; **92/104 concepts activés (76 → 92, +21 %)** ; `CONCEPT_MAPPINGS` **78 → 95** ; overrides **27 → 28** ; mismatches CM↔overrides **2 → 0** ; **162/162 tests** | **ACCEPTÉ — renversement** | `J/2026-02-18-hauru-v24-…:8-11`, `:17-23`, `:46-52`, `:78-79` |

### E. 2026-02-19 — optimisation ×877, registre des expérimentations, v2.5→v4.2

| § | Intent | Décision | Résultat chiffré | Verdict | Commit |
|---|---|---|---|---|---|
| §034 | Le pipeline est trop lent | Diagnostic : chaque INSERT est un `subprocess.run(["dolt","sql",…])` → **~635 ms/appel, ~22 250 appels**. Benchmark : CPU **22 ms/paragraphe** vs DB subprocess **31 750 ms/paragraphe**, ratio **1:1469** — le CPU ne fait que **0,07 %** du temps → **ne pas paralléliser le CPU** | — | **ACCEPTÉ** | `J/2026-02-19-hauru-doltdb-optimization.md:9-26` |
| §035 | Passer par le protocole MySQL | `dolt sql-server --port 33061` (Dolt **v1.82.1**), `MySQLdb.connect()`, `mysqlclient 2.2.7`, `SQLAlchemy 2.0.44` ; batch `executemany()`, flush **tous les 50 paragraphes**, 10 accumulateurs | ×650 en requête unitaire (1 ms) ; `executemany(1000)` = **0,046 ms/INSERT (×13 946)** ; pipeline **~3,9 h (14 040 s) → 16,0 s = ×877** ; ~22 250 subprocess → **~100 appels `executemany`** | **ACCEPTÉ** | `J/2026-02-19-hauru-doltdb-optimization.md:28-52`, `:71-87` |
| §036 | Faut-il paralléliser ? | **D6 : NON** — 16 s → ~2 s avec 8 workers, « le gain de 14 s ne justifie pas la complexité (connexions concurrentes, AUTO_INCREMENT conflicts) » | — | **REJETÉ (explicite)** | `J/2026-02-19-hauru-doltdb-optimization.md:61-67` |
| §037 | Fin d'un système de numérotation devenu illisible | Audit : **3 systèmes « Phase » non reliés** — A : Phases 1→10.8.3 du Spec Kit Rust (août 2025) ; B : P1→P4 migration repo (sept 2025) ; C : « Phase 17, 35, 36 » = compteur de sessions agent. **Dépréciation de « Phase N »** au profit des **versions sémantiques (v2.3, v2.4…)** + **identifiants d'expérience E1, E2** | « Trou noir » **Phases 18-34** documenté mais non comblable | **ACCEPTÉ — renversement** | `J/2026-02-19-hauru-experiment-registry.md:22-43` |
| §038 | Centraliser l'historique | Création de `S/EXPERIMENT_REGISTRY.md` : 2 expériences formelles (E1 validée, E2 planifiée), historique v0.1→v2.4b, chronologie 2020-2026, liens journaux↔commits, lacunes connues | — | **ACCEPTÉ** | `J/2026-02-19-hauru-experiment-registry.md:45-59` |
| §039 | Réexaminer le claim E1 | E1 (FORMAT-SEMANTIC UNIVERSALITY) déclarée « HYPOTHESIS SUPPORTED » à **99,95 % de fidélité** ; l'analyse du code révèle 3 limites : Phase 3 mesure le **temps de lecture**, Phase 4 un **ratio structurel**, corpus **auto-généré (5,6 KB)** | 3 limites ; E2 (reconstruction bit-perfect sur fichiers réels) planifiée | **ACCEPTÉ — recalibrage** | `J/2026-02-19-hauru-experiment-registry.md:61-72` |
| §040 | Étudier LLVM | Analyse : LLVM IR (SSA/registres/flux) ≠ atomes sémantiques ; hot paths **I/O-bound** ; latence JIT 5-50 ms = budget FUSE entier ; `rustc` compile déjà via LLVM (LTO/PGO/auto-vectorisation) ; `inkwell` = double LLVM, 200 Mo | Alternatives : **WASM (Wasmtime/Extism)** ✅, `winnow`/`nom` ✅, `binrw`/`deku` ✅, `aho-corasick` ✅, Cargo LTO+PGO ✅, Tree-sitter 🟡, **Cranelift ❌** | **REJETÉ** | `J/2026-02-19-hauru-experiment-registry.md:99-120` |
| §041 | Convergence des cibles | WASM comme **stratégie de convergence**, pas simple format de plugin : `panini-core` (Rust) compilé vers 3 cibles `x86_64-linux`, `wasm32-wasi`, `wasm32-unknown-unknown` → PaniniFS-Web, graphes de 104 concepts (D3.js/Cytoscape.js), docs MkDocs dynamiques | 3 surfaces | **ACCEPTÉ** | `J/2026-02-19-hauru-experiment-registry.md:122-137` |
| §042 | Mesurer la couverture documentaire de l'écosystème | Audit de **14 repos GitHub**, ~200 fichiers Markdown, ~150 scripts Python, **3 sous-agents parallèles** → **~130 idées dont seulement 15 (12 %) formellement documentées** ; création de `Copilotage/IDEAS_INVENTORY.md` | 51 898 fichiers dans Research, ~300 dans FS, **7 repos coquilles vides**, ~70 fichiers Python vides, **28 workflows GH Actions désactivés** | **ACCEPTÉ** | `J/2026-02-19-hauru-experiment-registry.md:165-198`, `:271` |
| §043 | Dépasser le déterminisme | 3 axes de recherche (#131-133) : **inférence symbolique massivement parallèle** (Rete/Datalog, chaînage avant/arrière, détection de contradictions), **réseaux bayésiens sur les dhātu** (DAG causal appris, P(atome\|contexte)), **modèles probabilistes** (LDA/ETM, CRF, mélanges) | — | **PLANIFIÉ (NA-003)** | `J/2026-02-19-hauru-experiment-registry.md:200-219` |
| §044 | Cartographier la convergence | §13 de l'inventaire : **5 hubs**, 3 chemins critiques, 6 synergies cachées, 4 contradictions, 5 liens manquants | **MÉGA-HUB : les dhātu** (9+ connexions) ; nombre de primitifs **instable : 7, 9, 10, 23, 30, 61 selon les sources** = contradiction #1 bloquante | **ACCEPTÉ (diagnostic)** | `J/2026-02-19-hauru-experiment-registry.md:221-243` |
| §045 | État final v2.4b | Vérification Dolt : la table correcte est **`concepts`** (pas `semantic_universals`, requête en « table not found ») | HEAD `hdc7787s` ; **42 tables+vues** ; **105 concepts** ; **A=78 (74,3 %, score moy. 0,747)**, **B=25 (23,8 %, 0,480)**, **C=2 (1,9 %, 0,190)** ; score global **0,673**, min/max **0,163/0,950** ; **PROC=81, ABS=13, QUAL=9, ENT=2** | **COMPLET** | `J/2026-02-19-hauru-experiment-registry.md:273-301` |
| §046 | Prioriser le roadmap (NA-004) | Audit du code : **24 atomes, 2 catégories seulement**, **ENT = 0 et QUAL = 0**, 95 concepts, **1 831 keywords**, 7 langues, **22/25 mappings Jackendoff à `None`**, pas de WSD, **5 opérations structurelles en docstring mais pas en code**. Verdict humain : « La priorité va d'abord aller sur les modèles linguistiques, puis médias supportant les textes (PDF, EPUB, …) » | Plan : v2.5 ENT → v2.6 QUAL → v2.7 WSD/Jackendoff → v4.0/v4.1/v4.2 médias | **ACCEPTÉ** | `J/2026-02-19-hauru-experiment-registry.md:318-361` |
| §047 | Combler ENT | Recherche croisant **6 cadres** (NSM, Jackendoff, Pustejovsky, BFO/DOLCE, Spelke, Dhātu) → **5 atomes ENT** : CHOSE (√dhṛ), AGENT (√jan), CORPS (√tan), LIEU (√vas), MATIÈRE (√bhū) ; candidats **rejetés** : ANIMAL, EAU/FEU, OBJET, ÂME (« non testable empiriquement »), ARTEFACT | **30 atomes**, **105 concepts** (29 utilisent des atomes ENT), ~100 mots-clés/atome × 7 langues, 18 re-décompositions + 10 nouveaux concepts | **ACCEPTÉ (v2.5)** | `J/2026-02-19-hauru-experiment-registry.md:371-432` |
| §048 | Passer à l'échelle sur corpus réel | Corpus **curé** (37 textes, 7 langues : EN=15, FR=10, DE=5, ES=2, IT=2, PT=2, NL=1, XIe→XXe siècle), mode **`--no-dolt`**, `nohup` (le terminal VS Code tuait les process longs par SIGINT après ~2 min) | **37/37 textes**, **2 992 194 mots (~3 M)**, **20 Mo**, **45,2 min (2 711,3 s)** au lieu de ~4 h estimées, **1 104 mots/s**, **33,6 atomes/texte**, **114,3 concepts/texte** | **ACCEPTÉ** | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:15-62` |
| §049 | Mesurer l'universalité | Matrice cosine inter-langues sur 5 langues (NL/PT agrégés faute de détection fiable) | **13 atomes universels / 28 = 46,4 %** ; cosine EN↔FR **0,905**, EN↔DE **0,930**, ES↔FR **0,900**, outlier **DE↔IT 0,690** ; LIEU le plus stable (**CV=0,112**), SEEKING le plus variable (**CV=0,942**) ; en universel *strict* : **3/28 = 10,7 %** (EXISTENCE, MOUVEMENT, POSSESSION), couverture **29,1 %** | **ACCEPTÉ avec verdict « NEED MORE ATOMS — universel strict trop exigeant »** | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:64-91`, `:97-115` |
| §050 | Combler QUAL | **5 atomes QUAL** : BON (√śubh), GRAND (√bṛh), VRAI (√sat), INTENSE (√tīv), ANCIEN (√pur) ; 9 concepts existants améliorés ; 15 nouveaux concepts QUAL-dépendants ; **700 keywords** (5 × 7 langues × ~20) | **35 atomes**, **105 → 120 concepts (+14,3 %)** ; pipeline **18,3 s** ; détections **BON=159, INTENSE=114, GRAND=96, VRAI=80, ANCIEN=46**, tous **7/7 langues** ; **BEAU B→A** ; 34 des 35 atomes dans 7 langues (DUALITÉ dans 1 seule) | **ACCEPTÉ (v2.6)** | `J/2026-02-19-hauru-v26-qual-atoms.md:22-37`, `:58-80` |
| §051 | Remplacer le *first-match* | **WSD POS-aware** : collecter tous les candidats par mot puis ranker (VERB→PROC, NOUN→ENT/ABS, ADJ→QUAL, ADV→QUAL), note `[WSD:POS→CAT, rejected=…]` ; **Jackendoff 5→11/35** ; `detect_structural_operators()` (portée ±3 mots, même clause ; concepts négués : confiance **×0,7**) | **3,6 % des mots désambiguïsés (23/638 sur 50 para)** ; **71 opérateurs/50 para (NEG=51, QUANT=11, MOD=9)** ; pipeline **18,8 s vs 18,3 s** ; **A=80 (+2), B=24, C=1**, score **0,667 (+0,017)** ; 24/35 atomes sans primitif Jackendoff (« limite intrinsèque de sa théorie ») | **ACCEPTÉ (v2.7)** | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:22-51`, `:65`, `:86-89`, `:97-98` |
| §052 | Connecter le moteur à des documents réels | `S/text_extractor.py` (~420 lignes, 6 formats : PDF/EPUB/DOCX/HTML/MD/TXT, détection par **magic numbers**) + `S/document_analyzer.py` (~310 lignes, orchestrateur + table Dolt `document_analyses` à 14 colonnes) | Alice `11.txt` **816 → 814 paragraphes** après strip header/footer (bug case-sensitivity corrigé) ; README : 49 ¶, 523 mots, **1,05 s**, 25 atomes, 18 concepts, 3 WSD ; Alice : 814 ¶, 26 521 mots, **20,4 s (41 ¶/s)**, 34 atomes, 119 concepts, **593 WSD**, NEG=304/QUANT=378/MOD=348 | **ACCEPTÉ (v4.0-v4.1)** | `J/2026-02-19-hauru-v40-v41-text-media-bridge.md:25-62`, `:91-121` |
| §053 | Rendre les analyses portables et mesurables | `S/semantic_serializer.py` (~480 lignes, schema version 1.0, 4 sous-commandes `export`/`compare`/`batch`/`e2-prep`) ; **5 métriques** : Jaccard, cosine, **Spearman**, operator similarity, universality score pondéré **0,40×cos + 0,25×concept_cos + 0,20×rank + 0,10×jaccard + 0,05×ops** | **Alice EN ↔ FR : universality score 0,8671 « EXCELLENT »** ; cosine atomes 0,9307 ; rank 0,8462 ; **Jaccard 0,7647 (13/17 atomes)** ; cosine concepts 0,8303 ; operator similarity 0,8305 ; **13 atomes universels couvrent 79,6 %** des détections (seuil de 15 non atteint) | **COMPLET — roadmap NA-004 (Priorité 1 + 2) intégralement clos** | `J/2026-02-19-hauru-v42-semantic-serializer.md:26-47`, `:53-85`, `:108` |

---

## 2. Registre des théories

« Devient quoi plus tard » : renseigné **uniquement** à partir de `J/INDEX.md` (hors périmètre de dépouillement, signalé comme tel) et des journaux du périmètre eux-mêmes.

| Théorie / formalisme | Auteur ou origine | Où elle entre | Ce qu'elle sert à faire | Statut en fin de périmètre | Devient quoi plus tard | 1re mention |
|---|---|---|---|---|---|---|
| **Dhātu** (racines verbales sanskrites) | Grammaire de Pāṇini | Typologie Dhātu v0.1 (2025-09) → racine de chaque atome (√bandh, √dhā, √sthā, √vṛt, √dvā, √mā, √kram, puis √dhṛ/√jan/√tan/√vas/√bhū, √śubh/√bṛh/√sat/√tīv/√pur) | Nommer et justifier chaque primitive | **MÉGA-HUB** mais **nombre instable : 7, 9, 10, 23, 30, 61 selon les sources** = « contradiction #1 bloquante » | Cycles multilingues v4.3+, frames de recherche ultérieurs | `J/2025-09-04-…:18` ; `J/2026-02-18-hauru-session-atoms-abs.md:41-47` ; contradiction : `J/2026-02-19-hauru-experiment-registry.md:229-231` |
| **Ontologie à 4 catégories ENT / PROC / QUAL / ABS** | Convergence **DOLCE / BFO / SUMO** | `ontological_categories` (layer 1 du schéma) | Classer tout atome et tout concept | **4/4 couvertes** en v2.6 (ENT=5, PROC=9+8, QUAL=5, ABS=7) | — | `S/README.md:219-227` ; adoption : `J/2026-02-18-hauru-session-atoms-abs.md:35` |
| **ABS = « Abstraction »** (et non un sigle opaque) | DOLCE *Abstract*, BFO *Generically Dependent Continuant*, SUMO *Abstract* ; sanskrit **sāmānya** | 7 atomes de la « layer 4 » : RELATION, STRUCTURE, INVARIANCE, RÉCURRENCE, DUALITÉ, MESURE, ORDRE | Doter le système de primitives formelles (maths, physique, structures) | **6/7 puis 7/7 opérationnels** ; `compute_primary_category` retourne ABS si STRUCTURE + RELATION dominent | — | `S/import_panlang_v2.py:87-96` ; `:971`, `:984`, `:988` ; équivalence ontologique : `S/README.md:227` |
| **NSM — Natural Semantic Metalanguage** | Wierzbicka | `ATOM_NSM` ; primes GOOD, BIG, TRUE, VERY/MUCH, BEFORE, SOMETHING, SOMEONE, BODY, PART, WHERE/PLACE | Fournir l'ancrage cross-linguistique des atomes | **Actif** : « les 5 [QUAL] sont des primes NSM, cross-linguistiques, irréductibles » | — | `S/import_panlang_v2.py:175-199` ; `J/2026-02-19-hauru-v26-qual-atoms.md:32-33` |
| **Jackendoff — primitifs conceptuels** | Jackendoff (1990, 2007) | `ATOM_JACKENDOFF` ; ajouts PERCEPTION→ORIENT, DESTRUCTION→INCH, POSSESSION→HAVE, DOMINATION→AFFECT, INVARIANCE→STAY, MESURE→AMOUNT | Relier les atomes à une sémantique conceptuelle reconnue | **11/35 mappés seulement** ; 24 sans équivalent — « limite intrinsèque de sa théorie (pas de modélisation des émotions ni des qualités évaluatives) » | — | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:24-37` |
| **Pustejovsky — qualia** | Pustejovsky | `ATOM_PUSTEJOVSKY` : qualia **FORMAL** (identité) vs **CONSTITUTIVE** (matière) | Distinguer chose/chose-matière dans ENT | **Actif** (CHOSE→FORMAL, CORPS/MATIÈRE→CONSTITUTIVE) | — | `J/2026-02-19-hauru-experiment-registry.md:386` |
| **Théorie des catégories + logique** | — | `structural_operations` : **COMP** (Composition ∘ / ∧), **ID** (identité /=), **NEG** (complément / ¬), **QUANT** (quantificateur / ∀∃), **MOD** (foncteur / □◇) | Opérer sur les concepts, pas seulement les étiqueter | **NEG/QUANT/MOD détectés** ; **COMP et ID restent non détectés** (« nécessitent analyse syntaxique plus profonde ») | — | `S/README.md:229-238` ; limites : `J/2026-02-19-hauru-v27-wsd-structural-ops.md:97-98` |
| **Neurosciences affectives — 7 systèmes** | **Panksepp** | 8 axes émotionnels en v2.2 (SEEKING, FEAR, CARE, GRIEF, RAGE, DISGUST, PLAY, TEDIUM) | Fonder les sous-primitifs émotionnels autrement que par un atome EMOTION unique | **Actif** ; DISGUST faible (0 détection dans Alice/Candide → HAIR/DÉGOÛT non activés) | — | `J/2026-02-17-…:58-62` ; `J/2026-02-18-hauru-v24-…:63` |
| **BFO / DOLCE — endurant vs perdurant** | BFO, DOLCE | Choix des atomes ENT ; distinction entité/processus | Cadrer la frontière ENT↔PROC | Actif | — | `J/2026-02-19-hauru-experiment-registry.md:386` |
| **Core knowledge** | **Spelke** (& Kinzler) | Objets bornés, agents, lieux, substances → CHOSE, AGENT, LIEU, MATIÈRE | Justifier empiriquement (psychologie du développement) les primitives ENT | Actif | — | `J/2026-02-19-hauru-experiment-registry.md:387` |
| **Aspect de Vendler** | Vendler | Colonne de `semantic_predicates` (activity / state / achievement / accomplishment) | Typer l'aspect des atomes PROC | Actif (héritage du schéma) | — | `S/README.md:243` |
| **Classes de Levin** | Levin | Paramètre `levin` du seeding des atomes abstraits | Typologie verbale | Résiduel (champ `None` fréquent) | — | `S/import_panlang_v2.py:874` |
| **Sémantique de Greimas** | Greimas | Inventaire PanLang : 61 primitifs NSM + 51 molécules + 35 composés, « Greimas, dhātu mappings » | Structurer un lexique sémantique hors du concept store | **Non référencé dans le registre avant l'audit** | — | `J/2026-02-19-hauru-experiment-registry.md:180-181` |
| **WSD — désambiguïsation lexicale** | — | `align_words_to_atoms(syntax_results=)` + `_rank_candidates()` ; POS→catégorie : **VERB→PROC, NOUN→ENT/ABS, ADJ→QUAL, ADV→QUAL** | Remplacer le *first-match* (l'ordre du dictionnaire décidait) par un classement contextuel | **Actif**, effet mesuré **3,6 % des mots** ; extensions prévues : fenêtre sémantique, co-occurrence d'atomes | « Désambiguïsation par co-occurrence » dans les feuilles ultérieures | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:39-51` ; `S/seven_layers_engine.py:1475-1478` |
| **POS tagging** (via `analyze_syntax()`) | (spaCy — nommé comme suspect de ralentissement) | Alimente le WSD ; produit des tags auparavant **non consommés** par l'alignement | Contraindre la catégorie d'un atome | Actif | — | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:16-18` ; `J/2026-02-19-hauru-v40-v41-…:131-132` |
| **Tokenisation** | — | Découpage en paragraphes puis en mots ; CJK/cyrillique **non traités** dans le périmètre (corpus latin seulement) | Alimenter l'alignement mots→atomes | **Limité** : « Ajouter des textes arabes, chinois, japonais, hindi » reste une étape ouverte | Tokenizer CJK greedy (v4.3, **hors périmètre**) | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:123-124` |
| **Word embeddings** | — | **ABSENT du périmètre** | — | **Non convoqué** : la similarité est calculée sur des **vecteurs de proportions d'atomes** (cosine, Jaccard, Spearman), pas sur des plongements neuronaux | — | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:64-77` ; `J/2026-02-19-hauru-v42-…:41-47` |
| **Métriques d'universalité** : Jaccard, cosine, Spearman, operator similarity, score pondéré | — | `semantic_serializer.py` | Traduire « universel » en nombre unique interprétable | Actif : pondération **0,40/0,25/0,20/0,10/0,05** | — | `J/2026-02-19-hauru-v42-semantic-serializer.md:41-47` |
| **Moteur 7 couches** : syntax, alignment, morphology, register, discourse, prosody, cultural referents | — | `seven_layers_engine.py` (2 296 lignes) | Analyse au niveau paragraphe du corpus multilingue | **Fonctionnel**, 100 % de couverture (87→0 orphelins), 445 paragraphes × 7 couches | — | `J/2026-02-18-reconstitue-seven-layers-100pct.md:22-24` |
| **7 dimensions irréductibles** : ENTITÉ, PROCESSUS, QUALITÉ, RELATION, STRUCTURE, SITUATION, MODALITÉ | Revue de littérature §11.3 | `ATOM_DIMENSIONS`, `compute_dimension_coverage()` | Servir de base à `compute_primary_category()` par dominance | **Actif** — c'est le mécanisme qui remplace le `return "PROC"` codé en dur | — | `S/import_panlang_v2.py:126-129`, `:992-1002` |
| **Dolt — « Git-for-data »** | Dolt / DoltHub | Concept store, branches, fork, `dolt_branch_control`, topologie cascade | Versionner l'ontologie et les analyses comme du code | Actif ; **la base est un cache reconstructible** (3 commandes) | — | `J/2026-02-16-…:18-21` ; `J/2026-02-18-hauru-session-atoms-abs.md:18-33` |
| **Protocole MySQL (wire)** | MySQL / Dolt `sql-server` | Remplacement du `subprocess` | Supprimer 22 250 fork/exec | Actif (avec **fallback subprocess** pour CI/Colab) | — | `J/2026-02-19-hauru-doltdb-optimization.md:28-52` |
| **EBML Variable Integer** (Matroska/WebM) | Spécification Matroska | Parsing vidéo (2025-11-13) | Chunker les fichiers vidéo et extraire les keyframes | **Version livrée v0.2.0** ; **invisible dans le registre d'expérimentations** jusqu'en février 2026 | — | `J/2025-11-13-…:21-22`, `:28-31` |
| **Fingerprinting audio « type Shazam »** (constellation map) | Inspiré de Shazam | Déduplication audio (2025-11-13) | Reconnaître un contenu audio sans stocker l'original | Code fonctionnel (482 lignes, v0.3.0 selon l'audit) mais **absent de tout registre** | — | `J/2025-11-13-…:33-36` ; audit : `J/2026-02-19-hauru-experiment-registry.md:184-185` |
| **Format-semantic universality (E1)** | Interne (expérience formelle) | Expérience E1, déclarée « HYPOTHESIS SUPPORTED » à **99,95 %** de fidélité | Prouver que les atomes suffisent à décrire un format | **Recalibrée** : 3 limites documentées (temps de lecture au lieu de décomposition, ratio structurel au lieu de reconstruction, corpus auto-généré de 5,6 KB) | — | `J/2026-02-19-hauru-experiment-registry.md:61-72` |
| **E2 — reconstruction** | Interne | Protocole en 4 phases : corpus bilingue ≥5 paires Gutenberg, encodage vectoriel d'atomes, reconstruction par génération, mesure **BLEU/BERTScore** | Prouver la préservation du **sens** | **Spécifiée, non exécutée** ; « la reconstruction “bit-perfect” (SHA256) n'est pas réaliste pour du texte naturel » | Expérience E2 reprise dans les feuilles ultérieures | `J/2026-02-19-hauru-v42-…:73-85` |
| **Rete / Datalog** (chaînage avant/arrière, contraintes, détection de contradictions) | — | Axe NA-003 n°1 | Passer du mapping déterministe à l'inférence | **Proposé** | — | `J/2026-02-19-hauru-experiment-registry.md:207-209` |
| **Réseaux bayésiens** (DAG causal sur co-occurrences, P(atome\|contexte)) | — | Axe NA-003 n°2 | Remplacer l'heuristique de polysémie | **Proposé** | — | `J/2026-02-19-hauru-experiment-registry.md:210-212` |
| **LDA / ETM, CRF, modèles de mélange** | — | Axe NA-003 n°3 | Thèmes émergents, dépendances contextuelles, confiance | **Proposé** | — | `J/2026-02-19-hauru-experiment-registry.md:213-215` |
| **LLVM / IR SSA / JIT / Cranelift** | LLVM Foundation | Étude d'opportunité pour PaniniFS | Accélérer le runtime | **REJETÉ** (« mismatch fondamental » : transformation de données vs compilation) | — | `J/2026-02-19-hauru-experiment-registry.md:99-120` |
| **WASM / Wasmtime / Extism** | — | Stratégie de convergence 3 cibles | Un seul code Rust : serveur, navigateur, docs | **Adopté** (remplace LLVM comme axe d'extension) | — | `J/2026-02-19-hauru-experiment-registry.md:113-137` |
| **`winnow`/`nom`, `binrw`/`deku`, `aho-corasick`, Cargo LTO+PGO, Tree-sitter** | Écosystème Rust | Alternatives recommandées à LLVM | Parsing binaire, multi-pattern, optimisation | Recommandées (Tree-sitter 🟡, Cranelift ❌) | — | `J/2026-02-19-hauru-experiment-registry.md:112-119` |
| **Théorème de Noether ; Curry-Howard-Lambek** | Noether ; Curry, Howard, Lambek | RFC mathématiques/physique | Validation théorique des décompositions d'atomes pour ENSEMBLE/FONCTION/PREUVE/GROUPE et ÉNERGIE/FORCE/CHAMP | **Convoqués dans une RFC**, non implémentés | — | `J/2026-02-18-hauru-session-atoms-abs.md:70-74` |
| **Magic numbers** (`%PDF-`, `PK\x03\x04`) + fallback extension | — | `detect_format()` de `text_extractor.py` | Détecter le format d'entrée avant extraction | Actif sur 6 formats | — | `J/2026-02-19-hauru-v40-v41-…:39-40` |
| **`langdetect` + fallback trigrammes** | — | `detect_language()` | Détection de langue par document | Actif mais **imprécis** (NL→`de`, PT→`de`/`en`) | Corrigé plus tard (catalogue `lang`, normalisation, n-grammes multiscripts) | `J/2026-02-19-hauru-v40-v41-…:56` ; limite : `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:35-41` |
| **HDF5 / Parquet / zstd** | — | **ABSENT du périmètre** | — | **Jamais convoqués dans les 20 journaux.** Formats réellement employés : **JSON** (exports, `schema version 1.0`), **SQL/Dolt**, **CSV** (mentionné plus tard), **CBOR** (simple option envisagée) | — | Sérialisation : `J/2026-02-19-hauru-v42-…:26-31` ; CBOR : `J/2026-02-19-hauru-v40-v41-…:125` |

---

## 4. Résultats empiriques (chiffres exacts)

Convention : **M** = mesuré, **C** = conjecturé/planifié, **R** = rejeté.

| Mesure | Valeur | Contexte (n, corpus, graphe) | Statut | Section | Fichier:ligne |
|---|---|---|---|---|---|
| Tests architecture v2 | **38/38** | 23 primitifs + 107 concepts PanLang | M | v2 | `J/2026-02-17-…:46`, `:87` |
| Tests revalidation (quarantaine) | **44/44** | après retrait de 3 substantifs + 10 concepts en quarantaine | M | §7 | `J/2026-02-17-…:51`, `:88` |
| Tests ACL Dolt | **14/14** | `setup_dolt_acl.py`, `sql-server` | M | §3 | `J/2026-02-17-…:32`, `:89` |
| Tests topologie cascade | **20/20** | distribution entre nœuds Dolt | M | §4 | `J/2026-02-17-…:36`, `:90` |
| Tests totaux moteur + pont | **162/162** (90 morpho + 72 engine) | après ABS, après v2.3, après v2.4 | M | — | `J/2026-02-18-hauru-session-atoms-abs.md:104` ; v2.3 `:58` ; v2.4 `:49`, `:74` |
| Atomes chargés | **25** (17 PROC + 1 EMOTION + 7 ABS) | `import_panlang_v2.py` | M | §2 | `J/2026-02-18-hauru-session-atoms-abs.md:98` |
| Mappings par atome | **25 dimensionnels, 25 NSM, 25 Jackendoff, 25 Pustejovsky, 25 dhātu** | 25 atomes | M | Tests | `J/2026-02-18-hauru-session-atoms-abs.md:99` |
| Mots-clés ABS ajoutés | **+608** (7 atomes × 7 langues) | `ATOM_KEYWORDS` | M | §2 | `J/2026-02-18-hauru-session-atoms-abs.md:52-53`, `:91` |
| Formules dupliquées | **9 groupes → 0** | Dolt, vérifié par SQL `GROUP BY` | M | v2.3 | `J/2026-02-18-hauru-v23-…:31`, `:65` |
| Overrides de formule | **4 (v2.2) → 27 (v2.3) → 28 (v2.4)** — Δ **+575 %** puis +1 | `FORMULA_OVERRIDES_V23` | M | v2.3/v2.4 | `J/2026-02-18-hauru-v23-…:71` ; `J/2026-02-18-hauru-v24-…:48` |
| `CONCEPT_MAPPINGS` | **29 → 78 (+169 %) → 95 → 105 → 120** | dict du moteur 7 couches | M | v2.3→v2.6 | `J/2026-02-18-hauru-v23-…:67` ; v2.4 `:47` ; v2.6 `:97` |
| Concepts activés dans le corpus | **29 → 76 (+262 %) → 92/104 (+21 %) = 88,5 %** ; cible **95 %** | Alice/Candide, 7 langues | M (cible : C) | v2.3/v2.4 | `J/2026-02-18-hauru-v23-…:66` ; `J/2026-02-18-hauru-v24-…:46`, `:89` |
| Détections ABS | **ORDRE=148, MESURE=63, STRUCTURE=28, INVARIANCE=21, RELATION=17, RÉCURRENCE=14 ; total 291** | `paragraph_word_atoms` | M | v2.4 | `J/2026-02-18-hauru-v24-…:19-20`, `:78-79` |
| Détections des 17 nouveaux concepts ABS | DISTANCE=30, GOÛTER=27, LIEU=18, DURÉE=16, TEMPS=15, BEAUTÉ=14, PHILOSOPHIE=13, ÉTERNITÉ=12, RÉCIT=11, MUR=7, LITTÉRATURE=6, LÉGENDE=5, MUSIQUE=4, ORGANISER=4, PROXIMITÉ=4, GROUPE=2, INQUIÉTUDE=2 | corpus littéraire | M | v2.4 | `J/2026-02-18-hauru-v24-…:55-57` |
| Mismatches `CONCEPT_MAPPINGS` ↔ overrides Dolt | **2 → 0** | COMPRENDRE, OBSERVER | M | v2.4 | `J/2026-02-18-hauru-v24-…:52` |
| Concepts non activés (fin v2.4) | **12** : 9 single-atom (par conception), MÉLANCOLIE, DEMEURER (fusionné avec MARCHER), HAIR et DÉGOÛT (DISGUST=0 détection) | — | M | v2.4 | `J/2026-02-18-hauru-v24-…:59-63` |
| Fichier moteur | **2 296 lignes** | `seven_layers_engine.py` | M | — | `J/2026-02-18-reconstitue-seven-layers-100pct.md:38` |
| Couverture paragraphes | **87 orphelins → 0** | corpus Gutenberg multilingue | M | §3 | `J/2026-02-18-reconstitue-seven-layers-100pct.md:33-34` |
| Temps par INSERT (subprocess) | **635 ms** | baseline, ~22 250 appels | M | D1/D2 | `J/2026-02-19-hauru-doltdb-optimization.md:12`, `:73` |
| Ratio CPU:DB | **1:1469** (CPU 22 ms/para ; DB subprocess 31 750 ms/para) | le CPU ne fait que **0,07 %** du temps | M | D1 | `J/2026-02-19-hauru-doltdb-optimization.md:21-26` |
| MySQL single + commit-fin | **1,0 ms/INSERT = ×650** | vs subprocess | M | Benchmarks | `J/2026-02-19-hauru-doltdb-optimization.md:74` |
| MySQL single + commit-each | **5,3 ms = ×120** | — | M | Benchmarks | `J/2026-02-19-hauru-doltdb-optimization.md:75` |
| `executemany(100)` | **0,1 ms = ×6 392** | — | M | Benchmarks | `J/2026-02-19-hauru-doltdb-optimization.md:76` |
| `executemany(1000)` | **0,046 ms = ×13 946** (1 000 INSERTs en 46 ms) | — | M | D3 | `J/2026-02-19-hauru-doltdb-optimization.md:40`, `:77` |
| Multi-VALUES (100) / (1000) | **0,09 ms (×7 178)** / **0,041 ms (×15 640)** | — | M | Benchmarks | `J/2026-02-19-hauru-doltdb-optimization.md:78-79` |
| SELECT unitaire MySQL | **1,0 ms = ×671** (0,9 ms/query en test) | — | M | Benchmarks/Tests | `J/2026-02-19-hauru-doltdb-optimization.md:80`, `:105` |
| Pipeline complet (avant/après) | **~3,9 h (14 040 s) → 16,0 s = ×877** | 445 paragraphes × 7 couches, ~40 000 lignes insérées | M | — | `J/2026-02-19-hauru-doltdb-optimization.md:82-87`, `:106` |
| Appels DB après optimisation | **~22 250 subprocess → ~100 `executemany`** (10 tables × 9 flush, flush tous les 50 paragraphes) | — | M | D3 | `J/2026-02-19-hauru-doltdb-optimization.md:43-44`, `:96-97` |
| Tiers de qualité (v2.4b, final) | **A=78 (74,3 %, moy. 0,747) ; B=25 (23,8 %, 0,480) ; C=2 (1,9 %, 0,190)** ; score global **0,673** ; min/max **0,163/0,950** | 105 concepts, table `concepts` | M | §12 | `J/2026-02-19-hauru-experiment-registry.md:288-296` |
| Catégories ontologiques (v2.4b) | **PROC=81, ABS=13, QUAL=9, ENT=2** | 105 concepts | M | §12 | `J/2026-02-19-hauru-experiment-registry.md:296` |
| Tables + vues Dolt | **42** ; HEAD `hdc7787s` | `panini-unified-db` | M | §12 | `J/2026-02-19-hauru-experiment-registry.md:288-289` |
| Bases Dolt | `panini-unified-db` **2,6 Mo / 42 tables** ; `panini-concepts-db` **84 Mo** | reconstructibles en 3 commandes | M | §1 | `J/2026-02-18-hauru-session-atoms-abs.md:20-27` |
| Correctifs de mappings v2 | **46** mappings v2 IDs + marqueurs FI/EO | corpus Gutenberg multilingue | M | §8 | `J/2026-02-17-…:56` |
| Références de la revue interdisciplinaire | **72** | linguistique, neurosciences, philosophie, informatique | M | §5 | `J/2026-02-17-…:38-41` |
| Idées inventoriées / documentées | **~130 (puis 133) dont 15 (12 %) formellement documentées** ; 115 manquantes vs registre | 14 repos GitHub, ~200 `.md`, ~150 `.py` | M | §9 | `J/2026-02-19-hauru-experiment-registry.md:167-171`, `:272` |
| Convergence des idées | **5 hubs, 3 chemins critiques, 6 synergies cachées, 4 contradictions, 5 liens manquants** | graphe de dépendances des 133 idées | M | §11 | `J/2026-02-19-hauru-experiment-registry.md:223-227` |
| Commission d'audit repo | **51 898 fichiers** dans Research, **~300** dans FS, **7 coquilles vides**, **~70 fichiers Python vides**, **28 workflows désactivés** | audit 14 repos, 3 sous-agents | M | §9 | `J/2026-02-19-hauru-experiment-registry.md:176-192`, `:271` |
| Corpus Gutenberg curé | **37 textes**, **7 langues** (EN=15, FR=10, DE=5, ES=2, IT=2, PT=2, NL=1), XIe→XXe s. | sélection curée | M | D1 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:16-19` |
| Volume corpus | **2 992 194 mots (~3 M)**, **20 Mo** (annoncé « 3,1M mots » en contexte) | 37 textes | M (annonce : voir §9) | D1/T1 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:20-21`, `:57` |
| Durée ingestion | **45,2 min (2 711,3 s)** au lieu de **~4 h** estimées en mode Dolt | mode `--no-dolt`, `nohup` | M | D2/T1 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:26-27`, `:60` |
| Débit d'analyse corpus | **1 104 mots/s** (constant) ; Moby Dick 213 K mots → 162 s | linéaire avec la taille | M | T1/Obs.4 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:61`, `:114-115` |
| Atomes/concepts moyens par texte | **33,6 atomes / 35** ; **114,3 concepts** | 37 textes | M | T1 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:58-59` |
| Cosine inter-langues (matrice) | de-en **0,930** ; en-fr **0,905** ; es-fr **0,900** ; it-fr **0,888** ; de-it **0,690** (outlier) | 5 langues après agrégation NL/PT | M | T2 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:68-72` |
| Atomes universels (≥1 détection dans toutes les langues) | **13/28 = 46,4 %** : AGENT, BON, CHOSE, COGNITION, COMMUNICATION, CORPS, CREATION, EXISTENCE, LIEU, MOUVEMENT, PERCEPTION, POSSESSION, SEEKING | 5 langues | M | T2 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:74-77` |
| Stabilité atomique | LIEU plus stable (**CV=0,112**, ~5,9 % du profil) ; SEEKING plus variable (**CV=0,942**, ~1,9 %) | — | M | T3 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:81-82` |
| Atomes universels **stricts** | **3/28 = 10,7 %** (EXISTENCE, MOUVEMENT, POSSESSION) ; couverture **29,1 %** | tous les 37 textes | M | T4 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:87-90` |
| Régularité atomique | **33-34 atomes détectés dans 35/37 textes (>94 %)** ; seuls Modest Proposal (3,4 K mots) et Fleurs du Mal (2 K mots) < 30 atomes | — | M | Obs.1 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:106-108` |
| Mots par langue | EN **1 266 K**, FR **725 K**, ES **451 K**, DE **261 K (+82 K)**, IT **288 K** | (+1) / (+2) = textes mal classés par `langdetect` | M (ambigu — voir §9) | Synthèse | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:99-103` |
| Détections atomes QUAL | **BON=159, INTENSE=114, GRAND=96, VRAI=80, ANCIEN=46** — tous **7/7 langues** | 445 paragraphes | M | v2.6 | `J/2026-02-19-hauru-v26-qual-atoms.md:69-75` |
| Pipeline v2.6 | **18,3 s**, 445/445 paragraphes | après ajout des 5 QUAL | M | v2.6 | `J/2026-02-19-hauru-v26-qual-atoms.md:67`, `:107` |
| Pipeline v2.7 | **18,8 s** (vs **18,3 s** baseline) | surcoût WSD + struct ops | M | v2.7 | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:51`, `:86` |
| WSD en production | **23 désambiguïsations / 638 mots (3,6 %)** sur échantillon 50 paragraphes ; **593 WSD** sur Alice | — | M | v2.7/v4.1 | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:50`, `:88` ; `J/2026-02-19-hauru-v40-v41-…:118` |
| Opérateurs structurels | **71 / 50 paragraphes (NEG=51, QUANT=11, MOD=9)** ; réduction de confiance **×0,7** sur concept négué ; portée **±3 mots** | — | M | v2.7 | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:63-65`, `:89` |
| Jackendoff | **5 → 11 / 35** mappings ; **24 restants sans primitif** | — | M | v2.7 | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:35-37` |
| Qualité concepts v2.7 | **A=80 (+2), B=24, C=1** ; score **0,667 (+0,017)** | 105 concepts | M (voir §9 sur 0,673) | Tests | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:87` |
| Atomes totaux | **24 → 25 → 30 (v2.5) → 35 (v2.6)** ; layer 4 = 7 ABS | — | M | v2.6 | `J/2026-02-19-hauru-v26-qual-atoms.md:80`, `:86` |
| Atomes ENT (v2.5) | **5** (CHOSE, AGENT, CORPS, LIEU, MATIÈRE) ; **29 concepts** les utilisent ; **~100 mots-clés** par atome × 7 langues | — | M | §14 | `J/2026-02-19-hauru-experiment-registry.md:425-432` |
| Mots-clés QUAL | **700** (5 atomes × 7 langues × ~20) | — | M | D4 | `J/2026-02-19-hauru-v26-qual-atoms.md:62` |
| Concepts totaux | **105 → 120 (+14,3 %)** en v2.6 ; **24 concepts QUAL-dépendants** | — | M (compteur ambigu — §9) | D3 | `J/2026-02-19-hauru-v26-qual-atoms.md:58`, `:109` |
| Extraction README.md | 49 paragraphes, **523 mots**, titre détecté, **1,05 s**, **80 ¶/s**, **25 atomes** (top COMMUNICATION=15), 18 concepts, **3 WSD** | Markdown | M | v4.0/v4.1 | `J/2026-02-19-hauru-v40-v41-…:91`, `:102`, `:110-121` |
| Extraction CONTRIBUTING.md | 35 paragraphes, 346 mots | Markdown | M | v4.0 | `J/2026-02-19-hauru-v40-v41-…:92` |
| Extraction Alice `11.txt` | **816 → 814 paragraphes**, **26 521 mots**, **20,4 s (41 ¶/s)**, **34 atomes**, **119 concepts**, **593 WSD**, NEG=304 / QUANT=378 / MOD=348 | Gutenberg TXT | M | v4.0/v4.1 | `J/2026-02-19-hauru-v40-v41-…:73-74`, `:103`, `:110-121` |
| `index.html` | **0 paragraphes** (fichier de redirection vide — attendu) | HTML | M | v4.0 | `J/2026-02-19-hauru-v40-v41-…:93` |
| Universalité Alice EN ↔ FR | **score 0,8671 (EXCELLENT)** ; cosine atomes **0,9307** ; rank **0,8462** ; Jaccard **0,7647 (13/17)** ; cosine concepts **0,8303** ; operator similarity **0,8305** | Alice EN (Gutenberg 11) vs FR (Gutenberg 55456, trad. Henri Bué 1869) | M | v4.2 | `J/2026-02-19-hauru-v42-…:58-64` |
| Atomes universels EN∩FR | **13** : AGENT, CHOSE, COGNITION, COMMUNICATION, CORPS, CREATION, EXISTENCE, GRAND, LIEU, MOUVEMENT, ORDRE, PERCEPTION, POSSESSION | — | M | v4.2 | `J/2026-02-19-hauru-v42-…:66-68` |
| Atomes divergents EN/FR | EN seul : INTENSE, SEEKING ; FR seul : BON, PLAY — « dus aux lexiques de keywords, pas à une vraie divergence sémantique » | — | M (interprétation : C) | v4.2 | `J/2026-02-19-hauru-v42-…:70-71` |
| Couverture des 13 atomes universels | **79,6 %** des détections ; seuil de 15 non atteint | Alice EN/FR | M | v4.2 | `J/2026-02-19-hauru-v42-…:75`, `:104` |
| Exports Alice | EN : 34 atomes / **119 concepts** ; FR : 34 atomes / **116 concepts** ; 26 K mots chacun | JSON schema 1.0 | M | Tests | `J/2026-02-19-hauru-v42-…:100-101` |
| E1 (expérience formelle) | **99,95 % de fidélité** déclarée — 3 limites ; corpus **5,6 KB** auto-généré | — | M (claim recalibré) | §4 | `J/2026-02-19-hauru-experiment-registry.md:63-68` |
| Seuils de tier par preuve empirique (step4b) | **détections ≥20 → A ; ≥5 → B** ; **29 concepts upgradés** ; 2 C restants : PROXIMITÉ (4 détections), DÉGOÛT (1 détection) | — | M | §6 | `J/2026-02-19-hauru-experiment-registry.md:89-97` |
| Tier upgrades observés | **LIEU B→A ; PROXIMITÉ C→B** (optimisation) ; **BEAU B→A** (v2.6) | — | M | Tests | `J/2026-02-19-hauru-doltdb-optimization.md:108` ; `J/2026-02-19-hauru-v26-qual-atoms.md:77` |
| Processus tourné / durée | `seven_layers_engine.py` **PID 668992**, lancé **08:44**, vérifié à **1h30+** puis **2h30+**, terminé normalement | v2.4b | M | §5/§12 | `J/2026-02-19-hauru-experiment-registry.md:13`, `:160`, `:267`, `:273` |
| Commit consolidé | **`8691188`** : **16 fichiers, +2 229 lignes** | session 18+19 | M | Next steps | `J/2026-02-19-hauru-experiment-registry.md:313` |
| Workflows neutralisés | **25** en 2025-11-13 (puis **28** comptés à l'audit de février) | `.disabled` | M | — | `J/2025-11-13-…:40-42` ; `J/2026-02-19-hauru-experiment-registry.md:190` |
| Commits du projet | **494** revendiqués (2026-02-19) | Panini-FS | M (écart — §9) | Tests | `J/2026-02-19-hauru-experiment-registry.md:162`, `:269` |

---

## 5. Décisions et renversements

### Décisions structurantes

| # | Décision | Portée |
|---|---|---|
| D1 | Le **journal devient obligatoire** : convention d'agent + instructions Copilot + **hook `pre-commit` qui refuse le commit sans entrée du jour** | C'est la décision qui **produit le corpus documentaire que nous dépouillons** (`J/2026-02-18-hauru-session-atoms-abs.md:76-84`) |
| D2 | **Journalisation automatique par hooks Git** (`JOURNAL_AUTO_*.md`) dès la reprise de novembre 2025 | Première couche, partielle mais continue (`J/2025-11-12-…:19-22`) |
| D3 | **La base Dolt est un cache calculé**, pas un capital : reconstructible en 3 commandes, donc **pas de backup** ; « le code EST la source de vérité » | Décision d'architecture qui fait du code le seul artefact durable (`J/2026-02-18-hauru-session-atoms-abs.md:18-33`) |
| D4 | **Dépréciation de « Phase N »** au profit des **versions sémantiques (vX.Y)** + identifiants d'expérience **E1/E2** | Rend la chronologie citable (`J/2026-02-19-hauru-experiment-registry.md:22-32`) |
| D5 | **Création d'un registre central** `EXPERIMENT_REGISTRY.md` et d'un **inventaire d'idées** `IDEAS_INVENTORY.md` | Traçabilité et base factuelle du roadmap (`:45-59`, `:194-197`) |
| D6 | **Le pipeline est 100 % déterministe** (règles, pas de ML/LLM) | Choix assumé de transparence/explicabilité (`J/2026-02-18-hauru-session-atoms-abs.md:31`) |
| D7 | **Le journal doit être écrit avant de committer du code** ; refus explicite de committer pendant l'exécution d'un process qui écrit en base (« Intégrité des données Dolt préservée ») | Règle d'intégrité (`J/2026-02-19-hauru-experiment-registry.md:74-82`) |
| D8 | Corpus **curé** plutôt qu'exhaustif, et mode `--no-dolt` pour la vitesse | « Gutenberg contient >70 000 textes, mais la plupart sont en anglais » (`J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:16-27`) |

### Décisions annulées / renversées (dissonances)

| # | Décision initiale | Renversement | Raison | Source |
|---|---|---|---|---|
| R1 | Documentation publiée via workflows **Peaceiris** legacy | → `actions/deploy-pages` (`build_type=workflow`), suppression de tous les `*.disabled` | Simplification officielle | `J/2025-09-03-…:19-23` |
| R2 | Projet de wiki sémantique nommé **mdwiki-next** | → **OntoWave** (dossier, package, labels UI) | Rebrand | `J/2025-09-04-…:29-32` |
| R3 | CI GitHub Actions opérationnelle | → **25 workflows passés en `.disabled`** ; l'audit de février en comptera **28** | « ils échouaient systématiquement après les réorganisations de septembre » | `J/2025-11-13-…:38-42` ; `J/2026-02-19-hauru-experiment-registry.md:190` |
| R4 | Atome **EMOTION** unique | → **8 sous-primitifs Panksepp** (v2.2) ; EMOTION conservé seulement « for legacy parsing » | Modélisation affective plus fine | `J/2026-02-17-…:58-62` ; `S/import_panlang_v2.py:124`, `:148-149` |
| R5 | `compute_primary_category()` **hardcodé à `return "PROC"`** | → calcul **par dominance dimensionnelle** | Les 17 atomes existants étaient tous PROC : les 104 concepts étaient donc tous classés PROC | `J/2026-02-18-hauru-session-atoms-abs.md:39`, `:55-66` |
| R6 | Commentaire de code : « les atomes ABS **ne sont pas détectés** dans les corpus littéraires » | **RÉFUTÉ** : 291 détections ABS mesurées (« encore », « même », « entre », « forme », « avant/après », « taille ») | **Hypothèse fausse inscrite dans le code** ; +17 concepts activés d'un coup | `J/2026-02-18-hauru-v24-…:8-11`, `:17-23` |
| R7 | `REPLACE INTO concepts` pour les overrides | → `DELETE FROM` explicite des tables filles + **retry individuel** | DELETE+INSERT violait la FK `composition_rules_ibfk_1` : **104/104 insertions échouaient silencieusement** | `J/2026-02-18-hauru-v23-…:16-21` |
| R8 | Tier **Q** (10 concepts) | → reconvertis en **C=9** (« formules maintenant correctes mais `validity_score` bas ») | Anciens Q = formules révisées, non encore validées sur corpus élargi | `J/2026-02-18-hauru-v23-…:41-45`, `:68` |
| R9 | Numérotation « Phase 17/35/36 » | Dépréciée ; **trou noir Phases 18-34** documenté comme non comblable | Trois systèmes non reliés + sessions sur d'autres repos sans documentation | `J/2026-02-19-hauru-experiment-registry.md:34-43` |
| R10 | Expérience **E1** « HYPOTHESIS SUPPORTED » à **99,95 %** | **Recalibrée** : 3 limites reconnues (mesure du temps de lecture, ratio structurel, corpus auto-généré 5,6 KB) ; E2 planifiée | « Honnêteté scientifique » | `J/2026-02-19-hauru-experiment-registry.md:61-72` |
| R11 | Reconstruction **bit-perfect (SHA256)** comme objectif d'E2 | → **préservation du sens**, mesurée par **BLEU/BERTScore** | « n'est pas réaliste pour du texte naturel » | `J/2026-02-19-hauru-v42-…:84-85` |
| R12 | Parallélisation **multiprocessing**/CPU | **NON** (D6 explicite) | Le goulot est le subprocess, pas le CPU (CPU = 0,07 % du temps) ; gain 14 s insuffisant | `J/2026-02-19-hauru-doltdb-optimization.md:24-26`, `:61-67` |
| R13 | **LLVM** (IR, JIT, passes custom, `inkwell`) | **REJETÉ** ; promu à la place : **WASM/Wasmtime/Extism** + crates Rust (`winnow`/`nom`, `binrw`/`deku`, `aho-corasick`) | « Mismatch fondamental » ; latence JIT = budget FUSE entier ; `rustc` compile déjà via LLVM | `J/2026-02-19-hauru-experiment-registry.md:99-120` |
| R14 | Alignement mots→atomes par **premier match** (`break`) | → **WSD POS-aware** avec classement des candidats | L'ordre d'insertion du dictionnaire — et non le contexte — déterminait le résultat | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:41-44` |
| R15 | Table `semantic_universals` | → table **`concepts`** | Requête initiale en « table not found » | `J/2026-02-19-hauru-experiment-registry.md:274`, `:281-282` |
| R16 | Ajouter les 5 opérations structurelles **comme atomes** | → **non** : « ce sont des opérateurs, pas des prédicats » → post-traitement `detect_structural_operators()` | Sémantique correcte | `J/2026-02-19-hauru-v27-wsd-structural-ops.md:56-58` |
| R17 | Détection de langue par `langdetect` seul | → **à corriger** (catalogue `lang` + fallback trigrammes) | Max Havelaar (NL)→`de`, Dom Casmurro (PT)→`de`, Os Lusíadas (PT)→`en` | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:35-41`, `:119-120` |
| R18 | Atomes ABS « inutiles pour les lettres » (v2.4) | Concepts **BEAUTÉ / MÉLANCOLIE** réintroduits en AMONT par des overrides | BEAUTÉ dépend d'INVARIANCE (ABS) : « non détectable dans le corpus littéraire » | `J/2026-02-18-hauru-session-atoms-abs.md:108` ; `J/2026-02-18-hauru-v23-…:27`, `:81-82` |

---

## 6. Artefacts produits

| Chemin | Rôle | Source |
|---|---|---|
| `S/seven_layers_engine.py` (**2 296 lignes**) | Moteur 7 couches au niveau paragraphe ; `CONCEPT_MAPPINGS`, `align_words_to_atoms()`, `_rank_candidates()`, `POS_CATEGORY_PREF`, `ATOM_CATEGORY`, `detect_structural_operators()`, `detect_paragraph_concepts(struct_ops=)`, classe `DoltDB` (~120 lignes), `step3_process_all_paragraphs()`, `step4b_corpus_quality_upgrade()` | `J/2026-02-18-reconstitue-seven-layers-100pct.md:38` ; `J/2026-02-19-hauru-doltdb-optimization.md:91-99` ; `J/2026-02-19-hauru-v27-…:73-76` |
| `S/morpho_semantic_bridge.py` + `S/test_morpho_semantic_bridge.py` | Pont analyse morphologique ↔ sémantique ; **90 tests** | `J/2026-02-18-reconstitue-seven-layers-100pct.md:28-29`, `:41` |
| `S/test_seven_layers.py` | Tests du moteur — **72 tests** | `J/2026-02-18-reconstitue-seven-layers-100pct.md:40` |
| `S/schema_v3_seven_layers.sql` ; `S/schema_*.sql` (**5 schémas**) | Schémas SQL v3 et schémas multiples du stockage unifié | `J/2026-02-18-reconstitue-seven-layers-100pct.md:42` ; `J/2026-02-17-…:83` |
| `S/import_panlang_v2.py` | Seed des atomes (`ATOMS_PREDICATES`, `ATOMS_EMOTIONAL`, `ATOMS_ABSTRACT`, `ATOMS_ENTITY`, `ATOMS_QUALITY`, `ATOM_DIMENSIONS`, `ATOM_NSM`, `ATOM_JACKENDOFF`, `ATOM_PUSTEJOVSKY`, `ATOM_DHATU`), `FORMULA_OVERRIDES_V23`, `compute_primary_category()`, `compute_dimension_coverage()`, `seed_abstract_atoms()` (Step 4c), `seed_entity_atoms`, `seed_quality_atoms` | `J/2026-02-18-hauru-session-atoms-abs.md:50-51`, `:90`, `:111` ; `S/import_panlang_v2.py:87-124`, `:840-888`, `:966-1002` |
| `S/gutenberg_multilingual_validator.py` | `ATOM_KEYWORDS` : **+608 mots-clés ABS**, puis **+5 blocs ENT** (~100 mots × 7 langues), puis **700 keywords QUAL** | `J/2026-02-18-hauru-session-atoms-abs.md:52-53` ; `J/2026-02-19-hauru-experiment-registry.md:413-416` ; `J/2026-02-19-hauru-v26-qual-atoms.md:91-92` |
| `S/gutenberg_ingest.py` (**~400 lignes**) | Download + analyse + matrice d'universalité + rapport E2 | `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:47` |
| `S/gutenberg_corpus/` | **37 textes**, 7 langues, **20 Mo** | `:48` |
| `S/gutenberg_exports/` | **37 exports JSON** + summary + matrice — **156 Ko** | `:49` |
| `S/gutenberg_run.log` | Log complet de l'exécution (45,2 min) | `:50` |
| `S/text_extractor.py` (**~420 lignes**) | `detect_format()` (magic numbers), dataclasses `ExtractionResult`/`ExtractedParagraph`, 6 extracteurs, CLI standalone | `J/2026-02-19-hauru-v40-v41-…:38-47`, `:80` |
| `S/document_analyzer.py` (**~310 lignes**) | `detect_language()`, `analyze_paragraph()`, `analyze_document()`, `_store_document_analysis()`, CLI argparse (`--lang`, `--format`, `--store`, `--verbose`, `--json`) | `J/2026-02-19-hauru-v40-v41-…:54-62`, `:81` |
| `S/semantic_serializer.py` (**~480 lignes**) | `SemanticExport` (schema version 1.0), `load_export()`/`save_export()`, CLI `export`/`compare`/`batch`/`e2-prep` | `J/2026-02-19-hauru-v42-…:26-31`, `:91` |
| Table Dolt **`document_analyses`** (**14 colonnes**) | Stockage des analyses de documents | `J/2026-02-19-hauru-v40-v41-…:58`, `:104` |
| `S/EXPERIMENT_REGISTRY.md` | Registre central : E1/E2, historique v0.1→v2.4b, chronologie 2020-2026, NA-001→NA-004 (**~180 lignes pour NA-004**), lacunes documentaires | `J/2026-02-19-hauru-experiment-registry.md:50-58`, `:366` |
| `Copilotage/IDEAS_INVENTORY.md` | Inventaire **130 → 133 idées**, 12 sections, 7 niveaux de maturité, §13 « Analyse de convergence » | `J/2026-02-19-hauru-experiment-registry.md:194-196`, `:226-227` |
| `Copilotage/elargissement-horizon-mathematiques-physique.md` | RFC mathématiques/physique (ENSEMBLE, FONCTION, PREUVE, GROUPE ; ÉNERGIE, FORCE, CHAMP ; Noether ; Curry-Howard-Lambek) | `J/2026-02-18-hauru-session-atoms-abs.md:70`, `:118` |
| `Copilotage/AGENT_CONVENTION.md` + `.github/copilot-instructions.md` | Règle du journal obligatoire (4 règles Copilot repo-wide) | `J/2026-02-18-hauru-session-atoms-abs.md:82-83`, `:92-93` |
| `scripts/hooks/pre-commit` | Hook bloquant : refuse un commit sans entrée de journal du jour | `J/2026-02-18-hauru-session-atoms-abs.md:84`, `:94` ; `J/2026-02-19-hauru-experiment-registry.md:154` |
| `Copilotage/journal/INDEX.md` | Index auto-généré des journaux (mis à jour à chaque session) | `J/2026-02-19-hauru-experiment-registry.md:145`, `:252` |
| `S/ARCHITECTURE_UNIFIED_DOLT.md` | Stockage unifié 3 niveaux, 17 tables | `J/2026-02-17-…:27`, `:79` |
| `S/PROPOSITION_SOUS_PRIMITIFS_EMOTIONNELS.md` | RFC des 8 axes Panksepp | `J/2026-02-17-…:80` |
| `S/SYNTHESE_GUTENBERG_VALIDATION.md` / `S/ANALYSE_GAPS_RECONSTRUCTION.md` | Synthèse de validation multilingue / analyse des gaps v3 | `J/2026-02-17-…:81-82` |
| `S/dolt_unified_storage.py`, `S/setup_dolt_acl.py`, `S/test_branch_acl.py` (14/14), `S/test_cascade_topology.py` (20/20), `S/quarantine_tier_c.py`, `S/poc_reconstruction_phrases.py` | Stockage unifié, ACL, tests ACL, tests cascade, quarantaine, POC phrase-level | `J/2026-02-17-…:73-78` |
| `SANDBOX/dolt-concept-store/{schema.sql, init_dolt.py, demo_workflow.py, rust_bridge_stub.py, requirements.txt, README.md, .gitignore}` | Première infrastructure Dolt + **stub du futur bridge Rust** | `J/2026-02-16-…:23-28`, `:38-39` |
| `experiments/dhatu/report.py` + `validator.py` | Typologie Dhātu v0.1, génération automatique et mode autopilote | `J/2025-09-04-…:20-21`, `:47` |
| `e2e/playwright.config.js`, `tests/smoke.spec.js`, `tests/research.spec.js` | Premiers tests e2e (smoke + pages recherche) | `J/2025-09-04-…:49` |
| `scripts/aggregate_submodule_docs.py`, `scripts/generate_modules_docs_index.py`, `scripts/split_to_submodule` | Agrégation docs sous-modules, index modules auto, découpage en sous-module | `J/2025-09-05-…:38-39` ; `J/2025-09-03-…:42`, `:57` |
| `cleanup/backup_20250906_140652/`, `cleanup/backup_20250906_143516/` | Backups des phases 1 et 2 du nettoyage (conservés) | `J/2025-09-06-…:26`, `:31`, `:36` |
| `src/panini_fs_chunker.py`, `web-ui/`, `src/` (EBML, keyframes, fingerprinting audio) | PaniniFS core v0.2.0 : chunking vidéo, UI de déduplication, parsing média | `J/2025-11-13-…:46-48` |
| `.github/workflows/copilotage-*.yml`, `owner-labeler.yml`, `validate-agent-session.yml` | Automatisation du copilotage et des journaux | `J/2025-09-02-…:39-43` |

---

## 7. Vocabulaire introduit / abandonné

### Introduit dans ce périmètre

**Ontologie et atomes** : *atome* (primitif sémantique) ; les catégories **ENT / PROC / QUAL / ABS** ; *ABS = Abstraction* (sāmānya ; DOLCE *Abstract*, BFO *Generically Dependent Continuant*) ; *layer 3a/3c/4/5/6* (prédicats, émotionnels, abstraits, entités, qualités) ; `ATOMS_PREDICATES`, `ATOMS_EMOTIONAL`, `ATOMS_ABSTRACT`, `ATOMS_ENTITY`, `ATOMS_QUALITY` ; `ATOM_DIMENSIONS`, `ATOM_NSM`, `ATOM_JACKENDOFF`, `ATOM_PUSTEJOVSKY`, `ATOM_DHATU` ; `compute_primary_category()` ; `compute_dimension_coverage()` ; **7 dimensions irréductibles** ; *sous-primitifs émotionnels* ; *atome-signature* / *atom-set*.

**Concepts et qualité** : `CONCEPT_MAPPINGS` ; `FORMULA_OVERRIDES_V23` ; **tiers A / B / C** ; *Tier Q* (disparu en v2.3) ; `validity_score` ; *quarantaine de concepts* ; *revalidation* ; *re-décomposition* ; *preuve empirique* (seuils ≥20→A, ≥5→B) ; `step4b_corpus_quality_upgrade()`.

**Linguistique** : **WSD POS-aware** ; `_rank_candidates()` ; `POS_CATEGORY_PREF` ; **opérations structurelles** NEG/QUANT/MOD avec *portée* (±3 mots, même clause) ; flags `negated` / `quantified` / `modal` ; *note de désambiguïsation* `[WSD:POS→CAT, rejected=…]` ; *pont morpho-sémantique* ; *alignement mots→atomes*.

**Moteur et mesures** : **moteur 7 couches** (*syntax, alignment, morphology, register, discourse, prosody, cultural referents*) ; *analyse phrase-level* / *paragraph-level* ; *couverture 100 %*, *paragraphes orphelins* ; **universality score** ; *cosine similarity d'atomes* ; *operator similarity* ; **atome universel (strict / ≥1 détection)** ; *corpus curé vs exhaustif* ; *matrice cross-langue* ; *profil sémantique* ; `SemanticExport` ; *schema version 1.0*.

**Infrastructure** : **concept store** ; **Dolt « Git-for-data »** ; *branches / fork / `dolt_branch_control`* ; **topologie de distribution cascade** ; `DoltDB` (classe avec fallback) ; `flush_batches()` ; *« cache calculé »* ; *« le code EST la source de vérité »* ; *pipeline 100 % déterministe* ; `document_analyses` ; *magic numbers*.

**Processus et gouvernance** : **journal obligatoire** ; *hook `pre-commit` bloquant* ; *journal automatique* (`JOURNAL_AUTO_*`) ; *journal reconstitué* ; **registre des expérimentations** ; **E1 / E2** ; **NA-001 → NA-004** ; *dépréciation de « Phase N »* ; *versions sémantiques* (vX.Y) ; *inventaire d'idées* ; *audit panoramique* ; *coquilles vides* ; *trou noir Phases 18-34* ; *analyse de convergence* ; **mega-hub** ; *raisonneur hybride* ; *Knowledge OS* ; *pont neuro-géométrique* ; *thèse unificatrice* (universalité, compositionnalité, calculabilité, gouvernance).

### Abandonné / déprécié

« **Phase N** » (trois systèmes concurrents, dépréciés) ; **Tier Q** ; **EMOTION** comme atome unique (conservé seulement « for legacy parsing », `S/import_panlang_v2.py:124`) ; **mdwiki-next** ; les workflows **Peaceiris** legacy ; l'action `auto-pr-merge` et `deploy-docs-auto.yml` ; la table **`semantic_universals`** ; l'alignement par **premier match** ; la **catégorie codée en dur** dans `compute_primary_category()` ; le **`REPLACE INTO`** comme mécanisme d'upsert ; **LLVM / Cranelift** comme piste d'accélération ; la **reconstruction bit-perfect SHA256** comme objectif réaliste ; la **parallélisation CPU** comme priorité ; `deploy-docs-auto.yml`. Sont également **implicitement abandonnés** faute d'existence : **HDF5**, **Parquet**, **zstd**, **word embeddings** — jamais convoqués dans les 20 journaux.

---

## 9. Contradictions ou tensions repérées

1. **Compteurs de « concepts » non alignés.** Le mot « concepts » désigne tantôt la table Dolt `concepts`, tantôt le dictionnaire `CONCEPT_MAPPINGS`. Séquence : 104 concepts (v2.3, `J/2026-02-18-hauru-v23-…:8`), 105 concepts en base (v2.4b, `J/2026-02-19-hauru-experiment-registry.md:290`), 95 concepts à l'audit NA-004 (`:326`), puis « 105 → **120** concepts » attribué à `CONCEPT_MAPPINGS` (`J/2026-02-19-hauru-v26-qual-atoms.md:58`, `:97`). Le §14 v2.5 annonce « 95 → 105 concepts » (`:421`) alors que la base était **déjà** à 105 : les deux compteurs se croisent sans être distingués.
2. **Score de qualité global : 0,673 (v2.4b) puis 0,667 avec un « +0,017 » (v2.7).** `J/2026-02-19-hauru-experiment-registry.md:294` donne **0,673** ; `J/2026-02-19-hauru-v27-wsd-structural-ops.md:87` donne **0,667 (+0,017)** — soit un point de départ implicite de **0,650**. Aucune explication du recul de 0,673 → 0,667 (probablement l'effet du passage de 105 à 120 concepts, non dit).
3. **Overrides v2.3 : « 24 → 27 » avec 4 items énumérés.** Le titre et la métrique disent *24 → 27* et « **Ajout de 3 overrides supplémentaires** », mais **quatre** couples sont listés avec leurs formules (BEAU/BEAUTÉ, ENTENDRE/SENTIR, IMAGINER/INVENTER, LIEU/MUR) (`J/2026-02-18-hauru-v23-…:23-31`). Le compte d'items ne recoupe pas le delta annoncé.
4. **« Pas besoin de backup DB » vs « Configurer DoltHub remote pour backup ».** Décision prise le même jour : le code est la source de vérité (`J/2026-02-18-hauru-session-atoms-abs.md:33`) et, dans la même liste de prochaines étapes, la configuration d'un **remote DoltHub pour sauvegarde** (`:114`).
5. **Taille du corpus annoncée vs mesurée.** D1 annonce « **3,1M mots** » (`J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:20-21`) ; T1 mesure **2 992 194 mots (~3M)** (`:57`). Écart de ~3,6 %, non expliqué.
6. **Tableau par langue incohérent avec le total.** La somme des lignes (EN 1 266 K + FR 725 K + ES 451 K + DE 261 K **+82 K** + IT 288 K ≈ **3 073 K**) dépasse le total mesuré (**2 992 K**) d'environ **81 K**, soit exactement le « +82 K » ajouté au DE. La répartition des textes NL/PT mal classés et leur inclusion dans le total sont **ambiguës** — d'où le `(?)` posé en §4.
7. **« 24 commits » revendiqués pour le 2025-09-03**, alors que `git log --since/--until` sur la journée de l'arbre courant en compte **26**. Écart de délimitation temporelle (fuseaux) ou de comptage ; non élucidable depuis les journaux.
8. **« 494 commits dans Panini-FS »** (`J/2026-02-19-hauru-experiment-registry.md:162`, `:269`) vs **472** sur `HEAD` et **571** sur `--all` dans l'arbre inspecté. La valeur du journal n'est pas reproductible telle quelle (état de branche/checkout différent) : la citer comme déclarative, non comme vérifiée.
9. **25 vs 28 workflows désactivés.** 25 en 2025-11-13 (`J/2025-11-13-…:40-42`) ; 28 comptés à l'audit du 2026-02-19 (`J/2026-02-19-hauru-experiment-registry.md:190`). Aucune réconciliation.
10. **Détections ABS dès la v2.4 alors que les keywords avaient été déclarés inopérants.** La v2.3 exclut explicitement les atomes ABS des `CONCEPT_MAPPINGS` « sans atomes ABS » (`J/2026-02-18-hauru-v23-…:36-38`), et la v2.4 démontre que les keywords ABS contenaient des mots littéraires très courants. Autrement dit, un **filtre fondé sur une hypothèse fausse** a bridé la couverture pendant au moins une révision.
11. **Sémantique de `--no-dolt` vs objectif d'ingestion Dolt.** L'ingestion du corpus est faite en mode `--no-dolt` (« stockage Dolt différé », `J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:23-27`) ; l'étape suivante annoncée est de relancer pour **stocker les 37 analyses** (`:121-122`). À la fin du périmètre, le corpus n'est donc **pas** dans la base, ce qui affaiblit la thèse du « cache reconstructible » pour ces données-là.
12. **Process long vs journal obligatoire.** Le pipeline v2.4b tourne **2h30+** (`J/2026-02-19-hauru-experiment-registry.md:267`) alors que le hook interdit tout commit sans entrée de journal du jour : la contrainte « journal obligatoire » et la contrainte « ne pas committer pendant un process » coexistent, ce qui a produit un **report de commit** assumé (`:74-82`).
13. **La « couverture 100 % » des paragraphes (2026-02-18) est battue en brèche** par le tableau d'extraction du v4.1 : `index.html` donne **0 paragraphe** et Alice passe de **816 à 814** paragraphes après nettoyage ; la couverture de 100 % porte donc sur un corpus et un découpage donnés, pas sur les documents réels (`J/2026-02-18-reconstitue-seven-layers-100pct.md:33-34` vs `J/2026-02-19-hauru-v40-v41-…:73`, `:93`).
14. **Écart entre l'ampleur de l'écosystème et sa documentation.** « seulement 15 (12 %) » des ~130 idées documentées (`J/2026-02-19-hauru-experiment-registry.md:167-171`) ; **~70 fichiers Python vides** ; **7 repos coquilles vides** ; **28 workflows désactivés** : le journal lui-même qualifie l'ensemble de « plan fantôme d'automatisation jamais implémenté » (`:188-189`).

---

## 10. Synthèse en 15 lignes

1. Périmètre : **20 journaux, 2 054 lignes**, du 2025-09-02 au 2026-02-19, dans `modules/core/filesystem/Copilotage/journal/` ; **10 journaux reconstitués** depuis `git log` le 2026-02-18 et **10 journaux de session/version** écrits en direct.
2. Deux machines : **totoro** (septembre 2025, gouvernail documentaire) puis **hauru** (Xeon E5-2650, 8c/16t, 62 GB RAM) à partir du 2025-11-12 ; deux trous annoncés (~2 mois et ~3 mois).
3. Le versant « ingénierie » commence par la **gouvernance** : workflows de vérification des journaux dans les PR (PR #52), owner-labeler humain/agent, index de journaux auto-généré — l'ossature qui rendra ce corpus documentaire possible.
4. Puis la **mémoire du projet devient une règle** : journalisation automatique par hooks Git (2025-11-12), et surtout, le 2026-02-18, **journal obligatoire** (convention d'agent + instructions Copilot + **hook `pre-commit` bloquant**) après constat de **3 mois de décisions architecturales non documentées**.
5. La réorganisation du dépôt (externalisation en sous-modules, cleanup en 3 phases avec backups horodatés, puis `.disabled` de 25 workflows) explique la forme actuelle du corpus : un cœur `filesystem`, des modules satellites, et une CI longtemps dormante.
6. Le tournant scientifique est le **concept store Dolt** (« Git-for-data », PR #88) : 17 tables, ACL 14/14, cascade 20/20, puis 42 tables+vues et 105 concepts.
7. La décision-clé est philosophique : **la base est un cache calculé, reconstructible en 3 commandes** — « le code EST la source de vérité », pipeline 100 % déterministe, sans ML/LLM.
8. Le socle linguistique est un empilement explicite : **ontologie 4 catégories (ENT/PROC/QUAL/ABS, convergente DOLCE/BFO/SUMO)**, **NSM de Wierzbicka**, **primitifs de Jackendoff**, **qualia de Pustejovsky**, **endurant/perdurant BFO/DOLCE**, **core knowledge de Spelke**, **7 systèmes affectifs de Panksepp**, **aspect de Vendler**, **racines dhātu de Pāṇini**.
9. **ABS signifie « Abstraction »** (sāmānya ; DOLCE *Abstract*, BFO *Generically Dependent Continuant*) — ce n'est pas un sigle opaque : c'est la 4e catégorie ontologique, dominée par STRUCTURE + RELATION.
10. Trois ajouts d'atomes structurent la période : **7 ABS** (v2.3), **5 ENT** (v2.5), **5 QUAL** (v2.6) → **35 atomes, 4/4 catégories couvertes, 120 concepts**.
11. Un renversement exemplaire : le code affirmait que les ABS n'apparaissent pas dans la littérature ; la mesure donne **291 détections ABS** et fait passer l'activation de **76 à 92/104 concepts (+21 %)** — « hypothèse fausse » reconnue.
12. Gain d'ingénierie le plus spectaculaire : le goulot n'était pas le CPU (**0,07 %** du temps, ratio 1:1469) mais le `subprocess` (**635 ms**/INSERT) — passage au **protocole MySQL** + `executemany()` : **3,9 h → 16,0 s, ×877**.
13. Mesures d'universalité : **13 atomes universels / 28 (46,4 %)** sur 37 textes et 2 992 194 mots ; cosine EN↔FR 0,905 à l'échelle du corpus ; mais seulement **3/28 (10,7 %)** en universel strict → verdict « **NEED MORE ATOMS** » ; Alice EN↔FR donne un **universality score de 0,8671** (cosine 0,9307, Jaccard 0,7647).
14. Deux échecs assumés et documentés : **LLVM REJETÉ** (mismatch fondamental ; WASM + crates Rust promus à la place) et **E1 recalibrée** (99,95 % de fidélité ramenée à ses 3 limites) ; la **parallélisation CPU** est explicitement refusée.
15. Trois réalisations majeures : (a) un **système de journalisation infaillible** qui a produit le corpus que nous dépouillons ; (b) le **moteur 7 couches** à 100 % de couverture (87→0 orphelins) piloté par une ontologie de 35 atomes en 4 catégories ; (c) la chaîne **extraction → analyse → sérialisation** (`text_extractor.py`, `document_analyzer.py`, `semantic_serializer.py`) qui rend les analyses comparables — roadmap **NA-004 déclaré COMPLET** au 2026-02-19.
