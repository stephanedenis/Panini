# SYNTHÈSE — Les objectifs finaux des initiatives Panini

## Essai de vision cohérente

> **Nature de ce document.** Il ne fait pas partie de l'ouvrage : c'est un document de travail
> produit **à partir** de l'ouvrage (`docs/ouvrage/`), qui rassemble ce que celui-ci disperse et
> tire les conséquences du rapprochement. Il relève de l'analyse, et assume ses jugements comme
> tels.
>
> **Sources.** Les 33 documents de l'ouvrage (Parties I à V, annexes A à G), confrontés aux
> documents d'objectif du dépôt que l'ouvrage ne cite pas ou peu :
> `research/philosophy-theory/VISION_GREENFIELD_v1.0.md`,
> `research/philosophy-theory/DOCUMENT_DE_CONTEXTE_v3.0.md`,
> `research/docs/ROADMAP_v3_2026-07-15.md`, `research/nipada/ONTOWAVE_DESIGN_v1.0.md`,
> `research/nipada/NAC_ROADMAP_v1.0.md`, `research/nipada/PUBLICATION_PLAN_v1.0.md`,
> `research/nipada/NIPADA_SEMANTIC_PIPELINE.md`, `docs/PROJECT_OVERVIEW.md`,
> `docs/ROADMAP_PHASED_4PHASES.md`, `docs/ARCHITECTURE_REAL_6PROJECTS.md`.

---

# 0. Ce que la question révèle

La demande — « une vision cohérente de tous les objectifs finaux de ces initiatives » — paraît
simple. Elle ne l'est pas, et la façon dont elle résiste est instructive.

**Premier constat.** Ni l'ouvrage ni le corpus ne comportent jamais **d'inventaire des objectifs
finaux**. Le projet a produit, en un an, vingt-cinq documents de doctrine, neuf feuilles de route,
neuf notes de passation et 172 journaux. Il n'a **jamais** écrit, en un seul endroit, la liste de
ce qu'il cherche à atteindre. Les objectifs existent, dispersés, dans des documents dont chacun
n'énonce qu'une partie, et dans des états de projet qui ne se recouvrent pas.

**Deuxième constat, plus dur.** Les objectifs finaux qui coexistent dans le corpus ne sont pas
seulement dispersés : **ils sont mutuellement incompatibles**. Non pas en apparence, ni par
malentendu, mais sur le point décisif — *ce qui compte comme preuve de réussite*. Poursuivre l'un
détruit la valeur probante de l'autre.

**Troisième constat, le plus surprenant.** Une partie des objectifs finaux revendiqués par les
initiatives **n'apparaît presque pas dans l'ouvrage**. Le nom `OntoWave` figure dans quatre
documents du corps, `FPGA` dans un seul, `NAC` dans deux — essentiellement dans les annexes. Or
OntoWave est décrit, dans son propre document de conception, comme « l'interface de navigation
interactive de l'encyclopédie NIPADA », et NAC comme la stratégie d'« autonomie totale et
performance souveraine ». Ce ne sont pas des détails d'implémentation : ce sont des destinations
déclarées. Elles sont absentes du récit.

Cette absence n'est pas un défaut de l'ouvrage : elle est **fidèle au corpus**. La ligne
`ontowave`, la ligne `FPGA/NAC` et la ligne « graphe à un million de nœuds » ont existé comme
documents et comme aspirations, mais elles n'ont **pas eu d'histoire** — pas de mesures, pas de
verdicts, pas de statuts. L'ouvrage, qui raconte ce qui a été mesuré et décidé, ne pouvait pas les
raconter. C'est un résultat en soi, et il structure ce document.

**Ce que fait ce document.** Il inventorie les objectifs finaux à trois niveaux (déclaré,
opérationnel, implicite), il montre pourquoi les deux grands objectifs s'excluent, il retrace la
dérive des critères d'achèvement, il repère les objectifs sans histoire, et il propose ce que
« cohérent » pourrait vouloir dire — en signalant ce que cette cohérence coûterait.

---

# 1. Inventaire des objectifs finaux

## 1.1 Le niveau déclaré : les missions

Sept missions sont énoncées explicitement, à des dates différentes, dans des documents différents.
Je les donne avec leur formulation d'origine, pour éviter de les paraphraser.

