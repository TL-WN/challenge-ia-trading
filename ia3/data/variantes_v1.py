# IA3 - banc des variantes figees de la couche risque (02_proposition_gel_variantes_risque.md)
# Lit le bloc YAML du fichier de gel (pas de parametre en dur) et rejoue temoin + V1..V6 a 5 et 20 pb par cote.
# ATTENTION : la seule chaine disponible ici est celle du 9 decembre (jour VU). Sortie = rodage du banc, pas une validation.
import os,re,sys
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"t27_chaine_dollars.py")).read().split("for fp in")[0]
src=src.replace("tm=30):","tm=30,lock_lat=False,gate_n=0):")
src=src.replace("                if L>=lock: kind=\"lock\"","                if lock_lat and L>=lock: kind=\"lock\"")
src=src.replace("    E=100.0;","    global G,K,NC; G=K=0.0; NC=0\n    E=100.0;")
src=src.replace("        if E<=floor or E>=lock: break","        if E<=floor or E>=lock: break\n        if gate_n and NC>=gate_n and K>=G: break")
src=src.replace("        pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]);","        G+=q*(ex[0]-f)*sd; K+=c*q*(f+ex[0]); NC+=1; pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]);")
assert src.count("lock_lat and")==1 and "gate_n and" in src and "NC+=1" in src
exec(src)
gel=open(os.path.join(d,"..","02_proposition_gel_variantes_risque.md")).read()
blk=gel.split("variantes_risque_v1:")[1].split("```")[0]
V={}
for k,body in re.findall(r"^\s*(V\d+):\s*\{([^}]*)\}",blk,re.M):
    V[k]={a.strip():float(b) if b.strip() not in("on","off") else b.strip()=="on" for a,b in (p.split(":") for p in body.split(","))}
assert len(V)==6, V
T=dict(f=0.05,lock_lat=False,floor_latent_usd=75.0,cost_gate_n=0)
def run(p,c):
    R=sim(p["f"],c,True,floor=p["floor_latent_usd"],lock_lat=p["lock_latent"] if "lock_latent" in p else p["lock_lat"],gate_n=int(p["cost_gate_n"]))
    return R[0],R[1],round(K,2),R[3],R[5]
print("var | E5 n5 drag5 bas5 arret5 | E20 n20 drag20 bas20 arret20 | bat_temoin_5_et_20")
base={c:run(T,c) for c in (0.0005,0.002)}
print("T  |",*base[0.0005],"|",*base[0.002],"| -")
for k,v in V.items():
    p=dict(T); p.update(v); r={c:run(p,c) for c in (0.0005,0.002)}
    ok=all(r[c][0]>base[c][0] for c in r)
    print(k," |",*r[0.0005],"|",*r[0.002],"|",ok)
