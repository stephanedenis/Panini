# Versions pour liseuse — reMarkable Paper Pro

Deux fichiers sont produits, à partir du **même rendu** du texte de l'ouvrage.

| Fichier | Taille | Format | Pages / documents |
|---|---|---|---|
| `Panini-Theories-dun-projet-2025-2026.epub` | 0,34 Mo | EPUB 3 + repli EPUB 2 (`toc.ncx`) | 34 documents |
| `Panini-Theories-dun-projet-2025-2026.pdf` | 1,63 Mo | PDF 200 × 150 mm (ratio 4:3) | 423 pages |

## Lequel choisir

**Le PDF, pour lire sur le reMarkable.** Il a été réglé aux dimensions exactes de l'écran du
Paper Pro (203 × 152 mm, moins 3 mm de marge de sécurité), avec un folio en pied de page et un
sommaire imprimé en page 3 — le format PDF ne fournit pas de table des matières cliquable, et le
reMarkable n'en affiche pas non plus. C'est aussi le format qui tient le mieux les **tableaux
larges** : l'Annexe B est un registre de 472 entrées, dont un tableau à 11 colonnes, qui déborde
sur plusieurs écrans en EPUB.

**L'EPUB, pour la navigation et la recherche.** Il offre une table des matières de **34 entrées**
(une par partie, chapitre, annexe et index), un sommaire interne de 232 entrées, le texte
redimensionnable et la recherche plein texte. En revanche, le rendu des tableaux dépend du moteur
de la liseuse, et les 7 tableaux larges y sont denses.

Recommandation : **mettre les deux sur l'appareil**. Le PDF pour la lecture suivie et l'annotation
manuscrite, l'EPUB pour retrouver une section ou un terme.

## Ce qui a été fait pour l'appareil

**Monochrome fiable.** Le Paper Pro affiche surtout en noir et blanc. Toutes les marques d'état du
projet ont été converties en toutes lettres ou en signes ASCII, pour éviter les carrés vides :
`✅ → OUI`, `❌ → NON`, `⚠️ → ATTENTION`, `🔴 → [!]`, `🟠 → [~]`, `🟡 → [i]`. C'est signalé au
lecteur dans la note d'édition de la page de titre.

**Typographie.** Serif (Noto Serif / DejaVu Serif) pour le corps, sans-serif pour les titres, ligne
de 1,40 à 1,55 selon le format, césure activée hors tableaux. Aucune césure dans les cellules :
elles contiennent des nombres, des identifiants et des renvois `fichier:ligne` qui se coupent mal.

**Tableaux.** Deux corps de texte : normal (≤ 5 colonnes) et réduit (≥ 6 colonnes). Les 7 tableaux
larges sont marqués `class="table wide"` et rendus à 5,9 pt en PDF, 6,6 em en EPUB. Un repli
`overflow-x: auto` est prévu si la liseuse le gère.

**Structure de navigation EPUB.** Les 34 documents ont chacun un seul titre de niveau 1, ce qui
donne à la liseuse une table des matières propre. Les sous-sections de chapitre sont listées dans
la navigation interne (232 entrées), sous leur chapitre.

## Comment régénérer

```bash
cd docs/ouvrage
python3 epub/build_epub.py          # → epub/Panini-…epub
python3 epub/build_pdf.py           # → epub/Panini-…pdf  (nécessite weasyprint)
```

Le PDF passe par WeasyPrint, installé dans le venv du projet :

```bash
/home/stephane/Data13TB/stephane/GitHub/Panini/.venv/bin/pip install weasyprint
```

`build_pdf.py` réutilise le module de rendu de `build_epub.py` — les deux formats partagent donc
exactement le même texte converti, et une correction de rendu bénéficie aux deux.

## Ce qu'il faut savoir avant de modifier les scripts

Le corpus markdown comporte une emphase volontairement imbriquée mais **écrite de façon
surchargée** : l'italique se ferme sur le gras (`*x***`, `**L — *x***`), ce qui produit des
balises croisées en sortie naïve. Le rendu a été réécrit pour cela et **les deux garanties
suivantes doivent être conservées** :

1. `InlineRenderer._emphasis` apparie les niveaux **par type de balise**, en mémorisant le nombre
   de marqueurs qui a ouvert chaque niveau — c'est ce qui distingue `**gras**` de
   `**gras *italique***` ;
2. `fix_nesting` repose l'arbre en sortie : un `</x>` qui ne correspond pas au sommet ferme ce qui
   est au-dessus puis **ré-ouvre** ce qui a été fermé abusivement. Aucune liseuse ne reçoit donc
   de balise mal formée.

Un test rapide avant toute modification :

```bash
python3 - <<'EOF'
import sys; sys.path.insert(0, 'epub')
import build_epub as B, xml.etree.ElementTree as ET
for t in ["*a*","**b**","***c***","**L — *X***","des *hapax legomena***, et","**a *b* c**"]:
    frag = B.inline(t)
    ET.fromstring(f"<r>{frag}</r>")          # lève si mal formé
    print(f"{t!r:34s} → {frag}")
EOF
```

## Validation effectuée

| Contrôle | Résultat |
|---|---|
| Structure du zip EPUB (`mimetype` en premier, non compressé) | conforme |
| XML bien formé : 34 XHTML + OPF + NCX + container | 0 erreur |
| Entrées de la table des matières EPUB (NCX et nav) | 34 et 232 |
| Page de titre présente dans le spine et la navigation | oui |
| Conversion croisée par Calibre (EPUB → MOBI) | réussie, sans erreur |
| Format du PDF | 200 × 150 mm, ratio 1,333 (4:3) |
| Folios en pied de page | présents, sauf page de titre |
| Sommaire imprimé | page 3, 33 entrées |

## Limites connues

- **Le PDF ne contient pas de liens cliquables** vers le sommaire : WeasyPrint peut générer des
  signets PDF, mais pas de renvois dans le corps du texte sans modification de la source. Le
  sommaire occupe la page 3, immédiatement après la page de titre.
- **Le registre de l'Annexe B (472 entrées) est le point faible des deux formats.** En PDF, les
  cellules descendent à 5,9 pt ; sur un écran de 10,65", c'est lisible mais dense. Pour consulter
  ce registre, la version markdown dans `../51-annexe-B-registre-theories.md` ouverte sur un
  ordinateur reste plus confortable.
- **Aucune conversion n'a été testée sur l'appareil réel.** Le format PDF à 200 × 150 mm
  correspond au ratio de l'écran, mais la tolérance de la visionneuse du Paper Pro (recadrage,
  ajustement à la largeur) n'a pas été vérifiée. Si le rendu déçoit, la variable à ajuster est
  `PAGE_W, PAGE_H` en tête de `build_pdf.py`.
