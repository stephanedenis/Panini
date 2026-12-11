# PROGRAMME — Fondations pures, puis encyclopédie

## Décision de réordonnancement, et ce qu'elle implique

> **Statut.** Troisième document de travail hors ouvrage, après `SYNTHESE-OBJECTIFS-FINAUX.md`
> (les objectifs mis à plat) et `VISION-TROIS-AXES.md` (la finalité réinstallée). Celui-ci
> **prend acte de la décision de l'auteur** et en tire les conséquences techniques.
>
> **La décision, dans les mots de l'auteur :**
> « mettre de côté le volet visant à construire une langue parlée et gestuelle afin de se
> concentrer sur les fondations pures et, partant de ces fondations opérationnelles, appréhender
> le monde à travers l'encyclopédie. »
>
> **Rôle de ce document.** Ne pas discuter la décision — elle est prise — mais : (1) établir
> pourquoi la dérive vers le modèle prédictif s'est produite, avec la preuve technique ;
> (2) définir ce que « fondations pures **et** opérationnelles » doit vouloir dire, puisque les
> deux mots sont en tension ; (3) montrer en quoi l'ordre nouveau **supprime** une difficulté que
> l'ordre ancien ne pouvait pas résoudre ; (4) proposer une séquence avec des critères d'arrêt.

---

# 1. Pourquoi le modèle a dérivé — la cause est architecturale

## 1.1 Le récit de l'auteur, et son diagnostic

> « Je suis parti de théories d'atomes sémantiques existants, que j'ai tenté d'utiliser comme
> base, puis remettre en question pour aller vers un modèle plus empirique qui est devenu un
> hybride à plusieurs niveaux qui est toutefois resté teinté d'historique. Pendant un temps le
> modèle a dérivé à mon insu vers un modèle prédictif par paires alors que je visais un modèle
> très structurel basé sur toutes les couches de la linguistique. »

Trois choses sont dites, et il faut les séparer :

1. **L'origine est une théorie héritée** — des atomes sémantiques existants, pris comme base ;
2. **La remise en question a produit un hybride** — empirique par l'intention, composite par le
   résultat, **resté teinté d'historique** ;
3. **Une dérive a eu lieu à l'insu de l'auteur** — du structurel vers le prédictif par paires.

Le point 3 est celui qui appelle une explication, parce que « à mon insu » mérite mieux qu'un
constat de regret : si la dérive s'est faite à l'insu, c'est qu'**elle était mécaniquement
inévitable**. Or l'ouvrage et le code permettent de l'établir.

## 1.2 L'hybride, couche par couche

Ce qui rend le modèle actuel difficile à reprendre, c'est qu'il n'a pas **une** origine
historique : il en a **cinq**, empilées à des dates différentes, pour des raisons différentes,
sans jamais être refondues ensemble.

| Couche | Origine | Date | Raison d'entrée | Ce qu'elle porte d'historique |
|---|---|---|---|---|
| **4 Éléments-Mères** {2,3,5,7} | Spencer-Brown → Peirce → Grassmann | 22 avr. 2026 | fonder l'irréductibilité par l'algèbre extérieure et les catégories de Peirce | noms philosophiques (ÊTRE, DIFFÉRENCE, RAPPORT, ORIENTATION) |
| **+ SUJET(11), TEMPS(13)** | besoin de classification | 24 avr. 2026 | discriminer les actes de langage (5ᵉ et 6ᵉ atomes) | issus d'un besoin empirique de classer, non d'une théorie |
| **+ MODALITÉ(17)** | besoin de contexte | 25 avr. 2026 | porter la modalité et le contexte d'énonciation | extension par nécessité fonctionnelle |
| **+ 7 atomes mathématiques** (19→43) | corpus Penrose | 25 avr. 2026 | « digérer » un texte de physique mathématique | bloc ajouté d'un coup, jamais dérivé |
| **encodage leibnizien** | Leibniz (1679) | 22 avr. 2026 | unicité de factorisation, test d'appartenance en O(1) | **aujourd'hui suspecté de n'être pas utilisé par le code** |

**Ce que ce tableau montre.** Les quatorze atomes ne sont pas les quatorze éléments d'une
théorie : ce sont **quatre blocs d'origines hétérogènes** — un noyau philosophique, deux atomes
issus d'un problème de classification, un atome issu d'un problème de contexte, sept atomes issus
d'un test de robustesse sur un auteur. Rien n'a jamais été retiré, rien n'a jamais été refondu.

Et la couche historique **la plus profonde** est celle qui reste la moins vérifiée : le projet ne
sait pas si son code utilise réellement l'encodage leibnizien. L'action « vérifier que la
projection utilise réellement les produits de nombres premiers (encodage leibnizien réel, pas
narratif) » a été inscrite le 29 août 2026 et n'a pas été exécutée.

