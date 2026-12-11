# Contexte IA — Panini / NIPADA

**Version** : 1.0 — amorce de contexte, réécrite à partir de zéro
**Date** : 13 septembre 2026
**Statut** : **normatif**. Ce fichier remplace, pour toute décision de fond, les documents
antérieurs. Ceux-ci restent consultables comme archive (voir §9).
**Usage** : lecture **minimale** (`AGENTS.md` §1.1, 30 lignes) pour une tâche d'exécution ; lecture
**intégrale** pour toute décision de fond (§0.1). Un agent qui n'a lu ni l'un ni l'autre ne doit pas
écrire de code, de mesure ni de document.

---

## 0. Comment lire ce fichier

C'est un fichier **normatif**, non descriptif. Il ne raconte pas ce que le projet est advenu ; il
dit **ce qui est décidé, ce qui est interdit, et comment trancher**. Il est volontairement court :
tout ce qui n'y est pas n'est pas une règle.

Quatre couches d'information coexistent dans le dépôt, et **il ne faut pas les confondre** :

| Couche | Nature | Autorité |
|---|---|---|
| **Ce fichier** | décisions et interdits | **normatif — fait foi** |
| `PHILOSOPHIE.md` | les trois axes du langage, la finalité | référence — à lire une fois |
| `ECOSYSTEME.md` | carte des projets, statuts, flux | **descriptif — ne prescrit pas** |
| `docs/ouvrage/` | histoire et registre critique du projet | **archive — explique, ne prescrit pas** |

### 0.1 Amendement du 2026-12-11 — lecture minimale

**Décision de l'auteur.** Deux modes de lecture coexistent :

| Mode | Quand | Ce qu'il faut lire |
|---|---|---|
| **exécution** | tâche bornée : corriger, tester, documenter | `AGENTS.md` en entier — son §1.1 est le résumé exécutif — puis le document routé |
| **fond** | décision qui engage le modèle, le critère ou les interdits | ce fichier **intégralement**, puis `PHILOSOPHIE.md` |

**Raison.** Le fichier était lu intégralement pour toute tâche, y compris documentaire. Le coût
d'entrée poussait à lire à la place des documents périmés — l'architecture de 2025, 927 lignes —
qui le contredisaient. La lecture minimale ne réduit pas les interdits : elle les rend applicables
sans exiger la lecture de l'archive.

**Ce qui ne change pas.** §4 (interdits), §5 (piège) et §7 (règle de travail) restent opposables en
mode exécution ; ils sont repris dans `AGENTS.md` §1.1 et §4. En cas de doute entre les deux modes,
c'est le mode **fond** qui s'applique.

---

## 1. La finalité, en dix lignes

Le projet vise **un langage formel capable d'exprimer, de déduire et de transmettre tout savoir**,
dont la sémantique soit la **dérivation** et non une approximation statistique.

Ce langage repose sur une chaîne **ascendante**, à ne jamais inverser :

```
observations → patterns → abstractions → raisonnement → langages de modélisation
```

La logique et les mathématiques y occupent une place précise : **doter la pensée de mécanismes de
validation et d'exploration de faits contre-intuitifs**.

Deux niveaux en découlent, et **un seul rapport les lie** :

> **Le noyau fournit les FORMES. L'encyclopédie fournit les FAITS.**
> Aucun fait n'entre dans une dérivation ; aucune forme ne dépend d'un fait.

**Le critère de réussite n'est pas un score.** Il est : *un fait réel s'écrit dans les formes du
noyau, et une question bien posée reçoit l'une des trois réponses — prouvé, réfuté, inconnu.*

---

## 2. Le modèle, en deux niveaux

### 2.1 Niveau universel — le noyau

Un **système formel** : langage de termes, unification, inférence avec retour arrière, réponse
tri-état, fondations mathématiques. Il **infère**, il ne décrit jamais.

Contenu autorisé — **et rien d'autre** :

| Forme | Rôle |
|---|---|
| types, sorts, arités | dire de quelle sorte est une entité, quelle arité a un prédicat |
| égalité | réflexive, symétrique, transitive, substitutive |
| ordre | partiel, et total quand il l'est |
| arithmétique | entiers, récursion, décidabilité |
| composition | partie/tout, séquence, assemblage |
| relations **n-aires typées** | lier des entités de sortes déclarées |
| temps | instants, intervalles, antériorité, durée |
| lieu | relations spatiales — la *forme*, non un lieu nommé |
| modalité et degré | trois états (Ł3) et un degré continu [0,1] |
| **attribution** | source, date, méthode, observateur |
| **provenance** | relations orientées, transitives |
| dérivation | la règle qui fait passer d'énoncés à un énoncé |

