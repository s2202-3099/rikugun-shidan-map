import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import json,re
d=json.load(open(ROOT+'/raw/pages2.json'));P=d['pages']
T3=open(ROOT+'/raw/x_第三次兵備.txt').read()
data=json.load(open(ROOT+'/data/data.json'))
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s);s=re.sub(r'<ref.*?</ref>','',s,flags=re.S)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s);s=re.sub(r'\{\{[^{}]*\}\}','',s);s=re.sub(r"'''?",'',s);return s.strip()
DATE=r'(\d{4})年(?:（[^）]*）)?(\d{1,2})月'
def mi(y,m): return (int(y)-1931)*12+int(m)-9
def sections(t):
    hs=list(re.finditer(r'\n(=+)[ \t]*([^=\n]+?)[ \t]*=+[ \t]*(?=\n)',t))
    out=[]
    for i,h in enumerate(hs):
        if re.search(r'師団長|歴代司令官|集団長|部隊長',h.group(2)) and not re.search('参謀|官舎',h.group(2)):
            lv=len(h.group(1));end=len(t)
            for h2 in hs[i+1:]:
                if len(h2.group(1))<=lv: end=h2.start();break
            out.append(t[h.end():end])
    return out
def parse(sec):
    rows=[]
    for line in sec.split('\n'):
        line=clean(line)
        if not line.startswith('*'): continue
        line=line.lstrip('* ').strip()
        acting='心得' in line[:8]
        line=re.sub(r'^（[^）]*）\s*','',line)
        m=re.match(r'^(.+?)\s*[：:]?\s*((?:\d{4})年.*)$',line)
        if not m: continue
        nm,rest=m.groups();nm=nm.rstrip('：: ')
        if re.search(r'中佐|少佐',nm): continue
        ds=re.findall(DATE,rest)
        if not ds: continue
        rank=re.search(r'(大将|中将|少将|大佐)',nm)
        nm2=re.sub(r'\s*(予備役)?(陸軍)?(大将|中将|少将|大佐).*$','',nm).strip()
        nm2=re.sub(r'\s+(歩兵|砲兵|騎兵|工兵|航空兵|輜重兵)$','',nm2)
        s=mi(*ds[0]); e=mi(*ds[1]) if len(ds)>1 else None
        if re.search(r'-\s*終戦|－\s*終戦|〜\s*終戦',rest): e=168
        rows.append([nm2+('（心得）' if acting else ''),rank.group(1) if rank else '',s,e])
    for i,r in enumerate(rows):
        if r[3] is None: r[3]=rows[i+1][2] if i+1<len(rows) else 168
    return [r for r in rows if r[3]>0 and r[2]<=167]
out={};miss=[]
SECOND={'13','15','17','18','108b','109b','114b'}
T3OK={'221','312','316','320','321','322','344','355'}
for dv in data['divs']:
    i=dv['id'];w=dv['w'];t=P.get(w,'')
    rows=[]
    if w=='第三次兵備':
        if i in T3OK:
            m=re.search(r'=== 第'+i+r'師団 ===(.*?)(?:\n===|\n== )',T3,re.S)
            if m:
                for l in m.group(1).split('\n'):
                    l=clean(l)
                    mm=re.search(r'師団長：\s*$',l)
                    mm=re.search(r'(?:師団長：|^\*\*)\s*([^\s（]+?)\s*(中将|少将)（(\d{4})年(?:（[^）]*）)?(\d{1,2})月',l)
                    if mm: rows.append([mm.group(1),mm.group(2),mi(mm.group(3),mm.group(4)),168])
    elif t:
        secs=sections(t)
        if secs:
            sec=secs[-1] if i in SECOND else secs[0]
            rows=parse(sec)
    for r in rows: r[2]=max(r[2],-1)
    out[i]=rows
    if not rows: miss.append(i)
json.dump(out,open(ROOT+'/data/cmd.json','w'),ensure_ascii=False)
print('missing',len(miss),miss)
for k in ['2','13','27','109b','221','T1','F1','58','108','G']: print(k,out.get(k))
# 近衛 tables
t=P['近衛師団'];i=t.find('== 師団長 ==');j=t.find('== 参謀長 ==');s=t[i:j]
tabs=re.split(r"\{\|",s)[1:]
tb={}
for tab in tabs:
    m=re.search(r"\|\+'''(.*?)'''",tab);title=m.group(1)
    rows=[]
    for r in re.finditer(r"\n\|\d+\|\|[^|]*?（(\d{4})年）(\d{1,2})月[^|]*\|\|(.*?)\|\|",tab):
        y,mo,nm=r.groups();rows.append([clean(nm),'',mi(y,mo),None])
    for k,r in enumerate(rows): r[3]=rows[k+1][2] if k+1<len(rows) else 168
    tb[title]=[r for r in rows if r[3]>0]
out['G']=tb['近衛師団長']+tb.get('近衛第2師団長',[])
out['G1']=tb.get('近衛第1師団長',[]);out['G3']=tb.get('近衛第3師団長',[])
# merge consecutive same person; clip to unit start
starts={d['id']:d['tr'][0][0] for d in data['divs']}
for k,rows in out.items():
    m=[]
    for r in rows:
        r[2]=max(r[2],-1)
        if m and m[-1][0]==r[0] and m[-1][3]>=r[2]-1: m[-1][3]=r[3]; m[-1][1]=r[1] or m[-1][1]; continue
        m.append(r)
    st=starts[k]
    out[k]=[r for r in m if r[3]>st]
json.dump(out,open(ROOT+'/data/cmd.json','w'),ensure_ascii=False)
print('G',out['G'][-4:],out['G1'],out['G3'])
print(sum(1 for v in out.values() if v),'with data')