## 1.3 La preuve de la dérive : ce qui a été persisté

Si la dérive s'est faite à l'insu de l'auteur, il doit exister un endroit où le modèle
structurel a été **remplacé** par un modèle mesurable. Cet endroit existe, et il est
littéral — c'est le format de sérialisation du pipeline.

`sig/pipeline.py`, classe `SigningResult`, méthode `to_dict()` — ce qui est **conservé** :

```
local_id, lang, v14_signature (vecteur 14 dim), v14_top3,
pipeline_manifest, fragment_manifest,
n_tokens_total, n_tokens_syntax_kept, n_tokens_recognized,
coverage_ratio, lexicon_version, signing_pipeline_version
```

Ce qui **n'est pas conservé** : les arbres de dépendance. Ils sont produits — `spaCy` les calcule
à la couche 1 du pipeline — puis **jetés**. Ne survivent que trois comptes (`n_tokens_*`), un
**ratio de couverture**, et un vecteur.

**Voilà la dérive, en une phrase : l'architecture ne conservait que ce qui se compte.**
Il n'y a pas eu de choix méthodologique en faveur du prédictif ; il y a eu un **format de
persistance** qui ne pouvait accueillir que des nombres et des vecteurs.

## 1.4 Les quatre mécanismes qui ont rendu la dérive inévitable

Le format de sortie est le symptôme. Les causes sont quatre, et elles se renforcent.

**Mécanisme 1 — Le format de sortie ne peut contenir que du mesurable.** Un arbre de dépendance
est un objet relationnel ; il n'a pas de case dans `SigningResult`. Un ratio de couverture en a
une. **Tout travail structurel produit était donc perdu au moment de l'écriture.** Ce qui
n'existe pas ne peut pas s'accumuler ; ce qui ne s'accumule pas ne peut pas fonder un modèle.

**Mécanisme 2 — Les portes de validation sont toutes comptables.** Les cinq portes du document
v3.0, vérifiées une par une :

| Porte | Ce qu'elle demande | Nature |
|---|---|---|
| **G1** | suite de tests verte, certitudes démontrées | ✅ **structurelle** (une dérivation est structurelle) |
| **G2** | ablation ±1 primitive, « la génération ne s'effondre pas » | comptable (un score) |
| **G3** | corpus divers, signatures « structurellement distinctes » | comptable (distances, saturation) |
| **G4** | reconstruction par opérateurs, **sans copie** | comptable (un taux) — et sans seuil |
| **G5** | structure des fichiers | non ouverte |

**Aucune porte ne valide une structure.** Il n'existe donc aucun endroit où un arbre, une
dérivation compositionnelle ou une représentation relationnelle pourrait être déclaré correct. Un
objet qui n'est validé nulle part ne se développe pas.

**Mécanisme 3 — Le corpus de calibration était philosophique.** Pour mesurer des primitives
sémantiques sur Platon, Aristote, Nāgārjuna et le Dao De Jing, il faut bien une mesure ; il
n'existe pas de test de justesse structurelle sur un traité métaphysique. Le choix du corpus a
donc **imposé** la mesure. La dérive n'est pas venue du modèle : elle est venue de l'objet sur
lequel on l'appliquait.

**Mécanisme 4 — La planification par score.** Toutes les notes de passation et feuilles de route
expriment l'avancement en R², en couverture et en Δ. Un projet dont les tableaux de bord sont des
scores développe ce que ses tableaux de bord mesurent. Le sprint ISO de mai 2026 — 96 nœuds retirés
par optimisation gloutonne — est le point où ce mécanisme a produit son résultat le plus
contestable, et il a fallu une liste `NEVER_ISO` tenue à la main pour l'arrêter.

## 1.5 La preuve la plus nette : l'arbre est réduit à un booléen

Le format de sérialisation donne la conséquence ; le détail du code donne le geste. Et le geste rend le mécanisme indiscutable. La stratégie syntaxique « réelle » du pipeline
s'appelle `dep_filter_spacy_v3`, et sa description est explicite :

> « v3 — spaCy dependency parse filter (§561). **Keeps tokens whose dependency relation is in
> `_CONTENT_DEPS`.** Removes function words based on their **syntactic role**, not just POS tag. »
>
> `signing/syntax.py:156-165`

Autrement dit : le pipeline charge `en_core_web_sm`, **calcule l'arbre de dépendance complet** de la
phrase — sujet, objet, modificateurs, racine — puis, pour chaque jeton, ne retient que :

```python
keep = token.dep_ in _CONTENT_DEPS        # un booléen
result.append((token.text, keep, wn_pos))  # (forme, garder ?, catégorie WordNet)
```