**La règle de pureté, à appliquer sans exception :**

> **Un schéma n'est universel que s'il ne contient aucun nom propre et aucune constante du monde.**
> Le jour où l'on y écrit « ÊTRE », il a cessé d'être universel.

### 2.2 Niveau encyclopédique — NIPADA, couche descriptive

Décrit la **réalité observable** : œuvres, auteurs, lieux, événements, langues, traditions, corpus,
transmissions. Elle **décrit** ce que le noyau ne peut inférer, et **fournit les prémisses**, jamais
les conclusions.

Une entrée a une **forme stable, en cinq éléments** :

| Élément | Contenu |
|---|---|
| **lemme** | l'identifiant de l'entrée |
| **sortes** | ce que c'est (`auteur`, `œuvre`, `lieu`, `tradition`…) — détermine les prédicats admissibles |
| **attributs** | les faits, **chacun avec sa source** |
| **relations** | liens typés vers d'autres entrées |
| **version** | quand, par qui |

**Une entrée NE PORTE PAS de signature sémantique, de score, ni de degré d'appartenance à un
atome.** Si une telle mesure est calculée, elle vit dans un **fichier d'analyse séparé**, adressé par
le même identifiant et explicitement étiqueté **mesure**.

### 2.3 Le pont entre les deux

Une seule règle, dans les deux sens :

- **descendant** — écrire une entrée, c'est remplacer les **variables** du noyau par des
  **constantes** du monde. `élève_de(auteur, auteur)` devient `élève_de(Aristote, Platon)`.
  **Aucune forme nouvelle n'est créée par l'écriture.**
- **montant** — si écrire une entrée exige d'**inventer une forme**, c'est le noyau qui est
  incomplet. L'invention est alors un **ajout au noyau**, à justifier comme universelle.

**Tant que le sens montant est contrôlé, le noyau reste pur. Dès qu'une entrée impose une forme non
justifiée, le noyau a absorbé du contenu.**

---

## 3. L'état réel — ce qui existe, ce qui manque

### 3.1 Ce qui est acquis et solide

| Élément | État | Emplacement |
|---|---|---|
| **Noyau de vérification CIC-lite** | ✅ livré — spécification comme source de vérité | `src/nipada/formalkernel/cic.py` |
| **Validation croisée par 3 vérificateurs** | ✅ accord 45/45 sur corpus d'or | `formalkernel/cic.py`, `formalkernel/cic_named.py`, `scripts/cic_checker.cpp` |
| **Certitudes démontrées** | ✅ **27 certitudes / 13 domaines**, avec provenance | `formalkernel/certitudes.py`, `core.py` |
| **Suite de tests** | ✅ **1 047 tests verts, 14 ignorés** (vérifié le 13/09/2026) | `PYTHONPATH=src pytest tests/` |
| **Arithmétique, ℤ, ℚ, ℝ** | ✅ Peano, anneau, corps ℚ complet, ℝ par coupures de Dedekind | `theoremes.py`, `entiers.py`, `rationnels.py`, `reels.py` |
| **Registre d'hypothèses et protocole** | ✅ conjectures, degrés, promotion, réfutation, traces | `hypotheses.py`, `logic_core.py` |
| **Surface logique** | ✅ unification, SLD, tri-état, grammaire bidirectionnelle FR/EN | `logic_core.py`, `exploit_grammar.py` |

### 3.2 Ce qui manque au noyau

| Manque | Conséquence | Priorité |
|---|---|---|
| **relations n-aires typées** | impossible d'écrire un fait reliant trois entités ou plus | **haute** |
| **provenance comme construction de premier ordre** | l'attribution n'est pas exprimable dans le noyau | **haute** |
| **persistance des structures** | les arbres sont calculés puis jetés (voir §3.3) | **haute** |
| ordre total de ℝ (trichotomie) | négatif constructif documenté — coupures non localisées | moyenne |
| η du type unité | bloque le récurseur complet de ℕ via W-types | moyenne |
| certification de l'extraction | extraction validée, non certifiée | moyenne |
| performance de normalisation | distributivité de ℚ à l'échelle de la minute | basse |

### 3.3 Le défaut d'architecture à corriger en premier

**Les structures produites par l'analyse ne sont pas conservées.** Le pipeline calcule l'arbre de
dépendance complet de chaque phrase via spaCy, puis le **réduit à un booléen de conservation** :

```python
keep = token.dep_ in _CONTENT_DEPS        # la relation sert une fois, puis est jetée
result.append((token.text, keep, wn_pos))
```

