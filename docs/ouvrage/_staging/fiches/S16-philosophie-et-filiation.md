# FICHE — Philosophie et filiation sémiotique du projet Panini / NIPADA (2025-10-26 → 2026-09-10)

Périmètre : corpus théorique du sous-module `research/`.
Gabarit : `docs/ouvrage/_staging/README.md` (sections 0, 1, 2, 4, 5, 6, 7, 9, 10).
**Dérogation appliquée** : la §2 « Registre des théories » est détaillée **par auteur / courant**, une entrée par penseur.

---

## 0. Identité de session

| # | Fichier source (relatif à `research/`) | Lignes | Date portée | Nature |
|---|---|---:|---|---|
| 1 | `philosophy-theory/PANINI_PHILOSOPHY_ANALYSIS.md` | 518 | 27/10/2025 | analyse théorique post-implémentation (65 formats, v3.22-v3.53) |
| 2 | `philosophy-theory/PANINI_WHITEPAPER.md` | 811 | 26/10/2025 (Draft 1.0) | whitepaper système (PaniniFS, formats binaires), auteur unique déclaré (`:3`), visé USENIX ATC / ACM SIGOPS (`:810`) |
| 3 | `philosophy-theory/DOCUMENT_DE_CONTEXTE_v2.0.md` | 199 | 2026-08-28 | doc fondateur du noyau ; **remplacé** (bandeau `:3-7`) |
| 4 | `philosophy-theory/DOCUMENT_DE_CONTEXTE_v3.0.md` | 240 | 2026-09-09 | **vision courante**, reclasse l'héritage (lu en complément, comme demandé) |
| 5 | `philosophy-theory/PROPOSITION_CANDIDAT_ORIGINAL_V15_TRANSMISSION_v0.1.md` | 181 | 2026-08-28 | candidat **V15-τ** (atome TRANSMISSION(47)) |
| 6 | `philosophy-theory/LEXIQUE_TRANSMISSION_V15_MULTILINGUE_v0.1.md` | 118 | 28/08 (+ §8 EN le 08/09) | lexiques de projection TRANSMISSION, 6 langues |
| 7 | `philosophy-theory/GRILLE_ABLATION_V14_v0.1.md` | 95 | 2026-08-28 | prédictions a priori d'ablation (protocole A1) |
| 8 | `philosophy-theory/PREDICTION_V16_CORPUS_334_v0.1.md` | 66 | 2026-08-29 | table de prédiction falsifiable V16 |
| 9 | `philosophy-theory/ROADMAP_NOYAU_v1.0.md` | 162 | 2026-09-10 | roadmap du noyau formel (CIC-lite, ℚ, ℝ, W-types) |
| 10 | `docs/NIPADA_VULGARISATION.md` | 801 | « §271 — 2026 », doc vivant | exposé de vulgarisation |

**Sources de preuve complémentaires** (mobilisées uniquement pour vérifier un renvoi) :
`philosophy-theory/PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md` (registre de campagne, verdicts §7 `:106-134`, audit §10 `:167-174`) ·
`philosophy-theory/VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md` (code vs narratif) ·
`philosophy-theory/APPROCHE_NOYAU_REVERIFIEE_v1.0.md` (fondations candidates) ·
`nipada/corpus/PROPOSITION_EVOLUTION_V16.md` (293 l., texte d'origine V16 du 08/05/2026 : Wierzbicka, Jackendoff, Pustejovsky, Mel'čuk, Vendler, Davidson, Talmy).

- **Datation — périmètre hétérogène, à ne pas lisser** : onze mois séparent le plus ancien du plus récent (26/10/2025 → 10/09/2026), en trois régimes de travail distincts (téléphone à distance / station / dépôt). Les documents de 2025 portent sur **Panini-FS** (formats binaires), qui n'est plus en 2026 qu'un « pont » hors périmètre (`DOCUMENT_DE_CONTEXTE_v3.0.md:119`, `:166`).
- **Trois dissonances de datation internes** : (i) `PROPOSITION_EVOLUTION_V16.md` est daté du 08/05/2026 mais la table de prédiction V16 du 29/08/2026 et V15-τ du 28/08/2026 — les trois se répondent à quatre mois d'écart ; (ii) `NIPADA_VULGARISATION.md` porte « §271 » (`:5`) tout en intégrant §272 en corps de texte (`:729-736`) ; (iii) `DOCUMENT_DE_CONTEXTE_v2.0.md`, remplacé, est conservé « comme jalon historique ».
- **Commits** : 1 hash réel (`b9c50623`, `NIPADA_VULGARISATION.md:710`), 32 commits déclarés sans hash (`PANINI_PHILOSOPHY_ANALYSIS.md:515`), 0 pour les documents NIPADA. **Total 33 évoqués, 1 vérifiable.**
- **Nature du corpus** : aucune mesure nouvelle sur les fondements. Le périmètre contient (a) des déclarations de doctrine, (b) des programmes de test, (c) des revendications d'un étage antérieur que les documents NIPADA classent eux-mêmes « **non vérifiées** » (`DOCUMENT_DE_CONTEXTE_v2.0.md:125`). D'où la distinction stricte §4 affirmé / mesuré.

---

## 1. Fil chronologique de la doctrine

| Date | Document | Mouvement | Formulation clé | Statut fin de périmètre |
|---|---|---|---|---|
| 2025-10-26/27 | WHITEPAPER + PHILOSOPHY_ANALYSIS | **Fondation pāṇinienne d'un projet d'ingénierie** ; équivalence conceptuelle Pāṇini ↔ architecture (`:385-392`) | « Si Pāṇini avait inventé l'informatique en 500 avant J.-C., il aurait créé Panini-FS » (`PANINI_PHILOSOPHY_ANALYSIS.md:380`) | **Historicisé / rétrogradé** (Panini-FS = pont ; Pāṇini = exploitation) |
| 2026-05-08 | `PROPOSITION_EVOLUTION_V16.md` | **Zone aveugle par corpus** (113 PDFs) → 2 atomes | « Le signal n'est pas bibliographique mais théorique » (`:11`) | **A3 bloqué** |
| 2026-08-28 | `DOCUMENT_DE_CONTEXTE_v2.0.md` | **Constitution du noyau**, critère = restitution sans perte | « Le fondamental d'abord (le noyau), les applications ensuite » (`:33`) | **Remplacé** le 09/09 |
| 2026-08-28 | `PROPOSITION…V15_TRANSMISSION…` | **Diagnostic théorique** : le sujet de la loi est absent du langage du noyau | « aucun des 14 atomes de V14 ne nomme la transmission elle-même » (`:16`) | **A2** : P1 partiel |
| 2026-08-28 | `GRILLE_ABLATION_V14_v0.1.md` | **Prédictions a priori** (14 ablations) | « Le verdict prime sur la prédiction » (`:70`) | **A1 BLOQUÉ** |
| 2026-08-29 | `AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE…` + `PREDICTION_V16_CORPUS_334…` | **Auto-désacralisation** et **table falsifiable** (≥ 80 %) | « Les briques sont largement précédées (NSM, Leibniz, transmission culturelle, KPZ physique) » (`AUDIT:30`) · « V16 non exécuté : cette prédiction est un pari documenté » (`PREDICTION:62`) | Règle : « jamais “nous sommes les premiers” » (`AUDIT:44`) ; pari non testé |
| 2026-09-09 | `DOCUMENT_DE_CONTEXTE_v3.0.md` | **Révision épistémique** : noyau = système formel ; héritage « situé » | « Aucune tradition, aucune culture, aucune implémentation n'est constitutive du noyau : elles sont des exploitations » (`:48`) | **Doctrine courante** |
| 2026-09-09/10 | `APPROCHE_NOYAU_REVERIFIEE…` · `VERIFICATION_FONDATIONS_PAR_NIVEAUX…` · `ROADMAP_NOYAU_v1.0.md` | **Choix de fondation** ; **vérification code vs narratif** ; **noyau formel livré** | « Naïf sans clause de Gödel » (`APPROCHE:13`) · « La revendication est dans le docstring, pas dans cette implémentation » (`VERIF:22`) · « Le noyau est une spécification, pas un programme » (`ROADMAP:151`) | Décision ouverte ; 1 écart documenté ; ℝ livré, ordre total négatif documenté (`ROADMAP:87-90`) |