**La relation syntaxique est consultée pour décider d'une conservation, puis jetée.** Ce qui
remonte de la couche syntaxique n'est ni un arbre, ni un ensemble de relations : c'est une **liste
de jetons étiquetés d'un oui/non**.

C'est le geste exact de la dérive, localisé à la ligne. L'information structurelle la plus riche du
pipeline — qui fait quoi à qui — est produite à chaque appel, évaluée une fois, et perdue. Un
modèle prédictif n'a pas été choisi : il a été **ce qui restait après ce tri**.

Et `TextFragment` confirme la même conclusion de l'autre bout : ce qui est conservé par fragment,
ce sont `fragment_id`, `source_uri`, `text_hash`, `char_count`, `n_tokens_raw`,
`raw_counts` (`dict[str, int]`) et `n_tokens_recognized`. Des identifiants, des comptes, des
hachages — aucune structure.

## 1.6 La conséquence

Les quatre mécanismes forment un système : la sortie ne retient que le mesurable → les portes ne
valident que le mesurable → le corpus impose la mesure → les tableaux de bord récompensent la
mesure. **Un modèle structurel n'avait aucun chemin de survie.**

C'est pourquoi « remettre le projet sur les rails » ne pouvait pas suffire : tant que le format de
sortie, les portes et les tableaux de bord restent ce qu'ils sont, toute tentative de travail
structurel est convertie en score puis perdue. **La correction doit porter sur l'architecture,
non sur la discipline.**

---

# 2. « Fondations pures » et « opérationnelles » : lever la tension

## 2.1 Les deux exigences, et leur opposition réelle

L'auteur demande des fondations **pures**, puis des fondations **opérationnelles**. Les deux mots
ne désignent pas la même chose, et il faut les distinguer — sans quoi l'un mangera l'autre, comme
cela s'est déjà produit.

**Pur** veut dire : rien d'empirique n'entre dans une dérivation. Une preuve est une preuve, quels
que soient les corpus. C'est la définition du document v3.0 — et c'est ce que le `formalkernel`
respecte, avec ses 27 certitudes, ses trois vérificateurs et ses 1 047 tests verts.

**Opérationnel** veut dire : chaque entité du monde a une représentation, et chaque question bien
posée reçoit une réponse — **prouvé, réfuté, ou inconnu**. Sans cette propriété, la fondation ne
sert à rien : elle prouve des théorèmes que personne n'a demandés.

**L'opposition** est la suivante. Une fondation pure est un système formel sur des objets qu'on
choisit ; ses théorèmes sont vrais de ces objets et de rien d'autre. Une fondation opérationnelle
doit porter sur **des objets qui existent dans le monde** — un texte, une œuvre, un auteur, une
transmission, une langue. Or le monde est contingent, historique, incomplet : exactement ce qu'une
déduction n'atteint pas.

**Et c'est là que le projet s'est trompé deux fois, en sens inverse.**

**Première erreur — l'encyclopédie comme fondement.** Faire dériver le noyau de ce que le corpus
contient : c'est la circularité (« on retrouve dans V14 ce qu'on a déjà encodé dans le graphe »),
et c'est ce qui a été rejeté le 9 septembre.

**Deuxième erreur — le noyau comme fondement de rien.** Le noyau actuel est pur et il tourne sur
lui-même : ses exemples sont `less(1,4)`, `eq(a,a)`, `porte_sur(atome)`. Il ne porte sur **aucun**
objet du monde. Il est pur sans être opérationnel.

## 2.2 La résolution : la fondation porte les **formes**, l'encyclopédie porte les **faits**

La sortie de l'opposition est dans le document greenfield lui-même, mais sous une forme qu'il faut
rendre explicite — et qui n'est pas celle qu'il énonce.

Le document dit : étage 0 = le noyau, déterminé par la **preuve** ; étage 1 = le monde, déterminé
par l'**attribution**. C'est une séparation **épistémique**. Ce qui manque est une séparation
**ontologique**, et elle tient en une ligne :

> **Le noyau fournit les FORMES dans lesquelles les faits s'écrivent. L'encyclopédie fournit les
> FAITS qui s'écrivent dans ces formes. Aucun fait n'entre dans une preuve ; aucune preuve ne
> dépend d'un fait.**

Concrètement, cela signifie que le noyau doit contenir — et seulement contenir — les **types de
structures** dont une description du monde a besoin :

