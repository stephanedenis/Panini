# Index des archives — le contenu retiré reste dans git

**Date** : 2026-12-11
**Principe** : rien n'est dupliqué, aucun dépôt d'archive n'est créé. Le contenu retiré du working
tree reste dans l'**historique git** ; ce fichier donne le **tag**, le **chemin** et la **commande**
pour le retrouver.

---

## 1. Convention de tag

Avant tout retrait : `git tag archive-AAAA-MM-JJ` sur le dernier commit qui contient le contenu.
Le tag est poussé (`git push origin archive-AAAA-MM-JJ`) : il devient le point de retour explicite.

Le commit de retrait **nomme le tag** dans son message :

```
chore(archive): retire legacy/ et docs/archive/ — contenu au tag archive-2026-12-11
```

---

## 2. Retrouver un contenu

| Besoin | Commande |
|---|---|
| Lister | `git ls-tree -r --name-only archive-2026-12-11 -- <chemin>` |
| Lire un fichier | `git show archive-2026-12-11:<chemin>` |
| Restaurer un dossier | `git checkout archive-2026-12-11 -- <chemin>` |
| Exporter | `git archive archive-2026-12-11 <chemin> -o <nom>.tar` |
| Chercher | `git grep <motif> archive-2026-12-11 -- <chemin>` |
| Vérifier le compte | `git ls-tree -r --name-only archive-2026-12-11 -- <chemin> \| wc -l` |

---

## 3. État d'exécution

### 3.1 `Panini` — **fait le 2026-12-11**, tag `archive-2026-12-11` (`1709e5dc`)

| Ensemble | Chemin | Fichiers | État |
|---|---|---:|---|
| Historique | `legacy/` | 3 615 | **retiré** |
| Archives d'index | `docs/archive/` | 88 | **retiré** |
| Ouvrage | `docs/ouvrage/` | 63 | **retiré** — 1 fichier conservé |
| Référence normative | `docs/ouvrage/FONDATION-UNIVERSEL-VS-ENCYCLOPEDIQUE.md` | 1 | **conservé** (cité par `CONTEXTE-IA.md` §9 et §11) |
| Journaux | `docs/journal-de-bord/` | 36 | **conservé** (année en cours) |
| Formation | `notebooks/formation/` | 4 | **conservé** (négligeable) |
| Images signwriting | `signwriting-*` | 3 | **conservé** (négligeable) |
| Prototypes | `tech/`, `experiments/` | 3 | à trier |

Total retiré : **3 766 fichiers**.

### 3.2 `research` (Panini-Research) — **fait et publié le 2026-12-11**

Tag `archive-2026-12-11` (`e10d695e6`), branche `chore/archive-2026-12-11` (poussée), commit de
retrait `e9b29bab5`, pointeur parent `Panini@9fb25faa`. 74 708 → **24 616** fichiers suivis.

| Ensemble | Chemin | Fichiers | État |
|---|---|---:|---|
| Archives de sessions | `archives/` | **44 063** | **retiré** |
| Prototype Node | `tech/node/` | 5 888 | **retiré** |
| Temporaires | `temp/` | 141 | **retiré** |
| Encyclopédie | `nipada/encyclopedia/` | 18 608 | **conservé** — release à faire vers `Nipada-Public` |

### 3.3 `Qtrinet` (Drave) — à faire

| Ensemble | Chemin | Fichiers | Sort |
|---|---|---:|---|
| Journaux | `journal/` | 1 189 | tag + retrait (garder le mois courant) |
| Rapports | `reports/` | 2 590 | tag + retrait (garder les actifs) |
| Sprints | `sprints/` | 31 | tag + retrait |

**En attente** : la branche `s/v7` porte un commit E40 déjà stagé par un autre flux. Le retrait
attendra que ce chantier soit committé, pour ne pas l'embarquer.

### 3.4 `Panini-FS`

| Ensemble | Volume | Dans git | Sort |
|---|---:|---|---|
| `artifacts/`, `cloud_backup/` | 115 Go | **non** (working tree) | **store**, pas archive |
| Historique | 56 Go | oui | **clone partiel obligatoire** |

---

## 4. Le clonage

`git clone --filter=blob:none <url>` — clone partiel : les blobs anciens sont récupérés à la
demande. C'est ce qui rend « tout est en git » tenable avec 56 Go d'historique côté `Panini-FS`.

| Mode | Clone | Accès à l'archive |
|---|---|---|
| Complet | lourd (56 Go pour FS) | hors ligne |
| Partiel (`blob:none`) | léger | en ligne, à la demande |

---

## 5. Vérification (exemple exécuté)

```bash
git ls-tree -r --name-only archive-2026-12-11 -- legacy | wc -l   # 3 615
git ls-files legacy | wc -l                                        # 0
git ls-tree -r --name-only archive-2026-12-11 -- docs/ouvrage | wc -l  # 64
git ls-files docs/ouvrage | wc -l                                  # 1
```

---

*Index tenu à jour à chaque retrait. Une ligne sans tag n'est pas une archive.*
