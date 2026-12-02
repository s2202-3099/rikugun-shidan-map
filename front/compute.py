import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import sys,json
sys.path.insert(0,ROOT+'/front')
from chunks import C,PERIM
from shapely.geometry import Polygon,MultiPolygon,shape,LineString,box
from shapely.ops import unary_union
import shapely
def mi(s):
    y,m=map(int,s.split('-'));return (y-1931)*12+m-9
TM=167
ch=[]
for cid,lab,s,e,k,poly in C:
    P=Polygon(poly)
    if not P.is_valid: print('INVALID',cid); P=P.buffer(0)
    ch.append(dict(id=cid,n=lab,s=mi(s),e=(mi(e) if e else 999),k=k,p=[[round(x,2),round(y,2)] for x,y in poly],g=P))
import pickle
L=pickle.load(open(ROOT+'/front/land.pkl','rb')).intersection(box(85,-16,182,58))
# states
def state(t): return tuple(c['id'] for c in ch if c['s']<=t<c['e'])
states=[];prev=None
for t in range(TM+1):
    st=state(t)
    if st!=prev: states.append((t,st)); prev=st
print(len(states),'states')
fronts=[]
for t,st in states:
    U=unary_union([c['g'] for c in ch if c['id'] in st]).buffer(0.02).buffer(-0.02)
    fl=U.boundary.intersection(L).simplify(0.06)
    lines=[]
    geoms=getattr(fl,'geoms',[fl])
    for g in geoms:
        if g.geom_type=='LineString' and g.length>0.15:
            lines.append([round(v,2) for xy in g.coords for v in xy])
        elif g.geom_type=='MultiLineString':
            for h in g.geoms:
                if h.length>0.15: lines.append([round(v,2) for xy in h.coords for v in xy])
    area=U.intersection(L).area
    fronts.append(dict(t=t,l=lines,a=round(area,1)))
    print(t,len(st),len(lines),round(area))
out=dict(chunks=[{k:c[k] for k in('id','n','s','e','k','p')} for c in ch],
 perim=[dict(id=i,n=n,s=mi(s),e=mi(e),p=[[x,y] for x,y in p]) for i,n,s,e,p in PERIM],fronts=fronts)
js=json.dumps(out,ensure_ascii=False,separators=(',',':'))
open(ROOT+'/front/front.json','w').write(js);print(len(js))
