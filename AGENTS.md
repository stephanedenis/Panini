# AGENTS.md — Panini, point d'entrée opérationnel

> **Ce fichier ROUTE ; il ne tranche pas.** Ordre d'autorité : `CONTEXTE-IA.md` (**normatif**) →
> `PHILOSOPHIE.md` (finalité) → `AGENTS.md` (routage) → `ECOSYSTEME.md` (carte des projets) →
> `README.md` (état). En cas de contradiction, `CONTEXTE-IA.md` prime.
>
> **Une tâche d'exécution ne devrait pas demander plus de ~600 lignes lues.** Si tu en lis 2 000,
> tu es sorti du routage : reviens au tableau §3.

## 1. Contrat de lecture — deux modes (amendement du 2026-12-11)

| Mode | Quand | Lire |
|---|---|---|
| **exécution** | tâche bornée : corriger, tester, documenter | **ce fichier en entier** (§1.1 = résumé exécutif), puis le document routé en §3 |
| **fond** | décision qui engage le modèle, le critère ou les interdits | `CONTEXTE-IA.md` **intégralement** (384 lignes), puis `PHILOSOPHIE.md` |

1. En mode exécution, le résumé §1.1 et les règles §4 sont **opposables** : ils reprennent les
   interdits, rien de moins.
2. En cas de doute entre les deux modes, c'est le mode **fond** qui s'applique.
3. Ne jamais lire un document périmé « pour compenser » : la liste est en §5.
4. Toute affirmation qu'on s'apprête à réutiliser se vérifie dans le code ou dans un artefact.

## 1.1 Résumé exécutif du contexte normatif

1. **Finalité** : un langage formel qui exprime, déduit et transmet tout savoir ; sa sémantique est
   une **dérivation**, pas une approximation statistique.
2. **Chaîne ascendante, jamais inversée** : observations → patterns → abstractions → raisonnement
   → langages de modélisation.
3. **Trois régimes, une échelle de promotion** : **neuronal** (propose, non optimisé) → **flou
   exécutable** (NIPADA : qualifie, tolère l'incertitude, peut conclure par **intersection de
   faits**) → **noyau** (prouve : banque de faits opérationnels, type Lean/MathLib, **stratifié par
   la force des hypothèses**). L'unité de promotion est le **fait** (modèle éprouvé, module de
   patchage ou fonction utile : ils ne montent que par le fait qui les justifie). La **promotion
   ultime** est l'entrée au noyau : fiabilité + rapidité. L'universalité est une propriété du
   **domaine**, pas du vocabulaire. Rien ne remonte comme preuve : une sortie neuronale reste une
   hypothèse jusqu'à dérivation.
4. **Pureté du noyau** : un schéma n'est universel que s'il ne contient **aucun nom propre ni
   constante du monde**. Le jour où l'on y écrit « ÊTRE », il a cessé d'être universel.
5. **Pont** : écrire une entrée, c'est remplacer les variables par des constantes ; si écrire exige
   d'inventer une forme, c'est le noyau qui est incomplet — l'ajout se justifie comme universel.
6. **Critère** : un fait réel s'écrit dans les formes, et une question bien posée reçoit
   **prouvé / réfuté / inconnu**. Pas un score.
7. **Interdits** : aucun score n'est un critère (I1–I4) ; aucun fait dans une preuve, aucune
   constante du monde dans le noyau (I9–I10) ; aucune extension du noyau sans échec d'écriture
   tracé (I11) ; pas de mesure sur un dispositif construit des deux côtés (I7) ; un critère se
   fixe **avant** la mesure (I8).
8. **Piège** : six symptômes, trois suffisent — le score qui s'améliore, la structure résumée en
   ratio, la primitivité posée en axiome, la validation par corrélation, le critère sans seuil,
   le seuil fixé après la mesure.
9. **Vocabulaire figé** : *noyau* (prouve), *couche descriptive / exécution floue* (décrit,
   qualifie), *neuronal* (propose), *certitude* (clos et démontré, avec provenance), *hypothèse*
   (degré et statut), *dérivation* (unité de réponse), *mesure* (un nombre, jamais une preuve),
   *candidat* (révisable).
10. **Les 14 atomes V14 sont des candidats** — pas une fondation, pas des universaux, pas dans le
    noyau. *Rattachement de couche : voir la note ci-dessous.*