Ce qui est persisté par fragment : identifiants, hachages, comptes, `coverage_ratio`. **Aucune
structure.** Conséquence : le travail structurel ne s'accumule pas, et le projet converge vers ce
qui se compte.

> **Règle** : toute sortie d'analyse dont la structure est jetée est un travail perdu. **Faire de
> l'arbre un objet persisté, non un objet intermédiaire.**

---

## 4. Les interdits

Ces interdits ne sont pas des préférences méthodologiques. **Chacun correspond à un échec documenté
du projet**, et les réintroduire reproduirait l'échec.

### 4.1 Interdits de critère

**I1 — Aucun score n'est un critère.** Sont **hors critères**, en tant que tels : R², corrélations,
couverture, WER, taux de compréhension, distance cosinus, saturation, taille de corpus, nombre de
nœuds, « beauté de la théorie ».

*Raison documentée :* la loi principale du projet (R² = 0,909139) vaut **0,898** avec les signatures
archivées et **0,089** avec le pipeline actuel, **sur les mêmes 234 paires**. Une grandeur qui varie
d'un facteur dix selon l'instrument est une propriété de l'instrument.

**I2 — Aucune question formulée en score n'est recevable.** La question recevable est :
*« tel fait s'écrit-il dans les formes ? »*, *« telle question se dérive-t-elle ? »*. Réponses
admises : **prouvé / réfuté / inconnu**.

**I3 — Pas de statistique comme fondement.** Les corrélations sont des **instruments**, jamais des
preuves. Un instrument peut explorer ; il ne valide pas.

**I4 — Aucun critère sans seuil.** Un critère sans seuil permet de constater un progrès et interdit
de prononcer un échec. C'est un vœu, pas un critère.

### 4.2 Interdits de méthode

**I5 — Pas d'optimisation d'un critère interne.** Aucune modification du corpus, du graphe ou des
primitives ne se justifie par « le score s'améliore ». *Raison documentée :* le sprint de mai 2026 a
retiré 96 nœuds par optimisation gloutonne, et il a fallu une liste tenue **à la main** pour empêcher
l'algorithme de supprimer Zadeh, Kleene, Łukasiewicz, Zhuangzi, Nāgārjuna, Platon et Aristote.

**I6 — Pas de sélection de corpus a posteriori.** Le projet avait écrit l'interdit lui-même
(« pas de cherry-picking », « ne pas subdiviser les œuvres »), puis l'a enfreint. Un corpus se
définit avant, et ne se réduit pas pour améliorer un résultat.

**I7 — Pas de mesure sur un dispositif que le même auteur construit des deux côtés.** C'est la
circularité, reconnue six fois et jamais traitée. Dans le modèle à deux niveaux, elle est
**structurellement impossible** : il n'y a pas deux grandeurs à corréler, donc rien à optimiser.

**I8 — Un critère ne se juge pas après la mesure.** Tout seuil, toute tolérance, tout protocole se
fixe **avant**.

### 4.3 Interdits de contenu

**I9 — Aucune constante du monde dans le noyau.** Ni nom propre, ni domaine, ni atome nommé.

**I10 — Aucun fait dans une preuve.** Un fait entre dans l'encyclopédie avec sa source ; il n'entre
jamais dans une dérivation.

**I11 — Aucune extension du noyau sans échec constaté.** Pas de forme « au cas où ». Le noyau croît
par nécessité démontrée : **chaque addition est tracée par l'entrée dont l'écriture a échoué.**

**I12 — Pas de revendication d'universalité sans test d'invariance.** Un jeu de primitives est
candidat, non fondation. Aucune primitivité n'est acquise par décret.

---

## 5. Le piège à reconnaître immédiatement

Le mode d'échec du projet est **unique et reconnaissable**. Un agent qui le voit revenir doit
s'arrêter et le signaler.

> **Six symptômes. Trois suffisent à conclure à une rechute.**
>
> 1. Une réponse commence par « le score s'améliore ».
> 2. Une modification du corpus, du graphe ou des primitives est justifiée par son effet sur une mesure.
> 3. Une structure est calculée puis résumée en un compte ou un ratio.
> 4. Une primitivité est posée comme axiome, immuable, ou non définissable.
> 5. Un résultat est validé par corrélation, et non par dérivation.
> 6. Un critère est énoncé sans seuil, ou un seuil est fixé après la mesure.

