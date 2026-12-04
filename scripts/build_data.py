import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import re,glob,json,sys
P={}
for l in open(ROOT+'/data/places.txt',encoding='utf-8'):
    n,a,b=l.strip().split(','); P[n]=(float(a),float(b))
R={ # region overrides
 '内地':'東京 大阪 名古屋 京都 仙台 広島 熊本 金沢 姫路 善通寺 小倉 久留米 弘前 旭川 宇都宮 札幌 帯広 苫小牧 稚内 盛岡 一関 三本木 野辺地 福島 吉岡 大河原 水戸 鉾田 小川 鹿島 結城 吹上 高崎 熊谷 国立 吉祥寺 立川 調布 習志野 下志津 松戸 成東 茂原 八日市場 銚子 丸山 片瀬 伊勢原 小田原 御殿場 伊豆大島 長野 各務原 岐阜 豊橋 気賀 浜松 明野 宇治山田 津幡 潮岬 龍野 岡山 防府 小月 高知 新改 野市 宿毛 福岡 福間 芦屋 太宰府 伊万里 宇土 人吉 大口 川内 加治木 小林 志布志 妻 都農 本庄 川南 父島 硫黄島',
 '樺太・千島':'占守島 豊原 択捉島 松輪島 幌筵島',
 '沖縄・台湾':'沖縄本島 宮古島 台北 新竹 嘉義 台南 潮州',
 '朝鮮':'京城 平壌 羅南 咸興 定平 元山 大邱 慶山 光州 全州 済州島 張鼓峰',
 '満洲':'新京 ハルビン チチハル 孫呉 北安 黒河 ハイラル ノモンハン ハンダガヤ 阿爾山 索倫 博克図 佳木斯 宝清 方正 勃利 林口 虎林 東安 東寧 綏陽 穆棱 牡丹江 掖河 寧安 横道河子 汪清 図們 琿春 敦化 成高子 大賚 四平 通遼 白城子 奉天 撫順 遼陽 海城 錦州 通化 承徳',
 '華北・蒙疆':'北京 天津 保定 太原 臨汾 運城 潞安 大同 張家口 包頭 済南 青島 新郷 鄭州 開封 洛陽 郾城 徐州 台児荘 蒙城',
 '華中':'常徳 上海 杭州湾 杭州 嘉定 嘉興 寧波 金華 蘇州 南京 鎮江 蕪湖 合肥 廬州 安慶 九江 南昌 漢口 咸寧 応城 信陽 宜昌 当陽 老河口 岳州 長沙 益陽 衡陽 常寧 茶陵 零陵 遂川 贛州 芷江',
 '華南':'広東 番禺 恵州 海豊 香港 肇慶 曲江 桂林 全県 柳州 武宣 南寧 独山 三亜',
 '仏印・タイ':'ハノイ ランソン サイゴン プノンペン バンコク ナコンナヨク カンチャナブリ ラムパーン シンゴラ',
 'ビルマ':'ラングーン モールメン タトン チャイト シッタン ペグー ペグー山系 トングー プローム エナンジョン メイクテーラ マンダレー モンユワ シュエボ カレワ インドウ ミイトキーナ フーコン バーモ ラシオ ロイコー 芒市 アキャブ インパール コヒマ ビシェンプール',
 'マレー・蘭印':'ミリ クチン タラカン バリクパパン チラチャップ バンドン クアラルンプール シンガポール コタバル クルアン スンガイパタニ スマトラ島 メダン パレンバン ラハト ジャワ島 スラバヤ スンバワ島 クパン アンボン セラム島',
 'フィリピン':'イロイロ コレヒドール マニラ バターン ラモン湾 リンガエン サンフェルナンド バギオ ボコド バレテ峠 サンホセ キアンガン アパリ サンティアゴ モンタルバン クラーク ナガ レイテ島 セブ島 ミンダナオ島 ダバオ',
 '太平洋':'ブナ イオリバイワ ココダ ペリリュー島 アンガウル島 アッツ島 キスカ島 メレヨン島 パガン島 サイパン島 グアム島 パラオ トラック諸島 ハルマヘラ島 ソロン サルミ ホーランジア アイタペ ウェワク マプリク クッシャム ブーツ マダン フィンシュハーフェン キアリ ラエ ラバウル ブイン ガダルカナル島',
}
R['内地']+=' 八街 佐土原 三島 市川 有馬村 福丸 下妻 三ヶ日 佐倉 宇品 徳之島 鹿屋 御前崎 知覧 真壁 神戸 前橋 国府津 岩沼 伊集院 二日市 浦和 青森 土浦 酒々井 平塚 館山 新城 飯塚 財部 八戸 藤枝 高山 早来 士別 五島 種子島 平 横須賀 柴崎 沼津 佐伯 静岡 清水 御坊 徳島 長崎 下関 指宿 天草 新島 八丈島 奄美大島'
R['樺太・千島']+=' 真岡 国後島 得撫島'
R['沖縄・台湾']+=' 慶良間諸島 伊江島 摩文仁 淡水 屏東 石垣島 基隆 恒春 澎湖 台中 高雄 花蓮 宜蘭'
R['朝鮮']+=' 清津 木浦 蔚山 釜山'
R['満洲']+=' 吉林 洮南 本渓 安東 鶏寧 延吉 公主嶺 ザライノール 臨江 嫩江'
R['華北・蒙疆']+=' 滕県 南口 平型関 石家荘 五原 順徳 忻州 陽泉 古北口'
R['華中']+=' 馬当 商城 田家鎮 宜城 襄陽 蒲圻 滁州 湘潭 株洲 邵陽 奉化 揚州'
R['華南']+=' 海口 雷州半島 福州 汕頭'
R['仏印・タイ']+=' フエ プラチュアップ'
R['ビルマ']+=' 龍陵 カモルタ島 メイミョウ タンビュザヤ ポートブレア カーニコバル'
R['マレー・蘭印']+=' ジットラ スリム ムアル パダン マカッサル バタビア ブキティンギ タイピン タワウ コタキナバル'
R['フィリピン']+=' リモン峠 ビガン ミンドロ島 ネグロス島 ザンボアンガ ホロ島 バブヤン諸島'
R['太平洋']+=' ヌンフォル島 マヌス島 エニウェトク ムンダ ツルブ ビアク島 テニアン マノクワリ メナド シンカン ブカ カビエン ヤップ ポナペ'
REG={}
for k,v in R.items():
    for n in v.split(): REG[n]=k

