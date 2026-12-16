
import importlib.util,datetime as dt,sys
sp=importlib.util.spec_from_file_location("e","/workspace/trading/lev100/ia3_chain_exec.py"); e=importlib.util.module_from_spec(sp); sp.loader.exec_module(e)
m=e.m; td=dt.timedelta(minutes=1)
def nxt(bs,t,mx):
    u=t+td
    while u not in bs and u<=mx: u+=td
    return u if u in bs else None
def sim(fp,c,lat_exit_cost=True,lock=110.0,floor=75.0,tm=30):
    E=100.0; free=None; locked=None; log=[]; hi=lo=100.0; maxlev=0
    for r in m.cands:
        if locked: break
        if free is not None and r["t"]<free: continue
        why,f=m.gates(r,0.0005,True,True)
        if why: continue
        if E<=floor or E>=lock: break
        st=float(r["stop"]); sd=1 if r["side"]=="long" else -1; R1=(f-st)*sd
        q=min(fp*E/(R1+2*c*f),100*E/f); maxlev=max(maxlev,q*f/E)
        tg=r["tg"][0] if r["type"]=="ia2_breakout" else None
        bs=m.bars[r["sym"]]; t=r["t"]; k=0; mx=max(bs); ex=None
        while t<=mx:
            if t>=m.FLAT and r["t"]<m.FLAT: ex=(float(bs[t]["o"]),"flat",t); break
            b=bs.get(t)
            if b:
                C=float(b["c"]); kind=None
                L=E+q*(C-f)*sd-c*f*q-(c*C*q if lat_exit_cost else 0)
                if L>=lock: kind="lock"
                elif L<=floor: kind="floor"
                elif b["filled"]!="1":
                    if (C-st)*sd<=0: kind="stop"
                    elif tg is not None and (C-tg)*sd>=0: kind="tgt"
                k+=1
                if kind is None and k>=tm: kind="time"
                if kind:
                    u=nxt(bs,t,mx); ex=(float(bs[u]["o"]),kind,u) if u else (C,kind,t); break
            t+=td
        pnl=q*(ex[0]-f)*sd-c*q*(f+ex[0]); E+=pnl; hi=max(hi,E); lo=min(lo,E)
        log.append((r["t"].strftime("%H:%M"),r["sym"][:3],ex[1],ex[2].strftime("%H:%M"),round(E,2)))
        if ex[1] in("lock","floor"): locked=ex[1]
        free=ex[2]+td
    return round(E,2),len(log),round(hi,2),round(lo,2),round(maxlev,1),locked,log
for fp in (0.05,0.08,0.20,0.025,0.10):
  for c in (0.0005,0.002):
    for lx in (True,False):
      R=sim(fp,c,lx); print(fp,c,lx,R[:6],R[6][-1])

