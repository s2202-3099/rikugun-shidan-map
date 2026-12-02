import json,re,sys
d=json.load(open(sys.argv[1])); pages=d['pages']; order=d['order']
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s); s=re.sub(r'<ref.*?</ref>','',s,flags=re.S)
    s=re.sub(r'\[\[ファイル:[^\]]*\]\]','',s)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s)
    s=re.sub(r'\{\{(?:lang|en)\|[^|}]*\|([^}]*)\}\}',r'\1',s)
    s=re.sub(r'\{\{[^{}]*\}\}','',s); s=re.sub(r'<br\s*/?>','/',s); s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r"'''?",'',s)
    return s.strip()
KW=re.compile(r'移駐|派遣|派兵|転用|上陸|移動|編成|復員|終戦|進出|転進|動員|出征|配置|駐屯|駐箚|編入|防衛|警備|進駐|移転|集結|到着|輸送|渡|撤退|玉砕|全滅|壊滅|作戦|守備|移る|転じ|向か|戦闘停止|武装解除|停戦|改編|廃止|解隊|復帰|帰還')
YR=re.compile(r'19[34]\d年|昭和\d+年|大正|明治')
out={}
for name in order:
    t=pages.get(name)
    if not t: continue
    info={}
    m=re.search(r'\{\{軍隊資料(.*?)\n\}\}',t,re.S)
    if m:
        for line in m.group(1).split('\n|'):
            if '=' in line:
                k,v=line.split('=',1); k=k.strip().lstrip('|'); v=clean(v)
                if k in('創設','廃止','所在地','編成地','通称号','最終上級部隊','最終位置','主な戦歴','上級部隊','兵科','兵種','人員') and v: info[k]=v
    body=t[m.end():] if m else t
    # drop sections
    parts=re.split(r'\n(==+[^=\n]+==+)\s*\n',body)
    keep=parts[0]; 
    for i in range(1,len(parts),2):
        h=parts[i]
        if re.search(r'師団長|参謀長|編制|編成表|所属部隊|脚注|参考|関連|外部|出典|注釈|旅団長|司令官|歴代|隷下|構成|部隊長',h): continue
        keep+='\n'+h+'\n'+parts[i+1]
    keep=clean(keep)
    sents=re.split(r'(?<=。)|\n',keep)
    sel=[s.strip(' *:#') for s in sents if YR.search(s) and KW.search(s) and not re.search(r'明治|大正',s)]
    txt=' '.join(sel)
    out[name]={'info':info,'text':txt}
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
tot=sum(len(v['text']) for v in out.values()); print(len(out),tot)
