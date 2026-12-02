import json,urllib.request,urllib.parse,time,os,sys,re
out=sys.argv[1]; titles=json.load(open(sys.argv[2]))
pages=json.load(open(out)) if os.path.exists(out) else {}
for n in titles:
    if n in pages: continue
    url='https://ja.wikipedia.org/w/index.php?'+urllib.parse.urlencode({'action':'raw','title':n})
    req=urllib.request.Request(url,headers={'User-Agent':'DivisionResearch/0.1 (personal non-commercial)'})
    for k in range(4):
        try:
            t=urllib.request.urlopen(req,timeout=60).read().decode('utf-8')
            m=re.match(r'#(?:REDIRECT|転送)\s*\[\[([^\]#|]+)',t,re.I)
            pages[n]=t; 
            if m: pages[n]='@@REDIRECT '+m.group(1)
            break
        except urllib.error.HTTPError as e:
            if e.code==404: pages[n]=None;break
            time.sleep(6*(k+1))
        except Exception as e: time.sleep(5)
    json.dump(pages,open(out,'w'),ensure_ascii=False)
    time.sleep(1.3)
print('done',sum(1 for v in pages.values() if v))
