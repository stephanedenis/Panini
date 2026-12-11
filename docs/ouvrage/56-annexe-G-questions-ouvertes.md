# Annexe G — Questions ouvertes et programme de réfutation

Cette annexe recense, en une forme utilisable, **ce qui reste ouvert** à la date de clôture de
l'ouvrage. Elle est organisée en trois parties : les questions que le projet pose lui-même, celles
que l'ouvrage ajoute, et le programme d'expériences qui trancherait.

Chaque question porte : son **énoncé**, son **statut**, le **test** qui la déciderait, son **coût
estimé**, et sa **portée** (ce qui dépend de la réponse).

---

## G.1 Les questions que le projet pose lui-même

### G.1.1 Les primitives sont-elles stables ? (porte G2)

**Énoncé.** Retirer un atome de V14 (14 variantes) dégrade-t-il les résultats, ou l'atome retiré
est-il inutile (Δ ≈ 0) ?

**Statut.** **BLOQUÉ** — non testé, faute de textes bruts (3 rounds consécutifs).

**Test.** Re-signer le corpus §334 sous chacune des 14 variantes d'ablation, puis mesurer l'effet
sur le R² de H₀ et sur le taux d'identité du DTP.

**Coût.** Ré-acquisition des 5 textes manquants (formats DjVu/OCR, un refus 403) puis
14 re-signatures. **Faible à modéré.**

**Portée.** Décisive. C'est la seule expérience capable de valider ou d'invalider un an de travail
sur les atomes. Le document de vision la classe en porte G2.

**Blocage identifiable.** Le projet a déclaré trois fois le blocage sans traiter la cause — cinq
fichiers. Le rapport coût/valeur est le plus favorable de tout le programme.

### G.1.2 La restitution générative est-elle fidèle ? (porte G4)

**Énoncé.** Le décodeur reconstruit-il des textes **sans copie de jetons**, avec une fidélité
mesurable ?

**Statut.** **PARTIEL, NON ÉVALUABLE** — le décodeur fonctionne (cosinus V14 0,67 à 0,80,
déterminisme 100 %, sans magasin de tokens), mais **aucun seuil de fidélité n'a été défini**.

**Test.** (a) définir le seuil ; (b) faire juger en aveugle par des lecteurs des paires
(texte source, texte généré) et mesurer s'ils distinguent.

**Coût.** Le test (b) est un protocole d'évaluation humaine : quelques jours de travail.

**Portée.** Décisive. C'est le critère de sortie actuel du projet.

**Remarque.** Un critère de sortie sans seuil n'est pas un critère. C'est la lacune la plus
immédiatement corrigible du programme.

### G.1.3 L'encodage leibnizien est-il réellement utilisé ?

**Énoncé.** La projection de signatures utilise-t-elle effectivement les produits de nombres
premiers, ou l'encodage est-il narratif ?

**Statut.** **NON VÉRIFIÉ** — l'action « vérifier que la projection utilise réellement les produits
de nombres premiers (encodage leibnizien réel, pas narratif) » a été inscrite le 29 août 2026 et
**jamais exécutée**.

**Test.** Inspection du chemin de code de la projection, avec traçage d'un concept jusqu'à son
entier.

**Coût.** Une heure.

**Portée.** Limitée en théorie, considérable en crédibilité : l'encodage leibnizien est la
justification formelle qui a lancé toute la construction d'avril 2026.

### G.1.4 La complétude de ℝ exige-t-elle un existentiel imprédicatif ?

**Statut.** ✅ **Résolu** — le projet a établi que la complétude de Dedekind n'est pas dérivable
prédicativement, et a étendu son noyau d'un `∃` imprédicatif (décision documentée, Coq procède de
même).

**Reste ouvert.** L'**ordre total** (trichotomie) : la définition actuelle des coupures est
« faible » (sans localisation), donc l'inclusion n'est pas linéaire. Deux issues : ajouter un
5ᵉ champ aux coupures (refonte de `type_reel`) ou admettre le tiers exclu.

**Portée.** Nécessaire pour clore J3.

### G.1.5 La performance du noyau est-elle structurellement bornée ?

