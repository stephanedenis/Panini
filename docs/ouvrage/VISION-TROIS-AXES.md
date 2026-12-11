# VISION — Les trois axes du langage et la refondation du savoir

## Document de référence issu d'une reformulation par l'auteur

> **Statut.** Ce document ne fait pas partie de l'ouvrage (`docs/ouvrage/`). Il **déplace la
> finalité** de l'initiative Panini, telle qu'énoncée par son auteur, vers les trois axes dont
> elle procède. L'ouvrage documentait les moyens et leur histoire ; ce document-ci réinstalle la
> fin.
>
> **Méthode.** La vision est prise ici comme **donnée** : elle n'est ni discutée ni amendée. Ce qui
> est apporté, c'est l'articulation — ce que l'ouvrage a établi sur chaque axe, où l'axe est déjà
> servi, où il est contredit par l'organisation actuelle, et ce qu'exigerait une architecture qui
> les tienne ensemble.
>
> **Sources.** L'ouvrage complet, plus un gisement documentaire que l'ouvrage **n'avait pas
> traité** et qui s'est révélé décisif : `docs/panini/discoveries/baby_sign_validation/`,
> `docs/DONNEES_PHONETIQUE_DEVELOPPEMENTALE.md`,
> `docs/panini/references/cache/ANALYSE_BABY_SIGN_9_DHATU.md`,
> `RAPPORT_INTEGRATION_TRINAIRE_PRESCOLAIRE_v0.0.1.md`.

---

# 0. La reformulation, et ce qu'elle change

## 0.1 Le diagnostic de l'auteur

> « à la lecture des journaux on perd rapidement la finalité et on se noie dans les moyens
> d'adresser les problèmes du quotidien. Quotidien peu banal, car empreint de science et de
> technique. »

Ce diagnostic est exact, et l'ouvrage en fournit la mesure. Sur 172 fichiers de journal et
266 375 lignes, on trouve :

- 345 artefacts de mesure JSON, 167 tableaux de résultats, 65 fichiers de revalidation ;
- des seuils, des poids, des versions de graphe, des comptes de paires ;
- environ **deux pages de finalité** — la préface et le chapitre 17.

Le rapport est de l'ordre de **mille pour un**. Et les journaux ne sont pas seuls en cause : les
28 documents de doctrine eux-mêmes sont majoritairement des spécifications d'exécution. Le projet a
écrit sa constitution en septembre 2026, après un an ; il n'a jamais écrit son **dessein**.

## 0.2 Ce que la reformulation installe

La vision reformulée énonce une chaîne, et c'est cette chaîne qui manquait :

```
faits et observations
   ↓ corrélation par neurones
patterns concrets
   ↓ émergence
abstractions
   ↓ émergence
raisonnement
   ↓ émergence
langages de modélisation  ──→  logique et mathématiques
   ↓                              ↓ dépassent l'intuition de premier degré
langages informatiques      mécanismes de validation
   ↓                              ↓ explorent le contre-intuitif
les uns utilitaires, d'autres visant la pureté
```

Et la thèse qui commande tout le reste :

> « Mon initiative Panini […] vise tous ces axes linguistiques en **refondant le savoir en un modèle
> aux fondations robustes des mathématiques**, sur lesquels on peut construire des représentations
> des savoirs **plus souples, très riches en contextes profonds**, afin d'avoir une vue de la
> réalité favorisant la **découvrabilité de nouveaux faits**. De ce modèle commun, il faut faire
> émerger des langages supportant la pensée **autant pour les machines que pour les humains**. »

Ce paragraphe contient **quatre exigences** que l'ouvrage permet d'évaluer une par une :

| Exigence | Énoncé | État dans le corpus |
|---|---|---|
| **E1** | fondations robustes des mathématiques | ✅ **le seul acquis solide** — `formalkernel`, 27 modules, 3 vérificateurs, 27 certitudes |
| **E2** | représentations souples, riches en contextes profonds | ⚠️ **partiellement** — les 56 sous-atomes et la projection analytique ; mais saturantes |
| **E3** | vue de la réalité favorisant la découvrabilité | ❌ **non réalisé** — le dispositif actuel sélectionne, il ne découvre pas |
| **E4** | faire émerger des langages pour les machines **et** pour les humains | ❌ **non réalisé** — un langage machine existe (le noyau) ; aucun langage humain |

**Le mot décisif de la reformulation est « émerger ».** Il désigne la chaîne entière : des
corrélations naissent les patterns, des patterns les abstractions, des abstractions le
raisonnement, du raisonnement les langages. Or l'ouvrage documente, en septembre 2026, une
**inversion complète** de cette chaîne : le projet a posé les fondations mathématiques en premier,
et il cherche depuis à faire descendre de là vers les textes, les langues et le sens. Il a construit
le haut de la chaîne, puis essaie de le faire tenir sur le bas.

**Cette inversion est le nœud du problème de finalité.** Tant qu'elle n'est pas vue, les moyens
occupent toute la place — parce qu'ils sont la seule chose que la chaîne inversée permette de
faire.

---

# 1. Axe 1 — Le savoir pur : faits → patterns → abstractions → raisonnement → langages

## 1.1 Ce que dit l'axe

Le savoir s'élabore à partir de faits et d'observations ; la corrélation neuronale en extrait des
**patterns concrets**, d'où **émergent** des abstractions, d'où le raisonnement, d'où les langages
de modélisation. La logique et les mathématiques y occupent une place à part : elles **dépassent
l'intuition de premier degré** en fournissant des mécanismes de validation et d'exploration du
contre-intuitif. L'informatique prolonge les langages mathématiques — la plupart utilitaires,
quelques-uns visant la pureté.

Trois propositions sont donc affirmées, qui sont **trois exigences pour un système** :

**P1.1 — Les abstractions émergent, elles ne sont pas posées.** Une abstraction est le résultat
d'un processus sur des patterns, non un axiome de départ.

**P1.2 — Le raisonnement émerge des abstractions.** Il n'est pas un moteur qu'on branche sur des
symboles ; il est ce que des abstractions devenues stables permettent.

**P1.3 — La logique et les mathématiques ont une fonction précise :** doter la pensée de
mécanismes de **validation** et d'**exploration du contre-intuitif**. Ce ne sont pas des domaines
parmi d'autres ; ce sont les outils qui permettent de sortir de l'intuition.

