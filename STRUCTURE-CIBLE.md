# Structure cible — proposition de refonte des dépôts

**Date** : 2026-12-11
**Statut** : **proposition**. Rien n'est déplacé tant que les décisions §7 ne sont pas prises.
**Objet** : équilibrer la charge de contexte par dépôt, et rendre les chantiers parallèles.

---

## 0. Le diagnostic, en chiffres

| Dépôt | Fichiers suivis | Markdown | Disque | Part non-code |
|---|---:|---:|---:|---:|
| `research` (Panini-Research) | **74 708** | 3 394 | 25 Go | **96 %** — `archives/` 44 063, `nipada/encyclopedia/` 18 608, `tech/node/` 5 888, `data/` 2 903 |
| `Qtrinet` (drave) | **5 380** | 2 847 | 334 Go | **70 %** — `reports/` 2 588, `journal/` 1 189 |
| `Panini` (hôte) | **4 645** | 353 | 21 Go | **90 %** — `legacy/` 3 615, `data/` 443, `corpus/` 140 |
| `Panini-FS` | 697 | 241 | 115 Go | artefacts et sauvegardes |
| `OntoWave` | 81 | 41 | 4,5 Mo | sain |
| `nipada-public` | 4 (`origin/main`) | 1 | 3,4 Mo | sous-alimenté |
| 10 submodules dormants | 5 à 27 chacun | 1 | — | coquilles de 2025 |

**Le constat qui commande tout le reste** : les fichiers d'entrée sont déjà légers — `research/AGENTS.md` 47 lignes, `Qtrinet/AGENTS.md` 108, `Panini/AGENTS.md` 163. Le problème n'est pas l'entrée, c'est la **surface de découverte** : 85 430 fichiers suivis, dont ~80 000 d'historique ou de données. Un agent qui cherche, globbe ou grep se noie avant d'avoir lu une règle.

---

## 1. Sept principes

1. **Un dépôt = une responsabilité = un cycle de test.**
2. **Un dépôt actif ≤ 1 500 fichiers suivis, ≤ 30 markdown actifs, un `AGENTS.md` ≤ 120 lignes.**
3. **L'archive ne se clone pas.** Elle vit dans un dépôt dédié, exclu du bootstrap.
4. **La donnée n'entre pas dans le code** : manifeste + hash + script de reconstruction.
5. **Les interfaces sont des specs versionnées**, pas des submodules.
6. **Public et privé sont des dépôts**, pas des branches.
7. **Aucun document périmé dans un dépôt actif** — il part à l'archive.

---

## 2. Les dépôts

### 2.1 Actifs — neuf dépôts

| Dépôt | Rôle | Contenu | Fichiers (cible) | Entrée |
|---|---|---|---:|---|
| **`Panini`** (élagué) | **spec et coordination** | `CONTEXTE-IA`, `PHILOSOPHIE`, `ECOSYSTEME`, `AGENTS`, `DECISIONS.md`, `repos.yaml`, `STRUCTURE-CIBLE.md` | ≈ 15 | 1 100 lignes (une fois) |
| **`Panini-Kernel`** | **noyau formel** | `formalkernel/`, `tests/formal/`, `docs/noyau/`, extraction et réflexion | ≈ 300 | AGENTS 100 |
| **`Nipada-Lab`** | **couche descriptive (code)** | moteur encyclopédique, graphe, hypothèses, DTP, grammaire d'exploitation, ingestion | ≈ 1 200 | AGENTS 100 |
| **`Panini-FS`** | **codec** | dictionnaire, patchs, fermeture, format d'archive, boucle de versionnement | ≈ 400 | AGENTS 100 |
| **`Drave`** | **hôte** | flux d'événements, chargement de modules, MoE, client du registre de faits | ≈ 300 | AGENTS 110 |
| **`Drave-Spec`** | **ABI de l'écosystème** | format natif, certificat de fait, format d'archive | ≈ 15 | 300 lignes |
| **`OntoWave`** | **affichage** | sémantique et neuronal | ≈ 80 | AGENTS 60 |
| **`Nipada-Public`** | **release publique du savoir** | dictionnaire public, encyclopédie publique, spécifications | ≈ 50 + données | AGENTS 60 |
| **`Panini-Hub`** | **orchestration** (si elle survit) | `panini_engine`, cloud, GitHub sync | ≈ 50 | AGENTS 60 |

### 2.2 Privé — un motif, pas un dépôt

`Nipada-Private-<projet>` : **fork** de `Nipada-Public` pour le savoir confidentiel.
Synchronisation : `public → privé = merge` ; `privé → public = cherry-pick curaté, jamais merge`.

### 2.3 Archives — deux dépôts, jamais clonés par défaut

| Dépôt | Contenu | Volume |
|---|---|---:|
| **`Panini-Archive`** | `research/archives/` (44 063), `docs/ouvrage/`, journaux, `legacy/` (3 615), `tech/node/` (5 888), vieux docs | ≈ 55 000 |
| **`Drave-Archive`** | `journal/` (1 189), `reports/` (2 588), sprints | ≈ 3 800 |

### 2.4 Données — un store, pas un dépôt

| Source | Volume | Sort |
|---|---:|---|
| `Qtrinet/data` + `work` | 331 Go | store objet + manifeste |
| `Panini-FS/artifacts`, `cloud_backup` | 115 Go | store objet + manifeste |
| `research/data` | 1,8 Go | store objet ou reconstruction |
| `nipada/encyclopedia` (18 608 fichiers) | — | `Nipada-Public` + store |

Règle : **un chemin de données est un manifeste** (`sha256`, taille, recette de reconstruction). Jamais un dossier suivi par git.

---

## 3. Ce qui circule — les trois contrats

