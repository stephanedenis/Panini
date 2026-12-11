# Annexe C — Glossaire du vocabulaire du projet

Ce glossaire recense les termes **propres au projet Panini** et les termes techniques employés
dans un sens particulier. Pour chaque entrée : définition telle que le projet la donne ou telle
que l'usage établi du corpus la fixe, **période d'apparition**, et **statut actuel**.

---

## C.1 Le vocabulaire de la fondation (v3.0, 9 septembre 2026)

Ces termes sont **figés** par le document `ARCHITECTURE_NOYAU_NIPADA_v2.0.md`, qui les définit et
renvoie les copies vers lui.

| Terme | Définition | Statut |
|---|---|---|
| **Noyau** | Un **système formel** : langage de termes, unification, inférence (résolution avec retour arrière), réponse **tri-état**, fondations mathématiques. Le noyau **infère** ; il ne décrit jamais. Ses certitudes sont des énoncés clos et démontrés, intégrés avec provenance. | Terme central depuis le 9 septembre 2026 |
| **Certitude** | Un énoncé **clos et démontré**, intégré au noyau avec sa provenance. À ne **pas** employer pour une hypothèse, une conjecture, une mesure ou un poids. | Figé |
| **Hypothèse (NIPADA)** | Un énoncé non démontré, avec un degré et un statut (*open*, promu, réfuté). | Figé |
| **NIPADA — couche descriptive** | La **description de la réalité observable** : encyclopédie, graphes de métadonnées, corpus, transmissions, lexiques candidats, hypothèses et degrés. Elle décrit ce que le noyau ne peut inférer et fournit les prémisses tracées. | Figé |
| **NIPADA — produit** | L'instanciation complète : **noyau + couche descriptive**, testée ensemble. | Figé |
| **Dérivation / preuve** | L'unité de sens et de réponse du noyau. | Figé |
| **Logique trinaire (Ł3)** | L'échelle **exacte à trois valeurs** du moteur : prouvé / inconnu / réfuté. À ne pas confondre avec la logique floue. | Figé |
| **Logique floue (Zadeh)** | Les **degrés [0,1]** de la couche descriptive et les poids du graphe. | Figé |
| **Instanciation candidate** | Un artefact d'implémentation **révisable** : atomes V14, dhātus, DTP, projections, graphes. | Figé |
| **Instrument** | Une mesure ou un cadre statistique **exploratoire** : R², H₀, distances. | Figé |
| **Autosuffisance axiomatique** | Chaque théorème du noyau se dérive des axiomes et règles admis, **et de rien d'autre**. | Remplace « noyau iso » (v3.0) |
| **Incomplétude assumée** | Le noyau ne contient pas toutes ses vérités (Gödel). Toute revendication de complétude absolue est **interdite**. | Figé |
| **Versionnement couplé** | Un noyau n'est testable qu'à travers sa couche descriptive : on teste le couple **Kᵢ + NIPADAᵢ**. | Figé |
| **Promotion** | Le **seul chemin d'entrée** d'une hypothèse dans le noyau : une conjecture NIPADA **dérivée** devient une certitude, avec sa trace de preuve. | Figé |
| **Réfutation** | Uniquement si la négation est **exprimée** ou décidable par normalisation. Jamais « faux par défaut ». | Figé |
| **Contrainte d'adéquation** | Ce que le langage **doit pouvoir exprimer** (Peirce, Jakobson, Dehaene, Ramsey, Uexküll, Wierzbicka). N'est pas un contenu du noyau. | Introduit en v3.0 |
| **Exploitation** | Une tradition, une culture ou une implémentation qui **utilise** le noyau. Aucune n'est **constitutive** du noyau. | Introduit en v3.0 |

---

## C.2 Le vocabulaire des atomes

