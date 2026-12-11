#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construit un PDF de repli à partir du même rendu que l'EPUB.

Intérêt : sur reMarkable, le PDF offre une mise en page fixe — les tableaux larges
(Annexe B : 11 colonnes) restent lisibles sans dépendre du moteur de rendu de la
liseuse, et l'on peut annoter à la main.

Moteur : WeasyPrint (respecte `@page`, donc les dimensions exactes de l'écran et
les folios en pied de page). Aucune dépendance à LaTeX.

Prérequis : `weasyprint` installé dans le venv du projet.
Lancer depuis docs/ouvrage/ :  python3 epub/build_pdf.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_epub as B  # noqa: E402  (réutilisation du rendu markdown)

ROOT = B.ROOT
OUT_DIR = B.OUT_DIR
BUILD = OUT_DIR / "_pdfbuild"

VENV_PY = Path("/home/stephane/Data13TB/stephane/GitHub/Panini/.venv/bin/python")

# reMarkable Paper Pro : écran 10,65" de diagonale, ratio 4:3 → ≈ 203 × 152 mm.
# On garde 3 mm de marge de sécurité pour les bords.
PAGE_W, PAGE_H = 200, 150

PRINT_CSS = """
@page {
  size: %(w)dmm %(h)dmm;
  margin: 12mm 11mm 14mm 11mm;
  @bottom-center {
    content: counter(page);
    font-family: "Noto Sans", "DejaVu Sans", sans-serif;
    font-size: 7pt;
    color: #555;
  }
}
@page :first { @bottom-center { content: none; } }

html { font-size: 9.6pt; }
body { font-family: "Noto Serif", "DejaVu Serif", Georgia, serif;
       line-height: 1.40; text-align: justify; hyphens: auto; margin: 0; color: #000; }

h1, h2, h3, h4 { font-family: "Noto Sans", "DejaVu Sans", sans-serif;
       text-align: left; hyphens: none; page-break-after: avoid; }
h1 { font-size: 17pt; margin: 0 0 11pt 0; padding-bottom: 4pt;
     border-bottom: 1.4pt solid #000; page-break-before: always; }
h1.title-part { font-size: 20pt; text-align: center; border: none;
     border-top: 1.4pt solid #000; padding-top: 9pt; margin-top: 30pt; }
h2 { font-size: 12.6pt; margin: 13pt 0 5pt 0; padding-top: 3.5pt;
     border-top: 0.5pt solid #999; }
h3 { font-size: 10.6pt; margin: 11pt 0 3.5pt 0; }
h4 { font-size: 9.8pt; margin: 9pt 0 3pt 0; font-style: italic; }

p { margin: 0 0 4.5pt 0; }
code, pre { font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; hyphens: none; }
code { background: #f2f2f2; padding: 0 1pt; }
pre { background: #f4f4f4; border-left: 2.5pt solid #888; padding: 5pt 6pt;
      white-space: pre-wrap; page-break-inside: avoid; font-size: 7.6pt; }
pre code { background: none; padding: 0; }
blockquote { margin: 7pt 0 7pt 11pt; padding-left: 7pt; border-left: 2.5pt solid #777;
      font-size: 9.2pt; text-align: left; color: #111; }
blockquote p { margin: 3pt 0; }
hr.sep { border: none; border-top: 0.5pt solid #bbb; width: 38%%; margin: 11pt auto; }
ul, ol { margin: 4.5pt 0 6.5pt 16pt; padding: 0; }
li { margin: 1.2pt 0; }
a { color: #000; text-decoration: none; }
span.xref { font-style: italic; }

table.table { border-collapse: collapse; width: 100%%; margin: 7pt 0 9pt 0;
      font-size: 6.9pt; line-height: 1.20; page-break-inside: auto; }
table.table th, table.table td { border: 0.4pt solid #999; padding: 1.8pt 2.4pt;
      vertical-align: top; text-align: left; hyphens: none; word-wrap: break-word; }
table.table th { background: #e6e6e6; font-weight: bold; }
table.table tr { page-break-inside: avoid; }
table.table thead { display: table-header-group; }
/* le registre des théories (11 colonnes) exige un corps plus fin */
table.table.wide { font-size: 5.9pt; line-height: 1.16; }
table.table.wide th, table.table.wide td { padding: 1.2pt 1.8pt; }
table.table.wide code { font-size: 5.4pt; }

#sommaire { page-break-before: always; }
#sommaire h1 { page-break-before: avoid; }
#sommaire ol { list-style: none; margin: 0; padding: 0; }
#sommaire li { margin: 2.5pt 0; font-size: 9.6pt; }
#sommaire li.part { margin-top: 9pt; font-weight: bold; font-size: 10.4pt;
      border-top: 0.5pt solid #999; padding-top: 4pt; }
#sommaire li.ch { padding-left: 10pt; }

#titlepage { text-align: center; page-break-after: always; }
#titlepage h1 { font-size: 30pt; border: none; letter-spacing: 1pt;
      page-break-before: avoid; margin-top: 22mm; }
#titlepage .subtitle { font-size: 12pt; font-style: italic; margin: 6pt 0 14pt 0; }
#titlepage .rule { border-top: 1.6pt double #000; width: 50%%; margin: 10pt auto; }
#titlepage .meta { font-size: 9pt; margin: 3pt 0; }
#titlepage .notice { text-align: left; margin: 12pt 5%% 0 5%%; font-size: 8.6pt; }
#titlepage .notice p { margin: 4pt 0; text-align: justify; }
""" % {"w": PAGE_W, "h": PAGE_H}


