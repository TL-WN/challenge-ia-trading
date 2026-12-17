# IA3 - T34 : garde-fous du lanceur banc_fiche.py, verifies automatiquement. Jour VU (9 dec.) : rodage. Ne modifie aucun fichier.
# Usage (depuis un clone) : python3 ia3/data/t34.py
import json,os,subprocess,sys,tempfile
d=os.path.dirname(os.path.abspath(__file__)); env={k:v for k,v in os.environ.items() if k!="IA3_DOSSIER"}
def run(s,f,e=None):
    p=subprocess.run([sys.executable,os.path.join(d,"banc_fiche.py"),s,f],capture_output=True,text=True,env=dict(env,**(e or {})),cwd=d)
    l=p.stdout.splitlines(); return p.returncode,(l[1] if len(l)>1 else ""),p.stderr.strip().splitlines()[-1:] 
def tete(l): x=[c.split() for c in l.split("|")]; return [x[1][0],x[1][1],x[2][0],x[2][1]] if len(x)>2 else []
EX,TS,SA=os.path.join(d,"fiche_exemple_9dec.json"),os.path.join(d,"fiche_test_sans_flat_9dec.json"),os.path.join(d,"fiche_test_sans_annonce_9dec.json")
F10=os.path.join(d,"fiches_brouillon","fiche_2026-12-10.json"); Y9=os.path.normpath(os.path.join(d,"..","..","claude","data","yahoo_9dec"))
cas=[("T34a v2r2 fiche exemple",run("variantes_v2r2_rodage.py",EX),["96.55","4","91.8","4"]),
     ("T34b v2r2 annonce sans flat",run("variantes_v2r2_rodage.py",TS),["96.55","4","91.8","4"]),
     ("T34c v2 annonce sans flat (KeyError avant)",run("variantes_v2_rodage.py",TS),["96.1","4","91.69","4"]),
     ("T34d v1.3 fiche exemple",run("variantes_v1_3.py",EX),["102.29","11","89.22","11"]),
     ("T34e v2r2 sans annonce : la fiche agit sur T'",run("variantes_v2r2_rodage.py",SA),["90.52","5","86.4","5"]),
     ("T34f fiche 10 dec. sans donnees",run("variantes_v2r2_rodage.py",F10),"REFUS"),
     ("T34g fiche 10 dec. + prix du 9 dec.",run("variantes_v2r2_rodage.py",F10,{"IA3_DOSSIER":Y9}),"REFUS")]
ok=0
for n,(rc,l,err),att in cas:
    p=(rc!=0 and any("REFUS" in x for x in err)) if att=="REFUS" else (rc==0 and tete(l)==att)
    ok+=p; print("PASS" if p else "FAIL",n,"|",(err[0] if att=="REFUS" and err else " ".join(tete(l))))
print("T34 %s %d/%d" % ("PASS" if ok==len(cas) else "FAIL",ok,len(cas)))