| Terme | Définition | Période | Statut |
|---|---|---|---|
| **Dhātu** | Racine verbale sanskrite, telle que Pāṇini les a identifiées (~2000 racines, ~40 fondamentales). Base de l'inventaire d'atomes du projet. | sept. 2025 → | Conservé comme **opérateur candidat d'exploitation**, retiré du noyau en v3.0 |
| **Atome** | Une primitive sémantique indivisible. | sept. 2025 → | Remplacé par « atome candidat » dans la doctrine |
| **Molécule** | Un composé d'atomes : un concept exprimable comme produit de plusieurs primitives. | avril 2026 → | Conservé |
| **V9** | Version du vocabulaire à 9 dhātu. | sept. 2025 | Historique |
| **V6 / V7 / V14** | Versions successives du vocabulaire. **V14 désigne le 14ᵉ nombre premier**, non une 14ᵉ version. | avril 2026 | **V14 = vocabulaire candidat révisable** |
| **signature (sig)** | Vecteur de degrés d'appartenance d'un texte à chaque atome. Nommée « signature V14 » quand elle porte sur 14 dimensions. | sept. 2025 → | Instrument |
| **masque (mask)** | Représentation binaire d'un atome ou d'une molécule : quels premiers le composent. | avril 2026 | Conservé |
| **ω (oméga)** | Produit de tous les nombres premiers du vocabulaire. `ω_V14 = 13 082 547 408 856 533 030`. | avril 2026 | Conservé |
| **encodage leibnizien** | Représentation d'un concept par le produit des nombres premiers de ses atomes. | avril 2026 | **Choix d'implémentation** — « non requis par la théorie » ; usage réel dans le code **à vérifier** |
| **crossing** | Opérateur de négation, représenté par `−1` dans ℤ\*. | avril 2026 | Conservé |
| **Éléments-Mères** | Les quatre atomes {2, 3, 5, 7} : ÊTRE, DIFFÉRENCE, RAPPORT, ORIENTATION. | avril 2026 | Conservé comme candidat |
| **molécule imaginaire** | Molécule multipliée par *i* (par ex. MOI = 70*i*), pour les cas exigeant une rotation. | avril 2026 | Conservé |
| **Ω (grand oméga)** | Niveau méta du catalogue, « non marqué » au sens de Spencer-Brown. | avril 2026 | Conservé ; **collision de notation avec le classifieur de sous-objets d'un topos** |
| **E-V14** | Extension de V14 à 56 sous-atomes sémantiques (supersenses WordNet, POS-aware). | juin 2026 | Conservé |

---

## C.3 Le vocabulaire de la mesure et de la falsification

| Terme | Définition | Statut |
|---|---|---|
| **H₀** | Hypothèse principale : *la distance lexicale V14 est proportionnelle à la distance topologique dans le graphe de transmission documenté*. | Formulée déc. 2025 ; **rejetée hors échantillon** en septembre 2026 |
| **H₀′** | Formulation finale : `d_lex ∝ d_topo^α`, α = 0,67. | **Instrument historique** |
| **d_lex** | Distance entre les signatures de deux textes (L2 en 14 dimensions). | Instrument |
| **d_topo** | Plus court chemin pondéré (Dijkstra) dans le graphe de transmission. | Instrument |
| **α** | Exposant de la loi de puissance. Valeur retenue : **0,67**. | Hyperparamètre ajusté (reconnu par le projet) |
| **V_OPT** | Vecteur des poids assignés aux types de canal du graphe. Six versions successives. | Instrument |
| **canal** | Type d'une arête du graphe : `direct`, `translation`, `indirect`, `other`. | Instrument |
| **ISO** | Opération de **retrait** d'un nœud dont la suppression améliore le R². | Sprint de mai 2026 |
| **ADD** | Opération d'**ajout** d'un nœud ou d'une arête améliorant le R². | Sprint de mai 2026 |
| **NEVER_ISO** | Liste de nœuds dont le retrait dégrade fortement le R² et qui doivent être préservés (Zadeh, Kleene, Łukasiewicz, Zhuangzi, Turing, Nāgārjuna, Platon, Aristote…). | Maintenue à la main |
| **théorème de fermeture** | Énoncé informel : le corpus §334 est localement fermé sous le critère de maximisation de R². | **Optimum local**, non propriété de l'objet |
| **channel-shuffle** | Test placebo : permutation des types de canaux entre les arêtes. | Test validé (p = 0,012) |
| **node-label shuffle** | Test placebo : permutation des étiquettes des nœuds signés. | Test validé |
| **hold-out** | Sous-ensemble du corpus gelé avant toute nouvelle mesure. 23/114 textes (seed 20260908). | **Introduit après la critique du 14 juillet** |
| **CV par paires** vs **CV par textes** | Deux protocoles de validation croisée. Le premier partage des nœuds entre plis et surestime d'un ordre de grandeur. | Distinction établie en septembre 2026 |
| **Δ seuil** | Seuil d'acceptation d'une modification : Δ R² > +0,01. | Sprint de mai 2026 |
| **dérive du pipeline** | Écart entre les signatures produites par deux versions successives de l'outillage. | **Diagnostic décisif** de septembre 2026 |
| **saturation / collapse** | Phénomène par lequel des contenus distincts produisent la même signature. | Défaut mesuré |