11. **Geste premier** : écrire une entrée réelle et **compter les formes à inventer** ; ce compte,
    pas un score, répond à « que manque-t-il au noyau ? ».
12. **Hors périmètre** (en attente) : langue parlée et gestuelle, API/IHM, ingestion massive,
    découverte par optimisation, mesures H₀ et corrélations.

> Le texte intégral — et lui seul — fait foi pour une décision de fond : `CONTEXTE-IA.md`.
>
> **Point ouvert (2026-12-11)** : `CONTEXTE-IA.md` §2 décrit **deux** niveaux ; il manque le
> **régime neuronal** et la distinction des trois régimes. Son §6 rattache les atomes V14 à la
> **couche descriptive**, alors que la vision v3.0 les rattache à la **couche d'exploitation**
> (opérateur du régime flou). Amendement proposé, **non appliqué**.

## 2. La carte en cinq lignes

- **Panini** est un dépôt **hôte** : le laboratoire vit dans le submodule `research/`.
- **Trois régimes** : **neuronal** (propose) → **flou exécutable** (NIPADA, qualifie) → **noyau**
  (prouve, banque de faits type Lean/MathLib). La **promotion ultime** est l'entrée au noyau :
  fiabilité + rapidité. Rien ne remonte comme preuve sans dérivation.
- Le critère n'est pas un score : *un fait réel s'écrit dans les formes, et une question bien
  posée reçoit **prouvé / réfuté / inconnu***.
