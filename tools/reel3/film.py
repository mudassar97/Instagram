# python3 film.py <folge> still <t...> <ziel.png>  |  python3 film.py <folge> all <start> <schritt>
import sys,json,base64,os,io
from playwright.sync_api import sync_playwright
R='/home/claude/reel3/'; n,m=sys.argv[1:3]; B=f'{R}build/{n}/'; tm=json.load(open(B+'timing.json')); os.makedirs(B+'fr',exist_ok=True)
if m=='still' or sys.argv[3]=='0': open(B+'data.js','w').write('const T='+json.dumps(tm,ensure_ascii=False)+';const DATA='+open(R+'data.json').read()+';')
N=int(tm['total']*30)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1100,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    g.goto(f'file://{R}page.html?ep={n}'); g.wait_for_timeout(700); g.evaluate("Promise.all(['800 40px Sora','700 40px Sora','800 40px Inter','700 40px Inter','500 40px Inter'].map(f=>document.fonts.load(f)))")
    if er: print('FEHLER',er[:3]); sys.exit(1)
    if m=='still':
        from PIL import Image
        ts=[float(a) for a in sys.argv[3:-1]]; k=6; c=Image.new('RGB',(k*333,-(-len(ts)//k)*592))
        for i,t in enumerate(ts): c.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'jpg({int(t*30)/30})')))).resize((333,592)),((i%k)*333,i//k*592))
        c.save(sys.argv[-1])
    else:
        for i in range(int(sys.argv[3]),N,int(sys.argv[4])): open(f'{B}fr/{i:05d}.jpg','wb').write(base64.b64decode(g.evaluate(f'jpg({i/30})')))
    print('frames',N,'err',er[:3]); b.close()
