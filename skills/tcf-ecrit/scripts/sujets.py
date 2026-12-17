#!/usr/bin/env python3
"""Banque de sujets TCF (expression écrite) : index, tirage, échantillons, test de l'intrus.

Toutes les sorties sont en JSON (UTF-8). Un sujet est identifié par « tache:id » (ex. 1:284),
car un même id peut exister dans deux tâches.

Commandes :
  stats        [--tache N]                          nombre de sujets, catégories, structures
  categories   --tache N                            les 10 catégories avec leur poids
  tirer-categorie --tache N [--seed S]              une catégorie au hasard (pondérée par le nombre de sujets)
  tirer        --tache N [--categorie ID] [--mode frequence|uniforme] [--exclure 1:262,1:284] [--seed S]
  echantillon  --tache N --categorie ID [--n 3] [--exclure ...] [--seed S]
  voir         --tache N --id ID
  chercher     --tache N MOT
  melanger     --tache N --categorie ID --candidat FICHIER --cle FICHIER [--leurres 7] [--seed S]
               série à l'aveugle : le candidat + des sujets authentiques de la même tâche, typographie uniformisée
  seuil        [--taille 8] [--relecteurs 3] [--alpha 0.05]
               nombre de votes à partir duquel la détection du candidat ne s'explique plus par le hasard
"""
import argparse, json, math, random, re, sys
from pathlib import Path

BANQUE = Path(__file__).resolve().parent.parent / "information" / "sujets.json"


def charger():
    if not BANQUE.exists():
        json.dump({"erreur": "banque de sujets absente", "attendu": str(BANQUE),
                   "aide": "Le dépôt public ne contient pas la banque. Voir la section « Banque de sujets » du README pour le format."},
                  sys.stdout, ensure_ascii=False, indent=1)
        sys.exit(2)
    with open(BANQUE, encoding="utf-8") as f:
        return json.load(f)


def cle(s):
    return f"{s['tache']}:{s['id']}"


def texte(s):
    """Texte du sujet tel qu'il est stocké (sans mise en page d'examen)."""
    if s["tache"] == 3:
        return f"{s['theme']}\n\nDocument 1\n{s['documents'][0]}\n\nDocument 2\n{s['documents'][1]}"
    return s["consigne"]


