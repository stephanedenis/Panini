# FONDATION — Représentation universelle et représentation encyclopédique

## Clarification de la distinction, et de ce qui la brouille dans le code

> **Pourquoi ce document.** La question posée est de revenir à la base : *la représentation du
> savoir universel vs encyclopédique*. Ce document répond en une seule coupe, et il est court
> exprès. Il remplace, pour cette question, les développements des documents précédents.
>
> **Ce qu'il apporte.** La distinction elle-même, la preuve que le code actuel la **brouille** dans
> un fichier précis, et la correction minimale qui en découle. Rien d'autre.

---

# 1. La distinction, en une phrase

> **L'universel est la grammaire. L'encyclopédique est le texte écrit dans cette grammaire.**

Ce ne sont pas deux sortes de savoir. C'est **un rapport de niveau** — comme entre les règles d'une
langue et les phrases qu'elle porte.

Trois conséquences, qui sont les trois propriétés à retenir :

| | Représentation **universelle** | Représentation **encyclopédique** |
|---|---|---|
| **Nature** | des **types** et des **constructions** : égalité, ordre, composition, relation, temps, attribution, degré, provenance | des **contenus** : une entrée, un fait, une source, une date |
| **Contient-elle des noms propres ?** | **non, jamais** — un nom propre est par définition ce qui n'est pas universel | **oui, toujours** — c'est ce qui la constitue |
| **Est-elle finie ?** | oui, et elle doit rester **petite** | non : une entrée de plus ne change rien |
| **Comment sait-on qu'elle est bonne ?** | par **invariance** : elle ne change pas quand le contenu change | par **attribution** : source, date, méthode, observateur |
| **Que se passe-t-il si elle est vide ?** | **elle est complète** — une grammaire sans texte est une grammaire | **elle ne vaut rien** — une encyclopédie vide n'est pas une encyclopédie |

**La dernière ligne est le test décisif, et c'est celui qu'il faut retenir :**

> **La représentation universelle doit pouvoir être écrite et vérifiée sans qu'aucune entrée
> n'existe. La représentation encyclopédique n'existe que par ses entrées.**

Si retirer toutes les entrées casse la représentation universelle, alors elle n'était pas
universelle : elle était **une encyclopédie déguisée**.

---

# 2. Pourquoi la confusion s'est installée — la preuve dans le code

La confusion n'est pas dans les intentions. Elle est dans un fichier, et il faut la montrer parce
que c'est là qu'elle se corrige.

## 2.1 Un champ, deux taxonomies

`nipada/schema/schema_node_v1.json` définit le **« NIPADA Universal Encyclopedic Node »** — un seul
objet qui prétend porter les deux niveaux. Son champ `type` déclare :

```
['atom', 'molecule', 'crossing', 'text', 'person', 'place',
 'event', 'language', 'concept', 'tradition', 'period', 'domain',
 'image', 'dataset', 'tool']
```

*(quinze valeurs, relevées dans `nipada/schema/schema_node_v1.json`, champ `properties.type.enum`)*

**Une seule énumération contient deux taxonomies qui n'ont rien à voir :**

| Valeurs | Ce qu'elles sont | Niveau |
|---|---|---|
| `atom`, `molecule`, `crossing` | des **types** du système formel — des constructions de la théorie | **universel** |
| `person`, `place`, `event`, `language`, `concept`, `tradition`, `period`, `domain`, `text`, `image`, `dataset`, `tool` | des **catégories de choses du monde** | **encyclopédique** |

**`atom` et `person` sont dans la même liste.** Or un atome n'est pas une chose du monde : c'est une
construction. Et une personne n'est pas un type : c'est un particulier. Le schéma traite
« ÊTRE » et « Aristote » comme deux instances d'une même catégorie `node`.

**Conséquence.** Toute contrainte qu'on voudra poser sur les nœuds devra valoir pour les deux — donc
ne vaudra correctement pour aucun. C'est exactement ce qu'on observe : le champ `status` admet
`canonical`, `draft`, `deprecated`, `hypothetical` **indifféremment** pour un atome et pour une
personne. Un atome « déprécié » et une entrée « hypothétique » n'ont pourtant pas le même sens :
l'un dit qu'on abandonne une construction, l'autre qu'on doute d'un fait.

## 2.2 Le champ qui fait la confusion : `semantic`

Le nœud a huit champs de premier niveau :

```
nipada_id · type · version · status · meta · semantic · relations · content
```

**`semantic` porte la signature V14 — un vecteur dans ℝ¹⁴ — pour tout nœud, quel que soit son type.**
C'est-à-dire : pour un atome, pour une molécule, pour une personne, pour un lieu, pour une
tradition, pour un texte.