| Ce que le noyau doit fournir (forme) | Ce que l'encyclopédie fournit (fait) |
|---|---|
| égalité, ordre, arithmétique | `Aristote est né en 384 av. J.-C.` |
| composition, parties, relations n-aires | `la Métaphysique est composée de 14 livres` |
| temps : instants, intervalles, antériorité | `Platon précède Aristote de 43 ans` |
| typage (sorte, prédicat, arité) | `Platon : auteur`, `la République : œuvre` |
| attribution (source, date, méthode, observateur) | `selon Diogène Laërce, livre V` |
| provenance et transmission (relations orientées) | `Aristote ← Platon (enseignement direct)` |
| degré et statut (Ł3 pour la réponse, [0,1] pour la qualification) | `le lien X→Y est attesté, degré 0,8` |
| langues : chaînes, morphèmes, relations syntaxiques | `chasser : racine + désinence` |

**Le test de pureté devient alors vérifiable** : si un fait du monde se retrouve nécessaire à
l'intérieur d'une dérivation, la fondation n'est pas pure. Si une forme nécessaire pour écrire un
fait manque, la fondation n'est pas opérationnelle. **Les deux défauts sont détectables
mécaniquement**, et c'est ce qui rend la démarche praticable.

## 2.3 Le critère d'arrêt : quand les fondations sont-elles assez riches ?

C'est la question que le projet n'a jamais posée, et sans elle le travail sur le noyau ne peut pas
s'arrêter. La réponse découle de ce qui précède :

> **Les fondations sont suffisantes lorsqu'un ensemble représentatif d'entrées encyclopédiques
> peut être intégralement écrit, et qu'une question bien posée sur ces entrées reçoit l'une des
> trois réponses.**

Ni plus, ni moins. Pas « quand la bibliothèque mathématique est complète » — elle ne le sera
jamais. Pas « quand tous les théorèmes utiles sont là » — on ne sait pas lesquels. Mais : **quand
on peut écrire une entrée et raisonner dessus**.

C'est un critère **falsifiable, borné et extérieur au noyau**. Et il a une propriété précieuse :
il se mesure en entrées écrites, non en scores.

---

# 3. Ce que le réordonnancement supprime : la circularité par construction

## 3.1 Le point le plus important de ce document

L'ordre ancien était : on mesure des signatures sur un corpus, on les corrèle à un graphe, on en
tire une loi. La circularité y était **structurelle** : le graphe et les signatures étaient
produits par le même chercheur à partir des mêmes présuppositions. L'ouvrage en recense six
formulations, du 26 avril au 9 septembre 2026, et **aucune n'a été traitée**. L'annotation
indépendante annoncée n'a jamais été faite.

**L'ordre nouveau n'a pas à traiter ce problème : il le rend impossible.**

Voici pourquoi, et c'est un argument d'architecture, non de discipline.

**Dans l'ordre ancien**, il y avait **deux grandeurs** — `d_lex` et `d_topo` — et une hypothèse de
proportionnalité. Deux grandeurs corrélées exigent un tiers pour arbitrer : sinon on ne sait pas si
la corrélation est dans le monde ou dans l'instrument. D'où le besoin d'un annotateur indépendant,
d'un hold-out, d'un corpus non calibré — autant de protections **extérieures** au dispositif, et
toutes absentes ou tardives.

**Dans l'ordre nouveau**, il n'y a **qu'une seule opération** : *écrire un fait dans les formes de
la fondation, et voir si une question se dérive*. Il n'y a pas deux grandeurs à comparer, donc pas
de corrélation, donc **rien à optimiser**. Un énoncé sur une entrée encyclopédique est soit
dérivable — soit réfuté — soit inconnu. Le verdict ne dépend d'aucun paramètre ajustable, d'aucune
sélection de corpus, d'aucun seuil fixé après coup.

**Le signe qu'on est retombé dans l'ancien régime** est d'ailleurs simple et détectable : dès
qu'une réponse commence par « le score s'améliore », on est revenu à la mesure. Le nouveau régime
n'a pas de score à améliorer ; il a des entrées à écrire et des questions à trancher.

## 3.2 Ce que cela ne protège pas

Il faut dire la limite, sinon l'argument serait trop beau.

L'ordre nouveau **supprime la circularité instrumentale**, mais il en crée une autre, de nature
différente : **la fondation ne peut décrire que ce qu'elle peut exprimer**. Si les formes du noyau
ne savent pas représenter la transmission, ou la composition d'une œuvre, ou l'attribution d'un
fait, alors ces aspects du monde **disparaîtront de l'encyclopédie** — non parce qu'ils sont faux,
mais parce qu'ils sont inexprimables. Et rien, à l'intérieur du dispositif, ne le signalera :
l'encyclopédie sera complète *par rapport à la fondation*, ce qui n'est pas la même chose
qu'être complète.

