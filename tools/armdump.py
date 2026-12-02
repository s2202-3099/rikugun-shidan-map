import json,re,sys
P=json.load(open(sys.argv[1]))
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s);s=re.sub(r'<ref.*?</ref>','',s,flags=re.S)
    s=re.sub(r'\[\[ファイル:[^\]]*\]\]','',s)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s);s=re.sub(r'\{\{[^{}]*\}\}','',s);s=re.sub(r"'''?",'',s);s=re.sub(r'<br\s*/?>','/',s);s=re.sub(r'<[^>]+>','',s);return s
KW=re.compile(sys.argv[2])
for n,t in P.items():
    if not t or t.startswith('@@'):
        print('■'+n,t[:40] if t else 'なし');continue
    info={}
    m=re.search(r'\{\{軍隊資料(.*?)\n\}\}',t,re.S)
    if m:
        for line in m.group(1).split('\n|'):
            if '=' in line:
                k,v=line.split('=',1);k=k.strip().lstrip('|');v=re.sub(r'\s+','',clean(v))
                if k in('創設','廃止','所在地','編成地','通称号','最終上級部隊','最終位置','上級部隊') and v: info[k]=v[:90]
    body=clean(t[m.end():] if m else t)
    body=re.split(r'\n==+\s*(?:歴代|脚注|参考|関連|出典|注釈|隷下|最終司令部|編制|戦闘序列|主要)',body)[0]
    sents=[x.strip(' *:#') for x in re.split(r'(?<=。)|\n',body)]
    sel=[s for s in sents if re.search(r'19[34]\d年|昭和\d+年',s) and KW.search(s)]
    print('■'+n,'|'.join(f'{k}:{v}' for k,v in info.items()))
    print('  '+' / '.join(x[:140] for x in sel)[:700])
