# PHILOSOPHIE — Les trois axes du langage

**Version** : 1.0 — 13 septembre 2026
**Statut** : référence. Ce fichier énonce la finalité. Il ne contient **aucune instruction
d'exécution** — celles-ci sont dans `CONTEXTE-IA.md`.
**Usage** : à lire une fois, en entier. À relire quand une décision technique semble s'éloigner de
la raison d'être du projet.

---

## 1. Ce que sont les langages

Trois choses à la fois, et c'est leur unité qui fait le sujet.

**Les langages permettent de communiquer.** C'est leur fonction la plus visible.

**Les langages structurent la pensée et les savoirs.** C'est leur fonction la plus profonde : sans
langage, pas d'objet stable sur lequel raisonner. Un savoir qui n'est pas structuré n'est pas un
savoir, c'est une impression.

**Et les langages portent une histoire.** Ils ne sont pas des codes neutres : chaque langue d'usage
est attachée à une culture, à une généalogie, à des contextes.

De là trois axes, qui ne sont pas trois sujets séparés mais trois faces du même objet.

---

## 2. Axe 1 — Le savoir pur

### 2.1 La chaîne

```
faits et observations
   ↓ corrélation par les neurones
patterns concrets
   ↓ émergence
abstractions
   ↓ émergence
raisonnement
   ↓ émergence
langages de modélisation  ──→  logique et mathématiques
```

Les abstractions **émergent** ; elles ne sont pas posées. Le raisonnement **émerge** des
abstractions. Il n'est pas un moteur qu'on branche sur des symboles.

### 2.2 La place de la logique et des mathématiques

Elle est précise, et elle n'est pas celle d'un domaine parmi d'autres :

> **La logique et les mathématiques dotent la pensée de mécanismes de validation et d'exploration
> de faits contre-intuitifs.**

