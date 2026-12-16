# Convierte el globo con el cerebro del logo en trazos ordenados (SVG) para dibujarlos como una sola línea.
import json, numpy as np
from PIL import Image
from skimage.morphology import skeletonize
from collections import defaultdict
a=np.array(Image.open('assets/greta_globo_blanco.png'))[...,3]>110
sk=skeletonize(a)
H,W=sk.shape
pts=set(zip(*np.where(sk)))
def nb(p):
    y,x=p
    return [(y+dy,x+dx) for dy in(-1,0,1) for dx in(-1,0,1) if (dy or dx) and (y+dy,x+dx) in pts]
deg={p:len(nb(p)) for p in pts}
used=set(); paths=[]
def walk(s,n):
    path=[s,n]; used.add(frozenset((s,n))); prev,cur=s,n
    while deg[cur]==2:
        nx=[q for q in nb(cur) if q!=prev and frozenset((cur,q)) not in used]
        if not nx: break
        prev,cur=cur,nx[0]; used.add(frozenset((prev,cur))); path.append(cur)
    return path
starts=[p for p in pts if deg[p]!=2]
for s in starts:
    for n in nb(s):
        if frozenset((s,n)) not in used: paths.append(walk(s,n))
for p in pts:  # loops
    for n in nb(p):
        if frozenset((p,n)) not in used: paths.append(walk(p,n))
paths=[p for p in paths if len(p)>6]
# simplify (RDP)
def rdp(P,eps=0.9):
    P=np.array(P,float)
    if len(P)<3: return P
    a,b=P[0],P[-1]; d=b-a; L=np.hypot(*d) or 1
    q=P-a; dist=np.abs(d[0]*q[:,1]-d[1]*q[:,0])/L
    i=np.argmax(dist)
    if dist[i]>eps: return np.vstack([rdp(P[:i+1],eps)[:-1],rdp(P[i:],eps)])
    return np.array([a,b])
paths=[rdp(p) for p in paths]
# greedy order: start from the bubble tail (bottom), always nearest endpoint
order=[]; rem=paths[:]
cur=np.array([H,W*0.25])
while rem:
    best=None
    for i,p in enumerate(rem):
        for rev in (0,1):
            e=p[-1] if rev else p[0]
            d=np.hypot(*(e-cur))
            if best is None or d<best[0]: best=(d,i,rev)
    d,i,rev=best; p=rem.pop(i); p=p[::-1] if rev else p
    order.append(p); cur=p[-1]
out=[' '.join(f'{x:.1f},{y:.1f}' for y,x in p) for p in order]
lens=[float(np.sum(np.hypot(*np.diff(p,axis=0).T))) for p in order]
json.dump({'w':W,'h':H,'paths':out,'lens':lens},open('assets/globo_trazos.json','w'))
print(len(out), int(sum(lens)))
