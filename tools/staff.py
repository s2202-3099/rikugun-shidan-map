import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import json,re
AP=json.load(open(ROOT+'/raw/army_pages.json'))
AP['南方軍']=open(ROOT+'/raw/nanpo.txt',encoding='utf-8').read()
AP['緬甸方面軍']=open(ROOT+'/raw/burma.txt',encoding='utf-8').read()
D=json.load(open(ROOT+'/data/data.json'))
HQ=[d for d in D['divs'] if d['t']=='hq']
ALIAS={'南方軍':'南方軍','第14軍':'第14方面軍 (日本軍)','関東防衛軍':'第44軍 (日本軍)','ビルマ方面軍':'緬甸方面軍','印度支那駐屯軍':'第38軍 (日本軍)',
 '泰国駐屯軍':'第18方面軍 (日本軍)','ボルネオ守備軍':'第37軍 (日本軍)','上海派遣軍':'上海派遣軍','第2軍':'第2軍 (日本軍)','北方軍':'北部軍 (日本軍)'}
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s);s=re.sub(r'<ref.*?</ref>','',s,flags=re.S);s=re.sub(r'\{\{efn.*?\}\}','',s)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s);s=re.sub(r'\{\{[^{}]*\}\}','',s);s=re.sub(r"'''?",'',s);return s.strip()
def mi(y,m): return (int(y)-1931)*12+int(m)-9
ROLE=[('参謀副長','参謀副長'),('参謀長','参謀長'),('高級参謀','高級参謀'),('主任参謀','主任参謀'),('作戦参謀','主任参謀'),('司令官','司令官'),('軍長','司令官'),('兵団長','司令官')]
def role_of(h):
    h=clean(h)
    if re.search('構成|幹部|経理|兵器|軍医|獣医|法務|副官|補給監|鉄道|司令部附|その他',h):return None,None
    for k,r in ROLE:
        i=h.find(k)
        if i>=0:
            org=re.sub(r'^歴代','',h[:i]).strip()
            org=re.sub(r'^総$','',org)
            lab=r
            if r=='主任参謀': lab=re.sub(r'[・（].*$','',h)
            return lab,org
    if re.fullmatch(r'(歴代)?参謀(部)?',h):return '参謀',''
    return None,None
DATE=r'(\d{4})年\s*(?:[（(][^）)]*[）)])?\s*(\d{1,2})月'
ERA={'明治':1867,'大正':1911,'昭和':1925}
def era(t):
    t=re.sub(r'(明治|大正|昭和)元年',lambda m:m.group(1)+'1年',t)
    t=re.sub(r'(明治|大正|昭和)(\d{1,2})年(?:\s*[（(]\d{4}年[）)])?',lambda m:f"{ERA[m.group(1)]+int(m.group(2))}年",t)
    t=re.sub(r'(?<!\d)(\d{4})\.(\d{1,2})\.(\d{1,2})',r'\1年\2月\3日',t)
    t=re.sub(r'(?<!\d)(\d{4})/(\d{1,2})/(\d{1,2})',r'\1年\2月\3日',t)
    return t
def entry(cur,line):
    acting='心得' in line[:12] or '代理' in line[:12]
    line=re.sub(r'^[（(][^）)]*[）)]\s*','',line)
    mm=re.match(r'^(.+?)\s*[：:]?\s*((?:\d{4})年.*)$',line)
    if not mm:return None
    nm,rest=mm.groups()
    rank=re.search(r'(元帥|大将|中将|少将|大佐|中佐|少佐)',nm)
    nm2=re.split(r'[：:（(、,]',nm)[0]
    nm2=re.sub(r'\s*(予備役)?(陸軍)?(元帥|大将|中将|少将|大佐|中佐|少佐).*$','',nm2).strip()
    nm2=re.sub(r'\s+(歩兵|砲兵|騎兵|工兵|航空兵|輜重兵)$','',nm2).replace('　','').strip()
    if not nm2 or len(nm2)>12 or nm2 in('欠員','空席','不明','兼任') or re.search(r'\d',nm2):return None
    ds=re.findall(DATE,rest)
    if not ds:return None
    s=mi(*ds[0]);e=None
    if len(ds)>1:e=mi(*ds[1])
    else:
        m2=re.search(r'[-－〜～–]\s*(\d{1,2})月',rest)
        if m2:e=mi(ds[0][0],m2.group(1))
    if re.search(r'[-－〜～–]\s*終戦',rest):e=168
    return dict(role=cur[0],org=cur[1],n=nm2+('（心得）' if acting else ''),r=rank.group(1) if rank else '',s=s,e=e)
