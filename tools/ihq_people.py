import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import re,glob,os,json,sys
sys.path.insert(0,ROOT+'/scripts')
ERA={'明治':1867,'大正':1911,'昭和':1925}
def era(t):
    t=re.sub(r'(明治|大正|昭和)元年',lambda m:m.group(1)+'1年',t)
    t=re.sub(r'(明治|大正|昭和)(\d{1,2})年(?:\s*[（(]\d{4}年[）)])?',lambda m:f"{ERA[m.group(1)]+int(m.group(2))}年",t)
    t=re.sub(r'(\d{4})\s*[（(][^）)]*[）)]\s*年',r'\1年',t)
    return t
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s);s=re.sub(r'<ref.*?</ref>','',s,flags=re.S)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s);s=re.sub(r'\{\{[^{}]*\}\}','',s);s=re.sub(r"'''?",'',s);return s
POS={'参謀次長':r'参謀次長','第1部長':r'参謀本部第[1一]部長|作戦部長|参謀本部第1部長|第1部長','作戦課長':r'作戦課長|参謀本部第2課長|第2課長（作戦'}
NEG=r'関東軍|支那派遣軍|南方軍|総軍|方面軍|軍参謀|教育総監部|海軍|兼'
APPT=r'(長|官|参謀|司令|附|部員|課員|待命|予備役|班長|監|校|大臣|総裁|総督|顧問|議官|団|隊|師団|軍)'
def mi(y,m):return (y-1931)*12+m-9
out=[]
for f in sorted(glob.glob(ROOT+'/raw/ihq/p/*.txt')):
    who=os.path.basename(f)[:-4]
    t=era(clean(open(f,encoding='utf-8').read()))
    lines=t.split('\n');Y=None;ev=[]
    for ln in lines:
        s=ln.strip()
        if not s or s[0] not in '*:;#':continue
        body=s.lstrip('*:;# ')
        m=re.match(r'^(\d{4})年\s*(?:(\d{1,2})月)?',body)
        if m:
            Y=int(m.group(1));mo=int(m.group(2)) if m.group(2) else None
            rest=body[m.end():]
        else:
            m=re.match(r'^(\d{1,2})月',body)
            if not m or Y is None:continue
            mo=int(m.group(1));rest=body[m.end():]
        if mo is None:
            m2=re.search(r'(\d{1,2})月',rest[:6])
            if not m2: continue
            mo=int(m2.group(1))
        ev.append((Y,mo,rest))
    for i,(y,m,rest) in enumerate(ev):
        for k,pat in POS.items():
            mm=re.search(pat,rest)
            if not mm:continue
            pre=rest[max(0,mm.start()-8):mm.start()]
            if re.search(NEG,pre) and k!='参謀次長':continue
            if k=='参謀次長' and re.search(r'(軍|総軍)参謀次長|兼',rest[:mm.start()+1][-6:]):continue
            # end: next event that is an appointment
            e=None
            for y2,m2,r2 in ev[i+1:]:
                if (y2,m2)<=(y,m):continue
                if re.search(APPT,r2) and not re.fullmatch(r'\s*[-－：:、。]?\s*(陸軍)?(歩兵|砲兵|騎兵|工兵)?(少将|中将|大将|大佐)(に)?(進級|昇進)?[。]?\s*',r2):
                    e=(y2,m2);break
            out.append((k,who,y,m,e,rest[:60]))
for o in sorted(out,key=lambda x:(x[0],x[2],x[3])):
    if o[2]>=1929: print(o)