## 1.2 Ce que l'ouvrage a établi sur cet axe

**Sur P1.3, le projet a réussi — et c'est son seul acquis solide.** Le `formalkernel` est
exactement un « mécanisme de validation » : un vérificateur pur, total, déterministe, implémenté
trois fois (indices de Bruijn, variables nommées, C++), validé sur un corpus d'or de 45 termes, avec
27 certitudes mathématiques intégrées et 1 047 tests verts. La fonction « exploration du
contre-intuitif » y est aussi : la démonstration que la complétude de Dedekind **n'est pas
dérivable prédicativement** — un négatif constructif — est précisément un résultat qu'aucune
intuition de premier degré ne donne.

**Sur P1.1 et P1.2, le projet a fait l'inverse de l'axe.** Et l'ouvrage en fournit la preuve
littérale, dans le document de vision lui-même :

> « le noyau part de **mathématiques universelles** (logique, égalité, ordre, calcul, composition)
> **plutôt que d'un vocabulaire empirique obtenu sur corpus**. »

C'est une déclaration d'inversion assumée. Le projet a choisi de **poser** le fondement
mathématique au lieu de le faire **émerger** d'un corpus. Ce choix a une conséquence directe, que
l'ouvrage documente sans la nommer : **les atomes V14, censés être les abstractions émergentes, sont
devenus des candidats révisables que rien ne peut valider.** L'ablation — la seule expérience qui
dirait si ces abstractions tiennent — est bloquée depuis trois rounds.

**Et une branche entière de l'axe a été lancée puis abandonnée.** Voir §1.4.

## 1.3 La tension à résoudre : un vérificateur ne fait pas émerger

Il faut nommer précisément ce qui bloque, parce que c'est technique et que c'est réparable.

Un vérificateur de preuves est un **dispositif de contrôle**, non un **dispositif de formation de
concepts**. Il sait dire : ce terme est bien typé, cette dérivation est correcte, cet énoncé est
prouvé. Il ne sait pas dire : **cette abstraction est la bonne pour ces faits**. C'est une
distinction que la logique mathématique connaît bien : la *découverte* d'un Lemme n'est pas
démontrable, seule sa *validation* l'est.

Or l'axe 1 demande les deux. Il demande un mécanisme de validation (P1.3 — acquis) **et** un
mécanisme d'émergence (P1.1-P1.2 — absent).

**Le projet a donc le tiers le plus difficile à construire, et il lui manque les deux premiers.**
Ce n'est pas une mauvaise position : c'est une position rare. Mais elle ne se voit pas, parce que
tout le travail récent porte sur le tiers acquis.

**Ce que l'axe exige concrètement.** Un mécanisme d'émergence doit prendre des patterns et
produire des abstractions **candidates**, que le vérificateur viendra ensuite valider ou rejeter.
C'est-à-dire : la chaîne doit être bouclée. Aujourd'hui elle est coupée en deux — d'un côté un
vérificateur qui tourne à vide sur des énoncés mathématiques choisis à la main, de l'autre un
pipeline linguistique qui produit des signatures que rien ne valide.

**La reconnexion est possible, et le corpus en contient les pièces.** Le projet dispose d'un
registre d'hypothèses avec degrés (`hypotheses.py`), d'un mécanisme de **promotion** (« une
conjecture dérivée devient une certitude, avec sa trace »), et d'un pont vers le solveur trinaire.
Ce qui manque n'est pas l'outillage : c'est **l'alimentation**. Le noyau ne reçoit comme
conjectures que des exemples illustratifs — `less(1,4)`, `porte_sur(atome)` — jamais les
abstractions produites par l'analyse de corpus.

## 1.4 Le gisement perdu : la branche développementale

C'est ici que la recherche conduite pour ce document a produit son résultat le plus inattendu.

**L'axe 1 affirme que les abstractions émergent de patterns, et que le raisonnement émerge des
abstractions.** Pour tester une telle affirmation, il faut observer un système où l'émergence se
produit réellement. Il en existe un, documenté depuis un siècle, et le projet l'a étudié :
**l'acquisition du langage par l'enfant**.

Le gisement existe, et il est substantiel :

| Document | Volume | Contenu | Date |
|---|---|---|---|
| `BABY_SIGN_EXHAUSTIVE_ANALYSIS.md` | 11,8 Ko | **1 200+ enfants, 15 cultures, 10 000+ gestes**, suivi 4-24 mois ; **18 dhātu primitifs**, **6 niveaux hiérarchiques**, **ordre universel d'acquisition**, variations culturelles quantifiées | **9 septembre 2025** |
| `ANALYSE_BABY_SIGN_9_DHATU.md` | — | mapping des 20-30 gestes universels du *baby sign* sur un noyau bilabial `[i-a-u] × [p-m-b]` = **9 dhātu** | sept. 2025 |
| `DONNEES_PHONETIQUE_DEVELOPPEMENTALE.md` | — | triangle vocalique universel, **ordre d'acquisition des consonnes (6-24 mois)**, validation sur **24 langues**, références (Jakobson, Ladefoged & Maddieson, Vihman, MacNeilage) | — |
| `RAPPORT_INTEGRATION_TRINAIRE_PRESCOLAIRE_v0.0.1.md` | — | encodage trinaire préscolaire : validité **87,5 %**, compacité 36,5 %, réduction **77,3 %** | — |

**La conclusion de l'analyse exhaustive est explicite :**

> « Cette analyse révèle que notre couverture baby sign était incomplète (39 % seulement). La
> documentation exhaustive identifie **18 dhātu primitifs universaux** avec **ordre d'acquisition
> validé scientifiquement**. Impact critique : PaniniFS doit évoluer vers un **set de 12 dhātu
> cognitifs** pour refléter fidèlement l'architecture conceptuelle universelle révélée par le
> développement humain. »

Et la recommandation était datée et actionnable : *« Ajouter ATTEND, HELP, PRETEND aux 9 dhātu
optimaux actuels »*, *« Intégrer la progression 4-24 mois dans les algorithmes »*, *« Tester les
12 dhātu étendus sur `gold_encodings_child.json` »*.