**C'est exactement pourquoi les données empiriques doivent rester disponibles comme contrainte
d'adéquation** — et c'est le rôle que doit garder le corpus développemental (§5.2). Non plus comme
critère (ce serait revenir à la mesure), mais comme **répertoire de formes qu'une fondation
adéquate doit pouvoir exprimer** : si un enfant de 8 mois distingue l'agent de l'action, une
fondation qui ne peut pas exprimer cette distinction est inadéquate — et ce n'est pas une
affaire de score, c'est une affaire d'expressivité.

---

# 4. « Un modèle très structurel basé sur toutes les couches de la linguistique »

## 4.1 Ce que le mot « structurel » doit vouloir dire

L'auteur vise un modèle structurel, non un modèle prédictif. Pour que l'objectif soit opératoire,
il faut définir « structurel » par une propriété testable, et non par une intention. La voici :

> **Est structurelle une sortie qui met en relation des unités identifiables, et dont la validité
> se vérifie par la forme de la relation — non par un score.**

Trois conséquences, qui sont trois tests :

| Test | Question | Exemple de sortie structurelle | Exemple de sortie métrique |
|---|---|---|---|
| **Test 1 — Relation** | la sortie lie-t-elle des unités nommables ? | `chasser → PATIENT: souris` | `couverture 0,43` |
| **Test 2 — Composition** | peut-on la composer avec une autre sortie ? | `[chat] AGENT de [chasser]`, composé avec `[chasser] PATIENT de [souris]` | deux ratios ne se composent pas |
| **Test 3 — Vérifiabilité par la forme** | peut-on dire si c'est correct sans mesurer ? | oui : l'agent est le sujet, la fonction est identifiable | non : il faut un corpus de référence |

**Une sortie qui échoue au test 3 n'est pas structurelle**, même si elle est produite par une
analyse syntaxique. C'est le cas de la couverture : `n_tokens_recognized / n_tokens_total` est
calculé **après** une analyse morphosyntaxique, mais ne conserve rien de sa structure.

## 4.2 Les couches, et ce que chacune doit produire

Chaque couche de la linguistique a une **sortie structurelle naturelle** et une **sortie métrique
tentante**. La dérive a consisté, couche par couche, à ne retenir que la seconde.

