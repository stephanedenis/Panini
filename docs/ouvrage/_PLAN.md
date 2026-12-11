# Ouvrage de référence — Panini, théories d'un projet (2025-2026)

**État : livré.** 36 fichiers, ≈ 123 800 mots, 10 118 lignes.

Le point d'entrée est [`README.md`](README.md).

---

## Ce qui a été produit

| Partie | Fichiers | Mots |
|---|---|---|
| Appareil liminaire | 3 | 3 000 |
| Partie I — Les fondations (sept. 2025 – avr. 2026) | 3 | 7 600 |
| Partie II — La construction d'un noyau d'atomes (22 avr. – 1ᵉʳ mai 2026) | 4 | 11 300 |
| Partie III — Le graphe, la mesure et la falsification (2 – 31 mai 2026) | 4 | 8 800 |
| Partie IV — La rupture et le désaccord (juin – juil. 2026) | 4 | 8 400 |
| Partie V — Le noyau (août – sept. 2026) | 7 | 16 400 |
| Annexes A-G, bibliographie, index | 10 | 68 300 |
| **Total** | **36** | **≈ 123 800** |

---

## Méthode

**Passe 1 — inventaire.** 172 fichiers de journal (266 375 lignes) et 65 documents de doctrine
(14 369 lignes), soit 237 fichiers et 280 744 lignes.

**Passe 2 — extraction.** Dépouillement intégral par **16 fiches structurées** (`_staging/fiches/`,
≈ 700 Ko), avec citations `fichier:ligne` systématiques. Les fiches sont conservées : elles
constituent la traçabilité de l'ouvrage.

**Passe 3 — vérification indépendante.** Onze vérifications conduites hors du récit des journaux :

| # | Vérification | Résultat |
|---|---|---|
| 1 | Relecture des 65 fichiers de revalidation → courbe des R² | 3 divergences structurelles détectées |
| 2 | Comptage des nœuds et arêtes de `nipada_v334_graph_v35.json` | 1 753 / 19 967 — conforme |
| 3 | Lecture de `nipada_v334_revalidation_v35.json` | R² = 0,909139, 655 paires — conforme |
| 4 | Lecture du code du noyau formel | 27 modules, ≈ 13 474 lignes |
| 5 | **Exécution de la suite de tests** | **1 047 passent, 14 ignorés, 0 échec** |
| 6 | Comptage des commits | 641 (hub), 1 362 (`research`) |
| 7 | Structure de `…v237-fusion.json` | le R² 0,8309 porte sur 6 textes / 10 paires |
| 8 | Recherche plein texte d'auteurs (Austin, Searle, Fillmore…) | absences **vérifiées** |
| 9 | Arithmétique de l'opérateur ⊗ | factorisation affichée **fausse** |
| 10 | « 210 tient sur un byte et demi » | **faux** |
| 11 | « 21 ≡ 3 (mod 4) » | **faux** |

**Passe 4 — rédaction.** Chronologie en corps de texte ; tout l'appareil technique en annexes.

---

## Conventions

**Taxonomie des verdicts** (appliquée uniformément) :
`[Ac]` Accepté · `[Re]` Rejeté · `[Né]` Neutre · `[Fa]` Falsifié · `[Rét]` Rétrogradé ·
`[Ca]` Candidat · `[In]` Indéterminé · `[Ab]` Abandonné.

**Règle de primauté** : l'artefact l'emporte sur le journal ; le code l'emporte sur la doctrine.
Chaque écart constaté est consigné en Annexe F au lieu d'être arbitré silencieusement.

**Rubriques fixes de fin de chapitre** : *Théories entrées* · *Théories sorties* ·
*Ce qui n'est pas établi*.

---

## Les six résultats centraux

1. **H₀ dépend de son instrument** : R² = 0,898 (signatures archivées) contre **0,089** (pipeline
   actuel), sur les mêmes 234 paires.
2. **Le résultat principal est obtenu après retrait de 42 % du corpus**, par optimisation gloutonne
   sur le critère qui le mesure (8 800 → 655 paires).
3. **Le projet avait interdit cette pratique par écrit** deux semaines plus tôt (« pas de
   cherry-picking »).
4. **La circularité graphe ↔ signature a été reconnue six fois et jamais traitée.**
5. **Aucun candidat d'atome, de métrique ou de loi n'est confirmé** : 2 infirmés, 7 indéterminés,
   3 bloqués. L'ablation (porte G2) est bloquée par 5 fichiers manquants.
6. **Le noyau formel est l'objet le plus solide** : 27 modules, 3 vérificateurs indépendants,
   27 certitudes, **1 047 tests verts vérifiés** — mais sonorité corrigée 7 fois en deux jours.

---

## Dossier de traçabilité

- `_staging/README.md` — gabarit imposé des fiches et règles de fidélité
- `_staging/fiches/` — les 16 fiches d'extraction (S1 à S16)
- `_staging/synthese/` — agrégats intermédiaires

---

## Reste à faire, si l'ouvrage doit être poursuivi

- **Annexe A** : l'inventaire est mesuré mais sa section A.4 (chronologie consolidée) mériterait
  d'être allégée — le fichier pèse 13 200 mots.
- **Index** : les renvois désignent les fichiers, non les sections. Une seconde passe pourrait
  ajouter les numéros de section pour les entrées les plus fréquentes.
- **Annexe B** : à vérifier entrée par entrée si l'ouvrage doit être publié ; le registre a été
  construit par fusion des 16 fiches et son comptage (§B.11) n'a pas été recontrôlé à la main.
- **Le fichier `2026-09-10.md`** place son « état de fin de session » au milieu du document :
  l'ouvrage a utilisé l'état vérifié par exécution, mais une relecture de cette période au-delà du
  §« preuve de concept » pourrait révéler des jalons postérieurs au 13 septembre.
