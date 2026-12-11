# Instructions Copilot — Projet Panini

> ## ⚠️ AVANT TOUTE INTERVENTION — LIRE LE CONTEXTE NORMATIF
>
> **Lire `/CONTEXTE-IA.md` en entier, puis `/PHILOSOPHIE.md`.** Le premier est **normatif** : il
> dit ce qui est décidé, ce qui est interdit, et comment trancher. Le second énonce la finalité.
>
> Ce fichier-ci est **opérationnel** (structure, commandes, journal) et ne fait pas autorité sur les
> décisions de fond. En cas de contradiction avec `/CONTEXTE-IA.md`, c'est `/CONTEXTE-IA.md` qui prime.
>
> **Routage des tâches : `/AGENTS.md`.** **Carte des projets : `/ECOSYSTEME.md`.** Ne pas dupliquer
> ici ce que ces deux fichiers portent déjà.

## Structure de l'hôte

| Chemin | Contenu |
|---|---|
| `research/` | **le laboratoire** (submodule Panini-Research) : noyau formel, NIPADA, corpus |
| `src/` | code de l'hôte : `panini_engine`, cloud, github_sync |
| `modules/` | submodules d'infrastructure — statut réel dans `ECOSYSTEME.md` §2 |
| `docs/` | documentation, journaux, ouvrage (archive) |
| `data/`, `corpus/` | données — jamais du contexte |

⚠️ **Le code NIPADA n'est PAS dans `src/`** : il est dans `research/src/nipada/`.

## Commandes

```bash
PYTHONPATH=src .venv/bin/python -m pytest tests/ -q          # hôte

cd research
PYTHONPATH=src .venv313/bin/python -m pytest tests/formal -q # noyau (long : voir research/AGENTS.md)
python3 scripts/noyau/etat.py                                # état des chantiers
```

## Journal de bord

**Tout commit de clôture s'accompagne d'une entrée de journal.**

- Emplacement : `docs/journal-de-bord/AAAA-MM-JJ.md` (un fichier par jour).
- Vérifier la date (`date '+%Y-%m-%d'`) avant d'écrire ; basculer si la session traverse minuit.
- Contenu minimal : contexte, décisions **avec leur raison**, problèmes/solutions, état final.
- Session DSH : copier `$DSH_SESSION_JSONL` vers
  `docs/journal-de-bord/session-logs/AAAA-MM-JJ-<session-id>.jsonl.zstd` et le référencer.
- Règles complètes : `copilotage/regles/REGLES_JOURNAL_v1.md` (submodule, dormant).

## Conventions

- **Pas d'ASCII art** : Mermaid/Kroki, ou SVG externalisé référencé dans le Markdown.
- Nommage : `RAPPORT_[SUJET]_v[X.Y.Z].md`, `ANALYSE_[DOMAINE]_[DETAILS].md`,
  `VALIDATION_[SCOPE]_[VERSION].md`, scripts et modules en `snake_case`.
- Ne pas modifier `legacy/` sans demande explicite ; les nouvelles fonctionnalités vont dans `src/`
  ou le module concerné.
- Commits ciblés : `git add chemin/explicite`, jamais `git add -A`.

## Ce qui n'est plus valable

Ces affirmations ont été **levées** par `CONTEXTE-IA.md` §9 et ne doivent plus orienter une
décision (elles figurent encore dans des documents de 2025, désormais archivés) :

- « NIPADA est NP-complet » — une propriété de complexité n'est pas un objectif ;
- « V14 est une fondation immuable » — les primitives sont des **candidats** ;
- « WER 0 % » — un contrôle de compilation, pas une validation ;
- « les 4 projets de l'écosystème » et « Pensine-Web, app finale urgente » — périmés ; voir
  `ECOSYSTEME.md` §5.

L'architecture de référence est celle de `CONTEXTE-IA.md` §2 : **noyau** (formes) et
**NIPADA, couche descriptive** (faits), sans troisième niveau.