| Contrat | Dépôt | Ce qu'il fixe |
|---|---|---|
| **Spec** | `Panini` | les décisions, le vocabulaire, la carte, le routage |
| **ABI** | `Drave-Spec` | le format natif, le **certificat de fait**, le format d'archive |
| **Release** | `Nipada-Public` | le savoir publiable, versionné |

Un changement d'interface se fait par **bump de version + entrée dans `DECISIONS.md`**. Jamais en silence.

---

## 4. Le budget de contexte

| Mode | Ce qu'on lit | Plafond |
|---|---|---:|
| **Exécution** | `AGENTS.md` (≤ 120) + le document routé (≤ 300) | **≈ 500 lignes** |
| **Fond** | `CONTEXTE-IA` (400) + `PHILOSOPHIE` (240) + `ECOSYSTEME` (430) | **≈ 1 100 lignes**, une fois |
| **Spec/ABI** | `Drave-Spec` (300) | ≈ 300 lignes |
| **Interdit** | archives, journaux, rapports, données | — |

Mesure automatique dans chaque dépôt : `git ls-files | wc -l` ≤ 1 500 ; `git ls-files '*.md' | wc -l` ≤ 30.

---

## 5. Parallélisme

Cinq chantiers **disjoints**, un dépôt chacun :

| Chantier | Dépôt | Cycle |
|---|---|---|
| Noyau (preuves, extraction, réflexion) | `Panini-Kernel` | tests longs (17–49 min) |
| Descriptif (encyclopédie, graphe, DTP) | `Nipada-Lab` | tests moyens |
| Hôte (flux, MoE, registre) | `Drave` | tests courts |
| Codec (dictionnaire, patchs, fermeture) | `Panini-FS` | tests courts |
| Affichage | `OntoWave` | tests front |

Deux chantiers ne se bloquent jamais : ils passent par les contrats (§3). **Pas de submodules** : un `repos.yaml` (nom, url, tag) et un `make bootstrap` composent l'écosystème.

---

## 6. Migration — sept phases, chacune réversible

| # | Phase | Durée | Geste | Risque |
|---|---|---|---|---|
| **0** | **La spec** | 1 j | **Poser** la spec dans `Panini` : `DECISIONS.md`, `repos.yaml`, pointeur de 5 lignes dans chaque dépôt. **Aucune suppression** à ce stade. | nul |
| **1** | **L'archive** | 3 j | Créer `Panini-Archive` et `Drave-Archive` ; y déplacer archives, journaux, rapports, `legacy/`, `tech/node/`. | faible |
| **2** | **Le noyau** | 1 sem | `git subtree split -P src/nipada/formalkernel` → `Panini-Kernel` ; `tests/formal/`, `docs/noyau/`. | moyen |
| **3** | **Nipada-Lab** | 1 sem | `git subtree split -P nipada` → `Nipada-Lab` ; l'encyclopédie part en données. | moyen |
| **4** | **L'hôte** | 3 j | `Panini` finalisé : spec + `repos.yaml` + `Panini-Hub` ; 15 submodules → manifeste ; 10 dormants → archive. | moyen |
| **5** | **La donnée** | 1 sem | 331 Go + 115 Go + 1,8 Go → store objet + manifestes + reconstruction. | élevé |
| **6** | **L'ABI** | 3 j | `Drave-Spec` : format natif, certificat de fait, format d'archive. | faible |
| **7** | **Le privé** | au besoin | `Nipada-Private-*` ; règle merge / cherry-pick. | faible |

`git subtree split` est **non destructif** : l'historique d'origine reste intact, les tags se recréent.

---

## 7. Décisions à valider

| # | Décision | Conséquence |
|---|---|---|
| **A** | **Dissoudre `research`** en `Panini-Kernel` + `Nipada-Lab` + archive | le plus gros gain de contexte (74 708 → ≈ 1 500) |
| **B** | **Sortir la donnée du git** : store objet, manifeste, reconstruction | 446 Go hors des clones |
| **C** | **Archiver les 10 submodules dormants** | −15 pointeurs, −150 fichiers de coquilles |
| **D** | **Repurposer `Panini` en spec** (même dépôt, même nom) | préserve l'identité et l'historique |
| **E** | **Remplacer les submodules par `repos.yaml`** | un seul geste de bootstrap, plus de pins cassés |
| **F** | **Confirmer les noms** (`Panini-Kernel`, `Nipada-Lab`, `Drave-Spec`, …) | les URLs publiques en dépendent |

---

## 8. Risques et garde-fous

- **Perte d'historique** → `git subtree split`, jamais `filter-repo` sur l'original ; tags recréés et vérifiés.
- **Divergence des forks** → contrats versionnés (§3) + `DECISIONS.md`.
- **Migration qui s'éternise** → chaque phase est indépendante et réversible ; on s'arrête après la phase 1 si besoin.
- **Le piège de la multiplication** → créer douze dépôts, c'est créer douze contextes. Le garde-fou est le plafond de 120 lignes d'`AGENTS.md` et de 30 markdown actifs : un dépôt qui dépasse n'a pas le droit d'exister sous cette forme.

---

## 9. Avant / après

| | Aujourd'hui | Cible |
|---|---:|---:|
| Fichiers suivis dans les dépôts actifs | **85 430** | **≈ 2 000** |
| Markdown actifs | ≈ 6 900 | **≤ 250** |
| Disque des clones actifs | ≈ 495 Go | **≈ 5 Go** |
| Dépôts clonés par défaut | 15 submodules + 6 | **9** |
| Temps de découverte d'un agent | noyé dans 80 000 fichiers | **≤ 500 lignes lues** |

---

*Proposition. Toute décision prise ici entre dans `DECISIONS.md` avec sa date et sa raison.*
