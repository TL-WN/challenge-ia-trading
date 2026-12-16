import os
d=os.path.dirname(os.path.abspath(__file__))
base=os.path.join(d,"t27_chaine_dollars.py") if os.path.exists(os.path.join(d,"t27_chaine_dollars.py")) else os.path.join(d,"t27.py")
src=open(base).read().split("for fp in")[0]
src=src.replace("tm=30):","tm=30,lock_lat=False):").replace("                if L>=lock: kind=\"lock\"","                if lock_lat and L>=lock: kind=\"lock\"")
src=src.replace("    E=100.0;","    global G,K,NC; G=K=0.0; NC=0\n    E=100.0;")
src=src.replace("        if E<=floor or E>=lock: break","        if E<=floor or E>=lock: break\n        if GATE_N and NC>=GATE_N and K>=G: break")
src=src.replace("        pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]);","        G+=q*(ex[0]-f)*sd; K+=c*q*(f+ex[0]); NC+=1; pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]);")
assert "lock_lat and" in src and "GATE_N and" in src and "NC+=1" in src
exec(src)
for GATE_N in (0,2,3,4):
  for fp in (0.025,0.05,0.08,0.10,0.20):
    for c in (0.0005,0.002):
      R=sim(fp,c,True)
      print(GATE_N,fp,c,"E",R[0],"n",R[1],"brut",round(G,2),"couts",round(K,2),R[5],R[6][-1][0])
