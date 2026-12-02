import json,re,sys,urllib.request,urllib.parse,time,os
src=sys.argv[1]; out=sys.argv[2]
t=json.load(open(src))['parse']['wikitext']
sec=t.split('== 参考文献')[0]
links=[]
for m in re.finditer(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',sec):
    n=m.group(1)
    if ('師団' in n or '挺進' in n or '集団' in n) and n not in links: links.append(n)
pages=json.load(open(out))['pages'] if os.path.exists(out) else {}
todo=[l for l in links if l not in pages]
print('todo',len(todo),flush=True)
for n in todo:
    q=urllib.parse.urlencode({'action':'raw','title':n})
    url='https://ja.wikipedia.org/w/index.php?'+q
    req=urllib.request.Request(url,headers={'User-Agent':'DivisionResearch/0.1 (personal non-commercial; contact none)'})
    for k in range(5):
        try:
            pages[n]=urllib.request.urlopen(req,timeout=60).read().decode('utf-8'); break
        except urllib.error.HTTPError as e:
            print('err',n,e.code,flush=True)
            if e.code==404: break
            time.sleep(5*(k+1))
        except Exception as e:
            print('err',n,e,flush=True); time.sleep(5)
    json.dump({'order':links,'pages':pages},open(out,'w'),ensure_ascii=False)
    time.sleep(1.2)
print('done',len(pages),flush=True)
