# Préface — pourquoi une histoire des théories

## 1. Le problème posé à cet ouvrage

Un projet de recherche d'un an produit deux choses très différentes : des **résultats** et des
**raisons**. Les résultats se conservent mal — un score est remplacé par un autre, un fichier
remplace le précédent, une version du graphe en efface une autre. Les raisons se conservent plus
mal encore : elles vivent dans des raisonnements de session qui, une fois la session close,
deviennent illisibles même à leur auteur.

Le projet Panini a produit, entre septembre 2025 et septembre 2026, un volume documentaire
considérable : plus de **130 000 lignes de journaux de bord** réparties sur trois dépôts, 641
commits dans le dépôt principal et 1 362 dans le dépôt de recherche, 345 artefacts de mesure
JSON dans le seul répertoire de falsification. Ce corpus est d'une qualité rare : il consigne les
échecs au même titre que les succès, il date les décisions, il cite les commits, il écrit
explicitement « limitations honnêtes » et « problèmes rencontrés ».

Mais ce corpus n'est pas une histoire. C'est une **archive**. Une archive répond à la question
« qu'a-t-on fait le 24 avril 2026 ? ». Elle ne répond pas à la question « quelle théorie
utilisions-nous en avril 2026, d'où venait-elle, qu'en est-il resté ? ».

C'est cette seconde question que traite le présent ouvrage.

## 2. Le choix de la chronologie comme colonne vertébrale

On pouvait organiser cet ouvrage de plusieurs façons : par discipline (mathématiques, linguistique,
philosophie, informatique), par objet (atomes, graphe, noyau, pipeline), ou par statut épistémique
(ce qui a été prouvé, ce qui a été rejeté, ce qui reste ouvert).

Aucune de ces organisations n'aurait rendu compte du fait central : **dans ce projet, c'est la
chronologie qui explique les théories**, et non l'inverse. Une théorie n'y entre presque jamais
parce qu'elle serait vraie ; elle y entre parce qu'une session précédente a buté sur un obstacle
précis, et qu'un raisonnement daté a désigné cette théorie comme la ressource disponible.

Exemples, tous vérifiables dans les sources :

| Obstacle rencontré | Théorie mobilisée | Date | Où |
|---|---|---|---|
| Le vocabulaire d'atomes n'a aucune base | Voie leibnizienne : chaque primitive est un nombre premier | 22 avril 2026 | `2026-04-22.md:103` |
| Un atome résiste à toute réduction | *Laws of Form* : l'acte de distinction comme opérateur primitif | 22 avril 2026 | `2026-04-22.md:176` |
| Une « catastrophe » limitant les primitives à 8 est invoquée | Algèbres de Cayley-Dickson, théorème de Hurwitz — puis **falsification** de l'argument | 22 avril 2026 | `2026-04-22.md:225`, `:498` |
| Le corpus a des cycles qui gonflent artificiellement le signal | Acyclisation par forêt couvrante minimale (Kruskal) | 26 avril 2026 | `2026-04-26.md:1659` |
| L'effet mesuré pourrait n'être qu'un artefact de la topologie | Test de placebo par permutation de canaux (*channel-shuffle*) | 26 avril 2026 | `2026-04-26.md:2347` |
| Le record de corrélation ne tient pas hors échantillon | Validation croisée, ablation, puis hold-out gelé | mai–septembre 2026 | `2026-09-08.md` |
| La « restitution identique » est obtenue par recopie de jetons | Révision doctrinale : la sémantique doit être la **dérivation** | 9 septembre 2026 | `DOCUMENT_DE_CONTEXTE_v3.0.md` §0 |

Lire ces lignes dans l'ordre chronologique, c'est lire l'histoire intellectuelle du projet.
C'est pourquoi la Partie I commence en septembre 2025 et la Partie V s'achève en septembre 2026,
et pourquoi les théories sont traitées **au moment où elles entrent**, puis suivies.

## 3. La double nature de l'ouvrage

Cet ouvrage a deux fonctions simultanées qu'il faut distinguer clairement :

**Une histoire.** Les Parties I à V racontent, dans l'ordre, ce qui s'est passé : ce qui a été
tenté, mesuré, accepté, rejeté, abandonné. Chaque chapitre se termine par trois rubriques fixes —
*Théories entrées*, *Théories sorties*, *Ce qui n'est pas établi*.

**Un instrument de référence.** Les annexes constituent un appareil utilisable indépendamment du
récit : un registre chronologique des théories (Annexe B), un glossaire (Annexe C), l'index des
corpus et artefacts (Annexe D), le protocole de vérification (Annexe E), et le recensement des
contradictions entre sources (Annexe F). Un lecteur qui ne veut que savoir « qu'est-il advenu du
théorème de Hurwitz dans ce projet ? » n'a pas besoin de lire le récit : il ouvre l'Annexe B.

## 4. Ce que cet ouvrage ne fait pas

Il ne défend pas le projet. Il ne cherche pas à démontrer que son hypothèse principale est vraie.
Il ne présente pas les documents de doctrine du projet comme des faits.

Il ne prétend pas non plus être neutre au sens où il n'aurait pas de critère. Son critère est
explicite et unique : **une affirmation est retenue si elle est vérifiable dans un artefact daté**
— une mesure, un fichier, un commit — et présentée comme telle sinon. Cette règle n'est pas
importée de l'extérieur : elle est la règle que le projet s'est lui-même donnée le 21 avril 2026,
et qui figure dans son document de vision final.

Il ne masque pas non plus les échecs. Un ouvrage de référence sur les théories d'un projet
expérimental serait sans valeur s'il ne consignait que les théories qui ont survécu. Les rejets,
les falsifications et les rétrogradations y occupent autant de place que les acceptations — et
souvent davantage, parce qu'ils sont plus instructifs.

## 5. Une remarque sur les dates

Le corpus présente une particularité qui doit être signalée d'emblée, car elle affecte toute
lecture : **les dates de fichier ne sont pas toujours les dates de session**, et certaines
sessions se déroulent sur plusieurs jours ou traversent minuit. Le fichier
`docs/journal-de-bord/2026-04-27.md` couvre au moins deux continuations distinctes et se trompe
lui-même sur sa propre longueur ; le fichier `2026-05-02.md` documente plusieurs journées. À
l'inverse, le journal du 7 septembre 2025 est une **entrée rétrospective rédigée en mai 2026**,
qui déclare elle-même couvrir la période septembre 2025 – avril 2026.

Cet ouvrage signale ces cas chaque fois qu'ils sont détectables, et utilise l'historique Git
comme arbitre de datation. Les écarts repérés sont recensés en Annexe F.

## 6. Remerciements de méthode

Cet ouvrage est une **reconstruction**. Il n'aurait pas été possible sans une décision prise par
le projet le 11 novembre 2025 : installer un système de journalisation automatique par crochets
Git, sous la devise explicite « plus jamais de perte de données ». C'est ce dispositif — et la
discipline de rédaction qui l'a accompagné, avec ses journaux `JOURNAL_AUTO_*` de 5 000 et
104 000 lignes — qui rend aujourd'hui une histoire des théories reconstructible.

Il doit aussi être dit que le projet a lui-même produit, le 28 août 2026, une **révision critique
de ses propres journaux** (`REVISION_JOURNAUX_DE_BORD_2026-08-28.md`) et, le 14 juillet 2026, une
**critique interne sévère** (`CRITIQUE_NIPADA_2026-07-14.md`) qui remet en cause ses propres
résultats. Un ouvrage de référence sur ce projet peut être honnête en grande partie parce que le
projet a été honnête sur lui-même.
