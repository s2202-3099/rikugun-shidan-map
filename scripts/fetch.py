import json,re,sys,urllib.request,urllib.parse,time,os
src=sys.argv[1]; out=sys.argv[2]
t=json.load(open(src))['parse']['wikitext']
sec=t.split('== 参考文献')[0]
links=[]
for m in re.finditer(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',sec):
    n=m.group(1)
    if '師団' in n or '挺進' in n or '集団' in n:
        if n not in links: links.append(n)
print(len(links))
pages={}
for i in range(0,len(links),10):
    batch=links[i:i+10]
    q=urllib.parse.urlencode({'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':'|'.join(batch),'format':'json','formatversion':'2','redirects':'1'})
    req=urllib.request.Request('https://ja.wikipedia.org/w/api.php?'+q,headers={'User-Agent':'research-bot/0.1 (personal research)'})
    for k in range(6):
        try:
            d=json.load(urllib.request.urlopen(req,timeout=60)); break
        except Exception as e:
            print('retry',i,e); time.sleep(10*(k+1))
    redir={r['to']:r['from'] for r in d['query'].get('redirects',[])}
    for p in d['query']['pages']:
        if 'revisions' in p:
            pages[redir.get(p['title'],p['title'])]=p['revisions'][0]['slots']['main']['content']
        else: print('missing',p['title'])
    time.sleep(3)
json.dump({'order':links,'pages':pages},open(out,'w'),ensure_ascii=False)
print(len(pages), sum(len(v) for v in pages.values()))