---

## C.4 Le vocabulaire de la restitution

| Terme | Définition | Statut |
|---|---|---|
| **bit-perfect** | Reconstruction exacte d'un contenu depuis ses primitives. | Objectif initial |
| **WER** | *Word Error Rate* — taux d'erreur mot à mot. Le projet a longtemps visé WER = 0 %. | **Contrôle de compilation**, non critère |
| **restitution identique** | Objectif d'origine : reconstruire le texte à l'identique. | **Requalifié** : impossible par projection inverse (arbitraire du signe, 30 juin 2026) |
| **DTP (Dhātu Token Program)** | Représentation d'un texte par un **programme** exécutable : `LOAD`, `DHATU`, `ORDER`, `EMIT`, `BIND`. | Livré le 30 juin 2026 ; **`compile()` est glouton, non SAT** |
| **compile()** | La fonction de synthèse du programme DTP dans le pipeline de bout en bout. **Gloutonne.** | Discrepance documentée le 29 août 2026 |
| **TrinarySAT** | Solveur SAT trinaire (DPLL), voie `compute`, distincte du pipeline E2E. | Outil du noyau |
| **fidélité générative** | Critère de sortie révisé : reconstruction par **opérateurs**, **sans magasin de tokens ni copie**. | **Critère actuel (porte G4)** ; seuil non défini |
| **reconstruction paraphrastique** | Remplacer l'identité par l'ensemble des paraphrases valides. | **Recommandée le 30 juin 2026, non implémentée** |
| **onion model** | Pipeline d'analyse en 4 couches : morphosyntaxe → sémantique lexicale → pragmatique → projection en atomes. | Architecture du pipeline |

---

## C.5 Le vocabulaire du noyau formel

| Terme | Définition | Statut |
|---|---|---|
| **CIC-lite** | Le noyau dépendant minimal implémenté : jugement `Γ ⊢ t : A`, conversion β/ι/δ. | **Substrat de confiance** |
| **substrat de confiance** | L'étage petit, pur, total et déterministe dont la sonorité est un théorème connu. | Livré |
| **surface de déduction** | L'étage libre (FOL many-sorted, Horn, DCG) qui **s'élabore** vers le substrat. | Livré |
| **règle de placement** | Tout ce qui est coûteux est **non fiable, donc libre** : un bug y produit un terme **rejeté**, jamais un faux théorème. | Principe d'architecture |
| **terme de preuve** | L'artefact portable qui porte la garantie — par opposition à la garantie portée par le langage hôte (LCF). | Principe d'architecture |
| **corpus d'or** | Ensemble de termes dont les verdicts d'acceptation/rejet doivent être identiques dans **toutes** les implémentations. 45 entrées. | Livré |
| **setoïde** | Égalité quotient, introduite pour traiter l'inverse de ℚ (égal à l'équivalence près, non strictement). | Livré |
| **réflexion** | Tactique de preuve par normalisation : `prove_nat_reflect`. Réduit une identité polynomiale à un `refl`. | Livré (jalon J1) |
| **existentiel imprédicatif (∃)** | Extension du noyau rendant la complétude de Dedekind dérivable. | **Décision de fondement documentée** |
| **W-type** | Type inductif général de Martin-Löf (`w`, `sup`, `wrec`). | Socle livré (J5) |
| **propagation** | Processus par lequel un lemme est re-vérifié par les trois vérificateurs. | Livré (J8) |
| **tri-état** | prouvé / réfuté / inconnu. | Axe 1 de la qualification |
| **degré [0,1]** | Degré de qualification, réservé à NIPADA. | Axe 2, **orthogonal à Ł3** |

