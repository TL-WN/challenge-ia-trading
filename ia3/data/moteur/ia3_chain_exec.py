
import importlib.util,datetime as dt
# copie IA3 : seul le chemin change
import os
spec=importlib.util.spec_from_file_location("m",os.path.join(os.path.dirname(os.path.abspath(__file__)),"ia3_chain_ia2.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
td=dt.timedelta(minutes=1)
def run(sn,tn,tm=30,c=0.0005,same_open=False):
    free=None; out=[]
    for r in m.cands:
        if free is not None and r["t"]<free: continue
        why,f=m.gates(r,c,True,True)
        if why: continue
        st=float(r["stop"]); sd=1 if r["side"]=="long" else -1; R1=(f-st)*sd
        tg=r["tg"][0] if r["type"]=="ia2_breakout" else None
        bs=m.bars[r["sym"]]; t=r["t"]; k=0; ex=None; mx=max(bs); opx=False
        while t<=mx:
            if t>=m.FLAT and r["t"]<m.FLAT: ex=(float(bs[t]["o"]),"flat",t); opx=True; break
            b=bs.get(t)
            if b:
                C=float(b["c"]); kind=None
                if b["filled"]!="1":
                    if (C-st)*sd<=0: kind="stop"
                    elif tg is not None and (C-tg)*sd>=0: kind="tgt"
                k+=1
                if kind is None and k>=tm: kind="time"
                if kind:
                    nx=tn if kind=="time" else sn
                    if nx:
                        u=t+td
                        while u not in bs and u<=mx: u+=td
                        ex=(float(bs[u]["o"]),kind,u) if u in bs else (C,kind,t); opx=u in bs
                    else: ex=(C,kind,t)
                    break
            t+=td
        g=(ex[0]-f)*sd/R1; cost=2*c*f/R1
        out.append((r["t"].strftime("%H:%M"),r["sym"][:3],r["side"],round(g,3),round(g-cost,3),round(g-4*cost,3),ex[1],ex[2].strftime("%H:%M")))
        free=ex[2] if (same_open and opx) else ex[2]+td
    return out
