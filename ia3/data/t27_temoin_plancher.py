import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"t27_chaine_dollars.py")).read().split("for fp in")[0]
src=src.replace("tm=30):","tm=30,lock_lat=False):")
src=src.replace("                if L>=lock: kind=\"lock\"","                if lock_lat and L>=lock: kind=\"lock\"")
assert "lock_lat and L>=lock" in src
exec(src)
for fp in (0.05,0.08,0.10,0.20):
  for c in (0.0005,0.002):
    row=[]
    for fl in (70.0,75.0,80.0):
      R=sim(fp,c,True,floor=fl); row.append((fl,R[0],R[1],R[3],R[5],R[6][-1][3]))
    print(fp,c,row)
