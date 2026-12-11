# Index des archives — le contenu retiré reste dans git

**Date** : 2026-12-11
**Principe** : rien n'est dupliqué, aucun dépôt d'archive n'est créé. Le contenu retiré du working
tree reste dans l'**historique git** ; ce fichier donne le **tag**, le **chemin** et la **commande**
pour le retrouver.

---

## 0. Préalable — ce qui n'est pas encore dans git

« Tout est en git » n'est vrai que pour le contenu **suivi**. Cinq ensembles du dépôt `Panini` sont
aujourd'hui **non suivis** : les retirer les perdrait.

| Ensemble | Fichiers | État | Geste préalable |
|---|---:|---|---|
| `docs/ouvrage/` | 42 | **non suivi** | committer, puis tag + retrait |
| `notebooks/formation/` | 4 | **non suivi** | committer, puis tag + retrait |
| `signwriting-bloc-complet.png` | 1 | **non suivi** | committer, puis tag + retrait |
| `signwriting-mains.png` | 1 | **non suivi** | committer, puis tag + retrait |
| `signwriting-unicode-inventory.txt` | 1 | **non suivi** | committer, puis tag + retrait |

**Règle** : on ne retire que ce qui est dans un commit. Le tag est posé **après** ce commit.

---

## 1. Convention de tag

Avant tout retrait : `git tag archive-AAAA-MM-JJ` sur le dernier commit qui contient le contenu.
Le tag est poussé (`git push origin archive-AAAA-MM-JJ`) : il devient le point de retour explicite.

Le commit de retrait **nomme le tag** dans son message :

```
chore(archive): retire legacy/ du working tree — contenu au tag archive-2026-12-11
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

## 3. Inventaire — ce qui sort du working tree

### 3.1 `Panini`

| Ensemble | Chemin | Fichiers | Dans git | Sort |
|---|---|---:|---|---|
| Historique | `legacy/` | 3 615 | oui | tag + retrait |
| Archives d'index | `docs/archive/` | 88 | oui | tag + retrait |
| Journaux | `docs/journal-de-bord/` | 36 | oui | tag + retrait (garder l'année en cours) |
| Ouvrage | `docs/ouvrage/` | 42 | **non** | committer, puis tag + retrait |
| Formation | `notebooks/formation/` | 4 | **non** | committer, puis tag + retrait |
| Images | `signwriting-*` | 3 | **non** | committer, puis tag + retrait |
| Prototypes | `tech/`, `experiments/` | 3 | oui | trier avant de retirer |

### 3.2 `research` (Panini-Research)

| Ensemble | Chemin | Fichiers | Dans git | Sort |
|---|---|---:|---|---|
| Archives de sessions | `archives/` | **44 063** | oui | tag + retrait |
| Prototype Node | `tech/node/` | 5 888 | oui | tag + retrait |
| Temporaires | `temp/` | 141 | oui | tag + retrait |
| Encyclopédie | `nipada/encyclopedia/` | 18 608 | oui | **pas une archive** : release → `Nipada-Public` |

### 3.3 `Qtrinet` (Drave)

| Ensemble | Chemin | Fichiers | Dans git | Sort |
|---|---|---:|---|---|
| Journaux | `journal/` | 1 189 | oui | tag + retrait (garder le mois courant) |
| Rapports | `reports/` | 2 590 | oui | tag + retrait (garder les actifs) |
| Sprints | `sprints/` | 31 | oui | tag + retrait |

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

Le `README` de chaque dépôt documente le mode partiel comme défaut.

---

## 5. Vérification après retrait

```bash
# Le tag existe et contient bien l'ensemble annoncé
git ls-tree -r --name-only archive-2026-12-11 -- legacy | wc -l   # 3 615

# Le working tree ne le contient plus
git ls-files legacy | wc -l                                        # 0

# La récupération fonctionne
git checkout archive-2026-12-11 -- legacy && ls legacy | head -3
```

---

*Index tenu à jour à chaque retrait. Une ligne sans tag n'est pas une archive.*