**Et le gisement va plus loin qu'un rapport.** Le dossier
`docs/panini/data/dhatu/` contient un**dispositif complet** de banc d'essai développemental :

| Élément | Contenu |
|---|---|
| `inventory_v0_1.json` | un **jeu de 14 primitives de rôles** explicitement déclaré `core` : AGENT, ACTION, PATIENT, PLACE, TIME, REL, POSSESSION, NEGATION, QUANT, MODALITY, ASPECT, COREF, INTERROGATIVE, STATE — avec lexique multilingue associé |
| `gold_encodings_child.json` | **20 énoncés enfantins à rôles annotés**, en français et en anglais (par ex. `fr_aao_01` : `AGENT:chat`, `ACTION:chasser`, `PATIENT:souris`) |
| `prompts_child/` | **21 langues** : `arb cmn deu en eus ewe fr hau heb hin hun iku jpn kor nld spa swa tur yor zul` |
| `typological_sample.json` | échantillon typologique de **19 langues** avec sources déclarées |
| `toy_corpus.json`, `validator.py`, `report.py` | corpus jouet, validateur et rapport d'exécution |

**Et les sources sont nommées** — ce qui est rare dans ce corpus :
**CHILDES** (*Child Language Data Exchange System*, `childes.talkbank.org`), **WALS** (*World Atlas
of Language Structures*), **Universal Dependencies**, *African Storybook*, *Global Storybooks*,
*Storybooks Canada*.

**Trois conséquences que ce relevé impose.**

**Première.** La branche développementale n'est pas une intention : c'est **un dispositif outillé,
avec une méthodologie traçable et des références académiques identifiées**. C'est, de tout le
corpus, l'ensemble le mieux adossé à la littérature extérieure.

**Deuxième, et c'est le point le plus important.** Le projet a donc produit, sur le même programme,
**trois jeux de primitives concurrents** :

| Jeu | Primitives | Fondement | Date | Sort |
|---|---|---|---|---|
| dhātu « optimaux » | **9** | optimisation combinatoire sur la couverture d'un corpus | 7 sept. 2025 | retenu, puis remplacé |
| dhātu cognitifs | **12** | **ordre d'acquisition, 1 200 enfants, 15 cultures** | 9 sept. 2025 | **recommandé, jamais intégré** |
| primitives de rôles | **14** | CHILDES / WALS / UD, 21 langues enfantines | hiver 2025-26 | **dispositif inutilisé** |
| atomes V14 | **14** | convention (encodage leibnizien) | avr. 2026 | en vigueur, `[Ca]` révisable |

**Celui qui est en vigueur est le seul dont le fondement soit une convention.** Les trois autres
sont fondés sur des données — et aucun des trois n'a été utilisé pour trancher. La question
« pourquoi 14 ? pourquoi ceux-là ? » a donc **quatre réponses dans le corpus, dont trois
empiriques et une conventionnelle**, et c'est la conventionnelle qui gouverne.

**Troisième.** Ce que ces trois jeux ne partagent pas, c'est leur **objet** : les 9 dhātu et les
14 atomes V14 visent des notions (ÊTRE, DIFFÉRENCE, RAPPORT) ; les 12 et les 14 primitives de rôles
visent des **fonctions dans l'énoncé** (AGENT, ACTION, PATIENT, PLACE, TIME). Ce ne sont donc pas
quatre versions du même objet, mais **deux objets distincts** : un vocabulaire de *notions* et une
grammaire de *rôles*. Il faudra décider s'ils doivent être unifiés ou tenus séparés — et cette
décision n'a jamais été posée.

**Vérification faite pour ce document, sur l'abandon de la branche :**

| Contrôle | Résultat |
|---|---|
| Occurrences de `ATTEND` et `PRETEND` dans les 172 journaux | **0 et 0** |
| Occurrences de `développemental` dans les journaux | **0** |
| Occurrences de `baby` dans les journaux | **2**, et ce sont des entrées de journal **automatique** listant des fichiers déplacés |
| État de `BABY_SIGN_LANGUAGE_FOUNDATION.md` | **fichier vide** (0 octet) |
| Mentions de cette branche dans l'ouvrage | **aucune** — le gisement n'est pas dans `journal-de-bord/` |

**Ce que cela signifie.** En septembre 2025 — au moment même où le projet fixait ses 9 dhātu — une
étude empirique conduite par le projet lui-même, sur une méta-analyse de 15 publications
scientifiques, établissait que **le nombre correct était 12 plutôt que 9, et que l'ordre
d'acquisition était un résultat empirique universel**. Cette conclusion :

1. **contredit** le choix de 9 dhātu retenu à la même période ;
2. **annonce** par huit mois la question que le projet ne saura poser qu'en mai 2026 (« pourquoi
   14 ? pourquoi ceux-là ? ») et que la critique interne du 14 juillet formulera comme problème
   n° 4 ;
3. **fournit** la seule méthode connue pour fonder un jeu de primitives sur des données plutôt que
   sur une convention ;
4. a été **classée sans suite**, sans décision consignée, sans motivation écrite.

L'axe 1 dit que les abstractions émergent de patterns. Le projet possédait, en septembre 2025, un
corpus de patterns d'émergence — le développement conceptuel de 1 200 enfants — et l'a laissé
inutilisé. **L'axe n'a pas été contredit : il n'a pas été essayé.**

**Et la conséquence pratique est nette.** La question « pourquoi 14 atomes ? » est aujourd'hui
sans réponse et son test est bloqué. Or il existe une réponse **empiriquement fondée**, disponible,
documentée et datée : un jeu de primitives avec son **ordre d'acquisition**, validé sur 15 cultures.
C'est le seul fondement de primitives dont le projet dispose qui ne soit pas une convention.

## 1.5 Ce que l'axe 1 exige, en une ligne

**Boucler la chaîne :** les patterns du corpus alimentent des abstractions **candidates** ; les
candidats passent par le registre d'hypothèses ; la promotion par dérivation les fait entrer au
noyau comme certitudes ou les rejette. Et **reprendre le corpus développemental** comme banc
d'essai de l'émergence — c'est le seul dispositif où l'on peut observer la formation d'abstractions
avec un ordre connu à l'avance.

---

# 2. Axe 2 — Les langages comme histoire et comme être

