import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"t27_chaine_dollars.py" if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),"t27_chaine_dollars.py")) else "t27.py")).read().split("for fp in")[0]
src=src.replace("tm=30):","tm=30,lock_lat=False):").replace("                if L>=lock: kind=\"lock\"","                if lock_lat and L>=lock: kind=\"lock\"")
src=src.replace("    E=100.0;","    global G,K,N; G=K=N=0.0\n    E=100.0;")
src=src.replace("        pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]);","        G+=q*(ex[0]-f)*sd; K+=c*q*(f+ex[0]); N+=q*(f+ex[0]); pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]);")
assert "lock_lat and" in src and "global G" in src and "G+=" in src
exec(src)
for fp in (0.025,0.05,0.08,0.10,0.20):
  for c in (0.0005,0.002):
    R=sim(fp,c,True)
    print(fp,c,"E",R[0],"n",R[1],"brut",round(G,2),"couts",round(K,2),"notionnel",round(N,0),"rot",round(N/100,1),R[5])
