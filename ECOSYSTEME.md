# Écosystème Panini ↔ Drave — carte des projets

**Version** : 0.13 — noyau à couches, universalité du domaine, refus des universaux nommés
**Date** : 2026-12-11
**Statut** : **descriptif**, non normatif. Ce fichier dit *qui fait quoi et comment les projets se
lient* ; il ne tranche aucune décision de fond. En cas de conflit, `CONTEXTE-IA.md` fait foi.
**Vérification** : chaque ligne a été contrôlée dans les dépôts locaux (`git log -1`) le
2026-12-11. Les points encore ouverts sont listés en §6.3.

---

## 1. Deux projets, trois régimes, une colle

**Panini** est l'**approche** : réduire l'information en décomposant le sens profond, de façon
réversible. Elle **repose sur deux régimes** — le **noyau** et **NIPADA** — pour décortiquer la
sémantique. **Drave** est le **substrat** : il fait tourner des modules, dans tous les régimes, et
les **permute** quand leur modèle est promu.

### 1.1 Les trois régimes — une échelle de promotion

| Régime | Statut du **fait** | Ce qu'il garantit | Promotion |
|---|---|---|---|
| **Neuronal** | une **proposition** | rien de garanti | → flou, quand le fait est **qualifié** (source, degré) |
| **Flou exécutable** (NIPADA) | une **hypothèse qualifiée** (degré [0,1], Ł3) | une **opération** tolérante à l'incertitude | → noyau, quand le fait est **démontré** |
| **Noyau** | une **certitude** — close et démontrée | la **fiabilité** | — (sommet) |

**Ce qui est promu est le fait, pas l'artefact.** Un **modèle éprouvé**, un **module de patchage**,
une **fonction utile** : chacun ne monte que **par le fait qui le justifie** — l'artefact est le
témoin d'exécution du fait. Et un fait est **empirique** (mesuré, avec son dispositif) ou
**démontré** (prouvé) : seul le démontré entre au noyau.

> **L'utilité motive la recherche du fait ; elle ne l'autorise pas.** Une fonction qui réduit la
> taille est *utile* — cela justifie qu'on cherche le fait ; cela ne tient pas lieu de fait.

**La promotion ultime est l'entrée au noyau** : le **fait** y devient **certitude** — fiabilité (il
est démontré) et rapidité (son exécution est déterministe, sans recherche). La **permutation** est le
geste d'exécution de la promotion — c'est le rôle de Drave. Domaine de validité : **Q25**.

**Chaque régime a aussi sa route d'évolution autonome.** La promotion est une dynamique
**verticale** ; chaque étage progresse **horizontalement** de son côté — meilleurs modèles
neuronaux, meilleures règles floues, plus de théorèmes au noyau. Un module peut donc s'améliorer
sans changer d'étage.

