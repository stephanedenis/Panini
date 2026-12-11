# Annexe E — Protocole de vérification et conformité à l'évaluation par les pairs

Cette annexe a deux objets. Le premier est de rendre **contestable** l'ouvrage : dire exactement
comment il a été construit, ce qui a été vérifié, et comment un lecteur peut refaire le travail.
Le second est d'évaluer le projet Panini à l'aune des exigences ordinaires de l'évaluation par les
pairs, en distinguant ce qui est conforme, ce qui est partiel et ce qui ne l'est pas.

---

## E.1 Chaîne d'établissement de l'ouvrage

### E.1.1 Les quatre passes

**Passe 1 — inventaire.** Recensement exhaustif des gisements documentaires : quatre ensembles de
journaux de bord, les documents de doctrine, les notes de passation, les rapports de session, le
code et les artefacts de mesure. Résultat : environ 165 fichiers de journaux, ≈ 130 000 lignes.

**Passe 2 — extraction.** Dépouillement intégral de chaque journal par seize fiches structurées,
une par périmètre. Chaque fiche suit un gabarit imposé (identité de périmètre, fil chronologique,
registre des théories, résultats chiffrés, décisions et renversements, artefacts, vocabulaire,
contradictions, synthèse) et doit citer `fichier:ligne` pour toute théorie, tout chiffre clé et
tout revirement. **Les fiches sont conservées** dans `docs/ouvrage/_staging/fiches/` : elles
constituent la traçabilité de l'ouvrage et permettent de contester chaque affirmation.

Volume produit : 16 fiches, environ 700 000 octets.

**Passe 3 — vérification.** Recoupement **indépendant du récit** par quatre moyens :

1. **relecture des artefacts** : les 65 fichiers `*revalidation*.json` du répertoire de
   falsification ont été rouverts et leurs R² extraits par script, non recopiés des journaux ;
2. **comptage direct** des nœuds et arêtes des fichiers de graphe ;
3. **lecture du code** du noyau formel (27 modules) pour établir l'état réel de la formalisation ;
4. **exécution de la suite de tests** du dépôt de recherche.

**Passe 4 — rédaction.** Mise en forme chronologique, avec sortie de tout l'appareil technique
vers les annexes.

### E.1.2 La règle de primauté

Lorsqu'un journal et un artefact se contredisent, **l'artefact l'emporte**. Lorsqu'un document de
doctrine et le code se contredisent, **le code l'emporte**. Chaque écart constaté est consigné en
Annexe F au lieu d'être arbitré silencieusement.

### E.1.3 Les vérifications effectivement conduites pour cet ouvrage