def parse(text):
    out=[];cur=None;row=None
    lines=era(text).split('\n')
    def flush():
        nonlocal row
        if row and cur:
            cells=[c for c in row if c]
            dcs=[c for c in cells if re.search(DATE,c)]
            nc=next((c for c in cells if not re.fullmatch(r'[\d代第期 ]+',c) and not re.search(r'\d{4}年',c)),None)
            if dcs and nc:
                x=entry(cur,nc+'：'+' - '.join(dcs))
                if x:out.append(x)
        row=None
    for raw in lines:
        m=re.match(r'^(=+)\s*(.+?)\s*=+\s*$',raw)
        if m:
            flush();lab,org=role_of(m.group(2));cur=(lab,org) if lab else None;continue
        m=re.match(r'^;\s*(.+)$',raw)
        if m:
            flush();lab,org=role_of(m.group(1))
            if lab: cur=(lab,org)
            continue
        if raw.startswith('{|'):row=None;continue
        if raw.startswith('|-') or raw.startswith('|}'):flush();row=[] if raw.startswith('|-') else None;continue
        if raw.startswith('!') or raw.startswith('|+'):continue
        if raw.startswith('|'):
            if row is None:row=[]
            for c in raw[1:].split('||'):
                c=re.sub(r'^[^|\[]*?=\s*"[^"]*"\s*\|','',c)
                row.append(clean(c))
            continue
        if raw.startswith(('*','#')):
            body=clean(raw).lstrip('*#').strip()
            # role line like "* 総司令官" or "*司令官：名前..."
            lab,org=role_of(re.split(r'[：:]',body)[0]) if len(re.split(r'[：:]',body)[0])<14 else (None,None)
            if lab and not re.search(DATE,body):cur=(lab,org);continue
            if lab and re.search(r'[：:]',body):
                x=entry((lab,org),body.split('：',1)[-1] if '：' in body else body.split(':',1)[-1])
                if x:out.append(x)
                continue
            if not cur:continue
            x=entry(cur,body)
            if x:out.append(x)
    flush()
    for i,x in enumerate(out):
        if x['e'] is None:
            nx=next((y for y in out[i+1:] if y['role']==x['role']),None)
            x['e']=nx['s'] if nx and nx['s']>=x['s'] else None
    return out
def base(n): return re.sub(r'（.*?）','',n)
def life(d):
    y,m=map(int,d['f'].split('-'));t0=mi(y,m)
    return t0,(d['e'] if d['e'] is not None else 168)
def pick(ents,t0,t1,keep):
    rows=[]
    for x in ents:
        if not keep(x):continue
        if x['e'] is None and x['s']<-60:continue   # open-ended entries from the Meiji/Taisho era (e.g. 日露戦争の第1軍)
        e=x['e'] if x['e'] is not None else t1
        e=min(e,t1)
        if x['s']>=t1 or e<=0 or e<=t0 or e<=x['s'] and not(e==x['s']):continue
        rows.append([x['role'],x['n'],x['r'],max(x['s'],-1),e])
    return rows
names={base(d['n']):d for d in HQ}
res={}
for d in HQ:
    b=base(d['n'])
    title=ALIAS.get(b) or (d['w'] if d['w']!='大日本帝国陸軍の軍の一覧' else None)
    if not title or not AP.get(title) or AP[title].startswith('@@'):res[d['id']]=[];continue
    t0,t1=life(d)
    def keep(x,b=b,d=d):
        o=x['org']
        return not(o and o!=b and o in names and names[o] is not d)
    res[d['id']]=pick(parse(AP[title]),t0,t1,keep)
# manual additions (well-established)
M={'関東軍':[('司令官','本庄繁','中将','1931-08','1932-08'),('司令官','武藤信義','大将','1932-08','1933-07'),('司令官','菱刈隆','大将','1933-07','1934-12'),('司令官','南次郎','大将','1934-12','1936-03'),('司令官','植田謙吉','大将','1936-03','1939-09'),('司令官','梅津美治郎','中将','1939-09','1944-07'),('司令官','山田乙三','大将','1944-07',None)],
   '小笠原兵団':[('司令官','栗林忠道','中将','1944-06','1945-03')],
   'パラオ地区集団':[('司令官','井上貞衛','中将','1944-07',None)]}
for d in HQ:
    for r in M.get(base(d['n']),[]):
        y,m=map(int,r[3].split('-'));s0=mi(y,m)
        e=168 if not r[4] else mi(*map(int,r[4].split('-')))
        if d['e'] is not None:e=min(e,d['e'])
        res[d['id']].insert(0,[r[0],r[1],r[2],max(-1,s0),e])
# divisions: 参謀長
DP=json.load(open(ROOT+'/raw/pages2.json'))['pages']
nd=0
for d in D['divs']:
    if d['t'] in('hq','brig') or not d['w'] or d['w'] not in DP:continue
    t0,t1=life(d)
    rows=pick(parse(DP[d['w']]),t0,t1,lambda x:x['role']=='参謀長')
    res[d['id']]=rows;nd+=bool(rows)
json.dump(res,open(ROOT+'/data/staff.json','w'),ensure_ascii=False)
emp=[d['n'] for d in HQ if not any(r[0]=='司令官' for r in res[d['id']])]
print('no commander',len(emp),emp,'divs with CoS',nd)
import collections;print(collections.Counter(r[0] for v in res.values() for r in v))
for k in ['H01','H06','H61','2','13','23','109b','T1']: print(k,res.get(k))