**Le noyau doit s'auto-exploiter.** Une preuve n'est pas seulement un fait : elle ouvre une
**optimisation** — règle de réécriture, procédure de décision, spécialisation, cache, extraction.
La machine de Turing prouve mais n'est pas efficace ; c'est la **réflexion** (prouver un décideur,
puis l'exécuter) qui rend le noyau rapide. Sans auto-exploitation, « plus rapide au noyau » reste
une intention — et le maillon est **entièrement à faire**.

**Le noyau échappe à la mémorisation par partition.** Là où un expert se spécialise sur un contenu,
un fait mathématique vaut sur **toute la classe de structures** que décrivent ses hypothèses. Son
`D` n'est pas un pré carré : c'est une **classe**.

**Un noyau à couches.** Les faits se stratifient par la **force de leurs hypothèses** (au sens de la
mathématique inverse) : plus les hypothèses sont faibles, plus `D` est large, plus le fait est
universel — et moins il dit. Le noyau utile vit dans les faits à hypothèses **structurelles** :
généraux sans être vides.

> **L'universalité est une propriété du domaine, pas du vocabulaire.** Les universaux nommés — V14,
> dhātus, racines sanskrites — sont des **candidats questionnables**, pas des fondations. Le `D`
> universel n'est pas une liste de primitives : c'est la classe des structures où les formes
> tiennent **sans hypothèse de contenu**.

> **Trois régimes, pas deux.** Le noyau **prouve**, l'exécution floue **qualifie**, le neuronal
> **propose**. Rien ne remonte comme preuve : une sortie neuronale est une **hypothèse** au régime
> flou ; une hypothèse ne devient certitude que par **dérivation** au noyau.
>
> **La grammaire d'exploitation n'est pas un régime** : c'est l'**opérateur de traduction** du
> régime flou (`formalkernel/exploit_grammar.py`) — parsing ⇄ génération, projection → hypothèses.
>
> **Écart doctrinal (2026-12-11).** `CONTEXTE-IA.md` §2 décrit **deux** niveaux, la vision v3.0
> aussi, et le journal du 2026-07-02 revendiquait « **zéro réseau neuronal** ». Le régime neuronal
> est une **addition** à la doctrine — amendement proposé, non appliqué. Statut logique de
> l'intersection : **Q12**.

### 1.2 Drave — l'hôte, la colle et les modèles natifs

**Drave = moteur IA, et l'hôte.** Il n'**est** aucun des trois régimes : il fonctionne **dans tous**,
et il permute les modules dont le **fait** est promu.

**« Natif » est une qualité du modèle, pas un second moteur.** Drave charge des modèles **standard**
(importés, non natifs) ; un modèle est **natif Drave** quand il est stocké dans le **format propre à
Drave** et exploite l'architecture par **flux d'événements**. Un modèle natif peut être **neuronal,
flou ou noyau** : le multi-mode est l'éventail des régimes, pas une propriété du moteur.

**NIPADA est une source pour Drave.** `nipada-public` porte le **savoir commun et public** ; des
**forks privés** de `nipada-public` portent le **savoir confidentiel** et les dépôts privés. Le
moteur consomme les deux, et ne publie que ce que la branche publique autorise.

```mermaid
flowchart LR
  Ne["Neuronal<br/>propose"] --> Fl["Flou exécutable<br/>qualifie"] --> No["Noyau<br/>prouve"]
  Dr["Drave — colle<br/>permutation de modules"] -.-> Ne
  Dr -.-> Fl
  Dr -.-> No
```

| Drave fournit | Panini fournit |
|---|---|
| le bus d'événements, les blocs substituables | les régimes et leurs critères |
| la **permutation** des modules promus | le noyau où la promotion ultime aboutit |
| l'exécution dans **tous** les régimes | la **fiabilité** et la **rapidité** au sommet |

> **Conséquence sur D3 — Drave est l'hôte, toujours.** Les modules Panini s'exécutent **dans**
> Drave ; le couplage est **hôte / invité**, unidirectionnel. Ce n'est pas un échange documentaire :
> c'est une **incorporation**. La forme du chargement reste à définir ; le sort des services est
> **Q9**.

> **Optimisation par MoE (Q25).** Drave s'optimise en **mixture d'experts** : chaque expert est un
> module spécialisé sur un **domaine**, et le routage est justifié par le **domaine de validité des
> faits** — un expert dont le fait vaut sur `D` traite `D`. Deux routages coexistent : **appris**
> (exploration, instrument) et **fondé sur les faits** (garantie).

> **Conséquence de D23.** Drave tient un **registre des faits** et ne permute un module que sur le
> **fait** qui le justifie.

### 1.3 Panini-FS — la compression à dictionnaire sémantique

Panini-FS est l'**application** de l'approche : une **compression extrême** dont le **dictionnaire
est le noyau + NIPADA**, plus des **patchs** déterministes qui ferment la reconstruction.

**Le flou est dans l'encodage ; la fermeture est déterministe.** L'analyse peut être neuronale ou
floue — plusieurs lectures possibles ; le **décodage**, lui, est une fonction déterministe de
`(représentation, dictionnaire versionné, patchs)`. Même entrée, même sortie, au bit près.

| Élément | Rôle dans le codec | Régime |
|---|---|---|
| **Noyau** | le dictionnaire des **structures** | certitude |
| **NIPADA** | le dictionnaire des **contenus** | flou |
| **Patchs** | corrections déterministes (regex, substitutions), **stockées dans le contenu** | déterministe |
| **Fonctions** | motifs appris, ajoutés au dictionnaire lors d'une nouvelle version | candidat |
| **Stockage atomique** | conserver les unités, le dictionnaire **et** les patchs | — |

**Règle des patchs.** Un patch est la **trace d'un échec** de la reconstruction — pas une astuce qui
le dissimule. Il **voyage avec le contenu**, pas dans le dictionnaire : un cas isolé ne justifie pas
une version. Chaque patch nomme le contenu et l'écart qu'il compense.

**La boucle de versionnement.** Un contenu **porteur de patchs** est un signal : il indique un motif
que le dictionnaire ne sait pas encore exprimer.

1. **Encoder** avec `Dᵢ` ; les écarts résiduels deviennent des patchs, stockés dans le contenu.
2. **Détecter** les contenus porteurs : c'est le corpus candidat de la version suivante.
3. **Extraire** le motif commun et l'ajouter comme **fonction** → `Dᵢ₊₁`.
4. **Ré-encoder** tous les objets de `Dᵢ` avec `Dᵢ₊₁` : ils doivent **rétrécir** ; les anciennes
   versions peuvent alors être retirées.

> **Extension conservatrice.** `Dᵢ₊₁` **ajoute** des fonctions, n'en retire ni n'en modifie aucune,
> et l'encodeur reste libre de l'ignorer. Alors la taille ne peut pas augmenter : « tous les objets
> rétrécissent » devient une **propriété**, pas un espoir.

> **Généralisation avant entrée.** Une fonction n'entre dans `Dᵢ₊₁` que si elle réduit **plusieurs
> contenus indépendants**, pas seulement celui qui l'a révélée. Sinon c'est un patch déguisé en
> fonction, et le dictionnaire devient une liste de cas particuliers.

> **Ce que la boucle produit : des candidats, pas des formes.** Une fonction apprise par résidu est
> une **hypothèse** (induction). Elle vit dans le dictionnaire du codec avec le statut *candidat* ;
> elle n'entre au noyau que par une **preuve** (I11). Confondre les deux, c'est laisser la
> compression étendre le noyau — ce que I9–I11 interdisent.

**Trois tests distincts** : **fidélité** (`décodage == original`), **déterminisme** (même entrée →
même sortie, au bit près), **traçabilité** (chaque patch nomme son échec).

Trois règles, pour que la compression ne redevienne pas le critère :

1. **Resynthèse à l'identique = test d'intégrité** à dictionnaire et patchs figés — pas une preuve
   de sens. C'est le « WER 0 % » de `CONTEXTE-IA.md` §9 : un contrôle de compilation.
2. **Le taux de compression est un instrument** (I1–I4), jamais le critère — et il ne vaut que sur
   du contenu **inédit**, à dictionnaire figé (sinon, c'est la circularité de I7).
3. **Le dictionnaire et le format des patchs se versionnent avec l'archive** : sinon la fermeture
   n'est plus déterministe et les archives anciennes deviennent indécodables.

**Le corpus d'évaluation** est public et **inédit** : par exemple la collection
[Nemotron pre-training datasets](https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets)
de NVIDIA. Il doit être **disjoint** de ce qui a servi à apprendre le dictionnaire. Une règle en
découle : **une affirmation publique exige une preuve publique** — un corpus privé peut valider en
interne, il ne peut pas fonder une revendication publiable.

> La compression n'est pas le but : c'est la **conséquence** d'une couverture sémantique. Un contenu
> se compresse quand le dictionnaire sait l'exprimer ; sinon il reste en littéral. Optimiser le taux
> directement, c'est le piège (I5).

> **La compression qui évolue est une forme d'intelligence** — à condition d'en faire une
> **compréhension** par les **promotions** et les **recompressions**. Formule de travail : *la
> compréhension est la compression qui survit à la promotion*. Deux garde-fous : le gain doit tenir
> sur du contenu **inédit** (sinon c'est de la mémorisation), et la fonction doit **résister à la
> preuve** (sinon c'est de la syntaxe).

### 1.4 Versionnement — git

Le dictionnaire n'a pas de versioning maison : **c'est git**. Une version est un **commit** (ou un
tag) ; une archive référence le **SHA** du dictionnaire qui la décode.

| Git | Ce qu'il porte ici |
|---|---|
| **commit / tag** | une version du dictionnaire (`Dᵢ`) |
| **branche publique** | les versions dérivées de contenus **publiables** |
| **forks privés** de `nipada-public` | le **savoir confidentiel** : dépôts privés, branches privées |
| **rebase** | le **ré-encodage** d'objets sur une nouvelle version — la migration |
| **merge** | la combinaison de fonctions apprises sur des lignes différentes |
| **historique** | la traçabilité des patchs et des fonctions ajoutées |

**Ce que git ne donne pas** : la décodabilité. Une archive reste lisible tant que le commit du
dictionnaire qu'elle référence **existe encore**. « Garder discrètement les anciennes versions »
veut dire : garder les commits accessibles (branches privées, tags non publiés), pas les supprimer.

> **Rebase ≠ réécriture gratuite.** Ré-encoder une archive sur `Dᵢ₊₁` change sa représentation ; il
> faut vérifier la **fidélité** avant de retirer `Dᵢ`, sinon l'archive devient indécodable.

> **Public / privé.** Le savoir **commun** vit dans `nipada-public` ; le savoir **confidentiel** vit
> dans des **forks privés** de ce dépôt. Le dictionnaire qui dérive d'un corpus privé reste privé ;
> le public ne voit que la face publique.

> **Conséquence sur la publication des objets.** La visibilité d'une archive est **bornée par celle
> de son dictionnaire**. Publier un objet encodé en privé exige soit de publier le dictionnaire
> (risque de fuite), soit de le **ré-encoder** avec le dictionnaire public (perte de taux).

### 1.5 Les services

| Service | Projet | Rôle |
|---|---|---|
| **Affichage** | OntoWave | données **sémantiques et neuronales** (en attente, D9) |

OntoWave n'est ni un régime ni une application de compression : c'est la **vue** sur les données des
régimes.

---

## 2. La carte

### 2.1 Panini — l'approche et ses services

| Projet | Emplacement | Rôle | Dernier commit | État |
|---|---|---|---|---|
| **Panini** (hôte) | `Panini/` | hôte : documentation, orchestration, submodules, `src/panini_engine` | 2026-10-22 | actif |
| **research** (Panini-Research) | `Panini/research/` | **laboratoire** : noyau formel CIC-lite + **NIPADA, couche descriptive** — l'ensemble = **NIPADA, produit** | 2026-10-25 | actif |
| **Panini-FS** | `Panini/modules/core/filesystem/` | **compression à dictionnaire sémantique** (noyau + NIPADA + astuces), **interface de virtualisation** et **stockage atomique** (cible) ; capital actuel : moteur Python 7 couches, round-trip **extraction ↔ régénération** (POC E2) — **pas** de FS Rust/FUSE | 2026-04-13 | **en attente** — D8 |
| **OntoWave** | `Panini/modules/ontowave/` | **affichage de tout type de données — sémantiques et neuronales** (cible) ; aujourd'hui : visualisation ontologique TypeScript | 2026-08-05 | **en attente** — D9 |
| **nipada-public** | `Panini/modules/core/knowledge/` | **face publique du dictionnaire** et de l'encyclopédie (contenu publiable seulement) ; miroir du labo jusqu'à une version stable | 2026-09-08 | **gelé** — D10 |

> **Correction de description (2026-12-11).** Le README de Panini-FS annonce un « écosystème de
> compression sémantique » avec `CORE/`, FUSE3, RocksDB et Tantivy. Sa propre roadmap du
> 2026-02-21 (`Copilotage/ROADMAP_PANINI_FS.md`) qualifie cette structure de **fictive** : aucun
> code Rust (vérifié : **0 fichier `.rs`**), pas de package installable, 29/31 workflows CI
> désactivés **à cette date**. Le capital réel est un **moteur Python de 7 couches** (14 langues, 34 atomes,
> `SANDBOX/dolt-concept-store/seven_layers_engine.py`) et un **round-trip texte ↔ atomes** (POC E2).
> C'est ce capital qui existe aujourd'hui ; l'**interface de virtualisation** et le **stockage
> atomique** restent à construire.

> **OntoWave — cible, pas acquis (2026-12-11).** Le dépôt ne contient **aucune référence
> « neurale »** : l'affichage de données neuronales est une **cible** à construire, pas une
> capacité existante. Aujourd'hui : visualisation ontologique TypeScript.

> **nipada-public — le miroir est partiel (2026-12-11).** Le mécanisme existe
> (`research/scripts/publish_nipada.py`) mais ne publie que **deux artefacts** — graphe et
> spécification API — vers `deployments/nipada-public` : **pas les fonctions du dictionnaire**. La
> face publique est donc encore une encyclopédie sans codec ; c'est l'écart à combler avant dégel.

**Dormants** — dix submodules, échafaudages de 2025 (5 à 27 fichiers : un `README` et des gabarits
`copilotage/`, sauf `speckit` et `execution` qui ont un contenu propre) :

- `2025-08-30` — `orchestration/cloud`
- `2025-09-06` — `data/attribution`, `missions/autonomous`, `data/ingestion`,
  `orchestration/execution`, `publication/engine`, `core/semantic`, `reactive/ultra-reactive`
- `2025-10-02` — `shared/speckit` (règles et constitutions)
- `2025-11-12` — `orchestration/colab`

> Leur présence dans `.gitmodules` coûte du contexte à chaque exploration. **Décision D2
> (2026-12-11) : marqués dormants, `.gitmodules` inchangé** — un retrait serait une opération
> séparée, à décider sur pièces.

### 2.2 Drave — la colle transversale

| Projet | Emplacement | Rôle | Dernier commit | État |
|---|---|---|---|---|
| **Drave** | `Qtrinet/` | **moteur d'inférence par flots** : bus d'événements, blocs substituables, AER | 2026-12-11 | actif |
| **Modèles natifs Drave** | format Drave | **qualité, pas un projet** : stockés au format Drave, optimaux sur les flux | — | D19 |
| **drave-structures** | `Qtrinet/tools/structures/` | banc d'interprétations candidates → banque de structures validées | 2026-11-20 | actif |

`drave-structures` est un submodule de Drave (URL locale). Sa sortie — des structures validées par
un humain ou un grand modèle — est un **corpus d'entraînement** pour Drave. Rôle à confirmer — Q7.

> **Chantier en cours (D11, 2026-12-11).** L'architecture de Drave doit être **révisée en
> profondeur et documentée avant d'aller plus loin**. Cette moitié de la carte est donc
> **provisoire** : elle décrit l'existant, pas la cible.

### 2.3 Hors périmètre (décidé le 2026-12-11)

| Projet | Emplacement | Pourquoi hors carte |
|---|---|---|
| **Pensine** (web, plus, plugins) | dépôts séparés | famille séparée : « app finale » de l'architecture 2025, absente des documents Panini postérieurs à `CONTEXTE-IA.md` |
| **lig-fr / lig-en / lig-zh / fonofonts** | dépôts séparés | typographie à ligatures OpenType ; **aucune référence** dans Panini ni Drave |
| **copilotage** (+ `copilotage-shared`, `Panini-CopilotageShared`) | `Panini/copilotage/` et dépôts | infrastructure d'agents, dormant depuis 2025 ; ne porte aucune décision de fond |

Ces projets restent des **voisins** : on peut les citer, jamais les faire entrer dans un flux
Panini ↔ Drave sans une nouvelle décision datée.

---

## 3. Ce qui traverse le pont

Deux flux seulement, et deux sens distincts :

```mermaid
flowchart LR
  R["research — Panini"] -->|"théorie : généalogie, avertissements<br/>méthode, cadres"| D["Drave — Qtrinet"]
  D -->|"instruments : mesures de retrieval,<br/>alignements, contrôles"| R
```

| Sens | Ce qui passe | Où cela atterrit |
|---|---|---|
| Panini → Drave | la **théorie** : généalogie des langues, avertissements méthodologiques (surface ≠ filiation), cadres | `Qtrinet/docs/theorie/genealogie-des-langues.md` |
| Drave → Panini | des **instruments** : mesures, alignements, contrôles — lus comme exploration, jamais comme preuve | rapports Drave (`Qtrinet/reports/`) |

**Ce qui ne traverse pas, dans aucun sens :**

- un **chiffre** Drave ne devient jamais un **critère** Panini (I1–I4) ;
- une **forme** Panini ne dépend jamais d'une **donnée** Drave (I9–I10) ;
- un **corpus validé** par Drave n'entre pas dans une **dérivation** — il peut entrer dans
  l'encyclopédie, avec sa source et son statut d'hypothèse.

### 3.1 Liens prévus, non actifs

**D8 (2026-12-11, réponse à Q3).** Panini-FS est **en attente de l'évolution du reste**, mais il
doit redevenir d'actualité **dans Drave**, pour le volet **déterministe d'extraction-régénération**.
Sa nature (Q8) : une **interface de virtualisation de fichiers + stockage atomique** — c'est cette
interface que Drave utiliserait.

**D9 (réponse à Q4).** OntoWave doit redevenir d'actualité pour **afficher tout type de données,
sémantiques et neuronales** : il sert donc les deux pôles, pas seulement Panini.

Aucun de ces branchements n'est qualifié — import, CLI, service, ou simple reprise d'idées (Q9).
Tant qu'ils ne le sont pas, **D3 reste vrai pour l'existant**.

---

## 4. Frontières — la règle de non-contamination

1. **Aucun critère partagé.** Si les deux projets optimisaient la même grandeur, la circularité
   (I7) reviendrait par la porte de derrière : le même auteur mesurerait son dispositif des deux
   côtés.
2. **Drave mesure, Panini tranche.** Une mesure Drave peut *suggérer* une question ; seule une
   dérivation Panini *répond*.
3. **La théorie est datée.** Un résultat Drave qui contredit une affirmation Panini se traite par
   une entrée de journal, pas par une réécriture silencieuse.
4. **Dépendance de build : aucune aujourd'hui, un couplage d'exécution demain.** L'existant ne
   s'importe pas d'un dépôt à l'autre. Mais **Drave est l'hôte** (D24) : les modules Panini
   s'exécutent dans Drave, et la forme du chargement reste à définir. Cette bascule se tranche dans
   la révision Drave (D11) ; elle ne se suppose pas.

---

## 5. Documents périmés — ne plus faire autorité

| Document | Date | Ce qu'il affirme | Statut |
|---|---|---|---|
| `docs/ARCHITECTURE_REAL_6PROJECTS.md` | 2025-12-24 | « 6 projets », Pensine **URGENT**, se dit « source de vérité absolue » | **archive** |
| `docs/PROJECT_RESPONSIBILITY_MATRIX.md` | 2026-01-01 | rôles et autorités figés sur ces 6 projets | **archive** |
| `docs/ROADMAP_PHASED_4PHASES.md` | 2026-01 | roadmap en 4 phases sur 6 mois | **archive** |
| `docs/PROJECT_OVERVIEW.md` | 2025 | vue « PaniniFS-Research » et dhātu | **archive** |
| `.github/copilot-instructions.md` §« 4 projets » | août 2026 | NIPADA « NP-complet », WER 0 %, Pensine dans le périmètre | **retiré** le 2026-12-11 |
| `README.md` §7 | 2026-10-22 | liste des submodules sans statut | complété par cette carte |

Le motif est le même dans tous les cas : la structure décrite a changé, le document est resté.
**La carte ci-dessus est la seule à jour** ; les documents historiques restent lisibles pour
comprendre les décisions, pas pour orienter les suivantes.

---

## 6. Décisions et questions restantes

### 6.1 Décisions du 2026-12-11

| # | Décision |
|---|---|
| **D1 — Périmètre** | Panini + `research`, Drave + `drave-structures`, Panini-FS, OntoWave, nipada-public. |
| **D2 — Dormants** | Les 10 submodules de 2025 sont marqués **dormants** ; `.gitmodules` n'est pas modifié. |
| **D3 — Lien Panini ↔ Drave** | **Aucun code partagé dans l'existant** ; la cible est un **couplage d'exécution** — **Drave est l'hôte** (D24). La forme du chargement reste à définir. |
| **D4 — Hors périmètre** | Pensine, `lig-*`/`fonofonts`, `copilotage` : hors carte (§2.3), citables comme voisins. |
| **D5 — Lecture** | Deux modes : exécution (`AGENTS.md` + §1.1) / fond (`CONTEXTE-IA.md` intégral). Amendement §0.1. |
| **D6 — Qtrinet** | Checkout canonique de `drave` (origin `drave.git`) ; pas renommé. |
| **D7 — nipada-public** | La release `v0.1.0` est délibérée ; le corpus de mai vit dans l'histoire. Publication à reprendre — voir §6.2. |
| **D8 — Panini-FS** | **En attente** de l'évolution du reste ; réactivation prévue **dans Drave**, volet déterministe extraction-régénération (§3.1). |
| **D9 — OntoWave** | **En attente** ; cible : affichage de tout type de données, sémantiques **et neuronales** (§3.1). |
| **D10 — nipada-public** | `main` = **miroir du labo** et **face publique du dictionnaire** (contenu publiable seulement) ; **gelé** jusqu'à une version stable. Aujourd'hui : graphe + spécification, pas encore les fonctions. |
| **D11 — Drave** | Architecture à **réviser en profondeur et documenter avant d'aller plus loin** (§2.2). |
| **D12 — Drave, colle** | **Transversal** : il fonctionne dans les trois régimes et **permute** les modules promus — ce n'est pas un étage. |
| **D13 — Promotion** | La **promotion ultime est l'entrée au noyau** : on y gagne en **fiabilité** (preuve) et en **rapidité** (déterminisme). |
| **D14 — Panini-FS** | **Compression à dictionnaire** : noyau + NIPADA + **patchs** ; **resynthèse à l'identique = test d'intégrité** ; taux = instrument, jamais critère. |
| **D15 — Fermeture** | Le **flou est dans l'encodage** ; le **décodage est déterministe** à `(dictionnaire, patchs)` figés. Un patch est une **trace d'échec**, stockée dans le contenu. |
| **D16 — Boucle de versionnement** | Patchs dans le contenu → détection → **fonction** → `Dᵢ₊₁` → ré-encodage. **Extension conservatrice** ; les fonctions apprises sont des **candidats**, pas des formes du noyau. |
| **D17 — Versionnement** | **git** : une version = un commit/tag ; une archive référence le **SHA** de son dictionnaire ; **branches privées** pour les corpus privés ; **rebase** = ré-encodage vérifié. |
| **D18 — Évaluation** | Corpus public **inédit** (ex. [Nemotron](https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets)) **disjoint** de l'apprentissage ; une affirmation publique exige une preuve publique. |
| **D19 — « Natif »** | **Qualité d'un modèle** : format propre à Drave + usage optimal des flux. Pas un second moteur ; Drave charge aussi des modèles **standard**. |
| **D20 — Évolution autonome** | Chaque régime a sa **route d'évolution propre**, en plus de l'enrichissement par promotion. |
| **D21 — Auto-exploitation** | Chaque **preuve** ouvre une **optimisation** (réécriture, réflexion, extraction) ; le maillon est **à faire**. |
| **D22 — NIPADA source** | `nipada-public` = savoir **commun** ; **forks privés** = savoir **confidentiel** ; **Drave** consomme les deux. |
| **D23 — Unité de promotion** | Le **fait** : un modèle, un module de patchage ou une fonction ne montent que par le fait qui les justifie. L'utilité **motive** ; le fait **autorise**. |
| **D24 — Hôte** | **Drave est l'hôte, toujours** : les modules Panini s'exécutent dans Drave. Couplage **hôte / invité**, unidirectionnel. |
| **D25 — MoE** | Drave s'optimise en **mixture d'experts** ; le **domaine de validité des faits** est la clé de routage. |
| **D26 — Noyau à couches** | Les faits se stratifient par la **force des hypothèses** ; l'universalité est une propriété du **domaine** (`D`), pas du vocabulaire. Les universaux nommés restent des **candidats**. |

### 6.2 Point d'intégrité — constat corrigé

Le premier constat (« deux histoires divergentes ») était **faux** : il venait de refs locales non
rafraîchies. Après `git fetch`, `main` est un **ancêtre** de `origin/main` — le checkout autonome
était simplement **5 commits en retard**.

Le commit `e917c6f` (« Release v0.1.0 ») supprime **délibérément** 358 fichiers (−25 564 lignes)
pour ne garder que quatre artefacts : `README.md`, `api_v1_specification.md`,
`nipada_graph_latest.json`, `nipada_graph_v0.1.0.json`. **Rien n'est perdu** : le corpus de mai
reste accessible dans l'histoire (`1a88e16`).

**Aucun push n'a été fait.** L'arbitrage qui reste : entériner la release (fast-forward du
checkout, corpus archivé dans l'histoire) ou restaurer le corpus par un commit explicite — pas par
une réécriture.

### 6.3 Questions encore ouvertes

| # | Question | Enjeu |
|---|---|---|
| **Q7** | drave-structures : qui consomme la banque validée, et dans quelle boucle ? — **ouverte**, à traiter avec la révision Drave (D11) | boucle de données Drave |
| **Q9** | Drave héberge-t-il **aussi** Panini-FS et OntoWave, ou seulement les modules de régime ? | sort des services |
| **Q10** | Le miroir nipada-public publie-t-il tout le dépôt ou seulement les artefacts versionnés ? À quelle fréquence, depuis quelle branche du labo ? | réglage du miroir D10 |
| **Q11** | Les modules **neuronaux** sont-ils développés dans Panini, dans Drave, ou ailleurs ? — leur **exécution** est portée par Drave, dans tous les régimes | origine des modules |
| **Q12** | L'« intersection de faits qui annulent les erreurs » : **conjonction logique** (productrice de certitude) ou **triangulation pondérée** (productrice de confiance) ? | soundness du régime flou |
| **Q13** | **Protocole de promotion** : qui décide, et à quel moment un fait passe de proposition à hypothèse qualifiée, puis à certitude ? — l'unité est **le fait** (D23) | l'échelle de promotion |
| **Q15** | **Seuil de non-couverture** : à partir de combien de patchs par contenu considère-t-on que le dictionnaire ne couvre pas ? — la production des patchs est **automatique**, côté encodeur ; **même seuil que Q25** | statut des patchs |
| **Q19** | **Confidentialité** : publier un dictionnaire dérivé d'un corpus privé peut-il le divulguer ? Quelle règle de séparation public / privé, et que publie-t-on d'un dictionnaire privé ? | fuite par le dictionnaire |
| **Q20** | Que publie exactement `nipada-public` : le graphe, la spécification API, et/ou les **fonctions** du dictionnaire ? | contenu de la face publique |
| **Q21** | Par quoi commence l'**auto-exploitation du noyau** : réécriture, réflexion, extraction, cache ? | premier maillon de la rapidité |
| **Q23** | Comment les **forks privés** se synchronisent-ils avec `nipada-public` (rebase/merge), et que publie-t-on du delta ? | savoir confidentiel |
| **Q24** | « La compréhension est la compression qui survit à la promotion » : quel **test** distingue une fonction qui comprend d'une qui mémorise ? | critère de l'intelligence |
| **Q25** | **Frontière du domaine** : quel **seuil de patchs** définit l'appartenance à `D` (même seuil que Q15), et comment `D` est-il **vérifié à l'exécution** pour router les experts ? | routage MoE |
| **Q26** | **Couche d'un fait** : quelles hypothèses comptent comme **structurelles**, et quel niveau est le plus utile (général sans être vide) ? | universalité graduée |
| **Q27** | **Couches de réflexion** : quel méta-niveau faut-il pour que le noyau s'auto-exploite (prouver un décideur, l'exécuter) ? | auto-exploitation |

---

## 7. Références

- `CONTEXTE-IA.md` — normatif : finalité, interdits, critère d'arrêt.
- `PHILOSOPHIE.md` — les trois axes du langage.
- `AGENTS.md` — routage opérationnel du dépôt hôte.
- `research/AGENTS.md` — routage du laboratoire (noyau, NIPADA, journaux).
- `ECOSYSTEME.md` — la carte (ce fichier).
- `STRUCTURE-CIBLE.md` — proposition de refonte des dépôts (à valider).
- `ARCHIVE.md` — index des contenus retirés du working tree (tag + chemin + commande).
- `Qtrinet/AGENTS.md` — routage Drave ; `Qtrinet/docs/methode/panini-nipada.md` — la règle de
  confrontation vue de Drave.

*Toute modification de cette carte est datée et justifiée dans `docs/journal-de-bord/`.*
