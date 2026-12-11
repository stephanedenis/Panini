#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construit l'EPUB de l'ouvrage « Panini — Théories d'un projet, 2025-2026 ».

Chaîne : markdown → (prétraitement) → HTML par fichier → EPUB 3 (zip) →
        + repli EPUB 2 (toc.ncx) pour les liseuses anciennes (reMarkable).

Aucune dépendance externe : html.parser (stdlib), zipfile, re.
Lancer depuis docs/ouvrage/ :  python3 epub/build_epub.py
"""
from __future__ import annotations

import html
import os
import re
import shutil
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "epub"
BUILD = OUT_DIR / "_build"

TITRE = "Panini — Théories d'un projet, 2025-2026"
SOUS_TITRE = ("Histoire chronologique et ouvrage de référence des formalismes convoqués, "
              "de la décomposition dhātu au noyau déductif")
AUTEUR = "Stéphane Denis"
DATE = "2026-09-13"
LANG = "fr"
UUID = "urn:uuid:panini-theories-2025-2026-0001"

# --------------------------------------------------------------------------
# Ordre de lecture (spine). Chaque entrée : (fichier, niveau de plongement)
#   niveau 0 = front matter ; 1 = chapitre.
# --------------------------------------------------------------------------
SPINE: list[tuple[str, int]] = [
    ("01-preface.md", 1),
    ("02-comment-lire.md", 1),

    ("10-partie-I-intro.md", 0),
    ("11-ch1.md", 1),
    ("12-ch2.md", 1),

    ("13-prologue-avril22.md", 1),
    ("14-ch3.md", 1),
    ("15-ch4.md", 1),
    ("16-ch5.md", 1),

    ("20-partie-III-intro.md", 0),
    ("21-ch6.md", 1),
    ("22-ch7.md", 1),
    ("25-ch8.md", 1),

    ("30-partie-IV-intro.md", 0),
    ("31-ch10.md", 1),
    ("32-ch11.md", 1),
    ("35-ch12.md", 1),

    ("40-partie-V-intro.md", 0),
    ("41-ch12.md", 1),
    ("42-ch13.md", 1),
    ("43-ch14.md", 1),
    ("44-ch15.md", 1),
    ("45-ch16.md", 1),
    ("46-ch17.md", 1),

    ("50-annexe-A-sources.md", 1),
    ("51-annexe-B-registre-theories.md", 1),
    ("52-annexe-C-glossaire.md", 1),
    ("53-annexe-D-corpus-graphes-resultats.md", 1),
    ("54-annexe-E-protocole-verification.md", 1),
    ("55-annexe-F-contradictions.md", 1),
    ("56-annexe-G-questions-ouvertes.md", 1),
    ("57-bibliographie.md", 1),
    ("58-index.md", 1),
]

# --------------------------------------------------------------------------
# 1. Prétraitement markdown
# --------------------------------------------------------------------------

FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)

# Emojis → équivalents lisibles, pour un rendu monochrome fiable.
EMOJI_MAP = {
    "✅": "OUI", "❌": "NON", "⚠️": "ATTENTION", "⚠": "ATTENTION",
    "🔴": "[!]", "🟠": "[~]", "🟡": "[i]", "🟢": "[ok]",
    "🔺": "[!]", "📊": "", "📁": "", "📓": "", "🎯": "", "🚀": "", "🔧": "", "📦": "",
    "❓": "?", "❔": "?", "→": "→", "🔜": "à venir", "🎉": "",
}


def strip_frontmatter(text: str) -> str:
    return FRONTMATTER_RE.sub("", text)


def clean_emoji(text: str) -> str:
    for k, v in EMOJI_MAP.items():
        text = text.replace(k, v)
    # emojis résiduels (plages pictographiques) → supprimés
    text = re.sub(r"[\U0001F300-\U0001FAFF\U00002600-\U000027BF\uFE0F]", "", text)
    return text


TWEAKS = [
    # guillemets/puces décoratives en tête de ligne
    (re.compile(r"^(#{1,6} )([▸►•·])\s*", re.M), r"\1"),
    # normaliser les tirets cadratins entourés d'espaces (lisibilité)
    (re.compile(r"\s+—\s+"), " — "),
    # espaces multiples
    (re.compile(r"[ \t]{2,}"), " "),
]


def clean_typography(text: str) -> str:
    for pat, rep in TWEAKS:
        text = pat.sub(rep, text)
    return text


# Le corpus markdown comporte une emphase volontairement imbriquée mais écrite de
# façon surchargée : l'italique se ferme sur le gras (`*X***`, `**L — *X***`).
# On la normalise en `***X***`, que le rendu inline traite correctement.
OVERLAP_ITAL_BOLD = re.compile(r"\*([^*\n]{1,80})\*\*\*")
OVERLAP_BOLD_ITAL = re.compile(r"\*\*([^*\n]{1,60}?)\s*\*\s*([^*\n]{1,60}?)\*\*\*")


def normalize_emphasis(text: str) -> str:
    def fix_simple(m: re.Match) -> str:
        return f"***{m.group(1)}***"

    def fix_compound(m: re.Match) -> str:
        return f"**{m.group(1)} *{m.group(2)}***"

    # appliquer la forme composée d'abord (motif plus spécifique)
    text = OVERLAP_BOLD_ITAL.sub(fix_compound, text)
    text = OVERLAP_ITAL_BOLD.sub(fix_simple, text)
    return text


def preprocess(path: Path) -> str:
    t = path.read_text(encoding="utf-8")
    t = strip_frontmatter(t)
    t = clean_emoji(t)
    t = clean_typography(t)
    # le README renvoie à des fichiers : neutraliser les liens internes cassés
    return t


# --------------------------------------------------------------------------
# 2. Rendu markdown → HTML (sous-ensemble suffisant pour cet ouvrage)
# --------------------------------------------------------------------------

def esc(s: str) -> str:
    """Échappe le texte pour insertion dans du XML."""
    return html.escape(s, quote=False)


INLINE_CODE = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
AUTOLINK = re.compile(r"<(https?://[^>\s]+)>")
WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
# --------------------------------------------------------------------------
# Emphase et rendu en ligne
# --------------------------------------------------------------------------
# On consomme les marqueurs un à un. Un marqueur ouvre un niveau si rien n'est
# ouvert, et ferme le dernier niveau ouvert sinon — appariement 1:1, donc toujours
# équilibré. Les imbrications croisées produites par un markdown surchargé
# (`*x***`, `**l — *x***`) sont réparées en aval par `fix_nesting`.
STAR = re.compile(r"\*")
UNDERSCORE = re.compile(r"(?<![\w\\])_")

# Conservés pour la lisibilité des appels
BOLD = STAR
ITAL = STAR

VOID_TAGS = {"br", "hr", "img", "wbr", "col", "input", "link", "meta"}


class NestingFixer(HTMLParser):
    """Reconstruit un arbre XHTML valide à partir d'une sortie à balises croisées.

    Un `</x>` qui ne correspond pas à la balise ouverte au sommet ferme d'abord
    tout ce qui est au-dessus (donc le référencé), puis ré-ouvre ce qui a été
    fermé abusivement — un niveau d'emphase, ce qui est sans effet visible. Une
    fermeture orpheline est ignorée ; une balise laissée ouverte est fermée.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.out: list[str] = []
        self.stack: list[str] = []

    def _attrs(self, attrs) -> str:
        return "".join(
            f' {k}="{html.escape(v, quote=True)}"' if v is not None else f" {k}"
            for k, v in attrs
        )

    def handle_starttag(self, tag, attrs):
        self.out.append(f"<{tag}{self._attrs(attrs)}>")
        if tag not in VOID_TAGS:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.out.append(f"<{tag}{self._attrs(attrs)}/>")

    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if tag not in self.stack:
            return  # fermeture orpheline : ignorée
        reopened: list[str] = []
        while self.stack:
            top = self.stack.pop()
            self.out.append(f"</{top}>")
            if top == tag:
                break
            reopened.append(top)
        for t in reversed(reopened):
            self.out.append(f"<{t}>")
            self.stack.append(t)

    def handle_data(self, data):
        self.out.append(data)

    def handle_entityref(self, name):
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        self.out.append(f"&#{name};")

    def handle_comment(self, data):
        self.out.append(f"<!--{data}-->")

    def result(self) -> str:
        while self.stack:
            self.out.append(f"</{self.stack.pop()}>")
        return "".join(self.out)