---

## 2. Registre des théories — par auteur / courant

**Légende** : `CONSTITUTIF` (admis comme fondation) · `CONTRAINTE D'ADÉQUATION` (ce que le langage doit pouvoir exprimer, hors preuves) · `EXPLOITATION` (candidat révisable, couche linguistique/instrumentale) · `FALSIFIÉ/REJETÉ` · `DÉCORATIF` · `ABSENT` (non attesté dans le périmètre).

### 2.1 Pāṇini et la grammaire sanskrite

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **Pāṇini (Aṣṭādhyāyī)** | Grammaire **générative** : règles minimales et maximalement générales, sans redondance, composées par application successive ; 3 959 sūtras engendrent la langue. Sous-termes associés : **SŪTRA** (règle atomique), **saṃjñā** (métacatégorie), **paribhāṣā** (méta-règle d'ordonnancement), **pratyaya** et **sandhi** (affixes, fusion) — statuts « ⚠️ Partiel » / « ❌ À faire » | **Fondation par analogie** (2025 : « Extractors = Grammaires (≈ Sūtras) ») ; **exploitation** (2026) | **Rétrogradé** : « aucune tradition […] n'est constitutive : elles sont des exploitations » ; les sous-termes sont **décoratifs** | 1re : `PANINI_PHILOSOPHY_ANALYSIS.md:9-14` · clé : `:387` · sous-termes : `:385-392` · doctrine : `DOCUMENT_DE_CONTEXTE_v3.0.md:48` |
| ***Dhātu*** (racines) | « ~2000 racines verbales couvrent TOUTE la langue » ; « système génératif, pas descriptif » ; « Dhātupāṭha ↔ Pattern Library » | **Modèle opératoire** : les 9 dhātus/DTP = « les **opérateurs du langage** » (`v2.0:110`) ; parallèle patterns primitifs (`Dhātu-FS`) | **Exploitation** : dhātus = « opérateurs **candidats** » ; DTP = « **implémentation historique** » (synthèse gloutonne) à redéfinir comme dérivation | 1re : `PANINI_PHILOSOPHY_ANALYSIS.md:16-19` · clé : `DOCUMENT_DE_CONTEXTE_v3.0.md:135` |
| **Le nom du projet** | « Nipada » = terme pāṇinéen : « une **primitive irréductible** » ; Pāṇini = « fondateur du structuralisme formel » | **Acte de fondation nominale** | Nom **retenu** ; thèse = exploitation | `docs/NIPADA_VULGARISATION.md:319` |
| **Légitimation historique** | « Pāṇini avait raison il y a 2500 ans : une grammaire générative universelle est plus puissante que des descriptions ad-hoc » | Argument de conclusion philosophique | **Revendication forte non mesurée** | `PANINI_PHILOSOPHY_ANALYSIS.md:504-508` |
| **Bhartṛhari (sphoṭa)** | — | — | **ABSENT** | 0 occurrence |

**Tension** : Pāṇini fournit le nom, les primitives, les opérateurs, l'architecture générative et le critère d'économie — tout en étant déclaré non constitutif. La v3.0 ne dissout pas la tension, elle la nomme : c'est **l'exploitation la plus structurante**.

### 2.2 Leibniz, l'arithmétique, la logique formelle

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **Leibniz** (*characteristica universalis*) | Encoder les concepts par **produits de nombres premiers** : irréductibilité garantie par l'arithmétique, unicité de la composition, décomposition = factorisation | **Fondation technique du noyau V7/V8/V14** ; **antécédent bibliographique assumé** | **Rétrogradé** : « **choix d'implémentation** non requis par la théorie ; le fait que la projection l'utilise réellement **reste à vérifier** » | 1re : `DOCUMENT_DE_CONTEXTE_v2.0.md:108` · identité : `PORTEFEUILLE…:168` (« **explicitement leibnizien** ») · rétrogradation : `DOCUMENT_DE_CONTEXTE_v3.0.md:134` · vérif. : `VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md:58` |
| **Euclide** | Théorème fondamental de l'arithmétique : décomposition **unique** en produit de premiers (`docs/NIPADA_VULGARISATION.md:58-62`) | **Garant** de l'irréductibilité des atomes | **Constitutif de l'argument**, mais l'irréductibilité *arithmétique* ne prouve pas l'irréductibilité *sémantique* | `docs/NIPADA_VULGARISATION.md:58` |
| **Gödel** | « Un système cohérent capable d'arithmétique ne contient pas toutes ses vérités » ; « naïf sans clause de Gödel » ; le non-prouvé est **hors du noyau** | **Constitutif de l'épistémologie** : incomplétude assumée, couche descriptive, métaniveau d'extension ; « toute revendication de complétude absolue est interdite » | **CONSTITUTIF** (contrainte, non contenu) | 1re : `DOCUMENT_DE_CONTEXTE_v3.0.md:20` · clé : `:72-74` · `APPROCHE_NOYAU_REVERIFIEE_v1.0.md:13`, `:23`, `:39` |
| **Peano** | Arithmétique récursive décidable (égalité, ordre) | **Bibliothèque de certitudes** du noyau | **Constitutif (implémenté)** | `DOCUMENT_DE_CONTEXTE_v3.0.md:195` ; `ROADMAP_NOYAU_v1.0.md:14-20` |
| **Dedekind / Cauchy** | ℝ = coupures de Dedekind / suites de Cauchy | Construction effective du noyau | **Constitutif (livré)** ; ordre total = **négatif documenté** | `ROADMAP_NOYAU_v1.0.md:73`, `:78`, `:85-90` |
| **Martin-Löf** | W-types : type inductif général = arbres bien fondés | Socle des types inductifs | **Constitutif (livré)** | `ROADMAP_NOYAU_v1.0.md:104-110` |
| **Prolog / Datalog / DCG** | Unification, résolution, retour arrière ; parsing ⇄ génération par les mêmes règles | **Modèle opérationnel** du noyau | **Retenu mais dépassé** : « ne pas émuler Prolog naïvement » → noyau typé minimal | `REVISION_NOYAU_FORMEL_PROLOG_v1.0.md:1`, `:56` ; `APPROCHE_NOYAU_REVERIFIEE_v1.0.md:19-23` |
| **Lean / Coq / HoTT / Isabelle-Metamath** | Prouveurs à kernel vérifié | **Candidats comparés** (B/C/E) ; Coq fournit l'`ex` imprédicatif requis par la complétude de ℝ | B/E **recommandée**, C trop lourde ; usage ponctuel de Coq | `APPROCHE_NOYAU_REVERIFIEE_v1.0.md:20-23` ; `ROADMAP_NOYAU_v1.0.md:84` |

### 2.3 Logique multivalente, flou, contrainte d'adéquation

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **Łukasiewicz** | Ł3 (1920), trits {+,0,−} ; complétude fonctionnelle de {NOT, IMP} ; « encodage lukasiewicz = natif flou » | **Moteur tri-état** du noyau (prouvé / réfuté / inconnu) + pont Ł3 ↔ flou | **CONSTITUTIF** ; « échelle **exacte** à trois valeurs », distinguée du flou descriptif | `GRILLE_ABLATION_V14_v0.1.md:35`, `:54` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:86-94` ; `VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md:26` |
| **Słupecki** | Complétude fonctionnelle de {AND, OR, NOT, CONS} (1936) | Preuve de complétude des portes | **Constitutif (technique)** | `VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md:26` |
| **Zadeh** | Degrés de jugement dans [0,1] ; flou pragmatique (force illocutoire, ironie, implicature) | **Qualification de NIPADA seule** | **Rétrogradé en instrument** : « [0,1] (Zadeh) = NIPADA seulement — **ne franchit jamais le pont** » | `GRILLE_ABLATION_V14_v0.1.md:35` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:93` ; `VISION_TECHNIQUE_NOYAU_v1.0.md:45` |
| **Kleene / Curry** | ⚠️ N'apparaissent **que** comme entrées du graphe de corpus (nœuds `reference_scientific`), jamais comme références théoriques | Matériau de mesure (prédiction V16) | **Décoratif** | `PREDICTION_V16_CORPUS_334_v0.1.md:21`, `:47` |
| **Whitehead, Bergson, Rovelli, Husserl, Heidegger, Hegel** | — | — | **ABSENTS** (cf. §2.8 et §9.9 pour la portée de ces absences) | 0 occurrence |

### 2.4 Les six convergences — sémiotique, cognition, transmission

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **Peirce** | « La sémiose est un processus de **transmission** — un signe ne signifie que parce qu'il se transmet à un interprétant futur (**Thirdness**). C'est la convergence la plus directe » | Contrainte d'adéquation **et argument décisif de V15-τ** : V14 décrit « ce qui est transmis », jamais « l'acte de transmission » | **CONTRAINTE D'ADÉQUATION** ; fondation argumentative du candidat A2 | 1re : `DOCUMENT_DE_CONTEXTE_v2.0.md:23` · clé : `PROPOSITION_CANDIDAT…V15…:33` |
| **Jakobson** | La fonction **phatique** — le canal : « la transmission est la condition de toute fonction de langage » | Contrainte d'adéquation ; second appui de V15-τ | **CONTRAINTE D'ADÉQUATION** | `DOCUMENT_DE_CONTEXTE_v2.0.md:23` ; `PROPOSITION…V15…:35` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:45` |
| **Dehaene** | **Subitizing** : perception immédiate des quantités 1-3 — ancrage perceptif de NOMBRE (19) | Contrainte d'adéquation (« cognition, perception ») | **CONTRAINTE D'ADÉQUATION** ; sous-documenté | `DOCUMENT_DE_CONTEXTE_v2.0.md:23` (« Dehaene/subitizing »), `:45` ; atome : `NIPADA_VULGARISATION.md:116` |
| **Ramsey** | Non explicité : cité nommément, **sans thèse développée** | Contrainte d'adéquation (fondation sémantique) | **CONTRAINTE D'ADÉQUATION — sous-documentée** | `DOCUMENT_DE_CONTEXTE_v2.0.md:23` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:45` |
| **Uexküll** | L'**umwelt** : « la fonction de signifiance (Bedeutung) se **transmet** entre générations ; le monde propre est **hérité**, pas inventé » | Contrainte d'adéquation ; appui de V15-τ | **CONTRAINTE D'ADÉQUATION** | `DOCUMENT_DE_CONTEXTE_v2.0.md:23` ; clé : `PROPOSITION…V15…:34` |
| **Wierzbicka / NSM** | NSM ≈ 65 primitifs en 30+ langues (1972/1996) ; **mais** « NSM ne possède **pas** de primitif pour le transfert d'un porteur à un autre (HAPPEN/BECOME couvrent le changement, pas le passage) » ; « CAUSE est un primitif universel (≥45 langues) » | **Trois fonctions** : (a) contrainte d'adéquation ; (b) **repoussoir** — l'absence est *l'argument* de V15-τ ; (c) **spécification** de V16 (CAUSE) | **Contrainte d'adéquation + adversaire partiel** ; audité **précédé (massif)** | 1re : `DOCUMENT_DE_CONTEXTE_v2.0.md:23` · clé : `PROPOSITION…V15…:36` · V16 : `PROPOSITION_EVOLUTION_V16.md:93` · audit : `PORTEFEUILLE…:167` |
| **Saussure, Hjelmslev, Benveniste, Greimas** | — | — | **ABSENTS** | 0 occurrence dans `research/philosophy-theory/` |

### 2.5 Linguistique et sémantique formelle — exploitation, pas source

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **Chomsky** | Mentionné comme antécédent (« Sanskrit → Chomsky → Panini-FS ») | **Décoratif / antécédent** : « la linguistique générative fournit la **structure** de l'exploitation, elle **ne fournit pas les axiomes** » | **Rétrogradé (exploitation)** | `PANINI_PHILOSOPHY_ANALYSIS.md:414` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:110-116` |
| **Montague** | « grammaires formelles et sémantique formelle (Chomsky, Montague) existent, mais pas ce pipeline complet » | **Antécédent daté** pour le positionnement d'originalité | **Référence bibliographique** | `PORTEFEUILLE…:174` |
| **Sémantique formelle compositionnelle / DCG** | « le parsing et la génération partagent les **mêmes règles** ; un énoncé se lit comme une requête ; sa réponse est une dérivation » | **Cadre d'ancrage de l'exploitation** (formes logiques typées) | **Retenu comme cadre** | `DOCUMENT_DE_CONTEXTE_v3.0.md:112-116` |
| **Vendler · Davidson · Talmy** | 4 classes d'Aktionsart (1957) ; événements comme entités de première classe (1967) ; force dynamics | **Spécifications théoriques de l'atome ÉVÉNEMENT / CAUSALITÉ** | **Retenu comme spécification** — A3 bloqué | `PROPOSITION_EVOLUTION_V16.md:126-127`, `:95` |
| **Jackendoff** | LCS : `CAUSE(x, BECOME(y, [AT z]))` ; EVENT vs STATE comme catégories primitives | **Spécification de V16** + antécédent | **Retenu** ; audit : **précédé** | `PROPOSITION_EVOLUTION_V16.md:94`, `:128` ; `PORTEFEUILLE…:40`, `:167` |
| **Pustejovsky** (*Generative Lexicon*) | Qualia telic/agentive encodent la structure événementielle | **Spécification de V16** + antécédent | **Retenu** ; audit : **précédé** | `PROPOSITION_EVOLUTION_V16.md:71`, `:129` ; `PORTEFEUILLE…:167` |
| **Mel'čuk** (Sens-Texte) | Causatifs lexicaux ; MTM comme antécédent de primitives | **Antécédent** + ligne de prédiction ★★ | **Référence bibliographique (précédé)** | `PROPOSITION_EVOLUTION_V16.md:272` ; `PORTEFEUILLE…:167` |
| **Levin & Hovav** | Alternances verbales | Origine du **vocabulaire de test** (corpus 113 PDFs) | **Instrument** | `PROPOSITION_EVOLUTION_V16.md:12` |
| **Fillmore (frames), Lakoff, Fodor** | — | — | **ABSENTS** | 0 occurrence |
| **Harris, LSA, word2vec, embeddings LLM** | Espaces vectoriels sémantiques | **Antécédents massifs** du pipeline de signature (MiniLM-L12-v2) | **Précédés** ; le pipeline **dépend d'un artefact d'apprentissage** | `PORTEFEUILLE…:169` ; mécanique : `NIPADA_VULGARISATION.md:348` |
| **Schank, Miller, Quillian, Mikolov, Bengio, Pulvermüller** | ⚠️ Nœuds `reference_scientific` du graphe, **non** des références du noyau | Matériau de mesure de la prédiction V16 | **Décoratif** | `PREDICTION_V16_CORPUS_334_v0.1.md:21`, `:47` |
| **Shannon · Zipf** | Entropie (≈11 bits/mot) ; loi fréquence-longueur | Couche descriptive du pipeline | **Instruments (partiel / implémenté)** | `DOCUMENT_DE_CONTEXTE_v2.0.md:141`, `:140` |

### 2.6 Courants philosophiques comme matériaux de test (et comme contre-modèles)

Ces courants n'entrent pas au titre de fondations : ils sont **contenus de corpus** de la table V16, ou **cas de falsification locale** de H₀.

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **Aristote** | `aitia` — causalité ★★★ attendue | Matériau + **cas de falsification topologique** (§270b, « bottleneck ») | **Instrument de mesure** | `PREDICTION_V16_CORPUS_334_v0.1.md:22` ; `NIPADA_VULGARISATION.md:498`, `:720` |
| **Platon** | Timée (démiurge ★★) ; Formes hors du devenir ★ | Matériau de corpus | **Instrument** | `PREDICTION…:23` ; `NIPADA_VULGARISATION.md:470`, `:474` |
| **Stoïciens, Héraclite, Zénon, Épicure, Lucrèce** | Destin/causalité ★★★ ; flux ★★★ ÉVÉNEMENT ; mouvement ★★★ ; nécessité causale ★★★ | Matériau (GRECO_LATIN_AXIAL, n = 52) | **Instrument** | `PREDICTION…:22`, `:46` |
| **Hume, Kant, Marx, Holbach, Nietzsche, Descartes, Spinoza, Newton, Avicenne, Ghazali, Ibn Rushd** | causation ★★★ ; causalité centrale ★★★ ; causalité historique ★★★ ; déterminisme ★★★ ; causalité divine/naturelle et occasionnalisme ★★★ | Matériau (prédiction groupe par groupe) ; les textes islamiques sont un **cas de falsification** de H₀ (« limite de domaine », R² = 0,2623) | **Instruments** | `PREDICTION…:33-38` ; `NIPADA_VULGARISATION.md:488` |
| **Nāgārjuna / Madhyamaka / bouddhisme** | `pratītyasamutpāda` : « structure causale ★★, **conditionnelle plutôt qu'efficiente** » ; impermanence (`anitya`) ★★★ ; « vacuité, dépendance ★★/★★ » | **Seul contre-modèle explicite** de la causalité efficiente : la prédiction V16 y est « affinée » (★/★★ au lieu de la prédiction d'origine) | **Instrument / contre-modèle conceptuel** | `PREDICTION_V16_CORPUS_334_v0.1.md:15`, `:28-29` |
| **Taoïsme** | `wu wei` — « **non-événement** ★/★ » ; groupes CHINESE les plus faibles pour ÉVÉNEMENT | Contre-modèle de l'atome ÉVÉNEMENT | **Instrument / contre-modèle** | `PREDICTION…:30` ; `NIPADA_VULGARISATION.md:711` |
| **Confucianisme, védanta, stoïcisme, scepticisme** | Phrasèmes figés (`rectification of names`, `self-luminous consciousness`, `reason alone`) | Couche MWE du pipeline (§269 : 123 phrasèmes EN, 83 FR) | **Instrument** | `NIPADA_VULGARISATION.md:710-711` |

