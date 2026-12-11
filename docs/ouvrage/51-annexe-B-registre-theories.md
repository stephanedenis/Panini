# Annexe B — Registre chronologique des théories

## B.0 Comment utiliser cette annexe

Cette annexe est le registre de toutes les théories, tous les formalismes, tous les modèles et tous
les protocoles convoqués par le projet Panini entre septembre 2025 et le 13 septembre 2026. Elle compte
**une entrée par théorie ou famille de théories**, jamais une entrée par mention : une théorie citée
dans six journaux différents n'apparaît **qu'une fois**, avec ses mentions consolidées. Les entrées
sont regroupées par **période d'entrée** — la date à laquelle la théorie *entre* dans le projet, non
celle à laquelle elle est discutée —, parce que c'est cette date qui commande le critère d'acceptation
appliqué. Les **statuts** utilisent la taxonomie de l'ouvrage (`02-comment-lire.md:97-105`) :
`[Ac]` Accepté, `[Re]` Rejeté, `[Né]` Neutre, `[Fa]` Falsifié, `[Rét]` Rétrogradé,
`[Ca]` Candidat, `[In]` Indéterminé, `[Ab]` Abandonné. Chaque tableau porte un **statut final** :
celui constaté en fin de projet (13 septembre 2026), qui peut différer du statut d'entrée. Les renvois
`fichier:ligne` sont ceux des fiches d'extraction, dont la clé est donnée ci-dessous ; les numéros `§`
sont ceux de la roadmap continue du projet (Annexe A). Trois avertissements de lecture sont
nécessaires. **Premier** : la marque `[Ac]` signifie « accepté selon le critère alors en vigueur » et
non « vrai » — le seuil `Δ R² > +0,01` n'existe pas dans les journaux du hub de mai 2026, qui
raisonnent en `Δ > +0,0001`. **Deuxième** : une marque `[Fa]` n'est employée que lorsqu'un énoncé a
été activement contredit par une mesure ou une preuve ; quand une théorie cesse simplement d'être
utilisée, la marque est `[Ab]` ou `[Rét]`. **Troisième** : lorsque les fiches n'établissent pas le
statut final d'une entrée, la marque employée est `[Ca]` ou `[In]`, et le fait est signalé. Les
théories qui n'apparaissent qu'une fois et ne sont jamais réutilisées sont regroupées en **B.9** ;
l'index alphabétique des auteurs est en **B.10** ; les comptages sont en **B.11**.

**Clé des renvois** (source de dépouillement → fiche) :

| Clé | Source dépouillée | Période couverte |
|---|---|---|
| `S1` | `docs/journal-de-bord/` — fondations 2025 (14 fichiers, dont `JOURNAL_AUTO_*`) | sept. 2025 – déc. 2025 |
| `S2` | `2026-04-22.md`, `2026-04-23.md` (pivot) | 22-23 avr. 2026 |
| `S3` | `2026-04-24.md`, `2026-04-25.md` | 24-25 avr. 2026 |
| `S4` | `2026-04-26.md` | 26 avr. 2026 |
| `S5` | `2026-04-27.md`, `2026-04-29.md`, `2026-04-30.md`, `2026-05-01.md` | 27 avr. – 1er mai 2026 |
| `S6` | `2026-05-02.md`, `2026-05-05.md` (hub) | 2-5 mai 2026 |
| `S7` | `research/docs/journal-de-bord/2026-05-20…31.md` (13 fichiers) | 20-31 mai 2026 |
| `S8` | `research/docs/journal-de-bord/2026-06-01…07.md` (9 fichiers) | 1er-7 juin 2026 |
| `S9` | `research/docs/journal-de-bord/2026-06-08…30.md` (8 fichiers) | 8-30 juin 2026 |
| `S10` | `research/docs/journal-de-bord/2026-07-01…11.md` (9 fichiers) | 1er-11 juil. 2026 |
| `S11` | `research/docs/journal-de-bord/2026-07-12…09-10.md` (12 fichiers) | 12 juil. – 10 sept. 2026 |
| `S12` | `modules/core/filesystem/Copilotage/journal/` — 2025-09 → 2026-02-19 (20 j.) | sept. 2025 – 19 févr. 2026 |
| `S13` | `modules/core/filesystem/Copilotage/journal/` — 2026-02-20 → 04-13 (44 f.) | 20 févr. – 13 avr. 2026 |
| `S14` | `research/` — `THEORIE_ALPHA_2_3*`, `THEORIE_FAISCEAUX*`, `SPEC_*`, `ANALYSE_*`, `AUDIT_*` | 21 avr. – 29 août 2026 |
| `S15` | `research/philosophy-theory/*` (12 doc.) + `research/docs/ARCHITECTURE_NOYAU_NIPADA_v1.0.md`, `ETUDE_PROJET_PARENT_v1.0.md` | 29 août – 11 sept. 2026 |
| `S16` | `research/philosophy-theory/*` (10 doc.) + `docs/NIPADA_VULGARISATION.md` | 26 oct. 2025 – 10 sept. 2026 |

Dans les colonnes « Entrée » et « Devenir », `07-01:145` signifie ligne 145 du journal du 1er juillet
2026 ; `§318` renvoie à la section 318 de la roadmap ; les chemins complets des sources sont donnés par
l'Annexe A.

---

## B.1 — Fondations (septembre – décembre 2025)

**Périmètre** : les 14 journaux de `S1` (19 sept. – 24 déc. 2025, dont 5 journaux automatiques de
commits) et les 20 journaux de `S12` pour la partie 2025 (2 sept. – 13 nov. 2025). Avertissement : le
fichier `2025-09-07.md` est une **rétrospective rédigée en mai 2026** (`2025-09-07.md:3`) ; les entrées
qu'il porte et qui décrivent des faits d'avril 2026 sont marquées « annoncé, hors périmètre ».

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **Dhātu (racines verbales sanskrites)** | Pāṇini, *Aṣṭādhyāyī*, IVe s. av. J.-C. | 4 sept. 2025 (v0.1) ; 7 sept. | Inventaire d'atomes ; ~2 000 racines dont ~40 fondamentales | `[Ac]` **puis `[Rét]`** : « MÉGA-HUB » mais nombre instable (7, 9, 10, 23, 30, 61) = « contradiction #1 bloquante » | Base de V9 → V14, puis « implémentation historique » en sept. 2026 (`S12:J/2026-02-19-hauru-experiment-registry.md:229-231`) |
| **Optimisation combinatoire (hill-climbing)** | interne ; `dhatu_set_optimizer.py` | 7 sept. 2025 | Sélectionner le jeu minimal d'atomes couvrant le sens | `[Ac]` : 1 000+ combinaisons, plateau mesuré à 9 | `optimisation_hillclimbing/` dans `research/` (`S1:2025-09-07.md:36,50`) |
| **Géométrie vectorielle / distance cosinus** | interne, « sémantique vectorielle moderne » | 19 sept. 2025 | Convertir les relations linguistiques en propriétés géométriques mesurables (espace 9D) | `[Ac]` **puis `[In]`** — « mesuré puis non répliqué » ; seuils <0,3 / >0,7 / <0,1 | Devient la signature V14 (`S1:JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:5-27`) |
| **NSM — Natural Semantic Metalanguage** | Anna Wierzbicka, 1972 ; Goddard | 7 sept. 2025 (analyse concurrentielle) ; 8 nov. (comparaison) | Étalon : 65 primitives jugées non-computables (Nirenburg) et instables (Levinson) | `[Re]` **comme base**, conservé comme étalon ; **revient en grâce** en février 2026 (`[Ac]` actif) ; **rétrogradé** en mai, **reconnu non adopté** en sept. 2026 | `[Rét]` final : « reconnu, non adopté » (`S1:2025-09-07.md:56` ; `S11:CRITIQUE…:34`) |
| **Grammaire universelle (UG)** | Chomsky ; Baker, Goddard, Pereira | 19 sept. 2025 | Concurrent jugé « purement syntaxique » | `[Re]` comme base en 2025 ; `[Ac]` partiel en 2026 (Merge) | `S1:JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md:77` |
| **Fonctions lexicales / compositionnalité** | Igor Mel'čuk, 1996 | 7 sept. 2025 (filiation revendiquée) | Primitives sémantiques + fonctions lexicales : ancêtre de la composition d'atomes | `[Ca]` en 2025 (non opérationnalisée) ; **`[Ac]` en juin 2026** (gold standard 16/16) | Inscrit dans la généalogie V14 (`S1:2025-09-07.md:212`) |
| **Émotions de base (modèles concurrents)** | Paul Ekman ; James Russell | 28 sept. 2025, 9 modèles comparés | Écarter les modèles moins compositionnels | `[Re]` : 8.14 et 7.71 contre 9.0 pour Panksepp | — (`S1:RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:19`) |
| **Systèmes émotionnels de Panksepp** | Jaak Panksepp | 28 sept. 2025, migration FEEL→Panksepp (12 concepts) | Remplacer FEEL par 7 atomes neurobiologiquement fondés | `[Ac]` mesuré : overall 0.961 ; conformité « Miller 7±2 » revendiquée | 7 des 13 dhātu ; étendu à 8 axes en février 2026 (`S1:…20250928.md:22,64-67`) |
| **Oxymores / zone d'antagonisme 0,3-0,5** | interne, sur insight de l'auteur | 28 sept. 2025 | Produire des émotions composées créatives | `[Ca]` — « 85 % de potentiel revendiqué, sans corpus » | Piste « IA émotionnelle » (`S1:…20250928.md:52-60,81`) |
| **H₀ — distance lexicale ∝ distance topologique** | interne | 19 sept. 2025 + graphe de transmission philosophique | Énoncé falsifiable : « la distance lexicale V14 est proportionnelle à la distance topologique dans le graphe de transmission documenté » | `[Ca]` en 2025 (graphe « embryonnaire ») → `[Ac]` mai 2026 (R²=0,909139) → **`[Rét]`/`[Fa]` OOS** : « non généralisant hors échantillon (rejet documenté) » | « Instrument historique » (sept. 2026) — `S1:2025-09-07.md:87-91` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:138` |
| **V9 → V14 (vocabulaire d'atomes)** | interne | V9 = 9 dhātu (7 sept. 2025) ; V14 = 14 primitives | Fixer et versionner l'inventaire des atomes | V9 `[Ac]` mesuré ; V14 `[Ca]` annoncé puis `[Ac]` pivot ; **`[Rét]`** en juillet 2026 (« candidat révisable », « V14 immuable » **abrogée**) | Socle de NIPADa puis couche descriptive (`S1:2025-09-07.md:51` ; `S11:2026-07-14.md:1058`) |
| **Leibniz — *Characteristica Universalis*** | G. W. Leibniz, 1679 | 22 avr. 2026 (annoncé en sept. 2025) | Assigner chaque primitive à un nombre premier ; concepts = produits (BOUNDARY=2, SEQUENCE=3, VALUE=5, REFERENCE=7, REPETITION=11 ; PNG header = 2×3×5×19 = 570) | `[Ac]` — « socle technique » ; **`[Rét]`** final : « choix d'implémentation non requis par la théorie », usage réel « reste à vérifier » | Cœur du pivot NIPADa (`S1:2025-09-07.md:140-161` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:134`) |
| **Gödel — numérotation / incomplétude** | Kurt Gödel, 1931 | 22 avr. 2026 (annoncé) | Fonder l'encodage premier ; l'incomplétude devient « une feature, pas un bug » | `[Ac]` **CONSTITUTIF** (contrainte d'épistémologie, non de contenu) — « toute revendication de complétude absolue est interdite » | Argument épistémique du noyau (`S1:2025-09-07.md:163-166` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:72-74`) |
| **Spencer-Brown — *Laws of Form*** | G. Spencer-Brown, 1969 ; maxime de Bateson citée | 22 avr. 2026 (annoncé) | Fonder le triangle irréductible ÊTRE ←→ DIFFÉRENCE ←→ RAPPORT | `[Ac]` — « théorie la plus structurante » du pivot | Nœud fondationnel de V14 (`S1:2025-09-07.md:168-182` ; `S2::176`) |
| **Łukasiewicz — logique trivaluée** | Jan Łukasiewicz, 1920 | 22 avr. 2026 (annoncé) ; PDF au cache dès nov. 2025 | Autoriser des degrés d'appartenance (vrai/faux/indéterminé) | `[Ac]` **CONSTITUTIF** en sept. 2026 — « échelle exacte à trois valeurs » du moteur ; `[Rét]` pour l'usage flou de 2025 | Moteur tri-état du noyau (`S1:2025-09-07.md:198-201` ; `S15:CTX:86-94`) |
| **Zadeh — logique floue** | Lotfi Zadeh, 1965 | `zadeh_1965_fuzzy_sets.pdf` au cache dès nov. 2025 ; rôle théorique annoncé avr. 2026 | Faire des signatures des vecteurs réels normalisés ; plus tard degré de qualification [0,1] | `[Ac]` moteur moléculaire en mai 2026 ; **`[Rét]`** en sept. 2026 : « NIPADA seulement — ne franchit jamais le pont », « ne prouve jamais » | Fondement des signatures puis du flou descriptif (`S1:JOURNAL_AUTO_2025-11-12_hauru.md:7424` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:93`) |
| **Information / complexité / MDL** | Shannon 1948 ; Kolmogorov 1965 ; Rissanen 1978 | nov.-déc. 2025 : cache de références, architecture de compression | Fonder le chunking sémantique et la garantie bit-perfect | `[Ca]` — « références conservées, pas encore théorisées » | Devient critère de vérité en avril 2026 (`S1:JOURNAL_AUTO_2025-11-12_hauru.md:7419-7421`) |
| **Compression ↔ modélisation linguistique** | Delétang et al., 2024 | nov. 2025, cache | Légitimer l'assimilation compression/sémantique | `[Ca]` — « référence conservée, non exploitée » | — (`S1:idem`) |
| **Embeddings / attention** | Mikolov et al. 2013 ; Vaswani et al. 2017 | nov. 2025, cache | Situer la géométrie dhātu face à la sémantique vectorielle | `[Ca]` en 2025 ; `[Ac]` (distributionnel actif) en 2026 ; **attention `[Rét]`** en analogie | Convoqué en `S2::1626-1642`, `S8:01:978` |
| **LLM few-shot** | Brown et al., 2020 (GPT-3) | nov. 2025, cache | Situer le projet face aux LLM | `[Ca]` — référence conservée | « Analyse modèles locaux » (`S1:2025-09-07.md:121`) |
| **Corpus non savants** (baby sign, préscolaire, trinaire) | corpus documentaires au cache | nov. 2025 : `ANALYSE_BABY_SIGN_9_DHATU.md`, `RAPPORT_INTEGRATION_TRINAIRE_PRESCOLAIRE_v0.0.1.md` | Chercher des universaux hors corpus savants | `[Ca]` — corpus d'analyse présent, jamais exploité | Préfigure le trinaire de juin 2026 (`S1:JOURNAL_AUTO_2025-11-12_hauru.md:57946-57948`) |
| **Dhātu v0.1 (livraison technique)** | interne (#75, 4 sept. 2025) | 4 sept. 2025 | Première livraison du système dhātu | `[Ac]` livré | Devenir : cycles multilingues (`S12:J/2025-09-04-…:18`) |
| **OntoWave** | interne | 4-5 sept. 2025 | Écosystème de visualisation sémantique | `[Ac]` livré | Refait surface en mai 2026 (`S12:J/2025-09-04-…:18`) |
| **Playwright (validation E2E)** | Microsoft | 4 sept. 2025 | Valider l'interface OntoWave | `[Ac]` | — (`S12:J/2025-09-04-…`) |
| **Copilotage CI (workflows, sous-modules)** | interne | 2 sept. 2025 (PR #52) | Automatiser le dépôt | `[Ac]` puis `[Ab]` partiel (28 workflows désactivés) | « plan fantôme d'automatisation jamais implémenté » (`S12:J/2026-02-19-hauru-experiment-registry.md:188-189`) |
| **Journalisation automatique des commits** | interne (`JOURNAL_AUTO_*`) | 11 nov. 2025 | Traçabilité par commit | `[Ac]` — 4+10+24+5+18 = 61 commits journalisés | Abandonnée ensuite (traçabilité par § puis par « rounds ») (`S1:JOURNAL_AUTO_2025-11-11_hauru.md:3`) |
| **Contrôle de version Git comme autorité de datation** | Git | 2 sept. 2025 → | Dater les sessions | `[Ac]` — méthode d'arbitrage du projet | Règle « git = autorité de datation » (`S12:J/2025-09-02-…`) |
| **Sous-modules Git** | Git | 2 sept. 2025 | Séparer hub / research / modules | `[Ac]` puis `[Né]` : trois valeurs contradictoires (12/14, 12 actifs, 3→12→14) | Statut jamais clos (`S1:JOURNAL_AUTO_2025-11-12_hauru.md:104293`) |
| **Signature de texte = projection 9D** | interne | 19 sept. 2025 | Représentation vectorielle mesurable | `[Ac]` (hérité) | Devient projection 14D (V14) (`S1:…20250919.md:5-27`) |
| **Étiquetage « performance validée »** | interne | 19 sept. 2025 | Annoncer les métriques de succès | **`[Fa]`** : « Validation performance 69k texts/sec » est listée comme étape à venir dans le même fichier | Le chiffre est « projection, cible et acquis selon les lignes » (`S1:…20250919.md:91,99-104`) |
| **« 45M+ geometric tests »** | interne | nov. 2025 | Quantifier l'effort de mesure | **`[In]`** : aucun corpus de 45M de relations décrit ; ne recoupe pas « ~556k relations/sec » | — (`S1:§9.5`) |
| **Migration FEEL → Panksepp** | interne + Panksepp | 28 sept. 2025 | Remplacer l'atome unique FEEL | `[Ac]` mais **`[In]`** sur la datation (28 sept. selon son rapport, déc. selon la rétrospective) | Contradiction jamais levée (`S1:§9.7`) |

**Théories explicitement absentes de ce périmètre** (recherche plein texte sur les 14 fichiers,
résultat nul) : Peirce, Bergson, Whitehead, Rovelli, Grassmann, Cayley-Dickson, Yoneda, von Foerster,
Kant, Hegel, « théorie des catégories ». Aucune entrée correspondante n'est enregistrée en B.1 ; leur
arrivée est postérieure à décembre 2025 (`S1:§2`, note finale).

---

## B.2 — Tournant lexicographique (février – avril 2026)

**Périmètre** : `S12` (16 févr. – 19 févr. 2026), `S13` (20 févr. – 13 avr. 2026), et les entrées
lexicographiques de `S10`/`S11` qui prolongent la lignée. Structure en trois strates : (a) **cadres
empruntés** à la linguistique ; (b) **mécanismes internes nommés** ; (c) **énoncés propres** au projet.
Les cadres de (a) n'existent, dans tout le périmètre de `S13`, que comme **lignes de tableau de
documentation (03-02) et modules de code** — « aucune publication, aucune bibliographie, aucun
développement discursif » (`S13:rdet:36-41`).

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **Dolt — « Git-for-data »** | Dolt / DoltHub | 16 févr. 2026 | Versionner l'ontologie et les analyses comme du code (branches, fork, topologie cascade) | `[Ac]` **puis `[Rét]`** : « le code EST la source de vérité » ; la base = « cache reconstructible » (3 commandes) | Remplacée comme source de vérité (`S12:J/2026-02-16-…:18-21` ; `ch2:239`) |
| **Protocole MySQL (wire)** | MySQL / Dolt `sql-server` | 19 févr. 2026 | Supprimer 22 250 fork/exec | `[Ac]` (avec fallback subprocess pour CI/Colab) | Optimisation d'ingénierie (`S12:J/2026-02-19-hauru-doltdb-optimization.md:28-52`) |
| **Ontologie à 4 catégories ENT / PROC / QUAL / ABS** | Convergence **DOLCE / BFO / SUMO** | 18 févr. 2026, `ontological_categories` (layer 1) | Classer tout atome et tout concept | `[Ac]` — 4/4 couvertes en v2.6 (ENT=5, PROC=9+8, QUAL=5, ABS=7) | — (`S12:S/README.md:219-227`) |
| **ABS = « Abstraction »** | DOLCE *Abstract* ; BFO *Generically Dependent Continuant* ; SUMO *Abstract* ; sanskrit **sāmānya** | 18 févr. 2026, 7 atomes de la layer 4 | Doter le système de primitives formelles | `[Ac]` — 7/7 opérationnels | — (`S12:S/import_panlang_v2.py:87-96`) |
| **Jackendoff — primitifs conceptuels** | Ray Jackendoff, 1990, 2007 | 19 févr. 2026 (v2.7), `ATOM_JACKENDOFF` | Relier les atomes à une sémantique conceptuelle reconnue | `[Ac]` : **11/35 mappés seulement**, 24 sans équivalent — « limite intrinsèque de sa théorie » | Référence de spécification de V16 (`S12:J/2026-02-19-hauru-v27-wsd-structural-ops.md:24-37`) |
| **Pustejovsky — qualia** | James Pustejovsky | 19 févr. 2026, `ATOM_PUSTEJOVSKY` | Distinguer chose/chose-matière dans ENT (FORMAL vs CONSTITUTIVE) | `[Ac]` ; **`[Rét]`** en mai 2026 : `pustejovsky_1995` retiré du BEST35 (§333) | Spécification de V16 (`S12:J/2026-02-19-hauru-experiment-registry.md:386` ; `S7:05-21:21`) |
| **Théorie des catégories + logique (COMP, ID, NEG, QUANT, MOD)** | — | 19 févr. 2026, `structural_operations` | Opérer sur les concepts, pas seulement les étiqueter | `[Ac]` partiel : NEG/QUANT/MOD détectés ; **COMP et ID restent non détectés** | « nécessitent analyse syntaxique plus profonde » (`S12:S/README.md:229-238`) |
| **BFO / DOLCE — endurant vs perdurant** | BFO ; DOLCE | 19 févr. 2026 | Cadrer la frontière ENT↔PROC | `[Ac]` | Choix d'atomes (`S12:J/2026-02-19-hauru-experiment-registry.md:386`) |
| **Core knowledge** | Elizabeth Spelke (& Kinzler) | 19 févr. 2026 | Justifier empiriquement (psychologie du développement) les primitives ENT | `[Ac]` | CHOSE, AGENT, LIEU, MATIÈRE (`S12:J/2026-02-19-hauru-experiment-registry.md:387`) |
| **Aspect de Vendler** | Zeno Vendler, 1957 | 19 févr. 2026, colonne de `semantic_predicates` | Typer l'aspect des atomes PROC (activity/state/achievement/accomplishment) | `[Ac]` (héritage du schéma) | Spécification de V16 (`S12:S/README.md:243` ; `S16:PROPOSITION_EVOLUTION_V16.md:126-127`) |
| **Classes de Levin** | Beth Levin | 19 févr. 2026, paramètre `levin` | Typologie verbale | `[Né]` — « résiduel (champ `None` fréquent) » | Origine du vocabulaire de test en 2026 (`S12:S/import_panlang_v2.py:874`) |
| **Sémantique de Greimas** | A. J. Greimas | Inventaire PanLang (61 primitifs NSM + 51 molécules + 35 composés) | Structurer un lexique sémantique hors du concept store | `[Ca]` — « non référencé dans le registre avant l'audit » | — (`S12:J/2026-02-19-hauru-experiment-registry.md:180-181`) |
| **WSD — désambiguïsation lexicale** | — | 19 févr. 2026, `align_words_to_atoms(syntax_results=)` + `_rank_candidates()` | Remplacer le *first-match* (l'ordre du dictionnaire décidait) par un classement contextuel | `[Ac]` — effet mesuré **3,6 % des mots** ; POS→catégorie VERB→PROC, NOUN→ENT/ABS, ADJ→QUAL | Remplacé par le pipeline WordNet/spaCy (`S12:J/2026-02-19-hauru-v27-wsd-structural-ops.md:39-51`) |
| **POS tagging** | spaCy (nommé comme suspect de ralentissement) | 19 févr. 2026 | Contraindre la catégorie d'un atome | `[Ac]` puis **`[Rét]`** au rang de bootstrap (juill. 2026) | « le long-term goal est que NIPADA fasse cette analyse avec son propre graphe » (`S12:J/2026-02-19-hauru-v40-v41-…:131-132` ; `S11:2026-07-14.md:815`) |
| **Tokenisation** | — | 19 févr. 2026 | Alimenter l'alignement mots→atomes | `[In]` — « limité » : CJK/cyrillique non traités dans le périmètre | Tokenizer CJK greedy (v4.3, hors périmètre) (`S12:J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:123-124`) |
| **Word embeddings (plongements neuronaux)** | — | **Absent** du périmètre févr. 2026 | — | `[Ab]` **à cette date** : la similarité est calculée sur des vecteurs de proportions d'atomes (cosine, Jaccard, Spearman) | Revient par MiniLM (avr.) puis LaBSE (juill.) (`S12:J/2026-02-19-hauru-v42-…:41-47`) |
| **Métriques d'universalité** (Jaccard, cosine, Spearman, operator similarity, score pondéré) | — | 19 févr. 2026, `semantic_serializer.py` | Traduire « universel » en nombre unique interprétable | `[Ac]` — pondération 0,40/0,25/0,20/0,10/0,05 | — (`S12:J/2026-02-19-hauru-v42-semantic-serializer.md:41-47`) |
| **Moteur 7 couches** (syntax, alignment, morphology, register, discourse, prosody, cultural referents) | — | 18 févr. 2026, `seven_layers_engine.py` (2 296 l.) | Analyse au niveau paragraphe du corpus multilingue | `[Ac]` — 100 % de couverture (87→0 orphelins), 445 paragraphes × 7 couches | Le nom sera **réutilisé pour un objet différent** en juin 2026 (`S12:J/2026-02-18-reconstitue-seven-layers-100pct.md:22-24`) |
| **7 dimensions irréductibles** (ENTITÉ, PROCESSUS, QUALITÉ, RELATION, STRUCTURE, SITUATION, MODALITÉ) | Revue de littérature §11.3 | 18 févr. 2026, `ATOM_DIMENSIONS` | Base de `compute_primary_category()` par dominance | `[Ac]` — remplace le `return "PROC"` codé en dur | — (`S12:S/import_panlang_v2.py:126-129`) |
| **EBML Variable Integer** | Spécification Matroska/WebM | 13 nov. 2025 (livré v0.2.0) | Chunker les fichiers vidéo et extraire les keyframes | `[Ac]` **puis `[Ab]` de fait** : « invisible dans le registre d'expérimentations » jusqu'en février 2026 | Hors programme (`S12:J/2025-11-13-…:21-22`) |
| **Fingerprinting audio « type Shazam » (constellation map)** | inspiré de Shazam | 13 nov. 2025 | Reconnaître un contenu audio sans stocker l'original | `[Ac]` technique (482 l.) mais **`[Ab]`** : absent de tout registre | Hors programme (`S12:J/2025-11-13-…:33-36`) |
| **Format-semantic universality (E1)** | interne | 19 févr. 2026, expérience E1 « HYPOTHESIS SUPPORTED » à 99,95 % | Prouver que les atomes suffisent à décrire un format | **`[Rét]`** : 3 limites documentées (temps de lecture au lieu de décomposition, ratio structurel au lieu de reconstruction, corpus auto-généré de 5,6 Ko) | Conjecture non étayée (`S12:J/2026-02-19-hauru-experiment-registry.md:61-72` ; `ch1:218`) |
| **E2 — reconstruction (BLEU/BERTScore)** | interne | 19 févr. 2026, protocole en 4 phases | Prouver la préservation du **sens** | `[Ca]` — « spécifiée, non exécutée » ; « la reconstruction bit-perfect (SHA256) n'est pas réaliste pour du texte naturel » | Reprise en fidélité E2 (20 févr.) (`S12:J/2026-02-19-hauru-v42-…:73-85`) |
| **Rete / Datalog** (chaînage avant/arrière, contraintes, détection de contradictions) | — | 19 févr. 2026, axe NA-003 n°1 | Passer du mapping déterministe à l'inférence | `[Ca]` — « proposé » | Prépare Prolog/Horn de sept. 2026 (`S12:J/2026-02-19-hauru-experiment-registry.md:207-209`) |
| **Réseaux bayésiens** (DAG causal, P(atome\|contexte)) | — | 19 févr. 2026, axe NA-003 n°2 | Remplacer l'heuristique de polysémie | `[Ca]` — « proposé » | — (`S12:J/2026-02-19-hauru-experiment-registry.md:210-212`) |
| **LDA / ETM, CRF, modèles de mélange** | — | 19 févr. 2026, axe NA-003 n°3 | Thèmes émergents, dépendances contextuelles, confiance | `[Ca]` — « proposé » | — (`S12:J/2026-02-19-hauru-experiment-registry.md:213-215`) |
| **LLVM / IR SSA / JIT / Cranelift** | LLVM Foundation | 19 févr. 2026, étude d'opportunité PaniniFS | Accélérer le runtime | **`[Re]`** — « mismatch fondamental » : transformation de données vs compilation | Remplacé par WASM (`S12:J/2026-02-19-hauru-experiment-registry.md:99-120`) |
| **WASM / Wasmtime / Extism** | — | 19 févr. 2026, stratégie de convergence 3 cibles | Un seul code Rust : serveur, navigateur, docs | `[Ac]` — remplace LLVM comme axe d'extension | — (`S12:J/2026-02-19-hauru-experiment-registry.md:113-137`) |
| **`winnow`/`nom`, `binrw`/`deku`, `aho-corasick`, Cargo LTO+PGO, Tree-sitter** | écosystème Rust | 19 févr. 2026 | Parsing binaire, multi-pattern, optimisation | Recommandées ; Tree-sitter `[In]` 🟡, Cranelift `[Re]` ❌ | — (`S12:J/2026-02-19-hauru-experiment-registry.md:112-119`) |
| **Théorème de Noether ; Curry-Howard-Lambek** | Emmy Noether ; Curry, Howard, Lambek | 18 févr. 2026, RFC mathématiques/physique | Validation théorique des décompositions d'atomes pour ENSEMBLE/FONCTION/PREUVE/GROUPE et ÉNERGIE/FORCE/CHAMP | `[Ca]` — « convoqués dans une RFC, non implémentés » | Curry-Howard `[Ac]` en sept. 2026 ; Noether jamais reprise (`S12:J/2026-02-18-hauru-session-atoms-abs.md:70-74`) |
| **Magic numbers** (`%PDF-`, `PK\x03\x04`) + fallback extension | — | 19 févr. 2026, `detect_format()` | Détecter le format d'entrée avant extraction | `[Ac]` sur 6 formats | — (`S12:J/2026-02-19-hauru-v40-v41-…:39-40`) |
| **`langdetect` + fallback trigrammes** | — | 19 févr. 2026, `detect_language()` | Détection de langue par document | `[Né]`/`[In]` — « actif mais imprécis » (NL→`de`, PT→`de`/`en`) | Corrigé plus tard (catalogue `lang`, n-grammes multiscripts) (`S12:J/2026-02-19-hauru-gutenberg-corpus-ingestion.md:35-41`) |
| **HDF5 / Parquet / zstd** | — | **Absent** du périmètre | — | `[Ca]` jamais convoqués ; formats réellement employés : JSON, SQL/Dolt, CSV, CBOR (option) | — (`S12:J/2026-02-19-hauru-v42-…:26-31`) |
| **34 atomes universels** | interne (hérité v2.x, `[HP]`) | explicité 2 mars 2026 | Unité sémantique minimale ; vecteur de distribution par unité structurelle | `[Ac]` central : « 34 atomes × 14 langues = 100 % » ; **`[In]`** : contredit localement par « 36 atomes » (zh:79) et « 37 atomes » (zh:147) | Fluctuation jamais réconciliée (`S13:v44:88`) |
| **7 opérateurs dhātu** — COMM, ITER, TRANS, DECIDE, LOCATE, GROUP, SEQ | interne / Pāṇini | 2 mars 2026 | Grammaire informationnelle mappée sur les 34 atomes | `[Ac]` (documentation) ; promu en page d'accueil | — (`S13:rdet:39` ; `home:45`) |
| **Pāṇini — Aṣṭādhyāyī (sūtra génératif vs koṣa lexical)** | Pāṇini, ~IVe s. av. J.-C. | 20 févr., 22 févr., 2 mars 2026 | (i) justification de l'ajout hi/sa ; (ii) **sūtra génératif** opposé au **koṣa lexical** | `[Ac]` **comme principe méthodologique** : 160 règles remplacent ~200 entrées manuelles ; **`[Rét]`** doctrinal en sept. 2026 (« exploitation la plus structurante ») | Nom, primitives, opérateurs du noyau (`S13:v44:12-16` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:48`) |
| **Dhātu (racines verbales, 10 gaṇa)** | grammaire sanscrite | 20 févr. 2026 | Base du système verbal ; keywords (`गम् gam`, `दृश् dRsh`, `भू bhuu`) | `[Ac]` | — (`S13:v44:49-54`) |
| **Règles diachroniques** (94 mappings + 23 regex + 43 cognates) | interne `diachronic_rules.py` | 22 févr. 2026 (stratégie 10), enrichi 23 févr. | Moderniser une forme selon l'**époque détectée** ; `cognate_bridge()` | `[Ac]` **mais à gain faible** (+0,1 à +0,7 pp) ; 45-54 % des non-couverts sont des **noms propres** | — (`S13:diachro:26-32`) |
| **Détection d'époque** (`detect_epoch` / `_DOC_EPOCH`) | `text_normalizer.py` | 22 févr. 2026 | Choisir le jeu de règles applicable | `[Ac]` (version *lightweight*) : marqueurs de-1901 0,89 ; fr-1694 1,00 ; en-early_modern 0,53 | — (`S13:norm:65`) |
| **Lois d'évolution phonologique** | phonétique historique | 22-23 févr. 2026 | Dériver les formes modernes | `[Ac]` **partiel** : `-аго→-ого`, `ѣ→е`, `і→и`, `ѳ→ф` (ru) ; `^nC→inC` (it) ; **non couvert** : f-→h- espagnol, -oit/-oient FR | `S13:v4816:25-28` |
| **Orthographe pré-réforme russe 1918** (`ъ`,`ѣ`,`і`,`ѳ`) | histoire de l'orthographe | 23 févr. 2026 | Normaliser avant stemming | `[Ac]` — +28,2 pp sur le fichier cible ; méthode explicitement « analogue à OpenCC » | **Gain le plus fort de la campagne** (`ch2:252` ; `S13:v4816:11-13,24`) |
| **Orthographe néerlandaise pré-1947** (`zoo`, `groote`, `schoone`) | histoire de l'orthographe | 23 févr. 2026 | Même rôle | `[Ac]` (`OLD_DUTCH_SPELLING`, 48 paires) | — (`S13:v4816:64-70`) |
| **OpenCC (`t2s`)** | projet OpenCC (opencc-python-reimplemented 0.1.7) | 22 févr. 2026 (zh puis ja) | Normaliser 繁體字 zh **et** 旧字体 ja vers les mêmes formes | `[Ac]` **mais requalifié « pansement efficace »** : « l'ambiguïté 著→著 n'est pas traitée ; solution propre = segmenteur contextuel » | — (`ch2:246` ; `S13:zh:50,159`) |
| **Furigana `《》`** | typographie japonaise | 22 févr. 2026 | Retirer les lectures phonétiques parasitant la tokenisation | `[Ac]` : 20 113 annotations ; 80 % des non-couverts étaient des hiragana isolés | — (`S13:jarnl:18,27`) |
| **Typologie : isolante vs morphémique** | linguistique typologique | 22 févr. 2026 | Justifier deux traitements opposés : « chaque caractère EST un morphème » (zh classique) vs « un hiragana seul n'est PAS un morphème » (ja) | `[Ac]` comme principe de conception | — (`ch2:247` ; `S13:jarnl:22`) |
| **Familles et typologie des langues** | linguistique comparée | transversal, explicité 2 mars 2026 | Lire les proximités : ja-zh 0,9417 ; en-fr 0,9296 ; **nl-sa 0,9416 « Surprise ! »** ; pt-zh 0,9401 « Inattendu » | `[Ac]` **comme lecture, non formalisé** ; seule règle implémentée : filtre de famille (Romance→Romance 0,40, Germanic→Germanic 0,65) | `ch2:248` ; `S13:v45:100-109` |
| **Morphologie flexionnelle** | grammaire descriptive | 20 févr. 2026 (stratégies 5, 7) | `MORPHO_SUFFIXES` (~250 suffixes, 8 langues), `_MIN_STEM_LEN` = 2 pour FI/EO/SA vs 3 ailleurs | `[Ac]` ; refonte en regex souhaitée en v4.9 | `ch2:249` ; `S13:v48:70-77` |
| **Morphologie dérivationnelle / composition** | grammaire descriptive | 20-23 févr. 2026 | Décomposer `rabbit-hole`, `kunststücke`, `erzbischof` | `[Ac]` (split binaire DE ≥6 chars) ; **échec résiduel** : « beaucoup de composés sanskrits non-segmentés » | `S13:v48:44` ; `v483:90` |
| **Lemmatisation voikko** | `libvoikko` 4.3.3 + `malaga-suomi 2.5` | 21 févr. 2026 (stratégie 9) | Résoudre les milliers de formes agglutinées finnoises | `[Ac]` **décisif** (+12,3 pp) ; **plafond révisé trois fois** (~75 % → 78,1 % → 85 %+ → 90,6 %) ; boucle constatée : « voikko lemmatise mais les lemmes manquent dans l'index » | `ch2:250` ; `S13:v481a:20-29` |
| **Stemming Snowball** | projet Snowball (PyStemmer 3.0.0) | 21 févr. 2026 (stratégie 8) ; ru/nl 22 févr. | Ramener les formes fléchies à une racine | `[Ac]` pour 9 langues ; **échoue sur les irréguliers** (`said`≠`say`, `befand`≠`finden`, nl `kwamen`→`kwaam`≠`kom`) → injection **directe** des irréguliers | `ch2:250` ; `S13:v481a:111` |
| **Baseforms** | interne (diagnostic v4.8.4) | 21 févr. 2026 | « Le stemmer Snowball produit les bonnes racines mais ne trouvait aucune correspondance dans l'index pré-stemmé » (12/13 mots fréquents EN échouaient) | `[Ac]` | `S13:v484:19-25` |
| **Zipf / couverture lexicale** | George Kingsley Zipf | 20 févr. 2026 (hapax), 22 févr. (zh) | Économie de l'expansion : 80 % ⇐ **top 2 191** mots ; 100 % ⇐ **23 453** ; 67 % des non-couverts uniques sont des hapax | `[Ca]` **comme loi structurante, non formalisée** (aucun exposant α estimé) ; « Le Zipf est notre ami » | Invoquée de nouveau en août 2026 comme spectre de transmission (`ch2:245` ; `S13:v48:54-55`) |
| **Seuil 90 % (et 92 %)** | interne | 21 févr. puis 2 mars 2026 | Critère de succès | **`[Fa]`** : « ATTEINT 7/7 le 02-21 » puis **invalidé** par le changement d'échelle du 02-22 (50,5 %) — franchissement **artefactuel** (corpus de 11 fichiers choisis) ; objectif 92 % dormant | `S13:v481a:8` ; `§9 T-1` |
| **« L'atome sémantique est indépendant de l'écriture »** | interne — **seule théorisation explicite** du périmètre | 22 févr. 2026 | Expliquer que les kanji ja bénéficient des keywords zh | `[Ac]` — appuyé par cosinus ja-zh 0,9417 et gain OpenCC +9,2 pp | « un principe fondamental de PaniniFS » (`S13:jarnl:85-86`) |
| **Modèle de perte d'information** (`InformationLayer`, 15 dim.) | interne (insight de l'auteur) | 20 févr. 2026 | Mesurer la dégradation par conversion, « viser le bit perfect » | `[Ac]` : `FORMAT_RICHNESS`, `loss_vs()` ; EPUB 8,3 % vs TXT 66,7 % | Devient `fidelity_metrics` en DB (`ch2:253` ; `S13:v473:24`) |
| **Fidélité de reconstruction E2** (`∀f, reconstruct(decompose(f)) ≈ f`) | interne | 20 févr. 2026 | Mesurer ce qui est préservé | `[Ac]` — 7 niveaux, score composite | `S13:v46:15` |
| **ISO 639 / Unicode / BCP 47 / CLDR** | normalisation | 21 févr. 2026 | Conformité normative | `[Ac]` — 10 écarts relevés, dont un risque NFC critique ; ISO 639-3 **100 % conforme**, 1 538 modifications | `ch2:255` ; `S8:02:116` |
| **MiniLM-L12-v2 (plongements multilingues)** | Reimers & Gurevych | avr. 2026 | Représentation sémantique multilingue | `[Ac]` **puis `[Rét]`/`[Fa]`** : « retenu mais falsifié comme instrument » (cluster dense) ; rétrogradé au fallback | Remplacé par LaBSE (`S2:2026-04-23.md:356`) |
| **Vector Space Semantics / Distributional Hypothesis** | Firth, Harris | 21 mai 2026 (§282) | Relations théoriques inter-NC | `[Ac]` | Ajouté comme propositions encyclopédiques (`S7:05-21:779`) |
| **Frame Semantics / Case Grammar / FrameNet** | Charles Fillmore | 21 mai 2026 (§283) ; biographies §486 | Tradition de référence ; contextualiser le sens en cadres | `[Ca]` — **« mentionné seulement »** (FILLMORE_CHARLES 201 chars) ; **absent** de `research/philosophy-theory/` | Candidat d'enrichissement futur (`S7:05-21:787` ; `S16:§2.5`) |
| **WordNet + WSD (Lesk)** | George Miller (Princeton) ; algorithme Lesk via `pywsd` | 4 juin 2026 (§513), couche 2 du pipeline Oignon | Désambiguïser le sens en contexte, fournir des synsets | **`[Ac]`** en juin, **`[Rét]`** en juillet | **COMPLET et validé** en juin (test « bank » → `oewn-08437235-n`) ; **rétrogradé au rang de bootstrap** en juill. ; **injection 53K = échec** ; 135 976 mots mappés | `S8:04:181-197` ; `S10:07-01:145` ; `S9:2026-06-30.md:1377-1389` |
| **spaCy** (`en_core_web_sm`) | Explosion AI | 4 juin 2026 (couches 1 et 3) | Tokenisation, POS, dépendances, NER | `[Ac]` **puis `[Rét]`** (bootstrap) ; **indisponible en CJK** → `fallback surface` pour `lzh` | Dépendance dure puis absorbée (`S8:04:154` ; `S11:2026-07-14.md:815`) |
| **Arbres de dépendances** | Lucien Tesnière (implicite) | 4 juin 2026 (couche 1) | Produire un JSON structuré par phrase | `[Ac]` annoncé ; en CJK remplacé par `syntax_none_v1` | `S8:04:143` |
| **Actes de parole (speech acts)** | Austin / Searle (**jamais nommés**) | 4 juin 2026 (couche 3) ; 24 avr. (§83, cadre interne) | Classer interrogative / imperative / assertion | `[Ac]` implémenté ; en CJK → `fallback surface` ; **aucun adossement austinien ni searlien** dans tout le dépôt | Fragilité majeure relevée (`S8:04:203` ; `S3:§2 avertissement`) |
| **NER (entités nommées)** | — | 4 juin 2026 (couche 3) | Extraire PERSON/GPE/ORG au niveau document | `[Ac]` partiel : Cherokee 165 puis 144 entités ; `lzh` → aucune | Le module NER **n'apparaît dans aucun artefact** de la campagne févr. (`S8:04:204` ; `S13:§9 T-11`) |
| **Modèle « Oignon » (3 → 4 couches)** | interne (§511) | 4 juin 2026, `NIPADA_SEMANTIC_PIPELINE.md` | Décomposer le sens : surface / littéral / profond | `[Ac]` — devient 4 couches avec le mapping V14 (§515) | Architecture du noyau d'analyse (`S8:04:130`) |
| **Clustering orthographique (`SequenceMatcher`)** | Python difflib | 3 juin 2026 (§487) | Regrouper les formes fléchies | `[Ac]` **reconnu approximatif** : « approximation pour les langues polysynthétiques » ; évolution recommandée vers **Morfessor** | Jamais remplacé (`S8:03:3033`) |
| **Cognats / proto-formes / familles linguistiques** | linguistique historique | 3 juin 2026 (§488) | Tracer l'étymologie cross-langue | `[Ac]` : 56 cognate sets, 4 proto-formes IROQUOIAN, drift moyen 0,6477 | Prolonge la morphologie/phonétique de juillet (`S8:03:3071`) |
| **Grammaire de cas ; réseaux sémantiques ; collocations** | Fillmore ; Quillian ; Firth | 3 juin 2026 (biographies §486) | Appareil descriptif de la sémantique lexicale | `[Ca]` — « mentionnés » (QULLIAN_ROSS 226, FIRTH 221 chars) | — (`S8:03:2739`) |
| **Sémantique conceptuelle / mentalais** | Jackendoff ; Fodor | 1er-3 juin 2026 (§486), molécule TAXONOMIE | Représentation conceptuelle | `[Ca]` — mentionnés | — (`S8:01:723`) |
| **Conceptual Dependency / scripts** | Schank, Abelson | 1er juin 2026, molécule CALCUL_FORMEL | Représentation d'actions et de scénarios | `[Ca]` — mentionné (SCHANK_ROGER 198, ABELSON_ROBERT 189 chars) ; **nœuds `reference_scientific`, non des références du noyau** | `Décoratif` (`S8:01:976` ; `S16:§2.5`) |
| **Encadrements autochtones** : Wakan Tanka, Orenda, Teotl, In xochitl in cuicatl, Ayni, Katun, Five Suns | traditions Lakota/Nahua/Quechua/Maya | juin 2026, catalogue v206x + corpus | Diversification épistémologique (traditions orales vs écrites) | `[Ca]` — **catalogués (210 œuvres / 153 codes ISO) mais 4 seulement ingérés** ; « concepts potentiellement hors V14 eurasiatique » | Point d'interrogation central (`S8:02:1804-1811`) |
| **Wikilinks / DAG acyclique de définitions** | interne (`ontowave_graph.json`) | juin 2026 | Auto-suffisance lexicale : toute définition ne référence que des entrées définies | `[Ac]` — 0 lien brisé (9 914 → 15 865 nœuds) | Contrat de qualité de graphe (`S8:01:41`) |
| **Backlog atomique / patches JSON** | interne, branche `enrichment/backlog` | juin 2026 | Une tâche = un fichier ; jamais d'écriture directe sur le graphe | `[Ac]` opérationnel ; seed 71 → 8 queues → 93 archivés → 11 done | Ordonnanceur de l'enrichissement (`S8:05:828`) |
| **Backlog d'ambiguïtés + ProductOwner virtualisé + BiasGuard** | agile (Scrum) | 30 juin 2026 (§624) | Ambiguïté = citoyenne de 1re classe ; WIP limite, timeboxing | `[Ac]` — 80/80 tests, **non intégré** | Phase 31 (`S9:2026-06-30.md:326-367`) |
| **Règles de nommage / conventions d'agent** | interne (`AGENT_CONVENTION.md`) | 6 mars 2026 (pr89:56) | Discipline d'écriture | `[Ac]` ; **régression constatée** : le journal du 04-13 est en ASCII non accentué et utilise des préfixes `D1…D12` au lieu du schéma `Constat → Décision → Impact` | Rupture de convention signalée (`S13:§9 T-15`) |