def _titlepage_html() -> str:
    return (
        '<div id="titlepage">'
        "<h1>PANINI</h1>"
        '<div class="subtitle">Théories d\'un projet, 2025-2026</div>'
        '<div class="subtitle">Histoire chronologique et ouvrage de référence des '
        "formalismes convoqués, de la décomposition dhātu au noyau déductif</div>"
        '<div class="rule"></div>'
        '<p class="meta"><strong>Stéphane Denis</strong></p>'
        '<p class="meta">Édition du 13 septembre 2026</p>'
        '<div class="rule"></div>'
        '<p class="meta">Établi à partir de 172 fichiers de journal (266 375 lignes) et '
        "65 documents de doctrine — 237 fichiers, 280 744 lignes.</p>"
        '<p class="meta">36 fichiers, ≈ 124 000 mots.</p>'
        '<div class="notice">'
        "<p><strong>Avertissement de lecture.</strong> Cet ouvrage raconte un projet qui a "
        "<strong>changé plusieurs fois de nature</strong> : système de compression sémantique, "
        "puis grammaire d'atomes universels, puis programme expérimental de falsification, puis "
        "système formel de déduction. Il ne présente pas ces changements comme une progression "
        "linéaire : par ruptures, avec des résultats retirés, des formalismes falsifiés, des "
        "records ultérieurement invalidés, et des documents de doctrine qui contredisent les "
        "documents antérieurs.</p>"
        "<p>Toute affirmation du corps du texte est adossée soit à une source datée, soit à un "
        "artefact vérifiable. Les contradictions entre sources ne sont pas lissées : elles sont "
        "recensées (Annexe F).</p>"
        "<p><strong>Note d'édition.</strong> Les marques d'état du projet sont rendues en toutes "
        "lettres plutôt qu'en émojis, pour une lecture fiable en monochrome : OUI / NON / "
        "ATTENTION, et [!] / [~] / [i] pour les pastilles de gravité.</p>"
        "</div></div>"
    )


def _sommaire_html() -> str:
    """Sommaire du PDF : le format ne fournit pas de table des matières cliquable,
    on en imprime donc une, dans l'ordre de lecture (sans numéros de page, que le
    moteur ne connaît qu'après la mise en page)."""
    items: list[str] = []
    for fname, _level in B.SPINE:
        src = ROOT / fname
        if not src.exists():
            continue
        first = next(
            (l for l in src.read_text(encoding="utf-8").split("\n") if l.startswith("# ")),
            f"# {fname}",
        )
        titre = first[2:].strip()
        titre = re.sub(r"^(Chapitre \d+) — ", r"\1 — ", titre)
        cls = "part" if titre.startswith("PARTIE") else "ch"
        items.append(f'<li class="{cls}">{B.esc(titre)}</li>')
    return (
        '<div id="sommaire"><h1>Sommaire</h1><ol>' + "".join(items) + "</ol></div>"
    )


def build() -> Path:
    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir(parents=True)

    parts: list[str] = [_titlepage_html(), _sommaire_html()]
    for fname, _level in B.SPINE:
        src = ROOT / fname
        if not src.exists():
            print(f"  ! {fname} absent", file=sys.stderr)
            continue
        body = B.render_markdown(B.preprocess(src))
        # tableaux à 6 colonnes ou plus : corps réduit
        body = re.sub(
            r'<table class="table">(?=(?:<thead><tr>)(?:<th>.*?</th>){6,})',
            '<table class="table wide">',
            body,
            flags=re.S,
        )
        parts.append(body)

    html_doc = (
        "<!DOCTYPE html>\n<html lang=\"fr\"><head><meta charset=\"utf-8\"/>"
        f"<title>{B.TITRE}</title><style>{PRINT_CSS}</style></head>\n"
        "<body>\n" + "\n".join(parts) + "\n</body></html>\n"
    )
    src_html = BUILD / "book.html"
    src_html.write_text(html_doc, encoding="utf-8")
    print(f"HTML intermédiaire : {src_html} ({src_html.stat().st_size/1024:.0f} Ko)")

    target = OUT_DIR / "Panini-Theories-dun-projet-2025-2026.pdf"
    if target.exists():
        target.unlink()

    py = VENV_PY if VENV_PY.exists() else Path(sys.executable)
    script = (
        "import sys; from weasyprint import HTML; "
        f"HTML(filename={str(src_html)!r}).write_pdf({str(target)!r})"
    )
    print(f"WeasyPrint via {py} …")
    r = subprocess.run([str(py), "-c", script], capture_output=True, text=True, timeout=3600)
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
    return target


if __name__ == "__main__":
    out = build()
    if out.exists():
        print(f"PDF écrit : {out}")
        print(f"Taille    : {out.stat().st_size/1024/1024:.2f} Mo")
    else:
        print("Échec de la génération du PDF", file=sys.stderr)
        sys.exit(1)
