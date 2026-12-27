"""Baut einen Lektions-Post (Karussell) für @pipnpips aus Gold Desk.

Aufruf:  python3 tools/build_post.py <lektion> <datum YYYY-MM-DD>
Ergebnis: posts/<datum>-lektion-NN/ mit folie1.png ... folieN.png und post.json
(caption, alt-Texte, Thema, Bild-Links). Braucht Playwright und Google Chrome.
"""
import base64, json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, 'tools')
REPO_RAW = 'https://raw.githubusercontent.com/mudassar97/instagram/main/'
TAGS = '#tradinglernen #tradingfüranfänger #börsenwissen #tradingview #chartführerschein'  # Instagram erlaubt seit Dez. 2025 max. 5 Hashtags


def chrome_path():
    for p in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'):
        if os.path.exists(p):
            return p
    return None


def fonts_css():
    css = ''
    for f in sorted(os.listdir(os.path.join(TOOLS, 'fonts'))):
        fam = 'Sora' if f.startswith('sora') else 'Inter'
        w = f.split('-')[2]
        css += f"@font-face{{font-family:{fam};font-weight:{w};src:url(file://{TOOLS}/fonts/{f})}}"
    return css


def main():
    nr = int(sys.argv[1]); day = sys.argv[2]
    folder = f'posts/{day}-lektion-{nr:02d}'
    out = os.path.join(ROOT, folder); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        kw = {'executable_path': chrome_path()} if chrome_path() else {}
        b = p.chromium.launch(**kw)
        pg = b.new_page(viewport={'width': 390, 'height': 844})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + os.path.join(TOOLS, 'goldesk.html')); pg.wait_for_timeout(800)
        pg.add_style_tag(content=fonts_css())
        pg.evaluate("Promise.all(['Sora','Inter'].flatMap(f=>[500,600,700,800].map(w=>document.fonts.load(w+' 40px '+f))))")
        nl = pg.evaluate('__NL')
        if nr < 1 or nr > nl:
            raise SystemExit(f'Lektion {nr} gibt es nicht (1 bis {nl}).')
        pg.evaluate(f'quickBuild(__C[{nr - 1}])'); pg.wait_for_timeout(1200)
        # Treppen-Diagramm passt nicht zu Listen ohne Reihenfolge: auf Punkte-Liste umstellen
        pg.evaluate("__S.slides.forEach(s=>{if(s.dia==='stufen')s.dia='punkte'})")
        # Zins-Diagramm passt nicht zum Thema sicherer Hafen: eigenes Diagramm verwenden
        pg.evaluate("(()=>{const c=__T.find(x=>x.id===__C[%d]);if(/sicherer Hafen/i.test(c.n))__S.slides.forEach(s=>{if(s.dia==='zinsen')s.dia='hafen'})})()" % (nr - 1))
        # Korrelations-Diagramm mit Markt A/B ist beim Thema Silber unklar: Silber und Gold beschriften
        pg.evaluate("(()=>{const c=__T.find(x=>x.id===__C[%d]);if(/Silber/i.test(c.n))__S.slides.forEach(s=>{if(s.dia==='korrelation')s.dia='silbergold'})})()" % (nr - 1))
        info = pg.evaluate("""(()=>{const id=__C[%d];const c=__T.find(x=>x.id===id);const nx=__C[%d]?__T.find(x=>x.id===__C[%d]).n:'';
            return {topic:c.n,def:c.d,points:c.p,fehler:c.f,next:nx,slides:__S.slides.map(s=>({h:s.h,t:s.t,dia:s.dia,l:s.l}))}})()""" % (nr - 1, nr, nr))
        n = len(info['slides'])
        for i in range(n):
            d = pg.evaluate(f"render(__S.slides[{i}],{i},__S.slides.length,{{id:'post',w:1080,h:1350}}).toDataURL('image/png')")
            open(os.path.join(out, f'folie{i + 1}.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
    if errs:
        print('Seitenfehler:', errs)

    t = info['topic']; pts = [x for x in info['points'] if x][:3]
    first = f'{t} 📈 Lektion {nr} im Chart-Führerschein' if t.endswith('?') else f'{t} einfach erklärt 📈 Lektion {nr} im Chart-Führerschein'
    lines = [first, '', info['def'], '']  # Suchbegriff zuerst, Lektionsnummer danach
    lines += [f'› {x}' for x in pts] + ['']
    prev = f'Lektion {nr - 1} verpasst? Sie ist direkt davor in meinem Profil. ' if nr > 1 else ''
    nxt = f' für Lektion {nr + 1}: {info["next"]}' if info['next'] else ''
    end = lambda x: x if x.endswith(('?', '!', '.')) else x + '.'
    lines += [end(f'{prev}Speicher dir den Post und folg @pipnpips{nxt}'), '',
              'Welche Frage hast du zu dieser Lektion? Schreib sie in die Kommentare.', '',
              '18+ | Keine Anlageberatung. Trading birgt hohe Verlustrisiken.', '', TAGS]
    caption = '\n'.join(lines)

    alts = []
    for i, s in enumerate(info['slides']):
        if i == 0:
            alts.append(end(f'Lektion {nr} von {nl}: {t}') + ' Chart-Führerschein von PipNPips')
        elif s['l'] == 'cta':
            alts.append(end(s['h']) + ' Folg @pipnpips.')
        elif s['h'] == 'Der häufigste Fehler' and info.get('fehler'):
            alts.append(f'Der häufigste Fehler: {info["fehler"]}')
        elif s['dia'] == 'punkte' or not s['t']:
            alts.append(f'{s["h"]}: ' + ', '.join(pts))
        else:
            alts.append(f'{s["h"]} {s["t"]}')
    post = {'lektion': nr, 'datum': day, 'thema': t, 'caption': caption,
            'bilder': [{'url': f'{REPO_RAW}{folder}/folie{i + 1}.png', 'alt': alts[i][:400]} for i in range(n)]}
    json.dump(post, open(os.path.join(out, 'post.json'), 'w'), ensure_ascii=False, indent=2)
    print(json.dumps(post, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