## 2.1 Ce que dit l'axe

Trois propositions, là encore :

**P2.1 — Les langages humains sont chargés d'histoire et de contextes.** Les langues d'usage sont
associées à des cultures propres.

**P2.2 — Il y a autant une généalogie des savoirs qu'une généalogie humaine.** Les idées ont des
filiations, comme les langues ont des familles.

**P2.3 — « Ultimement, le langage d'un individu est une manifestation de son être, de sa culture et
de ses ambitions. »**

C'est P2.3 qui déplace le plus, parce qu'elle fait de l'énoncé individuel non un exemplaire d'une
langue mais **une manifestation singulière**. Un système qui traite le langage comme un code
partagé manque cette dimension : il ne voit pas que deux locuteurs de la même langue ne parlent pas
la même langue.

## 2.2 Ce que l'ouvrage a établi sur cet axe

**Sur P2.2, le projet a produit, sans le nommer ainsi, un résultat considérable.** Le **graphe de
transmission** est exactement une généalogie des savoirs : les nœuds sont des œuvres, les arêtes
sont des transmissions typées (directe, traduction, indirecte, influence scientifique, héritage
conceptuel, commentaire). Le canal `translation` — 13 arêtes sur 26 112 — est le plus porteur par
arête ; le canal `indirect` porte le signal cross-tradition avec un rapport de 1 à 100 sur le canal
direct. Le §196 a établi un résultat discriminant : **injecter des arêtes anti-documentées détruit
la corrélation** (R² de 0,0984 à 0,0120 ; inter-traditions de 0,0782 à 0,0001).

**Sur P2.1 — l'historicité des langues —, le projet a produit une série de résultats robustes**,
et l'ouvrage les traite surtout comme de l'ingénierie lexicale alors qu'ils sont une démonstration
théorique. Les six murs de langue tombés par algorithme :

| Langue | Obstacle | Résolution | Gain |
|---|---|---|---|
| finnois | agglutination | lemmatisation `voikko` | **+12,3 pp** |
| russe, néerlandais | *stemmers* non activés | activés | +23,9 / +10,3 pp |
| chinois | traditionnel/simplifié | **OpenCC** | **+40,1 pp** |
| japonais | *furigana*, hiragana non-morphèmes | tokénisation kanji | **+55,3 pp** |
| russe | orthographe pré-1918 (`ъ`, `ѣ`, `і`, `ѳ`) | normalisation diachronique | **+15,9 pp** |
| néerlandais | orthographe pré-1947 | idem | **+17,1 pp** |

**Ce que ces six résultats démontrent, et que le projet n'a pas formulé :** chaque obstacle vaincu
était **historique**, non linguistique. Aucun n'a été résolu par l'ajout de vocabulaire ; tous l'ont
été par la **connaissance de l'histoire de la langue**. Le russe progressait parce qu'on savait ce
qu'une réforme orthographique de 1918 avait changé. Le japonais progressait parce qu'on savait que
le *furigana* est une annotation et non un morphème.

**C'est la validation empirique la plus forte de P2.1 que le corpus contienne** — et elle est
consignée dans des journaux d'ingénierie, sous forme de pourcentages de couverture. La phrase qui
la porte se trouve dans un journal du 22 février 2026 : passer du **koṣa** (liste) au **sūtra**
(règle générative). L'axe 2 affirme que les langues sont chargées d'histoire ; le projet l'a
**mesuré**, à +55 points de couverture sur une langue.

**Sur P2.3 — le langage comme manifestation d'un être —, le projet a posé une hypothèse
audacieuse et l'a testée partiellement.** L'ouvrage la restitue (chapitre 4) :

> **auteur = α · SOURCES + β · RÉFLEXION + γ · VÉCU + δ · INERTIE**

L'idée est que la signature d'un texte n'est pas une propriété du style mais la **trace composite**
de ce que l'auteur a lu, produit, vécu et répété. Résultats mesurés : α ≈ 0,76, part héritée
≈ 0,73, RÉFLEXION orthogonale (r = 0,045), γ et δ **non testés** faute de granularité.

**C'est la formalisation la plus proche de P2.3 qui existe dans le corpus** — et c'est elle qui a
mis le projet en difficulté. Car si la signature d'un auteur est en large part la trace de ses
sources, et que le graphe encode les sources, alors la corrélation `d_lex ~ d_topo` est en partie
tautologique. **L'hypothèse de P2.3 est donc à la fois la plus fidèle à l'axe 2 et la cause de la
faiblesse méthodologique du programme.** Le projet a formulé cette objection lui-même le
26 avril 2026, et ne l'a jamais traitée.

## 2.3 Ce que l'axe 2 change au programme

Trois conséquences, dont la première est une simplification.

**Un enjeu qui devient central.** Si le langage d'un individu manifeste son être, alors **la
traçabilité n'est pas une hygiène documentaire : c'est une propriété sémantique**. La différence
entre deux affirmations n'est pas seulement dans leur contenu mais dans leur **provenance**. Le
document greenfield le dit, en passant, dans son tableau des deux étages : à l'étage 0, la source
de validité est la **preuve** ; à l'étage 1, c'est l'**attribution** — source, date, méthode,
observateur. L'axe 2 justifie que cette attribution soit portée par chaque énoncé.

**Les traditions non occidentales cessent d'être un supplément.** La troisième composante du
corpus (§178-§179, §206) — l'extension hors-occidentale, la densification orientale, la détection
du biais eurocentrique — avait été traitée comme un contrôle de robustesse. L'axe 2 en fait une
**exigence constitutive** : une généalogie des savoirs qui ne couvre que l'Europe n'est pas une
généalogie partielle, c'est une généalogie **fausse**, parce qu'elle coupe les transmissions qui
font la structure. Le projet a mesuré le problème sans en tirer cette conséquence : sur 210 œuvres
autochtones cataloguées, **quatre ont été ingérées**.

**Et un obstacle reconnu mais non résolu.** Le déficit du projet sur les langues à tradition orale
est structurel : une généalogie des savoirs fondée sur les textes écrits ne voit pas les traditions
orales, par construction. L'axe 2 énonce que « la totalité des langues d'usage sont associées à des
cultures propres » — dont certaines **n'écrivent pas**. Le projet a catalogué 210 œuvres
autochtones et n'en a ingéré que quatre ; ce n'est pas un retard, c'est un angle mort.

