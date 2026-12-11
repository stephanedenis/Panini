# Staging — extraction structurée des journaux de bord

Ce dossier contient les **fiches d'extraction** produites à partir de la lecture intégrale
des journaux de bord du projet Panini. Elles servent de matière première à l'ouvrage de
référence (`docs/ouvrage/`) : elles ne sont **pas** l'ouvrage.

## Format imposé d'une fiche

Chaque fichier de ce dossier suit exactement ce gabarit :

```markdown
# FICHE — <périmètre> (<dates>)

## 0. Identité de session
- Fichiers sources dépouillés (chemins exacts) + nombre de lignes de chacun
- Date(s) réelle(s) de session (attention : les fichiers peuvent être datés d'un jour
  et couvrir une autre période — le signaler)
- Nombre de commits cités

## 1. Fil chronologique dense
Pour chaque mouvement (un par §, ou par bloc horaire) :
`§NNN | intent | décision | résultat chiffré | verdict (ACCEPTÉ/REJETÉ/NEUTRE/COMPLET) | commit`

## 2. Registre des théories
Tableau : `Théorie / formalisme | Auteur ou origine | Où elle entre | Ce qu'elle sert à faire |
Statut en fin de périmètre | Devient quoi plus tard | Fichier:ligne de la 1re mention`

## 4. Résultats empiriques (chiffres exacts)
Tableau : `Mesure | Valeur | Contexte (n, corpus, graphe) | Section | Fichier:ligne`

## 5. Décisions et renversements
Décisions structurantes ; décisions **annulées plus tard** (dissonances), avec la raison.

## 6. Artefacts produits
Chemins de scripts, JSON, rapports, tests, avec rôle.

## 7. Vocabulaire introduit / abandonné
Termes forgés dans ce périmètre, termes abandonnés.

## 9. Contradictions ou tensions repérées
(incohérences internes, promesses non tenues, chiffres qui ne recoupent pas)

## 10. Synthèse en 15 lignes
```

## Règles de fidélité (impératives)

1. **Chiffres exacts** — jamais d'arrondi « romancé » ; recopier la valeur du journal
   (R², Δ, seuils, n_pairs, n_textes, versions de graphe).
2. **Distinguer** ce qui est *mesuré* de ce qui est *conjecturé* de ce qui est *rejeté*.
3. **Toujours citer** `fichier:ligne` pour la première mention d'une théorie, d'un chiffre clé
   ou d'un renversement.
4. **Ne pas juger**, ne pas embellir : si le journal dit « limitations honnêtes », les recopier.
5. Si un fichier est un journal **auto** (log de commits), ne pas en faire une narration :
   extraire seulement les signaux (théories, réorganisations, systèmes d'outillage).
