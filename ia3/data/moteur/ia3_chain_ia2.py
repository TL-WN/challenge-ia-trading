
import csv,json,sys
from datetime import datetime,timedelta
# copie IA3 : seul le chemin change (IA3_DOSSIER = dossier d'un autre jour)
import os
D=os.environ.get("IA3_DOSSIER") or os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","claude","data","yahoo_9dec")+os.sep
SY=["BTC-USD","ETH-USD","SOL-USD"]
def P(s): return datetime.fromisoformat(s.replace("Z",""))
bars={}
for s in SY:
    bars[s]={P(r["ts_open"]):r for r in csv.DictReader(open(D+s+".csv"))}
cands=[]
for s in SY:
    for r in csv.DictReader(open(D+"sig_"+s+".csv")):
        r["sym"]=s; r["t"]=P(r["ts_signal"]); r["tg"]=json.loads(r["targets"]); cands.append(r)
cands.sort(key=lambda r:(r["t"],r["sym"]))
BL0,BL1=datetime(2026,12,9,18,55),datetime(2026,12,9,20,0)
FLAT=datetime(2026,12,9,18,55); LASTE=datetime(2026,12,9,22,30)
def gates(r,c,gate,v4):
    why=[]
    if r["status"]!="emitted": why.append("status")
    if BL0<=r["t"]<BL1: why.append("blackout")
    if r["t"]>LASTE: why.append("apres")
    b=bars[r["sym"]].get(r["t"])
    if b is None or b["filled"]=="1": why.append("no_fill"); return why,None
    f=float(b["o"]); st=float(r["stop"]); sd=1 if r["side"]=="long" else -1
    d=(f-st)*sd
    if d<=0: why.append("crossed"); return why,None
    if d/f<0.001: why.append("lt10")
    if gate and 2*c*f/d>0.25: why.append("cost")
    if v4 and r["type"]=="fade":
        g=(r["tg"][0]-f)*sd
        if (g/f-2*c)/(d/f+2*c)<2: why.append("rrfade")
    return why,f
def run(c,gate,v4,tmode):
    free=None; out=[]; rej={}
    for r in cands:
        if free is not None and r["t"]<free: rej["bloque"]=rej.get("bloque",0)+1; continue
        why,f=gates(r,c,gate,v4)
        if why:
            for w in why: rej[w]=rej.get(w,0)+1
            continue
        st=float(r["stop"]); sd=1 if r["side"]=="long" else -1; R1=(f-st)*sd
        tg=r["tg"][0] if r["type"]=="ia2_breakout" else None
        bs=bars[r["sym"]]; t=r["t"]; k=0; ex=None
        while True:
            b=bs.get(t)
            if t>=FLAT and r["t"]<FLAT:
                bb=bs.get(t); ex=(float(bb["o"]) if bb else last,"flat_fomc",t); break
            if b is None:
                if t>max(bs): ex=(last,"eod",t); break
                t+=timedelta(minutes=1); k+=1; continue
            C=float(b["c"]); last=C
            if b["filled"]!="1":
                if (C-st)*sd<=0: ex=(C,"stop_close",t); break
                if tg is not None and (C-tg)*sd>=0: ex=(C,"target_close",t); break
            k+=1
            if k>=tmode: ex=(C,"time_30m",t); break
            t+=timedelta(minutes=1)
        g=(ex[0]-f)*sd/R1; cost=2*c*f/R1
        out.append((r["t"].strftime("%H:%M"),r["sym"][:3],r["type"],r["side"],round(g,3),round(g-cost,3),ex[1],ex[2].strftime("%H:%M")))
        free=ex[2]+timedelta(minutes=1)
    return out,rej
if __name__=="__main__":
    for tm in (29,30,31):
      for gate in (False,True):
        o,rj=run(0.0005,gate,False,tm)
        print(tm,gate,len(o),round(sum(x[4] for x in o),3),round(sum(x[5] for x in o),3),[x[6][:4] for x in o].count("targ"))
