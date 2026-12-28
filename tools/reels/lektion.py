# python3 lektion.py <nr>   zeigt Inhalt der Lektion, der vorherigen und der naechsten aus dem Kursplan
import sys,os,json,shutil,signal; signal.signal(signal.SIGPIPE,signal.SIG_DFL); from playwright.sync_api import sync_playwright
n=int(sys.argv[1]); CH=next((shutil.which(c) for c in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if shutil.which(c)),None)
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':CH} if CH else {})); g=b.new_page(); g.goto('file://'+os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../goldesk.html')); g.wait_for_timeout(1500)
    for i in (n-1,n,n+1):
        c=g.evaluate("(i)=>{const c=__T.find(x=>x.id===__C[i]);return c?{thema:c.n,erklaerung:c.d,punkte:c.p,haeufigster_fehler:c.f}:null}",i-1); print('LEKTION',i,json.dumps(c,ensure_ascii=False,indent=1))
    b.close()
