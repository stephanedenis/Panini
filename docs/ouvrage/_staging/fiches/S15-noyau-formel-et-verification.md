# FICHE — Fondation formelle du projet (« le noyau ») et sa vérification (2026-08-29 → 2026-09-11)

Périmètre : douze documents de doctrine du sous-module `research/`, plus `DOCUMENT_DE_CONTEXTE_v3.0.md`
et `ARCHITECTURE_NOYAU_NIPADA_v2.0.md` lus comme cibles de pointeurs et porteurs du **vocabulaire figé**.
Gabarit : `docs/ouvrage/_staging/README.md` (sections 0, 1, 2, 4, 5, 6, 7, 9, 10), la **section 2 étant
détaillée par notion**. Nature : **corpus doctrinal**, non journal de bord — aucun § de session, aucun
hash cité dans les textes. Abréviations : `CTX` = `DOCUMENT_DE_CONTEXTE_v3.0.md`, `VT` =
`VISION_TECHNIQUE_NOYAU_v1.0.md`, `VG` = `VISION_GREENFIELD_v1.0.md`, `PRO` =
`REVISION_NOYAU_FORMEL_PROLOG_v1.0.md`, `CERT` = `REVISION_FONDATIONS_CORE_CERTITUDES_v1.0.md`, `QUEST` =
`REVISION_FONDATIONS_NOYAU_QUESTIONNEMENTS_v1.0.md`, `VER` = `VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md`,
`REV` = `APPROCHE_NOYAU_REVERIFIEE_v1.0.md`, `ARC2` = `ARCHITECTURE_NOYAU_NIPADA_v2.0.md`, `ANA` =
`REVISION_MODELE_ANALYTIQUE_GENERATIF_v1.0.md`, `LANG` = `LANGAGES_CONTENEURS_v1.0.md`, `INIT` =
`RECHERCHE_INITIATIVES_NOYAU_DEDUCTIF_v1.0.md`.

---

## 0. Identité de session

| # | Fichier source (chemin exact) | Lignes | Date déclarée (≠ commit) |
|---|---|---:|---|
| 1 | `research/philosophy-theory/VISION_GREENFIELD_v1.0.md` | 203 | 09-09 ; commit `2130310db` (09-11) |
| 2 | `research/philosophy-theory/VISION_TECHNIQUE_NOYAU_v1.0.md` | 191 | 09-10 ; `4b6b5a3d0` |
| 3 | `research/philosophy-theory/REVISION_NOYAU_FORMEL_PROLOG_v1.0.md` | 64 | 09-09 ; `3d283071c` (09-10) |
| 4 | `research/philosophy-theory/REVISION_FONDATIONS_CORE_CERTITUDES_v1.0.md` | 108 | 09-09 ; `3d283071c` (09-10) |
| 5 | `research/philosophy-theory/REVISION_FONDATIONS_NOYAU_QUESTIONNEMENTS_v1.0.md` | 70 | 09-09 ; `246cab2c9` |
| 6 | `research/philosophy-theory/REVISION_MODELE_ANALYTIQUE_GENERATIF_v1.0.md` | 62 | 09-08 ; `20822e2a0` |
| 7 | `research/philosophy-theory/VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md` | 62 | **08-29** (+ note 09-09) ; `282b01c8c` (09-10) |
| 8 | `research/philosophy-theory/APPROCHE_NOYAU_REVERIFIEE_v1.0.md` | 55 | 09-09 ; `1adbbd44d` |
| 9 | `research/philosophy-theory/LANGAGES_CONTENEURS_v1.0.md` | 41 | 09-08 ; `f0dc53469` (09-09) |
| 10 | `research/philosophy-theory/RECHERCHE_INITIATIVES_NOYAU_DEDUCTIF_v1.0.md` | 76 | 09-09 ; `288667e8d` |
| 11 | `research/docs/ARCHITECTURE_NOYAU_NIPADA_v1.0.md` | 52 | 09-08 ; `3d283071c` (09-10) |
| 12 | `research/docs/ETUDE_PROJET_PARENT_v1.0.md` | 51 | **08-29** ; `df5af9595` |

Total dépouillé : **1 035 lignes** ; §6 recoupé sur le dépôt vivant (`src/nipada/formalkernel/`,
`nipada/falsification/`, `tests/formal/`).

**Datation.** Plage réelle **2026-08-29 → 2026-09-11** (non 09-08→09-10) : `VER:10` et `ETUDE_PROJET_PARENT_v1.0.md:51` sont datés du 29/08 ; les douze documents ne sont **pas** commités à leur date déclarée (commits du 08 au **11/09**). `VER` est datée d'un hôte dégradé (« hôte Termux, **aucune exécution Python** », `:10`) et porte une **note de cohérence du 09-09** (`:3-8`) qui la **désinvestit de la définition du noyau** : « elle ne définit plus le noyau […] ces artefacts sont des **instanciations candidates** ». `ANA` (08/09) précède la bascule « noyau formel » du 09/09 tout en étant reprise comme doctrine courante (`CTX:226`).

**Commits cités : 0** dans le texte des douze documents (renvois par `fichier:ligne` uniquement) ;
**9 hashes réels distincts** couvrent ces chemins : `2130310db`, `4b6b5a3d0`, `3d283071c`×3, `246cab2c9`,
`20822e2a0`, `282b01c8c`, `1adbbd44d`, `f0dc53469`, `288667e8d`, `df5af9595`.

---

## 1. Fil chronologique dense

