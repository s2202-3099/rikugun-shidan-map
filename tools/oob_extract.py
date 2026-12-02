import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import json,re
d=json.load(open(ROOT+'/raw/pages2.json'));P=d['pages']
data=json.load(open(ROOT+'/data/data.json'))
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s);s=re.sub(r'<ref.*?</ref>','',s,flags=re.S)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s);s=re.sub(r'\{\{[^{}]*\}\}','',s);s=re.sub(r"'''?",'',s);return s
ARMY=r'(関東軍|支那駐屯軍|朝鮮軍|台湾軍|北支那方面軍|中支那派遣軍|中支那方面軍|上海派遣軍|南支那方面軍|支那派遣軍|駐蒙(?:兵団|軍)|南方軍|印度支那駐屯軍|第\d+方面軍|第\d+軍|東部軍|中部軍|西部軍|北部軍|防衛総司令部|大本営|小笠原兵団|機甲軍|第\d+航空軍|緬甸方面軍|ビルマ方面軍|関東防衛軍|天皇直隷|第\d+総軍)'
out=[]
for dv in data['divs']:
    t=P.get(dv['w'],'')
    if not t: continue
    t=clean(t)
    sents=re.split(r'(?<=。)|\n',t)
    hits=[]
    for s in sents:
        if re.search(ARMY,s) and re.search(r'19[34]\d年|昭和\d+年',s) and re.search(r'編入|隷下|戦闘序列|指揮下|属し|属す|配属|転属|編合|移る|移り|入る|入り',s) and not re.search('師団長|参謀長',s[:12]):
            hits.append(re.sub(r'\s+',' ',s.strip(' *:#'))[:160])
    out.append(f"■{dv['id']} {dv['n']} 終:{dv['a']}\n  "+' / '.join(hits)[:900])
open(ROOT+'/data/oob_dump.txt','w').write('\n'.join(out))
print(sum(len(x) for x in out))