def fix_nesting(fragment: str) -> str:
    p = NestingFixer()
    p.feed(fragment)
    p.close()
    return p.result()


class InlineRenderer:
    """Rend le markdown en ligne, sans jamais laisser d'entité non échappée."""

    def __init__(self) -> None:
        self.store: list[str] = []

    # -- jetons protégés (code, liens) -------------------------------------
    def _stash(self, frag: str) -> str:
        self.store.append(frag)
        return f"\x00{len(self.store) - 1}\x00"

    def _mk_link(self, m: re.Match) -> str:
        label, href = m.group(1), m.group(2)
        if href.startswith(("http://", "https://", "mailto:")):
            safe = html.escape(href, quote=True)
            return self._stash(f'<a href="{safe}">{esc(label)}</a>')
        # lien vers un fichier de l'ouvrage : référence typographique
        return self._stash(f'<span class="xref">{esc(label)}</span>')

    def _protect(self, text: str) -> str:
        text = INLINE_CODE.sub(lambda m: self._stash(f"<code>{esc(m.group(1))}</code>"), text)
        text = LINK.sub(self._mk_link, text)
        text = AUTOLINK.sub(
            lambda m: self._stash(
                f'<a href="{html.escape(m.group(1), quote=True)}">{esc(m.group(1))}</a>'
            ),
            text,
        )
        text = WIKILINK.sub(lambda m: self._stash(esc(m.group(2) or m.group(1))), text)
        return text

    def _restore(self, text: str) -> str:
        def un(m: re.Match) -> str:
            return self.store[int(m.group(1))]

        prev = None
        while prev != text:
            prev = text
            text = re.sub("\x00(\\d+)\x00", un, text)
        return text

    def _emphasis(self, text: str) -> str:
        """Un paquet de marqueurs ouvre ou ferme autant de niveaux.

        1 marqueur → italique ; 2 → gras ; 3 et plus → gras puis italique. La
        pile mémorise le **type** de chaque niveau ouvert et le nombre de
        marqueurs qui l'ont ouvert, ce qui permet d'apparier correctement aussi
        bien `**gras**` que `**gras *italique***`.
        """
        out: list[str] = []
        stack: list[tuple[str, int]] = []   # (balise de fermeture, marqueurs d'ouverture)
        pending = 0                         # marqueurs de fermeture attendus
        i, n = 0, len(text)
        while i < n:
            ch = text[i]
            if ch != "*":
                out.append(ch)
                i += 1
                continue
            j = i
            while j < n and text[j] == "*":
                j += 1
            run = j - i
            i = j

            closed = 0
            while stack and closed < run:
                tag, cost = stack[-1]
                if (run - closed) >= cost:
                    out.append(tag)
                    stack.pop()
                    closed += cost
                else:
                    break
            pending = run - closed
            if pending and not stack:
                if pending >= 2:
                    out.append("<strong>")
                    stack.append(("</strong>", 2))
                    if pending >= 3:
                        out.append("<em>")
                        stack.append(("</em>", 1))
                else:
                    out.append("<em>")
                    stack.append(("</em>", 1))
                pending = 0
        return "".join(out)

    def __call__(self, text: str) -> str:
        text = self._protect(text)
        # échappements markdown du corpus : conserver les caractères littéraux
        text = text.replace("\\*", "\x01").replace("\\_", "\x02")
        text = esc(text)
        text = self._emphasis(text)
        text = text.replace("\x01", "*").replace("\x02", "_")
        return self._restore(text)


