import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import json,datetime
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
D=json.load(open(ROOT+'/data/data.json',encoding='utf-8'))
F=json.load(open(ROOT+'/front/front.json',encoding='utf-8'))
divs=D['divs'];PL=D['places'];EV=D['events'];ARM=D['arm']
GROUPS=[('本土（樺太・千島含む）',['内地','樺太・千島']),('朝鮮・台湾・沖縄',['朝鮮','沖縄・台湾']),('満洲',['満洲']),('華北・蒙疆',['華北・蒙疆']),('華中・華南',['華中','華南']),('東南アジア',['仏印・タイ','ビルマ','マレー・蘭印']),('フィリピン',['フィリピン']),('太平洋（南洋・ニューギニア・ソロモン）',['太平洋'])]
R2G={r:g for g,rs in GROUPS for r in rs}
TL={'inf':'歩兵師団','guard':'近衛師団','tank':'戦車師団','air':'飛行・航空師団','aa':'高射師団','edu':'教導飛行師団等','det':'支隊・派遣隊','brig':'独立混成旅団','hq':'軍司令部','arm':'騎兵・砲兵・戦車ほか'}
QCAT={'jo':('常設師団',0),'kik':('戦車師団',0),'tok':('特設師団（1937〜38年）',0),'shin':('三単位の新設・改編師団（1937〜43年）',0),'hon':('本土で新設（1943〜44年）',1),'kido':('機動打撃師団（本土決戦）',1),'tosho':('島嶼守備隊などからの改編（1944〜45年）',2),'chian':('治安師団（中国・二旅団制）',2),'kon':('満洲・朝鮮の現地編成（1944〜45年）',3),'engan':('沿岸配備師団（本土決戦）',3)}
QTIER=['1 野戦師団','2 新設・機動打撃','3 治安・島嶼改編','4 現地編成・沿岸配備']
ARMK={'cav':'騎兵','art':'砲兵','tank':'戦車・機甲','eng':'工兵・船舶ほか'}
HQK={'gen':'総軍','harmy':'方面軍','army':'軍','air':'航空軍'}
def tl(d): return HQK[d['k']]+'司令部' if d['t']=='hq' else (ARMK[d['k']]+'の部隊' if d['t']=='arm' else TL[d['t']])
byId={d['id']:d for d in divs}
def ym(t):m=8+t;return datetime.date(1931+m//12,m%12+1,1)
def ymtxt(t):d=ym(t);return f'{d.year}年{d.month}月'
def state(d,t):
    tr=d['tr']
    if t<tr[0][0]:return None
    if d['e'] is not None and t>=d['e']:return None
    p=None
    for s in tr:
        if s[0]<=t:p=s[1]
    return p
def sup(d,t):
    r=None
    for o in d['ob']:
        if o[0]<=t:r=o[1]
    return r or (d['ob'][0][1] if d['ob'] else None)
def par(a,t):
    L=ARM.get(a)
    if not L:return None if a=='大本営' else '大本営'
    r=L[0][1]
    for o in L:
        if o[0]<=t:r=o[1]
    return r or None
def chain(d,t):
    c=[];a=sup(d,t);k=0
    while a and k<9:
        c.append(a);k+=1
        if a=='大本営':break
        a=par(a,t)
    return c
HF=Font(bold=True);HFILL=PatternFill('solid',fgColor='F3F3F3')
wb=Workbook()
def sheet(name,header,rows,widths=None,first=False):
    ws=wb.active if first else wb.create_sheet(name)
    ws.title=name
    ws.append(header)
    for c in ws[1]:c.font=HF;c.fill=HFILL
    for r in rows:ws.append(r)
    ws.freeze_panes='A2' if not widths or 'freeze' not in widths else widths['freeze']
    if widths:
        for k,v in widths.items():
            if k!='freeze':ws.column_dimensions[k].width=v
    return ws
MF='yyyy"年"m"月"'
# 1 師団一覧
rows=[]
for d in divs:
    if d['t'] in('hq','brig','arm'):continue
    y,m=map(int,d['f'].split('-'))
    st='全滅・組織的戦闘終了' if d['ek']=='annihilated' else ('復員・廃止' if d['ek']=='disbanded' else '終戦時に存続')
    rows.append([d['id'],d['n'],TL[d['t']],d['c'],datetime.date(y,m,1),d['b'],d['a'],d['fl'],st,byId[d['par']]['n'] if d.get('par') else None,d['s'],f"https://ja.wikipedia.org/wiki/{d['w'].replace(' ','_')}" if d['w'] else None,QCAT[d['q']][0] if d.get('q') else None,QTIER[QCAT[d['q']][1]] if d.get('q') else None,'、'.join(f"{ym(a[0]).strftime('%Y-%m')}〜{'終戦・消滅まで' if a[1]>=168 else ym(a[1]).strftime('%Y-%m')+'に再建'}（{a[2]}）" for a in d.get('at',[])) or None])
ws=sheet('師団一覧',['ID','名称','種別','通称号','編成年月','編成地','終戦時の上級部隊','終戦時所在','状態','派出元','主な戦歴・概要','Wikipedia','編制区分','重みの段','大損害で一段薄く表示する期間'],rows,{'O':50,'A':7,'B':26,'C':14,'D':9,'E':11,'F':12,'G':16,'H':24,'I':16,'J':16,'K':60,'L':40,'M':30,'N':18,'freeze':'C2'},first=True)
for r in ws.iter_rows(min_row=2,min_col=5,max_col=5):
    for c in r:c.number_format=MF
for r in ws.iter_rows(min_row=2,min_col=11,max_col=11):
    for c in r:c.alignment=Alignment(wrap_text=True,vertical='top')
def stx(d):
    if d['ek']=='annihilated':return '全滅・組織的戦闘終了'
    if d.get('to'):return byId[d['to']]['n']+'へ改編'
    if d['ek']=='disbanded':return '廃止・改編'
    return '終戦時に存続'
# 1b 軍・方面軍
rows=[]
for d in divs:
    if d['t']!='hq':continue
    y,m=map(int,d['f'].split('-'))
    rows.append([d['id'],d['n'],HQK[d['k']],None if d['c']=='―' else d['c'],datetime.date(y,m,1),' → '.join(p for _,p in d['tr']),d['a'],d['fl'],stx(d),d['s'],f"https://ja.wikipedia.org/wiki/{d['w'].replace(' ','_')}"])
ws=sheet('軍・方面軍',['ID','名称','種別','通称号','編成年月','司令部所在の推移','終戦時の上級部隊','終戦時所在','状態','概要','Wikipedia'],rows,{'A':6,'B':18,'C':8,'D':8,'E':11,'F':40,'G':16,'H':20,'I':14,'J':50,'K':40,'freeze':'C2'})
for r in ws.iter_rows(min_row=2,min_col=5,max_col=5):
    for c in r:c.number_format=MF
# 1c 独立混成旅団
rows=[]
for d in divs:
    if d['t']!='brig':continue
    y,m=map(int,d['f'].split('-'))
    rows.append([d['id'],d['n'],None if d['c']=='―' else d['c'],datetime.date(y,m,1),d['b'],' → '.join(p for _,p in d['tr']),d['a'],d['fl'],stx(d),byId[d['to']]['n'] if d.get('to') else None,d['s']])
ws=sheet('独立混成旅団',['ID','名称','通称号','編成年月','編成地','所在の推移','最後の上級部隊','最後の所在','状態','改編先の師団','概要'],rows,{'A':6,'B':24,'C':8,'D':11,'E':12,'F':40,'G':16,'H':22,'I':18,'J':14,'K':50,'freeze':'C2'})
for r in ws.iter_rows(min_row=2,min_col=4,max_col=4):
    for c in r:c.number_format=MF
# 1d 騎兵・砲兵・戦車ほか
rows=[]
for d in divs:
    if d['t']!='arm':continue
    try: y,m=map(int,d['f'].split('-'));fv=datetime.date(y,m,1)
    except Exception: fv=d['f']
    rows.append([d['id'],d['n'],ARMK[d['k']],None if d['c']=='―' else d['c'],fv,d['b'],' → '.join(p for _,p in d['tr']),d['a'],d['fl'],stx(d),byId[d['to']]['n'] if d.get('to') else None,d['s'],f"https://ja.wikipedia.org/wiki/{d['w'].replace(' ','_')}" if d['w'] else None])
ws=sheet('騎兵・砲兵・戦車ほか',['ID','名称','兵科','通称号','編成年月','編成地','所在の推移','最後の上級部隊','最後の所在','状態','改編先','概要','Wikipedia'],rows,{'A':6,'B':26,'C':12,'D':8,'E':11,'F':12,'G':44,'H':16,'I':22,'J':18,'K':16,'L':60,'M':36,'freeze':'C2'})
for r in ws.iter_rows(min_row=2,min_col=5,max_col=5):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
for r in ws.iter_rows(min_row=2,min_col=12,max_col=12):
    for c in r:c.alignment=Alignment(wrap_text=True,vertical='top')
# 1e 連隊・支援部隊（読み取り第1弾）
rows=[]
for l in open(ROOT+'/data/units_reg.txt',encoding='utf-8'):
    if l.startswith('#') or not l.strip():continue
    p=l.rstrip('\n').split('|');rows.append(p+[None]*(4-len(p)))
NREG=len(rows)
ws=sheet('連隊・支援部隊',['兵科','部隊','上級部隊の推移（1944年8月以降）','備考'],rows,{'A':12,'B':22,'C':70,'D':36,'freeze':'C2'})
# 2 所在（縦持ち）
rows=[]
for t in range(168):
    for d in divs:
        p=state(d,t)
        if not p:continue
        reg=PL[p][2]
        rows.append([ym(t),d['id'],d['n'],tl(d),p,reg,R2G[reg],sup(d,t),' → '.join(reversed(chain(d,t)))])
ws=sheet('所在（月別・縦持ち）',['年月','ID','名称','種別','所在地','地域','地域区分（8区分）','上級部隊','指揮系統'],rows,{'A':10,'B':6,'C':24,'D':13,'E':14,'F':12,'G':22,'H':14,'I':48})
for r in ws.iter_rows(min_row=2,min_col=1,max_col=1):
    for c in r:c.number_format=MF
print('long rows',len(rows))
# 3 所在（月別・横持ち）
hdr=['ID','名称']+[ymtxt(t) for t in range(168)]
rows=[]
for d in divs:
    rows.append([d['id'],d['n']]+[state(d,t) for t in range(168)])
ws=sheet('所在（月別・一覧表）',hdr,rows,{'A':6,'B':24,'freeze':'C2'})
for i in range(3,171):ws.column_dimensions[get_column_letter(i)].width=10
# 4 集計
rows=[]
for t in range(168):
    cnt=[0]*8;tot=0;inf=0;nb=0;nh=0
    for d in divs:
        if d['t']=='brig' and state(d,t):nb+=1
        if d['t']=='hq' and state(d,t):nh+=1
        if d['t'] in('det','brig','hq','arm'):continue
        p=state(d,t)
        if not p:continue
        g=[x[0] for x in GROUPS].index(R2G[PL[p][2]]);cnt[g]+=1;tot+=1
        if d['t'] in('inf','guard'):inf+=1
    rows.append([ym(t),tot,inf]+cnt+[nb,nh])
ws=sheet('集計（地域別の師団数）',['年月','師団数（支隊を除く全種別）','うち歩兵・近衛']+[g for g,_ in GROUPS]+['独立混成旅団数','軍司令部数'],rows,{'A':10,'B':14,'C':12,'D':12,'E':12,'F':10,'G':12,'H':12,'I':12,'J':12,'K':16})
for r in ws.iter_rows(min_row=2,min_col=1,max_col=1):
    for c in r:c.number_format=MF
# 5 師団長
rows=[]
for d in divs:
    if d['t'] in('hq','brig','arm'):continue
    for r in d['cm']:
        rows.append([d['id'],d['n'],r[0],r[1] or None,'1931年9月以前' if r[2]<0 else ym(r[2]),'終戦' if r[3]>=168 else ym(r[3])])
ws=sheet('師団長',['ID','師団','氏名','階級','着任','離任'],rows,{'A':6,'B':24,'C':18,'D':8,'E':12,'F':12})
for r in ws.iter_rows(min_row=2,min_col=5,max_col=6):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
# 5b 司令官・参謀
rows=[]
for d in divs:
    kind=HQK[d['k']] if d['t']=='hq' else (ARMK[d['k']] if d['t']=='arm' else TL.get(d['t'],''))
    rr=([[{'hq':'司令官','brig':'旅団長','arm':'旅団長・団長・司令官'}[d['t']]]+r for r in d['cm']] if d['t'] in('hq','brig','arm') else [])+[list(r) for r in d.get('st',[])]
    for r in rr: rows.append([d['id'],d['n'],kind,r[0],r[1],r[2] or None,'1931年9月以前' if r[3]<0 else ym(r[3]),'終戦' if r[4]>=168 else ym(r[4])])
ws=sheet('司令官・参謀',['ID','部隊','部隊の種別','職','氏名','階級','着任','離任'],rows,{'A':6,'B':22,'C':12,'D':14,'E':16,'F':7,'G':13,'H':12})
for r in ws.iter_rows(min_row=2,min_col=7,max_col=8):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
# 5c 陸軍中央の人事
ORGP=[('参謀本部',['参謀総長','参謀次長','第1部長（作戦）','作戦課長']),('陸軍省',['陸軍大臣','陸軍次官','軍務局長','人事局長','兵務局長']),('教育総監部',['教育総監']),('陸軍航空総監部',['陸軍航空総監'])]
P2O={p:o for o,ps in ORGP for p in ps}
SRC={'参謀次長':'人物記事・戦史から組み立て','第1部長（作戦）':'人物記事・戦史から組み立て','作戦課長':'人物記事・戦史から組み立て'}
rows=[[P2O[r[1]],r[1],r[2],r[3] or None,'1931年9月以前' if r[4]<0 else ym(r[4]),'終戦' if r[5]>=168 else ym(r[5]),SRC.get(r[1],'Wikipediaの一覧')] for r in D['ihq']]
ws=sheet('陸軍中央の人事',['機関','職','氏名','階級','着任','離任','出典'],rows,{'A':14,'B':16,'C':16,'D':7,'E':13,'F':12,'G':24})
for r in ws.iter_rows(min_row=2,min_col=5,max_col=6):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
# 5d 軍の主な部隊（師団・旅団以外）
rows=[[d['id'],d['n'],'1931年9月時点' if o[0]==0 else ym(o[0]),'終戦' if o[1]>=168 else ym(o[1]-1),o[2]] for d in divs if d.get('ot') for o in d['ot']]
ws=sheet('軍の主な部隊（師団以外）',['ID','軍','開始','終了（最終月）','師団・旅団以外の主な部隊'],rows,{'A':6,'B':18,'C':13,'D':13,'E':90})
for r in ws.iter_rows(min_row=2,min_col=3,max_col=4):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
# 6 上級部隊
rows=[]
for d in divs:
    for k,o in enumerate(d['ob']):
        nx=d['ob'][k+1][0] if k+1<len(d['ob']) else None
        rows.append([d['id'],d['n'],ym(o[0]),ym(nx) if nx is not None else '終戦・消滅まで',o[1],' → '.join(reversed(chain(d,o[0])))])
ws=sheet('上級部隊の推移',['ID','部隊','開始','次の変更','上級部隊','開始時の指揮系統'],rows,{'A':6,'B':24,'C':11,'D':12,'E':16,'F':52})
for r in ws.iter_rows(min_row=2,min_col=3,max_col=4):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
# 7 作戦
rows=[[e['n'],e.get('k','作戦'),ym(e['s']),ym(e['e']),e['p'],PL[e['p']][2],'、'.join(byId[x]['n'] for x in e['d'] if byId[x]['t']!='hq') or None,'、'.join(byId[x]['n'] for x in e['d'] if byId[x]['t']=='hq') or None,e['x'],e.get('u')] for e in sorted(EV,key=lambda e:(e['s'],e['e']))]
ws=sheet('作戦・戦闘',['名称','区分','開始','終了','地点','地域','参加した師団・旅団・支隊','指揮した軍','概要','上位の作戦'],rows,{'A':28,'B':7,'C':10,'D':10,'E':12,'F':11,'G':50,'H':22,'I':50,'J':24})
for r in ws.iter_rows(min_row=2,min_col=3,max_col=4):
    for c in r:c.number_format=MF
for r in ws.iter_rows(min_row=2,min_col=7,max_col=9):
    for c in r:c.alignment=Alignment(wrap_text=True,vertical='top')
# 8 勢力圏
KD={'home':'日本領','occ':'占領地・勢力下','ally':'同盟国'}
rows=[[c['n'],KD[c['k']],'1931年9月以前' if c['s']==0 else ym(c['s']),'終戦時も支配' if c['e']>167 else ym(c['e']-1)] for c in F['chunks']]
ws=sheet('勢力圏の区画',['区画','区分','支配の始まり','支配の終わり（最終月）'],rows,{'A':40,'B':14,'C':14,'D':18})
for r in ws.iter_rows(min_row=2,min_col=3,max_col=4):
    for c in r:
        if isinstance(c.value,datetime.date):c.number_format=MF
# 9 地名
rows=[[n,v[0],v[1],v[2],R2G[v[2]]] for n,v in sorted(PL.items(),key=lambda x:(x[1][2],x[0]))]
sheet('地名',['地名','緯度','経度','地域','地域区分（8区分）'],rows,{'A':16,'B':8,'C':8,'D':12,'E':22})
# 10 注記
ws=wb.create_sheet('注記')
notes=[
 ['この表について'],
 ['師団所在図（1931〜1945年）と同じデータです。所在は師団司令部の概略位置で、主要な移動だけを月単位で拾っています。'],
 ['「所在（月別・縦持ち）」は1行が「ある月のある師団」で、年月・地域・上級部隊で絞り込むと「1942年6月時点の在満師団」のような集計ができます。'],
 ['「集計（地域別の師団数）」は縦持ちの表から数えた値で、支隊・派遣隊は含みません。'],
 ['上級部隊と指揮系統は、Wikipedia日本語版の各師団記事の本文と一般的な戦史から組み立てた概略です。'],
 ['師団長は各記事の「歴代師団長」節から抽出しました。記事に一覧がない師団（第三次兵備の一部、教導飛行師団など）は空です。'],
 ['勢力圏の区画は地図表示のための概略で、中国の占領地は実際には都市と鉄道を押さえた「点と線」の支配でした。'],
 ['「軍・方面軍」「独立混成旅団」の2表と、月別の所在・上級部隊の表に含まれる軍司令部・旅団の行は、2026年12月に追加しました。軍司令部の所在は主な移転だけの概略です。独立混成旅団は日本語版Wikipediaに個別記事がほとんどないため、英語版Wikipediaの旅団一覧（Madejの資料に基づく）と一般的な戦史から組み立てており、師団より精度が落ちます。'],
 ['日付や地点は資料によって異同があり、誤りを含む可能性があります。研究に使う場合は戦史叢書などの原典で確認してください。'],
 ['主な出典：Wikipedia日本語版「大日本帝国陸軍師団一覧」と各師団の記事、「第三次兵備」、アジア歴史資料センターのグロッサリー'],
 ['「司令官・参謀」は、軍・方面軍の歴代司令官・参謀長・参謀副長・高級参謀・主任参謀と、各師団の歴代参謀長です。日本語版Wikipediaの各記事の人事節から抽出しました。関東軍・小笠原兵団・パラオ地区集団の司令官は一般的な戦史から補っています。階級は着任時のものです。'],
 ['「陸軍中央の人事」の参謀総長・陸軍大臣・陸軍次官・軍務局長・人事局長・兵務局長・教育総監・陸軍航空総監は日本語版Wikipediaの一覧から抽出しました。参謀次長・第1部長・作戦課長はまとまった一覧がないため、人物記事と一般的な戦史から組み立てています（出典列に明記）。「軍の主な部隊（師団以外）」は、師団・旅団を持たない時期のある軍について、連隊や守備隊などを概略で書き添えたものです。'],
 ['通称号：1940年9月に定められた兵団文字符です。それより前に解隊・改編した部隊は「―（文字符の制定前に解隊・改編）」、臨時の支隊・派遣隊は「―（支隊・派遣隊は母体部隊の文字符を使用）」、空欄はまだ確かめられていないものです。独立混成旅団と軍の多くは、アジア歴史資料センターのグロッサリー「公文書に見る終戦」に載る終戦時の部隊名（本州・九州・四国以外）から、本土の旅団は「陸軍部隊（主として内地）調査表」の「師団（混成旅団）等部隊索引」（Ref.C12121071400）と、留守業務局「課別部隊通称番号一覧表（全軍のもの）」昭和22年8月（Ref.C12121112600）の兵団文字符表から補いました。資料どうしで読みが食い違うものは両方を書いています。'],
 ['編成地からの移動：編成した月は編成地に置き、戦地・配備先へは翌月以降に移したことにしています（同じ月のうちに移った部隊も、地図では1か月遅れて動きます）。本土決戦期の師団の配備先は日本語版Wikipedia「第三次兵備」などで確かめました。'],
 ['2026年12月の照合：アジア歴史資料センター所蔵の「主要部隊略歴表（師団の部）」（Ref.C13070925700）で本土決戦期の師団の所在を、「主要部隊長参謀一覧表 昭和20年3月」で師団長・参謀長を、「主要部隊略歴表（旅団の部）昭和20年8月15日現在」（Ref.C12121058800ほか3冊）で独立混成旅団の編成年月と作戦場所を確かめ、食い違いを直しました。略歴表の編成年月が手元の値より遅い場合は改編の日付である可能性があるため、手元の値を残しています。'],
 ['「連隊・支援部隊」は、アジア歴史資料センター所蔵の「単一部隊概見表 昭和19年8月以降」（Ref.C12121069700・C12121069800・C12121069900・C12121070000・C12121070400）の手書きの表から、師団に属さない連隊・支援部隊の上級部隊の推移と復員を読み取ったものです（戦車・独立野砲兵・独立山砲兵・野戦重砲兵の連隊、鉄道の司令部・監部・連隊・独立大隊・材料廠・装甲列車隊・作業隊・停車場司令部など、船舶の司令部・輸送司令部・船舶団・砲兵連隊・通信・揚陸・海上輸送・機動輸送の部隊・野戦船舶廠・停泊場司令部など、船舶工兵連隊、海上挺進戦隊・基地大隊・整備隊、兵站病院、野戦予備病院班。番号が続き上級部隊の推移が同じものは1行にまとめ、全部で'+str(NREG)+'行）。この表には所在地が書かれていないため地図には載せず、地図のページでは「一覧」の「連隊・支援部隊」に載せています。判読に自信の持てない行は入れず、読めた部分だけのときは「…→」で始めています。兵站病院は第63〜第199のうち判読できたものです。'],
 ['「騎兵・砲兵・戦車ほか」は、師団に属さない旅団・団級の部隊（騎兵集団と騎兵第1〜第4旅団、野戦重砲兵旅団と軍砲兵、戦車団・教導戦車旅団・独立戦車第1〜第9旅団、海上機動第1〜第4旅団・機動第1旅団・船舶司令部、ほかに樺太混成旅団を独立混成旅団の表に追加）です。1945年まで残った部隊はアジア歴史資料センター所蔵の「主要部隊略歴表（旅団の部）」（Ref.C12121059500〜C12121059900）で編成と作戦場所を確かめ、日中戦争期の動員・復員は「支那事変動員部隊調査表」（Ref.C12121076300〜C12121076800）、第1〜第12砲兵司令部の編成と隷属の移り変わりは「単一部隊概見表 昭和19年8月以降」（Ref.C12121069700）、本土での所在は「陸軍部隊（主として内地）調査表」（Ref.C12121073000ほか）で確かめました。所在の細かな移り変わりは日本語版Wikipediaの部隊・連隊記事と作戦の戦闘序列から組み立てています。砲兵は旅団級の記録が乏しく、解隊時期を推定したものは概要にその旨を書いています。「司令官・参謀」には旅団長・団長・司令官の行も加えました。'],
 ['「師団一覧」の「編制区分」は、黄力民「日本陸軍師団組建与編組分類」による編成の経緯の分類を10区分にまとめ、地図の濃淡のために4段（重みの段）に束ねたものです。実際の戦力を測ったものではありません。ガダルカナル島・インパール・竹一船団などで大損害を受けた19件（18個師団）だけは、「大損害で一段薄く表示する期間」の列にある期間、地図と左上の図で一段下の段として扱っています。それ以外の細かな損耗は反映していません。地図には、輸送中に大損害を受けた海上移動（竹一船団・ビスマルク海海戦・松輸送・ヒ81船団・富山丸など12件）と、主要鉄道の概略も載せています。第3軍の歴代司令官・参謀長は日本語版Wikipedia「第3軍 (日本軍)」の表によりました。'],
]
import sys as _sys; _sys.path.insert(0, ROOT+'/scripts') if 'ROOT' in dir() else _sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from version import version
notes.append(['版：'+version()])
for n in notes:ws.append(n)
ws['A1'].font=Font(bold=True,size=12);ws.column_dimensions['A'].width=110
for r in ws.iter_rows(min_row=2):
    for c in r:c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save(ROOT+'/docs/rikugun_shidan_1931-1945.xlsx')
import os;print(os.path.getsize(ROOT+'/docs/rikugun_shidan_1931-1945.xlsx'))