def normaliser(t):
    """Uniformise la typographie pour la série à l'aveugle : un sujet ne doit pas se trahir par sa ponctuation."""
    t = re.sub(r"\(?\s*\d+\s*mots\s*minimum\s*/\s*\d+\s*mots\s*maximum\s*\)?\.?", "", t)
    t = t.replace("[email\u00a0protected]", "adresse@exemple.fr").replace("[email protected]", "adresse@exemple.fr")
    t = re.sub(r"[«»“”\"]", "", t)
    t = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "", t)
    lignes = [re.sub(r"\s+", " ", l).strip() for l in t.strip().split("\n")]
    t = "\n".join(lignes)
    t = re.sub(r" +([,.])", r"\1", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def queue_binomiale(n, p, m):
    """P(X >= m) pour X ~ Binomiale(n, p)."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(m, n + 1))


def filtrer(sujets, tache=None, categorie=None, exclure=()):
    out = [s for s in sujets if (tache is None or s["tache"] == tache)
           and (categorie is None or s["categorie_id"] == categorie) and cle(s) not in exclure]
    return out


def sortie(obj):
    json.dump(obj, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("commande", choices=["stats", "categories", "tirer-categorie", "tirer", "echantillon", "voir", "chercher", "melanger", "seuil"])
    p.add_argument("mot", nargs="?")
    p.add_argument("--tache", type=int, choices=[1, 2, 3])
    p.add_argument("--categorie", type=int)
    p.add_argument("--id", type=int)
    p.add_argument("--n", type=int, default=3)
    p.add_argument("--mode", choices=["frequence", "uniforme"], default="frequence")
    p.add_argument("--exclure", default="")
    p.add_argument("--seed")
    p.add_argument("--candidat")
    p.add_argument("--cle")
    p.add_argument("--leurres", type=int, default=7)
    p.add_argument("--taille", type=int, default=8)
    p.add_argument("--relecteurs", type=int, default=3)
    p.add_argument("--alpha", type=float, default=0.05)
    a = p.parse_args()
    b = charger()
    sujets, meta = b["sujets"], b["meta"]
    rng = random.Random(a.seed)
    exclure = {x.strip() for x in a.exclure.split(",") if x.strip()}
    besoin_tache = a.commande not in ("stats", "seuil")
    if besoin_tache and a.tache is None:
        p.error("--tache est obligatoire pour cette commande")

    def cats(t):
        d = {}
        for s in filtrer(sujets, t):
            c = d.setdefault(s["categorie_id"], {"categorie_id": s["categorie_id"], "categorie": s["categorie"], "sujets": 0, "frequence_totale": 0})
            c["sujets"] += 1
            c["frequence_totale"] += s["frequence"]
        return sorted(d.values(), key=lambda c: -c["frequence_totale"])

    if a.commande == "seuil":
        n, k = a.relecteurs, a.taille
        table = [{"votes_min": m, "probabilite_par_hasard": round(queue_binomiale(n, 1 / k, m), 4)} for m in range(1, n + 1)]
        ok = [r["votes_min"] for r in table if r["probabilite_par_hasard"] <= a.alpha]
        return sortie({"taille_de_la_serie": k, "relecteurs": n, "hasard_par_relecteur": round(1 / k, 4), "alpha": a.alpha, "table": table,
                       "seuil": ok[0] if ok else None,
                       "lecture": (f"Réécrire le sujet si au moins {ok[0]} relecteur(s) sur {n} désignent le candidat." if ok
                                   else "Aucun seuil ne passe sous alpha : agrandir la série ou ajouter des relecteurs. Ne rien conclure du test.")})
    if a.commande == "stats":
        out = {"source": meta["source"], "extrait_le": meta["extrait_le"], "taches": {}}
        for t in ([a.tache] if a.tache else [1, 2, 3]):
            ss = filtrer(sujets, t)
            st = {}
            for s in ss:
                k = s.get("structure") or ("deux_documents" if t == 3 else "non_classe")
                st[k] = st.get(k, 0) + 1
            out["taches"][str(t)] = {"sujets": len(ss), "limites_mots": meta["limites_mots"][str(t)], "structures": st, "categories": cats(t)}
        return sortie(out)
    if a.commande == "categories":
        return sortie(cats(a.tache))
    if a.commande == "tirer-categorie":
        cs = cats(a.tache)
        return sortie(rng.choices(cs, weights=[c["sujets"] for c in cs])[0])
    pool = filtrer(sujets, a.tache, a.categorie, exclure)
    if a.commande == "voir":
        r = [s for s in filtrer(sujets, a.tache) if s["id"] == a.id]
        return sortie(r[0] if r else {"erreur": "sujet introuvable"})
    if a.commande == "chercher":
        m = (a.mot or "").lower()
        return sortie([{"cle": cle(s), "categorie": s["categorie"], "frequence": s["frequence"], "extrait": texte(s)[:160]} for s in pool if m in texte(s).lower()])
    if not pool:
        return sortie({"erreur": "aucun sujet ne correspond (catégorie inconnue ou tout est exclu)"})
    if a.commande == "tirer":
        w = [s["frequence"] if a.mode == "frequence" else 1 for s in pool]
        s = dict(rng.choices(pool, weights=w)[0])
        s["cle"] = cle(s)
        s["limites_mots"] = meta["limites_mots"][str(a.tache)]
        return sortie(s)
    if a.commande == "echantillon":
        if a.categorie is None:
            p.error("--categorie est obligatoire")
        k = min(max(a.n, 3), len(pool))
        return sortie({"categorie": pool[0]["categorie"], "sujets_dans_la_categorie": len(pool), "echantillon": [dict(s, cle=cle(s)) for s in rng.sample(pool, k)]})
    if a.commande == "melanger":
        if a.categorie is None or not a.candidat or not a.cle:
            p.error("--categorie, --candidat et --cle sont obligatoires")
        cand = normaliser(Path(a.candidat).read_text(encoding="utf-8"))
        nb = max(a.leurres, 2)
        meme = rng.sample(pool, min(len(pool), max(2, nb // 3)))
        autres = [s for s in filtrer(sujets, a.tache, None, exclure) if s["categorie_id"] != a.categorie]
        reste = rng.sample(autres, min(len(autres), nb - len(meme)))
        items = [{"origine": cle(s), "texte": normaliser(texte(s))} for s in meme + reste] + [{"origine": "candidat", "texte": cand}]
        rng.shuffle(items)
        lettres = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        k = len(items)
        Path(a.cle).write_text(json.dumps({"taille": k, "hasard_par_relecteur": round(1 / k, 4), "lettres": {lettres[i]: it["origine"] for i, it in enumerate(items)}}, ensure_ascii=False), encoding="utf-8")
        return sortie({"tache": a.tache, "nombre_de_sujets": k, "sujets": [{"lettre": lettres[i], "texte": it["texte"]} for i, it in enumerate(items)]})

if __name__ == "__main__":
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
