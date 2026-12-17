# IA3 - lanceur banc_fiche : comme banc_portable.py, plus 3 garde-fous avant tout jour scelle.
# 1) la fiche passee en argument atteint vraiment le banc (selection_ratio_t_prime.py ecrasait sys.argv : T' tournait toujours sur fiche_exemple_9dec) ;
# 2) annonce sans flat_utc acceptee (correctif v1.3 applique a la lecture de variantes_v1_2.py, donc aussi pour le gel v2) ;
# 3) refus si la date de la fiche != date de la 1re barre du dossier de donnees (fiche du 10 dec. + prix du 9 dec. = chiffres faux sans erreur).
# Ne modifie aucun fichier. Usage : python3 banc_fiche.py variantes_v2r2_rodage.py chemin/fiche.json
import builtins,io,json,os,sys
d=os.path.dirname(os.path.abspath(__file__)); R=os.path.normpath(os.path.join(d,"..","..")); _open=builtins.open
if len(sys.argv)<3: sys.exit("usage : banc_fiche.py script.py fiche.json")
S,FI=os.path.join(d,sys.argv[1]),os.path.abspath(sys.argv[2]); F=json.load(_open(FI))
D=os.environ.get("IA3_DOSSIER") or os.path.join(R,F.get("dossier","claude/data/yahoo_9dec"))
B=os.path.join(D,"BTC-USD.csv")
if not os.path.exists(B): sys.exit("REFUS : pas de donnees %s pour la fiche %s" % (B,F.get("date")))
with _open(B) as f: f.readline(); j=f.readline()[:10]
if j!=F.get("date"): sys.exit("REFUS : fiche %s mais 1re barre du %s (%s)" % (F.get("date"),j,D))
os.environ["IA3_DOSSIER"]=D.rstrip(os.sep)+os.sep
ABS="/workspace/trading/lev100/ia3_chain_exec.py"; LOC=os.path.join(d,"moteur","ia3_chain_exec.py")
P13=("for e in F['evenements']]+[(H(F['seance']","for e in F['evenements'] if e.get('flat_utc')]+[(H(F['seance']")
ARG='sys.argv=[os.path.join(d,"variantes_v2_rodage.py")]'
def op(p,*a,**k):
    f=_open(p,*a,**k)
    if str(p).endswith(".py") and "b" not in (a[0] if a else k.get("mode","r")):
        s=f.read(); f.close(); s=s.replace(ABS,LOC)
        if str(p).endswith("variantes_v1_2.py") and not S.endswith("variantes_v1_3.py"): s=s.replace(*P13)  # v1.3 le fait deja
        if str(p).endswith("selection_ratio_t_prime.py"): assert s.count(ARG)==1; s=s.replace(ARG,ARG[:-1]+","+repr(FI)+"]")
        assert "/workspace/trading" not in s, p
        return io.StringIO(s)
    return f
builtins.open=op; sys.argv=[S,FI]
exec(compile(_open(S).read(),S,"exec"),{"__file__":S,"__name__":"__main__"})