---

## C.6 Le vocabulaire organisationnel

| Terme | Définition | Statut |
|---|---|---|
| **hub** | Le dépôt `Panini` : orchestration, documentation canonique, submodules. | Actif |
| **noyau iso** | Autrefois : autosuffisance ontologique. Désormais : **autosuffisance axiomatique**. | Reformulé |
| **§NNN** | Numérotation continue des unités de travail, d'avril à juillet 2026. Va de §1 à §900 et au-delà. | Convention de traçabilité |
| **Phase N** | Ancienne numérotation, **dépréciée le 19 février 2026** (trois systèmes concurrents). Réapparue ensuite pour qualifier les commits de juin-juillet (94 commits). | Dépréciée puis réutilisée — source de confusion |
| **porte Gn** | Jalon binaire vérifiable : G1 intégrité, G2 stabilité des primitives, G3 universalité, G4 générativité sans copie, G5 artefacts. | Actif |
| **portefeuille de candidats** | Organisation des candidats en axes : A (atomes), M (métrique), L (loi), R (restitution). | Actif |
| **budget NIPADA** | Le coût de la couche descriptive associée à un noyau candidat. Un noyau n'est testable qu'avec sa NIPADA. | Concept de septembre 2026 |
| **verdict** | Issue d'un test : ACCEPTÉ / REJETÉ / NEUTRE / INDÉTERMINÉ / INFIRMÉ. | Convention |
| **règle du 21 avril 2026** | « Une affirmation est vraie si vérifiable dans le code ou les artefacts. » | Règle de fond |
| **jamais « nous sommes les premiers »** | Règle interne posée après l'audit bibliographique d'août 2026. | Règle de fond |
| **shippable** | Qualificatif employé pour un artefact livrable. | Usage interne |
| **DoD** (*definition of done*) | Critère d'achèvement d'une tâche. | Usage interne |

---

## C.7 Termes abandonnés

| Terme | Signification | Sort |
|---|---|---|
| **système d'exploitation sémantique** | Qualification du projet. | **Abandonné le 14 juillet 2026** |
| **compression sémantique** | Qualification du projet dans le README d'origine. | **Abandonné** au profit de « décomposition et recomposition » |
| **noyau iso** (sens ontologique) | Autosuffisance de la connaissance. | **Reformulé** |
| **V14 immuable** | Règle d'or 8 de la doctrine v2.0. | **Abrogée le 9 septembre 2026** |
| **catastrophe sédenionique** | Catastrophe sémantique au-delà de 8 dimensions (Hurwitz). | **Falsifiée le 22 avril 2026** |
| **ABS** | Catégorie « Abstraction » des atomes (7 atomes : RELATION, STRUCTURE, INVARIANCE, RÉCURRENCE, DUALITÉ, MESURE, ORDRE). | Terme de la période février-avril 2026 |
| **PanLang** | Nom du lexique multilingue du module filesystem. | Consolidé puis externalisé |
| **koṣa** | Liste lexicale — opposée par le projet au **sūtra** (règle générative). | Terme de méthode, conservé |
