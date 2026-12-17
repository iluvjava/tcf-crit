#!/usr/bin/env python3
"""Base de référence : grilles modèles et copies étalonnées par niveau NCLC (non officielles).

Usage :
  python3 exemples.py lister
  python3 exemples.py grille --tache N              la grille de référence de la tâche N
  python3 exemples.py copies --tache N [--niveau 5|7|10]   les copies étalonnées (toutes ou une seule)
  python3 exemples.py voir --tache N                sujet + grille + copies
"""
import argparse, json, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "information" / "exemples.json"
BANQUE = Path(__file__).resolve().parent.parent / "information" / "sujets.json"


def sujet_de(cle):
    """Texte du sujet de référence, lu dans la banque si elle est présente."""
    if not BANQUE.exists():
        return "Banque absente : placer sujets.json dans information/ pour lire ce sujet."
    t, i = (int(x) for x in cle.split(":"))
    for s in json.load(open(BANQUE, encoding="utf-8"))["sujets"]:
        if s["tache"] == t and s["id"] == i:
            return {"theme": s["theme"], "documents": s["documents"]} if t == 3 else s["consigne"]
    return "Sujet de référence absent de la banque."


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("commande", choices=["lister", "grille", "copies", "voir"])
    p.add_argument("--tache", type=int, choices=[1, 2, 3])
    p.add_argument("--niveau", type=int)
    a = p.parse_args()
    d = json.load(open(BASE, encoding="utf-8"))
    if a.commande == "lister":
        out = {"avertissement": d["meta"]["avertissement"], "exemples": [{"tache": e["tache"], "sujet": e["sujet_cle"], "copies": [{"niveau_nclc": c["niveau_nclc"], "note_sur_20": c["note_sur_20"], "mots": c["mots"]} for c in e["copies"]]} for e in d["exemples"]]}
    else:
        if a.tache is None:
            p.error("--tache est obligatoire")
        e = next(x for x in d["exemples"] if x["tache"] == a.tache)
        if a.commande == "grille":
            out = {"sujet_cle": e["sujet_cle"], "sujet": sujet_de(e["sujet_cle"]), "grille": e["grille"]}
        elif a.commande == "copies":
            out = {"sujet_cle": e["sujet_cle"], "copies": [c for c in e["copies"] if a.niveau is None or c["niveau_nclc"] == a.niveau]}
        else:
            out = dict(e, sujet=sujet_de(e["sujet_cle"]))
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
