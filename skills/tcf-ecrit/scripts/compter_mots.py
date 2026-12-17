#!/usr/bin/env python3
"""Compte les mots d'une copie selon la règle du TCF : 1 mot = tout ensemble de signes entre deux espaces.

Usage :
  python3 compter_mots.py --tache N [FICHIER]      (sans FICHIER : lit l'entrée standard)
  python3 compter_mots.py --tache 3 --parties FICHIER   (ajoute le compte par paragraphe)

Sortie JSON : mots (règle officielle), mots_sans_ponctuation (signes de ponctuation isolés exclus),
limites, statut (trop_court | conforme | trop_long), ecart, et pour --parties le détail par paragraphe.
"""
import argparse, json, re, sys

LIMITES = {1: (60, 120), 2: (120, 150), 3: (120, 180)}
PARTIES_T3 = [(40, 60), (80, 120)]


def compter(t):
    jetons = t.split()
    return len(jetons), sum(1 for j in jetons if any(c.isalnum() for c in j))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("fichier", nargs="?")
    p.add_argument("--tache", type=int, choices=[1, 2, 3], required=True)
    p.add_argument("--parties", action="store_true")
    a = p.parse_args()
    t = open(a.fichier, encoding="utf-8").read() if a.fichier else sys.stdin.read()
    brut, net = compter(t)
    lo, hi = LIMITES[a.tache]
    statut = "trop_court" if net < lo else "trop_long" if net > hi else "conforme"
    out = {"tache": a.tache, "mots": brut, "mots_sans_ponctuation": net, "limites": [lo, hi], "statut": statut,
           "ecart": (net - lo) if net < lo else (net - hi) if net > hi else 0,
           "regle": "Le statut utilise mots_sans_ponctuation. Si mots et mots_sans_ponctuation donnent deux statuts différents, signaler le cas limite."}
    if (brut < lo) != (net < lo) or (brut > hi) != (net > hi):
        out["cas_limite"] = True
    if a.parties:
        paras = [x for x in re.split(r"\n\s*\n", t.strip()) if x.strip()]
        out["paragraphes"] = [{"n": i + 1, "mots": compter(x)[1], "debut": " ".join(x.split()[:6])} for i, x in enumerate(paras)]
        if a.tache == 3:
            out["repartition_usuelle_t3"] = {"partie_1": PARTIES_T3[0], "partie_2": PARTIES_T3[1], "note": "indicatif ; seul le total 120-180 est éliminatoire"}
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