**Le raisonnement complet du piège**, tel qu'il s'est produit : *le format de sortie ne retient que
le mesurable → les portes de validation ne valident que le mesurable → le corpus n'offre pas de test
structurel → les tableaux de bord récompensent la mesure → tout travail structurel est converti en
score puis perdu.* Il faut couper la chaîne au premier maillon.

---

## 6. Les noms, et ce qu'ils ne sont pas

Vocabulaire **figé**. Employer ces termes dans ces sens, et pas d'autres.

| Terme | Sens |
|---|---|
| **noyau** | le système formel. Il infère, il ne décrit jamais. |
| **couche descriptive / NIPADA** | la description de la réalité observable. Elle décrit, elle ne prouve pas. |
| **certitude** | un énoncé **clos et démontré**, intégré au noyau avec sa provenance |
| **hypothèse** | un énoncé non démontré, avec degré et statut |
| **dérivation** | l'unité de sens et de réponse du noyau |
| **mesure** | un nombre produit par un instrument — jamais une preuve |
| **instrument** | ce qui produit des mesures — explore, ne valide pas |
| **candidat** | ce qui n'est ni fondation ni acquis — révisable par justification ou ablation |
| **instanciation** | un artefact d'implémentation révisable |

### Ce que les atomes V14 ne sont pas

Les 14 atomes (ÊTRE, DIFFÉRENCE, RAPPORT…) sont **des candidats de la couche descriptive**, au même
titre que toute hypothèse. Ils ne sont **pas** :

- une fondation ; **un axiome** ; **immuables** ;
- dans le noyau ;
- **surtout pas universels** : ils sont nommés d'après une tradition philosophique particulière.

Ils ne doivent **pas** figurer dans un schéma universel. Leur statut est : *hypothèse sur ce que les
textes ont en commun, avec degré, provenance, et statut `open`.*

---

## 7. La règle de travail

### 7.1 La question recevable

Toute tâche se formule en une de ces trois formes, et **pas autrement** :

| Forme | Exemple | Réponse |
|---|---|---|
| **écriture** | « écrire l'entrée *Aristote* dans les formes du noyau » | l'entrée s'écrit / une forme manque |
| **dérivation** | « dériver la réponse à : de qui Aristote est-il l'élève ? » | prouvé / réfuté / inconnu |
| **invariance** | « cette forme reste-t-elle valable si le contenu change ? » | oui / non |

### 7.2 Le geste premier

**Écrire une entrée réelle, et compter les formes qu'il faut inventer pour y parvenir.**

> **Aristote** (384-322 av. J.-C.), philosophe grec, élève de Platon, fondateur du Lycée ;
> la *Métaphysique*, en 14 livres, lui est attribuée selon la tradition manuscrite.

Cette phrase exige : deux **sortes** (`auteur`, `œuvre`) ; des **prédicats typés** d'arité variable ;
des **intervalles temporels** et leur ordre ; une **relation de provenance orientée** (`élève de`) ;
un **prédicat d'attribution** portant sa source ; un **degré** de qualification.

**Le nombre de formes manquantes est la réponse à la question « que manque-t-il au noyau ? ».**
C'est un **compte**, pas un score.

### 7.3 Le critère d'arrêt

> **Le noyau est suffisant lorsqu'un ensemble représentatif d'entrées s'écrit intégralement, et
> qu'une question bien posée sur ces entrées reçoit l'une des trois réponses.**

Ni plus — on n'attend pas une bibliothèque mathématique complète. Ni moins — une entrée ne suffit pas.

### 7.4 Discipline de document

- **Toute affirmation est vérifiable** dans le code ou dans un artefact. Sinon, elle est marquée
  comme hypothèse.
- **Tout artefact produit est persisté** — jamais un résultat en mémoire seulement.
- **Tout ajout au noyau est tracé** par l'échec d'écriture qui l'a exigé.
- **Une forme retirée est documentée** avec sa raison (§9).
- **Ne pas dupliquer** : les copies pointent vers la source unique.

---

## 8. Hors périmètre — mis en attente explicitement

Ces volets **ne reçoivent aucun travail** tant que les fondations pures ne sont pas opérationnelles
et qu'une première série d'entrées n'est pas écrite.