C'est ici que la distinction est perdue. Un **type** universel ne peut pas porter de signature
vectorielle, parce qu'une signature est une **mesure**, et qu'une mesure dépend d'un corpus, donc
d'un contenu. En donnant à `ÊTRE` une signature V14, le schéma fait de son atome universel **une
chose mesurée parmi les choses mesurées**. L'universel devient un contenu.

**Et c'est cela, la circularité** — non pas une erreur de protocole, mais une conséquence du
schéma. Si les atomes portent des signatures mesurées, alors ils viennent du corpus ; et si le
corpus est ensuite décrit avec ces atomes, on retrouve dans les atomes ce qu'on y a mis. Le schéma
ne permet pas d'échapper à la tautologie : **il l'encode**.

## 2.3 Deux axiomes qui disent la contradiction

`nipada/encyclopedia/schema_v1.json` énonce trois axiomes. Deux d'entre eux rendent la confusion
visible.

**Le premier :**

> « L1_atomes : 14 primitives sémantiques — **axiomes immuables** »

Or le document de vision v3.0, daté du 9 septembre 2026, dit exactement le contraire. Sa « règle
d'or 8 » établissait l'immuabilité ; la v3.0 la range dans les concepts **abrogés** :

> « **« V14 immuable », règle d'or 8 de la v2.0** | **abrogée** : les primitives sont révisables par
> justification et ablation »

**Le schéma déclare immuables des primitives que la doctrine déclare révisables.** La
contradiction est frontale et n'est pas anodine : elle porte sur le statut épistémique du
fondement.

**Le second, plus révélateur :**

> « axiome_godel : Les 14 atomes **ne peuvent pas se définir eux-mêmes** (condition de cohérence). »

Le raisonnement est le suivant : les atomes ne se définissent pas par eux-mêmes, donc il faut les
poser comme axiomes. **C'est un usage détourné de Gödel.** L'incomplétude dit qu'un système
consistant capable d'arithmétique ne démontre pas toutes ses vérités ; elle ne dit pas qu'un jeu de
primitives doit être posé sans justification. Le vrai motif pour lequel les quatorze atomes ne sont
pas définis n'est pas logique : c'est qu'**ils ont été choisis, non dérivés** — par optimisation
combinatoire puis par convention d'encodage, comme l'ouvrage l'a établi.

**Ce que ces deux axiomes révèlent.** Le schéma a besoin de déclarer ses primitives immuables et
non définies **parce qu'elles ne sont ni dérivées ni fondées**. L'immuabilité et l'axiomatisation
ne sont pas des propriétés : ce sont des **verrous** posés sur un contenu.

---

# 3. La règle qui tranche

De tout ce qui précède découle une règle unique, simple à appliquer :

> **Un schéma n'est universel que s'il ne contient aucun nom propre et aucune constante du monde.
> Le jour où l'on y écrit « ÊTRE », il a cessé d'être universel.**

Et son corollaire, qui est un test de conformité applicable à tout fichier du dépôt :

| Test | Question à poser sur un fichier | Si la réponse est… |
|---|---|---|
| **Test 1 — Constantes** | contient-il un nom propre ou une constante de domaine ? | oui → il est **encyclopédique**, quelle que soit son étiquette |
| **Test 2 — Vide** | que reste-t-il si l'on retire tout le contenu ? | rien → ce n'était pas un schéma, c'était une donnée |
| **Test 3 — Mesure** | porte-t-il une mesure (score, vecteur, degré) ? | oui → il appartient à l'analyse, pas à la représentation |
| **Test 4 — Attribution** | ses énoncés portent-ils source, date, méthode ? | non → il prétend à l'universel sans l'être |

Appliqués à `schema_node_v1.json`, les quatre tests échouent : il contient des constantes
(`person`, `tradition`…), il porte des mesures (`semantic`), et ses énoncés ne portent pas
d'attribution. **C'est une encyclopédie présentée comme un schéma universel** — d'où la confusion
dont on ne sort pas.

---

# 4. Les deux représentations, séparées

## 4.1 Ce que doit contenir la représentation universelle

Uniquement ce qui est **nécessaire pour écrire n'importe quel fait**, et rien de plus. Une liste
minimale, et elle est courte :

| Ce que la fondation fournit | Pourquoi c'est universel |
|---|---|
| **Types et sorts** : une entité est d'une sorte, un prédicat a une arité | vrai de tout domaine, ne nomme aucun domaine |
| **Égalité** : réflexive, symétrique, transitive, substitutive | invariant, aucune constante |
| **Ordre** : partiel, et total quand il l'est | invariant |
| **Arithmétique** : entiers, récursion, décidabilité | invariant |
| **Composition** : partie/tout, séquence, assemblage | invariant |
| **Relations n-aires typées** | invariant |
| **Temps** : instants, intervalles, antériorité, durée | invariant — c'est la *forme* du temps, non une date |
| **Lieu** : la *forme* de la localisation, les relations spatiales | invariant — non un lieu nommé |
| **Modalité et degré** : trois états (Ł3) et un degré continu [0,1] | invariant — la *forme* de l'incertitude |
| **Attribution** : source, date, méthode, observateur | invariant — la *forme* du « selon qui » |
| **Provenance** : relations orientées, transitives | invariant |
| **Dérivation** : la règle qui fait passer d'énoncés à un énoncé | invariant |

