# IA3 - banc v1.3 : comme v1.2, mais un evenement peut n'avoir que blackout_utc (sans flat_utc), ex. CPI US (a_plat_avant = non dans le calendrier de Claude).
# v1.2 plantait (KeyError 'flat_utc') sur une telle fiche. Relit variantes_v1_2.py sans le modifier.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"variantes_v1_2.py")).read()
old="for e in F['evenements']]+[(H(F['seance']"; assert src.count(old)==1
src=src.replace(old,"for e in F['evenements'] if e.get('flat_utc')]+[(H(F['seance']")
exec(compile(src,os.path.join(d,"variantes_v1_2.py"),"exec"),{"__file__":os.path.join(d,"variantes_v1_2.py"),"__name__":"__main__"})