### 2.7 Théories de la transmission et appareil physique

| Entrée | Thèse attribuée | Fonction | Statut | Mentions |
|---|---|---|---|---|
| **H₀** : `d_lex ∝ d_topo^α`, α = 2/3 | « la distance sémantique entre deux textes est une fonction linéaire de leur distance topologique dans le graphe de transmission » | Hypothèse centrale de l'étage descriptif | **FALSIFIÉE hors échantillon** : « non généralisant hors échantillon (**rejet documenté**) », OOS text-level 0,03-0,07 → « **instrument historique** » | `NIPADA_VULGARISATION.md:358` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:138`, `:200` |
| **KPZ, polymère dirigé, Čencov / Fisher-Rao, faisceaux, fibration** | α = 2/3 = exposant KPZ 1+1 ; métrique de Čencov ; recollement, obstruction H¹ | **Instruments facultatifs** | **Rétrogradés** : « instruments facultatifs […] jamais critère » ; **M1 INFIRMÉ** (Hellinger 0,877643 < L2 0,909139) ; **L1-L6 indéterminés ou infirmés** | `DOCUMENT_DE_CONTEXTE_v2.0.md:96`, `:113` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:139`, `:168` ; `PORTEFEUILLE…:115-123` |
| **Théorème de Fermeture** | « toute densification dégrade » | Garde-fou : graphe gelé | **Contrainte opérationnelle retenue** | `DOCUMENT_DE_CONTEXTE_v2.0.md:112`, `:156` |
| **Cavalli-Sforza & Feldman, Boyd & Richerson, stemmatique (Lachmann)** | Transmission culturelle quantitative | **Antécédents reconnus** | **Précédés** | `AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE_v0.1.md:14` ; `PORTEFEUILLE…:170` |
| **Boole** | Maillon de la généalogie « Leibniz → Boole → Gödel » | Généalogie de l'encodage arithmétique | **Décoratif** | `AUDIT…:13` |
| **symthaea-core (HDC), LLM-injectivité (arXiv 2510.15511), NSM-LLM (2025)** | Travaux adjacents : « le champ bouge vers notre critère » | **Positionnement d'originalité** | **Adjacents, non précédents** | `AUDIT…:18-24`, `:32` |

### 2.8 Piège d'homonymie, et portée réelle des absences

**Bertrand Russell** figure 10 fois dans `NIPADA_VULGARISATION.md` — mais il s'agit de **Charles Taze Russell** (millénariste, *Parousia* 1878, filière C, `:441`). **Le Russell logicien (Principia, théorie des types) est absent** ; idem **Miller** (prédicateur) ≠ Miller du NSM. Les absences recensées (Bhartṛhari, Saussure, Hjelmslev, Benveniste, Fillmore, Lakoff, Fodor, Whitehead, Bergson, Rovelli, Husserl, Heidegger, Hegel, Frege, Wittgenstein, Spencer-Brown, Bateson, von Foerster) ne sont **pas des oublis documentaires** : elles sont cohérentes avec la doctrine D8 — un auteur n'entre au dossier que s'il est *cité comme convergeant* (les six) ou *instrumenté comme spécification* (V16). Les quatre absences **signifiantes** sont : **Frege/Russell/Wittgenstein** (aucune généalogie analytique revendiquée, alors que « le sens est la preuve » est une thèse proche de la sémantique fondationnelle de Prawitz/Dummett, jamais citée), **Saussure/Hjelmslev** (le structuralisme européen n'est jamais convoqué malgré « Pāṇini fondateur du structuralisme formel »), **Fillmore** (les *frames* sont absents alors que la sémantique de V16 mobilise Jackendoff et Pustejovsky), **Spencer-Brown/Bateson/von Foerster** (la cybernétique de la distinction — la « différence qui fait une différence » — n'est pas revendiquée, bien que l'atome DIFFÉRENCE soit l'un des quatre Éléments-Mères).

---

## 4. Résultats empiriques (chiffres exacts)

### 4.1 Étage 2025 (Panini-FS) — **classé « non vérifié » par le projet lui-même**

| Mesure | Valeur | Contexte (n, corpus) | Fichier:ligne |
|---|---|---|---|
| Réutilisation de patterns (titre) | **29,2 %** | 10 formats réels | `PANINI_WHITEPAPER.md:12`, `:61`, `:621` |
| Réutilisation recalculée, mêmes données | **14,1 %** | R = 48 / (10 × 34) | `PANINI_WHITEPAPER.md:204`, `:537` |
| Réutilisation famille RIFF | **67 %** (4 patterns sur 6) | WebP, WAV | `PANINI_WHITEPAPER.md:546` |
| Taux conservateur (65 formats) | **18 %** | 234 / (65 × 20) | `PANINI_PHILOSOPHY_ANALYSIS.md:431` |
| Plage selon famille | **~18-67 %** | — | `PANINI_PHILOSOPHY_ANALYSIS.md:500` |
| Patterns | **34 utilisés / 43 définis** ; **20** primitives estimées | 10 formats / 65 extractors | `PANINI_WHITEPAPER.md:520`, `:540` ; `PANINI_PHILOSOPHY_ANALYSIS.md:429` |
| Réduction de code | **95,5 %** (150 000 → 6 700 l.) ; 22×/format | 5 bibliothèques C vs engine Python | `PANINI_WHITEPAPER.md:12`, `:574` |
| Complexité | **O(√N)** puis ≈150×, **32×** à N = 10 | modèle `k(N) ≈ 10√N + 10` | `PANINI_WHITEPAPER.md:51`, `:263`, `:270` |
| Reconstruction bit-perfect | **5/10** (§5.2) ; **5/7** (§6.1) ; **5/65** (`PHILOSOPHY_ANALYSIS:352`) | PNG, JPEG, GIF, WebP, WAV | `PANINI_WHITEPAPER.md:515`, `:626` |
| Tests | **29/29** (100 %) | pytest 8.4.2 | `PANINI_WHITEPAPER.md:516` |
| Performance | **10-20×** plus lent | PNG 303 B : 100,67 ms | `PANINI_WHITEPAPER.md:638`, `:590` |
| « Théorème Pāṇinien » | O(1) + O(N) linéaire **vs** O(N²) | « Complexité(N formats) » | `PANINI_PHILOSOPHY_ANALYSIS.md:207-212` |
| **Avertissement du projet** | « **Métriques 2025 […] ⚠️ non vérifiées — produites par agents IA** (règle 21/04/26) » | v2.0 §4.2 ; v3.0 §4 | `DOCUMENT_DE_CONTEXTE_v2.0.md:125` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:144` |