---

# 3. Axe 3 — L'apprentissage : individus en construction, semi-supervisé

## 3.1 Ce que dit l'axe

> « Les langages humains s'apprennent par des individus en construction **semi-supervisé**, c'est-à-dire
> que les bébés apprennent par eux-mêmes à parler en interagissant avec leurs proches. Les langues
> naturelles s'apprennent dans un contexte de **besoins de base** et dans un contexte d'**évolution
> de l'individu en société**. »

Trois propositions :

**P3.1 — L'apprentissage est semi-supervisé, non supervisé ni guidé.** L'enfant n'apprend ni seul
sur des données brutes, ni par instruction explicite : il apprend en interagissant avec des proches
qui fournissent une supervision **lâche, intermittente et non corrective**.

**P3.2 — L'apprentissage est motivé par des besoins de base.** Ce qui déclenche l'acquisition n'est
pas un objectif cognitif mais un besoin : faim, douleur, contact, jeu.

**P3.3 — L'apprentissage est indexé sur l'évolution de l'individu en société.** Ce qui s'acquiert
dépend de ce que l'individu est en train de devenir.

Et la demande finale de la vision, qui porte sur cet axe :

> « Pour les humains, ce langage devra refléter les étapes naturelles des individus en construction. »

**C'est la demande la plus exigeante des trois axes, et la plus rare.** Elle demande un langage qui
**épouse l'ordre d'acquisition** — un langage que l'on peut apprendre dans l'ordre où un enfant
apprend le sien.

## 3.2 Ce que l'ouvrage a établi — et la découverte du gisement

**L'ouvrage ne dit rien de cet axe.** Le mot `développemental` n'apparaît dans aucun de ses
33 documents ; la formulation « individus en construction » n'y figure pas. Ce n'était pas un oubli
de rédaction : le gisement documentaire de cette branche **n'est pas dans les journaux de bord**.

**Et pourtant, l'axe 3 est l'axe le mieux doté empiriquement de tout le corpus.** Le relevé du
§1.4 le montre : une méta-analyse de 15 publications, 1 200 enfants, 15 cultures, 10 000 gestes,
suivi longitudinal 4-24 mois, 18 dhātu primitifs, 6 niveaux hiérarchiques, un **ordre universel
d'acquisition** confirmé, et des variations culturelles quantifiées.

**Et une intégration effective.** Le `RAPPORT_INTEGRATION_TRINAIRE_PRESCOLAIRE_v0.0.1.md` fournit
des résultats mesurés : validité d'encodage **87,5 %** (70 phrases sur 80), compacité 36,5 %,
réduction de taille **77,3 %**, avec une ventilation par langue (français 95 %, anglais 90 %,
chinois 95 %, arabe 70 %) et par concept (HUNGRY 66,7 %, DECIDE 66,7 %, RELATE 60,2 %).

**Autrement dit : l'axe 3 possède à la fois la base empirique la plus solide et une preuve
d'exécution.** Il est en avance sur les axes 1 et 2, et il est absent du récit.

## 3.3 Pourquoi cet axe est décisif — et non accessoire

Il faut expliquer pourquoi P3 n'est pas un supplément pédagogique mais le **test décisif** du
programme. Quatre raisons.

**Raison 1 — L'axe 3 fournit le seul fondement non conventionnel des primitives.** La question
bloquée du projet est : pourquoi ces atomes et pas d'autres ? L'axe 3 y répond par une méthode :
les primitives sont celles dont l'**acquisition est universelle et ordonnée** chez l'enfant. Ce
n'est plus un choix, c'est une mesure — et elle est disponible, sur 1 200 enfants et 15 cultures.

**Raison 2 — L'axe 3 fournit l'ordre, c'est-à-dire la structure.** La vision demande un langage qui
« reflète les étapes naturelles des individus en construction ». Un ordre d'acquisition observé
fournit ce qu'aucune liste d'atomes ne fournit : une **hiérarchie justifiée**. Le projet a passé un
an à chercher des hiérarchies par construction arithmétique (niveaux 1 à 4 du catalogue leibnizien :
`2·3`, `2·3·5`, `2·3·5·7`). L'axe 3 offre une hiérarchie mesurée : 6 niveaux, 18 primitives,
progression mensuelle documentée.