def inline(text: str) -> str:
    """Rendu en ligne + garantie d'imbrication valide."""
    return fix_nesting(InlineRenderer()(text))



def is_table_sep(line: str) -> bool:
    s = line.strip()
    if not s.startswith("|"):
        return False
    cells = [c.strip() for c in s.strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def render_table(rows: list[str], wide: bool) -> str:
    head = split_row(rows[0])
    body = [split_row(r) for r in rows[2:]]
    cls = "table wide" if wide or len(head) >= 7 else "table"
    out = [f'<table class="{cls}">', "<thead><tr>"]
    for h in head:
        out.append(f"<th>{inline(h)}</th>")
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>")
        # aligner les cellules manquantes
        while len(r) < len(head):
            r.append("")
        for c in r[: len(head)]:
            out.append(f"<td>{inline(c)}</td>")
        out.append("</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def render_markdown(md: str) -> str:
    lines = md.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)
    first_h1_seen = False
    in_list = False
    list_tag = "ul"

    def close_list():
        nonlocal in_list
        if in_list:
            out.append(f"</{list_tag}>")
            in_list = False

    while i < n:
        line = lines[i]
        s = line.rstrip()

        # ---- blocs de code
        if s.startswith("```"):
            close_list()
            lang = s[3:].strip()
            buf: list[str] = []
            i += 1
            while i < n and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{esc(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{esc(chr(10).join(buf))}</code></pre>")
            continue

        # ---- tableaux
        if s.startswith("|") and i + 1 < n and is_table_sep(lines[i + 1]):
            close_list()
            rows = [s]
            i += 1
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].rstrip())
                i += 1
            ncols = len(split_row(rows[0]))
            out.append(render_table(rows, wide=ncols >= 7))
            continue

        # ---- titres
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            close_list()
            lvl = len(m.group(1))
            txt = m.group(2).strip()
            ident = slug(txt)
            if lvl == 1:
                cls = ' class="title-part"' if txt.startswith(("PARTIE", "PARTIE")) else ""
                if not first_h1_seen:
                    first_h1_seen = True
                    out.append(f'<h1 id="{ident}"{cls}>{inline(txt)}</h1>')
                else:
                    out.append(f'<h1 id="{ident}"{cls}>{inline(txt)}</h1>')
            else:
                out.append(f'<h{lvl} id="{ident}">{inline(txt)}</h{lvl}>')
            i += 1
            continue

        # ---- séparateur
        if re.fullmatch(r"-{3,}|\*{3,}|_{3,}", s.strip()):
            close_list()
            out.append('<hr class="sep"/>')
            i += 1
            continue

        # ---- citation (le marqueur ">" est retiré ligne par ligne)
        if s.startswith(">"):
            close_list()
            paras: list[list[str]] = [[]]
            while i < n and lines[i].startswith(">"):
                content = re.sub(r"^>\s?", "", lines[i]).rstrip()
                if content.strip():
                    paras[-1].append(content)
                elif paras[-1]:
                    paras.append([])
                i += 1
            blocks = []
            for para in paras:
                if not para:
                    continue
                blocks.append(f"<p>{inline(' '.join(para))}</p>")
            if blocks:
                out.append("<blockquote>" + "".join(blocks) + "</blockquote>")
            continue

        # ---- listes
        m_ul = re.match(r"^\s*[-*+]\s+(.*)$", line)
        m_ol = re.match(r"^\s*\d+[.)]\s+(.*)$", line)
        if m_ul or m_ol:
            tag = "ul" if m_ul else "ol"
            if not in_list or list_tag != tag:
                close_list()
                out.append(f"<{tag}>")
                in_list, list_tag = True, tag
            item = (m_ul or m_ol).group(1)
            out.append(f"<li>{inline(item)}</li>")
            i += 1
            continue

        # ---- ligne vide
        if not s.strip():
            close_list()
            i += 1
            continue

        # ---- paragraphe
        close_list()
        buf = [s]
        i += 1
        while i < n:
            nxt = lines[i]
            if (not nxt.strip() or nxt.startswith(("#", ">", "|", "```"))
                    or re.match(r"^\s*[-*+]\s+", nxt) or re.match(r"^\s*\d+[.)]\s+", nxt)):
                break
            buf.append(nxt.rstrip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")

    close_list()
    return "\n".join(out)


def slug(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    s = re.sub(r"[\s]+", "-", s.strip())
    return s[:80] or "sec"


# --------------------------------------------------------------------------
# 3. Découpage des titres pour la navigation
# --------------------------------------------------------------------------

class HeadingCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.headings: list[tuple[int, str, str]] = []
        self._cur: int | None = None
        self._id = ""
        self._buf: list[str] = []

    def handle_starttag(self, tag, attrs):
        if re.fullmatch(r"h[1-6]", tag):
            self._cur = int(tag[1])
            self._id = dict(attrs).get("id", "")
            self._buf = []

    def handle_endtag(self, tag):
        if self._cur and re.fullmatch(r"h[1-6]", tag):
            self.headings.append((self._cur, self._id, "".join(self._buf).strip()))
            self._cur = None

    def handle_data(self, data):
        if self._cur:
            self._buf.append(data)


def headings_of(doc_html: str) -> list[tuple[int, str, str]]:
    p = HeadingCollector()
    p.feed(doc_html)
    return p.headings


# --------------------------------------------------------------------------
# 4. CSS — pensé pour reMarkable (monochrome dominant, grand écran)
# --------------------------------------------------------------------------

CSS = """/* Panini — feuille de style EPUB, adaptée au reMarkable Paper Pro */

@namespace epub "http://www.idpf.org/2007/ops";

html { font-size: 100%; }

body {
  font-family: "Noto Serif", "DejaVu Serif", Georgia, "Liberation Serif", serif;
  line-height: 1.55;
  margin: 0 5%;
  padding: 0;
  text-align: justify;
  -epub-hyphens: auto;
  hyphens: auto;
  widows: 2;
  orphans: 2;
}

/* ---------- Titres ---------- */
h1, h2, h3, h4, h5, h6 {
  font-family: "Noto Sans", "DejaVu Sans", "Liberation Sans", sans-serif;
  line-height: 1.25;
  text-align: left;
  hyphens: none;
  -epub-hyphens: none;
  page-break-after: avoid;
  break-after: avoid;
  color: #111;
}

h1 {
  font-size: 1.65em;
  margin: 0 0 1.1em 0;
  padding-bottom: 0.35em;
  border-bottom: 2px solid #111;
  page-break-before: always;
  break-before: page;
}
h1.title-part {
  font-size: 1.9em;
  text-align: center;
  border-bottom: none;
  border-top: 2px solid #111;
  margin-top: 2.5em;
  padding: 0.6em 0 0.6em 0;
  page-break-before: always;
  break-before: page;
}
/* la page de titre ne doit pas forcer de saut avant elle-même */
body#titlepage h1, h1#panini { page-break-before: avoid; break-before: avoid; }

h2 {
  font-size: 1.28em;
  margin: 1.7em 0 0.55em 0;
  padding-top: 0.25em;
  border-top: 1px solid #999;
}
h3 { font-size: 1.10em; margin: 1.35em 0 0.4em 0; }
h4 { font-size: 1.00em; margin: 1.15em 0 0.35em 0; font-style: italic; }
h5, h6 { font-size: 0.95em; margin: 1em 0 0.3em 0; }

/* ---------- Texte courant ---------- */
p { margin: 0 0 0.72em 0; }

strong { font-weight: bold; }
em { font-style: italic; }

a { color: #111; text-decoration: none; border-bottom: 1px dotted #777; }
span.xref { font-style: italic; }

code, pre, kbd, samp {
  font-family: "DejaVu Sans Mono", "Liberation Mono", monospace;
  font-size: 0.86em;
  hyphens: none;
  -epub-hyphens: none;
}
code { background: #f2f2f2; padding: 0 0.15em; border-radius: 2px; }
pre {
  background: #f5f5f5;
  border-left: 3px solid #888;
  padding: 0.7em 0.8em;
  margin: 0.9em 0;
  overflow-wrap: break-word;
  white-space: pre-wrap;
  text-align: left;
}
pre code { background: none; padding: 0; font-size: 0.82em; }

blockquote {
  margin: 1em 0 1em 1.2em;
  padding: 0.15em 0 0.15em 0.9em;
  border-left: 3px solid #777;
  font-size: 0.96em;
  color: #222;
}
blockquote p { margin: 0.3em 0; text-align: left; }

hr.sep {
  border: none;
  border-top: 1px solid #bbb;
  margin: 1.6em 0;
  width: 45%;
}

ul, ol { margin: 0.6em 0 0.85em 1.35em; padding: 0; }
li { margin: 0.22em 0; }

/* ---------- Tableaux ---------- */
table.table {
  border-collapse: collapse;
  width: 100%;
  margin: 1em 0 1.3em 0;
  font-size: 0.80em;
  line-height: 1.32;
  page-break-inside: auto;
  text-align: left;
}
table.table th, table.table td {
  border: 1px solid #aaa;
  padding: 0.30em 0.38em;
  vertical-align: top;
  text-align: left;
  /* pas de césure : les cellules contiennent des données (nombres, identifiants) */
  hyphens: none;
  -epub-hyphens: none;
  overflow-wrap: break-word;
  word-wrap: break-word;
}
table.table th {
  background: #e8e8e8;
  font-weight: bold;
}
table.table tr { page-break-inside: avoid; break-inside: avoid; }
table.table thead { display: table-header-group; }

/* tableaux très larges (registre des théories) : plus compacts encore */
table.table.wide { font-size: 0.66em; line-height: 1.22; table-layout: fixed; }
table.table.wide th, table.table.wide td { padding: 0.20em 0.24em; }
/* repli : si la liseuse le gère, un tableau très large devient défilable
   plutôt que tronqué. Sans effet là où overflow n'est pas supporté. */
table.table.wide { overflow-x: auto; }
.table-wrap { overflow-x: auto; max-width: 100%; }

/* ---------- Page de titre ---------- */
body#titlepage { text-align: center; margin-top: 12%; }
body#titlepage h1 {
  font-size: 2.5em;
  letter-spacing: 0.06em;
  border: none;
  margin: 0.4em 0 0.2em 0;
}
body#titlepage .subtitle { font-size: 1.15em; font-style: italic; margin: 0.6em 0 1.6em 0; }
body#titlepage .meta { font-size: 0.92em; margin: 0.35em 0; }
body#titlepage .rule { border-top: 3px double #111; width: 55%; margin: 1.4em auto; }
body#titlepage .epigraph { text-align: left; margin: 1.6em 8% 0 8%; }
body#titlepage .notice { text-align: left; margin: 1.2em 6% 0 6%; font-size: 0.9em; }
body#titlepage .notice p { margin: 0.5em 0; }
body#titlepage hr.sep { margin: 1.4em auto; }
"""


# --------------------------------------------------------------------------
# 5. Assemblage EPUB
# --------------------------------------------------------------------------

def xhtml(title: str, body: str, body_id: str = "") -> str:
    bid = f' id="{body_id}"' if body_id else ""
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        f'<html xmlns="http://www.w3.org/1999/xhtml" '
        f'xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{LANG}" lang="{LANG}">\n'
        f"<head><meta charset=\"utf-8\"/><title>{esc(title)}</title>"
        f'<link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        f"<body{bid}>\n{body}\n</body>\n</html>\n"
    )


def build() -> Path:
    if BUILD.exists():
        shutil.rmtree(BUILD)
    (BUILD / "META-INF").mkdir(parents=True)
    (BUILD / "OEBPS" / "text").mkdir(parents=True)

    (BUILD / "mimetype").write_text("application/epub+zip", encoding="ascii")
    (BUILD / "OEBPS" / "style.css").write_text(CSS, encoding="utf-8")

    # ---- documents
    docs: list[dict] = []
    for idx, (fname, level) in enumerate(SPINE, start=1):
        src = ROOT / fname
        if not src.exists():
            print(f"  ! fichier absent, ignoré : {fname}", file=sys.stderr)
            continue
        md = preprocess(src)
        body = render_markdown(md)
        is_title = fname.startswith("00-")
        body_id = "titlepage" if is_title else ""
        hid = f"doc{idx:02d}"
        title_txt = next((t for lv, _, t in headings_of(body) if lv == 1), fname)
        doc = xhtml(title_txt, body, body_id)
        (BUILD / "OEBPS" / "text" / f"{hid}.xhtml").write_text(doc, encoding="utf-8")
        docs.append({
            "id": hid,
            "file": f"text/{hid}.xhtml",
            "title": title_txt,
            "level": level,
            "headings": headings_of(body),
        })

    # ---- page de titre dédiée : elle remplace le fichier 00-page-de-titre.md,
    #      dont le contenu utile (avertissement de lecture) est reporté ici.
    tp = BUILD / "OEBPS" / "text" / "titlepage.xhtml"
    tp_body = (
        f'<div class="subtitle">{esc(SOUS_TITRE)}</div>'
        '<div class="rule"></div>'
        f'<p class="meta"><strong>{esc(AUTEUR)}</strong></p>'
        f'<p class="meta">Édition du 13 septembre 2026</p>'
        '<div class="rule"></div>'
        '<div class="epigraph">'
        "<p><em>« Nous cherchons un langage formel capable d'exprimer, de déduire et de "
        "transmettre tout savoir — langues naturelles, langues de conteneurs, artefacts — "
        "dont la sémantique soit la dérivation et non une approximation statistique. »</em></p>"
        "<p class=\"meta\">Document de contexte v3.0, §1</p>"
        "</div>"
        '<p class="meta" style="margin-top:2.2em">Établi à partir de 172 fichiers de journal '
        '(266 375 lignes) et 65 documents de doctrine — 237 fichiers, 280 744 lignes.</p>'
        '<p class="meta">36 fichiers, ≈ 124 000 mots.</p>'
        '<hr class="sep"/>'
        '<div class="notice">'
        "<p><strong>Avertissement de lecture.</strong> Cet ouvrage raconte un projet qui a "
        "<strong>changé plusieurs fois de nature</strong> : système de compression sémantique, "
        "puis grammaire d'atomes universels, puis programme expérimental de falsification, puis "
        "système formel de déduction. Il ne présente pas ces changements comme une progression "
        "linéaire. Il les présente comme ils se sont produits : par ruptures, avec des résultats "
        "retirés, des formalismes falsifiés, des records ultérieurement invalidés, et des "
        "documents de doctrine qui contredisent les documents antérieurs.</p>"
        "<p>Toute affirmation du corps du texte est adossée soit à une source datée, soit à un "
        "artefact vérifiable. Lorsque ce n'est pas le cas, cela est écrit. Les contradictions "
        "entre sources ne sont pas lissées : elles sont recensées (Annexe F).</p>"
        "<p><strong>Note d'édition pour cette version EPUB.</strong> Les marques d'état du projet "
        "sont rendues en toutes lettres plutôt qu'en émojis, pour une lecture fiable en "
        "monochrome : OUI / NON / ATTENTION, et [!] / [~] / [i] pour les pastilles de gravité "
        "des contradictions.</p>"
        "</div>"
    )
    tp.write_text(xhtml(TITRE, tp_body, "titlepage"), encoding="utf-8")

    # ---- navigation (nav.xhtml)
    def li_for(d: dict) -> str:
        h = d["headings"]
        sub = [x for x in h if x[0] == 2 and not x[2].startswith(("Théories", "Ce qui"))]
        inner = ""
        if sub:
            items = "".join(
                f'<li><a href="{d["file"]}#{i}">{esc(t)}</a></li>' for _, i, t in sub
            )
            inner = f"<ol>{items}</ol>"
        return (f'<li><a href="{d["file"]}">{esc(d["title"])}</a>{inner}</li>')

    nav_items = ('<li><a href="text/titlepage.xhtml">Page de titre</a></li>'
                 + "".join(li_for(d) for d in docs))
    nav = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
        f'xml:lang="{LANG}" lang="{LANG}">\n'
        "<head><meta charset=\"utf-8\"/><title>Sommaire</title>"
        '<link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        "<body>\n"
        '<nav epub:type="toc" id="toc"><h1>Sommaire</h1>\n'
        f"<ol>{nav_items}</ol>\n</nav>\n"
        '<nav epub:type="landmarks" hidden="hidden"><h2>Repères</h2><ol>'
        '<li><a epub:type="titlepage" href="text/titlepage.xhtml">Page de titre</a></li>'
        '<li><a epub:type="bodymatter" href="text/doc01.xhtml">Début</a></li>'
        "</ol></nav>\n</body></html>\n"
    )
    (BUILD / "OEBPS" / "nav.xhtml").write_text(nav, encoding="utf-8")

    # ---- toc.ncx (repli EPUB 2 pour les liseuses anciennes)
    points = [
        '<navPoint id="np0" playOrder="0">'
        f'<navLabel><text>Page de titre</text></navLabel>'
        '<content src="text/titlepage.xhtml"/></navPoint>'
    ]
    for i, d in enumerate(docs, start=1):
        points.append(
            f'<navPoint id="np{i}" playOrder="{i}">'
            f'<navLabel><text>{esc(d["title"])}</text></navLabel>'
            f'<content src="{d["file"]}"/></navPoint>'
        )
    ncx = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">\n'
        f'<head><meta name="dtb:uid" content="{UUID}"/>'
        '<meta name="dtb:depth" content="1"/>'
        '<meta name="dtb:totalPageCount" content="0"/>'
        '<meta name="dtb:maxPageNumber" content="0"/></head>\n'
        f"<docTitle><text>{esc(TITRE)}</text></docTitle>\n"
        f"<navMap>{''.join(points)}</navMap>\n</ncx>\n"
    )
    (BUILD / "OEBPS" / "toc.ncx").write_text(ncx, encoding="utf-8")

    # ---- OPF
    manifest = [
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '<item id="css" href="style.css" media-type="text/css"/>',
    ]
    # la page de titre ouvre le livre
    manifest.append('<item id="tp" href="text/titlepage.xhtml" media-type="application/xhtml+xml"/>')
    spine = ['<itemref idref="tp"/>']
    for i, d in enumerate(docs, start=1):
        mid = f"x{i}"
        manifest.append(
            f'<item id="{mid}" href="{d["file"]}" media-type="application/xhtml+xml"/>'
        )
        spine.append(f'<itemref idref="{mid}"/>')

    opf = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
        'unique-identifier="bookid" xml:lang="fr">\n'
        '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'<dc:identifier id="bookid">{UUID}</dc:identifier>\n'
        f"<dc:title>{esc(TITRE)}</dc:title>\n"
        f"<dc:creator>{esc(AUTEUR)}</dc:creator>\n"
        f"<dc:language>{LANG}</dc:language>\n"
        f"<dc:date>{DATE}</dc:date>\n"
        "<dc:publisher>Projet Panini</dc:publisher>\n"
        "<dc:subject>Philosophie</dc:subject>\n"
        "<dc:subject>Linguistique computationnelle</dc:subject>\n"
        "<dc:subject>Sémantique formelle</dc:subject>\n"
        "<dc:rights>Voir LICENSE du dépôt</dc:rights>\n"
        "<dc:description>Histoire chronologique et registre des théories du projet Panini "
        "(2025-2026), reconstitués à partir du dépouillement intégral des journaux de bord.</dc:description>\n"
        '<meta property="dcterms:modified">2026-09-13T12:00:00Z</meta>\n'
        "</metadata>\n<manifest>\n" + "\n".join(manifest) + "\n</manifest>\n"
        f'<spine toc="ncx">\n' + "\n".join(spine) + "\n</spine>\n</package>\n"
    )
    (BUILD / "OEBPS" / "content.opf").write_text(opf, encoding="utf-8")

    # ---- container.xml
    (BUILD / "META-INF" / "container.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<container version="1.0" '
        'xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
        "<rootfiles><rootfile full-path=\"OEBPS/content.opf\" "
        'media-type="application/oebps-package+xml"/></rootfiles>\n</container>\n',
        encoding="utf-8",
    )

    # ---- zip EPUB (mimetype en premier, non compressé)
    target = OUT_DIR / "Panini-Theories-dun-projet-2025-2026.epub"
    if target.exists():
        target.unlink()
    with zipfile.ZipFile(target, "w") as z:
        z.write(BUILD / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        for path in sorted(BUILD.rglob("*")):
            if path.is_dir() or path.name == "mimetype":
                continue
            arc = path.relative_to(BUILD).as_posix()
            z.write(path, arc, compress_type=zipfile.ZIP_DEFLATED)

    return target


if __name__ == "__main__":
    out = build()
    size = out.stat().st_size
    print(f"EPUB écrit : {out}")
    print(f"Taille     : {size/1024/1024:.2f} Mo")
