# python3 film.py <folge> still <t1> <t2> ... <ziel.png>   Kontrollbilder (6 pro Reihe)
# python3 film.py <folge> check <ziel-ohne-endung>         24 Bilder zu allen Saetzen auf 2 Boegen + Textpruefung
# python3 film.py <folge> all <start> <schritt>            alle Bilder (macht render.sh)
import sys,json,base64,os,io; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
import shutil; R=os.path.dirname(os.path.abspath(__file__))+'/'; WERK=os.environ.get('REELWERK','/home/claude/reelwerk').rstrip('/')+'/'
CH=next((shutil.which(c) for c in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if shutil.which(c)),None)
n,m=sys.argv[1:3]; B=f'{WERK}build/{n}/'; tm=json.load(open(B+'timing.json')); os.makedirs(B+'fr',exist_ok=True); FO=f'{R}folgen/{n}/'
if m!='all' or sys.argv[3]=='0':
    d=open(FO+'daten.json').read() if os.path.exists(FO+'daten.json') else '{}'; F=f'file://{R}../fonts/'; u=lambda f:f'file://{R}{f}'
    ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url({F}{a.lower()}-latin-{w}-normal.woff2)}}" for a,w in (('Sora',700),('Sora',800),('Inter',500),('Inter',700),('Inter',800)))
    open(B+'data.js','w').write('const T='+json.dumps(tm,ensure_ascii=False)+';const DATA='+d+';')
    open(B+'seite.html','w').write(f'<!doctype html><meta charset="utf-8"><style>{ff}body{{margin:0;background:#000}}#ch{{position:absolute;left:0;top:0;width:1000px;height:600px}}#cv{{position:absolute;left:0;top:700px}}</style><div id="ch"></div><canvas id="cv" width="1080" height="1920"></canvas>'+''.join(f'<script src="{s}"></script>' for s in (u('vendor/lightweight-charts.standalone.production.js'),u('pip.js'),'data.js',u(f'folgen/{n}/gruppen.js'),u('lib.js'),u('krimi.js'),u('wg.js'),u(f'folgen/{n}/szenen.js'),u('main.js'))))
N=int(tm['total']*30)
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':CH} if CH else {}),args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1100,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    g.goto(f'file://{B}seite.html'); g.wait_for_timeout(900); g.evaluate("Promise.all(['800 40px Sora','700 40px Sora','800 40px Inter','700 40px Inter','500 40px Inter'].map(f=>document.fonts.load(f)))")
    if er: print('FEHLER',er[:3]); sys.exit(1)
    bild=lambda t:base64.b64decode(g.evaluate(f'jpg({int(t*30)/30})'))
    def bogen(ts,ziel,k):
        from PIL import Image,ImageDraw
        w=333 if k==6 else 480; h=int(w*16/9); c=Image.new('RGB',(k*w,-(-len(ts)//k)*h))
        for i,t in enumerate(ts): c.paste(Image.open(io.BytesIO(bild(t))).resize((w,h)),((i%k)*w,i//k*h)); ImageDraw.Draw(c).text(((i%k)*w+8,i//k*h+8),f'{t:.1f}s',fill='white')
        c.save(ziel); print('BOGEN',ziel)
    if m=='still': bogen([float(a) for a in sys.argv[3:-1]],sys.argv[-1],6)
    elif m=='check':
        ts=[0]
        for l in tm['lines']: ts+=[l['t0']+.6*(l['t1']-l['t0'])]+([l['t1']-.05] if l['t1']-l['t0']>3 else [])
        ts=sorted(set(round(min(t,tm['total']-.05),2) for t in ts+[tm['total']-.05])); ts=[ts[round(i*(len(ts)-1)/23)] for i in range(24)] if len(ts)>24 else ts
        bogen(ts[:12],sys.argv[3]+'_1.png',6); bogen(ts[12:],sys.argv[3]+'_2.png',6); W={}
        for i in range(0,N,6):
            for f in g.evaluate(f'pruefe({i/30})'): W.setdefault(f,[]).append(round(i/30,1))
        for f,z in W.items(): print('TEXT',f,'bei',z[0],'bis',z[-1],'s') if len(z)>1 else None
        print('TEXTPRUEFUNG',sum(len(z)>1 for z in W.values()),'Hinweise')
    else:
        for i in range(int(sys.argv[3]),N,int(sys.argv[4])): open(f'{B}fr/{i:05d}.jpg','wb').write(bild(i/30))
    print('BILDER',N,'FEHLER',er[:3]); b.close()