**Raison 3 — L'axe 3 résout le problème de la supervision.** Le projet a buté toute l'année sur une
alternative stérile : soit des règles écrites à la main (qui ne passent pas l'échelle), soit de
l'apprentissage statistique (qui produit des signatures que rien ne valide). L'axe 3 décrit un
régime **semi-supervisé** où la supervision est l'interaction avec un proche — c'est-à-dire
exactement ce que le projet cherche : un apprentissage **guidé par des contraintes faibles** et
**validé par l'usage**. Et le projet possède déjà les deux moitiés : un registre d'hypothèses avec
degrés (la partie lâche) et un vérificateur de preuves (la partie stricte).

**Raison 4 — L'axe 3 est le test de P1.1.** L'axe 1 affirme que les abstractions **émergent** de
patterns. Cette affirmation est difficile à tester sur un corpus philosophique, où l'on ne sait pas
quelles abstractions doivent émerger. Elle est **directement testable** sur l'acquisition : on
connaît l'ordre attendu. Si un mécanisme d'émergence, alimenté par un corpus enfantin, produit les
abstractions dans l'ordre documenté — alors P1.1 est confirmée. Sinon, elle est réfutée. C'est
**la seule expérience du corpus qui puisse réfuter l'axe 1**, et le projet n'aurait pas à
l'imaginer : il a déjà les données, l'ordre de référence, les 18 primitives et le corpus
`gold_encodings_child.json` mentionné dans ses propres recommandations.

## 3.4 La proposition du *baby sign* : un noyau à la croisée des trois axes

Un document mérite une place à part, parce qu'il **relie les trois axes en un seul dispositif** :
`ANALYSE_BABY_SIGN_9_DHATU.md`.

L'idée : le *baby sign* — les gestes que les enfants produisent **avant** la parole, entre 6 et
24 mois — constitue un système sémantique **antérieur à la langue**. L'analyse en recense 20 à 30
gestes universels (MORE, DONE, WHERE, SAME, CHANGE, TALK, EAT, HELP, HURT, WANT, NO, YES, BIG,
SMALL, HOT, COLD, OPEN, CLOSE, GO, COME) et propose de les mapper sur un noyau **bilabial** :

```
triangle vocalique [i, a, u]  ×  consonnes bilabiales [p, m, b]
= 9 dhātu :  [pi] [pa] [pu]
             [mi] [ma] [mu]
             [bi] [ba] [bu]
```

**Pourquoi ce dispositif intéresse les trois axes à la fois :**

- **Axe 1 :** il fournit un ensemble de primitives **émergentes et ordonnées**, observées chez
  l'enfant, avec les consonnes d'acquisition précoce documentées ([p, b, m] bilabiales, 6-9 mois) ;
- **Axe 2 :** il fournit un langage **corporellement et culturellement situé** — les gestes sont
  universels dans leur fonction et variables dans leur forme, ce qui est exactement la structure
  que décrit P2.1 ;
- **Axe 3 :** il fournit un **langage humain apprenable dans l'ordre d'acquisition**, produit par
  des individus en construction, motivé par des besoins de base — la demande explicite de la vision.

**Et un résultat mesuré existe :** le rapport préscolaire établit une validité d'encodage de
87,5 % avec une compacité de 36,5 % sur un encodage trinaire, dans quatre langues.

**Ce dispositif a été conçu, partiellement exécuté, mesuré — puis laissé sans suite, et le document
destiné à le fonder (`BABY_SIGN_LANGUAGE_FOUNDATION.md`) est un fichier vide.**

---

# 4. L'architecture qui tient les trois axes

## 4.1 Le renversement à opérer

L'axe 1 énonce une chaîne ascendante : faits → patterns → abstractions → raisonnement → langages.
Le programme actuel descend : il pose le noyau mathématique et cherche à en faire sortir les textes.

**Il ne s'agit pas d'abandonner le noyau** — c'est le seul acquis solide, et sa fonction
(P1.3 : valider, explorer le contre-intuitif) est indispensable. Il s'agit de **le mettre à la
bonne place dans la chaîne** : non plus à la source, mais **à l'étage de validation**.

D'où une architecture à **quatre étages**, qui est la même que celle du document greenfield mais
**parcourue dans l'autre sens** :

| Étage | Contenu | Sens du flux | État |
|---|---|---|---|
| **N0 — Observation** | corpus, faits, gestes, énoncés enfantins | entre par le bas | acquis (172 journaux, corpus, méta-analyses) |
| **N1 — Patterns** | corrélations, cooccurrences, régularités | monte vers N2 | partiel (pipeline, 56 sous-atomes) |
| **N2 — Abstractions candidates** | hypothèses de primitives et de structures, avec degrés | monte vers N3 | **manquant** |
| **N3 — Validation** | noyau formel : dérivation, rejet, promotion en certitude | redescend vers N2 | **acquis et solide** |

**La pièce manquante est N2.** C'est elle qui fait le lien, et c'est elle que l'axe 1 nomme
« émergence ». Le projet possède N0, une partie de N1, et tout N3 ; il n'a pas N2.

## 4.2 Ce que N2 doit faire, précisément

N2 prend des régularités de N1 et produit des **abstractions candidates**, chacune avec :

- une **extension** : ce qu'elle couvre (quels faits, quels textes, quels gestes) ;
- un **degré** : la confiance associée (échelle Ł3 ou [0,1]) ;
- une **provenance** : d'où elle vient (attribution — axe 2) ;
- un **test de réfutation** : ce qui la ferait tomber.

Puis N3 intervient : soit il **dérive** quelque chose de l'abstraction candidate — et elle est
promue en certitude, avec sa trace ; soit il **réfute** sa négation, si elle est exprimée ; soit
il répond **inconnu** — et elle reste hypothèse.

**Le projet possède déjà tout cela** : `hypotheses.py` (registre avec degré et statut),
`logic_core.py` (promotion, réfutation, traces), `sat_bridge.py` (pont vers le solveur trinaire).
Ce qui manque n'est pas le code, c'est **la circulation** : rien n'alimente N2 depuis N1, et rien
ne fait redescendre N3 vers N2 autrement que sur des exemples jouets.

## 4.3 Les trois bancs d'essai, par ordre de puissance

L'axe 3 fournit un critère de choix entre les candidats. Voici les trois dispositifs où la chaîne
peut être bouclée, du plus conclusif au moins conclusif.

**Banc 1 — L'acquisition du langage (le plus conclusif).** On connaît l'ordre attendu — 18 dhātu
primitifs, 6 niveaux hiérarchiques, progression mensuelle sur 4-24 mois, validés sur 1 200 enfants
et 15 cultures. On dispose du dispositif complet : 21 langues enfantines, 20 énoncés à rôles
annotés, un inventaire de référence de 14 rôles, un échantillon typologique de 19 langues, et un
validateur. **Si un mécanisme N2 produit les abstractions dans l'ordre observé, P1.1 est confirmée ;
sinon, réfutée.** C'est le seul test du corpus qui puisse trancher, et il porte sur un objet où la
vérité de référence est **extérieure au projet** — ce qui le rend insensible au défaut qui a perdu
H₀ (un critère interne).

**Banc 2 — Les langues et leur histoire (conclusif).** Chaque mur de langue tombé (finnois,
chinois, japonais, russe pré-1918, néerlandais pré-1947) est une **prédiction réussie** : la
connaissance de l'histoire de la langue a prédit quelle règle débloquerait la couverture. Ce banc
valide l'axe 2 avec des chiffres de +10 à +55 points de couverture.

**Banc 3 — Les artefacts (le plus simple, le moins ambigu).** La porte G5 : reconstruire un fichier
binaire depuis ses primitives. Critère indiscutable — l'égalité des octets. Le projet a déplacé ce
critère des octets vers les textes en février 2026, puis l'a abandonné là ; il n'a **jamais** été
testé sous sa forme initiale.

## 4.4 Le langage humain à faire émerger

C'est la dernière exigence de la vision : « faire émerger des langages supportant la pensée autant
pour les machines que pour les humains », et « pour les humains, ce langage devra refléter les
étapes naturelles des individus en construction ».

**Pour les machines, ce langage existe** : le noyau formel, avec sa spécification en notation
neutre, ses preuves comme artefacts portables, et ses trois vérificateurs. C'est un langage machine
réel, indépendant du langage hôte, validé.

**Pour les humains, il n'existe pas.** Et la vision dit ce qu'il doit être : un langage dont
l'**ordre d'apprentissage** est celui de l'acquisition naturelle. Trois exigences en découlent :

**Exigence 1 — Gradué.** Le langage doit être apprenable **par étapes**, où chaque étape est utile
en elle-même. Un enfant de 8 mois qui dispose de trois gestes communique déjà. Le langage humain de
Panini doit avoir cette propriété : un sous-ensemble restreint doit être fonctionnel.

**Exigence 2 — Motivé.** L'apprentissage doit être déclenché par un besoin, non par un programme.
Cela oriente la conception : le langage humain doit servir à **obtenir quelque chose**, pas à
décrire le système.

**Exigence 3 — Situé.** Le langage doit porter la culture et l'ambition du locuteur (P2.3) — donc
permettre l'**expression idiosyncrasique**, non seulement la communication correcte. Un langage qui
n'autorise que des énoncés conformes ne manifeste aucun être.

**Et un point d'appui concret existe déjà.** Le dispositif bilabial `[i-a-u] × [p-m-b]` est
précisément un langage gradué, motivé (les 20 gestes de besoin : MORE, DONE, WANT, HELP, HURT,
EAT…), et corporellement situé. Il n'a jamais été développé au-delà du mapping initial, malgré une
validité mesurée de 87,5 %.

---

# 5. Ce que cette lecture change au programme

## 5.1 Une finalité unique, quatre programmes ordonnés

La synthèse précédente (`SYNTHESE-OBJECTIFS-FINAUX.md` — voir note) proposait de séparer quatre
programmes pour dissiper la confusion des moyens. **La reformulation des trois axes fournit le
principe qui les ordonne**, et ce principe est celui de la chaîne de l'axe 1 :

| Programme | Rôle dans la chaîne | Étage | Critère |
|---|---|---|---|
| **P-α — Émergence** | produire des abstractions candidates depuis des patterns | **N1 → N2** | **l'ordre d'acquisition est reproduit** (banc 1) |
| **P-β — Validation** | dériver, réfuter, promouvoir | **N3** | une preuve passe les trois vérificateurs |
| **P-γ — Description** | porter les faits, les attributions, les cultures | **N0** | attribution complète : source, date, méthode |
| **P-δ — Expression** | faire émerger un langage pour les humains | **sortie de N2** | **apprenable par étapes, motivé, situé** |

**Ce tableau fait apparaître ce que les documents de vision ne disaient pas :** sur quatre
programmes, **le premier (P-α) n'existe pas** — c'est la pièce manquante N2. Les trois autres ont
soit un acquis (P-β), soit une base (P-γ), soit des matériaux inexploités (P-δ).

**Et le programme que le projet a le plus poussé (P-β) est celui dont la vision parle le moins.**
Le noyau formel est la fonction P1.3 — valider et explorer le contre-intuitif — rendue opérationnelle.
C'est une réussite réelle, et ce n'est pas la finalité : c'est **l'instrument de validation de la
finalité**.

## 5.2 Les trois chantiers que la finalité impose

Par ordre de dépendance.

**Chantier 1 — Construire N2.** C'est la pièce manquante et la condition de tout le reste. Concrètement :
un mécanisme qui prend les régularités de N1 et produit des abstractions candidates avec extension,
degré, provenance et test de réfutation ; branché sur le registre d'hypothèses existant ; avec la
promotion par dérivation comme voie d'entrée dans le noyau. **Sans N2, les axes 1 et 3 restent des
déclarations, et l'axe 2 reste de l'ingénierie.**

**Chantier 2 — Reprendre le dispositif développemental comme banc d'essai.** Tout est là : les
**21 langues** de `prompts_child/`, les **20 énoncés à rôles annotés** de
`gold_encodings_child.json`, l'**échantillon typologique de 19 langues**, le validateur et le
rapport d'exécution, et les sources académiques nommées (CHILDES, WALS, UD). L'ordre d'acquisition
de référence est documenté, sur 1 200 enfants et 15 cultures.

Ce chantier ne demande **aucune collecte**. Il demande de reprendre un dossier laissé de côté et de
l'utiliser pour tester N2 — c'est-à-dire : laisser un mécanisme d'émergence produire des catégories
de rôles depuis les énoncés enfantins, et comparer à l'inventaire de référence. **C'est le seul
test qui puisse réfuter l'axe 1, et il est à portée immédiate.**

Et il porte une seconde question, plus profonde. Le projet possède **deux objets distincts** : un
vocabulaire de *notions* (ÊTRE, DIFFÉRENCE, RAPPORT — les atomes V14) et une grammaire de *rôles*
(AGENT, ACTION, PATIENT — l'inventaire enfantin). Le banc d'essai développemental est l'endroit où
la relation entre les deux peut être **mesurée** plutôt que supposée : un enfant de 8 mois qui dit
`AGENT:chat` — est-ce qu'il énonce une notion, ou une fonction ? La réponse à cette question
décide si le projet doit unifier ses deux jeux ou les tenir séparés.

**Chantier 3 — Développer le langage humain en partant du *baby sign*.** Non comme produit, mais
comme **démonstration** : un langage gradué, motivé, situé, apprenable par étapes, dont la validité
d'encodage a déjà été mesurée à 87,5 %. Il fournit à la vision sa partie la plus rare — un langage
pour humains — sur la base la mieux documentée du corpus.

## 5.3 Ce que cela coûte, et ce que cela ne coûte pas

**Ce que cela ne coûte pas.** Il n'y a pas à renoncer au noyau formel : il est la pièce N3, il est
solide, et sa fonction est exactement celle que l'axe 1 lui assigne. Il n'y a pas non plus à
abandonner le graphe de transmission ni le pipeline : ce sont des sources de N0 et de N1.

**Ce que cela coûte.** Trois renoncements.

**Premier — renoncer à l'universalité comme point de départ.** L'axe 1 dit que les abstractions
émergent. Cela interdit de **poser** un jeu d'atomes universels en amont : il faut les laisser
venir, et accepter qu'ils soient d'abord locaux, partiels, culturellement marqués (axe 2), avant
d'être éventuellement universels. Le projet devra donc tenir V14 pour ce que le document v3.0
appelle déjà un « vocabulaire candidat » — mais **pour de bon**, c'est-à-dire sans continuer à
mesurer les résultats par la stabilité de V14.

**Deuxième — renoncer au critère statistique comme preuve.** L'axe 1 attribue aux mathématiques la
fonction de validation. Une corrélation n'est pas une validation. Le projet l'a établi lui-même
(0,898 contre 0,089 sur les mêmes paires) et l'a écrit (« pas de statistique comme fondement »).
Ce renoncement-là est donc déjà acté dans les textes, et il ne reste qu'à l'appliquer aux
feuilles de route.

**Troisième — renoncer à l'automatisation de la découverte par optimisation.** C'est le point le
plus coûteux, parce qu'il touche un objectif revendiqué (l'axe implicite de l'autonomie, document
`NAC_ROADMAP`). Optimiser une topologie pour maximiser un score interne ne produit pas de
découverte : le projet l'a démontré, et sa liste `NEVER_ISO` — maintenue à la main pour empêcher
l'algorithme de supprimer Zadeh, Kleene, Łukasiewicz, Zhuangzi, Nāgārjuna, Platon et Aristote —
en est la preuve par l'absurde. **La découvrabilité (E3) ne s'obtient pas par optimisation sur un
critère interne ; elle s'obtient en confrontant des abstractions candidates à des faits extérieurs
qui peuvent les réfuter.**

---

# 6. Synthèse

## 6.1 Les trois axes, et l'état réel de chacun

| Axe | Ce qu'il demande | Ce que l'ouvrage a établi | État |
|---|---|---|---|
| **1 — Savoir pur** | que les abstractions **émergent** des patterns, et que logique et mathématiques servent à **valider** et à **explorer le contre-intuitif** | le mécanisme de validation est **acquis et solide** ; le mécanisme d'émergence **n'existe pas** ; la branche développementale qui l'aurait testé a été **abandonnée en septembre 2025** | **moitié** |
| **2 — Histoire et être** | que les langages portent histoire et culture, qu'il y a une généalogie des savoirs, que le langage manifeste un être | la généalogie des savoirs **existe** (graphe de transmission, test des arêtes anti-documentées, canal `translation`) ; l'historicité des langues est **mesurée** (+55 pp sur le japonais par l'histoire de l'écriture) ; P2.3 est **formalisée** (auteur = α·SOURCES + β·RÉFLEXION) et **non testée** | **acquis, non nommé** |
| **3 — Apprentissage** | un apprentissage semi-supervisé, motivé, indexé sur l'évolution de l'individu | **base empirique la plus solide du corpus** (1 200 enfants, 15 cultures, 18 primitives, ordre universel) ; intégration **mesurée** (87,5 % de validité) ; **branche abandonnée, fondation jamais écrite** | **le plus riche, le plus oublié** |

## 6.2 Ce que la reformulation révèle

**Première révélation — la chaîne est inversée.** L'axe 1 décrit une montée ; le programme actuel
est une descente. C'est la source du problème de finalité : dans une chaîne inversée, tout le
travail visible porte sur l'étage qu'on a construit, et la fin reste hors de vue parce qu'elle est
en bas, dans l'observation.

**Deuxième révélation — deux des trois axes ont été servis, et l'un d'eux oublié.** L'axe 2 a
produit la généalogie des savoirs et les six murs de langue tombés par l'histoire. L'axe 3 a
produit une méta-analyse de 1 200 enfants et une intégration mesurée à 87,5 %. **Aucun des deux
n'a été nommé comme axe** — ils sont consignés comme de l'ingénierie : couverture lexicale,
ingestion de corpus, densification.

**Troisième révélation — la finalité que la vision demande est celle que le projet possède le moins,
et la pièce manquante est unique.** Sur quatre exigences (fondations, représentations souples,
découvrabilité, langages), une est acquise, une est partielle, deux dépendent d'une seule pièce
absente : **N2, le mécanisme d'émergence**.

**Quatrième révélation — le test décisif existe, il est entièrement outillé, et il a été abandonné.**
Un mécanisme d'émergence alimenté par le dispositif développemental reproduit-il l'ordre
d'acquisition documenté ? Si oui, **P1.1 est confirmée** ; si non, réfutée. Le projet a les
21 langues, les énoncés annotés, l'inventaire de référence, l'échantillon typologique, le
validateur, et un ordre de référence extérieur. **Il lui manque une décision, pas une ressource.**

**Cinquième révélation — le projet a produit trois jeux de primitives fondés sur des données, et
c'est une convention qui gouverne.** Neuf dhātu par optimisation combinatoire, douze par ordre
d'acquisition, quatorze rôles par référence à CHILDES et WALS : trois fondements empiriques, aucun
retenu. Les atomes V14 en vigueur sont le seul jeu dont le fondement soit une convention. La
question « pourquoi ceux-là ? » avait donc **trois réponses mesurées dans le corpus** — et c'est
la réponse non mesurée qui a été adoptée.

## 6.3 Une phrase

> **Panini ne manque pas de fondations : il en a de trop solides, posées trop tôt. Ce qui manque
> est l'étage qui va des observations aux abstractions — l'émergence — et c'est précisément l'étage
> dont le développement de l'enfant fournit l'ordre de référence.**

Le rêve initial est intact et cohérent : des faits aux patterns, des patterns aux abstractions, des
abstractions au raisonnement, du raisonnement aux langages — pour les machines et pour les humains.
Il a été **partiellement réalisé deux fois sans être nommé** (généalogie des savoirs, corpus
développemental) et **remplacé une fois par son instrument** (le noyau, qui est l'étage de
validation et non la finalité).

Remettre l'axe au centre ne demande pas de recommencer : cela demande de **reprendre deux dossiers
laissés de côté**, de **nommer N2 comme la pièce à construire**, et de reconnaître que le langage
pour humains — gradué, motivé, situé — n'est pas un sous-produit du système : c'est sa **sortie
attendue**.
