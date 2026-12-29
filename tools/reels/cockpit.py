# Daten fuer das Cockpit im Artefakt "Trading Social Manager" bauen.
# python3 cockpit.py <buffer_posts.json> <zielordner> ["Meldung in einem Satz"]
#   buffer_posts.json = gespeichertes Ergebnis von list_posts (includeMetrics true, first 60, sort dueAt desc)
#   Ergebnis: zielordner/autopilot_status.json, autopilot_zahlen.json, autopilot_lernen.json, autopilot_trends.json, reels_<id>.json
#   Dateiname vor dem ersten _ = Sammlung, danach Dokument-Id. Mit db_write_files (op set) hochladen.
import sys,os,json,subprocess,base64,datetime as dt
from zoneinfo import ZoneInfo
R=os.path.dirname(os.path.abspath(__file__))+'/'; W=os.path.abspath(R+'../..')+'/'; B=ZoneInfo('Europe/Berlin'); src,ziel=sys.argv[1:3]; meld=sys.argv[3] if len(sys.argv)>3 else ''
os.makedirs(ziel,exist_ok=True); [os.remove(ziel+'/'+f) for f in os.listdir(ziel) if f.endswith('.json')]
d=json.load(open(src)); d=d[0] if isinstance(d,list) else d; P={e['node']['id']:e['node'] for e in d['edges']}
S=json.load(open(W+'state.json')); r=S['reels']; now=dt.datetime.now(B); plan=[]; zahl=[]
def folge(v): return R+'folgen/'+({'krimi':'k%02d','wg':'w%02d'}.get(v['serie'],'%d')%v['nr'])+'/'
for v in r['verlauf']:
    i=f"{v['serie']}-{v['nr']}"; f=folge(v); z=[]; text=''; sek=None; n=P.get(v.get('buffer_id'))
    if os.path.exists(f+'skript.py'): g={}; exec(open(f+'skript.py').read(),g); z=[[l[1],l[4] or l[3]] for l in g['E']['lines']]
    if n: text=n['text']; sek=round(((n['assets'] or [{}])[0].get('video') or {}).get('durationMs',0)/1000)
    st=v['status']; link=None
    if n: st={'sent':'gepostet','scheduled':'geplant','sending':'geplant','error':'fehler','draft':'entwurf'}.get(n['status'],st)
    vid=W+'reels/'+v['video']; e=dict(id=i,zg=v.get('zg'),serie=v['serie'],nr=v['nr'],titel=v['titel'],tag=v['datum'],zeit=v['zeit'],status=st,hook=z[0][1] if z else '',hook_typ=v.get('hook_typ',''),sek=sek or 0,video=f"https://raw.githubusercontent.com/mudassar97/instagram/main/reels/{v['video']}"); plan.append(e)
    m={q['type']:q['value'] for q in (n or {}).get('metrics') or []}
    if m: zahl.append(dict(id=i,serie=v['serie'],nr=v['nr'],titel=v['titel'],tag=v['datum'],zeit=v['zeit'],hook_typ=v.get('hook_typ',''),sek=sek or 0,v=m.get('views'),r=m.get('reach'),w=m.get('averageTimeWatched'),lk=m.get('reactions'),sh=m.get('shares'),sv=m.get('saves'),c=m.get('comments'),f=m.get('follows')))
    if (now.date()-dt.date.fromisoformat(v['datum'])).days<=14 and os.path.exists(vid):
        j=ziel+'/t.jpg'; subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','1.6','-i',vid,'-frames:v','1','-vf','scale=234:-1','-q:v','7',j],check=True)
        json.dump(dict(id=i,bild='data:image/jpeg;base64,'+base64.b64encode(open(j,'rb').read()).decode(),zeilen=[dict(wer=a,text=b) for a,b in z],text=text),open(f'{ziel}/reels_{i}.json','w'),ensure_ascii=False); os.remove(j)
have={(e['tag'],e['zeit']) for e in plan}; TG=['Mo','Di','Mi','Do','Fr','Sa','So']; fehl=[dict(tag=str(now.date()+dt.timedelta(k)),zeit=q['zeit'],serie=q['serie']) for k in range(4) for q in r['plaetze'] if TG[(now.date()+dt.timedelta(k)).weekday()] in q.get('tage',TG) and (str(now.date()+dt.timedelta(k)),q['zeit']) not in have and not (k==0 and q['zeit']<now.strftime('%H:%M'))]
kar=[{q['type']:q['value'] for q in n.get('metrics') or []}.get('reach',0) for n in P.values() if n['status']=='sent' and n['via']=='buffer' and n['assets'] and n['assets'][0]['type']=='image']; kar=[k for k in kar if k]
W_=lambda n,o:json.dump(o,open(f'{ziel}/{n}.json','w'),ensure_ascii=False)
W_('autopilot_status',dict(stand=now.isoformat(timespec='minutes'),meldung=meld,tiktok=bool(S.get('tiktok_kanal_id')),plaetze=r['plaetze'],naechste_lektion=r['naechste_lektion'],naechster_fall=r['naechster_fall'],naechste_wg=r.get('naechste_wg'),plan=plan[-40:],fehlend=fehl))
W_('autopilot_zahlen',dict(stand=now.isoformat(timespec='minutes'),reels=zahl[-120:],karussell_reichweite=round(sum(kar)/len(kar)) if kar else 0,karussell_anzahl=len(kar)))
W_('autopilot_lernen',r['lernen'])
if os.path.exists(R+'trends.json'): W_('autopilot_trends',json.load(open(R+'trends.json')))
print('DOKUMENTE',sorted(os.listdir(ziel))); print('FEHLT',fehl)
