import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # リポジトリの最上位
import json, shutil, sys
sys.path.insert(0, ROOT+'/scripts'); from version import version
t = open(ROOT+'/template/template.html', encoding='utf-8').read()
data = open(ROOT+'/data/data.json', encoding='utf-8').read()
land = open(ROOT+'/template/land.txt').read()
D = json.loads(data)
n = sum(1 for d in D['divs'] if d['t'] not in ('det','hq','brig','arm'))
nh = sum(1 for d in D['divs'] if d['t']=='hq'); nb = sum(1 for d in D['divs'] if d['t']=='brig'); na = sum(1 for d in D['divs'] if d['t']=='arm')
t = t.replace('const DATA=__DATA__;', 'const DATA=window.DATA;').replace('const LAND="__LAND__";', '').replace('__NE__', str(len(D['events']))).replace('__NH__', str(nh)).replace('__NB__', str(nb)).replace('__NA__', str(na)).replace('__NR__', str(len(D.get('regs',[])))).replace('__N__', str(n)).replace('__VER__', version())
t = t.replace('<script>__THREE__</script>',
              '<script src="three.min.js"></script><script src="land.js"></script><script src="land10.js" defer></script><script src="front.js"></script><script src="data.js"></script>')
assert '__' not in t.replace('__proto__', '')
open(ROOT+'/docs/index.html', 'w', encoding='utf-8').write(t)
open(ROOT+'/docs/land.js', 'w').write('window.LAND="' + land + '";')
open(ROOT+'/docs/data.js', 'w', encoding='utf-8').write('window.DATA=' + data + ';')
open(ROOT+'/docs/front.js', 'w', encoding='utf-8').write('window.FRONT=' + open(ROOT+'/front/front.json', encoding='utf-8').read() + ';')
open(ROOT+'/docs/land10.js','w').write('window.LAND10="'+open(ROOT+'/template/land10.txt').read()+'";')
_t=ROOT+'/template/node_modules/three/build/three.min.js'
if _os.path.exists(_t): shutil.copy(_t, ROOT+'/docs/three.min.js')  # npm install 済みなら three.js を更新
print(len(t))