| # | Mission | Formulation d'origine | Source | Date |
|---|---|---|---|---|
| **M1** | **Le langage formel universel** | « Nous cherchons un langage formel capable d'exprimer, de déduire et de transmettre tout savoir — langues naturelles, langues de conteneurs, artefacts — dont la sémantique soit la dérivation et non une approximation statistique. » | `DOCUMENT_DE_CONTEXTE_v3.0.md` §1 | 09/09/26 |
| **M2** | **Le jeu de primitives minimal** | « augmenter les atomes sémantiques au besoin tout en visant à être capable de représenter le sens complet de tout texte à l'aide d'un minimum d'atomes définis » | `2025-09-07.md:29-32` | 07/09/25 |
| **M3** | **La décomposition/recomposition de fichiers** | « un système d'extraction de primitives sémantiques appliqué aux formats de fichiers binaires » ; « décompose le contenu en primitives sémantiques » et « reconstruit de façon bit-perfect » | `2025-09-07.md:13-17` ; `ARCHITECTURE_REAL_6PROJECTS.md` | sept. 25 |
| **M4** | **La loi falsifiable de la transmission** | « La distance lexicale V14 est proportionnelle à la distance topologique dans le graphe de transmission philosophique documenté. » | `2025-09-07.md:87-91` | déc. 25 |
| **M5** | **Le système bout en bout d'analyse-restitution** | « un système bout en bout qui prend un texte source, le décompose sémantiquement via le pipeline linguistique NIPADA jusqu'aux atomes V14, puis le reconstruit par programme DTP » | `research/.github/copilot-instructions.md` | été 26 |
| **M6** | **Les deux étages et leur protocole** | « Étage 0 — le noyau : toute la connaissance mathématique unifiée […] Étage 1 — le monde : des faits relatés, falsifiables […] Le pont n'est pas une fusion : c'est un protocole. » | `VISION_GREENFIELD_v1.0.md` §0 | 09/09/26 |
| **M7** | **L'autonomie par la falsification** | « NIPADA utilise sa propre structure interne comme critère de vérité […] Le système modifie de façon autonome sa topologie pour maximiser son R². » | `NAC_ROADMAP_v1.0.md` §1 | été 26 |

## 1.2 Le niveau opérationnel : les critères d'achèvement

Une mission n'est pas un objectif final tant qu'on ne sait pas à quoi on reconnaîtra qu'elle est
atteinte. Le projet a produit **quatre générations de critères**, et ils ne mesurent pas la même
chose.

| Génération | Critère d'achèvement | Portée | Sort |
|---|---|---|---|
| **C1 — bit-perfect** (sept. 25 → févr. 26) | reconstruction **exacte** du contenu depuis les primitives | Panini-FS, artefacts | `[Fa]` — abandonné, non « réaliste » |
| **C2 — la loi** (avril → mai 26) | `H₀` : R² élevé sur `d_lex ∝ d_topo^α` | NIPADA, corpus philosophique | `[Fa]` — 0,898 contre 0,089 selon l'outillage |
| **C3 — la restitution identique** (juin → juil. 26) | **WER = 0 %** sur la reconstruction DTP | pipeline E2E | `[Fa]` — requalifié « contrôle de compilation » |
| **C4 — la fidélité générative** (sept. 26) | quatre conditions cumulatives : démontrer, reconstruire **sans copie**, séparer la couche descriptive, versionner couplé | noyau + NIPADA | **en vigueur, sans seuil défini** |

À quoi s'ajoutent des **portes** binaires — G1 intégrité, G2 stabilité des primitives, G3
universalité, G4 générativité sans copie, G5 artefacts. Quatre sont vertes au 8 septembre ; G2 est
bloquée ; G4 est inévaluable faute de seuil.

## 1.3 Le niveau implicite : les objectifs sans document

Ces objectifs n'ont pas de document d'énoncé, mais ils sont identifiables par leurs traces
répétées, et ils orientent des mois de travail. Le fait qu'ils ne soient **jamais formulés comme
objectifs** est précisément ce qui les rend puissants : rien ne les arbitre.

| # | Objectif implicite | Trace | Ce qu'il exige |
|---|---|---|---|
| **I1** | **La souveraineté technologique** | « Zéro API Externe : le circuit de recherche est fermé et sécurisé » ; « Souveraineté Sémantique » | aucun service externe dans la chaîne de vérité |
| **I2** | **La vitesse réelle** | « un cycle de falsification complet par seconde (contre minutes sur CPU) » | accélération matérielle FPGA/GPU, graphe à 15 000+ nœuds |
| **I3** | **La lisibilité par l'humain** | OntoWave WebGL 3D, *Studio* de composition DTP, *Playground* | interface navigable, non experte |
| **I4** | **L'échelle patrimoniale** | « ingérer le patrimoine textuel mondial » : Gutenberg 60 K, Wikipédia 24 M, PubMed 35 M ; **graphe à 1 000 000 de nœuds** | ingestion massive, format binaire, index distribué |
| **I5** | **La substituabilité de l'auteur** | rédaction du livre blanc « *ready for peer review* », plan de publication, journal cible *Cognitive Linguistics* | une œuvre publiable signée |
| **I6** | **L'irréversibilité** | listes `NEVER_ISO`, « le code EST la source de vérité », « plus jamais de perte de données » | que les acquis ne se reperdent pas |

