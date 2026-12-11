# Annexe A — Inventaire des sources et chronologie des sessions

> **Statut de cette annexe.** Inventaire établi par mesure directe sur l'arbre de travail (`wc -l`, `wc -c`, `md5sum`, `grep`), non par estimation. Les compteurs de lignes et d'octets sont ceux du dépôt au moment de la rédaction ; les valeurs portées entre parenthèses par les fiches d'extraction peuvent différer d'une unité (fichier sans saut de ligne final) — c'est signalé au cas par cas.
>
> **Conventions.** « Date portée » = date déduite du nom de fichier ou de l'en-tête. « Date réelle » = période effectivement décrite, quand le fichier la documente. Toute divergence est signalée par ⚠. Toute information non établissable est marquée `(?)`.
>
> **Périmètre chiffré.** Le périmètre A.1 compte **172 fichiers de journal** : 35 (hub) + 67 (research) + 63 (module filesystem) + 7 (research/copilotage). Le périmètre A.3 compte **65 documents** de doctrine et de spécification.
>
> ⚠ **Écarts entre les volumes annoncés et les volumes mesurés.** Le cahier des charges de cette annexe annonçait « 6 fichiers `JOURNAL_AUTO_*_hauru.md` » (mesuré : **5** dans le hub, **3** dans `research/copilotage/journal/`, soit **8** ; plus 3 copies supplémentaires dans des sous-dossiers de modules = **11** dans tout le dépôt), « 25 fichiers » dans `research/philosophy-theory/` (mesuré : **28**), « 14 fichiers » dans `research/docs/` (mesuré : **11**), « 9 fichiers » `research/REPRISE_v*.md` (mesuré : **7**). Les volumes mesurés font foi ci-dessous.

---

## A.1 — Les quatre gisements de journaux de bord

### A.1.1 — Gisement 1 : hub `docs/journal-de-bord/`

**35 fichiers `.md` · 126 367 lignes · 10 084 840 octets.**
Dépôt : *hub* `Panini`. Aucun sous-dossier. Fiches concernées : S1 (14 fichiers), S2 (2), S3 (2), S4 (1), S5 (4), S6 (2) = **25 fichiers dépouillés** ; **10 fichiers sans fiche** (05-06, 05-07, 05-11, 05-12, 05-19, 07-26, 07-31, 09-07, 09-08, README).