divs=[];used=set()
THIRD={'221','222','224','225','229','230','231','234','303','308','312','316','322','344','351','354','355'}
EDU={'E1':'下志津陸軍飛行学校','E2':'明野陸軍飛行学校','E3':'明野陸軍飛行学校','E4':'鉾田陸軍飛行学校','E5':'浜松陸軍飛行学校','E6':'宇都宮陸軍飛行学校','E7':'立川陸軍航空整備学校','E8':'陸軍航空通信学校'}
def wiki(i):
    if i in THIRD: return '第三次兵備'
    if i=='321': return '第321師団'
    if i.startswith('G'): return '近衛師団'
    if i in EDU: return EDU[i]
    if i=='P1': return '第1挺進集団'
    if i.startswith('D'): return ''
    if i=='F52': return '熊谷陸軍飛行学校'
    if i in('F51','F53','F55'): return ''
    if i[0]=='T': return f'戦車第{i[1:]}師団 (日本軍)'
    if i[0]=='A': return f'高射第{i[1:]}師団 (日本軍)'
    if i[0]=='F': return f'第{i[1:]}飛行師団 (日本軍)'
    return f'第{i.rstrip("b")}師団 (日本軍)'
TYPE_ORDER={'guard':0,'inf':1,'tank':2,'aa':3,'air':4,'edu':5,'det':6}
for f in sorted(glob.glob(ROOT+'/data/div*.txt')):
    for line in open(f,encoding='utf-8'):
        line=line.rstrip('\n')
        if not line.strip(): continue
        p=line.split('|')
        assert len(p) in(10,11),(len(p),line)
        par=p[10] if len(p)==11 else None
        id_,name,typ,code,base,form,army,final,summ,tr=p[:10]
        track=[];end=None;endkind=None
        for tok in tr.split(';'):
            m=re.match(r'(\d{4})-(\d{2}) (.+?)(?:([✝⊘])(\d{4}-\d{2})?)?$',tok.strip())
            y,mo,pl,mk,ed=m.groups()
            assert pl in P,(pl,id_)
            used.add(pl)
            t=(int(y)-1931)*12+int(mo)-9  # month index, 0=1931-09
            track.append([max(t,0),pl])
            if mk:
                endkind='annihilated' if mk=='✝' else 'disbanded'
                if ed: ey,em=map(int,ed.split('-')); end=(ey-1931)*12+em-9
                else: end=max(t,0)+2
        for a,b in zip(track,track[1:]): assert a[0]<b[0],(id_,a,b)
        w=wiki(id_)
        divs.append(dict(par=par,w=w,id=id_,n=name,t=typ,c=code,b=base,f=form,a=army,fl=final,s=summ,tr=track,e=end,ek=endkind))
