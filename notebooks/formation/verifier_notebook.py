#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rejoue le notebook de formation en mode script (aucun Jupyter requis).

Usage :
    python3 verifier_notebook.py [--notebook CHEMIN] [--rapide] [--silencieux]

  --rapide       saute les cellules lourdes (parties 4-5 : ℚ et ℝ)
  --silencieux   n'affiche que le bilan final

Le script exécute les cellules de code DANS L'ORDRE, dans le même espace de noms,
et rapporte pour chacune : durée, verdict, et la première ligne d'erreur le cas
échéant. Code de sortie 0 si tout passe, 1 sinon.

Le mode d'exécution (DÉPÔT / AUTONOME) est déterminé par le notebook lui-même :
lancez ce script depuis la racine du dépôt Panini, ou définissez
PANINI_RESEARCH_PATH vers le sous-dépôt research/.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import sys
import time
import traceback

RACINE = os.path.dirname(os.path.abspath(__file__))
NOTEBOOK = os.path.join(RACINE, "FORMATION_NOYAU_MATHEMATIQUE.ipynb")

# Cellules sautées en mode --rapide (sous-chaîne reconnaissable)
LOURDES = ("noyau_rationnels()", "noyau_reels_sup", "verifier_reels", "noyau_reels_zero",
           "noyau_entiers()", "noyau_reflexion()")

# Noyaux construits par les cellules lourdes : en mode --rapide ils n'existent
# pas. On les déclare à None pour que les cellules gardées par un test
# (`if kQ is not None:`) se contentent d'afficher « (mode autonome) ».
NOYAUX_DES_CELLULES_LOURDES = ("kQ", "kQo", "kRs", "kRz", "kZ", "kR")


def charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--notebook", default=NOTEBOOK)
    ap.add_argument("--rapide", action="store_true",
                    help="saute les cellules lourdes (ℚ, ℝ, réflexion)")
    ap.add_argument("--silencieux", action="store_true")
    args = ap.parse_args()

    if not os.path.isfile(args.notebook):
        print("notebook introuvable :", args.notebook, file=sys.stderr)
        return 2

    # On force le module `nipada` à venir du dépôt s'il est trouvable, comme le
    # fait la cellule de bootstrap du notebook.
    for cand in (os.environ.get("PANINI_RESEARCH_PATH"),
                 os.path.join(os.getcwd(), "research"),
                 os.path.join(os.path.dirname(os.getcwd()), "research")):
        if cand and os.path.isfile(os.path.join(cand, "src", "nipada",
                                                "formalkernel", "cic.py")):
            sys.path.insert(0, os.path.join(os.path.abspath(cand), "src"))
            break

    nb = charger(args.notebook)
    espace: dict = {"__name__": "__main__"}
    if args.rapide:
        # évite les NameError en cascade dans les cellules qui suivent un saut
        espace.update({nom: None for nom in NOYAUX_DES_CELLULES_LOURDES})
    total = 0.0
    faits = 0
    echecs = []

    for i, cellule in enumerate(nb["cells"]):
        if cellule["cell_type"] != "code":
            continue
        source = "".join(cellule["source"])
        if not source.strip():
            continue
        if args.rapide and any(m in source for m in LOURDES):
            if not args.silencieux:
                print("[%02d] SAUTÉE  (--rapide)" % i)
            continue
        tampon = io.StringIO()
        debut = time.time()
        ancien = sys.stdout
        sys.stdout = tampon
        try:
            exec(compile(source, "<cellule %d>" % i, "exec"), espace)
            duree = time.time() - debut
            total += duree
            faits += 1
            sys.stdout = ancien
            if not args.silencieux:
                print("[%02d] %6.1f s  OK" % (i, duree))
                for ligne in tampon.getvalue().rstrip().split("\n")[:6]:
                    print("        | " + ligne[:140])
        except Exception:
            sys.stdout = ancien
            echecs.append((i, sys.exc_info()))
            print("[%02d] %6.1f s  ÉCHEC" % (i, time.time() - debut))
            print(tampon.getvalue()[-1500:])
            traceback.print_exc()

    print()
    print("=" * 70)
    print("%d cellule(s) exécutée(s), %d échec(s), %.1f s au total"
          % (faits, len(echecs), total))
    print("=" * 70)
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