| Fichier | Lignes | Octets | Date portée | Sections § couvertes | Nature | Résumé en une ligne |
|---|---:|---:|---|---|---|---|
| `2025-09-07.md` | 245 | 10 613 | ⚠ 2025-09-07 (titre) — **rédigé rétrospectivement en mai 2026**, couvre sept. 2025 → 22 avr. 2026 | §141 (seul marqueur, renvoi) | récit rétrospectif | Journal rétroactif unique pour les 9 dhātu optimaux, la géométrie dhātu, la réorganisation de nov.-déc. 2025 et l'annonce du pivot d'avril 2026 (S1 #1) |
| `2026-04-22.md` | 2 173 | 169 216 | 2026-04-22@08h33 — ⚠ « Session de travail longue (**~2 jours**) » | §1-§70 (numérotation non contiguë : §19 absent, §14 présent 3× dont une fois vide) | récit | Pivot théorique fondateur : choix du nom « nipada », primitives, YAML trinaires supprimés, bascule vers la « couche 3 » (S2) |
| `2026-04-23.md` | 846 | 42 891 | 2026-04-23@08h31 — ⚠ **7 sous-journaux** (08h31, 10h06, 10h26, 11h19, 13h21, 13h58, 14h30) | §71-§79 (la plage §71-§78 + renvoi §79) | récit | Sept sessions en une : passage à l'empirique, sentence-transformers, premiers tests de falsification (S2) |
| `2026-04-24.md` | 1 616 | 100 305 | 2026-04-24@07h05 — ⚠ **couvre le 24 ET le 25** (commits de §98-§100 datés du 25) | §79-§103 | récit | Traduction circulaire bit-perfect, 5ᵉ atome SUJET(11), V6 (ω=30030), correctif de date « 1 fichier/jour » (S3) |
| `2026-04-25.md` | 1 201 | 105 077 | 2026-04-25 | §101-§136 (+ rappel condensé §94-§100 en l.1117-1120) | récit | Pivot encyclopédique, V7 MODALITÉ(17), puis bascule V8_math / V14 (ω=13 082 547 408 856 533 030) (S3) |
| `2026-04-26.md` | 2 501 | 154 406 | 2026-04-26 (rotation de minuit explicitement journalisée) | §135-§201 | récit | **La** session méthodologique : parser LaTeX, corpus réel, auto-falsification, verdict révisé par analyse de puissance, CONFIRMATION, puis 8 sections à renverser ses propres conclusions topologiques (S4) |
| `2026-04-27.md` | 819 | 32 975 | 2026-04-27 — ⚠ au moins **deux continuations distinctes** ; le fichier se croit « ≈700 » puis « ≈900 » lignes (réel : 819) | §195-§209 | récit | Montée en charge : H5 cross-validation, H2 arêtes anti-documentées, LOO par arête, nettoyages négatifs, V_OPT v2 (S5) |
| `2026-04-29.md` | 305 | 28 131 | 2026-04-29 (« Journée 4 du programme NIPADA v0.4.0-α ») | §206c-§209 | récit | Densification par cellules (4 × 70 œuvres), déduplication cross-époque, 490 œuvres (S5) |
| `2026-04-30.md` | 224 | 18 230 | 2026-04-30 — ⚠ annonce la traversée de minuit vers un nouveau fichier | §206q-§213 | récit | Fin des catalogues, pipeline, V_OPT v3, commits planifiés sans hash (S5) |
| `2026-05-01.md` | 299 | 13 415 | 2026-05-01 — ⚠ **deux temps et changement de machine** (submodule `research/` non initialisé, lecture depuis `../Panini-Research/`) | §210a-§217 | récit | Propagation V14 par voisinage, double falsification, corpus v212f, V_OPT v4, LOO — 8 hashes réels (S5) |
| `2026-05-02.md` | 304 | 12 958 | 2026-05-02 — ⚠ **5 sessions**, dont les sessions 4 et 5 postérieures au 05-02 | §217-§231 | récit | Optimisation combinatoire du graphe (Phase F), plan de ~100 étapes, tag `v0.4.0-alpha-milestone-1` prévu (S6) |
| `2026-05-05.md` | 182 | 7 333 | 2026-05-05 (pas de discordance détectée) | §258-§259 (contexte §221v-§258) | récit | Scan exhaustif single-node §259 sur graph v15r, simulations k=8→15, création v15s, revalidation « RECORD » (S6) |
| `2026-05-06.md` | 192 | 8 078 | 2026-05-06 | §260-§264 | récit | Reconstruction corpus v260 (3 chantiers), Gutenberg fetcher + tradition-out CV, patch structure hiérarchique, déduplication par chapitre, corpus prophétique — **sans fiche d'extraction** `(?)` |
| `2026-05-07.md` | 273 | 11 939 | 2026-05-07 | §265-§272 | récit | Backlog scripts, graphe v18p (tri-cluster sémantique), LOO sur 116 textes, extension corpus, couche phrasème/MWE multilingue — **sans fiche** `(?)` |
| `2026-05-11.md` | 179 | 13 713 | 2026-05-11 — ⚠ évoque une session antérieure du **10 mai 2026** non journalisée | aucun § | récit | Audit de cohérence documentaire du repo hub : 8 catégories d'incohérences ; session 2 = audit documentaire ; session 3 = archivage des références Colab — **sans fiche** `(?)` |
| `2026-05-12.md` | 60 | 4 259 | ⚠ titre « 2026-05-12 » **mais contient une section datée « Grand ménage de la documentation (15 mai 2026) »** | aucun § | récit | Consolidation et purge documentaire « Single Source of Truth », intégration des modules Panini dans `modules/`, puis ménage du 15 mai — **sans fiche** `(?)` |
| `2026-05-19.md` | 33 | 1 904 | 2026-05-19 — ⚠ réfère à la session du 15 mai | aucun § | récit | Synchronisation des submodules (merge `-X theirs` sur research), bump des pointeurs, harmonisation de la politique de journal — **sans fiche** `(?)` |
| `2026-07-26.md` | 31 | 1 337 | 2026-07-26 — ⚠ **homonyme d'un fichier de contenu différent** dans `research/docs/journal-de-bord/` (15 l.) | §899-§900 (renvoi) | récit | Mise à jour globale des repos et submodules (3 sous-modules avancés), passage de research de detached HEAD à `main` — **sans fiche** `(?)` |
| `2026-07-31.md` | 57 | 3 385 | 2026-07-31 — ⚠ **homonyme d'un fichier de contenu différent** dans research (125 l.) | aucun § | récit | Optimisation du workspace pour la machine Hauru (2× Xeon E5-2687W v3, 125 Go, 2× RTX 5000), corrections d'imports — **sans fiche** `(?)` |
| `2026-09-07.md` | 33 | 2 699 | 2026-09-07 | aucun § | récit | Sync/bump des 15 submodules : 13 déjà au tip, 2 en retard (`ontowave`, `research`) ; orphelin `research/deployments/nipada-public` — **sans fiche** `(?)` |
| `2026-09-08.md` | 19 | 1 357 | 2026-09-08 — ⚠ **homonyme d'un fichier de contenu différent** dans research (718 l.) | aucun § (porte G1-G4) | récit | Bump `research` `81750710d`→`9d3539c64` (G1-G4 vertes, 722 tests, DTP 48/48, R²=0.909139 reproduit), clarification noyau ↔ NIPADA, 12 copilot-instructions alignées — **sans fiche** `(?)` |
| `JOURNAL_MISSION_AUTONOMIE_20250920.md` | 64 | 2 461 | 2025-09-20, 10:21 (dernière ligne `:63`) | aucun | auto (rapport de mission) | Rapport de mission d'autonomie : formation agent en 10 étapes, quiz 6/6, conformité 95 %, doc 100 % (S1 #4) |
| `JOURNAL_SESSION_2025-11-11_hauru_reconstruction.md` | 541 | 12 898 | 2025-11-11, ~2h30 (durée `:532`) | aucun | récit (reconstruction post-perte) | Reconstruction après perte de données : reconstitution du 8 → 11 nov., leçons critiques, système de journalisation « infaillible » (S1 #9) |
| `JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md` | 168 | 5 847 | ⚠ **en-tête « 19 Janvier 2025 »** pour une session de **septembre 2025** (même session, même commit `30916a2` que le fichier `20250919`) | aucun | récit | Géométrie des dhātu sur GPU RX 480 (OpenGL 4.6, compute shaders) : CPU 5 764 → GPU 69 168 texts/sec, ×12 (S1 #2) |
| `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md` | 139 | 5 416 | 2025-09-19 | aucun | récit | Relations dhātu portées en espace vectoriel 9D avec seuils 0.3/0.7 ; inclusion 99.2 %, exclusion 97.8 % ; « 20 langues » (S1 #3) |
| `lessons_learned.md` | 42 | 1 560 | 2025-09-20 (`:4`) | aucun | récit (leçons) | Leçons de la mission `mission_20250920_110201` (infrastructure d'autonomie, issue #10) (S1 #8) |
| `rapport_rattrapage_20250920.md` | 145 | 4 729 | 2025-09-20 | aucun | récit (rapport) | État système : 478 documents, 2 654 atomes, 108 patterns ; bottlenecks CPU ~16 %, RAM ~11 %, GPU ~10 % ; 9 actions (S1 #7) |
| `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md` | 139 | 6 391 | 2025-09-28, 1h40 (`:5`) | aucun | récit (rapport) | Migration FEEL→Panksepp : 9 modèles comparés, 13 émotions retenues, composabilité 83.5 %, oxymores créatifs (S1 #11) |
| `session_onboarding_ecosysteme_20250920.md` | 160 | 6 452 | 2025-09-20, 10:19 (`:123`) | aucun | récit | Onboarding complet de l'écosystème par un agent Claude-3.5-Sonnet : 10 étapes, conformité 95 %, 4/5 outils (S1 #5) |
| `README.md` | 52 | 2 509 | non daté (document d'index vivant) | renvois §71→§271 | index | Index des journaux de bord, structure type d'un journal, conventions de nommage |
| `JOURNAL_AUTO_2025-11-11_hauru.md` | 5 558 | 448 179 | 2025-11-11 (host `hauru`) | aucun | **auto** | Journal automatique de commits : **4 commits**, 21:42:42 → 22:30:57 (voir A.2) |
| `JOURNAL_AUTO_2025-11-12_hauru.md` | 104 946 | 8 750 835 | 2025-11-12 (host `hauru`) | aucun | **auto** | Journal automatique de commits : **10 commits**, 09:01:27 → 20:42 — 99,7 % liste de fichiers (voir A.2) |
| `JOURNAL_AUTO_2025-11-13_hauru.md` | 1 565 | 49 792 | 2025-11-13 (host `hauru`) | aucun | **auto** | Journal automatique de commits : **24 commits**, 00:27:31 → 23:59 (voir A.2) |
| `JOURNAL_AUTO_2025-11-14_hauru.md` | 480 | 15 231 | 2025-11-14 (host `hauru`) | aucun | **auto** | Journal automatique de commits : **5 commits**, 00:00:35 → 14:32 (voir A.2) |
| `JOURNAL_AUTO_2025-12-24_hauru.md` | 776 | 28 319 | 2025-12-24 (host `hauru`) | aucun | **auto** | Journal automatique de commits : **17 commits**, 11:05:10 → 14:20 (voir A.2) |

**Anomalies de datation du gisement 1.** (a) `JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md` porte « 19 Janvier 2025 » alors qu'il décrit la session du 19 septembre 2025 (artefact de nommage, confirmé par fiche S1) ; (b) `2025-09-07.md` est rédigé en mai 2026 et narre des faits postérieurs à sa date portée ; (c) `2026-04-22.md`, `2026-04-23.md`, `2026-04-24.md`, `2026-04-27.md`, `2026-05-02.md` sont des fichiers « un jour » couvrant plusieurs sessions ou plusieurs jours ; (d) `2026-05-12.md` contient une section datée du 15 mai ; (e) `2026-04-28.md` (côté research) et `2026-07-26.md` (côté research) sont explicitement vides ou sans session.

---

### A.1.2 — Gisement 2 : sous-module `research/docs/journal-de-bord/`

**67 fichiers (66 `.md` + 1 `.gitkeep`) · 44 810 lignes · 2 229 575 octets** — hors `session-logs/`.
Dépôt : sous-module `research/` (`Panini-Research`). Un sous-dossier non dépouillé : `session-logs/` = **1 fichier** `2026-09-10-session-abe7319c.jsonl.zstd`, 21 284 522 octets (log brut de session, non lisible comme texte).
Fiches concernées : S7 (13), S8 (9), S9 (8), S10 (9), S11 (12) = **51 fichiers dépouillés**. **10 fichiers sont des copies strictement identiques du hub** (04-22 → 05-02) et donc couverts par les fiches S2 à S6, qui citent le chemin du hub. **6 fichiers ne sont couverts par aucune fiche** : `2026-04-28.md`, `2026-05-03.md`, `2026-05-04.md`, la version *research* de `2026-05-05.md` (divergente de celle du hub), `README.md` et `.gitkeep`.

| Fichier | Lignes | Octets | Date portée | Sections § couvertes | Nature | Résumé en une ligne |
|---|---:|---:|---|---|---|---|
| `2026-04-22.md` | 2 173 | 169 216 | 2026-04-22 | §1-§70 | récit (**copie conforme du hub**) | Identique au fichier du gisement 1 (md5 vérifié) — pivot fondateur |
| `2026-04-23.md` | 846 | 42 891 | 2026-04-23 | §71-§79 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-04-24.md` | 1 616 | 100 305 | 2026-04-24 — ⚠ couvre 24 et 25 | §79-§103 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-04-25.md` | 1 201 | 105 077 | 2026-04-25 | §101-§136 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-04-26.md` | 2 501 | 154 406 | 2026-04-26 | §135-§201 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-04-27.md` | 819 | 32 975 | 2026-04-27 | §195-§209 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-04-28.md` | 21 | 558 | 2026-04-28 | §206p (renvoi) | récit — **quasi vide** | « Jour sans session active. Pas de commit dans les repos Panini ou Panini-Research ce jour. » ; ne consigne que l'état d'entrée |
| `2026-04-29.md` | 305 | 28 131 | 2026-04-29 | §206c-§209 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-04-30.md` | 224 | 18 230 | 2026-04-30 | §206q-§213 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-05-01.md` | 299 | 13 415 | 2026-05-01 | §210a-§217 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-05-02.md` | 304 | 12 958 | 2026-05-02 | §217-§231 | récit (**copie conforme**) | Identique au hub (md5 vérifié) |
| `2026-05-03.md` | 56 | 2 526 | 2026-05-03 | §225b-§232 | récit | Extension Greco-Latin et corpus islamique ; commits `7611bdc7`, `c9654763`, `07fe7524`, `3d05a71b`, `6a9a57a5` — **sans fiche** `(?)` |
| `2026-05-04.md` | 45 | 1 650 | 2026-05-04 | §225-§233 | récit | Session courte en soirée : **PREMIER RÉSULTAT POSITIF** de la falsification Nipada (§233, R²_merged=0.1586, z=342.7) — **sans fiche** `(?)` |
| `2026-05-05.md` | 220 | 7 871 | 2026-05-05 | §221v-§243 | récit — ⚠ **contenu DIFFÉRENT du fichier homonyme du hub** | Concentre le **matin** (§234 Platon + Aristote `8b25e432`, §234-§243) ; le hub porte le §259 de l'après-midi |
| `2026-05-20.md` | 24 | 1 945 | 2026-05-20 | §271 | récit — **quasi vide** | Configuration des agents (prologue explicitement « hors science »), 0 hash cité (S7) |
| `2026-05-21.md` | 958 | 45 265 | 2026-05-21 — ⚠ contient une session datée du **22** (`:863`) | §271-§302 | récit | Densification encyclopédique L1-L5, falsifications §273/§276, H_lang ; 12 hashes (S7) |
| `2026-05-22.md` | 1 358 | 65 712 | 2026-05-22 — ⚠ contient §319A/§319B datés « 2026-05-24 » (`:899`, `:915`) | §299-§327 | récit | Corrections de graphe v22→v28, V_OPT v6, émergence de la loi de puissance α=0.67 ; 6 hashes (S7) |
| `2026-05-23.md` | 989 | 47 699 | 2026-05-23 — ⚠ contient « §339a COMPLET » daté 2026-05-24 (`:965`) | §317-§339 | récit | Sprint ISO, **milestone R²=0.909139**, fermeture locale ; 4 hashes (S7) |
| `2026-05-24.md` | 902 | 41 989 | 2026-05-24 | §339a-§353 | récit | Publication, pipeline signataire versionné, pragmatique/interprétation, cartographie des ambiguïtés ; **contient la section de redressement des journaux antérieurs** (`:129-143`) ; 14 hashes (S7) |
| `2026-05-25-bis.md` | 95 | 3 548 | 2026-05-25 (session 2) | §363-§364 | récit | Encyclopédie Nipada V2 (schéma V14-natif) + pipeline Wikipedia EN/FR/DE ; 1 hash (S7) |
| `2026-05-25.md` | 330 | 14 464 | 2026-05-25 | §334-§362 | récit | Profils linguistiques N1-N5, décomposition d_profile N1/N2/N3 vs d_topo, fix slot-filler pragma ; 4 hashes (S7) |
| `2026-05-25-ter.md` | 186 | 7 528 | 2026-05-25 (session 3) | §363-§365 | récit | Reprise plus détaillée du §364 (Wikipedia Dump Pipeline) déjà traité dans `-bis` — redondance assumée (S7) |
| `2026-05-26.md` | 412 | 16 117 | 2026-05-26 | §365-§369 | récit | Encyclopédie V2.1, enrichissement Wikipedia complet ; 3 hashes (S7). ⚠ La fiche S7 annonce 413 lignes (mesuré : 412) |
| `2026-05-28.md` | 301 | 11 956 | 2026-05-28 | §370-§372 | récit | Pipeline Wikipedia §370, setup et bringup de la carte FPGA X930613-001 ; 4 hashes (S7) |
| `2026-05-29.md` | 105 | 4 897 | 2026-05-29 | §372 | récit | OntoWave v2 livré (commit `337dab20`) ; 0 hash cité (S7) |
| `2026-05-30.md` | 102 | 4 923 | 2026-05-30 | §372e-§384 | récit | OntoWave v6 puis v6.1 : inférences sémantiques, `pass_resonance` cross-tradition ; 0 hash (S7) |
| `2026-05-31.md` | 260 | 10 689 | 2026-05-31 | §384h-§385 | récit | NIPADA Explorer (dictionnaire encyclopédique), fermeture définitionnelle ; 6 hashes (S7) |
| `2026-06-01.md` | 1 141 | 50 384 | 2026-06-01 | §385b-§409 | récit | Dictionnaire hiérarchique, fermeture lexicale, migration v2, montée des molécules empiriques (S8) |
| `2026-06-02.md` | 2 688 | 107 711 | 2026-06-02 — ⚠ **horodatages incohérents** (sessions rejouées 14h10→22h15 puis 17h55→20h59) et **§466 présent deux fois** | §334-§480 | récit | Pivots de corpus 478b/478c, explosion des catalogues autochtones, enrichissement encyclopédique (S8) |
| `2026-06-02-session-478b-final.md` | 261 | 9 924 | 2026-06-02 | §478b-§480 | récit (rapport final) | Rapport final de session §478b : phase 2b, web scraping (S8) |
| `2026-06-02-session-478c-final.md` | 285 | 11 233 | 2026-06-02 | §478c-§481 | récit (rapport final) | Rapport final de session §478c (continuation) : validation d'URL, phase 1 (S8) |
| `2026-06-03.md` | 3 698 | 135 943 | 2026-06-03 — ⚠ incident documenté de contenu écrit dans le fichier du 06-02 (revert `776ddc5`, règle ajoutée) ; **§478 présent deux fois** | §410-§507 | récit | Connectivité DAG, affichage V14, PLATON v2, génération de gloss massif en 9 batches (S8) |
| `2026-06-04.md` | 659 | 37 821 | 2026-06-04 | §334-§528 | récit | Clôture de la falsification côté roadmap, publication publique, redéfinition de la roadmap sémantique, pipeline « Oignon » 4 couches, API (S8) |
| `2026-06-05.md` | 993 | 35 793 | 2026-06-05 — ⚠ contient deux `## 3.` et deux `## 6.`/`## 7.` (titres dupliqués) | §334-§535 | récit | **Épilogue de la falsification : §527 REJETÉ** après quality check ; chaîne NLP multi-langues, préflight strict (S8) |
| `2026-06-06.md` | 91 | 4 746 | 2026-06-06 | §542-§547 | récit | Industrialisation : classificateur 8 queues, drain de backlog, ingesteur continu (S8) |
| `2026-06-07.md` | 585 | 25 768 | 2026-06-07 | §528 (v0.1→v0.6) | récit | Reprise globale, runbook, API sémantique §528, projection bibliographique ; checklist avec une ligne cochée deux fois (S8). ⚠ La fiche S8 annonce 586 lignes (mesuré : 585) |
| `2026-06-08.md` | 135 | 9 843 | 2026-06-08 | **aucun marqueur §** | récit | Suivi du pipeline et dashboard ; ingestion Wikipédia/Gutenberg, montage SSD, runtime OpenCL (S9) |
| `2026-06-09.md` | 135 | 5 489 | 2026-06-09 | **aucun** | récit | Fiabilisation Wikipedia et ingestion ciblée (S9) |
| `2026-06-13.md` | 363 | 11 891 | 2026-06-13 | **aucun** | récit | Session matérielle FPGA : intégration JTAG de la carte Storey Peak — **fil parallèle** (S9) |
| `2026-06-17.md` | 127 | 4 625 | 2026-06-17 | §334 (seul marqueur, renvoi) | récit | Validation matérielle NIPADA `v14_l2_distance` sur Storey Peak (S9) |
| `2026-06-18.md` | 279 | 11 708 | 2026-06-18 | **aucun** | récit | Roadmap E2E : décomposition → reconstitution identique, calibration, comparateur strict (S9) |
| `2026-06-28.md` | 1 457 | 88 114 | 2026-06-28 | §559-§576 | récit | Audit critique et plan de redressement (S9) |
| `2026-06-29.md` | 2 331 | 105 249 | 2026-06-29 — ⚠ déborde sur la nuit jusqu'au « 30 juin 2026, 01h40 » ; **deux `§609`** | §577-§612 | récit | Notations, audit honnête, reconstruction, pivot computationnel (S9) |
| `2026-06-30.md` | 1 475 | 62 972 | 2026-06-30 — ⚠ contient **deux sessions** (nuit 20h29→08h28, journée 09h20→20h46) ; **deux `§618`** | §613-§632 | récit | Audit total, API, ingestion massive, vérité de la reconstruction (S9) |
| `2026-07-01.md` | 1 123 | 47 746 | ⚠ 2026-07-01 mais couvre « 30 juin → 1er juillet (02h18-11h15) » | §633-§649 | récit | Vision corrigée, profils auteur, épistémologie du fait (S10) |
| `2026-07-02.md` | 1 977 | 83 542 | 2026-07-02 — ⚠ en-tête « 08h00-11h00 » mais contenus jusqu'à 17h35 ; ordre narratif non fiable ; **§674 et §675 dupliqués** | §650-§677 | récit | Six expériences négatives, trois fixes décisifs, audit, kernel (S10) |
| `2026-07-03.md` | 104 | 4 231 | 2026-07-03 — ⚠ **écrit à rebours** (§695 à 13h25 → §683 à 00h00) | §683-§695 | récit | Profils généalogiques, quality gate, biographies (S10) |
| `2026-07-04.md` | 156 | 5 991 | 2026-07-04 | §696-§697c | récit | Dashboard moderne, pipeline parallèle, concurrence (S10) |
| `2026-07-05.md` | 258 | 8 975 | 2026-07-05 | §698-§700 | récit | Reprise post-reboot, diagnostic FPGA, solution de bringup (S10) |
| `2026-07-07.md` | 1 222 | 50 277 | 2026-07-07 (11h→00h) | §701-§735 | récit | Industrialisation, ontologies de couches ; **aucun commit cité** (S10) |
| `2026-07-08.md` | 655 | 25 591 | 2026-07-08 | §740-§772 | récit | Industrialisation du tournant « zéro bigramme » (S10) |
| `2026-07-09.md` | 75 | 2 762 | 2026-07-09 | §773-§775 | récit | Pipeline FR/DE/LA réel, corpus anciens, continuous eval (S10) |
| `2026-07-11.md` | 52 | 1 997 | 2026-07-11 | §779 | récit | Fonctions lexicales §779 — dernier jalon avant le trou documentaire (S10) |
| `2026-07-12.md` | 178 | 8 266 | 2026-07-12 | §806-§825 | récit | Qualité et trois phases ; 9 hashes cités (le journal en annonce 10) (S11) |
| `2026-07-13.md` | 263 | 12 900 | 2026-07-13 | §826-§843, GPS-1→3, SEARCH-1, ETYM-1/2 | récit | Phase 4, géocodage, recherche, étymologie ; 0 hash, « 4 commits » (S11) |
| `2026-07-14.md` | 1 442 | 63 018 | 2026-07-14 — ⚠ **deux sessions** dans un même fichier | §836-§885 | récit | Passage 1→15 langues et autoportance, puis critique interne (§868) et redressement (§869-§885) ; 0 hash, décomptes contradictoires « 7 » vs « 5 commits » (S11) |
| `2026-07-15.md` | 627 | 20 910 | 2026-07-15 | §886-§900 | récit | Phases 5-12, API, SDK, benchmark, Roadmap v3 ; 0 hash, « 2 » vs « 3 commits » (S11) |
| `2026-07-26.md` | 15 | 536 | 2026-07-26 — ⚠ **homonyme du hub (31 l.), contenu différent** | §899-§900 (renvoi) | récit — **journal vide** | Aucune entrée de session ; ne cite que 2 commits (`8bc94c25f`, `e5df252`) (S11) |
| `2026-07-31.md` | 125 | 5 104 | 2026-07-31 — ⚠ **homonyme du hub (57 l.), contenu différent** | aucun § propre | récit | Première session sur la machine Hauru : état NIPADA, corpus v212f, graph v13, benchmark machine 0.303 s (S11) |
| `2026-08-29.md` | 131 | 15 163 | 2026-08-29 — ⚠ couvre **28-29/08** (date système vérifiée `:4`) | 5 compléments (§4, §869…) | récit | Théorie α=2/3, noyau iso, candidats, portefeuille, verdicts de campagne ; 9 hashes puis « 20 commits » annoncés (S11) |
| `2026-09-08.md` | 718 | 45 571 | 2026-09-08 — ⚠ déborde sur le 09-09 (`:682`, seed `20260909`) ; **homonyme du hub (19 l.), contenu différent** | G1-G4, axes L/M/A/R, rounds 1-29 | récit | Porte d'entrée G1-G4 verte, effondrement de H₀, tournant analytique (S11) |
| `2026-09-09.md` | 367 | 26 935 | 2026-09-09 | P0-P3/CE, rounds 1-13/50 | récit | Prototype formel P0-P3 et exploitation du corpus (S11) |
| `2026-09-10.md` | 1 356 | 93 691 | 2026-09-10 — ⚠ fichier **appendé** (l'« état final » `:417-430` est au milieu) | rounds 1-58 (J1-J8), §8 | récit | Le noyau devient un système formel (CIC-lite) : vision technique, résolution du §8, règle de contexte (S11) |
| `s526_graph_integration_DOC.md` | 319 | 10 021 | ⚠ **daté 2026-06-04** (`:270`, `:277`) — **antérieur au périmètre de la fiche S11** | §526 (+ §515-§530 en renvoi) | récit (document d'accompagnement) | Document d'intégration du graphe §526 (S11) |
| `s527_graph_densification_DOC.md` | 238 | 7 676 | ⚠ suite du §526, **hors plage nominale** de la fiche S11 | §527 (+ §531 en renvoi) | récit (document d'accompagnement) | Document de densification du graphe §527 — le §527 a été **REJETÉ** au quality check du 06-05 (S11) |
| `README.md` | 54 | 2 517 | non daté (index vivant) | renvois §71→§259 | index | Index des journaux de bord du sous-module research (repo `Panini-Research`) — ⚠ contenu **différent** du `README.md` du hub |
| `.gitkeep` | 0 | 0 | — | — | **fichier vide** | Marqueur de versionnage ; 0 ligne, 0 octet |

---

### A.1.3 — Gisement 3 : module `modules/core/filesystem/Copilotage/journal/`

**63 fichiers `.md` (62 journaux + `INDEX.md`) · 6 571 lignes · 312 199 octets.**
Dépôt : module **`filesystem`** (Panini-FS) — **ce n'est pas le hub**. Fiches concernées : S12 (20 fichiers), S13 (43 journaux + `INDEX.md`). **Tous les fichiers de ce gisement sont dépouillés** ; aucun n'est sans fiche, mais la granularité du dépouillement diffère : S12 détaille les 20 premiers, S13 traite les 42 suivants par groupes de dates.
**Aucun marqueur `§` n'existe dans ce gisement** : la numérotation y est **par version** (`vX.Y` / `vX.Y.Z`), pas par section. La colonne « Sections § » indique donc la clé de version, et non une plage §.

| Fichier | Lignes | Octets | Date portée | Section § / clé de version | Nature | Résumé en une ligne |
|---|---:|---:|---|---|---|---|
| `2025-09-02-reconstitue-copilotage-ci.md` | 54 | 1 861 | 2025-09-02 (host `totoro`) | aucune (PR #52) | **reconstitué** | Workflows CI copilotage, owner-labeler, sous-module `copilotage/shared` (S12) |
| `2025-09-03-reconstitue-pages-mkdocs-massif.md` | 70 | 2 291 | 2025-09-03 | aucune (24 commits revendiqués, PR #72) | **reconstitué** | Pages MkDocs massives, stabilité des terminaux (S12) |
| `2025-09-04-reconstitue-ontowave-playwright-dhatu.md` | 63 | 2 074 | 2025-09-04 | aucune (#75, Dhātu v0.1) | **reconstitué** | OntoWave, Playwright, naissance du Dhātu v0.1 (S12) |
| `2025-09-05-reconstitue-ontowave-submodule.md` | 51 | 1 629 | 2025-09-05 | aucune | **reconstitué** | OntoWave en sous-module (S12) |
| `2025-09-06-reconstitue-cleanup-3-phases.md` | 61 | 1 897 | 2025-09-06 | aucune (PR #77-80) | **reconstitué** | Nettoyage en 3 phases ; clôt par « Pause de ~2 mois (aucun commit entre sept 6 et nov 12) » (S12) |
| `2025-11-12-reconstitue-journalisation-reorg.md` | 47 | 1 475 | 2025-11-12 (host `hauru`) | aucune | **reconstitué** | Journalisation, réorganisation ; premier commit depuis `hauru` (nouveau host) ; mentionne l'existence d'un `JOURNAL_AUTO` partiel (S12) |
| `2025-11-13-reconstitue-video-audio-v020.md` | 60 | 1 935 | 2025-11-13 | tags v0.2.0→v0.2.2 | **reconstitué** | Vidéo/audio, PaniniFS v0.2.x ; annonce « Pause de ~3 mois (aucun commit entre nov 13 et fév 16) » (S12) |
| `2026-02-16-reconstitue-dolt-concept-store.md` | 48 | 1 445 | 2026-02-16 | aucune (PR #88) | **reconstitué** | Concept store Dolt ; **premier commit dont l'auteur Git est « Copilot »** (S12) |
| `2026-02-17-reconstitue-pipeline-semantique-complet.md` | 98 | 3 714 | 2026-02-17 | aucune (15 commits) | **reconstitué** | Pipeline sémantique complet — « journée la plus dense du projet » (S12) |
| `2026-02-18-hauru-session-atoms-abs.md` | 121 | 5 227 | 2026-02-18 (début 15:27:24−05:00) | atomes ABS | récit (live) | Session interactive : atomes ABS ; agent identifié « GitHub Copilot (Claude Opus 4.6) » (S12) |
| `2026-02-18-hauru-v23-concept-revision.md` | 82 | 3 903 | 2026-02-18 | v2.3 | récit (live) | Concept Revision : overrides de formules, fix FK, expansion `CONCEPT_MAPPINGS` (commit `0a52283`) (S12) |
| `2026-02-18-hauru-v24-abs-activation.md` | 90 | 4 091 | 2026-02-18 (Phase 36) | v2.4 | récit (live) | Activation des atomes ABS dans le corpus littéraire (S12) |
| `2026-02-18-reconstitue-seven-layers-100pct.md` | 56 | 2 045 | 2026-02-18 (commits) | moteur 7 couches | **reconstitué** | 100 % de couverture paragraphe, 87→0 orphelins (S12) |
| `2026-02-19-hauru-doltdb-optimization.md` | 117 | 4 997 | 2026-02-19 | optimisation DoltDB | récit (live) | Optimisation DoltDB : de 3,9 h à 16 s (**×877**) (S12) |
| `2026-02-19-hauru-experiment-registry.md` | 444 | 23 930 | 2026-02-19 (§14 horodaté ~22:00 UTC) | registre §1→§14 | récit (live, composite) | Registre des expérimentations + audit documentaire ; commit consolidé `8691188` (16 fichiers, +2 229 lignes) (S12) |
| `2026-02-19-hauru-gutenberg-corpus-ingestion.md` | 128 | 5 211 | 2026-02-19 **16:40-17:32 EST** | ingestion corpus | récit (live, exécution) | Ingestion du corpus Gutenberg multilingue complet (S12) |
| `2026-02-19-hauru-v26-qual-atoms.md` | 117 | 4 619 | 2026-02-19 | v2.6 | récit (live) | Atomes QUAL (BON, GRAND, VRAI, INTENSE, ANCIEN) (S12) |
| `2026-02-19-hauru-v27-wsd-structural-ops.md` | 98 | 4 910 | 2026-02-19 (~45 min) | v2.7 | récit (live) | WSD POS-aware, opérations structurelles, Jackendoff (S12) |
| `2026-02-19-hauru-v40-v41-text-media-bridge.md` | 132 | 5 715 | 2026-02-19 | v4.0-v4.1 | récit (live) | Pont texte multi-format ↔ moteur d'atomes (S12) |
| `2026-02-19-hauru-v42-semantic-serializer.md` | 117 | 4 781 | 2026-02-19 | v4.2 | récit (live) | Sérialisation sémantique, comparaison cross-language, spec E2 (S12) |
| `2026-02-19-hauru-v43-exotic-languages-cjk-cyrillic.md` | 170 | 8 070 | 2026-02-19 (~4 h) | v4.3 | récit (live) | Support des langues exotiques CJK + cyrillique (S13) |
| `2026-02-20-hauru-v431-dutch-portuguese-10-languages.md` | 120 | 4 519 | 2026-02-20 | v4.3.1 | récit (live) | Néerlandais et portugais : couverture 10 langues complète (agent Claude Opus 4) (S13) |
| `2026-02-20-hauru-v44-indic-hindi-sanskrit.md` | 120 | 5 485 | 2026-02-20 | v4.4 | récit (live) | Support Indic : hindi et sanskrit (पाणिनि) (S13) |
| `2026-02-20-hauru-v45-wikipedia-massive-ingestion.md` | 174 | 7 387 | 2026-02-20 | v4.5 | récit (live) | Ingestion massive Wikipedia : 14 langues × 973 articles × 2,2 M mots (commit `25757ba`) (S13) |
| `2026-02-20-hauru-v46-reconstruction-fidelity.md` | 168 | 7 946 | 2026-02-20 | v4.6 | récit (live) | Fidélité de reconstruction ; « Commit : (à venir) » — ancrage git faible (S13) |
| `2026-02-20-hauru-v47-preamble-normalizer.md` | 139 | 7 260 | 2026-02-20 | v4.7 puis v4.7.1 | récit (live, **multi-versions**) | Normalisation des préambules Gutenberg et détection de citations multilingues (S13) |
| `2026-02-20-hauru-v47-vocabulary-expansion-interpretations-db.md` | 126 | 5 362 | 2026-02-20 | v4.7 (vocab + DB) | récit (live) | Expansion du vocabulaire + base d'interprétations hiérarchique ; 11 textes traversés (S13) |
| `2026-02-20-hauru-v472-multiscript-trigrams.md` | 104 | 5 597 | 2026-02-20 | v4.7.2 | récit (live) | Extension trigrammes multi-scripts + re-synthèse multi-format (S13) |
| `2026-02-20-hauru-v473-information-loss-model.md` | 96 | 3 987 | 2026-02-20 | v4.7.3 | récit (live) | Modèle de perte d'information (HTML → TXT) (commit `a501c3e`) (S13) |
| `2026-02-20-hauru-v474-schema-v12-export.md` | 79 | 3 826 | 2026-02-20 | v4.7.4 | récit (live) | Schema v1.2 : export enrichi + illustrations multilingues (commit `f3abc3d`) (S13) |
| `2026-02-20-hauru-v48-vocabulary-coverage-77pct.md` | 172 | 6 877 | 2026-02-20 | v4.8 | récit (live) | Couverture lexicale 67,6 % → 77,4 % (+9,8 pp) (S13) |
| `2026-02-21-hauru-normes-iso-unicode-langues.md` | 71 | 3 670 | 2026-02-21 | méta-analyse normes | récit (live) | Étude des normes ISO/Unicode des langues ; **14 langues déclarées** (S13) |
| `2026-02-21-hauru-roadmap-panini-fs-fonctionnel.md` | 55 | 2 809 | 2026-02-21 | roadmap | récit (live) | Roadmap complet Panini-FS fonctionnel (S13) |
| `2026-02-21-hauru-text-normalizer-integration.md` | 117 | 7 171 | 2026-02-21 | `text_normalizer.py` | récit (live) | Intégration de `text_normalizer.py` dans le pipeline (phase 2 de normalisation) (S13) |
| `2026-02-21-hauru-v481-finnish-voikko-lemmatizer.md` | 122 | 5 468 | 2026-02-21 | v4.8.1 (voikko) | récit (live) | Lemmatiseur finnois (voikko) + cache de performance (commit `4045352`) (S13) |
| `2026-02-21-hauru-v481-stemmer-coverage-82pct.md` | 67 | 2 858 | 2026-02-21 | v4.8.1 Round 7 | récit (live) | Post-stemmer multi-langues 80,3 % → 81,8 % (commits `94075c6`, `fa1da1a`) (S13) |
| `2026-02-21-hauru-v482-keyword-expansion.md` | 84 | 4 266 | 2026-02-21 | v4.8.2 | récit (live) | Expansion massive de mots-clés multilingues + amélioration algorithmique (S13) |
| `2026-02-21-hauru-v483-targeted-expansion.md` | 92 | 4 109 | 2026-02-21 | v4.8.3 (R1 + R2) | récit (live, **multi-runs**) | Expansion ciblée des langues faibles (commit `7df7692`) (S13) |
| `2026-02-21-hauru-v484-en-baseform-injection.md` | 94 | 4 318 | 2026-02-21 | v4.8.4 | récit (live) | Injection de formes de base anglaises + lacunes multilingues restantes (commit `9a75d77`) (S13) |
| `2026-02-21-hauru-v485-algorithmic-coverage-89pct.md` | 106 | 4 783 | 2026-02-21 | v4.8.5 | récit (live) | Corrections algorithmiques + poussée de couverture à 89,0 % (S13) |
| `2026-02-21-hauru-v486-push-90pct.md` | 63 | 2 444 | 2026-02-21 | v4.8.6 | récit (live) | Poussée vers 90 % de couverture globale (commit `5b62db6`) (S13) |
| `2026-02-21-hauru-v487-90pct-global.md` | 85 | 3 493 | 2026-02-21 | v4.8.7 | récit (live) | Toutes langues : **90,1 % global** (commit `ba45b05`) (S13) |
| `2026-02-21-hauru-v488-fr-crosses-90pct.md` | 87 | 3 342 | 2026-02-21 | v4.8.8 | récit (live) | Le français franchit 90 % : 90,1 % → 90,5 % (+0,4 pp) (S13) |
| `2026-02-21-hauru-v489-it-fi-last-stretch.md` | 64 | 2 429 | 2026-02-21 | v4.8.9 | récit (live) | IT 89,6 %, FI 89,2 % — dernière ligne droite vers 90 % (S13) |
| `2026-02-21-hauru-v4810-it-fi-898pct.md` | 36 | 1 223 | 2026-02-21 | v4.8.10 | récit (live) | IT et FI à 89,8 % — à 0,2 pp du seuil (S13) |
| `2026-02-21-hauru-v4811-7-of-7-over-90pct.md` | 86 | 3 516 | 2026-02-21 | v4.8.11 | récit (live) | **7/7 langues européennes ≥ 90 %**, 91,2 % global (S13) |
| `2026-02-21-hauru-wikipedia-dumps-panlang.md` | 122 | 4 452 | 2026-02-21 | dumps Wikipedia | récit (live) | Téléchargement des dumps Wikipedia complets pour PanLang : **63,62 Go** compressés (S13) |
| `2026-02-22-hauru-ja-ru-nl-wall-breakthrough.md` | 161 | 6 996 | 2026-02-22 | v4.8.14 | récit (live) | Percée ja/ru/nl : ja 18,8→74,1 %, ru 16,5→40,4 %, nl 28,4→38,7 % ; global 70,6→76,0 % sur 62 fichiers / 12 langues (S13) |
| `2026-02-22-hauru-v4812-expanded-corpus.md` | 100 | 5 021 | 2026-02-22 | v4.8.12 | récit (live) | Corpus élargi 62 fichiers / 5,9 M mots / 12 langues ; 544 entrées lexicales (S13) |
| `2026-02-22-hauru-v4813-diachronic-rules.md` | 120 | 5 366 | ⚠ 2026-02-22 pour la version **v4.8.13** | v4.8.13 | récit (live) | Règles diachroniques (sūtra vs koṣa) ; ⚠ la **numérotation n'est pas l'ordre d'exécution** (S13) |
| `2026-02-22-hauru-zh-opencc-mur-mandarin.md` | 188 | 8 689 | 2026-02-22 | v4.8.13 (zh) | récit (live, **agents concurrents**) | Mur du mandarin : zh 33,8→73,9 % via OpenCC t2s + 471 entrées ; « session en parallèle avec 2 autres chats actifs » (S13) |
| `2026-02-23-hauru-v4815-european-expansion.md` | 163 | 6 562 | 2026-02-23 | v4.8.15 **et** v4.8.17 | récit (live, **multi-versions, 2 chats**) | Expansion européenne sur corpus 62 fichiers (commit `3b7e9e7`) ; v4.8.17 ajoutée « même session, après redémarrage VSCode » (S13) |
| `2026-02-23-hauru-v4816-prereform-ru-nl-expansion.md` | 135 | 6 461 | 2026-02-23 | v4.8.16 | récit (live, **travail parallèle**) | Orthographes pré-réforme ru/nl — expansion faite « par un autre chat » (S13) |
| `2026-03-02-hauru-research-details-universaux.md` | 109 | 4 757 | 2026-03-02 | site / universaux | récit (live) | 4 nouvelles pages FR+EN pour paninifs.org : tableaux de couverture, 34 atomes, nav réorganisé (S13) |
| `2026-03-02-hauru-website-update-bilingual.md` | 111 | 5 843 | 2026-03-02 | site bilingue | récit (live) | Mise à jour complète du site bilingue FR/EN ; activation `docs_structure: folder` (S13) |
| `2026-03-06-github-copilot-complete-pr89.md` | 61 | 2 490 | 2026-03-06 (host `github-copilot`) | PR #89 | récit (live) | PR #89 : backups non versionnés, patterns `cleanup/backup_*/` (commit `c1ceb76`) (S13) |
| `2026-03-06-github-copilot-continue-pr92.md` | 56 | 2 003 | 2026-03-06 | PR #92 | récit (live) | PR #92 : vérification CI (5/5 checks success) (S13) |
| `2026-03-06-github-copilot-finalise-merge-pr82.md` | 49 | 3 627 | 2026-03-06 | PR #82 | récit (live) | Merge de la PR #82 : ajout du sous-module RESEARCH, réactivation de 26 workflows CI/CD (S13) |
| `2026-03-06-github-copilot-fix-plantuml-diagrams.md` | 75 | 3 523 | 2026-03-06 | PlantUML | récit (live) | Correction de l'affichage PlantUML (`fence_prefix` de mkdocs-kroki-plugin) (S13) |
| `2026-03-06-github-copilot-merge-plantuml-fix.md` | 46 | 1 700 | 2026-03-06 | PlantUML | récit (live) | Merge du correctif PlantUML après validation humaine (S13) |
| `2026-03-06-github-copilot-website-homepage-model.md` | 100 | 4 312 | 2026-03-06 | site / homepage | récit (live) | Réactivation GitHub Pages + refonte des accueils FR/EN (34 atomes, 7 dhātu, percées ja/zh/ru/nl) (S13) |
| `2026-04-13-hauru-workflow-codeql-dispatch-validation.md` | 122 | 8 290 | 2026-04-13 (host `hauru`) | CodeQL | récit (live) | Activation du workflow CodeQL Advanced, ajout de `workflow_dispatch`, vérification des runs (S13) |
| `INDEX.md` | 102 | 22 142 | **généré le 2026-03-06T22:42:35Z** | index | index (auto) | Index du dossier, généré automatiquement ; **79 liens**, dont ⚠ **14 pointent vers des fichiers absents** (voir A.5) |

**Anomalies de datation du gisement 3.** Aucun horodatage interne n'existe dans ces journaux (S13) : la date n'est portée que par le nom de fichier. Plusieurs fichiers sont **multi-versions** (`v47p` = v4.7 + v4.7.1 ; `v4815` = v4.8.15 + v4.8.17 ; `v483` = R1 + R2), et **la numérotation de version n'est pas l'ordre d'exécution** (v4.8.13 figure sur un fichier daté 02-22, v4.8.16 sur un fichier 02-23). Enfin, les 10 fichiers `*reconstitue*` ont été **rédigés rétrospectivement le 2026-02-18** depuis `git log` et ne sont pas des récits en temps réel — l'avertissement est explicite dans chaque fichier (`:4`, `:7-8`).

---

### A.1.4 — Gisement 4 : `research/copilotage/journal/`

**11 fichiers au total, dont 7 `.md` · (7 `.md` = 88 627 lignes · 6 526 201 octets).**
Dépôt : sous-module `research/`. Deux fichiers non-`.md` versés pour mémoire : `mission_logger.py` (453 l., 17 815 o) et `post_mission_analyzer.py` (288 l., 11 496 o), `copilotage_improvements.json` (23 l., 595 o), `mission_reports.jsonl` (1 l., 3 393 o) — **outillage**, hors périmètre de l'annexe.
Cinq des sept `.md` de ce gisement sont des **doublons de fichiers du hub** (voir A.5) ; seuls les 3 `JOURNAL_AUTO_*` sont propres à ce chemin **en tant qu'emplacement**.

| Fichier | Lignes | Octets | Date portée | Sections § couvertes | Nature | Résumé en une ligne |
|---|---:|---:|---|---|---|---|
| `JOURNAL_AUTO_2025-11-12_hauru.md` | 87 628 | 6 493 034 | 2025-11-12 (host `hauru`) | aucun | **auto** | Journal automatique de commits : **35 commits** — variante plus longue que celles du hub et du module filesystem (voir A.2) |
| `JOURNAL_AUTO_2025-11-13_hauru.md` | 468 | 13 461 | 2025-11-13 | aucun | **auto** | Journal automatique de commits : **10 commits** (voir A.2) |
| `JOURNAL_AUTO_2025-12-24_hauru.md` | 120 | 4 504 | 2025-12-24 | aucun | **auto** | Journal automatique de commits : **2 commits** (voir A.2) |
| `JOURNAL_MISSION_AUTONOMIE_20250920.md` | 64 | 2 461 | 2025-09-20 | aucun | auto (rapport de mission) | ⚠ **copie conforme** de `docs/journal-de-bord/JOURNAL_MISSION_AUTONOMIE_20250920.md` (même 2 461 octets) |
| `lessons_learned.md` | 42 | 1 560 | 2025-09-20 | aucun | récit (leçons) | ⚠ **copie conforme** de `docs/journal-de-bord/lessons_learned.md` (même 1 560 octets) |
| `rapport_rattrapage_20250920.md` | 145 | 4 729 | 2025-09-20 | aucun | récit (rapport) | ⚠ **copie conforme** de `docs/journal-de-bord/rapport_rattrapage_20250920.md` (même 4 729 octets) |
| `session_onboarding_ecosysteme_20250920.md` | 160 | 6 452 | 2025-09-20 | aucun | récit | ⚠ **copie conforme** de `docs/journal-de-bord/session_onboarding_ecosysteme_20250920.md` (même 6 452 octets) |

---

## A.2 — Les journaux automatiques

Les fichiers `JOURNAL_AUTO_*_hauru.md` sont des **journaux de commits générés automatiquement** par un *hook* de post-commit sur l'hôte `hauru`. Leur structure est invariable : un en-tête `# 📓 Journal Automatique - <date>` suivi d'un bloc `## [HH:MM:SS] Commit \`<hash>\`` par commit, chaque bloc consistant principalement en une **liste des fichiers modifiés** avec leurs statistiques de diff. **Ce ne sont pas des récits** : le contenu narratif y est marginal (pour le plus gros fichier, seuls 10 blocs narratifs sur 10 commits sont exploitables — fiche S1, anomalie (d)).

**Décompte mesuré : 8 fichiers aux deux emplacements nommés** (5 dans le hub `docs/journal-de-bord/`, 3 dans `research/copilotage/journal/`), **plus 3 copies supplémentaires** dans des sous-dossiers de modules = **11 fichiers portant ce motif dans tout le dépôt**.
⚠ Le cahier des charges annonçait « 6 fichiers » : ce nombre **ne correspond à aucune agrégation mesurable** des emplacements nommés (5+3 = 8, 5 seul = 5, 8+3 = 11). Écart signalé `(?)`.

| Emplacement | Fichier | Lignes | Octets | Date portée | Commits journalisés (`grep -c '^## \['`) |
|---|---|---:|---:|---|---:|
| **hub** `docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-11_hauru.md` | 5 558 | 448 179 | 2025-11-11 | **4** (21:42:42 → 22:30:57) |
| **hub** `docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-12_hauru.md` | 104 946 | 8 750 835 | 2025-11-12 | **10** (09:01:27 → 20:42) |
| **hub** `docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-13_hauru.md` | 1 565 | 49 792 | 2025-11-13 | **24** (00:27:31 → 23:59) |
| **hub** `docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-14_hauru.md` | 480 | 15 231 | 2025-11-14 | **5** (00:00:35 → 14:32) |
| **hub** `docs/journal-de-bord/` | `JOURNAL_AUTO_2025-12-24_hauru.md` | 776 | 28 319 | 2025-12-24 | **17** (11:05:10 → 14:20) |
| **research/copilotage/journal/** | `JOURNAL_AUTO_2025-11-12_hauru.md` | 87 628 | 6 493 034 | 2025-11-12 | **35** |
| **research/copilotage/journal/** | `JOURNAL_AUTO_2025-11-13_hauru.md` | 468 | 13 461 | 2025-11-13 | **10** |
| **research/copilotage/journal/** | `JOURNAL_AUTO_2025-12-24_hauru.md` | 120 | 4 504 | 2025-12-24 | **2** |
| *(hors gisements nommés)* `modules/core/filesystem/docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-12_hauru.md` | 2 216 | 164 094 | 2025-11-12 | **1** |
| *(hors gisements nommés)* `modules/core/filesystem/docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-13_hauru.md` | 138 | 4 085 | 2025-11-13 | **3** |
| *(hors gisements nommés)* `modules/orchestration/colab/docs/journal-de-bord/` | `JOURNAL_AUTO_2025-11-12_hauru.md` | 48 | 1 262 | 2025-11-12 | **1** |

**Total des commits journalisés automatiquement, par emplacement :** hub = 4+10+24+5+17 = **60** ; `research/copilotage/journal/` = 35+10+2 = **47** ; modules = 1+3+1 = **5**.
**Volume caractéristique :** `docs/journal-de-bord/JOURNAL_AUTO_2025-11-12_hauru.md` compte 104 946 lignes pour 10 commits, soit ~10 495 lignes par commit, dont l'essentiel est une liste de chemins de fichiers — d'où un poids de 8,75 Mo pour un seul jour.
**Aucun des 11 fichiers ne porte de marqueur `§`** : ils ne participent pas à la numérotation des sections de l'ouvrage et ne sont cités que comme preuve de trace de commits (61 commits journalisés automatiquement selon la fiche S1, pour les seuls fichiers du hub).
**Écart entre copies :** les trois familles (hub, research/copilotage, modules) **ne contiennent pas le même texte** — les md5 diffèrent systématiquement (voir A.5). Une même journée de commits existe donc en plusieurs versions de longueurs très différentes (11-12 : 104 946 / 87 628 / 2 216 / 48 lignes).

---

## A.3 — Les documents de doctrine et de spécification

### A.3.1 — `research/philosophy-theory/`

**28 fichiers `.md` · 4 625 lignes · 291 872 octets** (le cahier des charges annonçait 25 fichiers — mesuré : 28).

| Fichier | Lignes | Date portée | Nature | Objet en une ligne |
|---|---:|---|---|---|
| `PANINI_PHILOSOPHY_ANALYSIS.md` | 518 | 27/10/2025 | analyse théorique | Analyse philosophique post-implémentation Panini-FS / grammaire universelle (65 formats, v3.22-v3.53) ; 32 commits déclarés sans hash (S16 #1) |
| `PANINI_WHITEPAPER.md` | 811 | 26/10/2025 (Draft 1.0) | whitepaper | Whitepaper système PaniniFS (formats binaires), auteur unique déclaré, visé USENIX ATC / ACM SIGOPS (S16 #2) |
| `DOCUMENT_DE_CONTEXTE_v2.0.md` | 199 | 2026-08-28 | doctrine (remplacée) | Document fondateur du noyau — **remplacé** (bandeau `:3-7`), conservé comme jalon historique (S16 #3) |
| `DOCUMENT_DE_CONTEXTE_v3.0.md` | 240 | 2026-09-09 | doctrine (courante) | **Vision courante** : reclasse l'héritage Panini-FS en « pont » hors périmètre (S16 #4) |
| `PROPOSITION_CANDIDAT_ORIGINAL_V15_TRANSMISSION_v0.1.md` | 181 | 2026-08-28 | proposition | Candidat **V15-τ** : l'atome TRANSMISSION(47) (S16 #5) |
| `LEXIQUE_TRANSMISSION_V15_MULTILINGUE_v0.1.md` | 118 | 28/08 (+ §8 EN le 08/09) | lexique | Lexiques de projection TRANSMISSION en 6 langues (S16 #6) |
| `GRILLE_ABLATION_V14_v0.1.md` | 95 | 2026-08-28 (préparé à distance, téléphone) | protocole | Prédictions *a priori* d'ablation (protocole A1) (S16 #7) |
| `PREDICTION_V16_CORPUS_334_v0.1.md` | 66 | 2026-08-29 | prédiction falsifiable | Table de prédiction V16 *a priori* sur le corpus §334 (114 textes) (S16 #8) |
| `ROADMAP_NOYAU_v1.0.md` | 162 | 2026-09-10 | roadmap | Roadmap du noyau formel (CIC-lite, ℚ, ℝ, W-types) (S16 #9) |
| `PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md` | 186 | 2026-08-28 | registre | Portefeuille de candidats au noyau ; verdicts §7, audit §10 (source de preuve complémentaire en S16) |
| `SYNTHESE_CAMPAGNE_PORTEFEUILLE_2026-09-08.md` | 47 | ⚠ non trouvée dans l'en-tête `(?)` — le nom porte 2026-09-08 | synthèse | Synthèse consolidée de la campagne portefeuille et de la re-fondation (28/08 → 09/08) |
| `THEORIE_ALPHA_2_3_ET_PONTS_v0.1.md` | 227 | 2026-08-28 | théorie | Théorie α = 2/3 : classe KPZ, métrique de Čencov, ponts cadre ↔ implémentation ; « aucune exécution requise » (S14) |
| `THEORIE_DERIVATION_ALPHA_2_3_v0.2.md` | 138 | 2026-08-28 | théorie | Dérivation de l'exposant α = 2/3 : polymère dirigé, identités KPZ, bruit fractionnaire (S14) |
| `THEORIE_FAISCEAUX_ET_FIBRATION_v0.3.md` | 138 | 2026-08-28 | théorie | Formalisation par faisceaux : préfaisceau, fibration métrique, Fermeture, H¹ (S14) |
| `SPEC_EXPERIMENTALE_ALPHA_2_3_v0.1.md` | 201 | 2026-08-28 | spécification | Spécification « prête à exécuter » T1-T8 + décisions (S14) |
| `SPEC_R2_CORPUS_DIVERS_v0.1.md` | 90 | 2026-08-28 — ⚠ contient une **note insérée le 2026-09-09** (`:5`) | spécification | Spécification Porte 3 : corpus de domaines divers, protocole, registre vide ; **datation rétroactive** (S14) |
| `ANALYSE_INCOHERENCES_THEORIQUES_v0.1.md` | 232 | ⚠ **2026-04-21** — hors périmètre du bloc α = 2/3 (S14) | audit | Audit transversal des incohérences théoriques sur `research/`, `modules/core/filesystem/`, `docs/`, `copilotage/knowledge/` (1 seul hash : `60d4186`) |
| `AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE_v0.1.md` | 44 | 2026-08-29 | audit | Audit d'originalité par composant (8 composants), verdict « précédent trouvé / non trouvé » (S14) |
| `VISION_GREENFIELD_v1.0.md` | 203 | 09-09 (commit `2130310db` du 09-11) | vision | Panini reconstruit à partir de zéro (S15 #1) |
| `VISION_TECHNIQUE_NOYAU_v1.0.md` | 191 | 09-10 (`4b6b5a3d0`) | vision | Le noyau est une **spécification, pas un programme** (S15 #2) |
| `REVISION_NOYAU_FORMEL_PROLOG_v1.0.md` | 64 | 09-09 (`3d283071c` du 09-10) | révision doctrinale | Le noyau comme système **formel** Prolog-like, au lieu d'un modèle d'universaux empirique (S15 #3) |
| `REVISION_FONDATIONS_CORE_CERTITUDES_v1.0.md` | 108 | 09-09 (`3d283071c` du 09-10) | révision doctrinale | Noyau unifié et intégration des certitudes ; révision **appliquée dans le code et testée** (S15 #4) |
| `REVISION_FONDATIONS_NOYAU_QUESTIONNEMENTS_v1.0.md` | 70 | 09-09 (`246cab2c9`) | révision doctrinale | « Le noyau est questionnable » — remise en question ouverte des fondations (S15 #5) |
| `REVISION_MODELE_ANALYTIQUE_GENERATIF_v1.0.md` | 62 | 09-08 (`20822e2a0`) | révision doctrinale | Exigence d'un modèle **analytique** ancré en linguistique générative, non statistique/markovien (S15 #6) |
| `VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md` | 62 | ⚠ **08-29** (+ note de cohérence du 09-09) ; `282b01c8c` du 09-10 | vérification | Vérification des fondations par niveau — hôte Termux, **aucune exécution Python** ; la note du 09-09 **désinvestit** le document de la définition du noyau (S15 #7) |
| `APPROCHE_NOYAU_REVERIFIEE_v1.0.md` | 55 | 09-09 (`1adbbd44d`) | vérification | « Peut-on faire mieux ? » — revérification de l'approche du noyau (S15 #8) |
| `LANGAGES_CONTENEURS_v1.0.md` | 41 | 09-08 (`f0dc53469` du 09-09) | doctrine | HTML et autres langages conteneurs traités **comme des langues** (S15 #9) |
| `RECHERCHE_INITIATIVES_NOYAU_DEDUCTIF_v1.0.md` | 76 | 09-09 (`288667e8d`) | recherche | Recherche d'initiatives similaires et architecture du noyau déductif des certitudes (S15 #10) |

### A.3.2 — `research/docs/` (hors `journal-de-bord/`)

**11 fichiers `.md` · 2 693 lignes · 156 661 octets** (le cahier des charges annonçait 14 fichiers — mesuré : 11 ; les trois autres sont vraisemblablement les `.md` de `research/docs/ouvrage/`, hors périmètre `(?)`).

| Fichier | Lignes | Date portée | Nature | Objet en une ligne |
|---|---:|---|---|---|
| `ARCHITECTURE_NOYAU_NIPADA_v1.0.md` | 52 | 2026-09-08 | spécification | Architecture sémantique Panini : lexique-index des deux niveaux (noyau iso / NIPADA descriptif) (S15 #11) |
| `ARCHITECTURE_NOYAU_NIPADA_v2.0.md` | 81 | 2026-09-09 | spécification | Version 2.0 de la même architecture — devient le point d'entrée cité par le hub le 09-08 |
| `CRITIQUE_NIPADA_2026-07-14.md` | 107 | 2026-07-14 | critique | Critique interne de NIPADA (déclenche le redressement §869-§885) (S11) |
| `ETUDE_PROJET_PARENT_v1.0.md` | 51 | ⚠ **2026-08-29** (`df5af9595`) | étude | Étude du projet parent `stephanedenis/Panini` (S15 #12) |
| `NIPADA_SESSION_476_478c_FINAL_REPORT.md` | 347 | ⚠ non trouvée dans l'en-tête `(?)` — porte sur §476-§478c, donc ~2026-06-02 | rapport final | Rapport final de la session d'ingestion de corpus §476-§478c (S8) |
| `NIPADA_SESSION_478d_479_FINAL_REPORT.md` | 216 | ⚠ non trouvée `(?)` — §478d-§479, ~début juin 2026 | rapport final | Rapport final §478d-§479 |
| `NIPADA_SESSION_480_481_FINAL_REPORT.md` | 304 | ⚠ non trouvée `(?)` — §480-§481, ~juin 2026 | rapport final | Rapport final §480-§481 |
| `NIPADA_VULGARISATION.md` | 801 | « §271 — 2026 », doc vivant — ⚠ porte §271 tout en intégrant §272 (`:729-736`) | vulgarisation | Exposé de vulgarisation : « l'encyclopédie opératoire de la pensée humaine » (S16 #10) |
| `ROADMAP_v2_2026-07-14.md` | 176 | 2026-07-14 | roadmap | Roadmap NIPADA v2 — au-delà du redressement |
| `ROADMAP_v3_2026-07-15.md` | 182 | 2026-07-15 | roadmap | Roadmap NIPADA v3 — au-delà du noyau (S11) |
| `SYNTHESE_PIPELINE_SEMANTIQUE_v1.0.md` | 376 | 2026-06-04 | synthèse | Synthèse du pipeline sémantique (pipeline « Oignon » 4 couches) (S8) |

### A.3.3 — `research/REPRISE_v*.md`

**7 fichiers · 2 777 lignes · 122 305 octets** (le cahier des charges annonçait 9 fichiers — mesuré : 7 ; aucune variante `REPRISE_v*` supplémentaire n'existe à la racine de `research/` `(?)`).

| Fichier | Lignes | Date portée | Nature | Objet en une ligne |
|---|---:|---|---|---|
| `REPRISE_v0.4.0-alpha.md` | 250 | ⚠ aucune date explicite dans les premières lignes `(?)` ; état §271 | guide de continuation | Guide de reprise à l'état §271, « destiné à reprendre le travail sur une autre machine » |
| `REPRISE_v0.5.0-alpha.md` | 1 088 | ⚠ aucune date d'en-tête `(?)` ; les tableaux internes couvrent jusqu'au **2026-05-05** (`:449`) | guide de continuation | Guide de reprise v0.5.0-α : catalogue des scripts de fetch par date |
| `REPRISE_v0.6.0-alpha.md` | 221 | 2026-05-22 (état §302) | guide de continuation | État §302 — contexte de reprise |
| `REPRISE_v0.7.0-alpha.md` | 193 | 2026-05-22 (état §313) | guide de continuation | État §313 — contexte de reprise (même jour que v0.6.0 : ⚠ deux numéros de version pour une même date) |
| `REPRISE_v0.8.0-alpha.md` | 206 | 2026-05-22 (état §316) | guide de continuation | État §316 — contexte de reprise (⚠ trois versions datées du 22 mai) |
| `REPRISE_v0.9.0-alpha.md` | 284 | **2026-05-24** (état §318-§323) | guide de continuation | État §318-§323 — postérieur au 05-23 dont le v1.0.0 est daté |
| `REPRISE_v1.0.0-alpha.md` | 535 | **2026-05-23** (état §330-§337) | guide de continuation | Bilan du sprint ISO : **R²(TOTAL) = 0.909139, H₀ VALIDÉE** — ⚠ daté du 05-23 alors que v0.9.0 est daté du 05-24 |

### A.3.4 — `docs/` du hub (`.md` de premier niveau)

**19 fichiers `.md` · 4 274 lignes · 149 460 octets.**

| Fichier | Lignes | Date portée | Nature | Objet en une ligne |
|---|---:|---|---|---|
| `ARCHITECTURE_REAL_6PROJECTS.md` | 450 | **2025-12-24** (`:4`) | architecture | Architecture de l'écosystème Panini en 6 projets — source de vérité conservée lors de la purge du 05-12 |
| `ARCHITECTURE_STANDARD.md` | 159 | **2025-11-12** (`:3`) | architecture | Architecture standard du projet Panini |
| `ARCHIVE-INSIGHTS.md` | 238 | ⚠ aucune date dans les premières lignes `(?)` | archive | Archive des insights de recherche |
| `DONNEES_PHONETIQUE_DEVELOPPEMENTALE.md` | 181 | 8 septembre 2025 (`:180`) | données scientifiques | Base de données scientifique : phonétique développementale |
| `ETAT-TRIANGLE-RECHERCHE.md` | 149 | ⚠ aucune date `(?)` | état des lieux | État actuel du triangle humain-science-machine |
| `EVOLUTION_PANINI_SPEAK_SESSIONS.md` | 136 | ⚠ aucune date `(?)` | chronique | Chronique des sessions de développement de PaniniSpeak |
| `GIT_REGISTRY_ARCHITECTURE.md` | 298 | **Thu Dec 26 14:32:15 2025 +0000** (`:91`, citation de commit) | architecture | Documentation d'architecture du Git Registry |
| `index.md` | 23 | ⚠ non daté ; **recréé le 2026-05-12** (ancien symlink cassé vers OntoWave) | index | Table des matières canonique de `docs/` |
| `PLAN_ETUDE_PROTOATHEISTES_v0.1.0.md` | 176 | ⚠ aucune date `(?)` | plan | Plan d'étude du corpus proto-athéistes (préalable au corpus religieux) |
| `PLAN_STRATEGIQUE_RECHERCHES_CROISEES.md` | 272 | ⚠ aucune date `(?)` | plan | Plan stratégique complet des recherches croisées PaniniFS |
| `PROJECT_OVERVIEW.md` | 77 | ⚠ aucune date `(?)` | vue d'ensemble | Vue d'ensemble du projet PaniniFS-Research |
| `PROJECT_RESPONSIBILITY_MATRIX.md` | 471 | **January 1, 2026** (`:4`) | gouvernance | Matrice des responsabilités de l'écosystème Panini |
| `RAPPORT_REALISATION_v0.2.1.md` | 212 | **2025-11-13** (`:3`) | rapport | Rapport de réalisation v0.2.1 (cadre la session du 13 nov. 2025) |
| `README.md` | 69 | ⚠ aucune date `(?)` | index | Point d'entrée de la documentation PaniniFS (seul point d'entrée conservé après la purge du 05-12) |
| `ROADMAP_PHASED_4PHASES.md` | 568 | ⚠ aucune date `(?)` | roadmap | Roadmap de l'écosystème Panini en exécution phasée (4 phases) |
| `ROADMAP-RECHERCHE.md` | 339 | ⚠ aucune date `(?)` | roadmap | Roadmap de recherche PaniniFS |
| `SYNTHESE_CONCEPTUELLE_INTEGRATIVE.md` | 215 | ⚠ aucune date `(?)` | synthèse | « Universal Semantic Primitives for Information Architecture: A Dhātu-Based Approach » |
| `SYNTHESE-RECHERCHE.md` | 209 | **Septembre 2025** (`:210`) | synthèse | Synthèse de recherche fondamentale PaniniFS-Research |
| `TESTS_OPTIMISES.md` | 32 | ⚠ aucune date `(?)` | documentation technique | Scripts de test optimisés PaniniSpeak |

---

## A.4 — Chronologie consolidée

Fusion de **toutes** les sources inventoriées en A.1 à A.3, par date croissante. Une ligne par **jour de session significatif** (et non une par fichier). Colonnes : date — sources concernées — événement principal — sections § — verdict ou jalon marquant.
« G1 » = hub `docs/journal-de-bord/` · « G2 » = `research/docs/journal-de-bord/` · « G3 » = `modules/core/filesystem/Copilotage/journal/` · « G4 » = `research/copilotage/journal/` · « A3 » = documents de doctrine et de spécification.

| Date | Sources concernées | Événement principal | Sections § | Verdict ou jalon marquant |
|---|---|---|---|---|
| **2025-08-30 → 09-01** | ⚠ **aucun journal** — référencés uniquement par `G3/INDEX.md` (liens morts) | Sessions `totoro` antérieures à la journalisation (camping, CI, assimilation d'archives) | — | **Trou documentaire absolu** : 8 fichiers cités par l'index n'existent plus |
| 2025-09-02 | G3 (reconstitué) | CI copilotage, sous-module `copilotage/shared` | — | PR #52 — début de la chaîne documentaire du module `filesystem` |
| 2025-09-03 → 09-06 | G3 (reconstitués) | Pages MkDocs, OntoWave/Playwright, Dhātu v0.1, nettoyage en 3 phases | — | PR #72, #75, #77-80 ; clôt sur « pause de ~2 mois » |
| 2025-09-07 | G1 (rétrospectif) + A3 | Rédaction rétrospective couvrant sept. 2025 → avr. 2026 : découverte des 9 dhātu | renvoi §141 | ⚠ Fichier daté 09-07 mais **écrit en mai 2026** |
| 2025-09-19 | G1 ×2 (dont 1 fichier mal nommé) | Révolution géométrique dhātu : relations en espace 9D, GPU RX 480 ×12 | — | Inclusion 99,2 %, exclusion 97,8 % ; commit `30916a2` |
| 2025-09-20 | G1 ×4 + G4 ×4 (doublons) | Mission d'autonomie : onboarding 10 étapes, quiz 6/6 ; rattrapage système | — | 478 documents, 2 654 atomes, 108 patterns ; santé workspace 25 % (critique) |
| 2025-09-28 | G1 | Migration FEEL → Panksepp | — | `FEEL` (√spṛś) disparaît ; 13 émotions ; composabilité 83,5 % — ⚠ fiche S1 signale une **contradiction de datation** avec `2025-09-07.md:120` |
| 2025-10-26 / 10-27 | A3 (`philosophy-theory/`) | Whitepaper PaniniFS (Draft 1.0) puis analyse philosophique | — | Visée USENIX ATC / ACM SIGOPS ; étage **classé « non vérifié »** par le projet lui-même |
| 2025-11-11 | G1 ×2 (dont 1 `JOURNAL_AUTO`) | Reconstruction post-perte de données | — | 4 commits journalisés ; séquence `53c536eb` citée dans deux sources |
| 2025-11-12 → 11-14 | G1 ×3 `AUTO` + G4 ×3 `AUTO` + G3 ×2 (reconstitués) + A3 | Journalisation automatique, réorganisation, PaniniFS v0.2.0→v0.2.2 | — | 60 commits journalisés côté hub ; premier commit depuis `hauru` ; ⚠ 4 versions concurrentes du 11-12 |
| 2025-12-24 → 12-26 | G1 `AUTO` + A3 | Expérience E1 ; architecture des 6 projets ; Git Registry | — | 17 commits journalisés ; `ARCHITECTURE_REAL_6PROJECTS.md` (2025-12-24) |
| 2026-01-01 | A3 | Matrice des responsabilités de l'écosystème | — | Jalon de gouvernance |
| **2025-11-14 → 2026-02-15** | — | **pause** | — | **Trou documentaire de 3 mois** (annoncé par `G3/2025-11-13-…:59`) |
| 2026-02-16 → 02-19 | G3 ×20 | Pipeline sémantique complet, concept store Dolt, atomes ABS/ENT/QUAL, moteur 7 couches, WSD, sérialisation | registre §1-§14 | **Premier commit dont l'auteur Git est « Copilot »** (02-16) ; « journée la plus dense du projet » (02-17, 15 commits) ; optimisation DoltDB ×877 |
| 2026-02-20 → 02-23 | G3 ×30 | PanLang / dhātu : 10 → 14 langues, course au seuil de 90 %, percée ja/ru/nl/zh | v4.3 → v4.8.17 | 7/7 langues européennes ≥ 90 % (02-21) ; ja +55,3 pp, zh +40,1 pp (02-22) ; ⚠ deux agents en parallèle |
| 2026-03-02 | G3 ×2 | Mise en ligne paninifs.org (site bilingue, universaux) | — | Aucune mesure lexicale nouvelle |
| 2026-03-06 | G3 ×6 + `INDEX.md` | Infra/CI : 6 PR, PlantUML, GitHub Pages | — | **Aucun signal lexical** ; `INDEX.md` généré à 22:42:35Z |
| **2026-02-24 → 04-12** | — | **pauses** (02-24→02-28, 03-01, 03-03→03-05, 03-07→04-12) | — | **Saut documentaire de 38 jours** entre 03-06 et 04-13 |
| 2026-04-13 | G3 | Workflow CodeQL Advanced + `workflow_dispatch` | — | Dernier journal du module `filesystem` — **le gisement G3 s'arrête là** |
| 2026-04-21 | A3 | Audit transversal des incohérences théoriques | — | 1 seul hash (`60d4186`) ; hors périmètre du bloc α = 2/3 |
| 2026-04-22 → 04-23 | G1 ×2 + G2 ×2 (doublons) | **Pivot fondateur « nipada »**, puis premiers tests empiriques de falsification | **§1-§79** | 1 seul ancrage de commit (`01fd010b0..1967dd8f3`, 19 fichiers) ; 7 sous-journaux le 23 |
| 2026-04-24 → 04-25 | G1 ×2 + G2 ×2 | Traduction circulaire bit-perfect, SUJET(11), V6→V7→V14, pivot encyclopédique | **§79-§136** | ω_V6=30030, ω_V7=510510, ω_V14=13 082 547 408 856 533 030 ; ⚠ le fichier du 24 couvre aussi le 25 |
| 2026-04-26 | G1 + G2 | **Session méthodologique fondatrice** : falsification, verdict révisé, confirmation, puis auto-renversement | **§135-§201** | ~8 h autonomes ; 2 hashes réels seulement ; décomptes de commits contradictoires (12 / 11 / 7 / 13) |
| 2026-04-27 → 04-30 | G1 ×3 + G2 ×4 | H5, H2, LOO, nettoyages négatifs, densification par cellules, V_OPT v2/v3 | **§195-§213** | 6 commits dual explicites puis **aucun hash** ; ⚠ 3 fichiers « un jour » couvrant plusieurs sessions |
| 2026-04-28 | G2 | **Jour sans session** | §206p (renvoi) | « Pas de commit dans les repos Panini ou Panini-Research ce jour » |
| 2026-05-01 | G1 + G2 | Propagation V14, double falsification, corpus v212f, V_OPT v4, LOO | **§210a-§217** | 8 hashes réels ; ⚠ **changement de machine** en cours de session |
| 2026-05-02 → 05-04 | G1 (05-02) + G2 ×3 | Phase F (plan de ~100 étapes) ; extension Greco-Latin ; **PREMIER RÉSULTAT POSITIF** de la falsification | **§217-§233** | R²_merged = 0,1586, z = 342,7 (§233) ; 7 hashes cités le 05-02 |
| 2026-05-05 | G1 + G2 (⚠ **contenus divergents**) | Scan single-node §259 (hub) / §234-§243 matinal (research) | **§221v-§259** | R² = 0,8091 (graph v15r) puis « RECORD » sur v15s |
| 2026-05-06 → 05-07 | **G1 seulement** | Corpus v260, Gutenberg fetcher, graphe v18p, phrasème/MWE | **§260-§272** | ⚠ **Aucune fiche d'extraction** ; le sous-module research n'a pas ces journaux |
| 2026-05-11 → 05-19 | **G1 seulement** | Audit de cohérence documentaire, purge « Single Source of Truth », sync des submodules | aucun § | ⚠ 3 fichiers sans fiche ; le 05-12 contient une section datée du 15 mai |
| **2026-05-06 → 05-19 (côté research)** | — | **aucun journal** | — | **Trou documentaire de 14 jours** dans G2 |
| 2026-05-20 → 05-31 | G2 ×13 + A3 (`REPRISE_v0.5 → v1.0.0`) | Sprint ISO + ADD, densification encyclopédique L1-L5, graphe v22→v28, V_OPT v6, loi de puissance | **§271-§385** | **Milestone R² = 0,909139 (05-23) — H₀ validée** (r=0,9535, p≈10⁻²⁴⁰, n=655 paires) ; 56 hashes uniques ; ⚠ 5 discordances de date documentées et une cause racine identifiée (« les agents déduisaient la date du contexte », règle `DATE_JOURNAL_VERIFIER`) |
| 2026-06-01 → 06-07 | G2 ×9 | Bascule du programme : fin de la falsification → pipeline sémantique, encyclopédie v2 (molécules v2→v13.9), API | **§386-§547** | ~147 hashes ; **§527 REJETÉ** au quality check (06-05) : épilogue de la falsification ; ⚠ §466 doublé, §478 doublé, titres `## 3.`/`## 6.` dupliqués |
| 2026-06-08 → 06-18 | G2 ×6 (06-08, 09, 13, 17, 18) | Ingestion Wikipédia/Gutenberg, SSD, OpenCL, FPGA Storey Peak (JTAG), roadmap E2E | **aucun §** (sauf renvoi §334) | ⚠ **Aucun marqueur §490-§558** : 5 journaux non numérotés ; le 06-13/06-17 sont un **fil matériel parallèle** |
| 2026-06-28 → 06-30 | G2 ×3 + A3 (3 rapports finaux, `SYNTHESE_PIPELINE`) | Audit critique, plan de redressement, audit total, vérité de la reconstruction | **§559-§632** | 23 hachages cités ; ⚠ §609 et §618 dupliqués ; daemons traversant les dates |
| 2026-07-01 → 07-15 | G2 ×10 + A3 (`ROADMAP_v2`, `ROADMAP_v3`, `CRITIQUE_NIPADA`) | Vision corrigée, six expériences négatives, industrialisation, tournant « zéro bigramme », 1→15 langues, critique interne §868, redressement | **§633-§900** | ~60 commits cités ; ⚠ 07-03 écrit **à rebours** ; §674/§675 dupliqués ; **8 fichiers sur 12 sans aucun hash** dans la fiche S11 |
| **2026-07-16 → 07-25** | — | **aucun journal** | — | **Trou documentaire de 10 jours** |
| 2026-07-26 → 07-31 | G1 ×2 + G2 ×2 (⚠ **homonymes divergents**) | Bascule d'infrastructure : mise à jour globale des repos, machine Hauru (40 cœurs, 125 Go, 2× RTX 5000) | §899-§900 | ⚠ Le fichier de research du 07-26 est **vide** (15 l., aucune entrée) ; benchmark machine 0,303 s |
| **2026-08-01 → 08-27** | — | **aucun journal** | — | **Trou documentaire de 27 jours** |
| 2026-08-28 → 08-29 | G2 (08-29) + **A3 ×13** (`philosophy-theory/`) | Bloc théorique α = 2/3 : classe KPZ, polymère dirigé, fBm H=2/3, Tracy-Widom, faisceaux/fibration, spécifications T1-T8, audit bibliographique, portefeuille de candidats | §4, §869 | 30 théories formalisées (F1-F29 + contrôle négatif) ; 9 hashes ; documents **rédigés sans exécution** (hôte Termux) |
| 2026-09-07 | **G1 seulement** | Sync/bump des 15 submodules ; 2 en retard | — | Orphelin `research/deployments/nipada-public` identifié |
| 2026-09-08 | G1 + G2 (⚠ **homonymes divergents**) + **A3 ×5** | Porte d'entrée G1-G4 verte (722 tests, DTP 48/48, R²=0,909139 reproduit) ; **effondrement de H₀** ; tournant analytique | G1-G4, rounds 1-29 | ⚠ Le 09-08 research déborde sur le 09-09 (seed `20260909`) ; 3 révisions doctrinales majeures datées du 09-08 |
| 2026-09-09 | G2 | Prototype formel P0-P3 et exploitation du corpus | rounds 1-13/50 | 4 documents de révision fondationnelle datés du même jour ; `DOCUMENT_DE_CONTEXTE_v3.0` devient la vision courante |
| 2026-09-10 | G2 (+ A3 : `ROADMAP_NOYAU`, `VISION_TECHNIQUE_NOYAU`) | **Le noyau devient un système formel** (CIC-lite, certitudes, kernel de vérification) | rounds 1-58 (J1-J8), §8 | V14 reclassé en **candidat révisable** ; ⚠ fichier appendé (l'« état final » est au milieu) ; seul log brut de session conservé (`session-logs/`, 21,3 Mo) |

**Lecture synthétique.** La chaîne documentaire est **continue du 2026-04-22 au 2026-06-09** (49 jours consécutifs couverts, hub et research confondus), puis se fragmente : 3 trous majeurs après le 15 juillet (16-25/07, 01-27/08, 01-06/09). En amont, elle est **discontinue par construction** : journaux reconstitués pour septembre 2025, journaux automatiques pour novembre-décembre 2025, une seule chaîne dense pour février-avril 2026, et **deux trous de pause explicitement annoncés** par le projet lui-même (~2 mois et ~3 mois).

---

## A.5 — Cartographie des recoupements

### A.5.1 — Fichiers présents en double entre le hub et `research/`

**15 noms de fichiers sont communs** à `docs/journal-de-bord/` (hub) et `research/docs/journal-de-bord/`. Comparaison par `md5sum` sur **la totalité des 15** (et non sur 3 exemples) :

| Fichier | md5 hub vs research | Lignes hub / research | Verdict |
|---|---|---|---|
| `2026-04-22.md` | identiques | 2 173 / 2 173 | **Duplication stricte** |
| `2026-04-23.md` | identiques | 846 / 846 | **Duplication stricte** |
| `2026-04-24.md` | identiques | 1 616 / 1 616 | **Duplication stricte** |
| `2026-04-25.md` | identiques | 1 201 / 1 201 | **Duplication stricte** |
| `2026-04-26.md` | identiques | 2 501 / 2 501 | **Duplication stricte** |
| `2026-04-27.md` | identiques | 819 / 819 | **Duplication stricte** |
| `2026-04-29.md` | identiques | 305 / 305 | **Duplication stricte** |
| `2026-04-30.md` | identiques | 224 / 224 | **Duplication stricte** |
| `2026-05-01.md` | identiques | 299 / 299 | **Duplication stricte** |
| `2026-05-02.md` | identiques | 304 / 304 | **Duplication stricte** |
| `2026-05-05.md` | **différents** | 182 / 220 | ⚠ **Homonymie, pas duplication** : le hub porte le §259 de l'après-midi, research le §234-§243 du matin |
| `2026-07-26.md` | **différents** | 31 / 15 | ⚠ **Homonymie** : deux journaux distincts (hub = mise à jour des repos ; research = journal vide) |
| `2026-07-31.md` | **différents** | 57 / 125 | ⚠ **Homonymie** : hub = optimisation du workspace ; research = état NIPADA + benchmark machine |
| `2026-09-08.md` | **différents** | 19 / 718 | ⚠ **Homonymie** : hub = bump de submodule ; research = porte G1-G4 et effondrement de H₀ |
| `README.md` | **différents** | 52 / 54 | ⚠ Deux index distincts (hub : conventions ; research : renvoi `Panini-Research`) |

**Bilan : 10 duplications strictes et 5 homonymies divergentes.** Les trois exemples exigés par le cahier des charges (`2026-04-22.md`, `2026-04-26.md`, `2026-05-01.md`) sont confirmés identiques par md5 ; les 7 autres le sont également.
**Conséquence de méthode :** pour les 10 fichiers identiques, la fiche d'extraction (qui cite le chemin du hub) vaut pour les deux gisements. Pour les 5 homonymes divergents, **une seule des deux versions a été dépouillée** (celle du hub pour 05-05, 07-26, 07-31, 09-08) : la version de research n'est couverte par aucune fiche `(?)`.

### A.5.2 — Doublons d'un même fichier à plus de deux emplacements

| Fichier logique | Emplacements | Longueurs | Verdict |
|---|---|---|---|
| `JOURNAL_AUTO_2025-11-12_hauru.md` | hub · research/copilotage · modules/core/filesystem · modules/orchestration/colab | 104 946 / 87 628 / 2 216 / 48 l. | ⚠ **4 versions différentes** du même journal de commits |
| `JOURNAL_AUTO_2025-11-13_hauru.md` | hub · research/copilotage · modules/core/filesystem | 1 565 / 468 / 138 l. | ⚠ **3 versions différentes** |
| `JOURNAL_AUTO_2025-12-24_hauru.md` | hub · research/copilotage | 776 / 120 l. | ⚠ **2 versions différentes** |
| `JOURNAL_MISSION_AUTONOMIE_20250920.md` | hub · research/copilotage | 64 / 64 l., 2 461 o chacun | Duplication stricte |
| `lessons_learned.md` | hub · research/copilotage | 42 / 42 l., 1 560 o | Duplication stricte |
| `rapport_rattrapage_20250920.md` | hub · research/copilotage | 145 / 145 l., 4 729 o | Duplication stricte |
| `session_onboarding_ecosysteme_20250920.md` | hub · research/copilotage | 160 / 160 l., 6 452 o | Duplication stricte |

### A.5.3 — Périodes sans aucun journal (trous documentaires), par gisement

**G1 — hub `docs/journal-de-bord/`**
- 2025-09-08 → 2025-11-10 : aucun fichier (seul `2025-09-07.md` couvre la période, en rétrospectif) — **~2 mois**.
- 2025-11-15 → 2026-04-21 : aucun fichier — **~5 mois** (seuls les `JOURNAL_AUTO` des 11-14 nov. et 24 déc. 2025 s'intercalent).
- 2026-04-28 : absent du hub (présent dans research) — **jour manquant dans un gisement mais pas dans l'autre**.
- 2026-05-03, 2026-05-04 : absents du hub (présents dans research).
- 2026-05-08 → 2026-05-10 : absent — 3 jours.
- 2026-05-13 → 2026-05-18 : absent — 6 jours.
- 2026-05-20 → 2026-07-25 : absent — **66 jours**.
- 2026-08-01 → 2026-09-06 : absent — **37 jours**.
- 2026-09-09 → (date de rédaction) : absent — le hub **n'a aucun journal après le 09-08**.

**G2 — `research/docs/journal-de-bord/`**
- Toute la période antérieure au **2026-04-22** : **aucun fichier** (le gisement ne commence qu'au 22 avril 2026).
- 2026-05-06 → 2026-05-19 : absent — **14 jours**.
- 2026-05-27 : absent — 1 jour.
- 2026-06-10 → 2026-06-12 : absent — 3 jours.
- 2026-06-14 → 2026-06-16 : absent — 3 jours.
- 2026-06-19 → 2026-06-27 : absent — **9 jours** (fiche S9 : « trou de 10 jours (19-27 juin) »).
- 2026-07-06 et 2026-07-10 : absents — 2 jours isolés.
- 2026-07-16 → 2026-07-25 : absent — **10 jours** (documenté comme tel par la fiche S11).
- 2026-07-27 → 2026-07-30 : absent — 4 jours.
- 2026-08-01 → 2026-08-28 : absent — **27 jours**.
- 2026-09-01 → 2026-09-07 : absent — 7 jours.

**G3 — `modules/core/filesystem/Copilotage/journal/`**
- 2025-09-07 → 2025-11-11 : « Pause de ~2 mois (aucun commit entre sept 6 et nov 12) » — **annoncée par le projet lui-même** (`2025-09-06-…:60`).
- 2025-11-14 → 2026-02-15 : « Pause de ~3 mois (aucun commit entre nov 13 et fév 16) » — **annoncée** (`2025-11-13-…:59`).
- 2026-02-24 → 2026-02-28 : absent — 5 jours.
- 2026-03-01 : absent — 1 jour.
- 2026-03-03 → 2026-03-05 : absent — 3 jours.
- 2026-03-07 → 2026-04-12 : absent — **38 jours** (saut le plus long du gisement).
- Après 2026-04-13 : **le gisement s'arrête définitivement** (aucun journal postérieur).

**G4 — `research/copilotage/journal/`**
- Hormis les 3 journaux automatiques (11-12, 11-13, 12-24 nov./déc. 2025) et les 4 rapports du 20 sept. 2025, ce gisement **ne contient aucune entrée de session en propre** : tous ses `.md` sont soit des journaux automatiques, soit des copies de fichiers du hub. Couverture réelle : **4 jours distincts** (2025-09-20, 2025-11-12, 2025-11-13, 2025-12-24) sur toute l'histoire du projet.

**Bilan des trous.** Le gisement G1 et le gisement G2 sont **complémentaires et non redondants** sur la période avril-mai 2026 : 05-03, 05-04, 04-28 n'existent que dans G2 ; 05-06, 05-07, 05-11, 05-12, 05-19 n'existent que dans G1. Aucune source unique ne couvre l'intégralité de la chronologie — c'est la raison d'être de la fusion opérée en A.4.

### A.5.4 — Fichiers vides ou quasi vides

| Fichier | Lignes | Octets | Constat |
|---|---:|---:|---|
| `research/docs/journal-de-bord/.gitkeep` | 0 | **0** | **Fichier totalement vide** (marqueur de versionnage, sans contenu) |
| `research/docs/journal-de-bord/2026-07-26.md` | 15 | 536 | **Journal vide** : aucune entrée de session, seulement 2 hashes cités et un état de dépôt (fiche S11 : « journal vide ») |
| `research/docs/journal-de-bord/2026-04-28.md` | 21 | 558 | **Journal de jour sans session** : « Jour sans session active. Pas de commit […] ce jour » |
| `research/docs/journal-de-bord/2026-05-20.md` | 24 | 1 945 | **Quasi vide** : configuration d'agents, explicitement « prologue, hors science » ; 0 hash cité |
| `docs/journal-de-bord/2026-09-08.md` | 19 | 1 357 | Quasi vide : un seul fait (bump de submodule) et des actions de documentation |
| `docs/journal-de-bord/2026-07-26.md` | 31 | 1 337 | Quasi vide : mise à jour des repos, aucun contenu scientifique |
| `docs/journal-de-bord/2026-09-07.md` | 33 | 2 699 | Quasi vide : sync de submodules uniquement |
| `docs/journal-de-bord/2026-05-19.md` | 33 | 1 904 | Quasi vide : synchronisation de submodules uniquement |
| `docs/journal-de-bord/2026-05-12.md` | 60 | 4 259 | Court : purge documentaire (aucune mesure) |
| `modules/…/2026-02-21-hauru-v4810-it-fi-898pct.md` | 36 | 1 223 | Le plus court journal de version du gisement G3 |
| `research/REPRISE_v0.4.0-alpha.md` | 250 | — | (pour mémoire : le plus court des guides de reprise, mais non vide) |

**Aucun journal de session des gisements G1 et G2 n'est vide au sens strict** (0 octet) hormis le `.gitkeep` de G2. Les deux cas de vacuité réelle sont donc **le `.gitkeep`** et **`research/docs/journal-de-bord/2026-07-26.md`**.

### A.5.5 — Cas de datation divergente repérés

**Divergences entre le nom du fichier et la période réellement décrite — ou datation rétroactive, ou fil parallèle — (27 cas) :**

| Fichier | Date portée | Date/période réelle | Source du constat |
|---|---|---|---|
| `docs/journal-de-bord/2025-09-07.md` | 2025-09-07 | sept. 2025 → **22 avril 2026** | Fiche S1 #1 (`:3`) — rédigé en mai 2026 |
| `docs/journal-de-bord/JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md` | **19 janvier 2025** | **19 septembre 2025** | Fiche S1 #2 — même session, même commit `30916a2` que le fichier `20250919` |
| `docs/journal-de-bord/2026-04-22.md` | 2026-04-22 | ~**2 jours** (annotation « Session de travail longue (~2 jours) ») | `:5`, fiche S2 |
| `docs/journal-de-bord/2026-04-23.md` | 2026-04-23 | 7 sous-journaux, 08h31 → 14h30 le même jour | Fiche S2 |
| `docs/journal-de-bord/2026-04-24.md` | 2026-04-24 | **24 ET 25 avril** (commits §98-§100 du 25) | Fiche S3 — commit `64e9ccdc` « correction date 25 avril » |
| `docs/journal-de-bord/2026-04-27.md` | 2026-04-27 | au moins **deux continuations** distinctes | Fiche S5 (`:630-635`) |
| `docs/journal-de-bord/2026-05-02.md` | 2026-05-02 | **5 sessions**, dont 2 postérieures | Fiche S6 — « discordance forte » |
| `docs/journal-de-bord/2026-05-12.md` | 2026-05-12 | contient une section **datée 15 mai 2026** | En-tête `## Grand ménage de la documentation (15 mai 2026)` |
| `research/docs/journal-de-bord/2026-05-21.md` | 2026-05-21 | contient une session datée **2026-05-22** | `:863`, fiche S7 |
| `research/docs/journal-de-bord/2026-05-22.md` | 2026-05-22 | contient §319A/§319B datés **2026-05-24** **et** §321A daté 2026-05-22 | `:899`, `:915`, `:983`, fiche S7 |
| `research/docs/journal-de-bord/2026-05-23.md` | 2026-05-23 | contient « §339a COMPLET » daté **2026-05-24** (doublon de 05-24) | `:965`, fiche S7 |
| `research/docs/journal-de-bord/2026-05-24.md` | 2026-05-24 | **documente lui-même** la cause racine : `2026-05-24.md` créé le 05-22 (`f88e1126`), `2026-05-25.md` créé le 05-23 (`323255aa`) | `:129-143`, fiche S7 |
| `research/docs/journal-de-bord/2026-06-29.md` | 2026-06-29 | déborde sur **2026-06-30 01h40** | `:2222`, fiche S9 |
| `research/docs/journal-de-bord/2026-06-30.md` | 2026-06-30 | **deux sessions** (nuit 20h29→08h28 et journée 09h20→20h46) | `:3`, fiche S9 |
| `research/docs/journal-de-bord/2026-07-01.md` | 2026-07-01 | commence le **30 juin 02h18** | `:3`, fiche S10 |
| `research/docs/journal-de-bord/2026-07-02.md` | 2026-07-02 | en-tête « 08h00-11h00 » mais contenus jusqu'à **17h35** ; ordre narratif non fiable | `:3`, `:1955`, fiche S10 |
| `research/docs/journal-de-bord/2026-07-03.md` | 2026-07-03 | **écrit à rebours** (§695 à 13h25 → §683 à 00h00) | Fiche S10 |
| `research/docs/journal-de-bord/2026-07-14.md` | 2026-07-14 | **deux sessions** dans un même fichier | Fiche S11 |
| `research/docs/journal-de-bord/2026-08-29.md` | 2026-08-29 | couvre **28-29/08** (date système vérifiée) | `:4`, fiche S11 |
| `research/docs/journal-de-bord/2026-09-08.md` | 2026-09-08 | déborde sur **2026-09-09** (seed `20260909`) | `:682`, fiche S11 |
| `research/docs/journal-de-bord/s526_graph_integration_DOC.md` | (nom non daté) | **2026-06-04** — antérieur à la plage §806-§825 de la fiche S11 | `:270`, `:277`, fiche S11 |
| `research/docs/journal-de-bord/2026-06-13.md` & `2026-06-17.md` | 2026-06-13 / 17 | **fil matériel FPGA parallèle** aux sessions NIPADA | Fiche S9 |
| `philosophy-theory/ANALYSE_INCOHERENCES_THEORIQUES_v0.1.md` | (nom non daté) | **2026-04-21** — hors périmètre du bloc α = 2/3 des 28-29/08 | Fiche S14 §9.1 |
| `philosophy-theory/SPEC_R2_CORPUS_DIVERS_v0.1.md` | 2026-08-28 | contient une **note insérée le 2026-09-09** (datation rétroactive) | `:5`, fiche S14 |
| `philosophy-theory/VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md` | 2026-08-29 (+ note 09-09) | commit `282b01c8c` du **09-10** | Fiche S15 #7 |
| `docs/NIPADA_VULGARISATION.md` | « §271 — 2026 » | intègre **§272** en corps de texte | `:729-736`, fiche S16 |
| `research/REPRISE_v1.0.0-alpha.md` | **2026-05-23** (§330-§337) | postérieur à `REPRISE_v0.9.0-alpha.md` daté **2026-05-24** | ⚠ **inversion d'ordre** entre numéro de version et date |

**Divergences structurelles de nommage (par conception) :**
- 10 fichiers de G3 sont nommés `*-reconstitue-*` : la date du nom est celle des **commits reconstitués**, pas celle de la rédaction (qui est uniformément le **2026-02-18**).
- Les 5 fichiers `JOURNAL_AUTO_*_hauru.md` du hub portent la date des **commits journalisés**, mécaniquement fiable (horodatage du hook), contrairement à tous les autres journaux.
- Plusieurs fichiers de G3 sont **multi-versions** : `v4815` = v4.8.15 + v4.8.17, `v47p` = v4.7 + v4.7.1, `v483` = R1 + R2 — la version la plus élevée n'est pas toujours la plus récente dans l'ordre d'exécution.
- **Discordance de nommage de dépôt, non résolue par le projet** : les journaux d'ingestion citent `/home/stephane/GitHub/Panini-Research/...` tandis que le dépôt dépouillé est `/home/stephane/Data13TB/stephane/GitHub/Panini/research/` ; les fiches S8 et S9 constatent que **deux dépôts distincts coexistent** dans les mêmes sessions, aucun n'étant déclaré canonique.

### A.5.6 — Références mortes dans l'index du gisement 3

`modules/core/filesystem/Copilotage/journal/INDEX.md` (102 lignes, généré le 2026-03-06T22:42:35Z) contient **79 liens** vers des fichiers `*.md`, dont **14 pointent vers des fichiers absents** du dossier :

`2026-04-13-hauru-workflow-codeql-triage.md` · `2026-02-22-hauru-panini-web-decentralise.md` (cité 2×) · `2026-02-22-hauru-panini-web-cli-save-dolt-net.md` · `2026-02-22-hauru-panini-web-persistence-dolt-14lang-libp2p.md` (cité 2×) · `2025-09-01-totoro-pid390178-rattrapage.md` · `2025-09-01-totoro-pid389223-session.md` · `2025-08-30-totoro-pid17771-camping-final.md` · `2025-08-30-session.md` · `2025-08-30-RECAPITULATIF-COMPLET-totoro-pid17771.md` · `2025-08-30-linux-pid0-assimilation-archives.md` · `2025-08-30-hauru-pid74498-session.md` · `2025-08-30-ci-stabilisation-merge.md`.

**Lecture.** Deux familles de pertes : (a) **huit journaux du 30 août et 1ᵉʳ septembre 2025**, antérieurs au début de la chaîne conservée — la période la plus ancienne du projet n'est documentée que par des liens morts ; (b) **quatre journaux de février et avril 2026** (dont trois sur PaniniWeb et un sur le triage CodeQL) mentionnés, résumés en une phrase dans l'index, mais dont le fichier n'existe plus. L'index a donc été généré à un moment où ces fichiers existaient (2026-03-06 pour la partie février, plus tard pour avril) : il conserve le **seul résumé subsistant** de leur contenu.

---

## A.6 — Tableau de bord des volumes mesurés

| Gisement | Chemin | Fichiers comptés | Lignes | Octets |
|---|---|---:|---:|---:|
| G1 — hub | `docs/journal-de-bord/` | **35** | 126 367 | 10 084 840 |
| G2 — research | `research/docs/journal-de-bord/` (hors `session-logs/`) | **67** (66 `.md` + 1 `.gitkeep`) | 44 810 | 2 229 575 |
| G3 — module filesystem | `modules/core/filesystem/Copilotage/journal/` | **63** (62 journaux + `INDEX.md`) | 6 571 | 312 199 |
| G4 — research/copilotage | `research/copilotage/journal/` | **7** `.md` (11 fichiers au total) | 88 627 | 6 526 201 |
| **Total A.1** | — | **172** | **266 375** | **19 152 815** |
| A.3.1 | `research/philosophy-theory/` | **28** | 4 625 | 291 872 |
| A.3.2 | `research/docs/` (niveau 1) | **11** | 2 693 | 156 661 |
| A.3.3 | `research/REPRISE_v*.md` | **7** | 2 777 | 122 305 |
| A.3.4 | `docs/` (niveau 1) | **19** | 4 274 | 149 460 |
| **Total A.3** | — | **65** | **14 369** | **720 298** |
| **Total général inventorié** | — | **237** | **280 744** | **19 873 113** |

**Hors périmètre mais comptabilisé pour mémoire** : `research/docs/journal-de-bord/session-logs/2026-09-10-session-abe7319c.jsonl.zstd` (21 284 522 octets) ; les 3 copies supplémentaires de `JOURNAL_AUTO_*` dans `modules/core/filesystem/docs/journal-de-bord/` et `modules/orchestration/colab/docs/journal-de-bord/` ; les fichiers de doctrine de `research/philosophy-theory/` **dépouillés deux fois** par les fiches S14, S15 et S16 (15 documents lus par deux fiches distinctes — recoupement volontaire, non duplication de source).