**Ce qui est remarquable, et qui doit rassurer :** cette liste est **déjà largement construite**.
Le `formalkernel` — 27 modules, 1 047 tests verts, 27 certitudes, trois vérificateurs — porte
l'égalité, l'ordre, l'arithmétique, la composition, le temps, le degré et l'attribution. Il lui
manque surtout **les relations n-aires typées** et **la provenance** comme constructions de
premier ordre.

**Et une absence qu'il faut nommer :** il n'y a **aucun lieu** dans cette liste pour « ÊTRE »,
« DIFFÉRENCE » ou « RAPPORT ». Ce sont des constantes, non des formes. Si le projet veut les
garder, elles appartiennent à la couche descriptive — comme **hypothèses** sur ce que les textes
ont en commun, avec degré et provenance, et non comme fondation.

## 4.2 Ce que doit contenir la représentation encyclopédique

Une entrée. Et une entrée a une forme stable, en cinq éléments :

| Élément | Contenu | Pourquoi il est là |
|---|---|---|
| **Lemme** | l'identifiant de l'entrée | c'est ce qui existe |
| **Sortes** | ce que c'est (`auteur`, `œuvre`, `lieu`, `tradition`) | détermine les prédicats qu'on peut lui appliquer |
| **Attributs** | les faits, chacun avec **sa source** | l'attribution est la source de validité |
| **Relations** | liens typés vers d'autres entrées | c'est ce qui fait un réseau de savoir |
| **Version** | quand et par qui | un fait relaté est daté |

**Aucun de ces cinq éléments n'est une mesure.** Une entrée ne porte pas de signature, pas de
score, pas de degré d'appartenance à un atome. Elle porte des **faits attribués** et des
**relations typées**.

Le projet dispose déjà des pièces de cette forme, éparpillées et non unifiées : la séparation
`T_E` / `T_O` (énoncés vs entités, §105), les **8 slots** de référence E→O, les **8 ambiguïtés
référentielles documentées**, le champ `provenance`, les prédicats standard de
`encyclopedia/schema_v1.json`. **Rien de cela n'a été assemblé en un modèle d'entrée.**

## 4.3 Le pont entre les deux

Il tient en une règle, et c'est celle qui manquait :

> **Une entrée est une instanciation des formes de la fondation. La fondation ne dérive rien d'une
> entrée.**

Ce qui se vérifie dans les deux sens :

- **sens descendant :** écrire une entrée, c'est remplacer les **variables** du schéma universel par
  des **constantes** du monde. `prédicat élève_de(auteur, auteur)` devient `élève_de(Aristote,
  Platon)`. Aucune forme nouvelle n'est créée par l'écriture.
- **sens montant :** si pour écrire une entrée on a dû **inventer une forme**, c'est la fondation
  qui est incomplète — et l'invention est un **ajout à la fondation**, justifié par un échec, non
  par un besoin d'entrée.

**C'est là que se joue la pureté.** Tant que le sens montant est interdit, la fondation reste pure.
Dès qu'une entrée impose une forme sans que celle-ci soit justifiée comme universelle, la fondation
a absorbé du contenu — et la circularité recommence.

---

# 5. La correction minimale du code

Trois modifications, dans l'ordre de leur importance.

**Correction 1 — Retirer `semantic` du nœud.** C'est la correction décisive, et c'est celle qui
supprime la circularité à la racine. Une entrée encyclopédique **ne porte pas de signature**. La
signature, si on la calcule, vit dans un **fichier d'analyse séparé**, adressé par le même
`nipada_id`, et explicitement étiqueté **mesure**.

*Effet :* le schéma ne peut plus mêler les niveaux, parce qu'il n'a plus de champ pour le faire.

**Correction 2 — Séparer les taxonomies.** `atom`, `molecule`, `crossing` **sortent** du champ
`type`. Ce ne sont pas des sortes du monde : ce sont des constructions de la fondation. Ce qui
reste dans `type` doit être une liste de **sortes encyclopédiques** — `auteur`, `œuvre`, `texte`,
`lieu`, `événement`, `langue`, `tradition`, `période`, `domaine` — chacune **définie par les
prédicats qu'elle admet**.

*Effet :* un atome n'est plus une instance de nœud. La question « quel est le statut de ÊTRE ? » n'a
plus de réponse ambiguë : il n'est pas dans cette liste.