Deux fonctions, donc. **Valider** : distinguer ce qui tient de ce qui ne tient pas. Et **explorer le
contre-intuitif** : aller au-delà de l'intuition de premier degré — ce qu'aucune observation directe
ne donne (les géométries non euclidiennes, les nombres non standard, l'indécidabilité).

### 2.3 L'informatique

L'informatique a amené les langages mathématiques vers les langages informatiques. La majorité sont
**purement utilitaires** ; quelques-uns ont cherché à opérer dans une forme de **pureté**.

Le projet se situe de ce côté : chercher un langage dont la correction ne dépende pas des
circonstances de son exécution.

---

## 3. Axe 2 — Les langages comme histoire et comme être

### 3.1 L'historicité

Les langages humains sont chargés d'histoire et de contextes. La totalité des langues d'usage est
associée à des cultures propres.

### 3.2 La double généalogie

> Il y a autant une **généalogie des savoirs** qu'une généalogie humaine.

Les idées ont des filiations, comme les langues ont des familles. Une tradition philosophique se
transmet par enseignement, par traduction, par commentaire, par influence — et cette transmission
est **observable**, parce qu'elle est documentée.

### 3.3 Le langage comme manifestation d'un être

> Ultimement, le langage d'un individu est une **manifestation de son être, de sa culture et de ses
> ambitions**.

Conséquence décisive : deux locuteurs de la même langue **ne parlent pas la même langue**. Un
système qui traite le langage comme un code partagé manque cette dimension. Un énoncé n'est pas
seulement un contenu : c'est un contenu **situé dans une provenance**.

C'est pourquoi l'**attribution** — source, date, méthode, observateur — n'est pas une hygiène
documentaire. C'est une propriété du sens.

---

## 4. Axe 3 — L'apprentissage

### 4.1 Semi-supervisé

Les langues naturelles s'apprennent par des **individus en construction**, de façon
**semi-supervisée** : les bébés apprennent par eux-mêmes à parler **en interagissant avec leurs
proches**. Ni seuls sur des données brutes, ni par instruction explicite — la supervision est
**lâche, intermittente, non corrective**.

### 4.2 Motivé

L'apprentissage se fait dans un contexte de **besoins de base** et d'**évolution de l'individu en
société**. Ce qui déclenche l'acquisition n'est pas un objectif cognitif : c'est un besoin.

### 4.3 Ordonné

L'acquisition suit un **ordre**. Cet ordre est un fait empirique, documenté : les gestes précoces,
le triangle vocalique `[i, a, u]`, les consonnes bilabiales `[p, b, m]` entre 6 et 9 mois, puis les
distinctions conceptuelles.

**C'est le seul fondement de primitives dont la vérité de référence soit extérieure au projet.**

---

## 5. Ce que le projet vise

> **Refonder le savoir en un modèle aux fondations robustes des mathématiques, sur lesquelles on
> peut construire des représentations des savoirs plus souples, très riches en contextes profonds,
> afin d'avoir une vue de la réalité favorisant la découvrabilité de nouveaux faits.**
>
> **De ce modèle commun, faire émerger des langages supportant la pensée, autant pour les machines
> que pour les humains.**
>
> **Pour les humains, ce langage devra refléter les étapes naturelles des individus en construction.**

Quatre exigences, et il faut les tenir ensemble :

| # | Exigence | Où elle se joue |
|---|---|---|
| **E1** | fondations robustes des mathématiques | le noyau |
| **E2** | représentations souples, riches en contextes profonds | la couche descriptive |
| **E3** | vue de la réalité favorisant la **découvrabilité** | le pont entre les deux |
| **E4** | faire émerger des langages pour les machines **et** pour les humains | la sortie du système |

---

## 6. Les deux niveaux, et pourquoi ils ne se confondent pas

Le modèle a **deux étages**, liés par un **protocole** — non par une fusion.

**Le noyau** est un système formel. Il **infère**. Ses certitudes sont des énoncés clos et
démontrés. Son autosuffisance est **axiomatique** ; son incomplétude est **assumée** (Gödel).

**La couche descriptive** décrit la réalité observable : œuvres, auteurs, transmissions, langues,
corpus. Elle **décrit** ce que le noyau ne peut inférer, et fournit les **prémisses**, jamais les
conclusions.

**Le protocole** fait monter vers le noyau ce qui devient démontrable, et laisse dans la description
ce qui reste incertain.

Trois règles en découlent, et elles sont sans exception :

1. **Aucun fait n'entre dans une dérivation.**
2. **Aucune constante du monde n'entre dans le noyau** — ni nom propre, ni domaine, ni atome nommé.
3. **Un énoncé est soit prouvé, soit réfuté, soit inconnu.** L'inconnu n'est pas un échec : c'est
   une frontière épistémique.

> **Le critère de réussite n'est pas un score.** Il est : *un fait réel s'écrit dans les formes du
> noyau, et une question bien posée reçoit l'une des trois réponses.*

---

## 7. Ce que le projet refuse

Ces refus découlent des axes, non d'une préférence méthodologique.

**Le sens n'est pas une similarité.** Une proximité mesurée entre deux textes n'est pas une
signification. La sémantique est la **dérivation**, non l'approximation statistique.

**La pensée n'est pas une régression.** Un modèle qui prédit ne comprend pas. La chaîne de l'axe 1
va des observations aux langages par émergence — elle ne va pas des données à une prédiction.

**La découverte ne s'obtient pas par optimisation.** Optimiser un critère interne ne produit pas de
fait nouveau : cela produit ce que le critère récompense. La découvrabilité (E3) vient de la
**confrontation** d'abstractions candidates à des faits extérieurs qui peuvent les réfuter.

**L'universalité ne se décrète pas.** Elle se constate par **invariance** : une forme est
universelle si elle ne change pas quand le contenu change. Un jeu de primitives nommées d'après une
tradition est un **candidat**, non une fondation.

**Aucune tradition n'est constitutive.** Pāṇini, Leibniz, Peirce, Wierzbicka ont fourni des
**modèles de méthode** et des **hypothèses**. Aucun n'est le fondement. Le noyau ne doit rien à une
culture — c'est la condition pour qu'il puisse servir toutes les cultures.

---

## 8. La tension à assumer

Un point d'honnêteté, parce qu'il est la première question que posera un lecteur extérieur.

**Le projet porte le nom de Pāṇini, ses opérateurs sont des *dhātu*, et sa méthode générative —
passer du *koṣa* (la liste) au *sūtra* (la règle) — vient de l'*Aṣṭādhyāyī*.** En même temps, la
doctrine range Pāṇini hors du noyau, parmi les « exploitations ».

Les deux sont vrais, et il faut choisir ce qu'on en dit :

- **soit** Pāṇini est constitutif — et alors le noyau n'est pas culturellement neutre, et il faut
  l'assumer ;
- **soit** il est une exploitation parmi d'autres — et alors le nom du projet est un **hommage**,
  non une filiation, et il faut le dire ainsi.

**Ce qui n'est pas tenable est de garder les deux sans le dire.** La position recommandée est la
seconde : le nom est un hommage, la méthode est reçue, et aucun contenu traditionnel n'entre dans
la fondation.

---

## 9. En une page

**Les langages** permettent de communiquer, **structurent** la pensée et les savoirs, et **portent
une histoire**. Trois faces d'un même objet, donc trois axes.

**Axe 1 — le savoir pur.** Les abstractions émergent des patterns ; le raisonnement émerge des
abstractions ; les langages de modélisation émergent du raisonnement. La logique et les
mathématiques y ont une fonction : **valider**, et **explorer le contre-intuitif**. L'informatique
prolonge ces langages — la plupart utilitaires, quelques-uns visant la pureté.

**Axe 2 — l'histoire et l'être.** Les langues portent des cultures ; les savoirs ont des
généalogies comme les langues ont des familles ; et le langage d'un individu manifeste son être.
D'où : l'**attribution** est une propriété du sens.

**Axe 3 — l'apprentissage.** Semi-supervisé, par interaction avec des proches ; motivé par des
besoins de base ; et **ordonné** — l'ordre d'acquisition est un fait empirique, extérieur au projet.

**La visée.** Refonder le savoir sur des fondations mathématiques robustes, construire dessus des
représentations souples et riches en contextes, favoriser la découvrabilité de faits nouveaux, et
faire émerger de ce modèle commun des langages pour les machines **et** pour les humains — pour les
humains, un langage qui reflète les étapes naturelles des individus en construction.

**Le moyen.** Deux niveaux et un protocole : le noyau infère, la description décrit, et rien ne
traverse sans démonstration.

**Le refus.** Le sens n'est pas une similarité ; la pensée n'est pas une régression ; la découverte
ne s'obtient pas par optimisation ; l'universalité ne se décrète pas.
