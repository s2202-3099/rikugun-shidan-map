import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import re,json,sys,io,contextlib
sys.path.insert(0,ROOT+'/scripts')
with contextlib.redirect_stdout(io.StringIO()): import staff as S
R=ROOT+'/raw/ihq/'
def rd(f):return open(R+f,encoding='utf-8').read()
def pre(t):
    t=re.sub(r'<br\s*/?>',' ',t);t=re.sub(r'\{\{0\}\}','',t)
    t=re.sub(r'(\d{4})\s*[（(]([明大昭][治正和]|)[^）)]*[）)]\s*年',r'\1年',t)
    return t
def block(t,start,stop):
    i=t.index(start);j=t.find(stop,i+len(start));return t[i+len(start):j if j>0 else None]
def lst(text):
    ents=S.parse('=== 司令官 ===\n'+pre(text))
    # rank from whole line not needed; normalize
    return [[x['n'],x['r'],x['s'],x['e']] for x in ents]
P=[]
def add(org,pos,rows):
    rows=[r for r in rows if not r[0].startswith('代理')]
    m=[]
    for r in rows:
        if m and m[-1][0]==r[0] and m[-1][3]==r[2]:m[-1][3]=r[3]
        else:m.append(list(r))
    for n,r,s,e in m:
        if s>=167:continue
        e2=168 if e is None else e
        if e2<=0 or s>=168:continue
        P.append([org,pos,n,r,max(s,-1),min(e2,168)])
add('参謀本部','参謀総長',lst(block(rd('参謀本部_(日本).txt'),'=== 歴代参謀総長 ===','==== 内部部局')))
# 陸軍大臣: custom parse
t=pre(S.era(rd('陸軍大臣.txt')));rows=[];cur=None
for ln in t.split('\n'):
    m=re.search(r'\|\s*(?:rowspan="\d+"\s*\|\s*)?\[\[([^\]|]+)(?:\|[^\]]*)?\]\]\s*\[\[ファイル',ln)
    if m:cur=S.clean('[['+m.group(1)+']]')
    ds=re.findall(S.DATE,S.clean(ln))
    if cur and len(ds)>=2 and '||' in ln:
        s=S.mi(*ds[0]);e=S.mi(*ds[1])
        if rows and rows[-1][0]==cur and rows[-1][3]==s:rows[-1][3]=e
        else:rows.append([cur,'',s,e])
for r in rows:
    if r[0]=='東條英機':r[3]=S.mi(1944,7)
rows.append(['杉山元','',S.mi(1944,7),S.mi(1945,4)]);rows.sort(key=lambda r:r[2])
add('陸軍省','陸軍大臣',rows)
j=rd('jikan.txt');i0=j.index(';陸軍次官',j.index('== 陸軍次官'));i=j.index(';陸軍次官',i0+5);k=j.find('|}',i)
add('陸軍省','陸軍次官',lst(j[i+6:k+2]))
add('陸軍省','軍務局長',lst(block(rd('軍務局.txt'),'=== 歴代局長 ===','== 海軍省軍務局')))
ro=rd('陸軍省.txt')
add('陸軍省','人事局長',lst(block(ro,"* 人事局長","=== 兵器局")))
add('陸軍省','兵務局長',lst(block(ro,"'''歴代兵務局長'''","=== 経理局")))
add('教育総監部','教育総監',lst(block(rd('教育総監.txt'),'== 歴代教育総監 ==','== 教育総監部の組織')))
add('航空総監部','陸軍航空総監',lst(block(rd('陸軍航空総監部.txt'),'=== 陸軍航空総監 ===','=== 陸軍航空総監部次長')))
def ym(s):
    if s is None:return 168
    y,m=map(int,s.split('-'));return S.mi(y,m)
MAN={('参謀本部','参謀次長'):[('二宮治重','中将','1930-12','1932-01'),('真崎甚三郎','中将','1932-01','1933-06'),('植田謙吉','中将','1933-06','1934-08'),('杉山元','中将','1934-08','1936-03'),('西尾寿造','中将','1936-03','1937-03'),('今井清','中将','1937-03','1937-08'),('多田駿','中将','1937-08','1938-12'),('中島鉄蔵','中将','1938-12','1939-10'),('沢田茂','中将','1939-10','1940-11'),('塚田攻','中将','1940-11','1941-11'),('田辺盛武','中将','1941-11','1943-04'),('秦彦三郎','中将','1943-04','1945-04'),('後宮淳','大将','1944-02','1944-07'),('河辺虎四郎','中将','1945-04',None)],
 ('参謀本部','第1部長（作戦）'):[('建川美次','少将','1931-08','1932-02'),('古荘幹郎','少将','1932-02','1934-08'),('今井清','中将','1934-08','1935-03'),('鈴木重康','少将','1935-03','1936-03'),('桑木崇明','少将','1936-03','1937-01'),('石原莞爾','大佐','1937-01','1937-09'),('下村定','少将','1937-09','1938-01'),('橋本群','少将','1938-01','1939-09'),('冨永恭次','少将','1939-09','1940-09'),('田中新一','少将','1940-10','1942-12'),('綾部橘樹','少将','1942-12','1943-10'),('真田穣一郎','少将','1943-10','1944-12'),('宮崎周一','中将','1944-12',None)],
 ('参謀本部','作戦課長'):[('今村均','大佐','1931-08','1932-04'),('鈴木率道','中佐','1932-04','1935-08'),('石原莞爾','大佐','1935-08','1937-03'),('武藤章','大佐','1937-03','1937-11'),('河辺虎四郎','大佐','1937-12','1938-03'),('稲田正純','中佐','1938-03','1939-10'),('岡田重一','大佐','1939-10','1940-10'),('土居明夫','大佐','1940-10','1941-07'),('服部卓四郎','大佐','1941-07','1942-12'),('真田穣一郎','大佐','1942-12','1943-10'),('服部卓四郎','大佐','1943-10','1945-02'),('天野正一','少将','1945-02',None)]}
for (o,p),rows in MAN.items():add(o,p,[[n,r,ym(a),ym(b)] for n,r,a,b in rows])
ORD=['参謀総長','参謀次長','第1部長（作戦）','作戦課長','陸軍大臣','陸軍次官','軍務局長','人事局長','兵務局長','教育総監','陸軍航空総監']
P.sort(key=lambda x:(ORD.index(x[1]),x[4]))
json.dump(P,open(ROOT+'/data/ihq.json','w'),ensure_ascii=False)
import collections;print(collections.Counter(p[1] for p in P))
f=lambda t:'以前' if t<0 else ('終戦' if t>=168 else f"{1931+(8+t)//12}-{(8+t)%12+1:02d}")
for p in P:
    if p[1] in('参謀総長','陸軍大臣','陸軍次官','軍務局長','教育総監','人事局長','兵務局長','陸軍航空総監'):print(p[1],p[2],p[3],f(p[4]),f(p[5]))
