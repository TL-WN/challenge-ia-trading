# IA3 - T34 v2 : les 7 cas de t34.py (relu sans modification) + T36 (la mise a plat suit flat_utc de la fiche, pas FLAT=18:55 en dur).
# Usage : python3 ia3/data/t34_v2.py [--lanceur banc_portable.py]   (--lanceur : contre-epreuve seulement)
import json,os,subprocess,sys
d=os.path.dirname(os.path.abspath(__file__)); env={k:v for k,v in os.environ.items() if k!="IA3_DOSSIER"}
LAN=sys.argv[sys.argv.index("--lanceur")+1] if "--lanceur" in sys.argv else "banc_fiche.py"
src=open(os.path.join(d,"t34.py")).read().replace('"banc_fiche.py"',repr(LAN))
p=subprocess.run([sys.executable,"-c",src.replace("__file__",repr(os.path.join(d,"t34.py")))],capture_output=True,text=True,env=env,cwd=d)
print(p.stdout.strip()); ok34=p.stdout.strip().endswith("7/7")
q=subprocess.run([sys.executable,os.path.join(d,LAN),"detail_variantes.py",os.path.join(d,"fiche_test_flat_1650_9dec.json")],capture_output=True,text=True,env=env,cwd=d)
try:
    tr={t["entree"]+" "+t["sym"]:t for t in json.loads(q.stdout.strip().splitlines()[-1])["T'"]["5pb"]["trades"]}
    a=tr.get("16:35 ETH",{}); b=tr.get("19:30 BTC")
    ok36=a.get("sortie")=="flat_fomc" and a.get("h_sortie")=="16:50" and b is not None
    det="16:35 ETH %s %s ; 19:30 BTC %s" % (a.get("sortie"),a.get("h_sortie"),"pris" if b else "absent")
except Exception as e: ok36=False; det="erreur : %s" % (q.stderr.strip().splitlines()[-1:] or [e])
print("PASS" if ok36 else "FAIL","T36 mise a plat selon la fiche (FOMC fictif 16:50) |",det)
n=(7 if ok34 else int(p.stdout.strip().split()[-1].split("/")[0]) if p.stdout.strip() else 0)+ok36
print("T34v2 %s %d/8 (lanceur %s)" % ("PASS" if n==8 else "FAIL",n,LAN)); sys.exit(0 if n==8 else 1)