---

# 2. Pourquoi les objectifs ne peuvent pas coexister

C'est le cœur du problème, et il faut le démontrer plutôt que l'affirmer. Les missions M3, M4, M5
et M6 ne sont pas quatre étapes d'un même chemin : elles sont **quatre destinations** dont les
conditions de réussite s'annulent deux à deux.

## 2.1 Le tableau des incompatibilités

| | **M3 — fichiers bit-perfect** | **M4 — la loi falsifiable** | **M5 — système E2E analyse/restitution** | **M6 — noyau déductif** |
|---|---|---|---|---|
| **Ce qui compte comme preuve** | reconstruction **exacte** (identité d'octets) | **corrélation** sur un échantillon | **WER** de la reconstruction | **dérivation** dans un système formel |
| **Domaine** | fichiers binaires (PNG, ZIP, PDF, Matroska) | corpus philosophique | textes en langues naturelles | mathématiques et logique |
| **Comment on échoue** | un octet diffère | R² bas, ou non généralisable | le texte reconstruit diffère | une preuve ne passe pas le vérificateur |
| **Rôle de l'atome** | **code** d'adressage du contenu | **variable** d'une régression | **unité** de décomposition d'une phrase | **candidat** révisable, non constitutif |
| **Horizon** | livrable d'ingénierie | article scientifique | produit utilisable | bibliothèque de mathématiques |
| **Ce que l'autre détruit** | la statistique n'a pas de sens sur des octets | la décomposition d'un fichier n'a pas de graphe de transmission | la formulation en logique pure ne produit pas de texte | une corrélation n'est pas une preuve |

## 2.2 Le point d'incompatibilité décisif : le statut de l'atome

C'est là que tout se joue, et l'ouvrage en fournit la démonstration complète.

**Pour M3 (bit-perfect), l'atome doit être déterministe et inversible.** Un fichier PNG se
reconstruit si et seulement si l'encodage est bijectif. C'est ce que le projet a fait avec
l'encodage leibnizien : chaque concept est un produit de nombres premiers, la factorisation est
unique, l'adressage est exact. Dans ce régime, l'atome est un **code**. Il n'a pas besoin d'être
*juste*, seulement **inversible**.

**Pour M4 (la loi), l'atome doit être gradué et mesurable.** La corrélation `d_lex ∝ d_topo^α`
exige que la signature d'un texte varie continûment, qu'un degré d'appartenance existe, que les
distances aient un sens. C'est la logique floue. Dans ce régime, l'atome est une **variable**. Il
n'a pas besoin d'être inversible, seulement **discriminant**.

**Pour M6 (le noyau déductif), l'atome ne doit surtout pas être fondation.** Le document v3.0 le
dit en une ligne : les atomes V14 sont un « **vocabulaire candidat** de la couche linguistique,
révisable », et « aucune tradition, aucune culture, aucune implémentation n'est constitutive du
noyau ». Dans ce régime, l'atome est un **objet de la couche descriptive** — ce qui doit être
*démontré* n'est pas l'atome, mais les théorèmes.

**Et le projet a successivement écrit les trois.** L'encodage leibnizien comme socle technique
(avril 2026, `[Ac]`), puis les signatures graduées comme instrument de mesure (mai 2026), puis les
atomes comme simples candidats (septembre 2026, `[Rét]`). Dans l'Annexe B, l'entrée
« Leibniz — encodage » traverse **cinq périodes** et finit en `[Rét]` : « choix d'implémentation
non requis par la théorie », usage réel « resté à vérifier ».

**Une même entité a donc été successivement un code, une variable et un candidat — sans que les
trois régimes soient déclarés incompatibles.**

## 2.3 Le point d'incompatibilité décisif : la preuve

Le second point est encore plus net. Regardons ce que chaque mission accepte comme démonstration.

**M4 accepte une corrélation.** Sa réussite est un R². Or l'ouvrage a établi que le R² de 0,909139
est un résultat **sur l'instrument** : 0,898 avec les signatures archivées, **0,089** avec le
pipeline actuel, sur les mêmes 234 paires. Une corrélation qui change d'un facteur dix quand on
change l'implémentation de la mesure n'est pas une preuve — c'est une propriété du dispositif.

**M6 n'accepte pas de corrélation, et le dit.** La règle d'or n° 5 du document v3.0 est : « **Pas
de statistique comme fondement** : les corrélations sont des instruments, jamais des preuves. » Et
la liste de ce qui n'est **pas** un critère inclut explicitement : « R², H₀, KPZ, Čencov,
couverture brute, beauté de la théorie ».

**Ces deux énoncés sont dans le même document, à onze jours d'intervalle.** Le 28 août, la mission
M4 est le programme ; le 9 septembre, elle est classée hors critères. Le projet a donc poursuivi
pendant un an un objectif (M4) dont il a fini par établir qu'il ne pouvait pas servir de preuve —
et il l'a établi par sa propre mesure.

**Conséquence.** Si M6 est le cadre de validité, alors **M4 n'aurait jamais dû être un objectif
final** : au mieux un instrument exploratoire, ce que le vocabulaire final appelle précisément un
« instrument ». Et ce constat vaut rétroactivement pour les quatre mois de travail intensif du
printemps 2026.

## 2.4 Le cas de M3 : l'objectif déplacé, puis abandonné

M3 mérite un sort particulier, parce qu'il est le plus ancien, et parce que ce qui lui est arrivé
est plus précis — et plus instructif — qu'un simple abandon.

**Rappel de la mission.** En septembre 2025, M3 porte sur les **fichiers binaires** : « un système
d'extraction de primitives sémantiques appliqué aux formats de fichiers binaires », avec
reconstruction bit-perfect. L'objet est un PNG, un ZIP, un flux Matroska. Un objet dont la
reconstruction est **vérifiable sans discussion** : les octets sont égaux, ou ils ne le sont pas.

**Ce qui s'est passé.** Le 19 février 2026, un journal du module *filesystem* enregistre :

> « la reconstruction « bit-perfect » (SHA256) **n'est pas réaliste pour du texte naturel**.
> L'objectif est la préservation du sens. »
>
> `2026-02-19-hauru-v42-semantic-serializer.md`

La phrase est juste — et elle porte sur le **texte naturel**, non sur les fichiers. La preuve :
le même journal décide de rédiger un protocole E2 dont l'objet est « la préservation du sens »,
avec mesure par BLEU et BERTScore, sur un « corpus bilingue de paires Gutenberg ». Autrement dit :
**le critère bit-perfect a été déplacé du domaine où il était applicable (les octets) vers le
domaine où il ne l'est pas (le sens des textes), puis abandonné là pour cause d'irréalisme.**

**Trois conséquences, qui n'ont pas été tirées.**

**Première.** La raison invoquée pour abandonner ne vaut que pour le texte. Sur un PNG, la
reconstruction bit-perfect n'est pas seulement réaliste : elle est **triviale** si l'encodage est
bijectif — c'est précisément ce que fait l'encodage leibnizien.

**Deuxième.** Il faut donc distinguer **deux M3** qui ont porté le même nom : un objectif
*artefacts* (fichiers binaires, critère d'octets) et un objectif *textes* (sens, critère de
similarité). Le second a remplacé le premier sans que la substitution soit déclarée. C'est la
raison pour laquelle la porte **G5** du document v3.0 — « mêmes fondations appliquées à la
structure des fichiers (pont Panini-FS) » — **rouvre en septembre 2026 un objectif qui n'a jamais
été testé sous sa forme initiale**.

**Troisième, et c'est la plus lourde.** Le projet a donc abandonné, au motif qu'il était difficile,
le seul de ses quatre objectifs dont le critère de réussite soit **indiscutable** — l'égalité des
octets — pour en poursuivre un (`H₀`) dont la définition de réussite s'est révélée dépendre de
l'instrument de mesure.

**Et une ironie documentaire.** Le critère bit-perfect n'a pas disparu : il a **migré vers le
texte**, sous la forme du WER = 0 %. Le projet a donc successivement exigé l'identité exacte sur
les fichiers, puis sur les textes, et a découvert **deux fois** que cette exigence ne mesurait pas
ce qu'il croyait — sur les fichiers parce qu'il s'y était mal pris, sur les textes parce que le
sens d'un énoncé n'est pas sa lettre (arbitraire du signe, Saussure, 30 juin 2026). Dans les deux
cas, la leçon a été que **l'identité est un mauvais critère de sens** ; dans aucun cas, elle n'a
été que **l'identité est un excellent critère de fidélité technique**.

C'est cette distinction que la porte G5 permettrait de rétablir.

---

# 3. La dérive des critères : quatre générations, aucun seuil

## 3.1 Chronologie des critères

| Période | Critère en vigueur | Ce qu'il mesurait | Ce qui l'a fait tomber |
|---|---|---|---|
| sept. 25 – févr. 26 | **bit-perfect** | identité du contenu | « non réaliste » |
| déc. 25 – mai 26 | **H₀** (R²) | corrélation sur 655 paires | dépendance à l'outillage |
| juin – juil. 26 | **WER = 0 %** | réémission de jetons | « contrôle de compilation » |
| sept. 26 – | **fidélité générative** | reconstruction sans copie | **seuil non défini** |

**Les trois premiers critères ont été abandonnés après avoir été atteints.** C'est le point le plus
déroutant du corpus : à trois reprises, le projet a déclaré un succès, puis a découvert que le
succès ne mesurait pas ce qu'il croyait. À chaque fois, c'est le projet lui-même qui a fait la
découverte — ce qui est à son honneur — et à chaque fois, la leçon n'a pas été reportée sur le
critère suivant.

## 3.2 Le défaut de la quatrième génération

Le critère actuel énonce quatre conditions. Il est **le plus juste** des quatre : il exige une
démonstration plutôt qu'une corrélation, une génération plutôt qu'une copie, une séparation des
niveaux épistémiques plutôt qu'un mélange. L'ouvrage le reconnaît.

Mais il a un défaut qui le rend inopérant : **il n'a pas de seuil**.

« Reconstruire des corpus de domaines divers par génération, sans magasin de tokens ni copie » :
à partir de quel score considère-t-on que c'est réussi ? Jusqu'où la reconstruction peut-elle
diverger du texte source avant d'être un échec ? Rien, dans aucun document, ne le dit. L'Annexe G
relève que « le décodeur génératif fonctionne (cosinus V14 de 0,67 à 0,80, déterminisme 100 %,
sans copie de jetons), mais aucun seuil de fidélité n'a été défini ».

**Un critère sans seuil n'est pas un critère.** Il permet de constater un progrès et interdit de
prononcer un échec. C'est exactement la propriété qui manquait aux trois critères précédents — et
elle a été reproduite par le quatrième.

Et un indice, dans le même corpus, montre le risque : sur les tests du décodeur, on lit
« 10 sorties uniques sur 40 », « 12 sur 25 », « 10 sur 18 ». Un décodeur qui **canonise** — qui
produit les mêmes structures pour des entrées distinctes — obtient un bon cosinus moyen sans
reconstruire quoi que ce soit. Sans seuil et sans test à l'aveugle, on ne peut pas faire la
différence entre une reconstruction fidèle et une canonisation.

---

# 4. Les objectifs sans histoire

## 4.1 Le relevé

C'est ici que la vérification conduite pour ce document apporte son résultat le plus net.

| Objectif | Occurrences dans le **corps** de l'ouvrage | Occurrences dans les **annexes** | Nature |
|---|---|---|---|
| `OntoWave` (interface WebGL) | 4 fichiers, toujours en passant | oui | **objectif déclaré, sans histoire** |
| `FPGA` (NAC, accélération) | **1 fichier** | oui | **objectif déclaré, sans histoire** |
| `NAC` (autonomie, souveraineté) | 2 fichiers | **aucun** | **absent du corpus dépouillé** |
| `bit-perfect` | **1 fichier** | — | mentionné, non suivi |
| `autonomie` | **0** | — | **jamais traité** |
| `temps réel` | **0** | — | **jamais traité** |
| `WebGL` | **0** | — | **jamais traité** |
| `Pensine-Web` | 1 fichier | oui | objectif d'écosystème, hors périmètre |

Ce tableau doit être lu avec soin, car il dit deux choses différentes.

**Pour OntoWave et FPGA : absence de récit.** Ces objectifs existent dans des documents de
conception et dans les inventaires d'annexe, mais ils n'ont **jamais produit de mesure, de verdict
ni de statut**. Ils n'ont pas d'entrée narrative. L'ouvrage, qui raconte ce qui a été mesuré,
n'avait rien à en dire.

**Pour NAC, `autonomie`, `temps réel`, `WebGL` : absence pure.** Ces termes n'apparaissent pas du
tout dans le corpus dépouillé, alors que `NAC_ROADMAP_v1.0.md` énonce une visée complète :
autonomie totale, cycle de falsification par seconde, souveraineté sémantique, zéro API externe.
C'est un document du dépôt `research/nipada/` — donc dans le périmètre documentaire, mais pas dans
les journaux.

## 4.2 Ce que cette absence signifie

Trois lectures sont possibles, et aucune n'est confortable.

**Lecture charitable.** Ces objectifs sont des paris d'avenir : on les documente pour plus tard,
on ne les exécute pas maintenant. Le document NAC dit d'ailleurs « ce document définit la
stratégie d'évolution » — un plan, non un chantier.

**Lecture structurelle.** Ces objectifs sont **incompatibles avec le programme en cours**, et
c'est pourquoi ils n'ont pas d'histoire. NAC demande d'**automatiser l'optimisation de la
topologie du graphe** pour maximiser R². Or l'ouvrage a établi que c'est exactement ce qui a
produit le résultat douteux de mai : le sprint ISO, l'optimisation gloutonne, la liste
`NEVER_ISO` maintenue à la main pour empêcher l'algorithme de supprimer Zadeh, Kleene,
Łukasiewicz, Zhuangzi, Nāgārjuna, Platon et Aristote. **NAC industrialise le défaut que la
critique interne a mis au jour.** Sa mise en œuvre aurait détruit la valeur probante de H₀ — c'est
peut-être pourquoi elle est restée un document.

**Lecture de méthode.** Ces objectifs n'ont pas de critère d'achèvement écrit, donc ils ne
produisent pas de verdict, donc ils ne produisent pas de journal. Un objectif sans critère
d'achèvement ne laisse pas de trace, même quand on travaille dessus. C'est le mécanisme que
l'ouvrage identifie dans toute son histoire : **ce qui n'est pas mesuré n'est pas raconté, et ce
qui n'est pas raconté n'est pas révisable.**

## 4.3 Le cas NAC : le seul objectif qui s'autojustifie

Il faut s'arrêter sur NAC, parce qu'il présente une propriété que les autres n'ont pas : il
**utilise le résultat contesté comme moteur**. « Le système modifie de façon autonome sa topologie
pour maximiser son R². S'il découvre qu'un lien entre X et Y augmente le R² global, il propose ce
lien comme hypothèse historique. »

Autrement dit : NAC transforme une **optimisation sur un critère** en **production d'hypothèses
historiques**. Un lien qui améliore le R² devient une proposition académique sur la transmission
entre deux auteurs. Or l'ouvrage a établi que :

- le R² de 0,909139 est un **optimum local** sur un corpus réduit de 42 % ;
- il **ne survit pas** au changement d'outillage de signature (0,089) ;
- le §336 a montré qu'ajouter un texte légitime (`zhuangzi_giles_en`) **dégrade** le R² de
  **−0,5062** ;
- la liste `NEVER_ISO` a dû être maintenue **à la main** pour empêcher l'optimisation de retirer
  les fondateurs de la logique et les grandes figures orientales.

Un système qui proposerait automatiquement comme hypothèses historiques les liens maximisant ce
R² proposerait, sur la base de ces quatre faits établis, des liens **sélectionnés pour leur effet
sur une mesure dépendante de l'instrument**. Ce n'est pas une autonomie scientifique : c'est une
génératrice de confirmations.

---

# 5. Ce que « cohérent » peut vouloir dire

## 5.1 Trois cohérences possibles

Rendre les objectifs cohérents peut s'entendre de trois façons, et il faut choisir.

**Cohérence par hiérarchie.** On déclare un objectif final, les autres deviennent des moyens. C'est
la structure des documents v3.0 et greenfield : M6 (les deux étages et leur protocole) est le cadre,
et M2, M4, M5 deviennent des « exploitations » ou des « instruments ». C'est propre, et c'est ce
que le projet a fait — mais **cela n'a pas été propagé** : les feuilles de route v3, NAC et le plan
de publication continuent d'énoncer leurs propres fins comme si elles étaient autonomes.

**Cohérence par filiation.** On ordonne les objectifs dans le temps (M2 → M4 → M5 → M6) comme les
étapes d'une même recherche. C'est la lecture de l'ouvrage : « avant, on cherchait des primitives
pour encoder des formats ; après, on cherche à falsifier ». Séduisante, mais l'ouvrage montre
qu'elle est fausse : il ne s'agit pas d'étapes, puisque **les critères des étapes antérieures sont
abandonnés, pas franchis**. On ne passe pas de M3 à M4 en réussissant M3 ; on abandonne M3.

**Cohérence par séparation.** On reconnaît que M3, M4, M5 et M6 sont **quatre programmes
distincts**, menés sur des objets différents, avec des critères différents, et qui doivent avoir
des noms, des dépôts et des évaluateurs distincts. C'est la seule cohérence qui ne mente pas.

## 5.2 Ce que la séparation donnerait, concrètement

| Programme | Objet | Critère | Où il vit | État |
|---|---|---|---|---|
| **P-α — Primitive universelle** | un petit jeu d'unités de sens couvrant tout texte | **ablation** : retirer un atome dégrade, en ajouter un n'apporte rien | `research/nipada` axe A | **bloqué** (5 fichiers manquants) |
| **P-β — Instrument de similarité** | mesurer la proximité sémantique entre textes | **validation hors échantillon** sur corpus non calibré | `research/nipada/signing` | **rejeté** en OOS (0,068) |
| **P-γ — Système de restitution** | décomposer et reconstruire un texte | **fidélité générative à seuil défini**, test à l'aveugle | `research/nipada/compute` + `signing` | **sans seuil** |
| **P-δ — Noyau déductif** | démontrer et transmettre du savoir | **preuve vérifiée par ≥ 3 vérificateurs** | `research/src/nipada/formalkernel` | **actif**, le plus solide |
| **P-ε — Description du réel** | décrire traditions, corpus, transmissions | **attribution** : source, date, méthode, observateur | `nipada` couche descriptive | actif |

**Ce tableau est la seule mise en cohérence qui tienne**, parce qu'il découle de la seule règle que
le projet n'a jamais enfreinte sans le reconnaître : *on ne mesure pas un objet avec le critère
d'un autre*.

## 5.3 Les trois décisions que la cohérence exige

Si le projet veut de la cohérence, il doit trancher trois choses — et aucune n'est technique.

**Première décision — quel programme est le programme ?** Le corpus contient trois réponses
concurrentes. La feuille de route v3 répond : le produit (API, SDK, MCP, million de nœuds). Le
document greenfield répond : le noyau déductif. Le plan de publication répond : l'article. Ces
trois réponses mènent à des dépôts, des équipes et des calendriers différents. **Elles sont
aujourd'hui simultanément en vigueur.**

**Deuxième décision — quel critère est le critère ?** Le critère de fidélité générative (C4) doit
recevoir un **seuil chiffré**, sinon il n'est pas un critère. Et il faut décider si l'évaluation
se fait par mesure automatique ou par **jugement humain à l'aveugle** — la seconde seule pouvant
distinguer une reconstruction d'une canonisation.

**Troisième décision — que fait-on de M3 ?** Le pont Panini-FS (porte G5) est le seul objectif du
corpus dont la réussite soit **indiscutable** : l'égalité des octets. Il est aussi le plus ancien
et le seul abandonné. Le remettre au programme comme **test de cohérence** — et non comme produit —
donnerait au projet un point fixe dont aucun instrument, aucun corpus et aucune sélection ne
peuvent altérer le verdict.

## 5.4 Ce que cette cohérence coûterait

Il serait malhonnête de présenter la séparation comme gratuite. Elle coûte trois choses.

**Elle coûte le récit unifié.** L'ouvrage raconte « le projet Panini » comme une histoire continue.
La séparation dit qu'il y a eu quatre programmes, dont trois abandonnés. C'est moins flatteur, et
plus difficile à présenter à un financeur.

**Elle coûte la revendication d'universalité.** M1 (« exprimer, déduire et transmettre tout
savoir ») est ce qui donne au projet son envergure. La séparation la réduit à une **conjecture du
programme P-δ**, à tester, et non à un cadre acquis.