| § | Intent | Décision / résultat chiffré | Verdict | Commit |
|---|---|---|---|---|
| M1 (08-29) | Vérifier les fondations telles que définies alors (V14, graphe, Ł3, TrinarySAT, DTP), jugement **binaire** contre code + artefacts, **sans exécution Python** | V14 = **3 définitions identiques** (`nipada_cli.py:19`, `compiler/__init__.py:156`, `dhatu_token_program.py:48`) ✅ ; graphe **15 881 nœuds / 43 931 liens** (+ 10 722 edges d'ancrage) ✅ ; Ł3 formel ✅ (complétude fonctionnelle Słupecki 1936) ; **ω_V14 = 13 082 547 408 856 533 030** 🟡 ; invariants round8/Zadeh 🟡 ; **DISCREPANCE** : « le pipeline E2E qui produit les 48/48 n'utilise **pas** le SAT trinaire (compile glouton) » (`:28`, `:46`) ; trois « flous » non unifiés (`:40`) | ✅/🟡/❌ ; action 1.6 : « (a) brancher TrinarySAT […] car le critère de sortie exige **le calcul, pas l'heuristique** » (`:52-55`) | `282b01c8c` |
| M2 (09-08) | Opposer au « modèle probabiliste apparenté à des chaînes de Markov » un « **modèle analytique […] ancré dans la linguistique générative** » (verbatim `:5-7`) | Audit : G1-G4 = « OK **instrument** » ; axe L = « 🟡 instrument à **reléguer** » ; R1/R2 = « ❌ **markovien de surface** » ; H₀′ = « ❌ voie statistique » ; « La loi (si elle existe) n'est qu'un **instrument** » (`:19`) ; flou « **en décoration d'un squelette analytique** » (`:22-24`) ; conteneurs = langues ; parent = **~160 Mo, 541 commits, 2025-09-07 → 2026-07-26** ; **PAT `ghp_…` en clair → à révoquer** | DOCTRINE + alerte sécurité | `20822e2a0`, `f0dc53469`, `df5af9595` |
| M3 (09-09) | Verbatim : « On doit plus partir de fondations mathématiques universelles que de les exploiter. Le noyau doit être plus proche du Prolog […] qu'un modèle d'universaux linguistiques empirique teinté d'histoire » (`PRO:3-6`) | Noyau = **système formel** ; sens = **forme logique + dérivation** ; V14 & couches = « **candidats d'application** […] **jamais constitutifs** » (`PRO:15`) ; Ł3/TrinarySAT = « l'**API centrale du noyau** (moteur), pas des annexes » (`:30-31`) ; DTP → « **dérivation logique** (programme = preuve) » (`:49`) ; **V14 « immuable » devient révisable** (`:43-44`) ; Q1-Q6 sans réponse (`QUEST:6`) ; « **E. Hybride recommandé** », mais « les décisions D1-D3 […] restent ouvertes » (`REV:23`, `:55`) ; noyau unifié = **27 certitudes / 13 domaines** (`CERT:57-58`) | DÉCISION DE FONDEMENT + REMISE EN QUESTION OUVERTE | `3d283071c`, `246cab2c9`, `1adbbd44d`, `288667e8d` |
| M4 (09-10→11) | « Les trois points ouverts au jour 1 ne sont pas des arbitrages : ce sont des **résolutions techniques** » (`VG:165-167`) ; « **Le noyau est une spécification, pas un programme** » (`VT:15-16`) | Livrés : substrat CIC-lite (Π, ℕ, `=`, `Σ`, β/ι/δ ; `cic.py` « ~600 lignes », **21 tests**) ; sérialisation canonique + **SHA-256** ; corpus d'or **18 (13+5)** + checker indépendant `cic_named.py` ; élaboration Horn→CIC **13/13** ; checker C++ reproduisant **27 verdicts** ; durcissement (**hiérarchie d'univers**, ⊥/⊤, égalité en termes, `nat_ind`, commutativité de l'addition) — **12 théorèmes par les TROIS checkers** | LIVRÉ / DÉMONTRÉ | `4b6b5a3d0`, `2130310db` |

---

## 2. Registre des théories — détaillé par notion

### 2.1 Notions constitutives (vocabulaire figé)

| Notion | Définition (recopiée) | Source |
|---|---|---|
| **noyau** | « **système formel** : langage de termes, unification, inférence (résolution avec retour en arrière), réponse **tri-état** (prouvé / réfuté / inconnu) et fondations mathématiques (égalité, ordre, arithmétique, composition) » ; « **infère** ; ne décrit jamais » ; certitudes = « énoncés **clos et démontrés** » avec provenance ; **cinq éléments** : termes « sans contenu linguistique ni historique », unification, tri-état, fondations, bibliothèque de certitudes. « À NE PAS utiliser pour : un vocabulaire d'atomes, un graphe, un pipeline, un corpus » | `ARC2:22`, `:41` ; `CTX:54-68` — **CANONIQUE** |
| **autosuffisance axiomatique** | « *chaque théorème du noyau se dérive des axiomes et règles admis, et de rien d'autre* » ; « le mot "iso" au sens "**fermé sur ses règles**" » — remplace « autosuffisance **ontologique** » | `CTX:70-71`, `:20`, `:140` — **CANONIQUE** |
| **incomplétude assumée** | « assume explicitement (Gödel, indécidabilité) qu'un système cohérent capable d'arithmétique ne contient pas toutes ses vérités […] **Toute revendication de complétude absolue est interdite** » ; « le noyau grandit par preuves, **jamais par décret** » (règle d'or 7) | `CTX:72-74`, `:182-183` ; `VG:111-114` — **CONTRAINTE** |
| **tri-état** | « *prouvé*, *réfuté* (négation explicitement démontrée), *inconnu* — l'inconnu n'est pas un échec, c'est une **frontière épistémique** » ; « *Inconnu* ⇒ l'énoncé est une hypothèse NIPADA » ; code : « tri-état **conservateur** inter-domaines (vrai si un domaine prouve, faux s'il réfute explicitement, sinon inconnu) » | `CTX:62-63`, `:98` ; `CERT:51-52` — **CANONIQUE** |
| **certitude** vs **hypothèse** ; **universalité par domaine** | certitude = « un énoncé **clos et démontré**, intégré au noyau avec provenance » ; hypothèse (NIPADA) = « un énoncé non démontré, avec degré et statut (*open*, promu, réfuté) » ; « Un axiome est un choix **explicite, minimal, versionné, auditable** […] **Rien n'entre sans preuve** » ; « **Toute certitude démontrée, quel que soit son domaine, est intégrée au noyau** avec sa provenance : c'est un théorème, pas une donnée locale » (règle d'or 4) | `ARC2:42-43` ; `VG:68-72` ; `CTX:66-68`, `:178` — **CANONIQUE / RÈGLE D'OR** |
| **NIPADA — couche descriptive** / **NIPADA — produit** | couche descriptive = « **description de la réalité observable** : encyclopédie, graphes de métadonnées, corpus, transmissions, lexiques candidats, hypothèses et degrés » ; « **décrit** ce que le noyau ne peut inférer, et fournit les **prémisses** (tracées) » ; produit = « **noyau + couche descriptive**, testable ensemble » | `ARC2:23-24`, `:44` — **CANONIQUE** |
| **versionnement couplé** | « on teste le couple **Kᵢ + NIPADAᵢ**, jamais un noyau seul (les corpus signés sont des versions de la couche descriptive) » | `ARC2:34-35` — **CANONIQUE** (critère (iv)) |
| **instanciation candidate** | « un artefact d'implémentation **révisable** (atomes V14, dhātus, DTP, projections, graphes) » ; jamais « le noyau, une fondation » | `ARC2:49` — **CANONIQUE** (renversement vs index v1.0 `:11-12`) |
| **instrument** | « une mesure ou un cadre statistique exploratoire (R², H₀, distances) » ; jamais « un critère, une preuve » ; règle d'or 5 : « **Pas de statistique comme fondement** » | `ARC2:50` ; `CTX:179` — **CANONIQUE** |
| **dérivation / preuve** | « l'unité de sens et de réponse du noyau » ; jamais « une similarité, une corrélation, un score » ; règle d'or 1 : « **Le sens est la dérivation** » | `ARC2:46` ; `CTX:174` — **CANONIQUE** |
| **promotion conjecture → certitude** | « une conjecture NIPADA **dérivée** dans le noyau devient une certitude du noyau, avec sa trace de preuve. **Sans dérivation, elle reste hypothèse.** » (seul chemin d'entrée) | `CTX:99-100` ; `VG:98-100` — **CANONIQUE** |
| **réfutation seulement sur négation exprimée** | « uniquement si la négation est **exprimée** (fait négatif admis) ou **décidable** par normalisation — **jamais « faux par défaut »** » ; `decider_negation` n'accepte une réfutation qu'avec « lemme négatif tracé » | `CTX:101-102` ; `CERT:45-46` — **CANONIQUE** |
| **ancrage** | « un fait du monde n'entre dans le noyau que traduit dans son langage (typé, désambiguïsé). Cette traduction est la **grammaire** » | `VG:102-103` — **CANONIQUE** |
| **les deux étages / le pont** ; **générativité** | « **Étage 0 — le noyau** […] **Étage 1 — le monde** : des **faits relatés**, falsifiables […] Le pont n'est pas une fusion : c'est un **protocole** » ; gestes : Question (tri-état) → Promotion → Réfutation → Ancrage → Versionnement couplé ; « un savoir doit pouvoir être **reconstruit** par les opérateurs du langage […] **non recopié** » | `VG:15-24`, `:97-105`, `:42-43` ; `CTX:96-106` — **VISION / CANONIQUE** |

### 2.2 Stratification du noyau : substrat / surface / élaboration

| Notion | Définition (recopiée) | Source / fiabilité |
|---|---|---|
| **substrat de confiance (CIC-lite)** | « un **noyau dépendant minimal (CIC-lite)** : un jugement de typage `Γ ⊢ t : A` + la conversion β/ι. La sonorité est un **théorème connu sur un système standard** » ; livré (Π, ℕ, `=`, `Σ`, β/ι/δ ; « ~600 lignes », **21 tests**) | `VT:33`, `:137-139` — **fiable** (spec, audité) |
| **surface de déduction** | « **FOL many-sorted + égalité + récursion structurelle + clauses de Horn + DCG** — l'esprit Prolog » ; la surface « **s'élabore** vers le substrat » ; « les automatismes sont non fiables, le noyau est le seul point de confiance » | `VT:34-38` — non fiable |
| **stratification ≠ choix** ; **élaboration** | « Fondation = *stratification, pas un choix* » ; les trois décisions sont « trois *faux choix* » (`VT:26` ; `VG:169-172`) ; « **Élaboration (non fiable)** : recherche SLD → termes de preuve » (`VT:63-64`) | RÉSOLU / non fiable |
| **spec, pas code** ; **règle de placement** | « Le CIC-lite est écrit en **notation neutre** — grammaire de termes (de Bruijn) + règles d'inférence — **pas en code** […] **Aucun langage n'y figure** » ; « Tout ce qui est coûteux est **non fiable, donc libre** » (SLD, backtracking, Horn→CIC, DCG, normalisation ; GPU/FPGA) ; « Un bug y produit un *mauvais terme*, que le noyau **rejette** — **jamais un faux théorème** » | `VT:88-90`, `:110-115` — SPEC / RÈGLE |
| **typage many-sorted** | « **noyau many-sorted simple** (calcul typé complet = piste ultérieure **non engagée**) » ; « Orientation recommandée (documentée, **décision ouverte**) : un **noyau logique typé minimal** […] avec un **kernel de vérification auditable** » ; option B « style Isabelle/Metamath — sonore, auditable, extensible » ; **lacune** : « le checker re-vérifie chaque dérivation […] mais **ne vérifie pas encore les sortes** (`sorts.py`) », lequel reste « **typage de surface, pas du substrat** » | `CTX:76-78` ; `REV:20` ; `VG:154` ; `VT:169` — DÉCISION OUVERTE + LACUNE |
| **kernel auditable** | « d'où la nécessité d'un **kernel de vérification auditable**, pas d'un moteur "qui sait tout" » ; « **fonction pure, totale, déterministe** : `check : (contexte, terme, type) → { ok, ko }` — sans I/O, sans aléa, sans astuce d'hôte » | `VG:115-117` ; `VT:98-102` — SPEC |
| **preuves = artefacts portables** ; **N implémentations, validation croisée** | sérialisation **canonique** (de Bruijn, forme normale) + **empreinte de contenu** ; « re-vérifiable octet-pour-octet par le checker Rust, C++ ou le circuit FPGA » ; « La certitude **transporte sa preuve comme donnée** » ; « **Robustesse = elles acceptent/rejettent exactement les mêmes artefacts** sur un **corpus d'or** » ; « **le noyau n'a jamais été dans un langage** » | `VT:92-95`, `:104-108` — LIVRÉ / DÉMONTRÉ (C++) |
| **Curry-Howard des certitudes** | `eq` → `Id A x y` ; `sum`/`prod` → fonctions inductives dont les équations « deviennent la **ι-réduction** » ; `divides(d,n)` → **paire dépendante** `Σ q, prod d q = n` ; syllogisme/modus ponens → **composition de fonctions** (`(P→Q)→(Q→R)→(P→R)` *est* la composition) ; `less` → **prédicat inductif** `ℕ→ℕ→Prop` ; **tri-état** → statut Ł3, **hors du substrat** | `VT:121-131` — VALIDÉ (13/13) |

### 2.3 Moteur d'inférence : unification, Prolog/SLD, DCG, Ł3

| Notion | Définition (recopiée) | Source / statut |
|---|---|---|
| **unification** | « l'unification (avec contrôle d'occurrence) est le **geste primitif**. Elle remplace toute notion de "distance sémantique" : deux structures égales se superposent, deux structures différentes se distinguent — c'est tout. » | `VG:46-48` ; `PRO:23-25` — CANONIQUE |
| **Prolog / SLD / résolution avec retour arrière** ; **sa limite** | « l'inférence (et la génération) = recherche dans un espace de dérivations — **déterministe en tant que système, sans probabilités** » ; « connaissances = prédicats/facts/règles (KB) » ; état : « retour arrière SLD ✅ » ; **limite** : « Moteurs Horn limités ; inexpressif pour les mathématiques (quantification, types, égalité structurelle riche) », « Sans **noyau typé vérifié**, le "vérifié" n'est pas auditable », d'où « On garde l'esprit Prolog/DCG […] **sans en garder les limites** » | `PRO:22-27` ; `CTX:194` ; `REV:10-12`, `:28-29` — DOCTRINE + LIVRÉ |
| **grammaire logique bidirectionnelle (esprit DCG)** | « parsing et génération = **mêmes règles** (bidirectionnel) — c'est le "vice-versa" du pipeline recherché » ; « Un énoncé se lit comme une requête ; sa réponse est une dérivation » ; réserve : « Reste à ancrer dans une **sémantique formelle** compositionnelle plutôt que dans des règles ad hoc » | `PRO:28-29` ; `CTX:112-113` ; `REV:11` — CANONIQUE |
| **logique trinaire (Ł3)** | « l'échelle exacte à trois valeurs du moteur (prouvé / inconnu / réfuté) » (≠ logique floue descriptive) ; opérateurs Łukasiewicz (∧ = min, ∨ = max, ¬x = 1−x), degrés ∈ {0,½,1}, `answer_trit` : **inconnu = ½ (espace NIPADA)** ; Łukasiewicz 1920, trits {+,0,−}, complétude fonctionnelle (Słupecki 1936) | `ARC2:47` ; `VER:26` — CANONIQUE |
| **Ł3 = axe orthogonal au flou** | « **Ł3** = statut logique […] **seule chose qui franchit le pont** ; **[0,1]** = degré de qualification (NIPADA seulement, **ne franchit jamais**). Une hypothèse porte les deux ; le noyau ne stocke jamais de degré » ; « le pont Ł3↔flou est explicite dans le code, mode `lukasiewicz` » | `VG:173-175` ; `ARC2:48` ; index v1.0 `:40` — RÉSOLU |
| **les trois « flous » = un seul système** ; **le flou ne prouve jamais** | « les trois usages du flou (Zadeh descriptif / Ł3 moteur / poids du graphe) forment **un seul système de qualification** […] **aucun de ces usages ne génère ni ne prouve** » ; « **La logique floue (Zadeh) vit ici, et seulement ici** […] Elle **ne prouve jamais** » ; garde-fou : « **interdire aux degrés flous/statistiques d'entrer dans la preuve** » | `ARC2:52-54` ; `VG:89-91` ; `REV:43` — ACTION OUVERTE (2.6) |

### 2.4 Cadres et théories externes mobilisés

**Gödel (incomplétude)** et l'**indécidabilité** sont les contraintes fondatrices (`VG:111-117`). Trois cadres externes nourrissent le projet : les **Gödel Machines** de Schmidhuber — solveurs **auto-référentiels** prouvant qu'une transformation de leur code est bénéfique, modèle du « noyau [qui] évolue avec la science » (`INIT:10-15`) ; **Leibniz** (*mathesis / characteristica universalis*, *calculus ratiocinator*), dont Panini est un « **héritier direct** » (`INIT:16-20`) ; **Lean/mathlib & Metamath**, « **corpus croissant de certitudes vérifiées par machine** », modèle de bibliothèque (`INIT:21-26`), le **Ruliad** de Wolfram ne valant que comme « horizon conceptuel […] **moins comme assise déductive certaine** » (`INIT:27-29`). En interne : **Curry-Howard / CIC** et l'**architecture LCF** (Lean/Isabelle/Coq) fournissent le substrat et le modèle de confiance (`VT:33`, `:36-38`) ; la **logique many-sorted** et la **sémantique formelle compositionnelle** cadrent le typage et l'ancrage — la linguistique « fournit la **structure** de l'exploitation, elle ne fournit pas les axiomes du noyau » (`CTX:76-78`, `:114-116`) ; les **langages conteneurs = langues** portent l'exigence d'universalité (G3), au niveau texte seulement (`LANG:9-16`) ; le **régime descriptif R4** et le nom « **le monde** » (*contenu*, « **pas un nom concurrent** ») fixent le partage noyau/NIPADA (index v1.0 `:19` ; `VG:176-177`).

### 2.5 Reclassement des concepts hérités — statut final

Source : `CTX:126-144` (§4, « le cœur de la révision »).

| Concept hérité | Statut final | `fichier:ligne` |
|---|---|---|
| **Atomes V14**, ω_V14, ordre canonique | **vocabulaire candidat** révisable de la couche linguistique | `CTX:133` |
| **Encodage leibnizien** (produits premiers), « molécules » | **choix d'implémentation** « non requis par la théorie » ; usage réel « **reste à vérifier** » | `CTX:134` |
| **9 dhātus / DTP** (LOAD–DHATU–ORDER–EMIT) | **implémentation historique** : synthèse « **gloutonne** (pas une recherche SAT) », à redéfinir comme **dérivation logique** | `CTX:135` |
| **TrinarySAT / synthétiseur CSP** | **moteur de contraintes** (questions sous-déterminées, hypothèses) | `CTX:136` |
| **Graphe v35 / ontowave** (15 881 nœuds, 43 931 liens) | **NIPADA** (description de la réalité observable) | `CTX:137` |
| **Loi H₀** (d_lex ∝ d_topo^α, **α = 2/3**, **R² = 0.909139**) | **instrument historique** : non reproductible hors de l'outillage d'origine, **non généralisant** OOS (**rejet documenté**) | `CTX:138` |
| **Théorie α = 2/3 / KPZ / Čencov / faisceaux** | **instruments facultatifs**, « hypothèses théoriques **séparées** », « **jamais critère** » | `CTX:139` |
| **« Noyau iso »** | **reformulé** : autosuffisance **axiomatique** + incomplétude assumée | `CTX:140` |
| **Restitution 0 % WER** (DTP, R1, R2) | **contrôle de compilation** ≠ restitution générative | `CTX:141` |
| **« V14 immuable »** (règle d'or 8 v2.0) | **abrogée** : primitives « révisables par justification et ablation » | `CTX:142` |
| **Portes 1-5 de la v2.0** | **reformulées** « pour exiger la générativité et la dérivation » | `CTX:143` |
| **Métriques 2025 générées par agents** | **non vérifiées par défaut** (règle du 21/04/2026) | `CTX:144` |
| **Vecteur moyen 14-dim** | **saturé** : « des phrases distinctes → signatures identiques » | `QUEST:15` |

Deux constats négatifs complètent le tableau : les **projections analytiques** sont rangées en **NIPADA** (« pont lexique → primitives candidates », `ARC2:65`), et le **vecteur moyen 14-dim** est **saturé** (« des phrases distinctes → signatures identiques », `QUEST:15`). Conséquence : « Aucune tradition, aucune culture, aucune implémentation n'est constitutive du noyau :
elles sont des **exploitations** » (`CTX:47-48`) ; « **Jamais** : introduire un vocabulaire empirique
(atomes, opérateurs calibrés, lois ajustées) comme constitutif » (`VG:140-142`).

---

## 4. Résultats empiriques (chiffres exacts)

| Mesure | Valeur | Contexte | `fichier:ligne` |
|---|---|---|---|
| Nœuds / liens du graphe ; poids flous | **15 881** / **43 931** (+ 10 722 edges d'ancrage V14) ; poids **0.6**, **0.8**… | `ontowave_graph.json`, meta v6.1 | `VER:25`, `:35-36` |
| Encodage arithmétique ; définitions V14 | **ω_V14 = 13 082 547 408 856 533 030** (usage réel non vérifié) ; **3 définitions identiques** | `nipada_cli.py:19`, `compiler/__init__.py:156`, `dhatu_token_program.py:48` | `VER:23-24` |
| Pont Ł3 ↔ flou | **`lukasiewicz {0, ½, 1} → native for fuzzy logic`** | `trinary_machine.py` | `VER:38` |
| Certitudes intégrées | **27 / 13 domaines** (+ **2** révélées non intégrées par le garde-fou, corrigées) | `core.py`, `demonstrations.py`, `noyau_certitudes_v1.json` | `CERT:57-58`, `:88-89` |
| Tests d'intégration ; suite complète | **14** tests (garde-fou de complétude inclus) ; **846 tests, 1 ignoré** | `test_core_integration.py` | `CERT:84-89`, `:92` |
| Verdicts reproduits en C++ ; corpus d'or | **27** ; **18 = 13 acceptées + 5 rejetées** | `cic_checker.cpp`, `corpus_dor_cic_v1.json` | `VT:142-145`, `:150-152` |
| Élaboration Horn→CIC ; théorèmes des trois checkers | **13 → 13/13** ; **12** | `elaboration.py` ; `add_comm`, `transport`, `not_eq`… | `VT:146-149`, `:153-158` |
| Checker CIC ; univers du substrat | **~600 lignes**, **21 tests** ; **`sort(l) : sort(l+1)`** (plus de `U₀:U₀`) | `cic.py` (09-10) | `VT:137-139`, `:153-155` |
| **WER = 0 %** | **contrôle de compilation, pas une preuve** ; ne satisfait pas G4 | DTP, R1, R2 | `CTX:22`, `:141`, `:165` |
| Restitution générative généralisée | **❌ non démontrée** ; décodeur cos ≈ **0.7-0.8** | « le 0 % WER historique est un contrôle de copie » | `CTX:201` |
| Loi moderne H₀′ ; H₀ historique | **❌ rejetée** : in-sample CV-paires **0.44-0.58**, **OOS text-level 0.03-0.07** ; **R² 0.909139**, **α = 2/3** (non reproductible) | rejet de l'ancrage « loi mathématique du sens » | `CTX:200`, `:138` ; `QUEST:16` |
| Ablation des primitives | **❌ non testée** | portefeuille A1 bloqué (NIPADA par variante) | `CTX:202` |
| Exploitation corpus réel ; question dérivée | **48 %** des phrases de contenu, **96 %** de celles avec verbe du lexique (borne **lexicale**) ; Ménon → « four » | `exploit_corpus_v2.json`, `questions_corpus_v1.json` | `CTX:198-199` |
| Frontière épistémique | **116/116 « inconnu → reste NIPADA »** (contrôle positif : « Twice two are four » dérivée) | résultat négatif structurant | campagne |

**Hors tableau** : dictionnaire encyclopédique **9 914 nœuds** (`VER:39`) ; `zadeh_weight = 1.0` = « certain » (`VER:37`) ; S2 = **23** certitudes élaborables, S4 = **16** théorèmes d'arithmétique par induction (`VG:131-137`) ; hôte de vérification **Termux** sans Python (`VER:10`) ; PAT `ghp_…` en clair → « le révoquer et le régénérer » (`ETUDE_PROJET_PARENT_v1.0.md:47`).

**Contrôle dépôt vivant (2026-09-13, hors périmètre documentaire)** : `corpus_dor_cic_v1.json` porte
aujourd'hui **42 entrées (36 `accepte`, 6 `rejette`** : `refl2:Id2_3`, `mauvais_temoin`, `refl0:Id1_2`,
`add2_3=6`, `preuve_pas_un_nat`, `refl4:Id4_5`**)** contre **18 (13+5)** documentées ; `cic.py` = 1 649 l.,
`cic_named.py` = 728, `elaboration.py` = 390, `golden_corpus.py` = 204, `scripts/cic_checker.cpp` = 712.

---

## 5. Décisions et renversements

### 5.1 Décisions structurantes

D1 **noyau formel** (« plus proche du Prolog […] qu'un modèle d'universaux linguistiques empirique teinté d'histoire », `PRO:3-6`) → D2 **V14 & linguistique = exploitation** (« le noyau ne "contient" pas le langage — il est le calcul (logique) dans lequel le langage est exprimé », `PRO:17-19`) → D3
**contraintes au centre** (« l'**API centrale du noyau** (moteur), pas des annexes », `PRO:30-31`) → D4
**le noyau ne décrit jamais** (`CERT:13-15`) → D5 **un seul noyau, des domaines** (« une *façon
d'approvisionner* le noyau, **pas un noyau séparé** », `CERT:38-40`) → D6 **deux étages, un protocole**
(`VG:22-24`) → D7 **stratification, pas un choix** (`VG:169-172`) → D8 **deux axes orthogonaux**
(`VT:42-47`) → D9 **alignement de nom** (`VT:50-52`) → D10 **spec, pas programme** (« Sa robustesse ne
dépend d'*aucune* implémentation », `VT:15-16`) → D11 **typage de surface au départ** (« **noyau
many-sorted simple** (calcul typé complet = piste ultérieure **non engagée**) », `CTX:76-78`) → D12
**règle du 21/04/2026** (« **Une affirmation est vraie si vérifiable dans le code ou les artefacts** »,
règle d'or 2, `CTX:175`) → D13 **métriques d'agents rejetées par défaut** (`CTX:144`) → D14 **séparation
outillée** (« la frontière noyau/descriptif est **vérifiée par des tests**, pas seulement déclarée »,
`CTX:176-177`) → D15 **documentation à la source** (« les copies pointent, elles ne recopient pas »,
`CTX:184-185`) → D16 **toute grammaire** (conteneurs traités comme langues, structure exposée « **sans les
détruire** », `LANG:16`, `:30-31`).

### 5.2 Décisions annulées ou reformulées

Les seize renversements et leurs raisons sont itemisés notion par notion au §2.5 (tableau du reclassement) : V14 (vocabulaire → candidat), « iso » (ontologique → axiomatique), noyau par artefacts → instanciations candidates, WER = 0 → contrôle de compilation, H₀/R² → instruments, « V14 immuable » → abrogée, NIPADA « en logique floue » → couche descriptive, pont implicite → outillé, synthèse SAT → gloutonne, Prolog émulé → calcul typé, « théorie du tout » → honnête + incomplétude, iso observable → non observable, sémantique → non fonction bien définie, encodage leibnizien → hypothèse non vérifiée, portes 1-5 → G1-G5, moteur unique → N implémentations. Un seul renversement n'y figure pas, il est doctrinal (`CTX:23`) : les corrélations (H₀, R²), présentées v2.0 comme « signal fort, fondation possible », deviennent des **instruments**, « jamais fondement ».

### 5.3 Critère de sortie et portes G1-G5

**Critère de sortie** (verbatim, `CTX:150-154`) : « **Un candidat est viable** lorsqu'il (i) **démontre**
ses énoncés dans un système formel auditable (certitudes closes, traces de preuve), (ii) **reconstruit**
des corpus de **domaines divers** par **génération** — règles et opérateurs, sans magasin de tokens ni
copie —, (iii) maintient sa couche descriptive **séparée** (hypothèses tracées, degrés, aucune entrée
dans les preuves), et (iv) reste **testable et versionné de façon couplée**. »

**G1 — Intégrité et déductibilité** : « suite de tests verte ; toutes les certitudes démontrées intégrées au noyau avec provenance ; **aucune hypothèse dans les preuves** ». **G2 — Stabilité des primitives candidates** : « ablation (±1 primitive) **justifiée linguistiquement** ; la génération **ne s'effondre pas** ». **G3 — Universalité** : « corpus de domaines, langues et langages conteneurs divers ; les signatures/analyses restent **structurellement distinctes** (pas de saturation) ». **G4 — Générativité sans copie** : « reconstruction par opérateurs, mesurée sur la voie générative (décodeur, sans ré-émission de tokens) ; **le WER = 0 par copie ne satisfait pas cette porte** ». **G5 — Artefacts (pont Panini-FS)** : « mêmes fondations appliquées à la structure des fichiers ». (Conditions verbatim, `CTX:156-166`.)

Contre-liste (`CTX:168`) : « **Ne sont pas des critères** : R², H₀, KPZ, Čencov, couverture brute, beauté de la théorie. » **Trois systèmes de portes coexistent** : (a) la **porte d'entrée G1-G4** de campagne (`PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md:24-29` : Environnement **588+ passés, 0 échec** ; DTP **48/48 = 0 % WER** ; Calibrage **R² = 0.909139** sur 655 paires ; Hold-out **~20 % gelé** ; « aucune porte de candidat ne s'ouvre si G1-G3 ne sont pas verts ») ; (b) les **Portes 1-5 de la v2.0** (`DOCUMENT_DE_CONTEXTE_v2.0.md:169-173`) ; (c) les G1-G5.

**Statut des portes au 09-09** (`CTX:190-204`) : G1 satisfaite sur la déductibilité (tests verts,
certitudes intégrées, frontière testée) ; **G2 non testée** (portefeuille A1 bloqué) ; **G3 partielle**
(doctrine conteneurs + profilage partiel, saturation 14-dim documentée) ; **G4 non satisfaite**
(restitution générative généralisée ❌, cos ≈ 0.7-0.8) ; **G5 non ouverte** (pont Panini-FS « reconnu
mais hors périmètre actuel », `LANG:16`). Autres états : noyau formel ✅ (`logic_core.py`, 846 tests
verts, 1 ignoré) ; certitudes ✅ ; noyau unifié ✅ (**27 / 13 domaines**) ; grammaire bidirectionnelle
FR/EN ✅ ; exploitation corpus **48 %** (borne lexicale) ; questions réelles ✅ ; loi H₀′ ❌ rejetée.

---

## 6. Artefacts produits

| Artefact | Chemin | Rôle | Source |
|---|---|---|---|
| Checker CIC-lite (substrat) ; checkers indépendants | `src/nipada/formalkernel/cic.py` ; `cic_named.py` (variables nommées, **sans de Bruijn**) ; `scripts/cic_checker.cpp` | `Γ ⊢ t : A`, β/ι/δ ; « ~600 lignes », 21 tests ; reproduction des mêmes verdicts, dont **27** en C++ | `VT:137-139`, `:144-145`, `:150-152` |
| Corpus d'or + générateur | `nipada/falsification/corpus_dor_cic_v1.json` (+ `.tsv`) ; `formalkernel/golden_corpus.py` | **18 entrées (13+5)** en v1.0 ; doctrine : « preuve + type sérialisés (de Bruijn) + empreinte + verdict + ENVIRONNEMENT (defs/consts) ; toute implémentation doit reproduire exactement ces verdicts […] à partir de cet artefact seul » | `VT:142-145` |
| Élaboration Horn→CIC | `formalkernel/elaboration.py` | 13 certitudes → (type, preuve) avec **ancrage** (`hom_mort`, `soc_hom`…) ; 13/13 | `VT:146-149` |
| Sérialisation + hash | `serialize`/`deserialize`/`hash_term` | de Bruijn + varint ; **SHA-256** du couple (preuve, type) | `VT:140-141` |
| Noyau unifié | `formalkernel/core.py` | domaines (`nature`/`source`), prémisses vs certitudes, `certifier`, `decider_negation`, `base(domaine)`, `base_unifiee()`, `soumettre_hypothese`, `promouvoir`, `demander_tout`, `exporter()` | `CERT:36-53` |
| Certitudes + inventaire | `demonstrations.py`, `certitudes.py` ; `scripts/noyau_certitudes.py` → `noyau_certitudes_v1.json` | `integrer_demonstrations()` → **27 / 13 domaines** ; provenance (domaines, certitudes, hypothèses) | `CERT:55-68`, `:90-91` |
| Tests d'intégration | `tests/formal/test_core_integration.py` | **14 tests** dont le **garde-fou de complétude** | `CERT:84-89` |
| Surface / tri-état | `logic_core.py` (`unify`, occurs-check, `ask`, `solve_all`), `trinary_link.py`, `sat_bridge.py` | unification, réponse tri-état, pont SAT trinaire | `VG:154`, `:158` |
| Sorts (non branchés) ; registre d'hypothèses | `formalkernel/sorts.py` ; `hypotheses.py` | `well_typed`, `typed_facts` (typage **de surface**) ; `status` + `degree` = « déjà les **deux axes** » | `VT:169`, `:171` |
| Grammaire bidirectionnelle ; surface actuelle | `formalkernel/exploit_grammar.py` ; `verification.py` | FR/EN, nombres, questions ; « checker pur + prover à arbres de preuve » | `VG:157`, `:154` ; `VT:167` |
| Profilage conteneurs | module de profilage (non nommé) | rôles DOCTYPE/OPEN/CLOSE/SELFCLOSE/ATTR/TEXT/COMMENT/ENTITY ; imbrication ; attributs | `CTX:203` ; `LANG:29-35` |

Plans : S0 kernel → S1 fondations v1 → S2 monde ✔ → S3 grammaires ✔ → S4 fondations v2 ◑ (`VG:125-142`) ; bascule en 6 étapes, toutes ✔ sauf suites longues (`VT:135-158`).

---

## 7. Vocabulaire introduit / abandonné

**Introduit** — **autosuffisance axiomatique** (`CTX:70-71`) ; **incomplétude assumée** (`:72-74`) ;
**tri-état** (`:62-63`) ; **certitude** / **hypothèse (NIPADA)** (`ARC2:42-43`) ; **NIPADA — couche
descriptive** / **NIPADA — produit** (`:23-24`) ; **versionnement couplé** (`:34-35`) ; **instanciation
candidate** (`:49`) ; **instrument** (`:50`) ; **dérivation / preuve** (`:46`) ; **promotion** (`CTX:99-100`) ;
**ancrage** (`VG:102-103`) ; **substrat de confiance** / **surface de déduction** / **élaboration**
(`VT:33-34`, `:63-64`) ; **kernel auditable** (`VT:98-102`) ; **corpus d'or** (`VT:104-108`) ; **règle de
placement** (`VT:110-115`) ; **conjecture** au sens formel = formule **non prouvée** qui « monte » par
preuve (`INIT:30-34`) ;
**régime descriptif R4** (index v1.0 `:19`) ; **contrôle de compilation** — statut du « WER = 0 »
(`CTX:141`) ; **métriques 2025 générées par agents** = « **non vérifiées par défaut** » (`CTX:144`) ;
**langage conteneur = langue** (`LANG:9-14`).

**Abandonné / rétrogradé / recadré** — « **noyau iso** » ontologique → « fermé sur ses règles »
(`CTX:140`) ; « **V14 immuable** » → **abrogé** (`:142`) ; « fondation unique » → « vocabulaire candidat
révisable » (`:24`) ; « **universaux** » → « candidats d'application (couche linguistique/NIPADA) »
(`PRO:15`) ; « **distance sémantique** » → remplacée par l'unification (`VG:46-48`) ; « **restitution
identique (WER = 0)** » → contrôle de compilation (`CTX:22`) ; « **loi du sens** (H₀) » → « instrument
historique » (`:138`) ; « **vecteur moyen 14-dim** » → discrédité (saturation, `QUEST:15`) ; « **synthèse
DTP par SAT** » → gloutonne (`VER:28`, `:46`) ; « **NIPADA en logique floue** » (produit entier) → couche
descriptive seule (index v1.0 `:38`) ; « **le monde** » → *contenu*, pas nom concurrent (`VG:176-177`) ;
**critères statistiques** (R², H₀, KPZ, Čencov, couverture, « beauté ») → exclus (`CTX:168`) ; **chaîne de
Markov / modèle statistique sur tokens** → interdit (`ANA:20`) ; « **le "vérifié" sans noyau typé** » →
rejeté (`REV:12`).

---

## 9. Contradictions ou tensions repérées

**T19** vérifications « à faire sur station » non soldées (1.2 encodage, 1.7 round8/Zadeh, 2.6 unité du
flou, `VER:24`, `:29`, `:40`, `:57-58`). **T18** corpus doctrinal non hashé alors que la règle d'or 2
exige la vérifiabilité (`CTX:175`). **T17** déterminisme contredit par la configuration du pipeline
(`'en'` dégradé vs `'eng'`) ; axe « Stabilité d'abord » proposé mais non réalisé (`QUEST:14`, `:47-49`).
**T16** **G1 satisfaite** alors que l'iso n'est **pas observable** (aveu Q3) : les tests portent sur la
frontière, pas sur l'iso (`QUEST:30-33` vs `CTX:158-159`, `:176-177`). **T15** « le noyau ne stocke
**jamais** de degré » vs produit = noyau + NIPADA **dans un même objet** : séparation de logique, pas de
conteneur (`VT:47` vs `CERT:79-80`). **T14** certitudes hors `formalkernel` non migrées : « toute
certitude démontrée appartient au noyau » n'est pas encore vraie de l'écosystème (`CERT:106-108`).
**T13** portée des certitudes indexicales non formalisée (vraie *sous ces prémisses*, sans sémantique de
portée, `CERT:100-102`). **T12** `sorts.py` non branché, alors que `base_unifiee()` ne « fonctionne » que
parce que les domaines ne s'unifient pas entre eux (`CERT:96-99`). **T11** ω_V14 : « cœur leibnizien »
(« il doit être réel, pas narratif », `VER:58`) → « optionnel » (`CTX:134`) **sans** la vérification
demandée. **T10** option B tantôt « **recommandée** », tantôt « **décision ouverte** » (`REV:23`, `:55` ;
`CTX:76-78`). **T9** action 1.6 jamais close : options (a)/(b) avec recommandation (a), jamais tranchée
(`VER:52-55` vs `CTX:190-204`). **T8** le flou « un seul système » mais trois usages : action 2.6
recommandée puis seulement réaffirmée (`VER:40`, `:57` vs `ARC2:52-54`). **T7** **G1-G4 recouvre deux
systèmes** : « porte d'entrée » (environnement, DTP, calibrage, hold-out) vs « G1-G5 critère de sortie » ;
G1 = « environnement restauré » **et** « intégrité et déductibilité » (`PORTEFEUILLE…v1.0.md:24-29` vs
`CTX:156-166`). **T6** « le noyau est **questionnable** » (rigueur « en partie **narrative** », `QUEST:19`)
coexiste avec « noyau formel ✅ » (`CTX:194`), même date, sous un mot non désambiguïsé. **T5** **S2 = 23
certitudes** vs **27 / 13 domaines** : deux comptages non réconciliés (`VG:131-132` vs `CERT:57-58`).
**T4** `U₀:U₀` « livré » puis hiérarchie d'univers « livrée », même document, même date (`VT:137-139` vs
`:153-155`). **T3** corpus d'or **18** documentées vs **42** (36+6) en dépôt, même nom de fichier, même version v1 ; **T2** « ~600 lignes / 21 tests » vs **1 649** l. et **25** tests ; **T1** « **27 verdicts** » (démo C++) vs « **18 entrées** (13+5) » du même corpus, même date (`VT:137-152` vs dépôt).

---

## 10. Synthèse en 15 lignes

1. Le noyau est un **système formel** : termes, unification avec occurs-check, résolution avec retour
   arrière, réponse **tri-état**, fondations mathématiques, bibliothèque de **certitudes closes et
   démontrées** avec provenance (`CTX:54-68`).
2. Son autosuffisance est **axiomatique** — « chaque théorème du noyau se dérive des axiomes et règles
   admis, et de rien d'autre » — l'ancien sens ontologique de « iso » étant abandonné (`CTX:20`, `:70-71`, `:140`).
3. Son **incomplétude est assumée** (Gödel, indécidabilité) : « toute revendication de complétude absolue
   est interdite » ; le non-prouvé vit à l'étage 1 / NIPADA (`CTX:72-74`, `:182-183`).
4. **Réfutation seulement sur négation exprimée ou décidable** — « jamais faux par défaut » — et
   **promotion par dérivation** comme unique chemin d'entrée : les deux sont outillés dans `core.py`.
5. La fondation est une **stratification** : substrat de confiance **CIC-lite** (`Γ ⊢ t : A`, β/ι/δ, spec
   en notation neutre) sous une **surface** Horn + DCG (esprit Prolog), l'élaboration SLD étant
   explicitement **non fiable** (`VT:33-38`, `:88-115`).
6. La **grammaire logique est bidirectionnelle** (parsing ⇄ génération par les mêmes règles) et le sens
   **est** la dérivation ; linguistique et V14 sont des **exploitations**, jamais la source des axiomes.
7. **Ł3 et [0,1] sont deux axes orthogonaux** : Ł3 seul franchit le pont ; « le noyau ne stocke jamais de
   degré » (`VT:42-47`).
8. **Rétrogradé** : V14 → vocabulaire candidat révisable ; DTP → implémentation historique gloutonne à
   redéfinir comme dérivation logique ; encodage leibnizien → choix d'implémentation ; graphe
   v35/ontowave → NIPADA ; H₀ (R² = 0.909139, α = 2/3), KPZ, Čencov, faisceaux → instruments facultatifs ;
   **0 % WER → contrôle de compilation** ; **« V14 immuable » → abrogée** (`CTX:131-144`).
9. **Rejeté** : loi moderne H₀′ (« ❌ rejetée » : in-sample CV 0.44-0.58, **OOS 0.03-0.07**) et restitution
   générative généralisée (« ❌ non démontrée », cos ≈ 0.7-0.8) (`CTX:200-201`).
10. **Critère de sortie** : démontrer dans un système auditable ; reconstruire par génération sans magasin
    de tokens ; garder la couche descriptive séparée ; rester testable et versionné de façon couplée
    (`CTX:150-154`).
11. **Portes G1-G5** : déductibilité sans hypothèse dans les preuves ; ablation ±1 primitive justifiée
    linguistiquement ; universalité sans saturation ; **générativité sans copie** (le WER = 0 par copie ne
    la satisfait pas) ; artefacts (pont Panini-FS) (`CTX:156-166`).
12. « **Ne sont pas des critères** : R², H₀, KPZ, Čencov, couverture brute, beauté de la théorie » (`CTX:168`).
13. **Règle du 21/04/2026** : « une affirmation est vraie si vérifiable dans le code ou les artefacts »
    (`CTX:175`) ; corollaire : les « **métriques 2025 générées par agents** » sont « **non vérifiées par
    défaut** » (`CTX:144`).
14. **État de vérification** : substrat CIC-lite livré et durci (hiérarchie d'univers, `nat_ind`,
    commutativité de l'addition) ; **trois checkers indépendants** (Python référence, Python nommé, C++)
    sur un **corpus d'or** ; **27 certitudes / 13 domaines** ; **846 tests verts, 1 ignoré** ; élaboration
    Horn→CIC **13/13** (`VT:135-158`).
15. **Non vérifié** : l'iso comme propriété **observable** (Q3), la stabilité de la sémantique (fait 1),
    l'ablation (G2), la générativité sans copie (G4-G5), l'usage réel de l'encodage leibnizien (1.2), les
    invariants round8/Zadeh (1.7), l'unité du flou (2.6), la compatibilité générale des signatures
    (`sorts.py`) — d'où la tension T6 : un même mot « noyau » pour un objet **questionné** et un objet **✅**.