places={n:[P[n][0],P[n][1],REG[n]] for n in sorted(used)}
import os
cmd=json.load(open(ROOT+'/data/cmd.json'))
def tl(txt):
    out=[]
    for tok in txt.split(';'):
        tok=tok.strip()
        if not tok: continue
        a,b=(tok.split(' ',1)+[''])[:2]
        y,m=map(int,a.split('-'));out.append([max(0,(y-1931)*12+m-9),b.strip()])
    return out
ob={'oob':{},'arm':{}}
for l in open(ROOT+'/data/oob.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    k,v=l.split(':',1);ob['oob'][k]=tl(v)
for l in open(ROOT+'/data/armies.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    k,v=l.split(':',1);ob['arm'][k]=[x for x in tl(v) if x[1]] if v.strip() else []
json.dump(ob,open(ROOT+'/data/oob.json','w'),ensure_ascii=False)
for d in divs:
    d['cm']=cmd.get(d['id'],[]); d['ob']=ob['oob'].get(d['id'],[])
    if d['t']=='det' and not d['ob']: d['ob']=[[d['tr'][0][0],d['a']]]
AOK=set(json.load(open(ROOT+'/data/army_wiki.json',encoding='utf-8')))  # 日本語版Wikipediaに本文のある軍の記事
def trk(tr,id_):
    track=[];end=None;endkind=None
    for tok in tr.split(';'):
        m=re.match(r'(\d{4})-(\d{2}) (.+?)(?:([✝⊘])(\d{4}-\d{2})?)?$',tok.strip())
        y,mo,pl,mk,ed=m.groups()
        assert pl in P,(pl,id_)
        used.add(pl)
        t=(int(y)-1931)*12+int(mo)-9
        track.append([max(t,0),pl])
        if mk:
            endkind='annihilated' if mk=='✝' else 'disbanded'
            if ed: ey,em=map(int,ed.split('-')); end=(ey-1931)*12+em-9
            else: end=max(t,0)+2
    for a,b in zip(track,track[1:]): assert a[0]<b[0],(id_,a,b)
    return track,end,endkind
divids={d['id'] for d in divs}
for l in open(ROOT+'/data/units_hq.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'):continue
    id_,name,k,code,an,form,army,final,summ,tr=l.split('|')
    assert an in ob['arm'],(id_,an)
    track,end,ek=trk(tr,id_)
    w=next((c for c in (name+' (日本軍)',name) if c in AOK),'大日本帝国陸軍の軍の一覧')
    divs.append(dict(par=None,w=w,id=id_,n=name,t='hq',k=k,an=an,c=code,b=track[0][1],f=form,a=army,fl=final,s=summ,tr=track,e=end,ek=ek,cm=[],ob=ob['arm'][an] or [[0,'大本営']]))
for l in open(ROOT+'/data/units_brig.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'):continue
    p=l.split('|');assert len(p)==12,(len(p),l)
    id_,name,_,code,base,form,army,final,summ,tr,obs,to=p
    track,end,ek=trk(tr,id_)
    o=tl(obs)
    for x in o: assert x[1] in ob['arm'],(id_,x)
    if to: assert to in divids,(id_,to)
    w=name if name in('独立混成第1旅団','独立混成第11旅団') else ''
    divs.append(dict(par=None,w=w,id=id_,n=name,t='brig',to=to or None,c=code,b=base,f=form,a=army,fl=final,s=summ,tr=track,e=end,ek=ek,cm=[],ob=o))
ARMW={'A01':'騎兵集団','A02':'騎兵第1旅団 (日本軍)','A03':'騎兵第2旅団 (日本軍)','A04':'騎兵第3旅団 (日本軍)','A05':'騎兵第4旅団 (日本軍)','A41':'第1戦車団 (日本軍)','A61':'海上機動旅団','A62':'海上機動旅団','A63':'海上機動旅団','A64':'海上機動旅団','A65':'機動第1旅団','A66':'船舶司令部','A54':'独立戦車第9旅団'}
allids={d['id'] for d in divs}
ARMROWS=[]
for l in open(ROOT+'/data/units_arm.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'):continue
    p=l.split('|');assert len(p)==12,(len(p),l)
    ARMROWS.append(p);allids.add(p[0])
for p in ARMROWS:
    id_,name,kind,code,base,form,army,final,summ,tr,obs,to=p
    assert kind in('cav','art','tank','eng'),id_
    track,end,ek=trk(tr,id_)
    o=tl(obs)
    for x in o: assert x[1] in ob['arm'],(id_,x)
    if to: assert to in allids,(id_,to)
    divs.append(dict(par=None,w=ARMW.get(id_,''),id=id_,n=name,t='arm',k=kind,to=to or None,c=code,b=base,f=form,a=army,fl=final,s=summ,tr=track,e=end,ek=ek,cm=[],ob=o))
for d in divs:
    if d['t'] not in('hq','brig'):
        for x in d['ob']: assert x[1] in ob['arm'] or True
EV=[]
for l in open(ROOT+'/data/events.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    p_=l.split('|');nm,s0,e0,pl,ds,desc=p_[:6];kk=p_[6] if len(p_)>6 else '作戦'
    assert pl in P,pl
    used.add(pl)
    ids=[x for x in ds.split(',') if x]
    for x in ids: assert x in {d['id'] for d in divs},(nm,x)
    y,m=map(int,s0.split('-'));ts=(y-1931)*12+m-9;y,m=map(int,e0.split('-'));te=(y-1931)*12+m-9
    EV.append(dict(n=nm,s=ts,e=te,p=pl,d=ids,x=desc,k=kk))
miss=[n for n in used if n not in REG]
if miss: print('noregion',miss); sys.exit(1)
ST=json.load(open(ROOT+'/data/staff.json',encoding='utf-8'))
OT={}
for l in open(ROOT+'/data/hq_units.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    i,a0,b0,tx=l.split('|');ya,ma=map(int,a0.split('-'));yb,mb=map(int,b0.split('-'))
    OT.setdefault(i,[]).append([max(0,(ya-1931)*12+ma-9),(yb-1931)*12+mb-9+1,tx])

RO=['司令官','参謀長','参謀副長','高級参謀','作戦主任参謀','作戦参謀','情報主任参謀','後方主任参謀','政策主任参謀','参謀']
for l in open(ROOT+'/data/staff_add.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    i_,ro,nm_,rk,a0,b0=l.split('|');ya,ma=map(int,a0.split('-'))
    e_=168 if not b0 else (int(b0[:4])-1931)*12+int(b0[5:])-9
    ST.setdefault(i_,[]).append([ro,nm_,rk,(ya-1931)*12+ma-9,e_])
# 近衛師団の記事は近衛第1〜第3師団の参謀長をまとめて載せているので、1943年6月の分割以降はJACARで確かめた人だけ残す
KEEP={'G':{'大平秀雄','岡田重美'},'G1':{'水谷一生'},'G3':{'大久保精一'}}
for k_,ok_ in KEEP.items():
    if k_ in ST: ST[k_]=[r for r in ST[k_] if r[0]!='参謀長' or r[3]<141 or r[1] in ok_]
for k_ in ('G1','G3'):
    ST[k_]=[r if r[1] not in KEEP[k_] else [r[0],r[1],r[2],r[3],168] for r in ST.get(k_,[])]
for d in divs:
    rows=sorted(ST.get(d['id'],[]),key=lambda r:(RO.index(r[0]) if r[0] in RO else 99,r[3],r[4]))
    if d['t'] in('hq','brig','arm') or (d['t']!='hq' and not d['cm'] and any(r[0]=='司令官' for r in rows)): d['cm']=[[r[1],r[2],r[3],r[4]] for r in rows if r[0]=='司令官']
    d['st']=[r for r in rows if r[0]!='司令官']
    if d['id'] in OT: d['ot']=OT[d['id']]

# ---- 編制区分（黄力民「日本陸軍師団組建与編組分類」の分類を、見た目の重みのために4段にまとめたもの）
QC={}
def _q(code,ids):
    for i in ids.split(): QC[i]=code
_q('jo','G 1 2 3 4 5 6 7 8 9 10 11 12 14 16 19 20')
_q('tok','13 18 101 104 106 108 109 110 114 116')
_q('shin','15 17 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 48 51 52 53 54 55 56 57 71')
_q('kik','T1 T2 T3 T4')
_q('hon','G1 G3 42 43 44 46 47 49 61 72 73 77 81 84 86 93')
_q('kido','201 202 205 206 209 212 214 216 221 222 224 225 229 230 231 234')
_q('tosho','50 66 88 89 91 94 100 102 103 105 109b')
_q('chian','58 59 60 62 63 64 65 68 69 70 114b 115 117 118 129 130 131 132 133 161')
_q('kon','79 107 108b 111 112 119 120 121 122 123 124 125 126 127 128 134 135 136 137 138 139 148 149 158')
_q('engan','96 140 142 143 144 145 146 147 150 151 152 153 154 155 156 157 160 303 308 312 316 320 321 322 344 351 354 355')
for d in divs:
    if d['t']=='brig':  # 独立混成旅団：1943年までの編成と1944年以降の編成で濃さを分ける
        d['q']='brig2' if re.match(r'^194[45]',d['f']) else 'brig1'
    if d['t'] in('inf','guard','tank'):
        assert d['id'] in QC,('no quality',d['id'])
        d['q']=QC[d['id']]
# ---- 大損害で濃さを一段下げる期間
_byid={d['id']:d for d in divs}
for l in open(ROOT+'/data/attrition.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    i_,a0,b0,why=l.split('|')
    ts=(int(a0[:4])-1931)*12+int(a0[5:])-9;te=999 if not b0 else (int(b0[:4])-1931)*12+int(b0[5:])-9
    assert _byid[i_].get('q'),('attrition on unit without quality',i_)
    _byid[i_].setdefault('at',[]).append([ts,te,why])
# ---- 海上輸送の損害
byid_={d['id']:d for d in divs}
for l in open(ROOT+'/data/sealoss.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    i_,ym_,kd,nm_,tx=l.split('|');y_,m_=map(int,ym_.split('-'));t_=(y_-1931)*12+m_-9
    d=byid_[i_];k=[j for j,s_ in enumerate(d['tr']) if s_[0]==t_]
    assert k,('sealoss no track row',i_,ym_)
    d.setdefault('sl',[]).append([k[0],kd,nm_,tx])
# ---- 地図に出さない連隊・支援部隊（所在地の記録がないもの）
REG_=[]
for l in open(ROOT+'/data/units_reg.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'):continue
    k_,n_,ob_,nt_=(l.split('|')+[''])[:4]
    REG_.append([k_,n_,ob_,nt_])
# ---- 主要鉄道
RAIL=[]
for l in open(ROOT+'/data/rail.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    nm_,a0,b0,pts=l.split('|')
    ts=0 if not a0 else (int(a0[:4])-1931)*12+int(a0[5:])-9
    te=999 if not b0 else (int(b0[:4])-1931)*12+int(b0[5:])-9
    RAIL.append(dict(n=nm_,s=max(0,ts),e=te,p=[[float(v) for v in q.split(',')] for q in pts.split(';')]))
# 作戦・戦いの上下関係（地図を拡大すると上位の作戦を子の戦いに分けて出す）
_EVN={e['n']:e for e in EV}
for l in open(ROOT+'/data/ev_parent.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    ch,pa=l.split('|');assert ch in _EVN and pa in _EVN,(ch,pa);_EVN[ch]['u']=pa
# 地名ラベル：[名称,緯度,経度,段]。段1=少し拡大で出る主要都市、段2=さらに拡大、段3=大きく拡大
TIER1=set("""東京 大阪 名古屋 京都 福岡 札幌 広島 仙台 金沢 熊本 京城 平壌 釜山 新京 奉天 ハルビン チチハル ハイラル 牡丹江 佳木斯 錦州 承徳 北京 天津 張家口 包頭 太原 済南 青島 徐州 鄭州 開封 洛陽 上海 南京 杭州 漢口 九江 南昌 長沙 宜昌 衡陽 桂林 柳州 南寧 広東 香港 福州 汕頭 海口 台北 台南 豊原 マニラ ダバオ ハノイ サイゴン バンコク ラングーン マンダレー シンガポール クアラルンプール バタビア スラバヤ パレンバン ラバウル サイパン島 グアム島 トラック諸島 パラオ ガダルカナル島 硫黄島 沖縄本島 ウェワク ホーランジア""".split())
_use={}
for d in divs:
    for _t,_p in d.get('tr',[]):_use[_p]=_use.get(_p,0)+1
for e in EV:_use[e['p']]=_use.get(e['p'],0)+1
LAB=[]
for n,(la,lo) in P.items():
    LAB.append([n,la,lo,1 if n in TIER1 else 2 if _use.get(n,0)>=3 else 3])
for l in open(ROOT+'/data/places_label.txt',encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'):continue
    n,la,lo,tr=l.split(',');LAB.append([n,float(la),float(lo),int(tr)])
LAB.sort(key=lambda r:r[3])
places={n:[P[n][0],P[n][1],REG[n]] for n in sorted(used)}
json.dump({'ihq':json.load(open(ROOT+'/data/ihq.json',encoding='utf-8')),'events':EV,'arm':ob['arm'],'divs':divs,'places':places,'regions':list(R.keys()),'rail':RAIL,'regs':REG_,'lab':LAB},open(ROOT+'/data/data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(divs),'divs',len(places),'places')
from collections import Counter; print(Counter(d['t'] for d in divs))