| # | Vérification | Résultat |
|---|---|---|
| 1 | Relecture des R² dans les 65 fichiers de revalidation | courbe reconstruite (annexe D.2) ; **divergences structurelles détectées** |
| 2 | Comptage des nœuds et arêtes de `nipada_v334_graph_v35.json` | **1 753 nœuds, 19 967 arêtes** — conforme au rapport |
| 3 | Lecture de `nipada_v334_revalidation_v35.json` | **R² = 0,909139** ; a/b/c = 0,886587 / 0,901374 / 0,323987 ; **655 paires** — conforme |
| 4 | Lecture du code du noyau formel | 27 modules, ≈ 13 474 lignes — conforme |
| 5 | Exécution de la suite de tests (`PYTHONPATH=src python -m pytest tests/`) | **1 047 tests passent, 14 ignorés, 0 échec** (25 min 9 s) |
| 6 | Comptage des commits (`git log`) | 641 (hub), 1 362 (`research`) |
| 7 | Lecture de la structure de `nipada_v231_revalidation_v237-fusion.json` | le R² de 0,8309 porte sur **6 textes / 10 paires** — artefact détecté |
| 8 | Recherche plein texte des mentions de théorie (Austin, Searle, Fillmore, Zadeh, Łukasiewicz, Mel'čuk…) dans les journaux d'avril | **absences vérifiées**, non supposées |
| 9 | Vérification arithmétique de l'opérateur ⊗ (§102) | factorisation affichée **fausse** (2310² = 2²·3²·5²·7²·11² et non 2²·3·5·7²·11²·13) |
| 10 | Vérification de l'affirmation « 210 tient sur un byte et demi » | **fausse** (210 < 256) |
| 11 | Vérification de l'argument « 21 ≡ 3 (mod 4) » | **faux** (21 ≡ 1) |

### E.1.4 Ce que l'ouvrage n'a pas pu vérifier

Il faut le dire aussi précisément que le reste.

- **Les exécutions historiques ne sont pas rejouables.** La quasi-totalité des scripts cités dans
  les journaux d'avril a été supprimée par le commit `52000bd7` ; les JSON de résultats du
  vocabulaire V8_math et de l'encyclopédie des §101-§104 ont été archivés sous
  `research/archives/pre_v14_unification_20260521/`. L'ouvrage cite leurs résultats sans pouvoir
  les reproduire.
- **Les signatures historiques ne sont pas reconstructibles.** C'est un résultat du projet
  lui-même : la loi H₀ vaut R² = 0,898 avec les signatures archivées et 0,089 avec le pipeline
  actuel. L'ouvrage ne pouvait donc pas re-mesurer la loi.
- **Le corpus de texte brut n'est pas complet.** 102 textes sur 107 sont ré-acquis ; les 5
  manquants sont bloqués par des formats (DjVu/OCR) ou des refus d'accès.
- **Certaines mesures ne sont attestées que par le journal**, sans artefact associé. C'est le cas
  de la majorité des mesures de la période février-mars 2026 (couverture lexicale), dont la
  traçabilité git est faible : le dépouillement n'a trouvé que **13 hachages de commit** pour
  environ 45 versions revendiquées.
- **Les sessions de juin-juillet 2026 ne sont pas documentées narrativement.** 94 commits portant
  la mention « Phase » n'ont produit aucune entrée de journal. Pour cette période, l'ouvrage peut
  dire *ce qui* a été fait, non *pourquoi*.
- **Le fichier `2026-09-10.md` a une section « État en fin de session » située physiquement au
  milieu du document.** L'ouvrage a utilisé l'état final vérifié par exécution, non l'état déclaré.

---

## E.2 Conformité du projet aux exigences de l'évaluation par les pairs

L'ouvrage évalue ici le projet, non lui-même. Le barème est celui des revues à comité de lecture
en sciences cognitives et en traitement automatique des langues.

### E.2.1 Ce qui est conforme

| Exigence | Évaluation | Preuve |
|---|---|---|
| **Hypothèse formulée de façon falsifiable** | ✅ **Conforme et remarquable** | H₀ est énoncée en une équation (`d_lex ∝ d_topo^α`) dès décembre 2025, avant toute mesure |
| **Critères d'acceptation posés avant les mesures** | ✅ **Conforme** | seuils ex ante (avril 2026) ; spécification des tests T1-T9 avec seuils fixés (août 2026) |
| **Traçabilité des décisions** | ✅ **Conforme** | journal obligatoire avant commit (crochet `pre-commit` depuis février 2026) |
| **Données et artefacts disponibles** | ✅ **Conforme** | 345 artefacts JSON, corpus signés, documents de corpus dans le dépôt |
| **Suite de tests exécutable** | ✅ **Conforme** | 1 047 tests verts, vérifiés indépendamment pour cet ouvrage |
| **Reproductibilité des mesures clés** | ✅ **Conforme** | R² = 0,909139 reproduit bit-exactement le 8 septembre (porte G3) |
| **Auto-critique et mise à jour** | ✅ **Exceptionnel** | critique interne du 14 juillet ; refondation doctrinale de septembre |
| **Refus des résultats favorables non généralisables** | ✅ **Conforme** | loi moderne rejetée deux fois hors échantillon (0,030 puis 0,068) |

### E.2.2 Ce qui est partiel

| Exigence | Évaluation | Motif |
|---|---|---|
| **Validation sur données non utilisées pour la conception** | ⚠️ **Partiel** | hold-out gelé **seulement le 8 septembre 2026**, soit quatre mois après le résultat principal |
| **Absence de circularité** | ⚠️ **Partiel, non résolu** | le graphe est construit et annoté par le même chercheur ; l'annotation indépendante annoncée n'a jamais été faite |
| **Puissance statistique** | ⚠️ **Partiel** | analyse de puissance faite (n = 19-25 œuvres minimum) ; mais le résultat final porte sur 655 paires issues de 114 textes sélectionnés parmi 198 |
| **Contrôle des confusions** | ⚠️ **Partiel** | le facteur chronologique (Δyear) a été identifié comme dominant en avril ; il n'a jamais été neutralisé dans le résultat final |
| **Correction d'un rapport après découverte d'une erreur** | ⚠️ **Partiel** | les 7 paires auto-référentielles d'Aristote, découvertes le 24 mai, n'ont **pas** été retirées du rapport publié |
| **Justification a priori du modèle** | ⚠️ **Partiel** | α = 2/3 théorisé (KPZ) **après** la mesure, et le mécanisme reste indéterminé |

### E.2.3 Ce qui n'est pas conforme

| Exigence | Évaluation | Motif |
|---|---|---|
| **Jeu d'évaluation indépendant** | ❌ **Non conforme** | le résultat principal est obtenu après retrait de 42 % du corpus, par optimisation gloutonne sur le critère même qui mesure le résultat |
| **Test contre des modèles rivaux** | ❌ **Non conforme** | aucune forme fonctionnelle alternative n'a été testée sur le corpus §334 ; la mesure d'affinité montre que la relation est **affine**, non de puissance |
| **Annotation indépendante** | ❌ **Non conforme** | graphe mono-annoté ; aucun accord inter-annotateurs mesuré sur les données principales (le κ de Cohen n'a été calculé que sur une tâche d'annotation d'actes de langage) |
| **Stabilité du modèle** | ❌ **Non conforme** | ablation des primitives **jamais réalisée** malgré trois tentatives ; c'est la porte G2 |
| **Indépendance de l'instrument** | ❌ **Non conforme** | la loi H₀ dépend de l'outillage de signature (0,898 contre 0,089) — résultat établi par le projet lui-même |
| **Critère de sortie mesurable** | ❌ **Non conforme** | le critère actuel (fidélité générative sans copie) n'a **pas de seuil** ; le critère précédent (WER = 0) mesurait une recopie |
| **Corpus représentatif de l'universalité revendiquée** | ❌ **Non conforme** | le corpus est philosophique et majoritairement indo-européen ; les traditions orales sont cataloguées (210 œuvres) mais **4 ingérées** |

### E.2.4 Le seul élément qui rendrait le programme publiable en l'état

L'ouvrage doit être précis sur ce point, parce qu'il est le seul à offrir une voie praticable.

Le résultat du §193 — le **test de permutation des canaux** — a été reconnu comme solide par la
critique interne elle-même :

> « Le fait que les chemins *indirects* portent le signal cross-tradition (V_OPT : indirect ×20 vs
> direct) est un résultat empirique intéressant qui mérite une publication courte ciblée,
> indépendamment du reste. »

Ce résultat est :

- **réplicable** : le protocole est un test de permutation, standard et reproductible ;
- **prédictif** : il énonce que le **type** de relation documentée porte environ 70 % de la
  corrélation, contre la topologie ;
- **non circulaire en principe** : il compare deux hypothèses concurrentes (structure vs
  signification) sur le même graphe, plutôt que de valider le graphe contre lui-même ;
- **indépendant de α** : il ne dépend pas de l'exposant contesté.

**Une publication courte sur ce résultat unique, avec les limites déclarées, serait défendable.**
Toute publication incluant H₀ ne l'est pas, en l'état.

---

## E.3 Conditions de reproduction pour un tiers

Pour qu'un lecteur puisse refaire les mesures, les conditions suivantes doivent être réunies — et
l'ouvrage signale celles qui manquent.

| Condition | État |
|---|---|
| Dépôt accessible | ✅ `github.com/stephanedenis/Panini` + `PaniniResearch/Panini-Research` (privé) |
| Sous-modules épinglés | ✅ 15 sous-modules avec pointeurs |
| Environnement documenté | ✅ Python 3.13.14, `.venv` du hub, commande canonique `PYTHONPATH=src python -m pytest` |
| Corpus signé | ✅ `signed_corpus_v271/272/312/313.json` |
| Graphe officiel | ✅ `nipada_v334_graph_v35.json` |
| **Signatures archivées** | ✅ présentes — **et c'est la condition critique** : ce sont elles, et non un pipeline rejouable, qui reproduisent R² = 0,909139 |
| **Textes bruts du corpus** | ⚠️ 102/107 ; les 5 manquants bloquent la re-signature, donc l'ablation |
| **Scripts de mesure** | ⚠️ partiels : plusieurs scripts des §101-§134 sont absents ou archivés |
| **Métriques de 2025** | ❌ classées « non vérifiées par défaut » par le projet lui-même, jamais recontrôlées |

### E.3.1 La commande de reproduction de la mesure principale

```bash
# Dans le sous-module research/
PYTHONPATH=src python -c "
import json
from pathlib import Path
d = json.loads(Path('nipada/falsification/nipada_v334_revalidation_v35.json').read_text())
r = d['results']
print('a  :', r['r2_334a_intra_tradition'], r['n_334a'])
print('b  :', r['r2_334b_ref_tradition'], r['n_334b'])
print('c  :', r['r2_334c_intra_refs'],       r['n_334c'])
print('tot:', r['r2_334_total'],             r['n_334_total'])
print('verdict:', d['decision'], d['delta_vs_baseline'])
"
# Attendu : 0.886587/459 · 0.901374/180 · 0.323987/16 · 0.909139/655 · ACCEPTÉ 0.0109
```

### E.3.2 La commande de vérification de la suite de tests

```bash
# Dans le sous-module research/, avec l'environnement du hub
PYTHONPATH=src ../.venv/bin/python -m pytest tests/ -q
# Attendu (13 septembre 2026) : 1047 passed, 14 skipped
```

---

## E.4 Nature épistémique des affirmations de cet ouvrage

Pour que le lecteur sache ce qu'il lit, voici les niveaux de certitude employés.

| Niveau | Signification | Marque |
|---|---|---|
| **Mesuré (par l'ouvrage)** | l'ouvrage a exécuté ou compté lui-même | « vérifié pour cet ouvrage » |
| **Mesuré (par le projet, artefact disponible)** | la mesure existe sous forme de fichier | renvoi à l'artefact |
| **Mesuré (par le projet, journal seulement)** | la mesure est attestée par un journal sans artefact | renvoi `fichier:ligne` |
| **Affirmé par un document de doctrine** | énoncé doctrinal, non mesuré | « le projet affirme » |
| **Conjecturé** | présenté comme hypothèse | `[Ca]` |
| **Indéterminé** | test non conclusif | `[In]` |
| **Contredit** | deux sources incompatibles | `(?)` ou renvoi à l'Annexe F |

**Aucune affirmation de l'ouvrage ne relève de la simple opinion de son rédacteur.** Les
appréciations — notamment le jugement porté sur le caractère « réussi » ou « manqué » d'une
démarche — sont explicitement présentées comme des appréciations et regroupées en fin de chapitre
ou en Annexe G.