**Statut.** **NON RÉSOLU.** Le profilage établit que le goulot est le **coût de substitution**
(décalage de de Bruijn des arguments larges), non l'algorithme de tri — contrairement à ce que la
feuille de route supposait. Une expérience de fusion linéaire a été **revertée** faute de preuve
de sonorité.

**Test.** Représentation à coefficients (réduit ~128 monômes à ~50), ce qui exigerait de re-prouver
huit lemmes de sonorité.

**Portée.** Nécessaire pour la distributivité de ℚ et tout ce qui suit.

### G.1.6 Les trois régimes de flou doivent-ils être unifiés ?

**Statut.** **RECOMMANDÉ, NON FAIT** — la logique floue de Zadeh (pragmatique), la logique trinaire
Ł3 (moteur) et les poids du graphe forment trois systèmes distincts, que la doctrine déclare
« un seul système de qualification » sans l'implémenter.

**Portée.** Cohérence doctrinale.

### G.1.7 La métrique doit-elle changer ?

**Statut.** ✅ **Résolu pour §334** : Hellinger/Fisher-Rao rejeté (0,8776 contre 0,9091), L2
conservée. **Reste ouvert pour la signature moderne**, où Hellinger fait mieux (0,226 contre 0,124)
— ce qui suggère que la signature historique n'était peut-être pas une distribution de probabilité
au sens requis.

### G.1.8 Les candidats d'atomes V15-τ et V16

**Statut.** V15-τ : **P1 partiel** (TRANSMISSION non redondant, corrélation −0,156, mais sur
55 textes EN et non les 114 prescrits par le protocole) ; P2/P3 non exécutables ; A3 (V16)
**bloqué** ; A4 (combiné) bloqué.
**Seul ajout d'atome réellement mesuré dans tout le corpus :** V17 MENTAL_STATE → **échec**
(R² de 0,562 à 0,350).

### G.1.9 La « loi de puissance » est-elle une loi ?

**Statut.** ✅ **Tranché négativement.** La relation mesurée est **affine** en `d^α` (pente 0,042,
intercept 0,074) et l'intercept domine sur la gamme observée. L'exposant estimé par régression
affine vaut **0,82**, non 0,67 — parce que maximiser une corrélation sur `d^α` n'est pas estimer
un exposant de loi de puissance.

### G.1.10 Le mécanisme KPZ est-il le bon ?