**Correction 3 — Retirer les axiomes qui tiennent lieu de fondement.** `axiome_godel` et
« axiomes immuables » doivent disparaître du schéma encyclopédique. Le premier est un usage
détourné de Gödel ; le second contredit la doctrine en vigueur. Ce qui doit les remplacer est une
phrase : **« les primitives candidates ne sont pas dans ce schéma ; elles sont des hypothèses de la
couche descriptive, avec degré et provenance. »**

*Effet :* le verrou tombe, et la question « pourquoi ces primitives ? » redevient une question
ouverte au lieu d'un axiome.

---

# 6. Les deux tests de cohérence, qu'on peut exécuter

Ce qui rend cette clarification utile est qu'elle se **teste**, et qu'aucun des deux tests ne
produit de score.

**Test de pureté :** retirer toutes les entrées encyclopédiques. La fondation doit rester complète,
vérifiable, et sa suite de tests doit passer. *Aujourd'hui : serait-ce le cas ?* Le noyau formel
oui — il ne dépend d'aucun corpus. Le schéma de nœud non — il est fait pour en porter.

**Test d'opérationnalité :** écrire **une entrée réelle** et vérifier qu'aucune forme n'a été
inventée pour l'écrire. Si une forme a été inventée, elle est un ajout à la fondation, à justifier
comme universelle. *Aujourd'hui : non exécuté.*

Et une entrée suffit pour commencer. La plus banale d'une encyclopédie :

> **Aristote** (384-322 av. J.-C.), philosophe grec, élève de Platon, fondateur du Lycée ;
> la *Métaphysique*, en 14 livres, lui est attribuée selon la tradition manuscrite.

Cette phrase demande à la fondation : des **sortes** (`auteur`, `œuvre`) ; des **prédicats typés**
d'arité variable ; des **intervalles temporels** et leur ordre ; une **relation de provenance
orientée** (`élève de`) ; un **prédicat d'attribution** portant sa source ; un **degré** de
qualification. Aucun de ces éléments n'est une mesure. **Si elle s'écrit sans rien inventer, la
distinction tient. Si elle exige d'inventer, la liste des inventions est la réponse à la question
« que manque-t-il aux fondations ? »**

---

# 7. En une page

**La distinction.** L'universel est la **grammaire** ; l'encyclopédique est le **texte** écrit dans
cette grammaire. Ce n'est pas deux savoirs, c'est un rapport de niveau.

**Le critère.** La représentation universelle doit être complète **sans aucune entrée**. Si retirer
le contenu la casse, ce n'était pas une représentation universelle.

**La découverte.** La confusion n'est pas dans les intentions : elle est **encodée** dans
`schema_node_v1.json`, qui met `atom` et `person` dans la même énumération, et donne à **tout** nœud
— atome compris — un champ `semantic` portant un vecteur mesuré. Un type universel qui porte une
signature mesurée est un contenu ; et si les atomes viennent du corpus, décrire le corpus avec eux
est une tautologie. **Le schéma ne permet pas d'y échapper : il l'encode.**

**Le symptôme.** Le même schéma déclare ses 14 primitives « **axiomes immuables** » — alors que la
doctrine du 9 septembre 2026 abroge précisément l'immuabilité — et invoque un « axiome de Gödel »
pour justifier qu'elles ne se définissent pas. Or l'incomplétude ne dit pas qu'un jeu de primitives
doit être posé : elle dit qu'un système consistant ne démontre pas toutes ses vérités. **Le vrai
motif est que ces primitives ont été choisies, non dérivées.** L'immuabilité et l'axiomatisation
sont des verrous posés sur un contenu.

**La règle.** *Un schéma n'est universel que s'il ne contient aucun nom propre et aucune constante
du monde. Le jour où l'on y écrit « ÊTRE », il a cessé d'être universel.*

**La correction.** Retirer `semantic` du nœud (la mesure vit ailleurs, étiquetée mesure) ; sortir
`atom`, `molecule`, `crossing` du champ `type` ; retirer les axiomes qui tiennent lieu de fondement.

**Ce qui reste à faire, et c'est peu.** La fondation universelle est **déjà là** : le noyau formel
porte l'égalité, l'ordre, l'arithmétique, la composition, le temps, le degré, l'attribution — 27
certitudes, 1 047 tests verts, trois vérificateurs. Il lui manque les **relations n-aires typées**
et la **provenance** comme constructions de premier ordre. Et il n'y a **aucun lieu** pour ÊTRE,
DIFFÉRENCE ou RAPPORT : si le projet veut les garder, ils sont des **hypothèses de la couche
descriptive**, avec degré et provenance — pas une fondation.

**Le premier geste.** Écrire une entrée réelle — Aristote, 384-322, élève de Platon — et compter
les formes qu'il faut inventer pour le faire. Ce nombre est la mesure exacte de ce qui manque aux
fondations. **Et c'est un compte, non un score.**