**Lecture rigoureuse** : le 29,2 % du résumé ne figure dans aucun calcul du corps (14,1 %) ; 5/7 contredit 5/10 ; le 95,5 % compare un prototype Python à des bibliothèques C optimisées — comparaison que le whitepaper juge lui-même non pertinente pour la performance. **Affirmés, non établis.**

### 4.2 Étage 2026 — corpus descriptif

| Mesure | Valeur | Contexte (n, graphe) | Fichier:ligne |
|---|---|---|---|
| R² « honnête » | **0,6137** (vs 0,6718) | 100 textes, v16p, 27 doublons de signatures retirés | `NIPADA_VULGARISATION.md:462`, `:655` |
| R² prophétiques | **0,5980** | 116 textes, 1 056 paires, v16p | `:463-464` |
| R² 3 filières | **0,6248** | 116 textes, 1 025 paires, z = 431,2, p = 0,000 | `:465`, `:682` |
| R² Mengzi | **0,6261** (ΔR² = +0,001) | 117 textes, 1 070 paires | `:468` |
| R² Platon/Aristote | **0,4751** total ; 0,4136 (grec×signé) ; 0,5866 (intra-signé) | 149 textes, 2 719 paires, v19 (22 971 arêtes) | `:473-474` |
| R² §272 | **0,5619** (V16, 75 docs) ; **0,3496** (V17) ; **0,4497** (V16, 79 docs) | graphe v20 (1 800 nœuds, 23 003 arêtes) | `:733-735` |
| Permutation | **p = 0,000**, z = **24,6** (V16), z = 17,9 (V17), μ_null = 0,013 | 1 000 shuffles | `:734` |
| δ_restitution | moyen **0,229** ; min **0,018** ; max **0,409** ; IQR ~0,19-0,28 | 82 textes fragmentés | `:512-515` |
| LOO | **11 outliers**, **38 contributeurs**, **67 neutres** ; 13/16 prophétiques contributeurs | 116 textes, v18p | `:492` |
| Poids des canaux (V_OPT v5) | `{direct: 0.05, translation: 0.05, indirect: 1.0}` → indirect **20×** le direct | §220 | `:372-376`, `:561` |
| Corpus signé | 100 → 117 → 120 → 149 textes ; 1 764 nœuds / 22 918 arêtes (v15s) | §259-§271 | `:368-369`, `:474` |
| Limite de domaine de H₀ | R² = **0,2623** avec 4 textes islamiques (vs 0,6248) | §268b | `:467`, `:488` |

