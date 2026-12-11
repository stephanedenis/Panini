# Formation — le noyau mathématique de Panini

Un notebook qui **construit** le noyau de vérification, de la substitution jusqu'à
la complétude de ℝ, et qui fait tourner chaque affirmation.

| Fichier | Rôle |
|---|---|
| `FORMATION_NOYAU_MATHEMATIQUE.ipynb` | le notebook (exécuté, sorties incluses) |
| `FORMATION_NOYAU_MATHEMATIQUE.html` | la même chose en lecture seule |
| `verifier_notebook.py` | rejoue toutes les cellules en mode script, sans Jupyter |

## Ce que le notebook contient

| Partie | Contenu | Prérequis |
|---|---|---|
| 1 | le noyau minimal (~150 lignes, autonome) : `eval`, `conv`, `check`, le piège de la substitution | aucun |
| 2 | ℕ : calculer ≠ juger ≠ démontrer ; les 20 lois re-vérifiées ; la tactique d'anneau | dépôt |
| 3 | la réflexion : preuves courtes, et le bogue de noyau qu'elle a révélé | dépôt |
| 4 | ℤ, ℚ : la hiérarchie algébrique **en setoïde** (pas de quotient) | dépôt |
| 5 | ℝ : coupures de Dedekind, la complétude comme **théorème**, l'existential imprédicatif | dépôt |
| 6 | extraction : un théorème est un programme | dépôt |
| 7 | les négatifs : ce que le noyau ne fait pas (et pourquoi c'est documenté) | aucun |
| 8 | exercices (écrire dans les formes du noyau) + auto-test | — |

## Durée

Environ **3 minutes** de calcul pour les 45 cellules, dont ~2 minutes pour les
parties 4-5 (chaque cellule concernée est marquée ⏳ et peut être sautée) :

| Cellules | Temps |
|---|---|
| partie 1 (noyau autonome) | < 1 s |
| parties 2-3 (noyau du dépôt, réflexion) | ~19 s |
| partie 4 (ℤ : 7 s, ℚ : 41 s) | ~50 s |
| partie 5 (ℝ) | ~85 s |
| parties 6-8 | < 1 s |

## Deux modes d'exécution

**Mode dépôt** — les parties 2 à 8 vérifient le noyau réel
(`research/src/nipada/formalkernel/`). Il faut que le notebook trouve le dépôt :
il cherche `PANINI_RESEARCH_PATH`, puis `./research`, puis `../research`, sinon il
clone `Panini-Research`.

```bash
# depuis la racine du dépôt Panini (le sous-module research/ est présent)
jupyter lab notebooks/formation/FORMATION_NOYAU_MATHEMATIQUE.ipynb

# ou, sans Jupyter :
python3 notebooks/formation/verifier_notebook.py
```

**Mode autonome** — partie 1 (et les exercices) garantie partout : le noyau
minimal est embarqué dans le notebook, sans aucune dépendance. C'est le mode que
vous obtenez si le clonage échoue.

### Sur Google Colab

Le notebook **s'exécute tel quel** sur Colab (upload ou ouverture depuis GitHub) :
la partie 1 marche immédiatement. Pour les parties 2 à 8, le sous-dépôt
`Panini-Research` est privé, il faut donc fournir un jeton :

1. fabriquez un jeton GitHub (scope `repo`) ;
2. dans Colab : icône 🔑 *Secrets* → nom `GITHUB_TOKEN` → valeur le jeton ;
3. relancez la cellule de la section **2.2** (le clonage sera authentifié).

Le notebook n'a besoin d'aucun autre paquet que la bibliothèque standard Python.

## Comment le lire

L'ordre compte. Les trois idées à retenir, dans cet ordre :

1. **Un noyau ne devine pas.** `conv` ne compare pas, elle calcule. `refl(a)` ne
   type que si les deux extrémités se réduisent au même terme.
2. **Calculer ≠ juger ≠ démontrer.** `add 2 3 ≡ 5` est un calcul ; `∀x y. x+y = y+x`
   est un théorème. Aucun nombre d'exemples ne remplace la preuve.
3. **Setoïde, pas quotient.** ℤ = ℕ×ℕ et ℚ = ℤ×ℕ *sans* quotient : l'égalité est
   une relation explicite, et chaque loi algébrique devient un théorème vérifié.

## Le socle de référence

| Document | Contenu |
|---|---|
| `CONTEXTE-IA.md` | normatif : ce qui est décidé, ce qui est interdit |
| `research/philosophy-theory/VISION_TECHNIQUE_NOYAU_v1.0.md` | la vision technique |
| `research/philosophy-theory/ROADMAP_NOYAU_v1.0.md` | l'état livré, jalon par jalon, négatifs inclus |
| `research/src/nipada/formalkernel/cic.py` | la spec ET l'implémentation de référence |
| `research/tests/formal/` | la vérité exécutable (30 fichiers) |
