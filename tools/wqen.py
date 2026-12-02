import json,sys,urllib.request,urllib.parse,time
def api(**kw):
    kw.update(format='json',formatversion='2')
    req=urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(kw),headers={'User-Agent':'research-bot/0.1 (personal research)'})
    for k in range(5):
        try: return json.load(urllib.request.urlopen(req,timeout=60))
        except Exception as e: print('retry',e,file=sys.stderr); time.sleep(6*(k+1))
def pages(titles):
    res={}
    for i in range(0,len(titles),20):
        d=api(action='query',prop='revisions',rvprop='content',rvslots='main',titles='|'.join(titles[i:i+20]),redirects='1')
        redir={r['to']:r['from'] for r in d['query'].get('redirects',[])}
        for p in d['query']['pages']:
            res[redir.get(p['title'],p['title'])]=p['revisions'][0]['slots']['main']['content'] if 'revisions' in p else None
        time.sleep(2)
    return res