**Elle coûte le lien avec le nom.** Pāṇini est le nom du projet, la source de ses atomes et le
modèle de sa méthode générative. Or le document v3.0 range Pāṇini dans les « exploitations », hors
du noyau — tout en conservant son nom pour le projet et ses atomes. La séparation exigerait de
trancher : soit Pāṇini est constitutif (et alors le noyau n'est pas neutre culturellement), soit il
est une exploitation parmi d'autres (et alors il faut assumer que le nom est un hommage, non une
filiation).

---

# 6. Synthèse : la vision cohérente, en une page

**Ce que les initiatives Panini poursuivent réellement, mises à plat, est quatre choses
différentes.**

**1. Un alphabet du sens** (M2, M4) — un petit jeu d'unités dont tout texte se décompose.
C'est l'ambition fondatrice, et c'est aujourd'hui **le point le plus faible** : l'ablation qui
dirait si les 14 atomes sont stables n'a jamais été faite, et le seul ajout d'atome testé (V17) a
échoué.

**2. Un instrument de mesure** (M4) — une corrélation entre proximité sémantique et proximité
documentaire. Il a produit un R² de 0,909139, puis la démonstration que ce chiffre mesure
l'outillage : 0,089 avec un autre pipeline. Son statut final dans le corpus est « instrument
historique ».

