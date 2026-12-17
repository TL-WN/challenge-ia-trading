# IA3 - t35_depassement.py : liste chaque trade de T' qui perd plus de 1,00 f (le stop est dimensionne pour perdre f),
# avec motif de sortie et annonces de la fiche de reference dont la fenetre [blackout] contient l'entree ou la sortie.
# Usage : python3 lancer_jour_v2.py fiche.json | python3 t35_depassement.py fiche_reference.json
import json,sys
v=json.load(sys.stdin)["variantes"]["T'"]; REF=json.load(open(sys.argv[1])); f=0.05; n=0
H=lambda s:int(s[:2])*60+int(s[3:5])
for c in ("5pb","20pb"):
    E=100.0
    for t in v[c]["trades"]:
        p=t["E_apres"]-E; x=-p/(f*E)
        if x>1.0:
            ev=[e["nom"] for e in REF.get("evenements",[]) if any(H(e["blackout_utc"][0])<=H(h)<=H(e["blackout_utc"][1]) for h in (t["entree"],t["h_sortie"]))]
            n+=1; print("DEPASSEMENT",c,t["entree"],t["sym"],t["sortie"],t["h_sortie"],"perte %.3f f" % x,"annonce:",",".join(ev) or "aucune")
        E=t["E_apres"]
print("T35 : %d trade(s) au-dela de 1,00 f" % n)