| Volet | Statut | Raison |
|---|---|---|
| **langue parlée et gestuelle** | **en attente** (décision de l'auteur) | mettre de côté la construction d'une langue ; les données développementales restent disponibles comme contrainte d'expressivité, non comme critère |
| API, SDK, interface, visualisation | en attente | industrialiser un système dont le critère de sortie n'est pas évaluable |
| ingestion massive, graphe à 1 M de nœuds | en attente | l'échelle n'est pas le problème |
| automatisation de la découverte par optimisation | **écarté** | contredit I5 et I7 |
| toute mesure de type H₀, corrélation, prédiction par paires | **écarté** | contredit I1 à I4 |

---

## 9. L'archive — ce qui existe et ne fait plus autorité

Les documents suivants **existent, sont utiles, et ne prescrivent plus rien**. Ils servent à
comprendre pourquoi des voies ont été abandonnées — et à ne pas les rouvrir.

> **Archivé le 2026-12-11.** `docs/ouvrage/` (sauf `FONDATION-UNIVERSEL-VS-ENCYCLOPEDIQUE.md`) et
> `docs/archive/` sont retirés du working tree. Les retrouver au tag `archive-2026-12-11` — voir
> `ARCHIVE.md`. Les chemins ci-dessous restent valides **dans le tag**.

| Document | Ce qu'il est | Statut |
|---|---|---|
| `docs/ouvrage/` (63 fichiers archivés) | histoire du projet et registre critique des 472 théories convoquées | **archive** |
| `docs/ouvrage/SYNTHESE-OBJECTIFS-FINAUX.md` | les objectifs finaux mis à plat, leurs incompatibilités | **archive** |
| `docs/ouvrage/VISION-TROIS-AXES.md` | les trois axes du langage et la finalité | référence (voir `PHILOSOPHIE.md`) |
| `docs/ouvrage/PROGRAMME-FONDATIONS-PUIS-ENCYCLOPEDIE.md` | pourquoi la dérive s'est produite | **archive** |
| `docs/ouvrage/FONDATION-UNIVERSEL-VS-ENCYCLOPEDIQUE.md` | la distinction des deux niveaux | **référence** — complément de §2 |
| `research/philosophy-theory/*` | doctrine v2.0, v3.0, greenfield | **archive** — sauf mention contraire |
| `research/nipada/NAC_ROADMAP_v1.0.md` | autonomie par optimisation | **écarté** (I5) |
| `research/nipada/ONTOWAVE_DESIGN_v1.0.md` | interface de visualisation | **en attente** (§8) |
| journaux de bord (172 fichiers) | 266 375 lignes, histoire datée | **archive** — pour dater et vérifier, pas pour orienter |

**Trois prescriptions de l'archive sont explicitement levées** et ne doivent plus être appliquées :

1. « **V14 — fondation immuable** » — **levée**. Les primitives sont des candidats.
2. « **NIPADA est NP-complet** » (V14 + dhātus + Ł3 encode SAT) — **levée**. Une propriété de
   complexité n'est pas un objectif.
3. « **le noyau est prêt pour la production** » — **levée**. Le WER = 0 % était un contrôle de
   compilation, non une validation.

---

## 10. Le premier livrable attendu

Trois étapes, dans cet ordre. **Aucune ne produit de score.**

| # | Tâche | Critère d'achèvement | Durée |
|---|---|---|---|
| **1** | **Vérifier l'encodage leibnizien** : le code de projection utilise-t-il réellement les produits de nombres premiers ? | réponse binaire, écrite, avec le chemin de code cité | heures |
| **2** | **Écrire l'entrée *Aristote*** dans les formes du noyau, et **lister les échecs** | l'entrée s'écrit, **ou** la liste des formes manquantes est close et justifiée | jours |
| **3** | **Ajouter au noyau les seules formes manquantes**, une par échec | chaque addition tracée par son échec (§7.4) | selon la liste |

Puis, en deuxième vague : **persister les structures** (§3.3) et **tester l'expressivité** sur les
20 énoncés enfantins annotés (`docs/panini/data/dhatu/gold_encodings_child.json`, 14 rôles de référence).

---

## 11. Ce qu'un agent doit faire avant d'agir

1. **Lire `AGENTS.md` en entier** (routage + résumé exécutif §1.1) ; lire **ce fichier en entier**
   pour toute décision de fond (§0.1).
2. **Lire `PHILOSOPHIE.md`** (les trois axes, une fois).
3. **Consulter `docs/ouvrage/FONDATION-UNIVERSEL-VS-ENCYCLOPEDIQUE.md`** pour la distinction des
   niveaux et ses tests de conformité.
4. **Vérifier dans le code** toute affirmation qu'on s'apprête à réutiliser.
5. **Formuler la tâche** en « écriture », « dérivation » ou « invariance » — sinon, la reformuler.
6. **Si un des six symptômes de §5 apparaît**, s'arrêter et le signaler plutôt que de poursuivre.

---

*Fichier normatif. Toute modification de ce fichier est une décision de fond et doit être
justifiée par écrit, avec la date et la raison.*