**3. Un système de restitution** (M3, M5) — décomposer et reconstruire. Aujourd'hui mesuré par un
critère sans seuil ; historiquement mesuré par un critère (WER = 0) qui s'est révélé mesurer une
recopie.

**4. Un système formel** (M6) — un noyau qui démontre, une couche qui décrit, un protocole qui
fait monter ce qui devient démontrable. C'est **le seul objectif dont l'instrument de validation
soit indépendant du projet** : le vérificateur, et il y en a trois, dont un en C++.

**Et un cinquième objectif, resté sans histoire : la machine** (I1, I2, I4, NAC) — autonomie
totale, cycle de falsification par seconde, souveraineté, million de nœuds. Cet objectif n'a
produit ni mesure ni verdict, et sa logique — optimiser la topologie pour maximiser R² — est
celle-là même dont le projet a démontré les limites.

**La vision cohérente n'est donc pas une vision unifiée.** C'est la reconnaissance que **le projet
n'a qu'un objectif qui résiste à l'examen — le noyau déductif — et que les trois autres sont soit
des instruments, soit des programmes abandonnés, soit des paris sans critère.**

Ce n'est pas un constat d'échec. C'est le résultat le plus utile qu'un an de travail ait produit :
**sur quatre objectifs finaux, un seul possède un critère de réussite que le projet ne peut pas
influencer.**

