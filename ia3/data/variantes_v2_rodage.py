# IA3 - rodage du gel v2 (brouillon) : temoin T' = T + porte de ratio net >= 1,00 d'IA2 sur ia2_breakout
# (rulebook IA2 l. 23-37 : C = entry_ref, f = 0,002, g = 0,0005). Relit variantes_v1_2.py sans le modifier. Jour VU : rodage, pas validation.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
def porte_ia2(gates):
    def gg(r,c,*k):
        why,fill=gates(r,c,*k)
        if why or r["type"]!="ia2_breakout": return why,fill
        s=1 if r["side"]=="long" else -1; C=float(r["entry_ref"]); E=C*(1+s*0.0005); X=lambda P:P*(1-s*0.0005)
        net=lambda P:s*(X(P)-E)-0.002*(E+X(P)); rr=-net(float(r["stop"]))
        if rr<=0 or net(r["tg"][0])/rr<1.0: why=why+["rr_ia2"]
        return why,fill
    return gg
src=open(os.path.join(d,"variantes_v1_2.py")).read()
old="m.gates=_gates\\nFLATS"; assert src.count(old)==1
src=src.replace(old,"m.gates=porte_ia2(_gates)\\nFLATS")
g={"__file__":os.path.join(d,"variantes_v1_2.py"),"__name__":"v2","porte_ia2":porte_ia2}
exec(src,g)
