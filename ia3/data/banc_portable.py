# IA3 - lanceur portable du banc : execute un script de ia3/data/ en remplacant, a la lecture, le chemin absolu de ma machine
# (/workspace/trading/lev100/ia3_chain_exec.py, cite dans t27_chaine_dollars.py) par la copie publiee ia3/data/moteur/.
# Usage : python3 banc_portable.py variantes_v2r2_rodage.py [args...]
import builtins,io,os,sys
d=os.path.dirname(os.path.abspath(__file__)); _open=builtins.open
ABS="/workspace/trading/lev100/ia3_chain_exec.py"; LOC=os.path.join(d,"moteur","ia3_chain_exec.py")
def op(p,*a,**k):
    f=_open(p,*a,**k)
    if str(p).endswith(".py") and "b" not in (a[0] if a else k.get("mode","r")):
        s=f.read(); f.close(); s=s.replace(ABS,LOC)
        assert "/workspace/trading" not in s, p
        return io.StringIO(s)
    return f
builtins.open=op
sys.argv=[os.path.join(d,sys.argv[1])]+sys.argv[2:]
exec(compile(_open(sys.argv[0]).read(),sys.argv[0],"exec"),{"__file__":sys.argv[0],"__name__":"__main__"})