---

# 7. Recommandations

Par ordre de rapport entre coût et valeur décisive.

**1. Déclarer la hiérarchie des objectifs dans un seul document.** Un tableau, cinq lignes, une
par programme (P-α à P-ε), avec pour chacun : l'objet, le critère, l'artefact de preuve, l'état.
Toute feuille de route, tout plan de publication et tout document d'architecture s'y réfèrent.
**Coût : une journée.** C'est la correction la plus rentable du projet.

**2. Chiffrer le seuil de fidélité générative, et le tester à l'aveugle.** Sans seuil, la porte G4
est un vœu. Sans test humain, on ne distingue pas la reconstruction de la canonisation — et le
corpus fournit trois indices de canonisation (10/40, 12/25, 10/18 sorties uniques).
**Coût : une à deux semaines.**

**3. Trancher le statut de NAC.** Soit on l'abandonne explicitement — et on écrit pourquoi, ce qui
documente la limite du critère R² pour les successeurs. Soit on le réoriente : l'automatisation
n'a de sens que sur des **mutations vérifiables indépendamment**, pas sur des mutations qui
améliorent un score interne. **Coût : une décision, une page.**

**4. Remettre le pont Panini-FS (porte G5) au programme comme test de cohérence.** Non comme
produit, non comme objectif commercial : comme le seul point fixe non manipulable du dispositif.
Si les atomes permettent de reconstruire un PNG à l'octet près, cela ne se discute pas ; si non,
cela ne se discute pas non plus. **Coût : indéterminé, mais c'est le seul critère qui échappe à
l'instrument.**

**5. Donner un statut écrit à OntoWave.** Un objectif d'interface qui n'a ni mesure ni verdict
depuis un an doit être soit exécuté, soit classé « hors programme ». Laissé implicite, il consomme
de l'attention sans produire de trace.

**6. Assumer le nom.** Pāṇini fournit au projet son nom, ses atomes et sa méthode générative
(le passage du *koṣa* au *sūtra*, février 2026), tout en étant classé « exploitation » et non
constitution. Cette tension n'est pas grave, mais elle doit être **écrite** — parce qu'elle est la
question que tout lecteur extérieur posera en premier.

---

# 8. Une phrase pour conclure

L'ouvrage documentait ce que le projet a fait ; ce document demande ce que le projet veut. La
réponse, mise à plat, tient en une ligne :

> **Panini cherche un langage formel où le sens d'un énoncé est sa dérivation — et il a prouvé,
> sur un an, que ni les primitives, ni la corrélation, ni la recopie ne peuvent en tenir lieu. Il
> ne lui reste qu'un objectif que ses propres instruments ne peuvent pas falsifier : que ses
> preuves passent le vérificateur.**

Ce n'est pas l'ambition de départ. C'est ce qui a survécu — et c'est vérifiable.
