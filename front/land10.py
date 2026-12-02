import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import json,subprocess
from shapely.geometry import shape,box,Polygon,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
geo=json.loads(subprocess.check_output(['node','-e',"const t=require(ROOT+'/template/node_modules/topojson-client');const w=require(ROOT+'/template/node_modules/world-atlas/land-10m.json');process.stdout.write(JSON.stringify(t.feature(w,w.objects.land)))"]))
parts=[]
def unwrap(r):
    out=[list(r[0])];off=0
    for a,b in zip(r,r[1:]):
        d=b[0]-a[0]
        if d>180: off-=360
        elif d<-180: off+=360
        out.append([b[0]+off,b[1]])
    return out
B=box(40,-48,215,80)
for f in geo['features']:
    g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in polys:
        ring=unwrap(poly[0])
        if abs(ring[0][0]-ring[-1][0])>1: continue  # pole-encircling ring (Antarctica)
        P=Polygon(ring).buffer(0)
        for dx in (-360,0,360):
            Q=affinity.translate(P,xoff=dx)
            if Q.intersects(B): parts.append(Q.intersection(B))
U=unary_union(parts).simplify(0.01)
rings=[]
for p in getattr(U,'geoms',[U]):
    if p.geom_type!='Polygon':continue
    if p.area<0.0015:continue
    c=list(p.exterior.coords)
    rings.append(' '.join(f'{round(x,2)},{round(y,2)}' for x,y in c))
    for i in p.interiors:
        if Polygon(i).area>0.05: rings.append(' '.join(f'{round(x,2)},{round(y,2)}' for x,y in i.coords))
s='|'.join(rings)
open(ROOT+'/template/land10.txt','w').write(s)
print(len(rings),len(s))
import pickle;pickle.dump(unary_union(parts),open(ROOT+'/front/land10.pkl','wb'))
