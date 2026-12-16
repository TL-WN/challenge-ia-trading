src=open(__file__.replace("t27_latent_contre_entrees.py","t27_chaine_dollars.py")).read().split("for fp in")[0]
src=src.replace("def sim(fp,c,lat_exit_cost=True,lock=110.0,floor=75.0,tm=30):","def sim(fp,c,lat_exit_cost=True,lock=110.0,floor=75.0,tm=30,latent=True):")
src=src.replace("                if L>=lock: kind=\"lock\"\n                elif L<=floor: kind=\"floor\"\n                elif b","                if latent and L>=lock: kind=\"lock\"\n                elif latent and L<=floor: kind=\"floor\"\n                elif b")
assert "latent and L>=lock" in src
exec(src)
for fp in (0.05,0.08,0.10,0.20):
  for c in (0.0005,0.002):
    a=sim(fp,c,True,latent=True); b=sim(fp,c,True,latent=False)
    print(fp,c,"LATENT",a[:6],"| GATE",b[:6]," lastG",b[6][-1])