### 4.3 Verdicts réellement tombés (registre de campagne, 28-29/08/2026)

Toutes les lignes : `PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md` §7 (`:106-134`), sauf mention contraire.

| Test | Prédiction | Résultat mesuré | Verdict |
|---|---|---|---|
| **G3** calibrage | R² = 0,909139 | R² = **0,909139** (655 paires : 459/180/16) | ✅ reproduction bit-exacte (`:113`) |
| **G1** tests | 588+ passés | **722 passed, 1 skipped** ; puis **846 verts, 1 ignoré** (`v3.0:194`) | ✅ (`:110`) |
| **G2** DTP | 48/48 = 0 % WER | `dtp_identity_rate = 1.0` | ✅ **mais requalifié** : « contrôle de compilation (ré-émission de tokens) ≠ restitution générative » (`v3.0:141`) |
| **H₀′ moderne** (hold-out) | R² ≈ R² officiel | train CV-paires 0,44-0,58 ; **OOS text-level (219 paires) R² = 0,068**, Spearman 0,21 | **REJETÉ** (`:111` ; `v3.0:200`) |
| **G4** hold-out | geler ~20 % | 23/114 textes (20,2 %), seed 20260908 | ✅ (`:114`) |
| **M1** Hellinger | ≥ 0,904 | R²_H = **0,877643** (L2 = 0,909139) | **INFIRMÉ** → L2 conservée (M3) (`:121`, `:123`) |
| **M2** 56 sous-atomes | R²(56, H) ≈ R²(14, H) | analytique-14 ≈ 0,44 > 56-dim 0,32 > lexique-14 0,19 > lexique 0,08 | INDÉTERMINÉ / comparatif (`:122`) |
| **L1-L3** exposants | 0,667 ; 0,333 ; α_local → 2/3 | γ ≈ 0,18 ; γ(int) ≈ −0,03 ; γ_e ≈ 0,44 ; α_aff ≈ 0,82 | **INDÉTERMINÉ** — « pas de pur power-law sur la gamme » (`:115-117`) |
| **L4** α par canal | ±0,02 | étendue 0,15-0,59 ; α_aff 0,29-3,96 | **INFIRMÉ au sens spec** (`:118`) |
| **L6** PC1 | ≥ 80 % | **PC1 = 47,0 %** | **INFIRMÉ** — « dimension transverse 1+1 non justifiée » (`:120`) |
| **A2-P1** redondance TRANSMISSION | corr < 0,85 | corr(TRANSMISSION, 455) = **−0,156** ; corr(TRANSMISSION, OPÉRATION) = **+0,100** | ✅ **partiel** — 55 textes EN modernes seulement (`:124`) |
| **A2-P2/P3** | gradient monotone ; R² ≥ 0,904 | canaux orientés non extraits ; projection 15-dim non implémentée | INDÉTERMINÉ (`:125-126`) |
| **A2-P4** DTP 15-dim | 48/48 | `compile()` indépendant du nombre d'atomes | ✅ factuel, caveat glouton (`:127`) |
| **A1** ablation 14× | H₀ + DTP stables | pipeline non paramétrique en nombre d'atomes | **BLOQUÉ** (`:128`) |
| **A3** prédiction V16 | table vérifiée | non exécutée | **BLOQUÉ** (`:129`) |
| **A4** combiné | — | subordonné à A2+A3 | BLOQUÉ (`:130`) |
| **R1/R2** restitution | WER = 0 (1 000 textes) | 0 % WER sur 339 extraits EN ; 3 domaines (technique 18/18, fiction EN 24/24, FR 18/18) ; oral/presse absents | PARTIEL / ✅ 3 domaines (`:131-132`) |
| **R3** artefacts bit-perfect | WER = 0 | pont Panini-FS (Porte G5) | INDÉTERMINÉ (`:133`) |
| **Graphe ontowave** | 15 881 nœuds / 43 931 liens | `nodes = 15 881 ✅, links = 43 931 ✅` (+ 10 722 edges d'ancrage V14) | ✅ (`VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md:20`) |
| **Encodage leibnizien** | atomes = premiers, produits = molécules | ω_V14 documenté ; « code de projection à re-vérifier » | 🟡 **partiel** (`VERIFICATION…:19`) |
| **Synthèse DTP « par SAT »** | « le SAT-solver synthétise le programme » | `compile()` est **glouton et déterministe**, aucune recherche SAT | ❌ **écart narratif/code** (`VERIFICATION…:22`) |

### 4.4 Noyau formel (mesuré, livré)

Théorèmes arithmétiques dérivés : **20** (`ROADMAP_NOYAU_v1.0.md:15`) · certitudes intégrées : **27 / 13 domaines** (`DOCUMENT_DE_CONTEXTE_v3.0.md:196`) · corpus d'or : **42 entrées** puis **45/45** reproduits par **3 checkers** (`ROADMAP:28`, `:145`) · complétude de ℝ **livrée** (`:83-86`), ordre total **non livré — négatif documenté** (`:87-90`) · exploitation corpus réel : **48 %** des phrases de contenu, **96 %** de celles avec un verbe du lexique — « borne **lexicale**, pas grammaticale » (`DOCUMENT_DE_CONTEXTE_v3.0.md:198`) · réflexion : distribution de ℚ **vérifiée en secondes**, bute sur la profondeur de récursion (~centaines de monômes) → jalon J7 (`ROADMAP:55-58`).

---

## 5. Décisions et renversements

### 5.1 Décisions structurantes

| # | Décision | Date | Fichier:ligne |
|---|---|---|---|
| D1 | **Un noyau commun** à NIPADA / Panini-FS / PanLang, avant toute application | 28/08/2026 | `DOCUMENT_DE_CONTEXTE_v2.0.md:19-33` |
| D2 | **Séparation noyau iso (inférence) / NIPADA (description)** : « le noyau ne décrit jamais — il infère » | 28/08/2026 | `v2.0:60` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:176` |
| D3 | **Versionnement couplé** : on teste le couple (noyau, NIPADA), pas le noyau seul | 28/08/2026 | `v2.0:62-78` |
| D4 | **Ni R², ni beauté, ni couverture** ne sont le critère de sortie | 28/08/2026 | `v2.0:96` |
| D5 | **Le noyau est un système formel** (termes, unification, tri-état, fondations) | 09/09/2026 | `v3.0:19`, `:56-68` |
| D6 | **Incomplétude assumée (Gödel)** : aucune revendication de complétude | 09/09/2026 | `v3.0:72-74`, `:182` |
| D7 | **« Le sens est la dérivation »** — la sémantique est la preuve, non la similarité | 09/09/2026 | `v3.0:174` |
| D8 | **Aucune tradition, culture ou implémentation n'est constitutive : des exploitations** | 09/09/2026 | `v3.0:45-48` |
| D9 | **Le verdict prime sur la prédiction** | 28/08/2026 | `GRILLE_ABLATION_V14_v0.1.md:70` |
| D10 | **« Jamais “nous sommes les premiers” — “combinaison non trouvée” »** | 29/08/2026 | `AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE_v0.1.md:44` |

### 5.2 Renversements internes (décisions annulées, avec la raison)

| Renversement | Décision initiale | Décision finale | Raison invoquée | Fichier:ligne |
|---|---|---|---|---|
| Statut du noyau | « noyau iso » = autosuffisance **ontologique** | autosuffisance **axiomatique** + incomplétude | intenable avec Gödel | `v3.0:20` |
| **Statut de V14** | « **fondation unique** », immuable (règle d'or 8) | « **vocabulaire candidat révisable** » ; règle 8 **abrogée** | « révisables par justification et ablation » | `v2.0:160` → `v3.0:142` |
| **Critère de sortie** | restitution **identique** (WER = 0) | **fidélité générative** sans copie + invariants | « le WER = 0 par copie est un **contrôle de compilation**, pas une preuve » | `v2.0:84` → `v3.0:22`, `:141`, `:164-165` |
| **Encodage leibnizien** | fondation technique du noyau | **choix d'implémentation** non requis | « le fait que la projection l'utilise **reste à vérifier** » | `v2.0:108` → `v3.0:134` |
| **DTP / dhātus** | « les opérateurs du langage », synthèse SAT | **implémentation historique** (gloutonne) à redéfinir | écart code/narratif constaté | `v2.0:110` → `v3.0:135` ; `VERIFICATION…:22` |
| **Loi H₀** (α = 2/3, R² = 0,909139) | « signal fort, fondation possible » | « **instrument historique** », non généralisant | rejet documenté hors échantillon (OOS 0,03-0,07) | `v2.0:112` → `v3.0:138`, `:200` |
| **KPZ / Čencov / faisceaux** | ancrage physique du noyau | **instruments facultatifs** | « jamais critère » | `v2.0:113` → `v3.0:139`, `:168` |
| **NIPADA** | « encyclopédie **en logique floue** » | **couche descriptive** : jamais dans les preuves | « le flou qualifie, il ne prouve pas » | `v3.0:25`, `:92-94` |
| **NSM-65 / hillclimbing** | voie explorée (2025) | **archivés** au profit de V14 | — | `v2.0:160` |
| **Nouveau module** | — | interdit tant que les tests ne passent pas | anti-dérive du 14/07 | `v2.0:157` |
| **Métriques 2025** | ressources de décision | « **non vérifiées par défaut** » | règle du 21/04/2026 | `v3.0:144` |

**Renversement réflexif remarquable** : la doctrine « aucune tradition n'est constitutive » est appliquée **au patrimoine du projet lui-même** (V14, DTP, dhātus, graphe, loi H₀, encodage leibnizien, NSM). §4 de la v3.0 s'intitule « **Reclassement des concepts hérités de l'historique d'implémentation** » et précise : « Ils ne sont pas niés : ils sont **situés** » (`v3.0:129`).

---

## 6. Artefacts produits (cités comme preuve dans le périmètre)

Noyau formel : `formalkernel/logic_core.py` (termes, unification, tri-état, SLD), `certitudes.py`, `core.py`, `demonstrations.py`, `exploit_grammar.py` (`v3.0:194-198`) · `nipada/falsification/noyau_certitudes_v1.json` (27 certitudes / 13 domaines, `:196`) · `exploit_corpus_v2.json`, `questions_corpus_v1.json` (`:198-199`) · `reels.py`, `extraction.py`, `reflexion_sound.py`, `cic.py`, `cic_named.py`, `cic_checker.cpp` (`ROADMAP:22-28`, `:50-53`, `:77-78`, `:114-122`).
Mesure : `ontowave_graph.json` (15 881 nœuds / 43 931 liens, `VERIFICATION…:20`) · `compute/trinary_machine.py`, `compute/semantic_synthesizer.py` (`:26-27`) · `nipada_fetch_corpus_v212f.py` (signature V14, couche MWE, commit `b9c50623`, `NIPADA_VULGARISATION.md:710`) · `signed_corpus_v271_merged.json`, `nipada_v271_graph_v19.json`, `nipada_v271_revalidation_v19.json` (`:727`) · `nipada_v272_graph_v20.json`, `r2_v16v17_extended_graph_v20.json`, `permutation_test_v272_v17.json` (`:731-736`) · `ambiguity_annotations.json` (15 textes annotés, `:519`) · `nipada_restitution_score.py` (`:508`) · `axeA_p1_subset_v1.json`, `nipada_holdout_v1.json` (`PORTEFEUILLE…` §7).
**Manquant** : le bootstrap anglais annoncé §5 de la proposition V15-τ — « **n'a jamais été écrit dans le dépôt** — rédigé ici sur le modèle des sections FR/DE » (`LEXIQUE_TRANSMISSION_V15_MULTILINGUE_v0.1.md:97-98`).

---

## 7. Vocabulaire introduit / abandonné

### 7.1 Termes forgés

| Terme | Source philosophique | Sens opérationnel | Statut |
|---|---|---|---|
| **nipada** (निपद) | Pāṇini : « primitive irréductible » | nom du projet / atome sémantique | retenu (`NIPADA_VULGARISATION.md:319`) |
| **sūtra, dhātu, pratyaya, saṃjñā, paribhāṣā, sandhi** | Pāṇini | règles, racines, affixes, métacatégories, méta-règles, fusion | **exploitations** (`PANINI_PHILOSOPHY_ANALYSIS.md:11-34`) |
| **Dhātu-FS, Sandhi-FS, Paribhāṣā-FS** | Pāṇini appliqué aux formats | patterns primitifs, composition, méta-règles | historicisés (`:215`, `:282`, `:312`) |
| **atome / molécule / composé / ω** | Leibniz (produits de premiers) | 6 = EXISTENCE ; ω_V7 = 510 510 ; ω_V14 = 13 082 547 408 856 533 030 | **choix d'implémentation** (`NIPADA_VULGARISATION.md:94-108` ; `v2.0:108`) |
| **« 4 Éléments-Mères »** (Nœud / Flux / Tension / Lien) | vocabulaire propre (« physique du sens ») | mapping sur {2, 3, 5, 7} | « implémenté (**mapping fonctionnel, non étymologique**) » (`v2.0:135`) |
| **V14, V15-τ, V16, V16-τ, V17** | nomenclature interne | jeux d'atomes | V14 candidat ; V15-τ/V16 bloqués ; **V17 = résultat négatif** (`NIPADA_VULGARISATION.md:733`, `:793`) |
| **TRANSMISSION(47) · molécule 455** | Peirce, Uexküll, Jakobson, Wierzbicka | passage d'un contenu d'un porteur à un autre ; 455 = 5×13×7 (rivale) | **candidat** ; P1 partiel (`PROPOSITION…V15…:47`, `:72`) |
| **CAUSALITÉ · ÉVÉNEMENT** | Wierzbicka, Jackendoff, Pustejovsky, Mel'čuk, Vendler, Davidson, Talmy | relation causale irréductible à OPÉRATION ; structure interne du changement | **candidat A3 bloqué** |
| **iso** | vocabulaire propre | fermé sur ses règles | **reformulé** (`v3.0:70`, `:140`) |
| **les six convergences** | Peirce, Jakobson, Dehaene, Ramsey, Uexküll, Wierzbicka | ancrage cognitif et sémiotique | **contrainte d'adéquation** (`v3.0:45-48`) |

### 7.2 Termes abandonnés / requalifiés

« **fondation unique** » (V14) → abrogé (`v3.0:142`) · **NSM-65 / hillclimbing** → archivés (`v2.0:160`) · **WER = 0** → « contrôle de compilation » (`v3.0:141`) · « **encyclopédie en logique floue** » → « couche descriptive » (`v3.0:25`) · « **Théorème Pāṇinien** » (O(1)+O(N)) → non repris hors de l'analyse 2025 (`PANINI_PHILOSOPHY_ANALYSIS.md:205`) · **Portes 1-5** → reformulées en portes G1-G5 (`v3.0:143`, `:156-166`).

---

## 9. Contradictions ou tensions repérées

1. **La tension constitutive du sujet** : la doctrine pose qu'« aucune tradition n'est constitutive » (`v3.0:48`), mais Pāṇini fournit le nom du projet, le nom des opérateurs (dhātus), le nom des primitives (nipada), l'architecture générative et le critère d'économie. La v3.0 nomme la tension sans la dissoudre : Pāṇini est, en pratique, **l'exploitation la plus structurante**.
2. **Leibniz à deux vitesses** : « **explicitement leibnizien** » (`PORTEFEUILLE…:168`) vs « **choix d'implémentation non requis par la théorie** » et « reste à vérifier » (`v3.0:134` ; `VERIFICATION…:58`).
3. **NSM simultanément antécédent massif et repoussoir** : « précédé, massif » (`PORTEFEUILLE…:167`) vs l'atome TRANSMISSION présenté comme un « **ajout aux primitifs NSM eux-mêmes** » (`PROPOSITION…V15…:36`). Deux thèses non conciliées.
4. **Chiffres 2025 qui ne recoupent pas** : 29,2 % (résumé) vs 14,1 % (calcul) ; 5/7 vs 5/10 vs 5/65 ; « 34 patterns » vs « 20 primitives » vs « 43 définis / 34 utilisés ».
5. **Table V16 construite sur un autre artefact** : la table est « complétée pour le corpus §334 » (`PREDICTION…:4`) mais s'appuie sur `tradition_label` du graphe v35 ; le document reconnaît que « groupes du graphe ≠ 114 textes exacts » et que le mapping reste à faire (`:60`).
6. **Protocole P1 non respecté littéralement** : P1 est spécifié « sur les signatures re-calculées des **114 textes §334** » (`PROPOSITION…V15…:109`) ; le verdict porte sur « **55 textes EN, modernes** » (`PORTEFEUILLE…:124`). L'écart de corpus n'est pas discuté dans la proposition.
7. **Deux graphes, deux ordres de grandeur, un seul nom** : graphe **de transmission** (1 753 nœuds / 19 951 arêtes, `v2.0:111` ; 19 967 arêtes, `PROPOSITION…V15…:38`) vs graphe **ontowave** du noyau (15 881 nœuds / 43 931 liens, `v3.0:137`).
8. **Lien canonique cassé** : toutes les sources renvoient à « `docs/ARCHITECTURE_NOYAU_NIPADA_v2.0.md` » ; le fichier est en réalité sous `research/docs/` (81 l.). Aucune des 10 sources ne cite le chemin correct.
9. **Les six convergences sont sous-documentées** : Ramsey, Dehaene et Jakobson ne reçoivent **aucune thèse développée** ; seuls Peirce, Uexküll, Wierzbicka et (dans le seul document V15-τ) Jakobson ont une glose. Une contrainte d'adéquation dont 3 des 6 membres ne sont pas spécifiés n'est pas testable.
10. **Le critère de sortie change de nature** : v2.0 = « WER = 0 » (mesurable) ; v3.0 = « fidélité générative sans copie » + invariants — que le document dit lui-même « **non démontrée** » (`v3.0:201`). Le nouveau critère est plus juste **et** moins mesurable que l'ancien.
11. **V16 : un pari adossé à rien de mesuré** : « V16 non exécuté : cette prédiction est un **pari documenté** » (`PREDICTION…:62`) ; le seul ajout d'atome testé, **V17, a échoué** (0,562 → 0,350, `NIPADA_VULGARISATION.md:733`) ; et §272 conclut « **V16 reste le meilleur modèle** » sur R² = 0,5619 obtenu sur 75 textes d'un corpus reconnu tronqué (102 sur disque).
12. **« Taux de succès : 100 % » (2025)** (`PANINI_PHILOSOPHY_ANALYSIS.md:516`) coexiste avec 5/65 formats reconstruits (`:352`) et un statut « ⚠️ non vérifiées » appliqué rétroactivement (`v2.0:125`).
13. **Chiffre mis en avant ≠ chiffre de travail** : §271 titre R² = 0,4751 (149 textes) alors que le meilleur chiffre « honnête » du tableau est 0,6248 (§266) sur un corpus plus petit ; aucun indicateur du chiffre « officiel » à retenir n'est donné au lecteur.
14. **`classify_channel`** : bug connu (`"indirect" contains "direct"`), documenté comme « comportement identique au script officiel §270 » et donc **non corrigé** (`NIPADA_VULGARISATION.md:500`, `:726`) — un verdict de canal repose sur une fonction erronée.
15. **La fiche 2 (whitepaper) se dit « Ready for peer review »** (`PANINI_WHITEPAPER.md:809`) alors que ses métriques sont classées « non vérifiées » et que sa thèse centrale (O(√N)) est un modèle ajusté (`α ≈ 10, β ≈ 10`) sur 10 points.

---

## 10. Synthèse en 15 lignes

1. Deux étages philosophiques distincts : un étage d'ingénierie pāṇinien (2025, formats binaires) et un étage sémantique formel (2026, noyau + NIPADA).
2. La doctrine de filiation tient en une phrase datée du 2026-09-09 : « Aucune tradition, aucune culture, aucune implémentation n'est constitutive du noyau : elles sont des exploitations » (`v3.0:48`).
3. Sont **constitutifs** : les mathématiques universelles (Euclide, Peano, Dedekind, Martin-Löf), la logique et son incomplétude (**Gödel**), **Ł3 de Łukasiewicz** comme échelle exacte ; le reste est exploitation ou instrument.
4. Les **six convergences** (Peirce, Jakobson, Dehaene, Ramsey, Uexküll, Wierzbicka) sont une **contrainte d'adéquation** — « ce que le langage doit pouvoir exprimer » — non un contenu.
5. **Pāṇini est l'exploitation la plus structurante** : nom, primitives, opérateurs, architecture générative — tout en étant déclaré non constitutif.
6. **Leibniz** est revendiqué identitairement (« explicitement leibnizien ») mais rétrogradé en **choix d'implémentation** non requis par la théorie.
7. Les antécédents linguistiques (Wierzbicka/NSM, Jackendoff, Pustejovsky, Mel'čuk, Chomsky, Montague) sont **audités et déclarés précédés** : « combinaison non trouvée », jamais « nous sommes les premiers ».
8. La **V15-τ** (TRANSMISSION(47), ω = 614 879 728 216 257 052 410) est un atome **processuel** justifié par Peirce, Uexküll, Jakobson et le **trou** du NSM ; falsifiable par P1 contre la molécule 455 (< 0,85).
9. Statut réel de V15-τ : **P1 partiel** (−0,156 sur 55 textes EN), P2/P3 **non exécutables**, P4 factuel ; **A1 (ablation) et A3 (V16) BLOQUÉS** — le noyau n'est pas paramétrique en nombre d'atomes.
10. La **V16** (CAUSALITÉ, ÉVÉNEMENT) est un **pari documenté** non testé ; le seul ajout d'atome réellement mesuré, **V17 (MENTAL_STATE), a échoué** (0,562 → 0,350).
11. **Mesuré** : 846 tests verts, 45/45 corpus d'or sur 3 checkers, complétude de ℝ livrée, R² = 0,909139 sur 655 paires in-sample, OOS **0,068**, M1 infirmé, L1-L6 indéterminés ou infirmés, PC1 = 47 %.
12. **Affirmé sans mesure** : O(√N), 95,5 % de réduction de code, 29,2 % de réutilisation, « Pāṇini avait raison » — l'étage 2025 étant classé « non vérifié (produit par agents IA) ».
13. **Falsifié ou reclassé par le projet lui-même** : V14 « fondation unique », le critère WER = 0, H₀ comme fondation, KPZ/Čencov/faisceaux comme ancrage, la synthèse DTP « par SAT », NSM-65.
14. Les trois **filiations les plus structurantes** : (i) **Pāṇini** (forme générative et vocabulaire) ; (ii) **Leibniz + Gödel** (encodage et incomplétude : double borne technique et épistémique) ; (iii) **Peirce–Jakobson–Uexküll** (la transmission comme contrainte d'adéquation, moteur de V15-τ).
15. L'ensemble constitue un **cas rare d'auto-reclassement documenté** : le projet applique à son propre patrimoine la règle qu'il applique aux traditions — cette fiche se lit donc comme une **généalogie critique**, non comme un panégyrique.

---

*Fiche S16 — établie après lecture intégrale des 10 sources (3 191 lignes).
Toute attribution d'auteur est citée `fichier:ligne` ; les mentions « ABSENT » signifient : non attesté dans
`research/philosophy-theory/` ni dans les 10 sources, vérification faite par recherche exhaustive du dossier.
Les sigles `v2.0` et `v3.0` renvoient à `DOCUMENT_DE_CONTEXTE_v2.0.md` et `DOCUMENT_DE_CONTEXTE_v3.0.md`.*
