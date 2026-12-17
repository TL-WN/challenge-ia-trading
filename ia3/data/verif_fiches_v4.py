#!/usr/bin/env python3
# IA3 - verif_fiches_v4.py : comme v3, mais la couverture vient d'un fichier de periodes auditees
# (IA3_PERIODES=<csv>, defaut ia3/data/periodes_auditees.csv) et un calendrier vide ne fait plus planter.
# Ancien en-tete v3 :
# accepte deux annonces de meme nom, et chaque jour recoit l'etiquette calendrier couvert / NON couvert.
# IA3_CALENDRIER=<csv> remplace le calendrier de Claude (contre-epreuves).
# controle des fiches de jours scelles SANS lire aucun prix
# Usage : python3 ia3/data/verif_fiches_v4.py [fiche.json ...]   (defaut : ia3/data/fiches_brouillon/*.json)
import os, sys, json, csv, glob, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
CAL = os.environ.get("IA3_CALENDRIER") or os.path.join(R, "claude", "02_calendrier_macro_brouillon.csv")
H = lambda s: int(s[:2]) * 60 + int(s[3:5])
hm = lambda m: "%02d:%02d" % (m // 60, m % 60)
cal = list(csv.DictReader(open(CAL, encoding="utf-8")))
fin_cal = max((l["ts_utc"][:10] for l in cal), default="aucune")
PER = os.environ.get("IA3_PERIODES") or os.path.join(D, "periodes_auditees.csv")
per = list(csv.DictReader(open(PER, encoding="utf-8"))) if os.path.exists(PER) else []
fiches = sys.argv[1:] or sorted(glob.glob(os.path.join(D, "fiches_brouillon", "*.json")))
total_fail = 0; comptes = []; apart = []
for p in fiches:
    F = json.load(open(p, encoding="utf-8")); res = []
    def chk(n, c, d=""): res.append((n, bool(c), d))
    cles = {"version", "date", "dossier", "seance", "evenements"}
    chk("F1 cles", cles <= set(F) and {"derniere_entree_utc", "flat_fin_jour_utc"} <= set(F.get("seance", {})), ",".join(sorted(cles - set(F))))
    d = F.get("date", ""); nom = os.path.basename(p)
    chk("F2 date = nom = dossier", (nom == "fiche_%s.json" % d or "brouillon" not in p) and d.replace("-", "") in F.get("dossier", ""), "%s / %s / %s" % (d, nom, F.get("dossier")))
    s = F["seance"]; de, ff = H(s["derniere_entree_utc"]), H(s["flat_fin_jour_utc"])
    chk("F3 derniere_entree < flat_fin_jour", de < ff, "%s < %s" % (s["derniere_entree_utc"], s["flat_fin_jour_utc"]))
    bad4 = [e["nom"] for e in F["evenements"] if not (H(e["blackout_utc"][0]) < H(e["blackout_utc"][1]) <= 24 * 60)]
    chk("F4 blackout debut < fin", not bad4, ",".join(bad4))
    bad5 = [e["nom"] for e in F["evenements"] if e.get("flat_utc") and H(e["flat_utc"]) > H(e["blackout_utc"][0])]
    chk("F5 flat_utc <= debut blackout", not bad5, ",".join(bad5))
    att = []; vides = []
    for l in cal:
        if l["ts_utc"][:10] == d and "crypto" in l["familles"]:
            if len(l["ts_utc"]) < 16: vides.append(l["evenement"]); continue
            t = H(l["ts_utc"][11:16])
            att.append([hm(t - int(l["blocage_avant_min"])), hm(t + int(l["blocage_apres_min"]))])
    vus = sorted(tuple(e["blackout_utc"]) for e in F["evenements"]); exp = sorted(tuple(v) for v in att)
    chk("F6 evenements = calendrier Claude (crypto)", vus == exp and not vides, "fiche %s / calendrier %s" % (vus, exp) + (" ; HEURE VIDE : %s" % ", ".join(vides) if vides else ""))
    pp = [q for q in per if q["debut"] <= d <= q["fin"]]
    couv = ("audite " + "/".join(sorted({q["types"] for q in pp}))) if pp else "NON audite (calendrier fin %s)" % fin_cal
    wd = dt.date.fromisoformat(d).weekday()
    classe = "compte" if wd < 5 else "a part"; comptes.append(d) if wd < 5 else apart.append(d)
    nf = sum(1 for _, c, _ in res if not c); total_fail += nf
    print("%s : %s [%s, %s]" % (nom, "PASS 6/6" if nf == 0 else "FAIL %d/6" % nf, ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"][wd], classe + ", " + couv))
    for n, c, x in res:
        if not c or "F6" in n: print("   %s %s | %s" % ("PASS" if c else "FAIL", n, x))
jours = sorted(json.load(open(p))["date"] for p in fiches)
if jours:
    a, b = dt.date.fromisoformat(jours[0]), dt.date.fromisoformat(jours[-1])
    manq = [str(a + dt.timedelta(i)) for i in range((b - a).days + 1) if str(a + dt.timedelta(i)) not in jours]
    print("INFO jours sans fiche entre %s et %s : %s" % (jours[0], jours[-1], ", ".join(manq) or "aucun"))
print("JOURS comptes : %d (%s) ; a part : %d (%s)" % (len(comptes), ", ".join(comptes), len(apart), ", ".join(apart)))
print("VERIF fiches " + ("PASS" if total_fail == 0 else "FAIL (%d)" % total_fail))
sys.exit(0 if total_fail == 0 else 1)
