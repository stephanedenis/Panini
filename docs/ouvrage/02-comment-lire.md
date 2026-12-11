# Comment lire cet ouvrage

## I. Les sources

### I.1 Le corpus dépouillé

L'ouvrage repose sur le dépouillement **intégral** des journaux de bord du projet, répartis en
quatre gisements documentaires distincts.

| Gisement | Emplacement | Fichiers | Volume | Période | Fonction dans l'ouvrage |
|---|---|---|---|---|---|
| Journaux du hub | `docs/journal-de-bord/` | 35 | 126 367 lignes / 10,1 Mo | sept. 2025 → sept. 2026 | récit de référence du programme NIPADA |
| Journaux du laboratoire | `research/docs/journal-de-bord/` | 67 | 44 827 lignes / 2,2 Mo | 22 avr. 2026 → 10 sept. 2026 | sessions d'exécution, mesures, verdicts |
| Journaux du module filesystem | `modules/core/filesystem/Copilotage/journal/` | 63 | 6 571 lignes / 312 Ko | 2 sept. 2025 → 13 avr. 2026 | versant lexicographique et ingénierie |
| Journaux du laboratoire (copilotage) | `research/copilotage/journal/` | 7 | 88 627 lignes / 6,5 Mo | nov. – déc. 2025 | journaux automatiques de commits |
| **Total journaux** | | **172** | **266 375 lignes** | | |

À quoi s'ajoutent **65 documents de doctrine, de spécification et de passation**
(14 369 lignes) : `research/philosophy-theory/` (28 documents), `research/docs/` (11), les notes
`REPRISE_v*.md` (7) et les `.md` de premier niveau de `docs/` (19). Au total, le périmètre
dépouillé représente **237 fichiers et 280 744 lignes**.

Le détail complet, fichier par fichier, avec la date, la section de roadmap et le résumé, se
trouve en **Annexe A**.

### I.2 Trois pièges documentaires, signalés d'emblée

**Le premier piège est la double existence.** Les journaux du 22 avril au 5 mai 2026 existent en
double : une copie dans le hub (`docs/journal-de-bord/`) et une copie dans le laboratoire
(`research/docs/journal-de-bord/`). Le contenu est identique ; seuls les horodatages de copie
diffèrent. Aucun contenu n'a été perdu ni dupliqué dans le comptage : les fiches d'extraction
signalent la source effectivement dépouillée.

**Le deuxième piège est le mot « journal ».** Les fichiers `JOURNAL_AUTO_YYYY-MM-DD_hauru.md` ne
sont pas des récits : ce sont des journaux de commits générés automatiquement, contenant
principalement des listes de fichiers modifiés. Leur valeur pour une histoire des théories est
faible par ligne, mais non nulle : ils datent précisément les réorganisations et les bascules
d'outillage. Le fichier du 12 novembre 2025 compte à lui seul 104 946 lignes, dont la quasi-totalité
est un inventaire de fichiers. Il n'a **pas** été traité comme un récit. Ce fichier existe par
ailleurs en **quatre versions de tailles très différentes** selon son emplacement (104 946 / 87 628
/ 2 216 / 48 lignes) — voir Annexe F.

**Le troisième piège est la datation.** Voir la préface, §5. Les écarts de datation repérés sont
recensés en **Annexe F**.

## II. La méthode

### II.1 La chaîne d'établissement du texte

L'ouvrage a été construit en quatre passes, dans cet ordre :

1. **Inventaire.** Recensement exhaustif des gisements, de leur volume et de leur datation.
2. **Extraction.** Dépouillement intégral de chaque journal, produisant une *fiche* structurée par
   périmètre : fil chronologique, registre des théories, résultats chiffrés avec citations
   `fichier:ligne`, décisions et renversements, artefacts produits, vocabulaire introduit,
   contradictions repérées. Ces fiches forment le dossier `docs/ouvrage/_staging/fiches/` et sont
   conservées : elles constituent la **traçabilité** de l'ouvrage.
3. **Vérification.** Recoupement indépendant des affirmations quantitatives avec les artefacts, le
   code et l'historique Git — sans passer par le récit des journaux.
4. **Rédaction.** Mise en forme chronologique, avec sortie de tout l'appareil technique vers les
   annexes.

### II.2 La règle de primauté

Lorsqu'un journal et un artefact se contredisent, **l'artefact l'emporte**. Exemple type : le
rapport de falsification final annonce un graphe de 1 753 nœuds et 19 967 arêtes, ce que confirme
le fichier `nipada_v334_graph_v35.json` ; mais le fichier de revalidation de la même section
enregistre 19 951 arêtes. L'ouvrage signale l'écart (Annexe F, contradiction n° 14) au lieu de
choisir silencieusement.

Cette règle est celle que le projet s'est donnée le 21 avril 2026 : *« une affirmation est vraie
si vérifiable dans le code ou les artefacts »*. Elle est appliquée ici sans exception.

### II.3 La vérification indépendante effectivement conduite

L'établissement de cet ouvrage a comporté une passe de vérification qui n'a pas dépendu de la
lecture des journaux. Elle a notamment consisté à :

- relire **les 65 fichiers de revalidation** du répertoire de falsification pour reconstruire la
  courbe complète des R² et détecter les valeurs qui n'étaient pas des R² totaux mais des deltas ;
- ouvrir les fichiers de graphe pour compter nœuds et arêtes indépendamment des affirmations ;
- inspecter les fichiers de résultat pour retrouver la composition exacte des paires de chaque
  section (§a/§b/§c) ;
