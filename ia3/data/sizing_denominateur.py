# IA3 - denominateur de la taille : r + 2c*prix (mon moteur) contre r seul (rulebook IA2 l. 37), sur le temoin T' du gel v2 (brouillon).
# Ne modifie aucun fichier : remplace a la lecture une ligne de t27_chaine_dollars.py. Jour VU (9 dec.) : rodage, pas validation.
# Usage : python3 sizing_denominateur.py [ia3|ia2]
import builtins,os,sys,io
d=os.path.dirname(os.path.abspath(__file__)); mode=sys.argv[1] if len(sys.argv)>1 else "ia3"
_open=builtins.open
OLD="q=min(fp*E/(R1+2*c*f),100*E/f)"
NEW={"ia3":OLD,"ia2":"q=min(fp*E/R1,100*E/f)"}[mode]
LOGO='log.append((r["t"].strftime("%H:%M"),r["sym"][:3],ex[1],ex[2].strftime("%H:%M"),round(E,2)))'
LOGN='log.append((r["t"].strftime("%H:%M"),r["sym"][:3],ex[1],ex[2].strftime("%H:%M"),round(E,2),round(2*c*f/R1,4),round(pnl/(fp*(E-pnl)),4)))'
def op(p,*a,**k):
    if str(p).endswith("t27_chaine_dollars.py"):
        s=_open(p,*a,**k).read(); assert s.count(OLD)==1 and s.count(LOGO)==1
        return io.StringIO(s.replace(OLD,NEW).replace(LOGO,LOGN))
    if str(p).endswith("variantes_v1_2.py"):
        s=_open(p,*a,**k).read(); P="[(x[0],x[2],x[3],x[4]) for x in"; assert s.count(P)==1
        return io.StringIO(s.replace(P,"[x for x in"))
    return _open(p,*a,**k)
builtins.open=op
sys.argv=[os.path.join(d,"variantes_v2_rodage.py"),"--log"]
exec(_open(sys.argv[0]).read(),{"__file__":sys.argv[0],"__name__":"x"})
