import sys,json,base64,os
from playwright.sync_api import sync_playwright
R='/home/claude/reel2/'; tm=json.load(open(R+'timing.json')); os.makedirs(R+'fr',exist_ok=True)
open(R+'data.js','w').write('const T='+json.dumps(tm,ensure_ascii=False)+';const GOLD='+open(R+'gold.json').read()+';') if not os.environ.get('NODATA') else None
N=int(tm['total']*30); m=sys.argv[1]
fr=[int(float(a)*30) for a in sys.argv[2:]] if m=='still' else range(int(sys.argv[2]),N,int(sys.argv[3]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1100,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('file://'+R+'page.html'); g.wait_for_timeout(600); g.evaluate("Promise.all(['800 40px Sora','700 40px Sora','800 40px Inter','500 40px Inter'].map(f=>document.fonts.load(f)))")
    for i in fr: open(R+(f'still_{i}.jpg' if m=='still' else f'fr/{i:05d}.jpg'),'wb').write(base64.b64decode(g.evaluate(f'jpg({i/30})')))
    print('frames',N,'err',er[:3]); b.close()
