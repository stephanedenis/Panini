# Panini — noyau formel et sémantique computationnelle

[![Python](https://img.shields.io/badge/Python-3.13-green)](pyproject.toml)
[![Noyau](https://img.shields.io/badge/Noyau-CIC--lite_·_ℝ_localisé-blue)](research/docs/noyau/J4_CATALOGUE.md)
[![Licence](https://img.shields.io/badge/Licence-Voir_LICENSE-lightgrey)](LICENSE)

> Ce README décrit l'état **réel** du projet. Les chiffres vivent dans les rapports
> (`research/docs/noyau/VALIDATIONS.md`, `docs/journal-de-bord/`) — pas ici : un
> README qui vieillit ment.

## 1. Ce qu'est Panini

Deux niveaux, une seule discipline : **ce qui est affirmé doit être prouvé ou mesuré**.

- **Le noyau** — un système formel (CIC-lite en Python) qui *infère* et ne décrit jamais :
  termes, types dépendants, tactiques, et les **fondations mathématiques** (ℝ localisé par
  coupures de Dedekind). Ses certitudes sont des **théorèmes clos, vérifiés par la machine**.
- **NIPADA** — la couche *descriptive* : le tissu computationnel (graphe, dhātus, DTP),
  l'encyclopédie, les corpus, les lexiques candidats, les hypothèses et leurs degrés.
  Elle **décrit** ce que le noyau ne peut pas inférer.

**NIPADA (produit) = noyau + couche descriptive.** Vision et vocabulaire figé :
`research/philosophy-theory/DOCUMENT_DE_CONTEXTE_v3.0.md` et
`research/docs/ARCHITECTURE_NOYAU_NIPADA_v2.0.md` (sources uniques, pas de copies).

## 2. Les axes de recherche

| Axe | Objet | Où | État |
|---|---|---|---|
| **Noyau formel (J4)** | ℝ localisé : ordre, corps, distance, complétude | `research/src/nipada/formalkernel/` | **actif** — ~35 400 lignes, théorèmes vérifiés |
| **NIPADA** | moteur de sémantique computationnelle (graphe, dhātus, DTP) | `research/src/nipada/` | **actif** |
| **Linguistique** | 14 atomes (V14), universaux, généalogie des langues | `research/philosophy-theory/`, `research/data/` | **actif** |
| **Corpus & ingestion** | Gutenberg, UDHR, Wikipedia — multi-langues | `research/data/`, `corpus/` | **actif** |
| **Philosophie & théorie** | épistémologie du noyau, Ł3, cadres théoriques | `research/philosophy-theory/` | **actif** |
| **Moteur d'inférence (Drave)** | flots de données, AER, modèles décomposables | dépôt [`drave`](https://github.com/stephanedenis/drave) (`../Qtrinet/`) | **actif, projet lié** |
| **Infrastructure** | colab/cloud, FPGA, attribution, visualisation (OntoWave) | `modules/`, `research/panini-fs/` | selon chantier |

## 3. Le noyau formel — le cœur du projet

C'est le chantier le plus lourd et le plus vérifiable : un **assistant de preuve** minimal
(Python, sans dépendance) et ses mathématiques.

**Ce qui est prouvé à ce jour** (chaque énoncé est re-vérifié par le noyau, souvent sur
plusieurs niveaux : kit léger, chaîne réelle, validation lourde de plusieurs heures) :

| Domaine | Acquis |
|---|---|
| **ℝ localisé** | `ℝ = Σ x:ℝ. located x` par coupures de Dedekind ; ordre total, `+`, `−`, `\|·\|`, `·`, `sup` |
| **Corps** | multiplication définie par encadrements rationnels (**sans cas de signe** : le signe n'est pas décidable) ; `x·0 ⊆ 0`, `x·1 ⊆ x` ; **inverse des positifs** et **`x·x⁻¹ ≃ 1`** |
| **Ordre** | trichotomie constructive, antisymétrie, compatibilités, monotonies |
| **Métrique** | distance `d`, inégalité triangulaire, axiome `d(x,y) ≃ 0 ⟺ x ≃ y`, **isométrie de translation**, `d ≥ 0` |
| **Localisation** | close par `+` et `−` (`add_cut_located`, `reel_loc_add_located`) |
| **Complétude** | sup, Archimédien, complétude des coupures |

**Infrastructure de vérification** (ce qui rend le rythme tenable) :

- **cache de noyau** — un noyau ℝ complet (1 h 25 de construction) se recharge en **0,23 s** ;
- **tactique ℚ** — les lemmes d'ordre passent de 3 min à **1 s** ;
- **orchestrateur** `scripts/noyau/valider.py` et **tableau de bord** `scripts/noyau/etat.py`.

Catalogue des théorèmes : [`research/docs/noyau/J4_CATALOGUE.md`](research/docs/noyau/J4_CATALOGUE.md)
· Passation : [`research/docs/noyau/J4_PASSATION.md`](research/docs/noyau/J4_PASSATION.md)
· Statut des chantiers : [`research/docs/noyau/CHANTIERS.md`](research/docs/noyau/CHANTIERS.md)

## 4. NIPADA — le produit

Moteur de sémantique computationnelle **NP-complet** : le graphe est le tissu computationnel,
les **dhātus** sont les instructions, le **SAT-solver** est le processeur. Le produit
principal est le **pipeline DTP** (décomposition → synthèse de programme → exécution →
reconstruction du texte).

Spécification et API : [`research/src/nipada/api/`](research/src/nipada/api/)
· Démonstrations : [`research/docs/DEMO_NIPADA_UDHR_Article1_COMPARAISON.md`](research/docs/DEMO_NIPADA_UDHR_Article1_COMPARAISON.md)

## 5. La linguistique — les 14 atomes et la généalogie

**V14** : 14 atomes sémantiques couvrent les 6 modes d'expression (texte, formule,
diagramme, code, chimie, biologie). Ils sont l'**hypothèse de travail** du noyau, pas un
dogme : leur suffisance est testée, pas proclamée.

**Avertissement méthodologique** (à transmettre à quiconque mesure des similarités) : la
signature lexicale capte **l'époque** (β ≈ +0,138) bien plus que la **filiation**
(β ≈ +0,049). Tout test de **style** doit contrôler la date ; tout test de **famille** doit
contrôler la surface (écriture, époque, domaine). Une similarité de surface n'est pas une
preuve de parenté — c'est une hypothèse.

## 6. Drave — le pendant statistique

> Carte à jour des projets, statuts et flux : [`ECOSYSTEME.md`](ECOSYSTEME.md).

**Drave** ([`github.com/stephanedenis/drave`](https://github.com/stephanedenis/drave),
checkout local `../Qtrinet/`) est un **moteur d'inférence centré sur les flots de données** :
les activations d'un réseau sont des **faits** (« le neurone 2 539 de la couche 23 a valu
27,8 ») regroupés en **listes valuées poussées** vers leurs lecteurs (AER des architectures
neuromorphiques). Conséquence : le coût du calcul devient proportionnel à l'**activité**,
pas à la taille du modèle ; le modèle devient **décomposable**, **répartissable** et
**observable** (rejouable, comparable).

**Le lien, tel que les deux projets le formulent** (source : `Qtrinet/docs/methode/panini-nipada.md`) :

> Panini et NIPADA poursuivent le **même objectif par une approche complémentaire** :
> Panini décompose le texte en 14 atomes sémantiques, NIPADA le fait tourner comme un tissu
> computationnel — **algébrique, là où Drave est statistique**. Ils tiennent le système
> linguistique et généralisent une généalogie des langues, dialectes et styles.

*Citation de Drave. Dans `CONTEXTE-IA.md` §6, les 14 atomes sont des **candidats** de la couche
descriptive, pas une fondation — la formulation ci-dessus ne doit pas être lue comme un acquis.*

Concrètement :

| Panini / NIPADA apporte | Drave apporte en retour |
|---|---|
| la **théorie** : atomes, universaux, généalogie des langues | les **mesures** : retrieval inter-langues, alignement sur les familles Glottolog |
| les **corpus** multilingues (Gutenberg, UDHR) et leur découpage | la **face statistique** de la comparaison, chiffrée et reproductible |
| le **noyau formel** (ce qui est prouvé) | le **moteur d'exécution** (flots, AER, matériel hétérogène) |

Règle de fonctionnement côté Drave : **à chaque cycle**, lire ce que Panini/NIPADA ont
publié (docs, journaux, `git log`) et confronter — la théorie va dans leur
`docs/genealogie-des-langues.md`, **jamais les chiffres** (qui restent dans `reports/`).

## 7. Écosystème et dépôts

Panini est un **dépôt hôte** : le laboratoire vit dans le submodule `research`, et les
composants d'infrastructure sont des submodules (`modules/`). **Statut réel de chaque submodule
(actif / dormant) : [`ECOSYSTEME.md`](ECOSYSTEME.md) §2** — la liste ci-dessous ne dit que le rôle.

| Submodule | Rôle |
|---|---|
| `research/` | **laboratoire** : noyau formel, NIPADA, corpus, philosophie |
| `modules/core/filesystem` | interface de virtualisation + stockage atomique (Panini-FS) — en attente |
| `modules/core/semantic` | noyau sémantique (dormant) |
| `modules/core/knowledge` | miroir de l'encyclopédie (nipada-public) — gelé |
| `modules/ontowave` | affichage sémantique et neuronal (OntoWave) — en attente |
| `modules/orchestration/{cloud,execution,colab}` | orchestration et exécution |
| `modules/reactive/ultra-reactive` | couche réactive |
| `modules/data/{ingestion,attribution}` | ingestion, registre d'attribution |
| `modules/missions/autonomous` | missions autonomes |
| `modules/publication/engine`, `modules/shared/speckit` | publication, spécifications |
| `copilotage/` | règles, directives et journaux d'agents (**ne jamais déplacer**) |

## 8. Structure du dépôt

```
Panini/
├── research/          # LABORATOIRE (submodule) : noyau formel, NIPADA, corpus
├── modules/           # composants d'infrastructure (submodules)
├── copilotage/        # règles et journaux d'agents
├── src/               # code de l'hôte (panini_engine, cloud, github_sync)
├── docs/              # documentation, architecture, journaux
├── corpus/ data/      # corpus et données
├── notebooks/         # exploration
├── experiments/ tech/ # prototypes
└── scripts/ tools/    # outillage
```

> `legacy/`, `docs/ouvrage/` et `docs/archive/` ont été **archivés** le 2026-12-11 : retirés du
> working tree, conservés dans l'historique au tag `archive-2026-12-11`. Voir [`ARCHIVE.md`](ARCHIVE.md).

## 9. Démarrage rapide

```bash
git clone --recursive https://github.com/stephanedenis/Panini.git
cd Panini

# Environnement Python
python3.13 -m venv .venv
source .venv/bin/activate
pip install -e .

# Le laboratoire
cd research
PYTHONPATH=src .venv313/bin/python -m pytest tests/formal -q   # noyau formel
python3 scripts/noyau/etat.py                                  # état des chantiers
```

## 10. Documentation

- [**Carte des projets**](ECOSYSTEME.md) — Panini ↔ Drave, statuts, flux
- [**Routage agents**](AGENTS.md) — quelle tâche lit quel document
- [**Index de la documentation**](docs/index.md)
- [**Journal de bord**](docs/journal-de-bord/) — décisions datées, y compris les corrections
- [**Noyau : catalogue des théorèmes**](research/docs/noyau/J4_CATALOGUE.md) · [**validations**](research/docs/noyau/VALIDATIONS.md) · [**chantiers**](research/docs/noyau/CHANTIERS.md)
- [**Cadres théoriques**](research/docs/CADRES_THEORIQUES_ET_IDEES_ORIGINALES.md) · [**critique interne**](research/docs/CRITIQUE_NIPADA_2026-07-14.md)
- [**`CONTEXTE-IA.md`**](CONTEXTE-IA.md) — contexte normatif · [**`PHILOSOPHIE.md`**](PHILOSOPHIE.md)
- `research/AGENTS.md` — routage pour les agents (léger, par tâche)
- *Archive* : [`docs/ARCHITECTURE_REAL_6PROJECTS.md`](docs/ARCHITECTURE_REAL_6PROJECTS.md) (2025, remplacé)

## 11. Conventions de travail

1. **Prouver ou mesurer** — aucun théorème n'entre dans le noyau sans passer `k.verify` ;
   aucune affirmation de performance sans le chiffre et son dispositif.
2. **Corriger publiquement** — les énoncés faux sont documentés (il y en a eu plusieurs :
   `mul_cut_mono_l`, `qmul_mono_nonneg_l` strict, la définition « naturelle » de l'inverse).
   Un projet qui cache ses erreurs ne se vérifie plus.
3. **Les chiffres dans les rapports**, pas dans les README.
4. **Journaux datés** : vérifier `date '+%Y-%m-%d'` avant d'écrire dans `docs/journal-de-bord/`.
5. **Pas d'ASCII art** : diagrammes Mermaid/Kroki ou SVG externalisé.

## Contact

- **Issues** : [GitHub Issues](https://github.com/stephanedenis/Panini/issues)
- **Discussions** : [GitHub Discussions](https://github.com/stephanedenis/Panini/discussions)

## Licence

Voir [LICENSE](LICENSE).

---

**Panini** — noyau formel et sémantique computationnelle · état au 2026-10-22
