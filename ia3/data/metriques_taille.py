# IA3 - metriques_taille.py : P&L par unite de f, plus bas E en cloture de trade, pire trade, perte max en f, pour T', V5, V6.
# Entree : la sortie JSON complete (sans --court) de lancer_jour_v2.py. Usage : python3 lancer_jour_v2.py fiche.json | python3 metriques_taille.py
import json,sys
v=json.load(sys.stdin)["variantes"]; F={"T'":0.05,"V5":0.025,"V6":0.08}
print("var | cout | pnl $ | pnl/(f*100) | plus bas E | pire trade $ | perte max en f")
for k,f in F.items():
    for c in ("5pb","20pb"):
        E=100.0; mx=0.0; mn=100.0; pire=0.0
        for t in v[k][c]["trades"]:
            p=t["E_apres"]-E; pire=min(pire,p); mx=max(mx,-p/(f*E)); E=t["E_apres"]; mn=min(mn,E)
        print(k,"|",c,"|",round(E-100,2),"|",round((E-100)/(f*100),3),"|",mn,"|",round(pire,2),"|",round(mx,3))
