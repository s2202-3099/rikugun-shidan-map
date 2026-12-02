import json,sys,urllib.request,urllib.parse,time
def api(**kw):
    kw.update(format='json',formatversion='2')
    req=urllib.request.Request('https://ja.wikipedia.org/w/api.php?'+urllib.parse.urlencode(kw),headers={'User-Agent':'research-bot/0.1 (personal research)'})
    for k in range(5):
        try: return json.load(urllib.request.urlopen(req,timeout=60))
        except Exception as e: print('retry',e,file=sys.stderr); time.sleep(5*(k+1))
def cat(c):
    out=[];cont={}
    while True:
        d=api(action='query',list='categorymembers',cmtitle='Category:'+c,cmlimit='500',**cont)
        out+= [m['title'] for m in d['query']['categorymembers']]
        if 'continue' in d: cont={'cmcontinue':d['continue']['cmcontinue']}
        else: return out
def pages(titles):
    res={}
    for i in range(0,len(titles),20):
        d=api(action='query',prop='revisions',rvprop='content',rvslots='main',titles='|'.join(titles[i:i+20]),redirects='1')
        redir={r['to']:r['from'] for r in d['query'].get('redirects',[])}
        for p in d['query']['pages']:
            if 'revisions' in p: res[redir.get(p['title'],p['title'])]=p['revisions'][0]['slots']['main']['content']
            else: res[p['title']]=None
        time.sleep(1)
    return res
if __name__=='__main__':
    if sys.argv[1]=='cat':
        for c in sys.argv[2:]: print('##',c); print('\n'.join(cat(c)))
    elif sys.argv[1]=='search':
        d=api(action='query',list='search',srsearch=sys.argv[2],srlimit='50'); print('\n'.join(x['title'] for x in d['query']['search']))