- lire le code du noyau formel (`research/src/nipada/formalkernel/`, 27 modules) pour établir
  l'état réel de la formalisation à la date de clôture ;
- exécuter la suite de tests du dépôt de recherche.

Ces vérifications sont citées là où elles portent. La courbe des R² reconstruite de cette manière
est l'**Annexe D.2** ; c'est le document le plus important de l'ouvrage pour qui veut juger des
résultats du projet sans lire le récit.

## III. Les conventions typographiques

### III.1 Les marques de verdict

Toute décision de recherche citée porte une marque, appliquée uniformément dans tout l'ouvrage :

| Marque | Sens | Ce qu'elle exige |
|---|---|---|
| `[Ac]` | **Accepté** | franchit le seuil d'acceptation en vigueur **à sa date** |
| `[Re]` | **Rejeté** | échoue au seuil, avec mesure publiée |
| `[Né]` | **Neutre** | effet mesuré, inférieur au seuil |
| `[Fa]` | **Falsifié** | énoncé réfuté par une mesure ou une preuve |
| `[Rét]` | **Rétrogradé** | perd son statut de fondement et devient instrument, candidat ou heuristique |
| `[Ca]` | **Candidat** | posé, non encore testé |
| `[In]` | **Indéterminé** | test non conclusif, cause documentée |
| `[Ab]` | **Abandonné** | sorti du programme pour raison d'ingénierie ou de doctrine |

Deux précisions indispensables :

**Un seuil change au cours du temps.** Le seuil d'acceptation « Δ R² > +0,01 » n'existe pas en
mai 2026 dans les journaux du hub, qui utilisent alors des seuils en Δ > +0,0001 ; il apparaît
avec le sprint de falsification. Une marque `[Ac]` signifie donc « accepté selon le critère alors
en vigueur », ce qui n'est pas la même chose que « vraie ».

**Une marque `[Fa]` est forte.** Elle n'est employée que lorsqu'un énoncé a été activement
contredit, non lorsqu'il a simplement cessé d'être utilisé. La différence est systématiquement
respectée ; en cas de doute, la marque employée est `[Ab]` ou `[Rét]`.

### III.2 Le renvoi aux sources

Les renvois dans le corps du texte sont de la forme `2026-04-22.md:176` — nom de fichier et numéro
de ligne — et sont résolus par l'Annexe A, qui donne le chemin complet de chaque source. Les
renvois en forme courte `§NNN` désignent la **section de roadmap** du projet, qui sert de
numérotation continue des unités de travail d'avril à juillet 2026. Cette numérotation est le
fil conducteur le plus fiable du corpus et l'ouvrage l'utilise comme repère chronologique.

### III.3 Les niveaux de lecture

L'ouvrage est construit pour se lire à trois profondeurs :

- **Le récit** : les chapitres, en continu, sans les tableaux. Environ 90 000 mots.
- **Le repérage** : les rubriques de fin de chapitre (*Théories entrées*, *Théories sorties*,
  *Ce qui n'est pas établi*) et l'Annexe B. Permet de suivre une théorie sans lire l'histoire.
- **La vérification** : les annexes D et F, le protocole de l'Annexe E, et le dossier
  `_staging/fiches/`. Permet de contester l'ouvrage point par point.

## IV. Structure de l'ouvrage

```
Préface · Comment lire cet ouvrage

PARTIE I — LES FONDATIONS (septembre 2025 – avril 2026)
  1. Un système de décomposition, pas de compression
  2. Le tournant lexicographique : couverture, langues, universaux
  Prologue du 22 avril : la coupure épistémologique

PARTIE II — LA CONSTRUCTION D'UN NOYAU D'ATOMES (22 avril – 1er mai 2026)
  3. Le catalogue des molécules et la convergence philosophique
  4. Quatre représentations à l'épreuve, et une contradiction reconnue
  5. L'atelier encyclopédique et les plafonds mesurés

PARTIE III — LE GRAPHE, LA MESURE ET LA FALSIFICATION (2 – 31 mai 2026)
  6. La densification, ou comment un graphe se construit
  7. Le record, et le moment où le seuil remplace le jugement
  8. Le théorème de fermeture et le tournant publications

PARTIE IV — LA RUPTURE ET LE DÉSACCORD (juin – juillet 2026)
  9. Le pipeline en couches et la restitution identique
 10. Le graphe à quinze mille nœuds et l'écart documentaire
 11. La critique interne et ce qu'elle a manqué

PARTIE V — LE NOYAU (août – septembre 2026)
 13. Théories formelles de rattrapage : α = 2/3, KPZ et Čencov
 14. La re-fondation : noyau, couche descriptive et critère de sortie
 15. La loi ne survit pas à son outillage
 16. Le noyau déductif : de l'atome au théorème
 17. État du projet au 13 septembre 2026
 18. Futur : programme de travail et conditions de réfutation

ANNEXES
  A. Inventaire des sources et chronologie des sessions
  B. Registre chronologique des théories
  C. Glossaire du vocabulaire du projet
  D. Corpus, graphes et résultats : index et tables
  E. Protocole de vérification et conformité à l'évaluation par les pairs
  F. Recensement des contradictions entre sources
  G. Questions ouvertes et programme de réfutation

Bibliographie
Index des noms
Index des notions
Index des sections de roadmap (§)
```

Les Partie I à V couvrent la chronologie ; les annexes A à G forment l'appareil. L'annexe B est
conçue pour être utilisée comme un ouvrage dans l'ouvrage.