| Couche | Sortie structurelle (à retenir) | Sortie métrique (ce qui a été retenu) | État dans le corpus |
|---|---|---|---|
| **Phonétique / phonologie** | contraintes combinatoires : triangle vocalique `[i,a,u]`, ordre d'acquisition des consonnes `[p,b,m]` (6-9 mois) | taux de couverture par langue | **présent, dormant** (`DONNEES_PHONETIQUE_DEVELOPPEMENTALE.md`) |
| **Morphologie** | décomposition `racine + préfixes + suffixes` par jeton | listes de mots-clés, `coverage_ratio` | pipeline réel, sortie jetée |
| **Syntaxe** | arbre de dépendances par phrase | `n_tokens_syntax_kept` | **arbre calculé par spaCy puis jeté** |
| **Sémantique lexicale** | relations lexicales entre sens : hyperonymie, synonymie, fonctions lexicales (Mel'čuk) | `v14_signature` (vecteur) | relations absentes de la sortie |
| **Sémantique compositionnelle** | composition des sens selon la structure : qui fait quoi à qui | distance cosinus entre signatures | **totalement absent** |
| **Pragmatique / discours** | acte de langage, référence, cohérence — comme **annotations**, non comme scores | `intentional_ratio` (un taux) | le ratio a survécu, l'annotation non |

**Deux observations qui décident du travail à venir.**

**Première.** La couche décisive est la **quatrième ligne** — la sémantique compositionnelle. C'est
elle qui distingue « le chat mange la souris » de « la souris mange le chat ». Le projet l'a
identifiée très tôt : le §79 posait déjà que la restitution identique était impossible depuis un
vecteur, parce que l'information syntaxique est effacée. Mais il n'a jamais construit la
représentation qui l'aurait conservée — et le `SigningResult` montre pourquoi : **il n'y avait pas
de case pour elle**.

**Deuxième.** Les couches 1 à 3 ne sont pas à construire : elles **tournent déjà** (spaCy calcule
les arbres, le pipeline décompose les morphèmes, la phonétique développementale est documentée).
Ce qui manque n'est pas l'analyse, c'est **le dépôt**. Il faut un endroit où ces sorties
s'accumulent au lieu d'être jetées — et c'est une modification d'architecture, pas de recherche.

## 4.3 Le geste technique minimal

Si une seule chose devait être changée dans le code pour rendre le travail structurel possible,
c'est celle-ci — et elle porte précisément sur le point identifié au §1.3 bis :

> **Faire de l'arbre un objet persisté, et pas un objet intermédiaire.**

Concrètement, cela signifie que le manifeste de fragment — aujourd'hui un objet de vérification de
reproductibilité — devienne un **dépôt de structures** : pour chaque fragment, la décomposition
morphologique, l'arbre de dépendance, les rôles identifiés, et les relations lexicales des sens
retenus. Ces structures sont ensuite ce que l'encyclopédie stocke, et ce sur quoi le noyau
raisonne.

Ce changement a une conséquence immédiate et désagréable : **il augmente massivement le volume**
(d'un ratio et d'un vecteur par texte à un arbre par phrase). C'est le prix du structurel, et
c'est probablement la raison pour laquelle il n'a pas été payé.

---

# 5. La mise de côté du volet « langue parlée et gestuelle »

## 5.1 Ce que la décision emporte

La décision de mettre de côté la construction d'une langue parlée et gestuelle est claire, et elle
a une conséquence qu'il faut nommer précisément, parce qu'elle est **double**.

**Ce qui est mis de côté :**
- la construction d'un **langage pour humains** — la sortie E4 de la vision ;
- le développement du dispositif bilabial `[i,a,u] × [p,b,m]` ;
- le programme *baby sign* comme objet de conception.

**Ce qui ne doit pas être mis de côté, pour une raison précise :**
- les **données développementales** — 1 200 enfants, 15 cultures, 18 primitives, ordre
  d'acquisition, 21 langues enfantines, sources CHILDES/WALS/UD ;
- **la raison en est l'argument du §3.2** : sans contrainte d'adéquation extérieure, une fondation
  ne peut décrire que ce qu'elle sait exprimer, et rien ne le signalera. Le corpus développemental
  est le seul **répertoire de formes attestées** dont le projet dispose — et il est
  empiriquement fondé.

**La distinction, en une ligne :** on met de côté la **construction** d'une langue ; on garde le
**répertoire des distinctions qu'une langue humaine opère**. Le premier est un projet, le second
est un banc de mesure d'expressivité.

## 5.2 Le rôle exact du corpus développemental dans le nouveau programme

Non plus « construire un langage pour les bébés », mais :

> **Tester l'expressivité des fondations sur un ensemble de distinctions dont l'universalité est
> établie empiriquement.**

Pratiquement : prendre les 14 primitives de rôles de `inventory_v0_1.json` (AGENT, ACTION, PATIENT,
PLACE, TIME, REL, POSSESSION, NEGATION, QUANT, MODALITY, ASPECT, COREF, INTERROGATIVE, STATE) et les
20 énoncés annotés de `gold_encodings_child.json`. Pour chacun, écrire l'énoncé dans les formes de
la fondation. **Là où l'écriture échoue, c'est la fondation qui est incomplète** — et on sait
exactement quoi ajouter.

C'est un test **structurel, borné et extérieur au noyau** : 14 distinctions, 20 énoncés, un verdict
par énoncé. Et il porte sur l'objet le plus simple possible — « le chat chasse la souris » — avant
d'affronter « l'Être est, et le non-Être n'est pas ».

**Ce test a une valeur supplémentaire, imprévue.** Il répond à une question que le projet a laissée
ouverte (§1.4 de `VISION-TROIS-AXES.md`) : le projet possède **deux objets distincts** — un
vocabulaire de *notions* (ÊTRE, DIFFÉRENCE, RAPPORT : les atomes V14) et une grammaire de *rôles*
(AGENT, ACTION, PATIENT). Un enfant qui dit `AGENT:chat` — énonce-t-il une notion, ou une fonction ?
La réponse décide si les deux jeux doivent être unifiés ou tenus séparés. Et cette question est
**tranchable par l'écriture** : si les énoncés enfantins s'écrivent sans les atomes V14, alors ces
atomes ne sont pas nécessaires à la description de base ; s'ils s'y écrivent mieux, ils ont une
fonction.

---

# 6. Séquence de travail

## 6.1 Le choix de la séquence : pourquoi commencer par écrire une entrée

L'ordre nouveau est : fondations d'abord, encyclopédie ensuite. Il y a deux façons de le suivre, et
elles n'ont pas la même valeur.

**Séquence A — finir le noyau, puis écrire l'encyclopédie.** On complète l'ordre total de ℝ,
l'η de ⊤, la certification de l'extraction, la performance, puis on passe à l'encyclopédie. C'est
l'ordre logique. **Son défaut est décisif : on ne sait pas quand s'arrêter.** Le noyau actuel est
un assistant de preuve en construction, et un assistant de preuve peut être approfondi
indéfiniment. Rien ne dira « assez » — on ne saura pas quelles formes manquent avant d'essayer
d'écrire.

**Séquence B — écrire une entrée encyclopédique maintenant, et laisser l'échec cadencer le
noyau.** On choisit une entrée réelle et modeste, on tente de l'écrire dans les formes du noyau, on
note précisément où l'écriture échoue, et **cette liste d'échecs devient le programme de travail
du noyau**. On recommence avec la deuxième entrée. On s'arrête quand une entrée du même genre
s'écrit sans modification du noyau.

**L'ouvrage recommande la séquence B**, pour trois raisons :

1. **elle donne le critère d'arrêt** que la séquence A ne peut pas fournir (§2.3) ;
2. **elle empêche la dérive de recommencer** : à aucun moment il n'y a de score à améliorer ;
3. **elle produit au moins un résultat** même si le noyau n'est jamais « fini » — une entrée
   écrite, un échec documenté, une liste de formes manquantes.

## 6.2 La première entrée : quel choix

Le choix de la première entrée est important, et le critère est : **petite, réelle, riche en
formes, et sans mystère philosophique.**

| Candidat | Formes mises à l'épreuve | Verdict |
|---|---|---|
| Un théorème de géométrie d'Euclide | ordre, composition, preuve, référence | trop mathématique — le noyau sait déjà faire |
| **Un fragment biographique d'auteur** | attribution, datation, intervalle, provenance, typage, degré | **recommandé** : c'est l'entrée la plus fréquente de toute encyclopédie, et elle mobilise **six** formes distinctes |
| Un énoncé enfantin | rôle, agent, action, patient, temps | recommandé **en second** — plus court, mais moins riche |
| Une notice de transmission | provenance, canal, degré, attribution | recommandé **en troisième** |
| Une définition lexicale | sens, relations, composition | plus tard — suppose la sémantique compositionnelle |

**Concrètement, l'entrée à écrire en premier** pourrait être : *« Aristote (384-322 av. J.-C.),
philosophe grec, élève de Platon, fondateur du Lycée ; la Métaphysique, en 14 livres, lui est
attribuée selon la tradition manuscrite. »*

C'est une phrase banale. Elle exige du noyau : un type `auteur` et un type `œuvre` ; des
prédicats d'arité variable avec sorts ; des **intervalles temporels** et l'ordre sur eux ; une
relation de **provenance orientée** (`élève de`) ; un prédicat d'**attribution** avec source ; un
**degré** de qualification ; et la capacité de **répondre à des questions** (« qui est l'élève de
qui ? », « à quelle époque ? », « selon quelle source ? »).

**Si cette phrase s'écrit et si ces questions se posent, les fondations sont opérationnelles sur
le cas le plus courant d'une encyclopédie.** Si elle ne s'écrit pas, on saura exactement quelles
formes ajouter — et cette liste sera courte, précise et justifiée.

## 6.3 Le contrôle de périmètre

Trois règles pour que le chantier ne se dilue pas.

**Règle 1 — Aucun volet hors périmètre ne reçoit de travail.** Sont explicitement mis en attente :
la langue parlée et gestuelle (décision de l'auteur) ; l'API, le SDK, l'interface, la visualisation
(phases 9, 11, 12 de la roadmap v3) ; l'ingestion massive et le graphe à un million de nœuds
(phase 13) ; toute automatisation de la découverte par optimisation (NAC).

**Règle 2 — Aucune question formulée en score n'est recevable.** Sont hors critères, à ce stade :
R², couverture, WER, taux de compréhension, distance cosinus, saturation. La question recevable est :
*« telle entrée s'écrit-elle, et telle question se dérive-t-elle ? »* — avec trois réponses
possibles.

**Règle 3 — Toute forme ajoutée au noyau doit être justifiée par un échec d'écriture.** Pas de
forme « au cas où ». Le noyau croît par nécessité constatée, et chaque addition est tracée par
l'entrée qui l'a exigée. C'est la transposition exacte de la discipline qui a réussi ailleurs dans
le projet : les défauts de sonorité du vérificateur ont été trouvés **par la validation croisée**,
non par relecture.

## 6.4 La séquence, en cinq étapes

| # | Étape | Critère d'achèvement | Durée indicative |
|---|---|---|---|
| **1** | **Vérifier l'encodage leibnizien** — le code utilise-t-il réellement les produits de premiers ? | réponse binaire, documentée | **heures** |
| **2** | **Écrire l'entrée biographique** dans les formes du noyau, et lister les échecs | l'entrée s'écrit, ou la liste d'échecs est close | quelques jours |
| **3** | **Étendre le noyau des seules formes manquantes**, une par échec | chaque addition tracée par son échec | selon la liste |
| **4** | **Persister les structures** : morphologie, arbre, rôles — faire du manifeste un dépôt | une entrée encyclopédique construite **depuis** les structures | semaines |
| **5** | **Tester l'expressivité** sur les 20 énoncés enfantins | verdict par énoncé ; échecs = formes manquantes | jours |

**L'étape 1 mérite d'être première** parce qu'elle coûte des heures et qu'elle porte sur la couche
historique la plus profonde du modèle. Si l'encodage leibnizien n'est pas utilisé par le code,
alors la justification formelle qui a lancé toute la construction d'avril 2026 est un récit — et
cela change la nature de ce qu'il faut refonder.

---

# 7. Ce que ce réordonnancement ne fait pas

Par honnêteté, trois choses qu'il ne résout pas.

**Il ne réhabilite pas les résultats mesurés.** La dépendance de H₀ à l'instrument (0,898 contre
0,089 sur les mêmes paires) reste établie. Le réordonnancement rend la question sans objet, il ne
la répare pas.

**Il ne tranche pas le nombre d'atomes.** Il crée la condition pour que la question devienne
tranchable — en faisant dépendre les primitives de ce qui s'écrit, et non d'une optimisation. Mais
il ne la tranche pas. Et il faudra assumer que V14 soit réduit, étendu ou remplacé au vu des
échecs d'écriture.

**Il ne rend pas le projet petit.** L'encyclopédie visée reste colossale : 15 881 nœuds aujourd'hui,
un million en cible. La différence est que le travail cesse d'être **répétitif** — chaque entrée
supplémentaire ne demandera plus de réoptimiser des poids, mais d'écrire des faits dans des formes
stables. C'est la différence entre un chantier et une course.

---

# 8. En une page

**Le diagnostic.** La dérive vers le modèle prédictif par paires n'a pas été un choix
méthodologique : elle a été **produite par l'architecture**. Le format de sortie du pipeline ne
persiste que des comptes, des ratios et un vecteur — les arbres sont calculés puis jetés ; les
cinq portes de validation sont toutes comptables ; le corpus de calibration était philosophique,
donc non testable structurellement ; les tableaux de bord sont des scores. **Un modèle structurel
n'avait aucun chemin de survie.** Corriger la discipline ne suffit pas : il faut changer
l'architecture.

**L'hybride a cinq origines.** Les quatorze atomes sont quatre blocs hétérogènes empilés entre le
22 et le 25 avril 2026 — un noyau philosophique, deux atomes de classification, un atome de
contexte, sept atomes de test de robustesse. Rien n'a jamais été refondu. La couche historique la
plus profonde — l'encodage leibnizien — reste non vérifiée.

**Ce que « fondations pures et opérationnelles » veut dire.** Le noyau fournit les **formes** dans
lesquelles les faits s'écrivent ; l'encyclopédie fournit les **faits**. Aucun fait n'entre dans une
preuve. Les deux défauts sont détectables mécaniquement : un fait nécessaire à une dérivation →
fondation impure ; une forme manquante pour écrire un fait → fondation inopérante.

**Le critère d'arrêt.** Les fondations sont suffisantes quand un ensemble représentatif d'entrées
encyclopédiques s'écrit intégralement et qu'une question bien posée reçoit l'une des trois
réponses. Ni plus, ni moins.

**Ce que le réordonnancement supprime.** La circularité. Dans l'ordre ancien, deux grandeurs
corrélées exigeaient un arbitre extérieur — jamais fourni. Dans l'ordre nouveau, il n'y a qu'une
opération : écrire un fait, dériver une réponse. **Il n'y a plus rien à optimiser**, donc plus de
tautologie possible. Le signe qu'on est retombé dans l'ancien régime est simple : dès qu'une
réponse commence par « le score s'améliore ».

**La limite.** Une fondation ne peut décrire que ce qu'elle sait exprimer — et rien, à l'intérieur,
ne le signalera. D'où le maintien du corpus développemental comme **contrainte d'adéquation** :
non plus critère, mais répertoire de distinctions attestées. On met de côté la construction d'une
langue ; on garde le répertoire des distinctions qu'une langue humaine opère.

**La séquence.** Vérifier l'encodage leibnizien (heures) → écrire **une entrée biographique réelle**
et lister les échecs (jours) → n'ajouter au noyau que les formes dont un échec a prouvé l'absence →
persister les structures au lieu de les jeter → tester l'expressivité sur 20 énoncés enfantins.

**La première phrase à écrire n'est pas un théorème.** C'est : *« Aristote (384-322 av. J.-C.),
philosophe grec, élève de Platon, fondateur du Lycée ; la Métaphysique, en 14 livres, lui est
attribuée selon la tradition manuscrite. »* — six formes distinctes, l'entrée la plus banale d'une
encyclopédie, et le test le plus dur pour une fondation qui n'a encore jamais parlé du monde.