---

## B.3 — Le pivot (22 avril 2026)

**Périmètre** : `docs/journal-de-bord/2026-04-22.md` (2 173 l., §1-§70) et `2026-04-23.md` (846 l.,
§71-§78). C'est **la** journée théorique du projet : le §6 opère le « pivot vers la couche 3 » —
« nipada cherche les axiomes de la pensée elle-même » (`2026-04-22.md:166-170`). Les YAMLs trinaires
PanLang sont supprimés (« mauvaise direction », `:144-147`). Traçabilité : **un seul ancrage de
commit** (`01fd010b0..1967dd8f3`, 19 fichiers, 735 insertions) ; `2026-04-23.md` ne contient **aucun
hash** malgré des résultats déclarés committés sur `main`. Les statuts en fin de périmètre sont notés
selon l'échelle locale de la fiche (RETENU / FALSIFIÉ / RÉTROGRADÉ / OUTIL / ANALOGIE / REJETÉ /
EN SUSPENS / DÉCORATIF) ; la traduction en taxonomie de l'ouvrage est le **statut final**, colonne 5.

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **SKI, λ-calcul, RDF, catégories (comme primitives)** | Schönfinkel/Curry ; Church ; W3C ; Eilenberg-Mac Lane | 22 avr., §3 | Candidats « primitives » | **`[Re]`** : « transporte le sens », « trop haut », « triple trop plat », « pas de contenu sémantique » | Catégories reviennent en **outil** (`S2::91-95`) |
| **Numérotation de Gödel** | Gödel 1931 | §3, §14-bis, §54 | Encodage par produits ; délimite couche 3/4 | **`[Ac]`** (analogique) | Critère de finitude ; `CONSTITUTIF` en sept. 2026 (`S2::124`) |
| **Domaine intègre ℤ, factorisation unique** | classique (Euclide) | §17, §69.2 | **Falsifie** la catastrophe sédenionique | **`[Ac]`** — argument central | Invariant `mask_product` (`S2::496`) |
| **Algèbre extérieure de Grassmann** | Hermann Grassmann, 1844 | §10, §16, §18, §20, §21 | `e_i∧e_i = 0` ; antisymétrie = −1 (crossing) ; produit nul = frontière ; 3e terme kantien = `e_i∧e_j` | **`[Ac]`** — structure de référence | Devient l'encodage 4 bits ; **reprise** en juin 2026 comme fondation du trinaire (`S2::321` ; `S9:2026-06-28.md:404`) |
| **Algèbres de Clifford Cl(n,0)** | William K. Clifford | §17 | Cayley-Dickson n'est pas la seule généralisation, sans diviseurs de zéro | **`[Ac]`** (argument), non opérationnalisé | — (`S2::500`) |
| **Cayley-Dickson + Hurwitz** | Cayley, Dickson ; Adolf Hurwitz 1898 | §6 | Borne **algébrique** à 8 ; « catastrophe sémantique » | **`[Fa]`** (`:498`) → **`[Rét]`** en analogie ; plafond ≈ 8 **empirique** | Cité comme référence (`S2::225` ; `S3:25:1060`) |
| **Périodicité de Bott** | Raoul Bott | §6 | « après 7 dimensions, on compose » | **`[Ab]`** — analogie qui « disparaît après §6 » | Voir B.9 (`S2::239`) |
| **Plan de Fano, octonions** | Gino Fano | §6 | 1 Ur-primitif + 6 = 7 dimensions | **`[Ab]`** — analogie : « force-t-on une correspondance ? » | Éclipsé par Grassmann ; voir B.9 (`S2::245`) |
| **Théorème de Peirce** | Charles S. Peirce, 1867-1914 | §15, §69.1, §69.4 | 3 = minimum ; deux modes de Secondéité ⇒ 4 atomes | **`[Ac]`** — décisif | Colonne `peirce` ; **CONSTRAINTE D'ADÉQUATION** en sept. 2026 (`S2::399` ; `S16:PROPOSITION…V15…:33`) |
| **Ramsey R(3,3)=6, R(4,4)=18** | Frank Ramsey, 1930 | §47, §69.1 | Primitives « **découvertes** », non inventées | **`[Ac]` mais surexploité** : transformé en « théorème d'existence » sans justification du saut coloriage→sémantique | `[In]` final, « sous-documenté » (`S2::1340` ; `S16:§9.9`) |
| **Löwenheim-Skolem** | Löwenheim 1915, Skolem 1920 | §33 | Modèles non standard ⇒ ancrage empirique | **`[Ac]`** (partiel) | Stratégie corpus ; voir B.9 (`S2::1031`) |
| **Indéfinissabilité de Tarski** | Alfred Tarski, 1933 | §33 | **Stratification** Ω ≻ ℂ* ≻ ℤ* ≻ {2,3,5,7} ; statut du 0 | **`[Ac]`** — décision résolutive | §69.7 méta-catalogue (`S2::1037`) |
| **Lemme de Yoneda** | Nobuo Yoneda | §12, §58 | Produit de primes = **adresse relationnelle** | **`[Ac]`** | Métrique d'intersubjectivité (`S2::353`) |
| **Topos, classifieur Ω** | Lawvere & Tierney, ~1969 | §29, §33 | Fonde iℤ* (Ω non booléen) ; Époché = changement de sous-topos | **`[Ac]`** | Collision de notation Ω (`S2::937`) |
| **HoTT (Homotopy Type Theory)** | Vladimir Voevodsky, 2006 | §29, §30 | Synonymie = équivalence homotopique | **`[Ac]`** (programme) ; « HoTT complexe » **non construite** ; en sept. 2026, seulement « candidat comparé C, trop lourd » | Question ouverte (`S2::952` ; `S16:APPROCHE_NOYAU_REVERIFIEE_v1.0.md:20-23`) |
| **Curry-Howard ; Löb/GL ; Girard (logique linéaire)** | Curry 1934, Howard 1969 ; Löb 1955 ; Girard 1987 | §30, §36, §48 | Encodage = proposition + preuve + programme ; modèles de GL = arbres nipada ; transformations = ressources | Curry-Howard **`[Ac]`** (outil) ; **Löb `[Ab]`** ; **Girard non implémenté `[Ab]`** | Curry-Howard `CONSTITUTIF` en sept. 2026 (`S2::958`, `:1106`, `:1354`) |
| **Kolmogorov-Chaitin, Bennett, Solomonoff** | 1963-1966 | §44, §52 | Profondeur ≈ K(x) ; « nipada **est** une théorie au sens de Solomonoff » | **`[Ac]`** — critère de vérité | Resurgit en juin 2026 (« sauve la fondation leibnizienne ») (`S2::1294`) |
| **Catastrophes de Thom** | René Thom, 1972 | §45 | Transitions qualitatives ; « 7 modes de crossing » | **`[Ab]`** — analogie jamais formalisée | Voir B.9 (`S2::1300`) |
| **Shannon, Boltzmann, Zipf, Jaynes** | 1896-1957 | §2, §17, §44, §51 | Huffman sémantique ; profondeur = log₂ N ; rendement décroissant après 8 ; max. d'entropie = « fondement informationnel de la stratégie de Marx » | **`[Ac]`** — critères | Shannon `[Ré]` partiel en août 2026 (métriques écartées) (`S2::1280`) |
| **Wheeler, Bell, Landauer** | 1964-1989 | §28, §68 | Mesure = distinction ; « iℤ* n'est pas métaphore » ; coût kT ln 2 | **`[Ac]`** à l'entrée, **`[Ab]`** ensuite (une seule occurrence, jamais réutilisée) | Voir B.9 (`S2::907-929`) |
| **Analyse factorielle interculturelle** | Charles Osgood, 1957 | §17 | 3 dimensions, **20 cultures**, ~70 % variance | **`[Ac]`** (borne empirique) | — (`S2::510`) |
| **Miller 7 ± 2** | George Miller, 1956 | §17, §43, §45 | Explique le plafond ≈ 8 | **`[Ac]`** ; journal écrit « **Milner** » (coquille jamais corrigée) ; revient par WordNet (Miller ≠ Miller) | `S2::511` |
| **ANS, Weber-Fechner, neurones des premiers** | Dehaene 1997 ; Pica et al. 2004 ; Dehaene et al. 2021 | §43 | Borne la profondeur ; « encodage leibnizien neurobiologiquement ancré » | **`[Ac]`** — preuve annoncée | Contrainte d'adéquation en sept. 2026 (`S2::1264-1272` ; `S16:DOCUMENT_DE_CONTEXTE_v2.0.md:23`) |
| **Subitizing (4 items)** | psychologie cognitive | §43, §50, §69.1 | « les atomes sont au nombre de **4** — exactement le plafond du subitizing » | **`[Ac]`** — argument 3 | — (`S2::1274`) |
| **Prototypes, niveaux de base, gradients** | Eleanor Rosch, 1975/1978 | §27, §70.3 | Niveaux de base = profondeur optimale ; gradients ⇒ ℝ* | **`[Ac]`** (structure) / **`[Ca]`** (gradient, différé) | — (`S2::891-901`) |
| **11 couleurs basiques** | Berlin & Kay, 1969 | §27, §47 | « preuve empirique directe de primitives universelles » | **`[Ac]`** — cité 2× | — (`S2::899`) |
| **Characteristica Universalis** | Leibniz, 1679 | §3 | Primitives = premiers, concepts = produits ; divisibilité O(1) ; GCD = intersection | **`[Ac]`** — socle technique ; liste remplacée §6 | **`[Rét]`** en sept. 2026 (`S2::105` ; `S16:v3.0:134`) |
| **Monadologie** | Leibniz, 1714 | §58 | Monade = Yoneda + von Foerster ; corpus = harmonie préétablie | **`[Ac]`** (analogie forte) | — (`S2::1580`) |
| **Laws of Form : mark, crossing, re-entry** | Spencer-Brown, 1969 | §6, §9, §16, §18 | Ur-primitif = acte ; −1 = crossing ; re-entry **génère i** ; 0 = état non marqué | **`[Ac]`** — **théorie la plus structurante** | Ω, masks 4 bits (`S2::176`) |
| **Différence qui fait une différence ; double contrainte** | Gregory Bateson, 1972 | §6, §14-bis, §62 | `c` est info ssi ∃k : c∧k ≠ k ; auto-référence ⇒ c∧c = 0 ; double contrainte = ℤ*+ℂ* contradictoires | **`[Ac]`** en avril ; **absent** de `research/philosophy-theory/` en sept. 2026 → `[Ca]` final | Justifie la couche ℂ* (`S2::174` ; `S16:§2.8`) |
| **Cybernétie du 2d ordre** | Heinz von Foerster, 1974 | §11, §15, §22 | Entrées **indexées par position d'observation** ; résout la durée bergsonienne | **`[Ac]`** — invariant d'architecture | Champ `domain` ; dimension D7 de l'opérateur ⊗ (`S2::341` ; `S9:2026-06-28.md:808-856`) |
| **RQM, LQG, Wheeler-DeWitt** | Carlo Rovelli | §8, §9, §21 | Dissout ÊTRE (ÊTRE = 15) ; temps non fondamental ; 2 primitives | **`[Rét]`** : réduction à 2 **rejetée** (« arbre trop profond ») ; **absent** de 2026 | Justifie Yoneda / Ubuntu (`S2::290` ; `S16:§2.8`) |
| **Catégories kantiennes** | Kant | §20 | Hypothèse {2,3,5,7} × {+1,−1,i} | **`[Fa]`** ; survit « le 3e = synthèse » = `e_i∧e_j` | Table de convergence (`S2::577`) |
| **Aufhebung, dialectique** | Hegel | §21, §29 | **Colimite** ; Aufhebung(BRUIT, SILENCE) = 30 = ℤ*→ℕ* | **`[Ac]`** (outil) — « ne se réduit pas à l'algèbre extérieure » ; **absent** en sept. 2026 | Lawvere 2004 (adjoint) (`S2::603`) |
| **Inversion matérialiste** | Karl Marx | §21 | « les patterns d'usage dans le corpus génèrent les entrées » ; architecture Panini = dhātu | **`[Ac]`** — fonde la stratégie empirique | §14, §69.10, tests §71+ (`S2::625`) |
| **Intentionnalité, Époché, Zeitbewusstsein** | Edmund Husserl, 1900-1928 | §22, §32, §54 | INTENTION = 70 ; « l'Époché est précisément le geste nipada » ; rétention/protention = ±35 | **`[Ac]`** — source centrale ; **absent** en sept. 2026 | −35 protention au catalogue (`S2::725`) |
| **Durée bergsonienne ; processus whiteheadien** | Bergson 1907 ; Whitehead 1929 | §15, §21, §51 | Durée résiste au rasoir ; MÉMOIRE = 35, ANTICIPATION = −35 ; « catalogue = carte, mouvement = voyage » | **`[Ac]`** en avril ; **absents** en sept. 2026 → `[Ca]` final | 105i MÉMOIRE (`S2::389-397` ; `S16:§2.8`) |
| **Tractatus ; Investigations** | Wittgenstein I ; II, 1953 | §16, §25, §33 | « ¬ » = position d'observation ; ressemblances de famille = « falsification la plus radicale » | I **`[Ac]`** ; II **`[Fa]` partielle** ; **absent** en sept. 2026 | Cité §72 (mètre-étalon) (`S2::467`) |
| **Indétermination de la traduction** | W. V. O. Quine, 1960 | §26 | Attaque l'universalité ; réponse : « méta-schème des schèmes » | **`[Fa]` partielle** | — (`S2::877`) |
| **Sinn / Bedeutung / sens vide** | Gottlob Frege, 1892 | §35, §41 | bin → Sinn = ∏p_i → Bedeutung = dhātu ; ROI-DE-FRANCE = **770** | **`[Ac]`** (grille) en avril ; ** aucune généalogie analytique revendiquée** en sept. 2026 | Item §14 n°4 ; absence signifiante (`S2::1083` ; `S16:§2.8`) |
| **Différance, archi-écriture** | Jacques Derrida, 1967/1968 | §32 | Attaque DIFFÉRENCE(3) synchronique ; différance = 105 ; TRACE = **15i** | **`[Fa]` partielle — résidu encodé** | 15i au catalogue §72 (`S2::1009`) |
| **Niveaux logiques, théorie des types** | Whitehead & Russell | §62 | « la stratification est une **condition de santé mentale** » | **`[Ac]`** ; le Russell logicien est **absent** en sept. 2026 (homonymie avec Charles Taze Russell) | `schema.json` (`S2::1654` ; `S16:§2.8`) |
| **Autopoïèse, énaction, systèmes sociaux** | Maturana & Varela 1980/1991 ; Luhmann 1984 | §31, §56, §77 | Circularité = robustesse ; couplage catalogue ↔ corpus ; §77 = « clôture opérationnelle » | **`[Ac]`** — transformatifs | Verdict CLOS (`S2::988-1003`) |
| **Substance, attributs, conatus, modes** | Spinoza, 1677 | §57 | Étendue ℝⁿ / pensée ℂ* ; l'encodage = le morphisme ; conatus = résistance à la révision | **`[Ac]`** (analogie forte) | — (`S2::1564`) |
| **Être, événement, sujet** | Alain Badiou, 1988 | §46 | ∅ = « exactement Ω » ; un événement = concept exigeant un 5e atome | **`[Ac]`** (convergence Ω) | 9 sources §68 (`S2::1324`) |
| **Philosophie de l'information, LoA** | Luciano Floridi, 2011/2019 | §55 | Couches = levels of abstraction ; « 70 est vrai dans tous les LoA » | **`[Ac]`** | — (`S2::1538`) |
| **Sémiose illimitée, *intentio operis*** | Umberto Eco, 1976/1990 | §65 | nipada = dictionnaire, dhātu = encyclopédie ; isotopies = projections ℤ*/iℤ* | **`[Ac]`** (analogie) | Item §14 n°4 (`S2::1695`) |
| **Individuation, préindividuel, transduction** | Gilbert Simondon, 1958 | §66 | « c'est Ω — encore » (8e source) ; concept bien individué = factorisation stable | **`[Ac]`** | Critère de qualité d'entrée (`S2::1711`) |
| **Imitation, monadologie et sociologie** | Gabriel Tarde, 1890/1895 | §59 | Imitation = propagation d'un encodage ; vitesse = fréquence d'usage | **`[Ac]`** (analogie) | — (`S2::1596`) |
| **Rhizome, CsO, ligne de fuite** | Deleuze & Guattari, 1972/1980 | §60 | Attaque l'arbre ; réponse : couche 1 arbre + couche 2 rhizome ; CsO = Ω | **`[Ac]`** — « attaque absorbée » | Argument langues minoritaires (`S2::1608`) |
| **Structures dissipatives, bifurcation** | Ilya Prigogine, 1979/1984 | §64 | Flux de corpus requis ; ajout d'atome = bifurcation | **`[Ac]`** (analogie) | — (`S2::1681`) |
| **Formes symboliques** | Ernst Cassirer, 1923-1929 | §63 | Mythe 5i / langage 5×7 / science **5×11 si CAUSER=11** | **`[Ac]`** — test conditionnel | — (`S2::1664`) |
| **Umwelt, pluralité des mondes** | Jakob von Uexküll, 1934 | §67, §69.1 | **Test de robustesse** (la tique) ; profondeur = complexité de l'Umwelt ; abeille = 105 | **`[Ac]`** — **protocole jamais exécuté** | Contrainte d'adéquation et appui de V15-τ (`S2::1727` ; `S16:PROPOSITION…V15…:34`) |
| **Non-calculabilité, Orch-OR** | Roger Penrose, 1989/1994 ; Hameroff | §53, §68 | nipada in-completable ; états pré-réduction = superpositions ℂ* | **`[Ac]`** (frontière) | 9e source de Ω (`S2::1503`) |
| **PSM transparent, tunnel de l'ego** | Thomas Metzinger, 2003/2009 | §54 | **MOI = 70i** ; transparence = « l'oubli que c'est i » | **`[Ac]`** | 70i = 1re entrée imaginaire (`S2::1517`) |
| **Sémantique de frame** | Fillmore | §61 | Frames = molécules de niveau 2 | **`[Ac]`** (notion) | — (`S2::1640`) |
| **Logique floue ; logique multivalente** | Zadeh 1965 ; Łukasiewicz | §29, §70.3 | Zadeh : champ `degree` ∈ [0,1] ; Łukasiewicz : 1 cellule (« faisceau flou, [0,1] ») | Zadeh **`[Ca]`** (en suspens) ; Łukasiewicz **`[Ab]`** (décoratif) à cette date | Test corrélation PC1 (`S2::943`, `:2152`) |
| **Vaisheshika, Madhyamaka, Sānkhya** | Kanāda ~200 av. J.-C. ; Nāgārjuna ~150-250 | §23, §28, §69.4 | 7 padārthas (« 2200 ans avant Peirce ») ; śūnyatā ; tétralème = base de Bell ; prakriti = 105 | **`[Ca]`** — analogies | **`[Ac]`** pour la cartographie des 4 Éléments-Mères en août 2026 (`S2::748-772`) |
| **Taoïsme : Tao, Yijing, Yin/Yang** | Laozi ~600 av. J.-C. | §23, §68 | Tao = « le 0 exclu » mais générateur ; 64 = 2⁶ ; Yin/Yang = −1 | **`[Ca]`** — analogie, 1re source de Ω | **`[Ac]`** comme contre-modèle de l'atome ÉVÉNEMENT (`S2::774-786` ; `S16:PREDICTION…:30`) |
| **Ifá ; Ubuntu** | Yoruba ~3000 ans ; Afrique australe | §23 | 256 = 2⁸ (« même plafond que Hurwitz/Miller, 3000 ans plus tôt ») ; ÊTRE = 15 | **`[Ca]`** — analogies | — (`S2::790-792`) |
| **Tzolkin ; *Ma* ; Songlines** | Maya/Aztèque ; Japon ; Australie ~60 000 ans | §23-§24, §33 | 260 = 13×20 ; **correction** : 0 = « générateur actif » ; catalogue incarné = « l'anti-nipada.bin » | Tzolkin/Songlines **`[Ca]`** ; ***Ma* `[Ac]`** → résolu en Ω | — (`S2::794-810`) |
| **NSM (~65 primes) comme rival** | Wierzbicka 1972/1996 | §3, §37, §69.1 | Rival direct : si les 65 se décomposent, nipada est plus fondamental | **`[Rét]`** en molécules niveau 1-2 ; « substrat dont NSM est la surface » | Source de CAUSER=11 (`S2::1122-1147`) |
| **Traits distinctifs ; 3 types d'opposition** | Roman Jakobson 1941/1952 ; Troubetzkoy 1939 | §38, §69.1, §69.4 | « **premier nipada empiriquement validé** » ; phonème = ∏ trait_i^{±1} ; 2¹² = 4096 ; 4 axes ⇒ 4 atomes | **`[Ac]`** — preuve princeps ; **`[In]`** : 12 traits vs 4 axes jamais réconciliés | Contrainte d'adéquation (fonction phatique) (`S2::1157-1169`) |
| **Arbitraire du signe, valeur, langue/parole** | Ferdinand de Saussure, 1916 | §41, §38 | « mouton/sheep » = même *Bedeutung*, *Sinn* différent | **`[Ac]`** en avril ; **`[Fa]`** en juin 2026 : l'arbitraire du signe fonde la **preuve d'impossibilité du WER=0 %** depuis V14 seul ; **absent** de `research/philosophy-theory/` | Redéfinit le DoD (`S2::1218` ; `S9:2026-06-30.md:1020-1026`) |
| **Grammaire universelle, Merge** | Chomsky 1957/1995 | §39 | Merge(A,B) = A×B ; atomes = invariants innés ; « résiste à l'argument pirahã » | **`[Ac]`** (partiel) ; **`[Rét]`** en sept. 2026 : « la linguistique fournit la structure de l'exploitation, pas les axiomes » | `S2::1175` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:110-116` |
| **Métaphores conceptuelles, schémas images** | Lakoff & Johnson 1980 ; Johnson 1987 | §40, §70.3 | Table schéma → molécule ; PLUS=HAUT = ORIENTATION sur DIFFÉRENCE | **`[Ac]`** ; cité dans `rstar-extension` ; **absent** de `research/philosophy-theory/` | `S2::1193` ; `S16:§2.5` |
| **Mythèmes, 4 opérations mythémiques** | Claude Lévi-Strauss, 1958/1962 | §42, §50 | {médiation 5, inversion −1, opposition 3, récursion ℂ*} ; mythe = fraction symbolique | **`[Ac]`** | 210i MYTHÈME (`S2::1236`) |
| **Sémantique distributionnelle ; attention** | Firth, Harris, Mikolov 2013 ; Vaswani et al. | §61 | Fournit le **protocole empirique** (projection sur 4 axes, test PCA) ; « attention = RAPPORT² » | Méthode **`[Ac]`** (devient §71) ; attention **`[Ca]`** (analogie) | H1/H2/H3 (`S2::1626-1642`) |
| **Théorie Sens-Texte, fonctions lexicales** | Mel'čuk, 1996 | **absent** du pivot | — | `[Ca]` — hors périmètre à cette date | Lignée dhātu/FL 2025 ; **`[Ac]`** en juin 2026 (`S2:§2`, note) |
| **Grille des couches ; 4 atomes {2,3,5,7}** | auto-généré | §6, §7, §14-bis, §25, §69.1 | Ossature du projet ; noyau (6 arguments) | **`[Ac]`** ; de « nécessité » à « convention lisible » pour 3 labels — **`[In]`** | — (`S2::168`, `:1859`) |
| **CAUSER = 11 (5e atome)** | auto-généré | §49, §69.6, §70.3 | Théorie falsifiable ; 3 branches d'hypothèse | **`[Ca]`** — « RENFORCÉ (R² = 0.575) non concluant » ; verdict fondé sur un seuil *a priori* de 0.70 au lieu du seuil annoncé de 0.30 | — (`S2::1151`, `:1991`) |
| **Ω = méta-catalogue ; métrique d'intersubjectivité** | auto-généré | §33, §68, §69.7 | Statut du 0 / Tao / CsO / préindividuel ; Jaccard dans ℂ* | **`[Ac]`** — **9 sources** ; métrique **non implémentée** ; nombre de sources dérive (7 → 8 → 9) | — (`S2::1041`, `:1745`) |
| **fastText** | Facebook AI (Joulin et al.) | §71-§74 | Instrument de validation | **`[Re]`** — « rejeté (~24 GB) » | — (`S2:2026-04-23.md:13`) |
| **MiniLM-L12-v2 (comme instrument)** | Reimers & Gurevych | §71-§74 | Instrument de validation | **`[Fa]`** — « retenu mais falsifié comme instrument » (cluster dense des mots isolés) | Réutilisé tel quel en §76/§77 malgré la falsification (`S2:2026-04-23.md:356`) |
| **ACP / PCA (comme validation)** | Karl Pearson, 1901 | §71-§74 | Réduire la dimensionnalité | **`[Fa]` et `[Ab]`** à cette date : « FALSIFIÉE et ABANDONNÉE » ; **revient** en août 2026 comme condition de validité du modèle KPZ 1+1 | PC1 = 47,0 % ⇒ **INFIRMÉ** en août (`S2:2026-04-23.md:449` ; `S14:PORTEFEUILLE:120`) |
| **Encodage 4 bits ; classifieur structurel** | auto-généré | §72-§78 | Bijection mask ↔ produit ; pont Panini-FS orthogonal à `similarity_hash` | **`[Ac]`** — implémentés (9/9 PASS) | — (`S2:2026-04-23.md:196`, `:790`) |
| **Tests 0.705 / 0.530 (opérationnalité)** | interne | §83-§100 | Mesurer la discrimination des énoncés | **`[Ac]`** opérationnelle en discrimination, **`[In]`** en alignement | Devient T_E (§105) (`S3:24:435`) |

---

## B.4 — Avril – mai 2026 (graphe de transmission et outillage statistique)

**Périmètre** : `S3` (24-25 avr.), `S4` (26 avr.), `S5` (27 avr. – 1er mai), `S6` (2-5 mai, hub),
`S7` (20-31 mai, laboratoire). Cette période est **massivement méthodologique** : « les théories
explicitement nommées avec une source externe sont rares ; les formalismes internes dominent »
(`S7:§2`). Avertissement de fidélité pour `S6` : la **loi de puissance topologique et son exposant α
n'y figurent nulle part** — vérification plein texte sur « puissance », « power », « alpha »,
« exposant » (`S6:§2`). Le seuil dominant y est `Δ > +0,0001`, non `Δ > +0,01`.

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **LaTeX comme source brute non-canonisée** | pratique arXiv/manuels | 26 avr., §135, §138 | Parseur de formules type Penrose sans DSL custom | **`[Ac]`** : 100 % (40/40 et 15/15) ; « la grosse complexité est dans les environnements qui sont du **sucre syntaxique, pas de la sémantique** » | Socle du pipeline omnimode (`S4:2026-04-26.md:22-24`) |
| **Signature V14 : 14 atomes sémantiques** | cadre propre au projet (hérité §122/§128/§134) | 26 avr., §135-§146 | Représenter une proposition en 14 atomes | **`[Ac]`** — stratifiée en *lexical* (SUJET, TEMPS, OPÉRATION, FONCTION, DIFFÉRENCE κ ≈ 0,5) vs *sémantique* (MODALITÉ 0,03, RAPPORT 0,08, ÊTRE 0,16) | **`[Rét]`** en juillet : « candidat révisable », « V14 immuable » abrogée (`S4:2026-04-26.md:315-322`) |
| **Signature binaire vs fréquentielle vs dense vs bigram** | propre au projet | §146, §149-§151, §155 | Quatre représentations concurrentes de la même hypothèse | **`[In]`** : binaire **KO**, lex **insuffisant** puis **porteur**, dense **réfuté**, bigram **démenti puis indéterminé** (statut oscillant 4 fois) | « La représentation » devient un axe de falsification (`S4:2026-04-26.md:317`) |
| **Lemmatisation par stripping affixal + POS heuristique** | pratique déterministe (refus explicite de CLTK/Stanza/jieba) | §142 | Substrat normalisé multilingue sans dépendance lourde | **`[Ac]`** : TTR 0,718 ; confond des homographes (`rationem → rat`) | CLTK/Stanza/jieba **`[Re]`** (`S4:2026-04-26.md:254`) |
| **Appariement cross-lingue par n-grammes de caractères** | propre au projet | §143, §139 | Aligner des versions sans dictionnaire bilingue ni plongements | **`[Ac]`** : 14/15 = 93,3 % ; **ne franchit pas les alphabets** (grec, arabe, devanagari, chinois) | Limite reportée à la phase religieuse (`S4:2026-04-26.md:261`) |
| **Tradition philosophique comme label de strate** | historiographie des idées | §146, §174, §188 | Strate de validation (GRECO_LAT_MATERIAL, SCEPT, ISLAMIC_RATIONALIST, CHINESE_MOHIST…) | **`[Fa]`** : « la frontière *tradition* elle-même est discutable » ; §188 « aucune strate significative » | Remplacée par le **graphe orienté de transmission** (`S4:2026-04-26.md:369`) |
| **Graphe orienté d'héritage philosophique** (qui a lu/cité qui) | philologie des sources ; reformulation du projet | §148, versions v2→v9 | Remplacer le label fixe de tradition par une transmission attestée | **`[Ac]`** ; **mono-annotateur**, ~10-20 % des arêtes à confirmer par un philologue | Devient l'objet même de la falsification (`S4:2026-04-26.md:418`) |
| **Auteur = composite** `α·SOURCES + β·REFLEXION + γ·VECU + δ·INERTIE` | insight de l'auteur, formalisé dans le journal | après §146 ; opérationnalisé §147-§150 | Expliquer que la sep_ratio 0,89 n'est pas un bug mais la **mesure de la transmission** | **`[In]`** : α moyen 0,76, part héritée 0,73, REFLEXION orthogonale (r 0,045) ; **γ et δ non testés** faute de granularité | Modèle architectural de référence (`S4:2026-04-26.md:380-400`) |
| **Canaux de transmission** : `direct` / `translation` / `indirect` (/ `structurel`) | philologie de la transmission | §148 (0,80/0,65/0,35/0,15) → §177 → §185 → §193 | Pondérer les arêtes et tester la sémantique du **type** de lien | **`[Ac]`** entièrement révisé : `structurel` disparaît ; `indirect` passe de 0,35/0,30 à **0,01** ; le **type** porte ~70 % du R² | Axe central de la falsification §185-§193 (`S4:2026-04-26.md:447`) |
| **Traducteur comme nœud du graphe** | propre au projet | §178 (Legge, Müller, Arnold, Rodwell), §176, §182 | Modéliser le canal orientaliste | **`[Ac]`** : « chaque œuvre orientale est un nœud isolé **pendu à un pivot occidental** » | Cause diagnostiquée de la borne eurocentrique (`S4:2026-04-26.md:1295`, `:1315`) |
| **Lignée de commentaires (Bhāṣya, kalām, scolies) vs transmission critique cumulative** | philologie comparée des traditions | §182-§184 | Expliquer la borne NW×NW par la **modalité culturelle de transmission** | **`[Ac]`** et quantifiée : arêtes critique 23 vs 9 ; commentary 1 vs 3 (ratio ×3,00) | Thèse « propriété empirique du phénomène, pas défaut de méthode » (`S4:2026-04-26.md:1542`) |
| **Corpus proto-athéiste comme banc de calibration** | propre au projet | Plan §135-§140bis, §141+ | « Banc de calibration idéal avant la phase religieuse » (prose argumentative STEM + lexique métaphysique) | **`[Ac]`** ; le go/no-go §150 devient conditionnel | Décision structurante du programme (`S4:2026-04-26.md:148-154`) |
| **Cohen's κ (macro binaire) + échelle Landis & Koch** | Jacob Cohen, 1960 ; Landis & Koch, 1977 | §144-§145 | Accord inter-annotateurs humain vs machine | **`[Ac]` mais plafonné** à 0,340, « Fair » ; **Krippendorff `[Re]`** explicitement refusé (pertinent à 3+ annotateurs) | `S4:2026-04-26.md:315-321` |
| **LOOCV par œuvre** (leave-one-work-out) | validation croisée | §146, §148, §150 H2, §157, §174 | Tester la généralisation à un auteur **jamais vu** | **`[Ac]`** ; « LOOCV par fragment est trivial car les 4 autres fragments d'une même œuvre tirent le centroïde » | `S4:2026-04-26.md:323` |
| **LOO par arête / LOO par tradition** | validation croisée | §174, §186 | Mesurer la robustesse inter-tradition | **`[Ac]`** : LOO méd. 0,0324 → 0,0429 (V_W005) ; **partiellement invalidée** en §199 (non extrapolable au retrait massif) | Inspira le nettoyage chirurgical §200 (`S4:2026-04-26.md:1871` ; `S5:2026-04-27.md:199-207`) |
| **Test de Mann-Whitney U** | Mann & Whitney, 1947 | §150 H1, §152 | Comparer d_sig sous transmission forte vs faible | **`[Né]`/`[Fa]`** : p=0,72 (§150), p=0,63 (dense) — jamais significatif | `S4:2026-04-26.md:449` |
| **OLS multi-facteurs** `d_sig ~ d_graph + Δyear + same_trad` | statistique classique | §150 H3, §152, §155 | Isoler l'effet de la généalogie **hors** confond chronologique | **`[Ac]`** : R² 0,30 mais **β_Δyear dominant** → l'aveu central « V14 mesure les signifiants » | `S4:2026-04-26.md:449`, `:484-488` |
| **Moindres carrés non-négatifs (NNLS)** | Lawson & Hanson | §149 | Séparer composante héritée et composante propre | **`[Ac]`** : α moyen 0,76 ; confound documenté (faux α=0,92 Cārvāka↔Wang Chong) | `S4:2026-04-26.md:448` |
| **Floyd-Warshall (coûts `−log(w)`)** | Floyd 1962 / Warshall 1962 | §148 → §186, §190-§193 | Distances de transmission entre toutes les paires | **`[Ac]` puis `[Ab]`** : « Floyd-Warshall + indirects multi-saut = **piège** » (§185) ; « sur 1764 nodes inutilisable » (§210b) | Remplacé par **BFS n_hops ≤ 2**, indirects ≤ 0,10, ou seuillage, puis **Dijkstra par-source** (`S5:2026-04-30.md:166`) |
| **Dijkstra (plus court chemin par source)** | Edsger Dijkstra, 1959 | §210b, §213, §216 | d_topo sur graphe sparse à 1 764 nœuds | **`[Ac]`** : « Dijkstra par-source (37 → 37) » ; §216 fait « 37 Dijkstra » une seule fois | Outil standard de la période (`S5:2026-04-30.md:166`) |
| **Test de permutation / placebo** | Ronald Fisher (permutation) ; usage projet | §153, §155, §160, §170, §172, §175, §177-§178, §182, §188, §190-§191, §193 | p-value par distribution nulle empirique | **`[Ac]`** — devient l'arbitre standard (`p_perm`) ; n=2000 le plus souvent, 200 en §175, 1000 en §188/§191 | `S4:2026-04-26.md:532` |
| **Bootstrap IC₉₅ (n_iter=2000)** | Bradley Efron | §173, §186, §187 | Stabilité de l'effet au resampling | **`[Ac]`** : §173 LEX IC₉₅ [0,0431 ; 0,1704] exclut 0 | `S4:2026-04-26.md:1093` |
| **Analyse de puissance Monte Carlo** + `F_crit ≈ 3.84 + 5/df₂` | Jacob Cohen ; approximation propre au projet | §156, §170 (Fisher z), §172, §176 | Déterminer n requis pour détecter R²=0,046-0,05 à puissance 0,80 | **`[Ac]`** — « c'est l'outil qui **renverse §154** » ; « 19-25 œuvres minimum » | `S4:2026-04-26.md:594` |
| **Régression vers la moyenne** | statistique classique | §176 | Expliquer R² 0,10 → 0,06 quand n quadruple | **`[Ac]`** — « n'est *pas* une perte de signal mais une **régression vers la moyenne** » | `S4:2026-04-26.md:1208` |
| **Bootstrap stratifié + permutation des labels** | statistique d'échantillonnage | §173, §174, §188 | Distinguer effet documentaire et confond de strate | **`[Ac]` mais non discriminant** : §188 « aucune strate significative » ; le journal reconnaît que « le vrai test confondant serait de permuter les **identités d'œuvres** » | `S4:2026-04-26.md:2040-2093` |
| **Placebo de graphe : poids randomisés** | protocole propre au projet | §175 | Séparer effet topologique et effet de poids | **`[In]`** ⚠️ limite (p 0,055-0,060) | `S4:2026-04-26.md:1121-1134` |
| **Placebo de graphe : arêtes randomisées** | protocole propre au projet | §191 | Tester l'effet **structural** | **`[Re]`** ❌ structural (p 0,303) | `S4:2026-04-26.md:2227` |
| **Channel-shuffle (permutation des classes de canal)** | protocole propre au projet | §193, §202, §215 | Tester si le **type** d'arête porte du signal | **`[Ac]`** : §215 R²_real 0,3953 vs p95 0,0930 → **×4,3, PASS** | Test de falsification standard (`S5:2026-05-01.md:77-104`) |
| **Node-label shuffle (permutation des signatures V14)** | protocole propre au projet | §216 | Tester si la **disposition spatiale** des nœuds signés est aléatoire | **`[Ac]`** : R²_real 0,3953 vs p95 0,0909, ×4,3, PASS, en 0,7 s | `S5:2026-05-01.md:129-152` |
| **Arêtes anti-documentées (placebo informé)** | protocole propre au projet | §196 | Distinguer signal **structurel** et signal **documentaire** | **`[Ac]`**, résultat discriminant : INTER 0,0782 → **0,0001** | Renforce la thèse documentaire (`S5:2026-04-27.md:99-119`) |
| **Ablation par canal / par composante** | protocole propre au projet | §184 (acyclisation MSF), §185 (3 canaux) | Identifier **quelle composante** porte le signal | **`[Ac]`** — apprentissage n°1 du recap : « Ablation par composante > ablation globale. Toujours tester par strate. » | `S4:2026-04-26.md:1737-1743`, `:2491` |
| **Acyclisation : Minimum Spanning Forest (Kruskal max/min)** | Joseph Kruskal, 1956 ; théorie des graphes | §184 | Tester si les cycles portent le signal | **`[Ac]`** : chute 94 % (MSF_max) ; **MSF_max < random** = découverte contre-intuitive | `S4:2026-04-26.md:1659-1661` |
| **Grid search 3D puis 2D + métrique composite** `R²_GLOBAL × √R²_WEST × LOO_min` | optimisation sur grille | §177 (3D, 1 140 triplets), §187 (2D, 40 cellules) | Calibrer les poids des canaux | **§177 `[Ac]` puis rendu `[Ab]`** par §187 ; apprentissage n°2 : « Grid 2D + métrique composite > grid 3D + R² simple » | Deux lignes du tableau cumulatif se contredisent (`S4:2026-04-26.md:1228`, `:1948`, `:1995`) |
| **Cyclomatic number μ = E − N + C** | Thomas McCabe, 1976 | §183 | Quantifier la « cyclicité » d'un sous-graphe | **`[Ac]`** : μ_WEST 58 vs μ_EAST 8 (ratio 0,14) — « mesure causale » | `S4:2026-04-26.md:1580` |
| **Densité, degré moyen, clustering, diamètre, betweenness** | théorie des graphes | §183 | Comparer les sous-graphes Ouest/Est | **`[Ac]`** mais avertissement : « la densité brute est **trompeuse** » (0,129 vs 0,050 = effet de taille) | `S4:2026-04-26.md:1579-1594` |
| **Distance Jensen-Shannon** | Lin 1991 / Shannon | §161 Phase F | Métrique naturelle pour des signatures-distributions (bigrams) | **`[Re]`** — testé, non retenu : lex×JS r +0,091 < 1−cos +0,113 ; bigram×JS +0,171 < 1−cos +0,199 | Réapparaît comme métrique secondaire (KL/JS) en juillet (`S4:2026-04-26.md:734` ; `S11:2026-07-12.md:129`) |
| **Orthogonalisation Δyear par résidus** | régression / débruitage de confond | §161 | Isoler la corrélation **pure filiation** | **`[Ac]`** : améliore légèrement (bigram r +0,199 → +0,218) **sans atteindre la significativité** → `[In]` | `S4:2026-04-26.md:736` |
| **Seuils d'acceptation ex ante** (R² ≥ 0,45 ; R²(d_graph seul) ≥ 0,20 ; p_perm < 0,05 ; Δ > +0,15 ; Δ > +0,01) | propre au projet, **posés avant** le test | §150 H2, §151-§155, §158, §162, §172 | Rendre la falsification non rétro-ajustable | **`[Ac]`** : « Critère ex ante (R²≥0.45), test indépendant, p>0.5 sur permutation → KO honnête, **sans rétro-ajustement des hypothèses** » | `S4:2026-04-26.md:510`, `:547` |
| **GO / NO-GO explicite** | protocole propre au projet | §146, §150, §158, §162 | Conditionner la phase religieuse à un verdict statistique | **`[In]`** : NO-GO §150 → NO-GO partiel §158 → critères §162 (`p_perm < 0,05 ET r > 0,15` = CONFIRMATION ; `p_perm > 0,20` sur n ≥ 150 = **FALSIFICATION DÉFINITIVE**) — **le critère de falsification définitive n'est jamais atteint ni clôturé** | Franchissement non arbitré (INTER p=0,20 sur n=241 ; GLOBAL p 0,0005) (`S4:2026-04-26.md:787-790` ; `§9.22`) |
| **Interdiction anti-p-hacking / anti-cherry-picking** | déontologie statistique | §157 (« on ne RETIRE PAS ces 3 œuvres pour gonfler R² »), §171 (« NE PAS subdiviser les œuvres ») | Préserver l'indépendance des paires et la validité | **`[Ac]`** — règle explicite ; **mais** 13 itérations de la même hypothèse dans la même session ne sont jamais intégrées à un ajustement de multiplicité | `S4:2026-04-26.md:601`, `:994` |
| **Distinction mesuré / conjecturé / rejeté** | règle du projet | §172, §181, §191 | Qualifier le statut épistémique de chaque énoncé | **`[Ac]`** et appliqué systématiquement | Devient la règle de rédaction de l'ouvrage (`S4:2026-04-26.md:1074-1078`) |
| **Régression linéaire `d_lex ~ a + b·d_g`** | statistique classique | §195, §209-§211, §213-§214 | Mesurer la corrélation distance topologique ↔ distance lexicale | **`[In]`** : « opérationnelle mais faible » — R² de 0,0003 à 0,3953 selon corpus | Reste la métrique pivot de tous les tests (`S5:2026-04-27.md:20-21`) |
| **Cross-validation k-fold (OOF, stratifiée)** | statistique classique | §195 (5-fold stratifié east/west, 20 répétitions), §211, §213 | Distinguer **stabilité** (permutation, bootstrap) de **généralisabilité** (OOF) | **`[Ac]`** — devient l'arbitre principal des calibrations | Critère de PASS/FAIL des V_OPT successifs (`S5:2026-04-27.md:19-27`) |
| **Strates / stratification par tradition** | statistique d'échantillonnage | §195, §197, §201-§202, §213-§214 | Garantir que le signal tient dans chaque sous-population | **`[Ac]`** : WEST / INTER / NW / GLOBAL, puis traditions axiales | Principe de validation par tradition (`S5:2026-04-27.md:19-27`) |
| **Composantes connexes / sous-composante disjointe** | théorie des graphes | §214 | Expliquer que les 30 textes BUDDHIST n'ont **0 paire cross-tradition** à distance finie | **`[Ac]`** — découverte majeure : le signal global (0,0482) vient **exclusivement des paires INDIAN↔CHINESE** | Motive §217 et le graphe v13 (`S5:2026-05-01.md:283-285`) |
| **Propagation par voisinage bornée (BFS max-product)** | parcours de graphe / propagation de croyance | §212-prop | Étendre les signatures V14 à 2 hops sans réseau | **`[Ab]`** : 254 propagés (14,7 %), 1 473 inatteignables ; utilisation jugée **circulaire** pour la calibration | Abandonnée comme source de calibration (`S5:2026-05-01.md:10-14`) |
| **Théorie des graphes : densité, sparse, caps de degré** | théorie des graphes | §210a | Qualifier le graphe inféré (26 112 arêtes / 1 764 nœuds) | **`[Ac]`** : densité ≈ 1,7 %, « sparse » ; caps 10 sortantes (R2) et +5 (R3) pour éviter les hubs | Contrainte de conception permanente (`S5:2026-04-30.md:160-162`) |
| **Lois de puissance / graphes denses (« hubs »)** | Barabási-Albert (réseaux sans échelle) | §210a (caps), §199 (nœuds pivots) | Prévenir la formation de hubs monopolistiques dans 26 112 arêtes inférées | **`[Ca]`** — « implicite, non nommée » ; le journal parle de « caps », pas de loi de puissance ; **α absent** de tout le périmètre `S6` | Préfigure les analyses §318 (`S5:2026-04-30.md:161` ; `S6:§2` avertissement) |
| **Loi de Zipf (distribution de fréquences)** | Zipf | §212-fetch (`ATOM_LEXICON_ENG` : itération 1 chasse `one` = 0,92 % de DN1 et les ordinaux écrasant NOMBRE) | Raisonnement en **parts de fréquence** | **`[Ca]`** — « implicite, non nommée » ; ajustement empirique, pas théorisation | Devient « spectre de transmission » en août 2026 (`S5:2026-05-01.md:191`) |
| **Binarisation du corpus (graphe G(n,e) très creux)** | théorie des graphes extrêmes | §210a (densité 1,7 %) ; §213 | Alerter sur une structure où presque toutes les distances sont courtes | **`[In]`** — « tension ouverte » : « les poids extrêmes écrasent les chemins indirects et le graphe se réduit aux composantes directement reliées » | Non résolu au 1er mai (`S5:2026-04-30.md:124`) |
| **« Réseau » (transmission philosophique comme réseau)** | cadre NIPADA | §199 : « effet network ≠ Σ(effets locaux) » | Penser le graphe de transmission comme un tout non réductible à ses arêtes | **`[Ac]`** : la réfutation de §199 est une thèse de théorie des réseaux | Fondement conceptuel du projet (`S5:2026-04-27.md:402-407`) |
| **Coût d'arête `−log(w)`** | théorie de l'information / chemins additifs | §206c | Convertir un poids de canal en longueur de trajet | **`[Ca]`** — « mentionné une seule fois » : « arête de coût `−log(0.50) ≈ 0.69` » | Convention implicite de tout d_topo ; contredite par le vocabulaire §213 (`S5:2026-04-29.md:16`) |
| **V_OPT — vecteur de poids par canal** | interne (§213) | Calibration §220 puis usage §221/§231/§259 | Pondérer les canaux du graphe dans la distance topologique | `[Ac]` v5 : `{direct: 0,05, translation: 0,05, indirect: 1,0}` (05-02:197) ; **v6** `{0,01 ; 0,01 ; 1,0 ; other 1,8}` accepté §316 (Δ+0,0102) ; **v7 tenté deux fois et rejeté** (§318B Δ_max +0,0001 NEUTRE ; §322A max +0,0006 NEUTRE) — « L'espace VOPT est **épuisé** » | **`[Ac]`** mais **numérotation incohérente** : §339 parle d'un « V_OPT v8 » **sans v7 accepté** (`S6:05-02:197` ; `S7:05-22:787`, `:840`) |
| **Grid search + k-fold CV stratifié par tradition (calibration V_OPT)** | méthode interne (§213) | §220 | Sélectionner les poids V_OPT sans surajuster au corpus | **`[Ac]`** : grid step=0,10 puis 0,05 (**8 000 candidats**) ; CV = 0,1564 ± 0,0439 | Réutilisé comme protocole de calibration (`S6:05-02:50-58`) |
| **ΔR² par retrait de nœud (« contribution partielle »)** | interne | §227 (par texte), §259 (par nœud) | Classer les textes/nœuds en renforceurs vs bruiteurs | **`[Ac]`** opérationnel ; seuils : **Δ > +0,0001** = « positif », **Δ < −0,005** = « intouchable absolu » ; **zone [−0,005 ; +0,0001] non documentée** | Critère central de l'optimisation combinatoire §259 (`S6:05-05:32,58`) |
| **Greedy descendant sur positifs** | interne | §259 | Construire la combinaison de nœuds à retirer | **`[Ac]` avec frein** : k=9 retenu contre k=15 (R² supérieur mais n<1000) | Tension non réconciliée par une métrique unique (`S6:05-05:79-98`) |
| **Seuil de préservation de l'échantillon (n ≥ 1000 paires)** | interne (heuristique) | §259 | **Garde-fou anti-surajustement de facto** : refuser un gain de R² obtenu en détruisant l'échantillon | **`[Ac]`** comme « seuil pragmatique » — c'est le **seul** garde-fou explicite du périmètre | `S6:05-05:96` |
| **Arêtes documentées** `{src,tgt,weight:1.0,channel:"direct"}` | interne | §219 | Densifier le graphe par des liens *documentés* plutôt que statistiques | **`[Ac]`** (+11 arêtes) | `S6:05-02:39-46` |
| **« Agrégat de traductions EN » (super-nœud)** | interne (théorie du biais de centralité) | §259 | Expliquer pourquoi certains nœuds sont intouchables : les agrégats `_muller_en`, `_giles_en`, `_en` créent des connexions artificielles massives | **`[Ac]`** comme pattern (« chemin unique vers ~100 nœuds ») | `S6:05-05:73` |
| **PASS / « signal à Nσ »** | interne (rhétorique statistique) | §222, §223, §259 | Critère binaire d'acceptation du protocole de falsification | **`[Ca]`** — « PASS fort », « PASS spectaculaire », « **PASS absolu** » : vocabulaire non standardisé | z = 5,85 puis 62,89 puis 268,89 puis 184,17 puis 608,3 (`S6:05-02:208-216`) |
| **H₀ (héritée) puis H₀′** | interne projet (§271 puis §318) | cadre de tout le périmètre ; H₀′ découverte §318 | Prédire la distance lexicale V14 par la distance topologique ; puis loi de puissance `d_lex ∝ d_topo^α`, **α = 0,67** | H₀ **`[Rét]`** (« remplacée », devient cas particulier α=1,0) ; H₀′ **`[Ac]`** — **H₀ VALIDÉE à R²=0,909139** (§334, §337) | Devient l'hypothèse publiée ; re-testée §349 (R²=0,907849) (`S7:05-21:188` ; `05-22:889-895`) |
| **H_lang — invariance de V14 à la langue** | interne projet (§295) | §295, §297a, §301, §303, §307, §309-§310 | Vérifier que V14 capture une sémantique trans-linguistique | **`[Ac]`** — trajectoire en 5 étapes : NON SUPPORTÉE (ratio 1,267 ; 1,4665 ; 2,19 ; 1,535) → **SUPPORTÉE ✓** (§307 clean **0,979**) → consolidée (0,996 ; **0,900**) ; **3 textes erronés** découverts a posteriori | Ligne de recherche séparée de H₀ (`S7:05-21:824` ; `§9 C17`) |
| **H₁ — invariance V14 cross-langue du profil encyclopédique** | interne projet (§361) | §361 | Mesurer la préservation sémantique via le round-trip N1 | **`[Ac]`** : mean N1_cross = **0,8196 ≥ 0,80** | Pendant « profil » de H_lang (`S7:05-25:206`) |
| **Loi de puissance sous-linéaire / dimension fractale** | analogie physique revendiquée (diffusion sur graphes complexes) | §318 | Interpréter α=0,67 < 1 : saturation de la distance sémantique | **`[In]`** — acceptée comme interprétation (1/0,67 ≈ 1,5) ; **aucun auteur cité** | Devient §Discussion de l'article (`S7:05-22:893-895`) |
| **Paradoxe de Simpson** | statistique classique (non attribué) | §314 | Expliquer pourquoi le filtrage intra-auteur améliore la sous-section mais dégrade le total | **`[Ac]`** comme diagnostic de rejet | Argument méthodologique récurrent (`S7:05-22:723-727`) |
| **Théorie des actes de langage / pragmatique** | **Non attribué** (Austin/Searle jamais cités) | §340, `pragmatics.py`, `MARKER_CATALOG` (16 marqueurs) | Attribuer des deltas V14 flous selon la forme pragmatique détectée | **`[Ac]`** implémenté (`PragmaticFormPOS` v2, eng, Penn TB) ; `PragmaticNone` v1 legacy pour FR/DE | Devient la **limitation FR/DE** de §343 (`S7:05-24:160-191`) |
| **Ensembles d'interprétation pondérés** (Bernoulli indépendante par signal) | interne projet (§340) | `interpretation.py` | Représenter l'ambiguïté d'un fragment comme un ensemble pondéré de vecteurs V14 (max 16) | **`[Ac]`** implémenté : `centroid()`, `closest_to(target)` (argmin L2), `entropy()` (nats) | Base des §341, §342, §342b (`S7:05-24:193-205`) |
| **Cohérence discursive — k-means sur le simplexe V14** | interne (§340), algorithme inspiré k-means | `discourse.py` — `DiscourseCoherenceMax` v2 | Sélectionner l'interprétation cohérente inter-fragments | **`[Ac]`** implémenté ; **`[Re]`** comme prédicteur : R²(contextuel)=0,147974 vs R²(lexical)=0,631829 — « **phénomènes orthogonaux** » | Résultat négatif documenté (`S7:05-24:207-221`) |
| **Typologie de l'ambiguïté** (PUN / VAGUE / DEMAGOGIC / COMPLEX / FORTUITOUS / UNAMBIGUOUS) | interne (§342), exigence de l'auteur | `ambiguity.py` — `classify_ambiguity()` read-only | Distinguer ambiguïté **fortuite** (bruit) et **intentionnelle** | **`[Ac]`** implémenté ; sous-types VAGUE : STRATEGIC (MODALITÉ ≥ 0,12) et AUTHORIAL (ÊTRE ≥ 0,14) | §343 cartographie 9 981 fragments / 50 textes ; §347-§348 16 308 / 175 (`S7:05-24:334-363`) |
| **Spectre moléculaire** (`mol_consensus` / `mol_contested` / `mol_oscillation`) | interne (§342b), catalogue `catalog_v1.json` | `ambiguity.py` | Décrire *le type* d'ambiguïté en vocabulaire moléculaire | **`[Ac]`** implémenté ; t-norm min Zadeh, threshold 0,80 ; invariant `consensus ∩ contested = ∅` | **`[In]`** : ONTOLOGIE/GENÈSE à la fois stables et contestées (`S7:05-24:418-452`, `:558`) |
| **Profil Linguistique Encyclopédique N1-N5** | interne (§352) ; N4 « StyleProfile » non attribué | `linguistic_profile.py` | Représenter un texte sur 5 niveaux sémiotiques **sans stocker le texte brut** (confidentialité by design) | **`[Ac]`** implémenté — 38 tests ; `completeness_score()` 0,0→1,0 | Base du décodeur §353 (`S7:05-24:790-805`) |
| **Grammatical metaphor / nominalisation** | Halliday & Matthiessen, 2004 | §360 | Justifier le registre nominal (noun_ratio 0,70-0,79) | **`[Ac]`** — **MOBILISÉE ET VALIDÉE** : ≥0,90 passe de 190/200 à **200/200** ; +10 textes corrigés | Composant permanent du décodeur (`S7:05-25:187-188`) |
| **Dimension 1 « Informational Production »** | Douglas Biber, 1988 | §360 | Cadrer la haute densité nominale comme dimension de variation | **`[Né]`** — « seule mention, sans développement » | `S7:05-25:188` |
| **Round-trip / suffisance informationnelle du profil** | interne (§353) | `generative_decoder.py` | Tester si le profil N1-N5 suffit à reconstruire un texte approximatif | **`[Ac]`** : 4/4 PASS ; « informationnellement suffisant pour une reconstruction sémantique approximative sans accès au texte original » | `S7:05-24:883-889` |
| **Théorème de Fermeture du Corpus §334** | interne projet (§339) | §339, reconfirmé §366 | Énoncer que le corpus §334 est un **optimum local fermé** sous le critère R² | **`[Ac]` opérationnel** (« aucun ISO/ADD/densification ne dépasse +0,01 ») mais **`[In]` épistémique** : « théorème » en réalité **empirique et local** (3 familles de perturbations, un graphe à un état), et **une perturbation a amélioré** le R² (0,898251 → 0,909139) dans la même fenêtre | Robustesse confirmée §366 (Δ≈−0,879) ; confirmé par le rejet v36 (`S7:05-23:941-948` ; `S14:§9.9`) |
| **Puissance statistique de la régression (H₀ validée)** | statistique classique | §337, §349 | Quantifier la significativité | **`[Ac]`** : §334 r=0,9535, **p≈10⁻²⁴⁰** ; §349 r=0,9527, p≈10⁻²³⁸ | `S7:05-23:798` |
| **NEVER_ISO (invariants absolus)** | interne projet (§333) | §333, §334 | Protéger les nœuds dont le retrait détruirait H₀ | **`[Ac]`** — **12 nœuds** : zadeh_1965, kleene_1936, lukasiewicz_1920, zhuangzi_giles_en, turing_1950, nagarjuna, dhammapada_muller_en, dn1_brahmajala, plato_phaedo, plato_laws, brahma_sutra_badarayana, aristotle_de_anima | `S7:05-23:608-611` |
| **`auteur_continu` = bruit pour H₀** | interne projet (§313) | §313, §314, §316, §330 | Diagnostiquer la compression artificielle de d_topo intra-auteur | **`[Ac]`** — explique rétrospectivement le rejet §314 et V_OPT v6 (`other=1,8`) ; **AC-FILTER §330** (31 arêtes d_lex>0,27 supprimées) | `S7:05-22:678-692` |
| **« Réfraction sémantique » (corpus ↔ Wikipedia)** | interne projet (§365) | §365 | Mesurer l'« encyclopédisabilité » d'un texte primaire | **`[Ca]`** — concept forgé ; cosine moyen 0,4843 sur 68 paires | Option B de §368 (`S7:05-26:140`) |
| **« Pont topologique transcivilisationnel » (SBE / Max Müller)** | philologie réelle (*Sacred Books of the East*, 1879-1910, 50 vol.) | §339 | Expliquer la connexion de `quran_tripled` au corpus actif (d_topo=9,42) | **`[Ac]`** — constat empirique : « un artefact éditorial … un phénomène philologique réel » | `S7:05-23:931` |
| **Molécules sémantiques (L2)** | interne projet, `catalog_v1.json` | §272-session2 → §385 | Agrégats flous entre atomes et concepts | **`[Ac]`** — 19 molécules ; **`[In]`** : « catalogue v1.3 » (§304) vs « v1.2 » (05-25b) pour le même état | Niveau d'analyse **optimal** selon §344a (`S7:05-21:110-131` ; `§9 C7`) |
| **Prédicats V14 (L4)** | interne projet | §274-§275, §278, §280, §282 | Encoder des propositions `pred^0.5 × (subj × obj)^0.25` | **`[Ac]`** — 11 types au §283 : `est_un, contient, cause, enseigne, est_oppose_a, est_equivalent_a, se_trouve_dans, precede, realise, instance_de` + `est_auteur_de, est_traducteur_de, appartient_a, est_disciple_de, est_fondé_sur` | `S7:05-21:161-171` |
| **UMAP / t-SNE (projection R¹⁴ → R³)** | UMAP-js / umap-learn | §372 (couche 2 OntoWave) | Visualisation de l'espace sémantique V14 | **`[Ab]`** — « PLANIFIÉ » puis `--no-umap` utilisé pour le prototype | Jamais implémenté (`S7:05-28:223`) |

---

## B.5 — Mai – juin 2026 (falsification et pipeline)

**Périmètre** : `S7` fin mai (suite de la falsification), `S8` (1er-7 juin), `S9` (8-30 juin). C'est la
période où le programme de falsification **se clôt** (§527, gel définitif le 6 juin) et où le projet
bascule vers un pipeline de traitement du langage : WordNet, spaCy, DTP, SAT, GPU.

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **Falsification NIPADA / H₀** (`d_lex ∝ d_topo^0,67`) | projet, §317-§334 | héritage ; `nipada/falsification/` | Corréler distance lexicale V14 et distance topologique du graphe de transmission | **`[Ac]` puis `[Rét]`** : R²=0,909139 (23 mai) ; §527 rejette v36 ; **gel définitif le 6 juin** ; **OOS 0,03-0,07** en sept. → « instrument historique » | Base de non-régression, plus un axe de recherche (`S8:05:17`, `07:10` ; `S16:v3.0:138`) |
| **Théorème de Fermeture (§334-§338)** | projet | contrôle qualité §527 | « Tout ajout d'arêtes entre composantes dégrade ou est neutre sur R² » | **`[Ac]`** — CONFIRMÉ par le rejet v36 | Règle d'architecture : ne plus densifier (`S8:05:140`) |
| **V_OPT + α = 0,67 (réplication)** | projet §334 | `s527_quality_check.py` | Pondérer les chemins du graphe pour le calcul de R² | **`[Ac]`** — répliqué à l'identique ; seul juge de validité des graphes | Runbook de validation (`S8:05:98`) |
| **V14 — 14 atomes sémantiques universels** | projet (encodage d'origine) | tout : encyclopédie, corpus, API, mapping §515 | Catégories ontologiques ; signature [0,1]¹⁴ de tout contenu | **`[Ac]`** — pivot unique du périmètre ; 14/14 atomes sont des nœuds feuilles du DAG ; enrichis (§476e) | **`[Rét]`** en juillet : « candidat révisable » (`S8:01:214`, `04:218` ; `S11:2026-07-14.md:1058`) |
| **Molécules + catalogue versionné** | projet | `src/nipada/sense_encoder.py`, `nipada/molecules/catalog_*` | Classifier chaque sens en un composé sémantique nommé | **`[Ac]`** — v2 → v13.9 ; 33 → 89 molécules ; 62-68 actives ; DAG de 45 → 67 relations | Couche de « moyennes » (`S8:01:645`) |
| **k-means + score de silhouette** | MacQueen ; Rousseeuw | `src/nipada/molecule_factory.py` | **Découvrir empiriquement** les molécules manquantes | **`[Ac]`** — silhouettes : **0,267 (k=45)**, 0,342 (k=9), 0,374 (k=5), 0,318 (k=7), **0,744 (k=6)**, 0,5404 (C1 FORMALISME) | Méthode standard de décomposition (`S8:01:710`) |
| **Fuzzy logic / t-norm min de Zadeh** | Zadeh | `evaluate_molecule`, seuils 0,50 / 0,40 / `melting_threshold` | Activation graduelle des molécules ; catalogue v2 « résout les sens axiomatiques irréductibles » | **`[Ac]`** — « fondation de NIPADA » revendiquée explicitement | **`[Rét]`** en sept. : NIPADA seulement (`S8:01:635`) |
| **Représentation interne neutre-langue** (`nipada_id = {MOL}_{TRAD6}_{EPOCH}_{HASH6}`, `v14_sense = lerp(v14, centroïde, α=0,35)`) | projet (§388, 2e échelle) | `sense_encoder.py` | Identité stable d'un sens indépendante de la langue de surface | **`[Ac]`** — 950/950 senses, 0 UNKNOWN, 0 erreur ; 63 fallbacks de tradition | Clé d'export multilingue (`S8:01:618`) |
| **Enumeration / TAXONOMIE / ÉNUMÉRATION** | projet §463-§465 | concepts ordinaires | Couvrir les opérateurs logiques dans le dictionnaire | **`[Ac]`** : « ET » → ÉNUMÉRATION+TAXONOMIE ; « GRAND » → ÉNUMÉRATION | Couverture L1 des mots-outils (`S8:02:646`) |
| **NSM — Natural Semantic Metalanguage (enrichissement)** | Wierzbicka ; Goddard | §476e, cross-tradition | Fournir un méta-langage de primitives sémantiques universelles | **`[Ac]`** comme référence (sources NSM_UNIVERSAL, WIERZBICKA_ANNA, GODDARD_CLIFF) ; **non implémenté comme moteur** ; audité **précédé (massif)** | Source de validation des atomes (`S8:02:1183` ; `S16:PORTEFEUILLE…:167`) |
| **Lexique génératif** | Pustejovsky | §486 | Structure argumentale du lexique | **`[Ca]`** — mentionné (PUSTEJOVSKY_JAMES 242 chars) ; retiré du BEST35 en mai | Spécification de V16 (`S8:03:2736`) |
| **Théorie Sens-Texte** | Mel'čuk | molécule CALCUL_FORMEL | Formaliser les fonctions lexicales | **`[Ac]`** — actif dans la définition de CALCUL_FORMEL (§398) | **`[Ac]`** gold standard en juin (§RLF) (`S8:01:976`) |
| **Sémantique distributionnelle (Word2Vec, CBOW, skip-gram)** | Mikolov et al. | molécule CONNECTIONNISME ; champ `SÉMANTIQUE_DISTRIBUTIONNELLE` (§404) | Similarité de voisinage | **`[Ac]`** actif : paires VASWANI_TRANSFORMER↔SKIP_GRAM et ↔CBOW (dist 0,0510) | **`[Re]`** comme discriminateur en juillet (+13 % et +8 % WER) (`S8:01:978` ; `S10:07-02:320`) |
| **Lambda-calcul / logique combinatoire** | Church, Curry, Schönfinkel, Kleene | molécules CALCUL_FORMEL et LAMBDA_CALCUL (§398, §409) | Fonder la compositionnalité formelle | **`[Ac]`** actif : λ-calcul, Currying, Fixed_Point, Comb_Logic → 14 senses puis 6 senses | `S8:01:976` |
| **Logique multivaluée** | Łukasiewicz | molécule LOGIQUE_MULTIVALUÉE (§404) | Admission d'un troisième état de vérité | **`[Ac]`** actif : 4 senses (`DIFFÉRENCE≥0,225, RAPPORT≥0,225, MODALITÉ≥0,225`) | Préfigure le trinaire hors périmètre (`S8:01:1059`) |
| **Algèbre d'Intervalles / logique floue appliquée** | Zadeh | molécule LOGIQUE_FLOUE (§409) | Gradation des relations | **`[Ac]`** actif : ZADEH_LOTFI, FUZZY_LOGIC, FUZZY_SET | `S8:01:1131` |
| **Positions distributives / atomisme logique (Tractatus)** | Wittgenstein | molécule AGENTIVITÉ, EXISTENCE | Structurer les atomes | **`[Ca]`** — mentionné indirectement | `S8:01:864` |
| **Similarité cosinus / distance euclidienne** | — | §414, §466, §517, §527 | Mesurer la proximité des signatures V14 | **`[Ac]`** — mesure centrale : cosinus Platon/Aristote 0,9838 ; distance 0,0557 ; bridges max 0,994 ; **`[In]`** : `similarité cosinus moyenne = 1,0000` interprétée comme « validation réussie » alors qu'elle signale une **identité** | `S8:03:57`, `04:283` ; `§9 C11` |
| **ISO 639-3** | SIL | §464 | Normaliser les codes de langue (3 lettres) | **`[Ac]`** — **100 % conforme** ; 1 538 modifications | Socle du multilingue (`S8:02:116`) |
| **Écoles philosophiques** (monisme/pluralisme, rationalisme/empirisme, idéalisme/matérialisme, déterminisme/indéterminisme, essentialisme/existentialisme, dogmatisme/scepticisme) | histoire de la philosophie | filtre d'antonymes §466c | Prévenir des fusions de concepts opposés | **`[Né]`** — « ajoutées mais impact nul » (1 672 → 1 672 candidats) ; justifiées comme prévention future | `S8:03:280-294` |
| **Cadres religieux/métaphysiques** : Vedānta (Advaita/Dvaita/Vishishtadvaita), Madhyamaka, Yogācāra, Theravāda/Mahāyāna/Vajrayāna, Jaïnisme, Sāṃkhya, Yoga Sūtra, Kālām, Falsafa, Soufisme (Fana, Wahdat al-wujūd), Kabbale (Shekinah, Tikkun, Ayin), Hermétisme, Taoïsme, Néoconfucianisme (Taiji, Li/Qi), Stoïcisme, Épicurisme, Scepticisme | traditions | encyclopédie v2 (molécules + batches d'enrichissement) | Fournir les traditions comme axe de classification et de comparaison | **`[Ac]`** — 38/39 traditions ont des membres ; 41 nœuds `tradition` ; cross-tradition chiffrée (ex. ATMAN↔BRAHMAN 0,98) | Axe d'analyse de l'API §528 (`S8:01:150`, `02:1352`) |
| **6 niveaux d'analyse** (seg, morph, syn, sém, prag, V14) | classique | 29 juin 2026 | Décomposition texte→atomes | **`[Ac]`** — « réel, avec collapse V14 » | Couche « INGESTION » de l'architecture finale (`S9:2026-06-29.md:1226`) |
| **Encodage leibnizien / primes de Gödel** (∏p_i, Σlog₂p_i) + **borne de Hurwitz (≤ 8 dim.)** | Leibniz, Gödel, Hurwitz | 28 juin 2026 | Compression bit-perfect, PGCD/PPCM, O(1) | **`[Ab]`** — « abandonné pour le vectoriel » | Survit pour Panini-FS (`S9:2026-06-28.md:393-404`) |
| **Algèbre de Grassmann (1844) + rasoir Spencer-Brown→Hurwitz→V14→RLF** | Grassmann ; Spencer-Brown 1969 | 28 juin 2026 | ORIENTATION = antisymétrie ; choisir le niveau de primitives | **`[Ac]`** — conservé comme fondation du trinaire | « plancher computationnel absolu » en 6 niveaux (`S9:2026-06-28.md:404,439-448`) |
| **Logique floue de Zadeh (1965)** | Zadeh | 28 juin 2026 | Projection graduée [0,1], gradation | **`[Ac]`** conservée au niveau V14 | **`[Rét]`** en sept. : couche floue NIPADA (`S9:2026-06-28.md:480`) |
| **Logique trinaire de Łukasiewicz (1920)** `{+,0,−}` + **règles R1-R4** (transitivité, contraposition, héritage d'opposition, non-inférence) | Łukasiewicz ; projet §566 | 28 juin 2026 | Composition **déterministe** (Magn = EVAL∘TRANS) ; inférence Syn/Anti/Magn | **`[Ac]`** conservée mais **contestée** (§567) : ⚠️ faux positifs, bornage proposé (1 saut, poids ≥ 0,85, ≤ 20 arêtes) | Base de l'encodage SAT ; brique du noyau en sept. (`S9:2026-06-28.md:481,508-514`) |
| **Fonctions Lexicales / MTT / LEC — RLF** (~250 FL, 11 051 vocables, 14 876 LU, 19 643 liens en 2012) | Mel'čuk ; Polguère, Lux-Pogodalla (ATILF/OLST) | 28 juin 2026 | Langage formel de relations lexicales | **`[Ac]`** — **gold standard adopté (16/16 = 1,000)** | Valide `ATOM_LEXICON_FRA`, modèle du graphe v2 (`S9:2026-06-28.md:98-133`) |
| **9 Dhātu (Pāṇini)** TRANS, EVAL, LOCATE, FEEL, ACT, QUAL, REL, KNOW, EXIST | Pāṇini ; `DOCUMENTATION_EXPERT_FONCTIONS_DHATU.md` (22 sept. 2025) | 28 juin 2026 | Opérateurs cognitifs compositionnels, pont FL→V14 | **`[Ac]`** — « NON IMPLÉMENTÉS » (§591) puis implémentés (6a) | 9 « instructions » matérielles (`S9:2026-06-28.md:254-268`) |
| **Théorie de l'information (Kolmogorov)** | Kolmogorov | 28 juin 2026 | Longueur de description, choix 6→14 atomes | **`[Ac]`** — explicatif | « sauve la fondation leibnizienne » (`S9:2026-06-28.md:385-419`) |
| **Opérateur ⊗** (§102) + **10 dimensions D1-D10** | projet ; von Foerster (D7) | 28 juin 2026 | `V14[i]×(1+α×V14_auteur[i])` ; indexer tout paramètre par son contexte | **`[Ac]`** implémenté (`contextualizer.py`), **non intégré** | Cœur de la triangulation D5⊗D9⊗D6 (`S9:2026-06-28.md:808-856`) |
| **VOPT recalibré** : translation→**0,19**, indirect→0,50, + tradition 0,59, inheritance 0,15, influence 0,41 | projet | 28-29 juin 2026 | Pondérer les arêtes selon le canal | **`[Ac]`** — 6 canaux | Remplace le V_OPT à 4 canaux (`S9:2026-06-28.md:697-702`) |
| **Diachronie / généalogie comme ADN** | projet §568 | 28 juin 2026 | Le sens = transformation le long d'un canal | **`[Ac]`** — adoptée (oppose au RLF synchronique) | Axe de la décompilation (`S9:2026-06-28.md:685-717`) |
| **Étymologie = généalogie du mot** (PIE, lat./grec, racines arabes, 部首) | linguistique comparée | 29 juin 2026 | Tracer le mot par D4/D5/D6 | **`[Ac]`** implémenté, intégration partielle | Phase 31 (`S9:2026-06-29.md:724-793`) |
| **Plongements multilingues (MiniLM, LaBSE)** | Reimers & Gurevych ; Feng et al. (Google) | 28 juin 2026 | Projection V14 cross-lingue | **`[Rét]`** — « adopté puis rétrogradé » (collapse atomique) | Fallback pour langues sans lexique (`S9:2026-06-28.md:76-79`) |
| **v360 keyword counting + normalisation L1** | projet §133-134 | 29 juin 2026 | Projection sparse et distinctive | **`[Ac]`** — **réhabilité** (10,4/14 vs 14,0 uniforme) | Projecteur principal + calibration (`S9:2026-06-29.md:1727-1742`) |
| **TF-IDF / IDF reweighting** | Gerard Salton | 30 juin 2026 | Corriger la sur-représentation de RAPPORT | **`[Ac]`** — 0,40→0,08 | Intégré au projecteur (`S9:2026-06-30.md:644-648`) |
| **SAT / CSP / DPLL 3 valeurs** | logique propositionnelle ; DPLL | 29 juin 2026 | Reconstruction = synthèse de programmes par contraintes | **`[Ac]`** — 5/6 ; 0,8 ms (50 var) ; **réutilisé par le noyau formel** en sept. | Cœur du tissu NP-complet (`S9:2026-06-29.md:2043` ; `S11:2026-08-29.md:53`) |
| **Métacircularité / CLOSURE** | compilateurs auto-hébergés | 29 juin 2026 | `C(G_C)`→VHDL_C→FPGA→NIPADA natif | **`[Ca]`** — « CLOSURE prouvée » revendiquée ; **`[Fa]`** : le VHDL/FPGA reste non synthétisé, FPGA « non connecté physiquement » le 30 juin | Bootstrap matériel non réalisé (`S9:2026-06-29.md:2015,2173` ; `§9.9`) |
| **Mapping V14→matériel / dhātu→instruction** | projet 15b+c | 29 juin 2026 | ÊTRE=présence, ESPACE=adresse, OPÉRATION=ALU ; EXIST=allouer, TRANS=calculer, ACT=écrire… | **`[Ac]`** — 14+9 validés | Cible de compilation OpenCL/VHDL (`S9:2026-06-29.md:1977-1986`) |
| **Arbitraire du signe** | Saussure, 1916 | 30 juin 2026 | Preuve d'impossibilité du WER=0 % depuis V14 seul | **`[Ac]`** — **verdict fondamental adopté** | Redéfinit le DoD (`S9:2026-06-30.md:1020-1026`) |
| **Reconstruction paraphrastique** (ensemble des paraphrases valides) | projet §624 | 30 juin 2026 | Remplacer l'identité par la multiplicité d'expressions | **`[Ca]`** — « recommandé, non implémenté » | Prochain objectif théorique (`S9:2026-06-30.md:1041-1078`) |
| **WordNet→V14 (lexname→atome)** | Princeton WordNet | 30 juin 2026 | Pont vocabulaire réel ↔ primitives | **`[Ac]`** — 135 976 mots, AtomSim EN 0,773 | Projection principale EN ; **`[Rét]`** au rang de bootstrap en juillet (`S9:2026-06-30.md:1377-1389`) |
| **Rusticl (Mesa) au lieu de ROCm** | Mesa/OpenCL | 30 juin 2026 | GPU Polaris non supporté par ROCm 6.4 | **`[Ac]`** — **21,2×** (`RUSTICL_ENABLE=radeonsi`) | — (`S9:2026-06-30.md:513-517`) |
| **`reconstruction_fidelity`** | interne | 29 juin 2026 (§603) | Mesurer la fidélité de reconstruction | **`[Fa]`** : annoncé mesuré (0,698/0,009) puis **WER 147 %, BLEU 8,2 %, 0/5 identiques** (§622) | Promesse de >99 % de précision non tenue (`§9.4`, `§9.6`) |

---

## B.6 — Juin – juillet 2026

**Périmètre** : `S9` (fin juin : Grassmann, Ł3, Mel'čuk), `S10` (1er-11 juillet), `S11` début
(12-15 juillet). Bascule d'échelle : le corpus passe à ~2 269 textes/~400 M mots, l'analyse devient
multilingue (8 langues → 13), et la doctrine se durcit en « noyau formel ».

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **Collocation / corpus (bigrammes, trigrammes, Zipf)** | Firth-Harris ; impl. maison | §633-§659, §714-§718 | Seul signal discriminant de la sélection | **`[Ac]`** pilier (0,175-0,50) **puis poids 0,000** | Recalibré en Roadmap v2 (`S10:07-01:151`) |
| **Sémantique distributionnelle (Word2Vec/GloVe) comme discriminateur** | Mikolov ; Pennington | §655, §658 | Discriminer les candidats d'un atome | **`[Re]`** — **+13 % et +8 % WER** | — (`S10:07-02:320,449`) |
| **WordNet (synsets, hypernymes, supersenses)** | Princeton | §633b, §657, §720 | Rappel lexical | **`[Re]`/`[Né]`** : injection 53K = **échec** ; hypernymes 63 % | « 117K synsets → supersenses » (Roadmap v2 §4.1) (`S10:07-01:145`) |
| **Théorie de l'information (compression avec perte, 100:1)** | Shannon ; usage maison | §660, §724 | Expliquer le plafond de fidélité | **`[Ac]`** comme diagnostic | Cœur de la critique aval (`S10:07-02:529-539`) |
| **Logique trinaire / Ł3 (moteur)** | Łukasiewicz (inspiration) | §668, §671 | Machine trinaire, « registres V14 » | **`[Ac]`** — 75/75 | « Ł3, TrinarySAT, DTP » (sept. 2026) (`S10:07-02:1093`) |
| **Grammaire générative (règles de production, POS)** | Chomsky (cadre revendiqué) ; NLTK Penn | §660, §674, §750 | Reconstruction déterministe (accord, négation, infinitif) | **`[Ac]`** — **pilier final** | Moteur « sémanticosyntaxique » unifié (`S10:07-02:579-590`) |
| **Morphologie flexionnelle / lemmatisation** | spaCy, WordNet | §717, §740, §779 | Réduire le bruit (expansion ×5-10) | **`[Ac]`** (+0,049) | « Lexique Transmission V15 » (`S10:07-07:742`) |
| **Étymologie PIE** (*h₁es-, *ǵneh₃-, *dwi-) | indo-européanistique | §721, §726 | Héritage d'atomes par racine | **`[Ac]`** (+0,017 puis +3,0 %) | Axe de la fiche `S11` (`S10:07-07:914`) |
| **Généalogie des langues / cognats ; dialectologie** | comparatisme, sociolinguistique | §642-643 | Inférences ES/IT/PT/RU/ZH/AR/JA non ad hoc | **`[Ac]`** (6,2× ; 8D) | « transmission généalogico-culturelle » (`S10:07-01:519-555`) |
| **Dhātus (opérateurs cognitifs)** | grammaire de Pāṇini réinterprétée | §667, §702 | 9 opérateurs → atomes (ACT, KNOW, EXIST, EVAL…) | **`[Ac]`** (`dhatu_instructions.json`) | Pièce du « noyau (iso) » (`S10:07-02:1081`) |
| **Couches linguistiques** (morpho→syntaxe→pragmatique→style→tradition) + force illocutoire | linguistique structurale / pragmatique | §702 | Ontologiser chaque couche en delta V14 | **`[Ac]`** (6 puis 10-12) | « 6 couches réintégrées » (§868) (`S10:07-07:56-122`) |
| **Épistémologie de la provenance & falsifiabilité** | Karl Popper ; épistémologie sociale (rumeur) | §644-646 | Chaîne de vérification versionnée | **`[Ac]`** (`provenance_v2.py`) | `FACT_PROVENANCE_SCHEMA_v2.md` (`S10:07-01:723-732`) |
| **Graphe de connaissances (ontowave → graphe unifié v3)** | RDF/LPG (impl. JSON) | §650 | Ponts inter-domaines | **`[Ac]`** — 19 408 nœuds | « graphe v35+ » (`S10:07-02:8`) |
| **Métacircularité / bootstrap (5 primitives + specs)** | Lisp, Smalltalk (analogie explicite) ; « NP-complet » revendiqué | §662 | Kernel de 5 primitives et specs | **`[Ca]`** — plan ; 7 puis 12 specs | « autoportance » (§§835-843) (`S10:07-02:828-843`) |
| **Unicode / lexicographie (NFD, CJK) ; théorie des systèmes** | normalisation Unicode ; génie logiciel | §661, §671-672, §740-742, §779 | 8 langues ; « aucun code Python autre que l'interpréteur » | **`[Ac]`** — bug NFD corrigé ; plan | V15 multilingue ; Roadmap v2/v3 (`S10:07-02:700-724`) |
| **Mesures : WER, AtomSim, cosinus, métrique composite** | ASR ; maison | §651-§659, §755 | Évaluer la reconstruction | **`[In]`** — **WER contesté** comme « trop facile » ; **`[In]`** : V14 ,588 > ,558 mais composite ,721 < ,727 | `S10:07-02:115` |
| **Logique floue (degrés [0,1])** | Zadeh ; cadrage explicite aval | §645, §702 | Scores continus épistémique et ontologique | **`[Ac]`** implicite alors ; **`[Rét]`** en sept. : « définition de la couche descriptive NIPADA » | `S10:07-01:840-850` |
| **Valence verbale & prosodie sémantique** | interne | §07-07 | Enrichir la projection | **`[Ca]`** — 450 entrées ; « ⬜ à faire » | `S10:07-07:1084` |
| **Bibliométrie / extraction de références** | interne | §07-07 | Constituer un corpus de références | **`[Ab]`** — 959 560 refs ; « abandonnée sans suite » | `S10:07-07:937` |
| **Sémantique cognitive** | Lakoff & Johnson ; Herbert 1977 cité | §07-07 | Cadrer le sens incarné | **`[Ac]`** — fusionnée avec la généalogie/dialectologie | `S10:§2` note de fusion |
| **DTP — Dhātu Token Program** ⚠️ *et non « dual ternary principle »* | projet (Phase 43, 30 juin) | §870-§897 | Texte = **programme** (`LOAD`/`DHATU`/`ORDER`/`EMIT`/`BIND`) exécuté de façon déterministe → réponse à « E2E impossible par projection inverse ℝ¹⁴ → texte » | **`[Ac]` puis `[Rét]`** : 48/48, 18/18, 17/17, 0 % WER — puis « **contrôle de compilation** », plus critère ; `compile()` est **glouton**, pas SAT | Cible du caveat « mémorisation de tokens » (`S11:2026-07-14.md:467` ; `CRITIQUE…:97`) |
| **V14 comme candidat révisable** | axiomatique ; comparé au **NSM** et aux catégories kantiennes par la critique | partout | Espace sémantique langage-agnostique | **`[Rét]`** — « candidat révisable » ; **« V14 immuable » abrogée** ; devient « conjecture (NIPADA) » | Axe A (ablation), V16 (`S11:2026-07-14.md:1058`) |
| **E-V14 / 56 sous-atomes** (supersenses pos-aware) | projet (§826) | §826, rounds 11/25 | Résolution accrue (14→56 dim) | **`[Re]`** — R² 0,319/0,302 in-sample ; **OOS 0,030 → rejeté** | Axe M2 (INDÉTERMINÉ) (`S11:2026-07-13.md:16`) |
| **Ł3 — logique trinaire (noyau)** | Łukasiewicz 1920 ; complétude **Słupecki** | `trinary_machine.py`, `trinary_link.py`, `sat_bridge.py` | Sémantique de réponse : oui=1 / non=0 / **inconnu=½** ; « seule chose qui franchit le pont » | **`[Ac]`** — brique du noyau (∧=min, ∨=max, ¬x=1−x) | Pilier de la stratification (`S11:2026-08-29.md:53`) |
| **Logique floue (Zadeh) — unifier les trois « flous »** | Zadeh | couche 3 ; §868 ; vérif. niveau 2 | Qualifier le monde descriptif ; `zadeh_weight`, `ZadehOperators` | **`[Rét]`** — reléguée à NIPADA ; **trois « flous » distincts à unifier** (Zadeh / Ł3 / poids du graphe) : action ouverte | Séparation probabilité / flou (`S11:2026-07-14.md:571` ; `S15:ARC2:52-54`) |
| **Horn, résolution SLD, unification, backtracking** | Robinson ; Colmerauer-Kowalski (**esprit Prolog**) | §890, P0-P2c, rounds 4-13 | Moteur de preuve du noyau | **`[Rét]`** — rétrogradé à « RECHERCHE non fiable » ; le Horn ne cherche que les témoins ∃ ; « **le checker seul fait foi** » | « non fiable, donc libre » (`S11:2026-09-09.md:97` ; `S15:REVISION_NOYAU_FORMEL_PROLOG_v1.0.md:56`) |
| **Modus ponens / syllogisme hypothétique** | Aristote / scolastique | `syllogism_base` (round 9) | Composition par implication | **`[Ac]`** — théorèmes ; ancrage `Obj`/`homme`/`mortel`/`socrate` en CIC | Élaboré en preuve CIC (`S11:2026-09-09.md:218`) |
| **SAT trinaire (DPLL + CDCL + VSIDS)** | DPLL / CDCL / VSIDS | §892, `semantic_synthesizer.py`, `sat_bridge.py` | Synthèse et résolution ; P/N/½ encodés en CSP de trits | **`[Ac]`** — réutilisé par le noyau formel ; 0,16 ms / 14 vars | `answer_trit_of` (`S11:2026-07-15.md:231`) |
| **Théorie des graphes : Dijkstra, centralité, Louvain, composantes, BFS** | Dijkstra 1959 ; Blondel ; NetworkX | §526-§527, §875, axe L5, G3 | Hubs, ponts, îles, d_topo | **`[In]`** — opérationnels ; L5 « 0 paires inter-composantes finies » = INDÉTERMINÉ ; **« 95 composantes » et « 95 communautés » confondus** | Base de d_topo de la loi H₀ (`S11:s526_graph_integration_DOC.md:26-31`) |
| **KL / JS divergence** | Kullback-Leibler ; Jensen-Shannon | §819 | Comparaison distributionnelle des signatures contextuelles | **`[Ac]`** — métrique secondaire | `S11:2026-07-12.md:129` |
| **Hellinger / Fisher-Rao / Čencov** | géométrie de l'information | axe M (T5/T6) | Tester une métrique portant la structure statistique | **`[Re]`** pour §334 (R²_H 0,877643) ; **L2 conservée** ; nuance : « Hellinger > L2 » sur 14-dim moderne | Séparation descriptive (`S11:2026-08-29.md:17` ; `S14:PORTEFEUILLE:121-123`) |
| **Loi de puissance H₀ (`d_lex ∝ d_topo^α`), α = 2/3** | projet (§318 ; publication §345 « affine ») | G3, axes L/M, re-fondations | Loi maîtresse sémantique↔topologie | **`[Rét]`** — reproduite bit-exactement (0,909139) mais **attachée à l'outillage v2xx-v3xx** ; **ne survit pas à la signature moderne (0,089)** ; **H₀′ analytique rejetée en OOS (0,068)** | **Instrument, plus fondement** (`S11:2026-09-08.md:58,313`) |
| **Morphologie / phonétique historique** : cognats, Snowball, règles de caractères, alignement phonétique | linguistique historique | §836-§843, ETYM-1/2, §884 | Mapper sans lexique ; valider les cognats | **`[Ac]`** opérationnelle (POR Snowball, ph→f) ; ETYM-3 non fait ; **Grimm/Verner/Grassmann seulement planifiés** | Remplacé par LaBSE (`S11:2026-07-13.md:150`) |
| **LaBSE (embeddings cross-lingues)** | Feng et al. | §884 | Mot inconnu → EN le plus proche → WordNet → V14 | **`[Ac]`** — 13/13 langues, 0 override | Phase 4 (`S11:2026-07-14.md:1361`) |
| **WordNet (supersenses), spaCy, NLTK** | Princeton / Explosion | §817, §863, §872, §887 | Bootstrap : mot→supersense→E-V14 ; features POS/dep/tense | **`[Rét]`** — « rétrogradés au rang de BOOTSTRAP : le long-term goal est que NIPADA fasse cette analyse avec son propre graphe + SAT-solver » | Absorbés par la projection analytique (`S11:2026-07-14.md:815`) |
| **Langages conteneurs (HTML comme langue)** | doctrine auteur | round 22 | HTML/XML = langues (généalogie, normes, patterns d'auteurs) | **`[Ac]`** — doctrine + module + 4 tests ; parser à affiner (profondeur 1165 aberrante) | Séparation conteneur / contenu (`S11:2026-09-08.md:595`) |
| **Phylogénétique culturelle / stemmatique** | Cavalli-Sforza ; Boyd-Richerson ; Lachmann (19e) | audit biblio. | Antécédent de la transmission par graphe | **`[Ac]`** reconnu ; « combinaison H₀ + KPZ + non-perte non trouvée » | Positionnement publication (`S11:2026-08-29.md:122` ; `S14:AUDIT:14`) |

---

## B.7 — Août 2026 (théories formelles)

**Périmètre** : `S14` — les sept documents `THEORIE_ALPHA_2_3*`, `THEORIE_FAISCEAUX_ET_FIBRATION_v0.3`,
`SPEC_EXPERIMENTALE_ALPHA_2_3`, `SPEC_R2_CORPUS_DIVERS`, `ANALYSE_INCOHERENCES_THEORIQUES` (21 avril),
`AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE` (29 août) — et `S11` fin août. Caractère propre de la période :
**« aucune exécution requise »** (`THEORIE_ALPHA_2_3_ET_PONTS_v0.1.md:4`) ; les documents sont rédigés
sans exécution de code (« hôte Termux »). La fiche `S14` classe ses 29 entrées en F1-F29 ; la
numérotation est reprise ci-dessous pour permettre le renvoi direct.

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **F1 — H₀′ : `d_lex ∝ d_topo^α`, α = 0,67** | aucune origine externe ; plateau 0,65-0,70 (§318, 22 mai), R² = 0,909139 (§334), graphe v35, 655 paires ; version fibration `d_FR(p_u,p_v) ≈ C·d_topo(u,v)^{2/3}` | 28 août, `v0.1:11` ; `v0.3:61` | Objet à expliquer (Prop. I), condition de cohérence de la fibration (Prop. III) ; **jamais critère de sortie** | **`[Rét]`** — la critique interne du 14/07 la dit « **hyperparamètre ajusté**, pas une prédiction théorique » ; aval L1 **INDÉTERMINÉ** (γ ≈ 0,18, intercept 0,074 ⇒ « pas de pur power-law sur la gamme »), L4 **INFIRMÉ** | Instrument historique (sept. 2026) (`S14:v0.1:11,12` ; `PORTEFEUILLE:115-118`) |
| **F2 — Classe d'universalité KPZ 1+1** | Kardar-Parisi-Zhang 1986 ; Huse-Henley 1985 ; Imbrie-Spencer 1988 ; Borodin-Corwin ; Seppäläinen | 28 août, `v0.1:36` → `v0.2:38-54` | Fournir le mécanisme (« pourquoi 2/3 et pas 1/2 ou 1 ») ; `1/α = 3/2 = z_KPZ` réinterprète la « dimension fractale ≈ 1,5 » ; `α_KPZ = 1/2`, `β = 1/3`, `z = 3/2`, `α_KPZ + z = 2` | **`[In]`** : **P** externe / **H** au transfert — établi « **à log près** » pour bruit indépendant, conjecturé universel ; aval L2 **INDÉTERMINÉ** (skew +0,387, γ_e ≈ 0,44) | « instrument » (`S14:v0.2:58-61` ; `S11:2026-08-29.md:13`) |
| **F3 — Polymère dirigé en milieu aléatoire, désordre *quenched*** | Huse-Henley 1985 ; Imbrie-Spencer 1988 ; Borodin-Corwin ; Seppäläinen ; Comets | 28 août, `v0.1:32` → `v0.2:30` | **Pont ontologique** : la transmission est *identifiée* à l'objet physique ; la sélectivité (le texte hérite, il ne moyenne pas) explique H > 1/2 | **`[In]`** : **P** (classe) / **H** (identification) ; limitations assumées : chemins pouvant zigzaguer malgré les arêtes dirigées §271, quenched vs annealed, VOPT hétérogène ; aval L3 **INDÉTERMINÉ** (α_local **croît** 0,11 → 0,26) | `S14:v0.2:28-32,132-134` |
| **F4 — fBm de paramètre de Hurst H = 2/3** | **aucun auteur cité** (Mandelbrot-van Ness absent) | 28 août, `v0.1:71` → `v0.2:91-103` | **Hypothèse rivale** au même exposant du second ordre par mécanisme gaussien mono-scaling ; spectre `S(f) ~ f^{1−2H} = f^{−β}`, β = 1/3 (« 1/3-rose ») | **`[In]`** — **T**, jamais départagé ; aval **INDÉTERMINÉ** | `S14:v0.2:91-101` |
| **F5 — Tracy-Widom GUE (le discriminateur décisif)** | Tracy & Widom, 1994 | 28 août, `v0.1:64` → `SPEC:70` | **Test décisif du mécanisme** (non de l'exposant) — seul test séparant deux formalismes donnant le même γ : « KPZ → TW GUE (asymétrie ≈ +0,29) ; fBm → gaussienne (asymétrie 0) » | **`[In]`** — **correction aval** : test **déplacé sur l'énergie**, résultat skew +0,387, γ_e ≈ 0,44 ; l'auto-test synthétique « KPZ » ne porte pas sur des données | `S14:PORTEFEUILLE:63,116` |
| **F6 — Multi-scaling / multi-fractalité** | propriété de classe, sans référence propre | 28 août, `v0.1:64` → `SPEC:73-77` | Second discriminateur du mécanisme : `⟨\|r\|^q⟩^{1/q}` constant en q (fBm) vs dépendant de q (KPZ) | **`[Ca]`** — **T**, non exécuté ; **aucun seuil de variation fixé** | `S14:SPEC:73-77` ; `§9.11` |
| **F7 — Simplexe Δ₁₃, compacité, nécessité de α < 1** | argument interne ; `Δ₁₃ = { p ∈ [0,1]¹⁴ \| Σ pᵢ = 1 }` | 28 août, `v0.1:81` → `:183` | **Contrainte** : `d_lex ≤ √2` entre atomes purs, donc α = 1 « impossible au-delà de d_topo ~ √2 » ; l'espace fini contient un univers infini de sens parce que la **combinatoire** explose tandis que les **distances** saturent | **`[Ac]`** — **P** (topologique) + **H** | Devient une prémisse du raisonnement α < 1 (`S14:v0.1:83,183-184`) |
| **F8 — Métrique de Fisher-Rao et théorème de Čencov** | Čencov, 1972 | 28 août, `v0.1:87` → `:101` | Métrique de d_lex et de la **fibre** ; orthogonalité « pourquoi 2/3 » (processus) / « comment mesurer » (Čencov) ; `d_FR(p,q) = 2·arccos(Σᵢ √(pᵢ qᵢ))` | **`[In]`** — **P** (théorème) / **T** (application) ; aval : `R²_H = 0,877643` < L2 ⇒ **L2 conservée** (M3) | `S14:v0.1:87,105-108` ; `PORTEFEUILLE:121-123` |
| **F9 — Hellinger** | géométrie de l'information | 28 août, `v0.1:94` → `SPEC:125-133` | **Implémentation calculable** de Fisher-Rao ; `d_H² = Σ(√pᵢ − √qᵢ)² = 2(1 − Σ√(pᵢqᵢ))` | **`[Re]`** pour §334 | Nuance aval : « Hellinger > L2 sur 14-dim » sur corpus moderne | `S14:SPEC:125-133` ; `PORTEFEUILLE:122` |
| **F10 — L2 (norme euclidienne)** | choix historique | 28 août, `v0.1:95` | **Repoussoir** : « non invariant sous reparamétrisation, sensible au choix de coordonnées » | **`[Ac]`** — **L2 conservée** contre Hellinger pour §334 | `S14:v0.1:95` |
| **F11 — Graphe de transmission, espace de base, d_topo VOPT** | calibration interne ; v35 = **1 753 nœuds, 19 951 arêtes** ; poids direct 0,01 · translation 0,01 · indirect 1,0 · other 1,8 | 28 août, `v0.1:26` → `v0.3:19` | **Espace de base** de la fibration ; objet **gelé** — d'où l'exclusion de H₀ de R2 | **`[Rét]`** — **M** ; aval **X** : « **0 paires inter-composantes finies (655 intra)** » | `S14:v0.3:19,63` ; `PORTEFEUILLE:119` |
| **F12 — Le préfaisceau F des signatures** | formalisme standard, **aucun auteur cité** | 28 août, `v0.3:25` → `:35` | « **Traduction formelle** », non métaphore, de « assembler des données locales compatibles en une donnée globale » ; `F(U) = ∏_{v ∈ U} F_v`, restrictions `ρ_{V→U}`, fibre `F_v = Δ₁₃` | **`[Ca]`** — **H formel** ; le document **refuse de conclure que c'est un faisceau** | H¹ seulement « **si** T7 confirme » (`S14:v0.3:21-40`) |
| **F13 — Recollement, obstruction H¹** | Čech sur le nerve, **sans définition de H¹** | 28 août, `v0.1:135` → `v0.3:85` | Donner un sens mathématique à la Fermeture : « toute extension locale viole la condition de recollement global — la section sémantique sur v35 est **extrémale** […] **obstruction de recollement (H¹ ≠ 0)** » | **`[In]`** — **H formel** non validé ; **X** (T7 non mesurable) ⇒ prédiction non falsifiée mais **privée de support empirique** | `S14:v0.3:85,134` ; `§9.10` |
| **F14 — Système local** | terminologie standard | 28 août, `v0.3:91-92` | À l'intérieur des 95 composantes, F est un **système local** | **`[Ca]`** | `S14:v0.3:91-92` |
| **F15 — Fibration métrique** | vocabulaire des submersions riemanniennes, **sans référence citée** | 28 août, `v0.1:123` → `v0.3:50-67` | Espace total `E = {(v, p_v)}`, projection `π : E → V` ; **fibre** en Fisher-Rao, **base** en `d_topo` ; H₀ = **loi de fibration** | **`[Ca]`** — **H**, question ouverte (L5 non mesurable) | `S14:v0.3:50-61` |
| **F16 — « Fibration à saturation »** | vocabulaire du projet | 28 août, `v0.3:67` | Une submersion classique vérifie `d_E² ≈ d_fibre² + d_base²` ; ici la relation est **fractionnaire** ⇒ « ce n'est pas une submersion standard » | **`[Ca]`** — vocabulaire déclaré **non nécessaire à la falsification** | `S14:v0.3:67,112` |
| **F17 — Fonctionnelle de cohérence J et descente discrète** | interne : `J(G) = 1 − R²(d_lex, d_topo(G))` | 28 août, `v0.1:150` → `v0.3:102-108` | Montrer que l'implémentation **est** une descente : sprint ISO §329-§334 greedy (Δ > +0,01), Fermeture = point critique, falsification = vérification du gradient | **`[Ac]`** — **M** ; la version **continue** (« descente géodésique le long de la courbure ») est un **programme ouvert** — **aucune courbure n'est jamais définie** | `S14:v0.3:102-108` ; `§2.22` (courbure = 2 occurrences, jamais définie) |
| **F18 — Théorème de Fermeture (section extrémale / point critique)** | interne (§334/§339, confirmé §366 et §527) | 28 août, `v0.1:133` → `v0.3:83-85` | **Contrainte** majeure : gèle v35, interdit la densification, exclut H₀ de R2 ; « toute modification non triviale dégrade ou laisse neutre R² (Δ ≤ +0,01) » | **`[In]`** — **M** ; « théorème » mais énoncé **empirique et local** (3 familles de perturbations, un graphe à un état), une perturbation **ayant amélioré** le R² dans la même fenêtre | Contrainte opérationnelle retenue (`S16:v2.0:112`) (`S14:v0.1:133,205` ; `§9.9`) |
| **F19 — Loi de Zipf et spectre de transmission** | Zipf, **non daté, sans référence** | 28 août, `v0.1:185` → `v0.2:103` | Analogie d'unification, hors du calcul de α ; la couche fréquence §703 (calibrée 0,05 → 0,138) = « distribution stationnaire du processus de transmission » ; « une hiérarchie parfaitement 1/f est le cas extrême β = 1 » | **`[Ca]`** — **H** auto-qualifiée « faible », non testée ; « prédiction faible » **sans méthode ni seuil** | `S14:v0.1:185` ; `v0.2:103` |
| **F20 — Résistance effective / commute time (alternative écartée)** | Condamin, Bénichou, Voituriez, 2007 | 28 août, `v0.1:72` → `:222` | Montrer que l'espace des explications a été balayé ; alternative **écartée par parcimonie** — « prédit `d_lex ~ d^{2−d_s}`… ne donne 2/3 qu'avec un choix ad hoc de dimension spectrale » | **`[Ab]`** — **H** écartée, argumentée mais non démontrée | `S14:v0.1:72,222` |
| **F21 — PCA et dimension effective transverse (validité du 1+1)** | Karl Pearson, 1901 | 28 août, `v0.2:131` | **Condition de validité** du modèle physique : KPZ 1+1 suppose **une seule** dimension transverse « active », or les signatures vivent dans Δ₁₃ (14 dim) | **`[Fa]`** — « **PC1 = 47,0 %** ⇒ **INFIRMÉ** — dimension transverse 1+1 non justifiée par la PCA du déplacement » : **seule prémisse interne du modèle KPZ explicitement tombée** | `S14:v0.2:131` ; `PORTEFEUILLE:72,120` |
| **F22 — Cartographie des 4 Éléments-Mères sur {2, 3, 5, 7}** | terminologie **Vaiśeṣika** (Dravya, Kriyā, Guṇa, Sambandha) ; « le pont proposé est **sémantique (fonction), pas étymologique** » | 28 août, `v0.1:164` → `:177` | Réaliser « un minimum de briques génère une complexité infinie » : **Nœud** (Dravya) → ÊTRE = 2 ; **Flux** (Kriyā) → ORIENTATION = 7 ; **Tension** (Guṇa) → DIFFÉRENCE = 3 ; **Lien** (Sambandha) → RAPPORT = 5 ; tension = gradient orienté → molécule 3×7 = 21 ; `ω_V14 = 13 082 547 408 856 533 030` ; molécules = produits (6 = EXISTENCE, 210 = INTÉGRATION) | **`[Ca]`** — **H**, classé dans les « propositions conceptuelles » ; **aucune prédiction falsifiable** : « ⚠️ **Ce mapping est une proposition à valider par l'auteur** » | `S14:v0.1:164-177,211` |
| **F23 — Reconstruction sans perte déterministe (DTP) et mesure WER** | interne : R2 teste « 6 couches → signatures V14 → DTP → beam search » ; référence 48/48 (0 % WER) | 28 août, `SPEC_R2:13` → `:15` | **Critère de sortie**, non H₀ : « le graphe v35 est gelé […]. La restitution, elle, n'a besoin d'aucun graphe — c'est exactement pourquoi elle est le critère de sortie et H₀ un instrument » | **`[Ac]`** — aval R2 ✅ 3 domaines : technique 18/18 (arXiv ar5iv), fiction EN 24/24, fiction FR 18/18, 0 % WER ; oral/presse absents ; R1 partiel (339 extraits EN) | **`[Rét]`** doctrinal en sept. : « contrôle de compilation ≠ restitution générative » (`S14:SPEC_R2:13-19` ; `S15:CTX:141`) |
| **F24 — Primitives sémantiques universelles (NSM)** | NSM (De Gruyter) ; **Vetulani 2025**, « Beyond Wierzbicka » | 29 août, `AUDIT:12` | Positionnement d'originalité | **`[Ac]`** bibliographique : ✅ **précédé** ; adjacent 2025 (frontières NSM par LLM, statistique ≠ déterministe) | `S14:AUDIT:12` |
| **F25 — Encodage arithmétique des concepts** | **Leibniz → Boole → Gödel** | 29 août, `AUDIT:13` | Positionnement | **`[Ac]`** bibliographique : ✅ **précédé** ; pas d'implémentation moderne complète trouvée | Boole = `Décoratif` (`S16:§2.7`) (`S14:AUDIT:13`) |
| **F26 — Transmission culturelle quantitative** | Cavalli-Sforza & Feldman 1981 ; Boyd & Richerson 1985 ; stemmatique (Lachmann, 19e) | 29 août, `AUDIT:14` | Positionnement | **`[Ac]`** : ✅ **précédé** (sans loi de puissance) | Antécédent reconnu (`S14:AUDIT:14` ; `S16:PORTEFEUILLE:170`) |
| **F27 — Similarité sémantique ↔ structure de graphe** | IEEE TKDE 2017 ; co-citation (2020, arXiv 2025) | 29 août, `AUDIT:15` | Positionnement | **`[Né]`** : ✅ **proche** — « corrélation, **pas loi de puissance avec exposant** » | `S14:AUDIT:15` |
| **F28 — Reconstruction sans perte déterministe (antériorité)** | arXiv 2510.15511 (10/2025) ; Delta Compression (Zenodo) | 29 août, `AUDIT:18` | Pendant bibliographique de F23 | **`[In]`** : ⚠️ **partiel — 2 travaux 2025 adjacents** | `S14:AUDIT:18` |
| **F29 — Implémentations « sémantique universelle »** | **symthaea-core** (Rust, HDC) | 29 août, `AUDIT:19` | Positionnement | **`[In]`** : ⚠️ **adjacent** (vectoriel ≠ atomique) | Examen à faire (`S14:AUDIT:19,37-40`) |
| **Verdict global d'originalité** | audit bibliographique systématique, 29 août | 29 août, `AUDIT:30-31` | Positionner la combinaison | **`[Ac]`** avec réserve : « les briques sont largement précédées […]. **La combinaison n'est pas trouvée** » ; règle « **jamais “nous sommes les premiers”** » ; « notre contribution est l'**application à la transmission culturelle**, pas la théorie » | Originalité **« plausible, non certifiée »** ; vérification des citations restant à faire (`S14:AUDIT:25,33,44` ; `§9.15`) |
| **Contrôle négatif B.7 — catégories, foncteurs, colimites** | — | 28 août | Recollement traité en préfaisceaux | **`[Ab]`** : **aucune occurrence** dans les 7 fichiers ; jamais en langage catégorique | `S14:§2.22` |
| **Contrôle négatif B.7 — connexion, holonomie, torsion** | — | 28 août | Transport parallèle | **`[Ab]`** : **aucune occurrence** ; « connexion » = « lien avec Zipf » | `S14:§2.22` |
| **Contrôle négatif B.7 — courbure** | — | 28 août | « Descente le long de la courbure » | **`[Ab]`** : **2 occurrences, citations du cadre**, aucune définition ni calcul | `S14:v0.1:158` ; `v0.3:112` |
| **Contrôle négatif B.7 — « graphe d'information »** | — | 28 août | — | **`[Ab]`** : **aucune occurrence** ; l'objet est le **graphe de transmission** (v35) | `S14:§2.22` |

---

## B.8 — Septembre 2026 (noyau)

**Périmètre** : `S15` (12 documents de `research/philosophy-theory/` et `research/docs/`, 29 août –
11 septembre 2026), `S16` (documents NIPADA, `DOCUMENT_DE_CONTEXTE_v2.0/v3.0`), et `S11` pour les
1er-10 septembre. **Bascule doctrinale du 9 septembre** : le « noyau » cesse d'être V14/DTP pour
devenir un **système formel** (langage de termes, unification, inférence, tri-état, fondations
mathématiques) ; V14 est reclassé en « vocabulaire candidat révisable » (`CTX:133-144`). Les statuts
finaux de cette section sont ceux du **13 septembre 2026**.

| Théorie / formalisme | Origine (auteur, date) | Entrée (date, §) | Fonction dans le projet | Statut final | Devenir |
|---|---|---|---|---|---|
| **Noyau = système formel** | doctrine du 9 sept. 2026 ; `ARCHITECTURE_NOYAU_NIPADA_v2.0.md` | 8-10 sept., `ARC2:22,41` ; `CTX:54-68` | « langage de termes, unification, inférence (résolution avec retour en arrière), réponse **tri-état** et fondations mathématiques » ; « **infère** ; ne décrit jamais » ; **cinq éléments** : termes « sans contenu linguistique ni historique », unification, tri-état, fondations, bibliothèque de certitudes | **`[Ac]`** **CANONIQUE** | « À NE PAS utiliser pour : un vocabulaire d'atomes, un graphe, un pipeline, un corpus » |
| **Autosuffisance axiomatique** | doctrine : « *chaque théorème du noyau se dérive des axiomes et règles admis, et de rien d'autre* » | 9 sept., `CTX:70-71,20,140` | Remplace « autosuffisance **ontologique** » ; « le mot “iso” au sens “**fermé sur ses règles**” » | **`[Ac]`** **CANONIQUE** ; **`[In]`** : G1 satisfaite alors que l'iso n'est **pas observable** (aveu Q3) — les tests portent sur la frontière, pas sur l'iso | T16 (tension non soldée) |
| **Incomplétude assumée (Gödel, indécidabilité)** | Gödel 1931 | 9 sept., `CTX:72-74,182-183` ; `VG:111-114` | « Assume explicitement […] qu'un système cohérent capable d'arithmétique ne contient pas toutes ses vérités […] **Toute revendication de complétude absolue est interdite** » ; « le noyau grandit par preuves, **jamais par décret** » (règle d'or 7) | **`[Ac]`** — **CONTRAINTE** fondatrice | `S15:§2.1` |
| **Tri-état (prouvé / réfuté / inconnu)** | doctrine ; Łukasiewicz 1920 ; code `answer_trit` | 9 sept., `CTX:62-63,98` ; `CERT:51-52` | « *inconnu* n'est pas un échec, c'est une **frontière épistémique** » ; « *Inconnu* ⇒ l'énoncé est une hypothèse NIPADA » ; tri-état **conservateur** inter-domaines | **`[Ac]`** **CANONIQUE** | `S15:§2.1` |
| **Certitude vs hypothèse ; universalité par domaine** | doctrine (règles d'or 4 et 7) | 9 sept., `ARC2:42-43` ; `VG:68-72` ; `CTX:66-68,178` | Certitude = « un énoncé **clos et démontré**, intégré au noyau avec provenance » ; hypothèse NIPADA = « énoncé non démontré, avec degré et statut » ; « Un axiome est un choix **explicite, minimal, versionné, auditable** […] **Rien n'entre sans preuve** » | **`[Ac]`** **CANONIQUE** ; **`[In]`** : T14 — certitudes hors `formalkernel` non migrées | `S15:§2.1` ; `§9 T14` |
| **NIPADA — couche descriptive / NIPADA — produit** | doctrine | 9 sept., `PRO:28-29` ; `CTX:112-113` | Description de la réalité observable : encyclopédie, graphes de métadonnées, corpus, transmissions, lexiques candidats, hypothèses ; « un énoncé se lit comme une requête ; sa réponse est une dérivation » | **`[Ac]`** **CANONIQUE** ; réserve : « reste à ancrer dans une **sémantique formelle** compositionnelle plutôt que dans des règles ad hoc » | `S15:§2.1` |
| **Logique trinaire Ł3 (moteur)** | Łukasiewicz 1920 ; **Słupecki 1936** (complétude fonctionnelle de {NOT, IMP}) | 9 sept., `ARC2:47` ; `VER:26` | « L'échelle **exacte** à trois valeurs du moteur (prouvé / inconnu / réfuté) » (≠ logique floue descriptive) ; opérateurs ∧ = min, ∨ = max, ¬x = 1−x ; degrés ∈ {0,½,1} ; `answer_trit` : **inconnu = ½ (espace NIPADA)** | **`[Ac]`** **CANONIQUE** | Słupecki « Constitutif (technique) » (`S15:§2.1`) |
| **Ł3 = axe orthogonal au flou** | doctrine **RÉSOLUE** | 9 sept., `VG:173-175` ; `ARC2:48` | « **Ł3** = statut logique […] **seule chose qui franchit le pont** ; **[0,1]** = degré de qualification (NIPADA seulement, **ne franchit jamais**). Une hypothèse porte les deux ; le noyau ne stocke jamais de degré » | **`[Ac]`** — RÉSOLU | Le pont Ł3↔flou est explicite dans le code, mode `lukasiewicz` (`S15:§2.1`) |
| **Les trois « flous » = un seul système ; le flou ne prouve jamais** | doctrine (action ouverte 2.6) | 9 sept., `ARC2:52-54` ; `VG:89-91` | « Les trois usages du flou (Zadeh descriptif / Ł3 moteur / poids du graphe) forment **un seul système de qualification** […] **aucun de ces usages ne génère ni ne prouve** » ; garde-fou : « **interdire aux degrés flous/statistiques d'entrer dans la preuve** » | **`[Ca]`** — action ouverte : recommandée puis seulement **réaffirmée** (T8) | `S15:§2.1` ; `§9 T8` |
| **CIC-lite (Calcul des Constructions Inductives allégé)** | Coq / `pi-forall` | `cic.py`, `cic_named.py`, `cic_checker.cpp`, `elaboration.py` | Substrat de confiance porteur de **termes de preuve** | **`[Ac]`** — **LIVRÉ, 3 checkers indépendants** ; univers **hiérarchisés** ; ∃ imprédicatif, Σ (η), Id/J, ℕ, Bool, List, Expr, W-types | ℝ, analyse, extraction certifiée (`S11:2026-09-10.md:14,54`) |
| **Types dépendants ; β/ι/δ/η** | Per Martin-Löf ; de Bruijn (notation, vérification) | 10 sept. | Représentation des preuves et des programmes | **`[Ac]`** — livré ; **défauts de sonorité trouvés 7 fois** par la validation croisée (subst d'indice, `infer(#i)`, `nf` non pleine, `eval` non ré-évaluant les ι-réductions, `eval(fst/snd)`, corps de définitions non vérifiés, indices de `listrec`/`erec`, `cic_named` non α-équivalent) | Réparés un à un (`S11:2026-09-10.md:14` ; `§9.23`) |
| **Curry-Howard / architecture LCF** | Curry 1934, Howard 1969 ; Lean/Isabelle/Coq | 9-10 sept., `VT:33,36-38` | Substrat et **modèle de confiance** | **`[Ac]`** **CONSTITUTIF** | `S15:§2.4` |
| **Réflexion / normalisation par évaluation (NBE)** | « reflection / NBE » (tactique de ring) | J1, J7 | Preuves **O(taille du terme)** au lieu de O(monômes²) | **`[Ac]`** partiel — **J1 TERMINÉ** (`norm_sound`, `prove_nat_reflect`) ; **J2/J7 bloqués par la performance** | Noyau rapide (J7) (`S11:2026-09-10.md:402`) |
| **W-types** | Per Martin-Löf | 10 sept., `ROADMAP_NOYAU_v1.0.md:104-110` | Type inductif général = arbres bien fondés ; socle des types inductifs | **`[Ac]`** — **CONSTITUTIF (livré)** | `S16:§2.2` |
| **Coupures de Dedekind ; suites de Cauchy** | Dedekind ; Cauchy | J3, J4 ; `ROADMAP_NOYAU_v1.0.md:73,78,85-90` | Construire ℝ et son ordre | **`[Ac]`** — **CONSTITUTIF (livré)** : type ℝ + ordre partiel + addition (4 axiomes) + `reel_complete` ; ℝ : ★₁ ; `+` = opération-théorème ; **trichotomie = négatif constructif** (non dérivable) | J4 analyse/topologie (`S16:§2.2` ; `S11:2026-09-10.md:702,1210`) |
| **Existentiel imprédicatif** | Coq (`ex`) | 10 sept., `ROADMAP_NOYAU_v1.0.md:84` | Requis par la complétude de ℝ | **`[Ac]`** — il faut Coq pour l'obtenir ; « B/E **recommandée**, C trop lourde » | `S16:§2.2` |
| **Setoïde (construction-quotient `z_eq`, `q_eq_setoid`)** | algèbre universelle ; construction-quotient | S4, J2, J3 | **Prouver** les lois plutôt que les axiomer | **`[Ac]`** — **ℤ groupe (4 lois) + anneau commutatif (5 lois) ; ℚ corps complet** ; « plus aucun axiome arithmétique non dérivé » | Étages sous ℝ (`S11:2026-09-10.md:209,650`) |
| **Structures algébriques : monoïde, groupe, anneau commutatif, corps** | algèbre universelle | 10 sept. | Étage algébrique du noyau | **`[Ac]`** — livré | `S11:2026-09-10.md:209` |
| **Mesure / probabilité comme STRUCTURES** | théorie de la mesure | S4 (`structures.py`) | `Mesure = Σ Espace. Σ mesurable. Σ μ. axiomes` ; `Probabilite = Σ m:Mesure. (m(tout)=1)` | **`[Ac]`** — « la probabilité est un **OBJET** du noyau » : **déclarées comme TYPES** | Séparation probabilité / flou (`S11:2026-09-10.md:211`) |
| **Extraction de programmes** | extraction (Coq) | J6 | Extraire le contenu calculatoire | **`[In]`** — **VALIDÉE (contre `nf`), pas CERTIFIÉE** | C/Rust/WASM (`S11:2026-09-10.md:1294`) |
| **Validation croisée N-vérificateurs indépendants** | interne (méthode) | 8-10 sept., rounds 1-58 | Trouver les défauts de sonorité du noyau | **`[Ac]`** — méthode validée : elle **a trouvé** les 7 défauts de sonorité ; « plaide pour la méthode mais laisse la période finir sur un noyau dont la sonorité vient d'être réparée plusieurs fois » | `§9.23` |
| **Many-sorted FOL** | logique du premier ordre multi-sortes | 9-10 sept., `CTX:76-78` | Cadrer le typage et l'ancrage | **`[Ac]`** comme cadre ; **`[In]`** : T12 — `sorts.py` **non branché**, alors que `base_unifiee()` ne « fonctionne » que parce que les domaines **ne s'unifient pas** entre eux | `S15:§2.4` ; `§9 T12` |
| **Horn / DCG ; sémantique formelle compositionnelle** | linguistique générative ; DCG ; Montague (antécédent) | P0, S3, `exploit_grammar.py` | Parsing ⇄ génération ; le texte devient une **forme logique typée** | **`[Ac]`** — opérationnelle : 48 % = **borne LEXICALE** (96 % dans le périmètre) ; **`[Rét]`** pour Horn seul (« RECHERCHE non fiable ») ; Montague = **référence bibliographique** | « la linguistique devient une exploitation TYPÉE » (`S11:2026-09-09.md:4` ; `S16:PORTEFEUILLE:174`) |
| **Nelson-Oppen (combinaison de théories)** | Nelson & Oppen | source secondaire (11/2026) | Combiner des logiques décidables | **`[Ca]`** — source secondaire, non implémentée | `S15:§` sources secondaires |
| **Décomposition de domaines** | analyse numérique / calcul parallèle | source secondaire | Partitionner un problème | **`[Ca]`** — source secondaire | `S15:§` sources secondaires |
| **HDC (hyperdimensional computing)** | Kanerva ; implémentations modernes | source secondaire — **symthaea-core** (Rust) | Représentations vectorielles de haute dimension | **`[Ca]`** — « adjacent (vectoriel ≠ atomique) » | `S14:AUDIT:19` ; `S16:§2.7` |
| **Injectivité des LLM** | arXiv 2510.15511 (10/2025) | source secondaire | Contraster avec la reconstruction déterministe | **`[Ca]`** — travail adjacent 2025 ; « distinguée explicitement de l'injectivité LLM » | `S14:AUDIT:18,33` |
| **Théorie des catégories / colimites (au noyau)** | Eilenberg-Mac Lane ; Lawvere | **absente** de `S14` ; présente en avril (Aufhebung = colimite) | — | **`[Ca]`** — **aucune occurrence** dans les 7 documents α = 2/3 ; le recollement est traité en préfaisceaux, la dialectique hégélienne en avril avait fourni la colimite | Contrôle négatif de `S14:§2.22` |
| **Gödel Machines** | Jürgen Schmidhuber | 9 sept., `INIT:10-15` | Solveurs **auto-référentiels** prouvant qu'une transformation de leur code est bénéfique ; modèle du « noyau [qui] évolue avec la science » | **`[Ca]`** — cadre de positionnement | `S15:§2.4` ; `S11:2026-08-29.md:21` |
| **Lean / mathlib & Metamath** | Leonardo de Moura ; Metamath | 9 sept., `INIT:21-26` | « **Corpus croissant de certitudes vérifiées par machine** », modèle de bibliothèque | **`[Ca]`** — candidat comparé B/E recommandé, C trop lourd ; usage **ponctuel** | `S15:§2.4` ; `S16:APPROCHE_NOYAU_REVERIFIEE_v1.0.md:20-23` |
| **Ruliad** | Stephen Wolfram | 9 sept., `INIT:27-29` | « Horizon conceptuel » | **`[Rét]`** — « **moins comme assise déductive certaine** » | `S15:§2.4` |
| **Régime descriptif R4 / « le monde »** | doctrine | 9-10 sept., `VG:176-177` | Fixer le partage noyau / NIPADA : « le monde » = *contenu*, « **pas un nom concurrent** » | **`[Ac]`** | `S15:§2.4` |
| **Langages conteneurs = langues (exigence d'universalité G3)** | doctrine auteur | 8 sept., `LANG:9-16` | Exigence d'universalité, **au niveau texte seulement** | **`[Ac]`** | `S15:§2.4` |
| **Reclassement des concepts hérités (V14, molécules, 9 dhātus, DTP, TrinarySAT, graphe v35, H₀, théorie α, « noyau iso », 0 % WER, « V14 immuable », Portes 1-5, métriques 2025)** | doctrine `CTX:126-144` (« le cœur de la révision ») | 9 sept. | Rétrograder l'héritage en exploitations | **`[Rét]`** pour l'ensemble : atomes V14 = « vocabulaire **candidat** révisable » ; encodage leibnizien = « choix d'implémentation […] **reste à vérifier** » ; 9 dhātus/DTP = « **implémentation historique** » (synthèse **gloutonne**, à redéfinir comme **dérivation logique**) ; TrinarySAT = **moteur de contraintes** ; graphe v35/ontowave (15 881 nœuds, 43 931 liens) = **NIPADA** ; théorie α/KPZ/Čencov/faisceaux = « **instruments facultatifs** […] **jamais critère** » ; « noyau iso » = **reformulé** ; 0 % WER = **contrôle de compilation** ≠ restitution générative ; « V14 immuable » = **abrogée** ; métriques 2025 = **non vérifiées par défaut** | `S15:§2.5` ; `S16:DOCUMENT_DE_CONTEXTE_v3.0.md:133-144` |
| **Vecteur moyen 14-dim** | interne | 9 sept., `QUEST:15` | Représenter un texte | **`[Fa]`** — **saturé** : « des phrases distinctes → signatures identiques » | `S15:§2.5` |
| **Projections analytiques (pont lexique → primitives candidates)** | interne, `ARC2:65` | 9 sept. | Relier lexique et primitives | **`[Rét]`** — rangées en **NIPADA** | `S15:§2.5` |
| **Pāṇini (Aṣṭādhyāyī) au noyau** | Pāṇini ; sous-termes SŪTRA, saṃjñā, paribhāṣā, pratyaya, sandhi | 27 oct. 2025 → 9 sept. 2026 | Fondation par analogie (2025) ; exploitation (2026) | **`[Rét]`** — « aucune tradition […] n'est constitutive : elles sont des **exploitations** » ; sous-termes **décoratifs** (« ⚠️ Partiel » / « ❌ À faire ») | « l'exploitation la plus structurante » (`S16:PANINI_PHILOSOPHY_ANALYSIS.md:9-14` ; `v3.0:48`) |
| **Leibniz (*characteristica universalis*, *calculus ratificinator*)** | Leibniz | 27 oct. 2025 → 9 sept. 2026 | Panini = « **héritier direct** » | **`[Rét]`** — « choix d'implémentation non requis par la théorie ; le fait que la projection l'utilise réellement **reste à vérifier** » ; T11 : ω_V14 « cœur leibnizien » (« il doit être réel, pas narratif ») → « optionnel » **sans** la vérification demandée | `S16:PORTEFEUILLE:168` ; `v3.0:134` ; `§9 T11` |
| **Euclide — théorème fondamental de l'arithmétique** | Euclide | — | Garant de l'irréductibilité des atomes | **`[Ac]`** — **constitutif de l'argument**, mais l'irréductibilité *arithmétique* ne prouve pas l'irréductibilité *sémantique* | `S16:NIPADA_VULGARISATION.md:58` |
| **Peano — arithmétique récursive décidable** | Giuseppe Peano | 10 sept., `ROADMAP_NOYAU_v1.0.md:14-20` | Bibliothèque de certitudes du noyau | **`[Ac]`** — **CONSTITUTIF (implémenté)** | `S16:v3.0:195` |
| **Prolog / Datalog / DCG (modèle opérationnel du noyau)** | Colmerauer, Kowalski | 9 sept., `REVISION_NOYAU_FORMEL_PROLOG_v1.0.md:1,56` | Unification, résolution, retour arrière | **`[Rét]`** — « Retenu mais dépassé » : « ne pas émuler Prolog naïvement » → noyau typé minimal | `S16:§2.2` |
| **Lean / Coq / HoTT / Isabelle-Metamath (prouveurs)** | de Moura ; Coq ; Voevodsky ; Isabelle | 9-10 sept., `ROADMAP_NOYAU_v1.0.md:84` | Prouveurs à kernel vérifié | **`[Ac]`** partiel : B/E **recommandée**, **C trop lourde** ; usage **ponctuel** de Coq (pour `ex` imprédicatif) | `S16:§2.2` |
| **Notion de « certitude » indexicale et sa portée** | doctrine | 9 sept., `CERT:100-102` | Énoncés vrais *sous ces prémisses* | **`[Ca]`** — **portée non formalisée**, sans sémantique de portée (T13) | `§9 T13` |
| **Unification et tri-état conservateur inter-domaines** | doctrine + code | 9-10 sept. | Unifier sans écraser les domaines | **`[Ac]`** ; **`[In]`** : « vrai si un domaine prouve, faux s'il réfute explicitement, sinon inconnu » — cohérent avec T12 (domaines qui ne s'unifient pas) | `S15:§2.1` |
| **Portes G1-G4 / G1-G5 (critère de sortie)** | doctrine ; `PORTEFEUILLE…v1.0.md:24-29` | 9 sept. | Critère de sortie du noyau | **`[In]`** — T7 : **G1-G4 recouvre deux systèmes** (« porte d'entrée » vs « G1-G5 critère de sortie ») ; G1 = « environnement restauré » **et** « intégrité et déductibilité » | `§9 T7` |
| **« Le noyau est questionnable »** | critique interne `QUEST:19` | 9 sept. | Rigueur « en partie **narrative** » | **`[In]`** — coexiste avec « noyau formel ✅ » (`CTX:194`), même date, sous un mot non désambiguïsé (T6) | `§9 T6` |
| **Corpus d'or / certitudes : 18 vs 42 ; 23 vs 27, 13 domaines** | interne | 9-10 sept. | Bibliothèque de certitudes | **`[In]`** — deux comptages non réconciliés (T3, T5) : « corpus d'or **18** documentées » vs **42** (36+6) en dépôt, même nom de fichier, même version v1 | `§9 T3, T5` |
| **Simplexe / compacité (repris)** | topologie | 10 sept. | Espace des signatures | **`[Ac]`** — hérité | `S11:2026-09-10.md` |
| **Théorie des catégories / colimites (comme outil)** | Eilenberg-Mac Lane ; Lawvere | 22 avr. (Aufhebung = colimite) → 10 sept. | Outil de recomposition | **`[Ca]`** — présent comme outil en avril, **jamais** mobilisé au noyau de septembre | Contrôle négatif `S14:§2.22` |
| **Déterminisme du pipeline** | doctrine | 9 sept., `QUEST:14,47-49` | Reproductibilité | **`[In]`** — T17 : contredit par la configuration du pipeline (`'en'` dégradé vs `'eng'`) ; axe « Stabilité d'abord » proposé mais **non réalisé** | `§9 T17` |

---

## B.9 — Théories introduites puis abandonnées sans laisser de trace

Entrées qui **n'apparaissent qu'une fois** et ne sont **jamais réutilisées** : ni implémentées, ni
testées, ni citées de nouveau. Le critère d'inclusion est strict — il faut une **mention unique**
vérifiée par recherche plein texte dans les fiches. Le statut est `[Ab]` (sorti du programme) ou
`[Né]` (mention dont l'effet n'a jamais été mesuré).

| Théorie / formalisme | Origine | Entrée | Mention unique | Statut | Pourquoi la trace s'arrête |
|---|---|---|---|---|---|
| **Périodicité de Bott** | Raoul Bott | 22 avr. 2026, §6 | `S2::239` | `[Ab]` | « Analogie : disparaît après §6 » — remplacée dès §10 par l'algèbre extérieure de Grassmann |
| **Plan de Fano, octonions** | Gino Fano | 22 avr. 2026, §6 | `S2::245` | `[Ab]` | « force-t-on une correspondance ? » — la question n'est jamais tranchée ; éclipsé par Grassmann |
| **Lemme de Löb / logique GL** | Martin Löb, 1955 ; Boolos | 22 avr. 2026, §30, §36 | `S2::1106`, `:1354` | `[Ab]` | Mentionné avec les « modèles de GL = arbres nipada », **jamais formalisé ni réutilisé** |
| **Logique linéaire de Girard** | Jean-Yves Girard, 1987 | 22 avr. 2026, §48 | `S2::1354` | `[Ab]` | « Girard non implémenté » — la seule mention du dépouillement |
| **Catastrophes de Thom** | René Thom, 1972 | 22 avr. 2026, §45 | `S2::1300` | `[Ab]` | « Analogie, jamais formalisée » ; reste une « question ouverte » que rien ne rouvre |
| **« It from bit »** | John Archibald Wheeler | 22 avr. 2026, §28, §68 | `S2::907-929` | `[Ab]` | Wheeler sert de « source de Ω » puis disparaît ; jamais mobilisé pour un test |
| **Base de Bell (tétralème comme base de Bell)** | John S. Bell | 22 avr. 2026, §28 | `S2::748-772` | `[Ab]` | Rapprochement Madhyamaka ↔ mécanique quantique, sans suite instrumentale |
| **Principe de Landauer (coût kT ln 2)** | Rolf Landauer | 22 avr. 2026, §28, §68 | `S2::907-929` | `[Ab]` | Mentionné comme borne physique de l'effacement ; aucune mesure, aucun retour |
| **Théorème de Löwenheim-Skolem** | Löwenheim 1915 ; Skolem 1920 | 22 avr. 2026, §33 | `S2::1031` | `[Né]` | « RETENU (partiel) » puis « stratégie corpus » : la stratégie n'est jamais décrite |
| **Théorème de Noether** | Emmy Noether | 18 févr. 2026, RFC | `S12:J/2026-02-18-hauru-session-atoms-abs.md:70-74` | `[Ab]` | « Convoqués dans une RFC, non implémentés » — aucune réapparition |
| **Rete / Datalog (chaînage)** | Charles Forgy (Rete) ; Datalog | 19 févr. 2026, axe NA-003 n°1 | `S12:J/2026-02-19-hauru-experiment-registry.md:207-209` | `[Ab]` | « Proposé » ; l'axe NA-003 n°1 ne ressort plus ; la lignée revient en septembre sous la forme Horn/Prolog — **mais le nom Rete/Datalog ne revient pas** |
| **Réseaux bayésiens (DAG causal)** | Judea Pearl | 19 févr. 2026, axe NA-003 n°2 | `S12:J/2026-02-19-hauru-experiment-registry.md:210-212` | `[Ab]` | « Proposé » ; aucune trace ultérieure de P(atome\|contexte) |
| **LDA / ETM, CRF, modèles de mélange** | Blei ; Lafferty ; Rosen-Zvi | 19 févr. 2026, axe NA-003 n°3 | `S12:J/2026-02-19-hauru-experiment-registry.md:213-215` | `[Ab]` | « Proposé » ; jamais implémenté ni même reconvoqué |
| **Fingerprinting audio « type Shazam »** | Shazam (Wang, 2003) | 13 nov. 2025 | `S12:J/2025-11-13-…:33-36` | `[Ab]` | Code fonctionnel (482 l.) mais **absent de tout registre** — l'audit de février 2026 le découvre comme un orphelin |
| **EBML / Matroska (comme formalism)** | spécification Matroska | 13 nov. 2025 | `S12:J/2025-11-13-…:21-22` | `[Ab]` | « Invisible dans le registre d'expérimentations jusqu'en février 2026 » ; plus jamais convoqué après |
| **HDF5 / Parquet / zstd** | The HDF Group ; Apache ; Facebook | jamais | `S12:§2` (absence constatée) | `[Ab]` | Jamais convoqués dans les 20 journaux ; CBOR envisagé puis abandonné aussi |
| **Analyse factorielle interculturelle (3 dimensions d'Osgood)** | Charles Osgood, 1957 | 22 avr. 2026, §17 | `S2::510` | `[Né]` | Utilisée comme « borne empirique » une seule fois ; « 20 cultures, ~70 % variance » n'est jamais réutilisé |
| **Weber-Fechner (loi psychophysique)** | Ernst Weber ; Gustav Fechner | 22 avr. 2026, §43 | `S2::1264-1272` | `[Né]` | Noyée dans le bloc Dehaene ; jamais isolée ni testée |
| **« Oxymores / zone d'antagonisme 0,3-0,5 »** | interne | 28 sept. 2025 | `S1:RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md:52-60,81` | `[Ab]` | « 85 % de potentiel revendiqué, sans corpus » ; la piste « IA émotionnelle » n'est jamais rouverte |
| **Comparaison notée de modèles concurrents** | interne (revue) | 7 sept. 2025, 28 sept. 2025 | `S1:2025-09-07.md` | `[Ab]` | Méthode d'arbitrage par note (9 modèles émotionnels, note 8,14/7,71/9,0) ; **abandonnée** comme méthode au profit des tests statistiques |
| **Couverture sémantique** | interne | 7 sept. 2025 | `ch1:265` | `[Ab]` | « Unité jamais définie ; abandonnée en avril 2026 » |
| **Contrôle de version DoltHub remote comme sauvegarde** | DoltHub | 18 févr. 2026 | `S12:J/2026-02-18-hauru-session-atoms-abs.md:114` | `[Né]` | Décidée le jour même où « pas besoin de backup DB » est écrit — deux décisions concurrentes, **aucune suite** |
| **Historique git comme source de datation `--since/--until`** | Git | 12 nov. 2025 | `S12:§9.7` | `[Né]` | Écart de décompte (24 revendiqués vs 26 comptés) jamais élucidé |
| **Alignement phonétique ETYM-3** | linguistique historique | 13-15 juil. 2026 | `S11:2026-07-14.md:54` | `[Ab]` | « ETYM-3 non fait » ; Grimm/Verner/**Grassmann** « seulement planifiés » — alors que Grassmann est par ailleurs une pièce fondatrice |
| **Bibliométrie / extraction de références (959 560 refs)** | interne | 7 juil. 2026 | `S10:07-07:937` | `[Ab]` | « Abandonnée sans suite » |
| **Valence verbale & prosodie sémantique** | interne | 7 juil. 2026 | `S10:07-07:1084` | `[Né]` | 450 entrées produites puis « ⬜ à faire » : jamais intégré |
| **UMAP / t-SNE** | McInnes ; van der Maaten & Hinton | 28 mai 2026, §372 | `S7:05-28:223` | `[Ab]` | « PLANIFIÉ » puis contourné (`--no-umap`) ; jamais exécuté |
| **Résistance effective / commute time** | Condamin, Bénichou, Voituriez, 2007 | 28 août 2026, F20 | `S14:v0.1:72,222` | `[Ab]` | Écartée **par parcimonie** ; « aucun [test] proposé contre KPZ » |
| **Connexion / holonomie / torsion** | géométrie différentielle | jamais | `S14:§2.22` | `[Ab]` | **Aucune occurrence** malgré la fibration : « transport parallèle jamais mobilisé » |
| **Courbure (au sens géométrique)** | Riemann | 28 août 2026 | `S14:v0.1:158`, `v0.3:112` | `[Ab]` | 2 occurrences = citations du cadre ; « aucune définition ni calcul » |
| **« Graphe d'information »** | — | jamais | `S14:§2.22` | `[Ab]` | **Aucune occurrence** ; l'objet est le graphe de **transmission** |
| **Plan de publication §339a (soumission 21 juin 2026)** | interne | 24 mai 2026 | `S7:05-24:11` vs `05-28:169` | `[Ab]` | Annulé par la décision §372 « Pas de publication pendant 2 mois » ; le plan §339d **n'est pas marqué annulé** |
| **Seuil de non-dégradation « ΔR² >= −0,01 » pour v225b** | interne | 2 mai 2026 | `S6:05-02:303` | `[Ab]` | « Aucun lot v225b n'apparaît dans le périmètre » |
| **Corpus v317 (rejeté)** | interne | 23 mai 2026 | `S7:05-23:65-68` | `[In]` | « REJETÉ (pas intégré au corpus de référence) » mais **conservé** « réutilisables avec graphe v24 » : un artefact rejeté reste disponible sans condition |
| **Graphe v21 (deux artefacts homonymes)** | interne | 21 mai 2026 | `S7:05-21:514` vs `:908` | `[In]` | §276 construit un v21 (23 915 arêtes, REJETÉ) ; §297b un **autre** v21 (23 285 arêtes, ACCEPTÉ) — le même identifiant désigne deux objets |
| **Graphe v36 / §527 densification** | interne | 4 juin 2026 | `S8:05:49` vs `:109` | `[Re]` | « ✅ ACCEPT v36 (amélioration validée) » (R² 0,010083 → 0,026946, « +168 % ») **puis** « ❌ REJETÉ » (R² 0,640187 vs 0,909139) : les deux sections coexistent sans annulation explicite |
| **« Artefact de surconnexion » (annulation de v15r)** | contrôle externe au périmètre | 6 mai 2026 | `S6:§9.12` | `[Fa]` | Le RECORD R²=0,8231 de §259 est **annulé comme mesure de progrès scientifique** ; le fichier du 5 mai n'en contient **aucun signe de doute** |
| **« Graphe V_OPT v8 »** | interne | 23 mai 2026, §339 | `S7:05-23:956` vs `05-22:840` | `[In]` | Dernier V_OPT **accepté** = v6 ; v7 rejeté/neutre deux fois ; **aucun v7 ni v8 accepté n'est documenté** |
| **Réseau DoltHub / fork du concept store** | DoltHub | 18 févr. 2026 | `S12:J/2026-02-16-…:18-21` | `[Ab]` | Le fork et la topologie cascade sont décrits puis la doctrine « le code EST la source de vérité » les rend sans objet |

---

## B.10 — Index des auteurs cités

Index **alphabétique**. `Période` = section(s) B.x où l'auteur entre dans le projet. `Statut` =
statut final (13 septembre 2026) au sens de la taxonomie. Les auteurs dont le projet n'atteste que le
**nom** — nœud de graphe, entrée biographique, mention de 200 caractères — portent `[Né]` avec la
mention « décoratif ».

| Auteur / courant | Période | Statut final | Fonction résiduelle |
|---|---|---|---|
| Abelson, Robert | B.2 | `[Né]` | Décoratif : nœud `reference_scientific`, 189 chars (`S8:03:2740`) |
| Aristote | B.4, B.8 | `[Ac]` | Quatre causes : lacune reconnue (CAUSALITÉ(195) ne capture que la cause efficiente) ; modus ponens → preuve CIC ; matériau de corpus V16 |
| Austin, John L. | B.2 | `[Ca]` | **Jamais nommé** : les « actes de parole » sont un cadre interne de 7 types ad hoc ; implémentés en couche 3 sans adossement (`S3:§2` ; `S8:04:203`) |
| Badiou, Alain | B.3 | `[Ac]` | Convergence Ω : ∅ = « exactement Ω » (`S2::1324`) |
| Barabási, Albert-László | B.4 | `[Ca]` | « Implicite, non nommée » : caps de degré (`S5:2026-04-30.md:161`) |
| Bateson, Gregory | B.3 | `[Ca]` | Différence qui fait une différence : `[Ac]` en avril, **absent** de `research/philosophy-theory/` en septembre (`S16:§2.8`) |
| Bell, John S. | B.3 | `[Ab]` | Base de Bell : mention unique (`S2::748-772`) — B.9 |
| Bennett, Charles H. | B.3 | `[Ac]` | Profondeur logique ≈ K(x) (`S2::1294`) |
| Bergson, Henri | B.3 | `[Ca]` | Durée : `[Ac]` en avril, **absent** en septembre |
| Berlin, Brent & Kay, Paul | B.3 | `[Ac]` | 11 couleurs basiques = « preuve empirique directe de primitives universelles » (`S2::899`) |
| Biber, Douglas | B.4 | `[Né]` | Dimension 1 « Informational Production » : seule mention (`S7:05-25:188`) |
| Boole, George | B.7 | `[Né]` | Généalogie « Leibniz → Boole → Gödel » : **décoratif** (`S14:AUDIT:13`) |
| Boltzmann, Ludwig | B.3 | `[Ac]` | Critères informationnels (`S2::1280`) |
| Bott, Raoul | B.3 | `[Ab]` | Périodicité : mention unique — B.9 |
| Boyd, Robert & Richerson, Peter | B.7 | `[Ac]` | Précédé : transmission culturelle quantitative (`S14:AUDIT:14`) |
| Brown, Tom (GPT-3) | B.1 | `[Ca]` | Référence conservée au cache, non exploitée |
| Bybee, Joan | B.4 | `[Ac]` | Typologie des modalités (avec Palmer) : opérationnelle, mais `définition_normative` (n=3) et `ordre_modale` (n=4) trop rares (`S3:25:689`) |
| Cauchy, Augustin-Louis | B.8 | `[Ac]` | Suites de Cauchy → ℝ (`S16:v3.0`) |
| Cavalli-Sforza, Luigi | B.7 | `[Ac]` | Précédé : transmission culturelle quantitative (`S14:AUDIT:14`) |
| Cayley, Arthur & Dickson, Leonard | B.3 | `[Fa]`→`[Rét]` | Borne à 8 falsifiée, puis analogie (`S2::225`) |
| Čencov, Nikolai | B.7 | `[In]` | Théorème d'unicité de Fisher : `R²_H = 0,877643` < L2 ⇒ L2 conservée (`S14:PORTEFEUILLE:121-123`) |
| Chomsky, Noam | B.1, B.3, B.6 | `[Rét]` | UG rejetée comme base (2025) ; Merge retenu (avril) ; pilier de reconstruction (juillet) ; « fournit la structure de l'exploitation, pas les axiomes » (sept.) |
| Church, Alonzo | B.3, B.5 | `[Ac]` | λ-calcul, Curry-Howard (`S2::958` ; `S8:01:976`) |
| Clifford, William K. | B.3 | `[Ac]` | Argument anti-Cayley-Dickson, non opérationnalisé (`S2::500`) |
| Cohen, Jacob | B.4 | `[Ac]` | κ = 0,340 « Fair » ; analyse de puissance Monte Carlo (`S4:2026-04-26.md:315`) |
| Colmerauer, Alain & Kowalski, Robert | B.8 | `[Rét]` | « Esprit Prolog » : unification/résolution rétrogradées à « RECHERCHE non fiable » (`S11:2026-09-09.md:97`) |
| Comets, Francis | B.7 | `[In]` | Polymère dirigé : classe P, identification H (`S14:AUDIT:17`) |
| Condamin, Bénichou, Voituriez | B.7 | `[Ab]` | Résistance effective écartée (F20) |
| Curry, Haskell | B.1, B.3, B.5, B.8 | `[Ac]` | Curry-Howard **constitutif** ; logique combinatoire active (`S8:01:976`) |
| Davidson, Donald | B.8 | `[Ac]` | Événements comme entités de première classe : spécification de l'atome ÉVÉNEMENT/CAUSALITÉ (`S16:PROPOSITION_EVOLUTION_V16.md:95`) |
| Dedekind, Richard | B.8 | `[Ac]` | Coupures → ℝ : **constitutif (livré)** ; trichotomie = négatif constructif (`S16:ROADMAP_NOYAU_v1.0.md:73`) |
| Dehaene, Stanislas | B.3 | `[Ac]` | Subitizing, ANS : contrainte d'adéquation, **sous-documenté** (`S16:v2.0:23`) |
| Deleuze, Gilles & Guattari, Félix | B.3 | `[Ac]` | Rhizome : « attaque absorbée » (`S2::1608`) |
| Delétang, Grégoire et al. | B.1 | `[Ca]` | Compression ↔ modélisation : référence conservée, non exploitée |
| Derrida, Jacques | B.3 | `[Fa]` | Différance : falsification partielle, résidu encodé (TRACE = 15i) (`S2::1009`) |
| Dijkstra, Edsger | B.4 | `[Ac]` | Plus court chemin par source : outil standard (`S5:2026-04-30.md:166`) |
| Eco, Umberto | B.3 | `[Ac]` | Sémiose illimitée, *intentio operis* (`S2::1695`) |
| Efron, Bradley | B.4 | `[Ac]` | Bootstrap IC₉₅ (`S4:2026-04-26.md:1093`) |
| Ekman, Paul | B.1 | `[Re]` | Modèles émotionnels concurrents : 8,14 contre 9,0 (`S1:…20250928.md:19`) |
| Euclide | B.8 | `[Ac]` | Théorème fondamental : garant de l'irréductibilité, avec réserve sémantique (`S16:NIPADA_VULGARISATION.md:58`) |
| Fano, Gino | B.3 | `[Ab]` | Plan de Fano : mention unique — B.9 |
| Fechner, Gustav | B.9 | `[Né]` | Weber-Fechner : mention unique (`S2::1264-1272`) |
| Fillmore, Charles | B.2 | `[Ca]` | Frame semantics : « mentionné seulement » ; **absent** de `research/philosophy-theory/` malgré V16 (`S16:§2.8`) |
| Firth, John R. | B.1, B.3, B.10 | `[Ac]` | Sémantique distributionnelle, collocations (`S2::1626-1642`) |
| Fisher, Ronald | B.4 | `[Ac]` | Test de permutation, puissance (`S4:2026-04-26.md:532`) |
| Floyd, Robert & Warshall, Stephen | B.4 | `[Ab]` | Plus courts chemins : « piège » puis « inutilisable » (`S4:2026-04-26.md:1823-1828`) |
| Floridi, Luciano | B.3 | `[Ac]` | Levels of abstraction (`S2::1538`) |
| Fodor, Jerry | B.2 | `[Né]` | Molécule TAXONOMIE : mentionné (`S8:01:723`) |
| Frege, Gottlob | B.3 | `[Ca]` | Sinn/Bedeutung : grille en avril ; **aucune généalogie analytique revendiquée** en septembre (`S16:§2.8`) |
| Girard, Jean-Yves | B.3 | `[Ab]` | Logique linéaire : mention unique — B.9 |
| Gödel, Kurt | B.1, B.3, B.8 | `[Ac]` | **CONSTITUTIF** : incomplétude assumée, numérotation ; « toute revendication de complétude absolue est interdite » |
| Grassmann, Hermann | B.3, B.5 | `[Ac]` | Algèbre extérieure : structure de référence, reprise comme fondation du trinaire (`S9:2026-06-28.md:404`) |
| Greimas, Algirdas J. | B.2 | `[Ca]` | Non référencé dans le registre avant l'audit (`S12:J/2026-02-19-hauru-experiment-registry.md:180-181`) |
| Halliday, M. A. K. | B.4 | `[Ac]` | Grammatical metaphor : **mobilisée et validée** (200/200) (`S7:05-25:187-188`) |
| Hameroff, Stuart | B.3 | `[Ac]` | Orch-OR, frontière de non-calculabilité (`S2::1503`) |
| Harris, Zellig | B.1, B.3 | `[Ac]` | Hypothèse distributionnelle (`S2::1626-1642`) |
| Hegel, Georg W. F. | B.3 | `[Ca]` | Aufhebung = colimite : outil en avril, **absent** en septembre |
| Heidegger, Martin | B.8 | `[Né]` | **Absent** : 0 occurrence (`S16:§2.3`) |
| Hjelmslev, Louis | B.8 | `[Né]` | **Absent** : 0 occurrence (`S16:§2.8`) |
| Hume, David | B.8 | `[Né]` | Matériau de corpus V16 (`S16:PREDICTION…:33-38`) |
| Hurwitz, Adolf | B.3, B.5 | `[Fa]`→`[Rét]` | Borne à 8 : falsifiée comme plafond algébrique, devenue plafond **empirique** (`S2::498`) |
| Husserl, Edmund | B.3 | `[Ca]` | Intentionnalité, Époché : source centrale en avril, **absente** en septembre |
| Ibn Rushd (Averroès) | B.8 | `[Né]` | Matériau de corpus V16 (`S16:PREDICTION…:33-38`) |
| Jackendoff, Ray | B.2, B.8 | `[Ac]` | LCS, primitifs conceptuels : 11/35 mappés ; spécification de V16, **précédé** (`S12:J/2026-02-19-hauru-v27-wsd-structural-ops.md:24-37`) |
| Jakobson, Roman | B.3, B.8 | `[Ac]` / `[In]` | « Premier nipada empiriquement validé » ; fonction phatique = contrainte d'adéquation ; 12 traits vs 4 axes non réconciliés |
| Jaynes, Edwin T. | B.3 | `[Ac]` | Maximum d'entropie = « fondement informationnel de la stratégie de Marx » (`S2::1479`) |
| Kanāda | B.3 | `[Ca]` | Vaiśeṣika, 7 padārthas ; **`[Ac]`** pour la cartographie des 4 Éléments-Mères (`S14:v0.1:164`) |
| Kant, Immanuel | B.3, B.8 | `[Fa]` | Catégories {2,3,5,7} × {±1,i} falsifiées ; survit « le 3e = synthèse » ; matériau de corpus V16 |
| Kardar, Parisi, Zhang | B.7 | `[In]` | Classe KPZ 1+1 : mécanisme transféré, `[In]` (`S14:v0.2:38-54`) |
| Kleene, Stephen | B.2, B.6 | `[Né]` | Fonctions récursives µ : « NEVER_ISO » ; entrée du graphe, **décoratif** en septembre (`S7:05-22:1299`) |
| Kolmogorov, Andrei | B.1, B.3, B.6 | `[Ac]` | Complexité, MDL : critère de vérité ; « sauve la fondation leibnizienne » (`S9:2026-06-28.md:385-419`) |
| Krippendorff, Klaus | B.4 | `[Re]` | Refusé explicitement (pertinent à 3+ annotateurs) (`S4:2026-04-26.md:315-321`) |
| Kruskal, Joseph | B.4 | `[Ac]` | Minimum Spanning Forest : chute 94 %, « MSF_max < random » (`S4:2026-04-26.md:1659-1661`) |
| Lachmann, Karl | B.7 | `[Ac]` | Stemmatique : précédé (`S14:AUDIT:14`) |
| Lakoff, George & Johnson, Mark | B.3, B.6 | `[Ac]` | Métaphores conceptuelles, schémas images ; **absent** de `research/philosophy-theory/` |
| Landauer, Rolf | B.3 | `[Ab]` | Coût kT ln 2 : mention unique — B.9 |
| Landis, J. Richard & Koch, Gary | B.4 | `[Ac]` | Échelle d'interprétation du κ (`S4:2026-04-26.md:315-321`) |
| Laozi | B.3 | `[Ca]` | Taoïsme : analogie, 1re source de Ω ; `[Ac]` comme contre-modèle de l'atome ÉVÉNEMENT |
| Lawvere, F. William | B.3 | `[Ac]` | Topos et classifieur Ω ; Aufhebung comme colimite (`S2::937`) |
| Leibniz, Gottfried W. | B.1, B.3, B.8 | `[Rét]` | « Héritier direct » revendiqué → « choix d'implémentation non requis par la théorie ; reste à vérifier » (T11 non soldé) |
| Lesk, Michael | B.2 | `[Ac]` | Algorithme de désambiguïsation via `pywsd` : COMPLET, puis bootstrap (`S8:04:181-197`) |
| Lévi-Strauss, Claude | B.3 | `[Ac]` | Mythèmes, 4 opérations mythémiques (`S2::1236`) |
| Levin, Beth (& Hovav) | B.2, B.8 | `[Né]`→`[Ac]` | Classes de Levin résiduelles ; alternances verbales = origine du vocabulaire de test (corpus 113 PDFs) |
| Lin, Jianhua | B.4 | `[Re]` | Jensen-Shannon : testée, non retenue (`S4:2026-04-26.md:738-745`) |
| Löb, Martin | B.3 | `[Ab]` | Logique GL : mention unique — B.9 |
| Löwenheim, Leopold & Skolem, Thoralf | B.3 | `[Né]` | Modèles non standard : « stratégie corpus » jamais décrite — B.9 |
| Luhmann, Niklas | B.3 | `[Ac]` | Systèmes sociaux, clôture opérationnelle (`S2::988-1003`) |
| Łukasiewicz, Jan | B.1, B.3, B.5, B.6, B.8 | `[Ac]` | **CONSTITUTIF** en septembre : « échelle exacte à trois valeurs » du noyau ; Ł3 = axe orthogonal au flou |
| MacQueen, James | B.4, B.5 | `[Ac]` | k-means : découverte des molécules (silhouettes 0,267 à 0,744) ; cohérence discursive (résultat négatif) |
| Maldacena, Juan | B.4 | `[Né]` | Dualités holographiques : **illustration** (`S3:25:1028`) |
| Mandelbrot, Benoît & van Ness | B.7 | `[In]` | fBm : **aucun auteur cité** dans la théorie (F4) |
| Mann, Henry & Whitney, Donald | B.4 | `[Né]` | Mann-Whitney U : jamais significatif (`S4:2026-04-26.md:449`) |
| Martin-Löf, Per | B.8 | `[Ac]` | W-types, types dépendants : **constitutif (livré)** |
| Marx, Karl | B.3, B.8 | `[Ac]` | Inversion matérialiste : fonde la stratégie empirique ; matériau de corpus V16 |
| Maturana, Humberto & Varela, Francisco | B.3 | `[Ac]` | Autopoïèse : « transformatifs » (`S2::988-1003`) |
| Matthiessen, Christian | B.4 | `[Ac]` | *Construing Experience through Meaning* (avec Halliday) (`S7:05-25:187-188`) |
| McCabe, Thomas | B.4 | `[Ac]` | Nombre cyclomatique μ_WEST 58 vs μ_EAST 8 (`S4:2026-04-26.md:1580`) |
| McLuhan, Marshall | B.3 | `[Rét]` | « Le medium est le message » : motivation **rhétorique**, absorbée par l'axe « qui » (`S3:24:324`) |
| Mel'čuk, Igor | B.1, B.2, B.5, B.6, B.8 | `[Ac]` | Fonctions lexicales : filiation revendiquée (2025) → **gold standard adopté** (RLF, 16/16 = 1,000, juin 2026) |
| Metzinger, Thomas | B.3 | `[Ac]` | MOI = 70i, PSM transparent (`S2::1517`) |
| Mikolov, Tomáš | B.1, B.3, B.6 | `[Ac]`→`[Re]` | Embeddings : référence puis distributionnel actif, puis **+13 %/+8 % WER** en juillet comme discriminateur |
| Miller, George | B.3, B.4 | `[Ac]` | 7 ± 2 : argument ; journal écrit « **Milner** » ; **homonymie** avec Miller (prédicateur) en septembre (`S16:§2.8`) |
| Montague, Richard | B.8 | `[Né]` | Antécédent daté pour le positionnement — **référence bibliographique** (`S16:PORTEFEUILLE:174`) |
| Morfessor | B.2 | `[Ca]` | Évolution recommandée du clustering orthographique : jamais adoptée (`S8:03:3431`) |
| Müller, Max | B.4, B.7 | `[Ac]` | *Sacred Books of the East* : « pont topologique transcivilisationnel », phénomène philologique réel (`S7:05-23:931`) |
| Nāgārjuna | B.3, B.8 | `[Ca]`→`[Ac]` | Madhyamaka : analogie, puis **seul contre-modèle explicite** de la causalité efficiente (« conditionnelle plutôt qu'efficiente ») |
| Nelson, Greg & Oppen, Derek | B.8 | `[Ca]` | Combinaison de théories : source secondaire non implémentée |
| Noether, Emmy | B.2 | `[Ab]` | Théorème de Noether : RFC, non implémenté — B.9 |
| Osgood, Charles | B.3 | `[Né]` | Analyse factorielle interculturelle : mention unique — B.9 |
| Palmer, Frank | B.4 | `[Ac]` | Typologie des modalités : opérationnelle (`S3:25:689`) |
| Panksepp, Jaak | B.1, B.2 | `[Ac]` | 7 systèmes émotionnels (2025) puis 8 axes (2026) ; « Miller 7±2 » revendiqué par réduction non discutée |
| Pāṇini | B.1, B.2, B.8 | `[Ac]`→`[Rét]` | Nom, primitives, opérateurs ; « l'exploitation la plus structurante » mais **non constitutif** ; sous-termes décoratifs |
| Peano, Giuseppe | B.8 | `[Ac]` | Arithmétique décidable : **constitutif (implémenté)** |
| Pearl, Judea | B.2 | `[Ab]` | Réseaux bayésiens : proposés, jamais repris — B.9 |
| Pearson, Karl | B.3, B.7 | `[Fa]`→`[Ca]` | PCA falsifiée et abandonnée (avril 2026) ; revient comme condition de validité du modèle KPZ, où **PC1 = 47,0 % ⇒ INFIRMÉ** (F21) |
| Peirce, Charles S. | B.3, B.8 | `[Ac]` | Théorème de Peirce (3 = minimum) ; sémiose = transmission → **CONTRAINTE D'ADÉQUATION**, fondation argumentative de V15-τ |
| Penrose, Roger | B.3, B.4 | `[Ac]` | *The Road to Reality* (1 099 p.) : **corpus-test central de V8_math** (0,822 puis 0,721) ; non-calculabilité = frontière |
| Platon | B.8 | `[Né]` | Matériau de corpus (Timée ★★) ; cas de falsification topologique (`S16:NIPADA_VULGARISATION.md:470`) |
| Popper, Karl | B.6 | `[Ac]` | Épistémologie de la provenance et falsifiabilité (`S10:07-01:723-732`) |
| Prigogine, Ilya | B.3 | `[Ac]` | Structures dissipatives, bifurcation (analogie) (`S2::1681`) |
| Pustejovsky, James | B.2, B.4, B.6 | `[Ac]`→`[Rét]` | Qualia (2026) ; **retiré du BEST35** (§333, mai) ; spécification de V16, **précédé** |
| Quillian, M. Ross | B.2 | `[Né]` | Réseaux sémantiques : nœud biographique, 226 chars (`S8:03:2739`) |
| Quine, Willard V. O. | B.3 | `[Fa]` | Indétermination de la traduction : falsification partielle (`S2::877`) |
| Ramsey, Frank | B.3, B.8 | `[In]` | R(3,3)=6, R(4,4)=18 : surexploité en avril ; **sous-documenté** en septembre (aucune thèse développée) |
| Reimers, Nils & Gurevych, Iryna | B.2, B.3 | `[Fa]` | MiniLM-L12-v2 : « retenu mais falsifié comme instrument » (cluster dense), puis réutilisé tel quel |
| Rissanen, Jorma | B.1 | `[Ca]` | MDL : référence conservée, non théorisée |
| Robinson, John Alan | B.6, B.8 | `[Rét]` | Résolution SLD : « RECHERCHE non fiable », le checker seul fait foi |
| Rosch, Eleanor | B.3 | `[Ac]` / `[Ca]` | Prototypes et niveaux de base `[Ac]` ; gradient `[Ca]` (différé) (`S2::891-901`) |
| Rousseeuw, Peter | B.5 | `[Ac]` | Score de silhouette (`S8:01:710`) |
| Rovelli, Carlo | B.3 | `[Rét]` | RQM/LQG : réduction à 2 primitives **rejetée** ; absent en septembre |
| Russell, Bertrand | B.3, B.8 | `[Né]` | Niveaux logiques `[Ac]` en avril ; **le Russell logicien est absent** en septembre — homonymie avec **Charles Taze Russell** (10 occurrences) |
| Salton, Gerard | B.6 | `[Ac]` | TF-IDF : 0,40→0,08 (`S9:2026-06-30.md:644-648`) |
| Saussure, Ferdinand de | B.3, B.5 | `[Ac]` / `[Né]` | Arbitraire du signe = **verdict fondamental** (juin) ; **absent** de `research/philosophy-theory/` malgré « Pāṇini fondateur du structuralisme formel » |
| Schank, Roger | B.2, B.5 | `[Né]` | Dépendances conceptuelles : nœud `reference_scientific`, **décoratif** (`S16:§2.5`) |
| Schmidhuber, Jürgen | B.8 | `[Ca]` | Gödel Machines : cadre de positionnement (`S15:INIT:10-15`) |
| Schönfinkel, Moses | B.3, B.5 | `[Re]`/`[Ac]` | SKI rejeté comme primitive (avril) ; logique combinatoire active (juin) |
| Searle, John | B.2 | `[Ca]` | **Jamais nommé** : actes de parole sans adossement (`S3:§2`) |
| Shannon, Claude | B.1, B.3, B.6 | `[Ac]`→`[In]` | Critères informationnels, JS/KL ; en août 2026, métriques écartées (« Shannon `[Re]` partiel ») ; instrument partiel/implanté (`S16:v2.0:141`) |
| Simondon, Gilbert | B.3 | `[Ac]` | Individuation, préindividuel, transduction : 8e source de Ω (`S2::1711`) |
| Słupecki, Jerzy | B.8 | `[Ac]` | Complétude fonctionnelle de {AND, OR, NOT, CONS} : **constitutif (technique)** (`S15:VER:26`) |
| Solomonoff, Ray | B.3 | `[Ac]` | « nipada **est** une théorie au sens de Solomonoff » — critère de vérité (`S2::1487`) |
| Spelke, Elizabeth | B.2 | `[Ac]` | Core knowledge : justifie CHOSE, AGENT, LIEU, MATIÈRE (`S12:J/2026-02-19-hauru-experiment-registry.md:387`) |
| Spencer-Brown, George | B.1, B.3, B.5 | `[Ac]` | **Théorie la plus structurante** du pivot ; reprise en juin comme « rasoir » ; **non revendiquée** dans `research/philosophy-theory/` en septembre |
| Spinoza, Baruch | B.3, B.8 | `[Ac]` | Substance, conatus : analogie forte ; matériau de corpus V16 |
| Tarde, Gabriel | B.3 | `[Ac]` | Imitation = propagation d'un encodage (`S2::1596`) |
| Tarski, Alfred | B.3 | `[Ac]` | Indéfinissabilité, stratification Ω ≻ ℂ* ≻ ℤ* : **décision résolutive** (`S2::1037`) |
| Tesnière, Lucien | B.2 | `[Ac]` | Arbres de dépendances (implicite) (`S8:04:143`) |
| Thom, René | B.3 | `[Ab]` | Catastrophes : mention unique — B.9 |
| Tracy, Craig & Widom, Harold | B.7 | `[In]` | TW GUE = discriminateur décisif : test déplacé sur l'énergie, résultat INDÉTERMINÉ (F5) |
| Troubetzkoy, Nikolai | B.3 | `[Ac]` | 3 types d'opposition, avec Jakobson (`S2::1157-1169`) |
| Uexküll, Jakob von | B.3, B.8 | `[Ac]` | Umwelt : protocole jamais exécuté (avril) ; **contrainte d'adéquation** et appui de V15-τ (septembre) |
| Vendler, Zeno | B.2, B.8 | `[Ac]` | Aspect : colonne de `semantic_predicates` ; spécification de l'atome ÉVÉNEMENT |
| Voevodsky, Vladimir | B.3, B.8 | `[Ca]` | HoTT : programme non construit ; candidat comparé C « trop lourd » |
| von Foerster, Heinz | B.3, B.5 | `[Ac]` | Cybernétique du 2d ordre : invariant d'architecture ; dimension D7 de ⊗ |
| Weber, Ernst | B.9 | `[Né]` | Weber-Fechner : mention unique (`S2::1264-1272`) |
| Wheeler, John A. | B.3 | `[Ab]` | « It from bit » : mention unique — B.9 |
| Whitehead, Alfred North | B.3, B.8 | `[Ca]` / `[Né]` | Processus whiteheadien `[Ac]` en avril ; **absent** en septembre ; Whitehead & Russell `[Ac]` pour la stratification |
| Wierzbicka, Anna | B.1, B.2, B.3, B.5, B.8 | `[Rét]` | NSM : base rejetée (2025), étalon, active (févr.), rétrogradée en molécules (avril), référence non implémentée (juin), **« reconnu, non adopté »** (sept.) ; **repoussoir** de V15-τ (l'absence de primitif du transfert *est* l'argument) |
| Wittgenstein, Ludwig | B.3, B.5 | `[Ac]`/`[Fa]` | *Tractatus* `[Ac]` ; *Investigations* falsification partielle ; **absent** en septembre |
| Wolfram, Stephen | B.8 | `[Rét]` | Ruliad : « horizon conceptuel […] moins comme assise déductive certaine » (`S15:INIT:27-29`) |
| Yoneda, Nobuo | B.3 | `[Ac]` | Lemme de Yoneda : produit de primes = adresse relationnelle (`S2::353`) |
| Zadeh, Lotfi | B.1, B.3, B.5, B.6, B.8 | `[Rét]` | Flou : socle des signatures (2025) → moteur moléculaire (mai) → **relégué à NIPADA** (juil.) → « ne prouve jamais » (sept.) ; « NEVER_ISO » |
| Zenon de Citium / stoïciens | B.8 | `[Né]` | Matériau de corpus (GRECO_LATIN_AXIAL, n = 52) (`S16:PREDICTION…:22,46`) |

---

## B.11 — Synthèse quantitative

### B.11.1 Comptage par statut et par période

Chaque entrée est comptée **une seule fois**, selon son statut **final** (13 septembre 2026). Les
entrées à statut composite (`[Ac]` → `[Rét]`, `[Fa]` → `[Rét]`) sont comptées sous le statut final ;
la marque d'entrée reste lisible dans la ligne elle-même. La colonne « dont statut modifié » compte
les entrées qui portent **au moins deux marques distinctes** — donc celles qui ont été jugées deux
fois, avec un verdict différent (c'est le cas, par exemple, de l'algèbre de Cayley-Dickson,
`[Fa]` puis `[Rét]`, ou de la loi H₀, `[Ac]` puis `[Rét]`).

| Période | Entrées | `[Ac]` | `[Re]` | `[Né]` | `[Fa]` | `[Rét]` | `[Ca]` | `[In]` | `[Ab]` | dont statut modifié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B.1 — Fondations (sept.–déc. 2025) | 32 | 19 | 3 | 0 | 1 | 0 | 8 | 1 | 0 | 14 |
| B.2 — Tournant lexicographique (févr.–avr. 2026) | 76 | 55 | 1 | 2 | 1 | 1 | 13 | 2 | 1 | 13 |
| B.3 — Le pivot (22 avril 2026) | 77 | 57 | 2 | 0 | 6 | 2 | 7 | 0 | 3 | 21 |
| B.4 — Avril–mai 2026 | 83 | 63 | 2 | 2 | 1 | 1 | 5 | 7 | 2 | 12 |
| B.5 — Mai–juin 2026 | 44 | 36 | 0 | 1 | 1 | 1 | 4 | 0 | 1 | 8 |
| B.6 — Juin–juillet 2026 | 37 | 23 | 4 | 0 | 0 | 5 | 2 | 2 | 1 | 3 |
| B.7 — Août 2026 | 34 | 8 | 1 | 1 | 1 | 2 | 7 | 9 | 5 | 1 |
| B.8 — Septembre 2026 | 50 | 28 | 0 | 0 | 1 | 6 | 10 | 5 | 0 | 5 |
| B.9 — Abandonnées sans trace | 39 | 0 | 1 | 6 | 1 | 0 | 0 | 3 | 28 | 0 |
| **Total** | **472** | **289** | **14** | **12** | **13** | **18** | **56** | **29** | **41** | **77** |

La colonne « dont statut modifié » n'est **pas** la somme des colonnes de statut : une entrée modifiée
est comptée une fois dans « Entrées », une fois dans la colonne de son statut final, et une fois dans
« dont statut modifié ».

### B.11.2 Comptage par statut, consolidé

| Marque | Sens | Entrées | Part | Périodes où la marque domine |
|---|---|---:|---:|---|
| `[Ac]` | Accepté | **289** | 61,2 % | B.1 à B.6, B.8 (toutes sauf B.7 et B.9) |
| `[Ca]` | Candidat | **56** | 11,9 % | B.2 (13) ; B.8 (10) ; B.1 (8) ; B.3 et B.7 (7 chacun) |
| `[Ab]` | Abandonné | **41** | 8,7 % | B.9 (28) ; B.7 (5) ; B.3 (3) |
| `[In]` | Indéterminé | **29** | 6,1 % | B.7 (9) ; B.4 (7) ; B.8 (5) |
| `[Rét]` | Rétrogradé | **18** | 3,8 % | B.8 (6) ; B.6 (5) |
| `[Re]` | Rejeté | **14** | 3,0 % | B.6 (4) ; B.1 (3) ; B.3, B.4 (2 chacun) |
| `[Fa]` | Falsifié | **13** | 2,8 % | B.3 (6) ; les six autres périodes : 0 ou 1 |
| `[Né]` | Neutre | **12** | 2,5 % | B.9 (6) ; B.2 et B.4 (2 chacun) |
| **Total** | | **472** | 100 % | |

### B.11.3 Dix observations factuelles

1. **Le projet accepte plus qu'il ne rejette, dans un rapport de 20,6 pour 1** (289 `[Ac]` contre 14
   `[Re]`). Cette asymétrie doit être lue avec l'avertissement du §B.0 : `[Ac]` signifie « franchit le
   seuil alors en vigueur », et ce seuil était souvent une simple revue interne (« note produite par le
   projet », `ch1:266`) ou une documentation de code (`S13:rdet:36-41`).
2. **La marque `[Fa]` est la plus rare de toutes (13 entrées, 2,8 %) et la plus concentrée** : six cas
   au seul pivot du 22 avril. C'est cohérent avec la règle de rédaction de l'ouvrage
   (`02-comment-lire.md:114`) : la falsification est un événement, pas un régime.
3. **L'effet de cliquet est un fait quantitatif de premier ordre** : 77 entrées sur 472 (**16,3 %**)
   portent une marque de période différente de leur marque finale, et le sens du changement est presque
   toujours descendant (vers `[Rét]`, `[Ab]` ou `[Fa]`). La seule remontée notable est le NSM
   (`[Re]` en 2025 → actif en février 2026 → `[Rét]` en septembre).
4. **L'abandon pur dépasse la rétrogradation dans les comptes globaux** (41 `[Ab]` contre 18 `[Rét]`),
   mais **la totalité vient de la seule section B.9** (28 `[Ab]` sur 39 entrées). Hors B.9, la
   rétrogradation (18) l'emporte largement sur l'abandon (13) : dans le corps du programme, le projet
   **conserve presque toujours l'objet en le déclassant** — « instrument facultatif », « candidat
   révisable », « bootstrap ». L'abandon pur est réservé aux mentions uniques.
5. **Le noyau de septembre repose sur 28 acceptations techniques sur 50 entrées** (CIC-lite livré avec
   trois checkers, ℤ/ℚ/ℝ construits, W-types, Dedekind, setoïdes), tandis que les énoncés **doctrinaux**
   de la même période portent `[Ca]` (les trois flous à unifier, portée des certitudes indexicales) ou
   `[In]` (autosuffisance axiomatique non observable, G1-G4 recouvrant deux systèmes, `sorts.py` non
   branché).
6. **Août 2026 est la seule période dont la marque dominante n'est pas `[Ac]`** : 8 `[Ac]` seulement
   sur 34 entrées, contre 7 `[Ca]`, 9 `[In]` et 5 `[Ab]`. C'est aussi, hors la section B.9, la période
   où le taux d'abandon est le plus élevé (14,7 %, contre 0 à 4,5 % dans toutes les autres). L'explication
   est documentée par la source elle-même : ces documents ont été rédigés « sans exécution de code »
   (`S14:v0.1:4`).
7. **Les théories les plus structurantes portent le plus de marques** : H₀ et Zadeh apparaissent dans
   six périodes, Leibniz, Łukasiewicz, Gödel, Pāṇini et Zipf dans cinq, Grassmann, Wierzbicka et
   Shannon dans quatre, Spencer-Brown, Mel'čuk et Chomsky dans trois — et chacune de ces entrées reçoit
   des marques différentes selon la période, signe qu'elle a été jugée plusieurs fois. Inversement, les
   39 entrées de B.9 n'ont **aucune** marque intermédiaire : leur abandon a été silencieux, non décidé.
8. **Le volume d'entrées par période culmine en B.4 (83)** puis décroît : 44 en B.5, 37 en B.6, 34 en
   B.7, 50 en B.8 (remontée due à l'appareil doctrinal et aux sources secondaires). Le rapport
   entrées/volume de texte décroît donc nettement après mai 2026 : à mesure que le projet se resserre,
   il convoque moins de théories et les discute plus longuement.
9. **La section B.9 (39 entrées) est un indicateur de gaspillage théorique** : 28 `[Ab]` et 6 `[Né]`
   sur 39, soit **87 %** d'entrées qui n'ont laissé aucune trace — mentions uniques dans des listes
   d'axes de recherche (NA-003 : Rete/Datalog, réseaux bayésiens, LDA/ETM, CRF), des analogies de
   section (Bott, Fano, Löb, Thom, Landauer, Wheeler) ou des livraisons d'ingénierie jamais enregistrées
   (fingerprinting audio, EBML, HDF5/Parquet/zstd).
10. **Le rapport entre théories externes et formalismes internes se renverse en cours de projet.** En
    B.1 et B.2, les entrées à auteur identifiable dominent (Pāṇini, Wierzbicka, Panksepp, Zipf,
    Snowball, voikko, OpenCC, DOLCE/BFO/SUMO) ; en B.3 à B.6, les protocoles internes dominent
    (V_OPT, channel-shuffle, node-label shuffle, ΔR² par nœud, ⊗, DTP, `PragmaticFormPOS`) ; en B.7-B.8,
    les théories externes reviennent massivement mais **presque toutes rétrogradées en instruments**
    (KPZ, Čencov, Fisher-Rao, Tracy-Widom, préfaisceaux, Gödel machines). Le registre mesure donc moins
    une accumulation de doctrine qu'un **aller-retour entre emprunt et outillage** : l'emprunt sert,
    puis l'outil est classé.

---

*Fin de l'Annexe B. Les renvois `fichier:ligne` sont résolus par l'Annexe A ; les comptages de
résultats empiriques sont en Annexe D ; les questions ouvertes recensées dans ce registre (T1-T19 de
`S15`, C1-C22 de `S7`, 9.1-9.16 de `S14`) sont reprises en Annexe F.*