- **Drave** (`../Qtrinet/`) est l'**hôte, toujours** : les modules Panini s'exécutent dans Drave, qui
  fonctionne dans les trois régimes et **permute** les modules dont le fait est promu ; la promotion
  ultime aboutit au noyau. Il charge des modèles **standard** et des **natifs** (format Drave,
  optimaux sur les flux) — « natif » est une **qualité du modèle**, pas un second moteur.
  Optimisation par **MoE**, routage par le **domaine de validité** des faits.
  **Panini-FS** est l'**application** : compression à **dictionnaire = noyau + NIPADA** ; le flou est
  dans l'encodage, la **fermeture est déterministe** ; les patchs voyagent avec le contenu et
  **signalent** les motifs à ajouter au dictionnaire (`Dᵢ₊₁`) ; versions = **commits git** (SHA
  référencé par l'archive), branches privées pour les corpus privés ; taux = instrument.
  **OntoWave** affiche. Le lien est documentaire
  dans l'existant ; la cible est un couplage d'exécution, **Drave hôte** (D24). Carte : `ECOSYSTEME.md`.
- Les documents de 2025 (« 6 projets », Pensine urgent, NIPADA NP-complet) sont **périmés** —
  liste et motifs dans `ECOSYSTEME.md` §5.

## 3. Routage — lire le document de sa tâche, pas les autres

| Si la tâche est… | Lire d'abord | Puis |
|---|---|---|
| **Noyau formel** (CIC, ℝ, J4, coupures) | `research/AGENTS.md` | `research/docs/noyau/DIRECTIVE_NOYAU.md` · `CHANTIERS.md` (statut) |
| **Écrire/tester du code du noyau** | `research/docs/directives/VALIDATION_NOYAU.md` | `research/docs/noyau/VALIDATIONS.md` |
| **Produit NIPADA** (DTP, V14, reconstruction, API) | `research/docs/directives/PRODUIT_NIPADA.md` | `research/docs/ARCHITECTURE_NOYAU_NIPADA_v2.0.md` |
| **Corpus, données, référentiels** | `research/docs/directives/REFERENTIELS.md` | `research/docs/directives/CARTE_DEPOT.md` |
| **Journal de bord** | `research/docs/directives/JOURNAUX_DE_BORD.md` | `date '+%Y-%m-%d'` **avant** d'écrire |
| **Écosystème, statut d'un module, lien avec Drave** | `ECOSYSTEME.md` | le `README` du module concerné |
| **Restructuration des dépôts** | `STRUCTURE-CIBLE.md` | `DECISIONS.md` (à créer) |
| **Retrouver un contenu archivé** | `ARCHIVE.md` | `git show archive-AAAA-MM-JJ:<chemin>` |
| **Reprise de session, autonomie** | `research/docs/directives/ENVIRONNEMENT_ET_AUTONOMIE.md` | — |
| **Doute sur l'avancement** | `python3 research/scripts/noyau/etat.py` | `research/docs/noyau/CHANTIERS.md` |
| **Drave** | `../Qtrinet/AGENTS.md` | `../Qtrinet/docs/methode/panini-nipada.md` |

## 4. Règles absolues (rappel — la source est `CONTEXTE-IA.md` §4)

1. **Aucun score n'est un critère** (I1–I4). R², corrélations, couverture, WER : des instruments.
2. **Aucune constante du monde dans le noyau, aucun fait dans une preuve** (I9–I10).
3. **Aucune extension du noyau sans échec d'écriture tracé** (I11) — chaque forme ajoutée nomme
   l'entrée dont l'écriture a échoué.
4. **Toute structure calculée est persistée** : une sortie réduite à un compte ou un ratio est un
   travail perdu.
5. **Commits ciblés** — `git add chemin/explicite`, jamais `git add -A` ; le dépôt est un submodule,
   souvent en HEAD détachée.
6. **Journal daté** — `docs/journal-de-bord/AAAA-MM-JJ.md`, vérifier `date` avant d'écrire.
7. **Pas d'ASCII art** — Mermaid/Kroki ou SVG externalisé.
8. **Docs uniques** — une carte : `ECOSYSTEME.md` ; une norme : `CONTEXTE-IA.md`. Pas de copie.

## 5. Ce qu'il ne faut PAS lire (le vrai gain de contexte)

| Zone | Volume | Pourquoi ne pas la lire |
|---|---|---|
| `docs/ouvrage/` | 63 fichiers **archivés** | **archive** au tag `archive-2026-12-11` ; seul `FONDATION-UNIVERSEL-VS-ENCYCLOPEDIQUE.md` reste |
| `docs/journal-de-bord/` | 36 fichiers | pour **dater** un fait, pas pour l'orienter |
| `docs/archive/` | 88 fichiers **archivés** | **archive** au tag `archive-2026-12-11` — voir `ARCHIVE.md` |
| `research/archives*/`, `research/temp/` | — | archives de sessions |
| `research/data/` (1,8 Go), `.venv*` (6 Go) | — | données et environnements, jamais du contexte |
| Les **10 submodules dormants** (liste : `ECOSYSTEME.md` §2.1) | 5 à 27 fichiers chacun | échafaudages de 2025, sans contenu propre |
| Les documents **périmés** (`ECOSYSTEME.md` §5) | 450 + 471 lignes | contredisent `CONTEXTE-IA.md` |

**Règle** : un document qui n'apparaît pas dans le routage §3 n'est pas une source. C'est au mieux
un indice, à vérifier dans le code.

## 6. Commandes

```bash
# Hôte (racine)
PYTHONPATH=src .venv/bin/python -m pytest tests/ -q

# Laboratoire (noyau formel) — voir research/AGENTS.md pour les durées
cd research
PYTHONPATH=src .venv313/bin/python -m pytest tests/formal -q
python3 scripts/noyau/etat.py
```

## 7. Structure de l'hôte

| Chemin | Contenu |
|---|---|
| `research/` | **le laboratoire** (submodule) : noyau, NIPADA, corpus, philosophie |
| `src/` | code de l'hôte : `panini_engine`, cloud, github_sync |
| `modules/` | submodules d'infrastructure — statut réel : `ECOSYSTEME.md` §2.1 |
| `docs/` | documentation, architecture, journaux, ouvrage (archive) |
| `copilotage/` | directives d'agents (submodule, dormant) |
| `data/`, `corpus/` | corpus et données (jamais du contexte) |
| `tech/`, `experiments/` | prototypes — ne pas réutiliser sans raison ; `legacy/` **archivé** (tag `archive-2026-12-11`) |

## 8. Si le piège revient

Six symptômes, trois suffisent (source : `CONTEXTE-IA.md` §5) : le score qui s'améliore, la
structure résumée en ratio, la primitivité posée en axiome, la validation par corrélation, le
critère sans seuil, le seuil fixé après la mesure.

> **Alors : s'arrêter et le signaler**, plutôt que de poursuivre.