**Statut.** **INDÉTERMINÉ.** Le discriminateur décisif — la loi de Tracy-Widom sur l'**énergie** —
donne une asymétrie de +0,387 (prédiction +0,29) mais avec des bins hétérogènes et n < 30. Le test
T2 était **mal posé** dans la spécification initiale (il portait sur les résidus de `d_lex` au lieu
de l'énergie).

**Test.** Tracy-Widom sur l'énergie avec bins n ≥ 30, et multi-scaling avec un **seuil de variation
fixé** — seuil absent aujourd'hui, ce qui rend le test non concluant par construction.

### G.1.11 La lecture par faisceaux a-t-elle un contenu ?

**Statut.** **NON TESTABLE sur le corpus actuel** — le test T7 (ratio des résidus
inter/intra-composantes > 1,5) est inexécutable : **zéro paire inter-composante à distance finie**
sur §334.

---

## G.2 Les questions que l'ouvrage ajoute

### G.2.1 Le graphe de transmission est-il annotable par un tiers ?

**Énoncé.** Un philologue indépendant, annotant cent arêtes du graphe sans connaître les résultats
du projet, retrouve-t-il les mêmes liens et les mêmes types de canal ?

**Statut.** **JAMAIS TESTÉ.** Le graphe est mono-annoté ; l'annotation indépendante a été annoncée
le 14 juillet 2026 et jamais réalisée. Le seul accord inter-annotateurs mesuré dans tout le corpus
porte sur une tâche différente (annotation d'actes de langage : κ = 0,340, « *fair* »).

**Test.** Faire annoter 100 arêtes par 3 philologues, mesurer le κ de Cohen, comparer aux types
attribués par le projet.

**Coût.** Faible — quelques jours.

**Portée.** **Décisive.** Si l'accord est faible, aucune des corrélations du projet ne mesure ce
que le projet croit qu'elles mesurent. C'est l'objection de circularité (problème n° 3 de la
critique interne), et c'est la seule manière de la lever.

### G.2.2 La signature historique était-elle un artefact méthodologique ?

**Énoncé.** Puisque la loi vaut 0,898 avec la signature archivée et 0,089 avec la signature
actuelle, laquelle des deux mesure quelque chose de réel ?

**Statut.** **NON TRANCHÉ.** Le projet conclut que la loi « est une propriété de l'outillage
v2xx-v3xx ». Il ne se demande pas si **cet** outillage contenait un défaut qui produisait
mécaniquement la corrélation — par exemple un lexique construit en partie à partir du graphe.

**Test.** Audit de la construction du lexique V14 des versions v2xx-v3xx : ses entrées ont-elles
été dérivées des textes du corpus, et selon quelles présuppositions ?

**Coût.** Historique — les scripts ont été supprimés (commit `52000bd7`) ; il faudrait retrouver
les versions anciennes dans l'historique Git.

**Portée.** Élevée. C'est la question qui décide si H₀ était une découverte ou une tautologie
d'implémentation.

### G.2.3 Les 42 % de textes retirés forment-ils un ensemble cohérent ?

**Énoncé.** Les nœuds retirés par le sprint ISO ont-ils une propriété commune — ce qui indiquerait
un mode d'échec identifiable — ou sont-ils un ensemble hétérogène, ce qui indiquerait une
sélection arbitraire ?

**Statut.** **NON ÉTUDIÉ.**

**Test.** Caractériser les 84 textes retirés (tradition, époque, langue, longueur, qualité de la
source) et comparer à la distribution des 114 retenus.

**Coût.** Faible — les fichiers de graphe contiennent les nœuds.

**Portée.** Élevée. Un ensemble cohérent de retirés indiquerait un défaut identifié (par exemple
des textes mal étiquetés) ; un ensemble hétérogène indiquerait un ajustement.

### G.2.4 Pourquoi 0,8231 puis 0,909 ?

**Énoncé.** Le projet a atteint 0,8231 le 5 mai (invalidé le lendemain comme artefact), puis 0,909
le 23 mai. Y a-t-il une continuité de méthode, ou le second résultat est-il obtenu par une
procédure différente ?

**Statut.** **NON ÉTUDIÉ.** Le journal ne fait jamais le lien entre les deux.

**Portée.** Moyenne — mais utile pour comprendre si le sprint final est un raffinement ou une
nouvelle construction.

### G.2.5 Les cinq textes §334 manquants sont-ils importants ?

**Énoncé.** Les textes non ré-acquis (`aristote_de_anima`, `an7_64`, `atharvaveda`,
`brahma_sutra`, `plato_republic_fr`) sont-ils des textes de corpus ou des références ?

**Statut.** **NON ÉTUDIÉ** — mais l'ouvrage relève qu'`aristote_de_anima` et `brahma_sutra`
figurent tous deux dans la liste `NEVER_ISO`, c'est-à-dire parmi les nœuds dont le retrait
dégraderait fortement le R².

**Portée.** Élevée pour la porte G2 : si les textes manquants sont ceux qui portent la structure,
leur absence biaise l'ablation qui n'a pas encore été faite.

### G.2.6 Le décodeur génératif canonise-t-il ?

**Énoncé.** Plusieurs tests montrent un décodeur qui produit peu de sorties distinctes : 10 sorties
uniques sur 40, 12 sur 25, 10 sur 18. La « fidélité générative » mesurée par un cosinus de 0,7 à
0,8 ne pourrait-elle pas être un effet de canonisation — le décodeur produisant toujours les mêmes
structures ?

**Statut.** **IDENTIFIÉ PAR LE PROJET** (« le décodeur canonise »), **non traité**.

**Test.** Mesurer la diversité des sorties pour des entrées sémantiquement distinctes ; comparer le
cosinus à un jugement humain.

**Portée.** Élevée — c'est la question qui décide de la valeur du seul critère de sortie actuel.

### G.2.7 Le corpus correctement étiqueté ?

**Énoncé.** Trois textes entiers du corpus étaient faux : `darwin_origin_fr` pointait vers Oscar
Wilde, `darwin_origin_de` vers Marco Polo, `manifest_kommunistisch_de` vers la *Poétique*
d'Aristote — tous en anglais. Combien d'autres ?

**Statut.** **AUCUN AUDIT SYSTÉMATIQUE DÉCLARÉ.**

**Test.** Vérification automatique de la langue détectée contre le code de langue déclaré, sur
les 198 textes.

**Coût.** Faible.

**Portée.** Élevée. Des textes mal étiquetés faussent les distances, donc la loi.

---

## G.3 Ce qui réfuterait le programme

L'annexe se termine par les énoncés que l'ouvrage identifie comme **réfutables**, avec la
précision de ce qui les réfuterait. C'est la partie la plus utile pour un évaluateur.

| # | Énoncé du projet | Ce qui le réfuterait | Statut |
|---|---|---|---|
| 1 | Un petit jeu de primitives suffit à représenter le sens de tout texte | ablation montrant qu'un atome est inutile (Δ ≈ 0), ou qu'un 15ᵉ est nécessaire | **non testé** |
| 2 | Les signatures reflètent la transmission documentée | annotation indépendante du graphe, ou graphe construit par citations réelles | **non testé** |
| 3 | `d_lex ∝ d_topo^α` est une loi de puissance | test de formes fonctionnelles rivales | **réfuté** — la relation est affine |
| 4 | α = 2/3 vient de la classe KPZ | Tracy-Widom sur l'énergie avec bins n ≥ 30 ; multi-scaling avec seuil | **indéterminé** — test mal posé puis non concluant |
| 5 | La métrique correcte est celle de Čencov | comparer Hellinger et L2 sur les 655 paires | **réfuté pour §334** (0,8776 < 0,9091) |
| 6 | Le noyau formel est sonore | un terme de preuve accepté falsifiant un théorème | **non testé par un adversaire** ; 7 défauts trouvés en 2 jours |
| 7 | La génération est fidèle sans copie | décodage de textes non vus, jugé en aveugle par des lecteurs | **non testé** |
| 8 | Le langage exprime tout savoir | un domaine que les opérateurs ne peuvent pas exprimer | **non testé hors philosophie** |
| 9 | Les langages conteneurs sont des langues | profilage grammatical ne distinguant pas les générateurs | **partiellement testé**, résultats mitigés |
| 10 | La restitution identique est atteignable | démonstration d'information perdue irrécupérable | **réfuté comme objectif** (arbitraire du signe, 30 juin 2026) |

**Bilan : deux énoncés réfutés, un parti­ellement réfuté, sept non testés.** C'est le constat le
plus important que cette annexe puisse porter : **le programme n'est pas réfuté ; il est
largement non testé.**

---

## G.4 Programme de réfutation ordonné par rapport coût / valeur

À l'usage d'un évaluateur ou d'un successeur, voici les sept expériences qui établiraient le plus
de choses pour le moins de travail.

| # | Expérience | Coût | Ce qu'elle trancherait |
|---|---|---|---|
| 1 | **Vérifier l'usage réel de l'encodage leibnizien** dans le code de projection | 1 heure | la crédibilité de la justification fondatrice |
| 2 | **Audit du manifeste de corpus** : langue détectée vs langue déclarée, sur 198 textes | 1 jour | la fiabilité de toutes les distances mesurées |
| 3 | **Caractériser les 84 textes retirés** du corpus §334 | 1 jour | si le sprint ISO a corrigé un défaut ou ajusté un score |
| 4 | **Annotation indépendante de 100 arêtes du graphe** par 3 philologues, avec κ de Cohen | 3-5 jours | l'objection de circularité |
| 5 | **Ré-acquérir les 5 textes manquants**, puis faire l'**ablation des 14 atomes** (porte G2) | 1-2 semaines | la stabilité des primitives — le cœur du projet |
| 6 | **Définir le seuil de fidélité générative**, puis test à l'aveugle par des lecteurs (porte G4) | 1-2 semaines | la validité du critère de sortie actuel |
| 7 | **Audit de la construction du lexique V14 des versions v2xx-v3xx** depuis l'historique Git | 1-2 semaines | si H₀ était une découverte ou une tautologie d'implémentation |

**Si un successeur ne doit faire qu'une chose**, c'est l'expérience n° 5 — l'ablation. Elle est la
seule dont le résultat, quel qu'il soit, change le statut du programme : soit V14 est stable et le
projet a une fondation, soit un atome est inutile et il n'en a pas.
