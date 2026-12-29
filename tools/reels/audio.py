# python3 audio.py <folge>  -> Sprache, Geraeusche, Musik und Zeitplan (build/<folge>/mix.wav, timing.json)
import os,sys,json,re,zlib,itertools,difflib,numpy as np,soundfile as sf; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kern as V; from kern import SR,WERK,lev
n=sys.argv[1]; E=V.folge(n); B=f'{WERK}build/{n}/'; os.makedirs(B,exist_ok=True); rng=np.random.default_rng(zlib.crc32(str(n).encode()) if not str(n).isdigit() else int(n)); LS=E['lines']
def _bg():
    g=np.zeros(4*SR,np.float32); b=60/104
    for i in range(13): x=np.arange(int(.8*SR))/SR; k=int(i*b/2*SR); a=(.05*np.exp(-x*3.6)*np.sin(2*np.pi*[440,523,659][i%3]*x)).astype(np.float32); g[k:k+len(a)]+=a[:len(g)-k]
    return g
BGM=_bg()
def voice(who,k,t):
    f=f'{B}{who}_{k}.wav'; mk=f+'.txt'
    if os.path.exists(f) and os.path.exists(mk) and open(mk).read()==t: return lev(sf.read(f,dtype='float32')[0])
    best=None
    for i in range(10 if who=='p' else 6):
        a=V.pip(t,[1.0,.96,.92][i%3]) if who=='p' else V.rolle(who,t,[1.0,.96,.92][i%3]) if who in V.ROLLEN else V.erzaehler(t,[1.22,1.2,1.17][i%3]); q=[]
        for g in (0,.55):
            b=np.zeros(len(a)+13000,np.float32); b[6000:6000+len(a)]=lev(a); h=V.hoere(b+np.resize(BGM,len(b))*g); q.append(V.gleich(t,h))
        s=sum(q)
        if who=='p': f0,sp=V.ton(a); s+=min(sp,10)*.004-.5*max(0,abs(np.log2(max(f0,60)/230))-.33)
        if best is None or s>best[0]: best=(s,a,h,sum(q)/2)
        if sum(q)>1.96 and (who!='p' or i>=4): break
    print('SATZ',who,k,round(best[3],2),'OK' if best[3]>.9 else 'PRUEFEN, gehoert: '+best[2],flush=True); sf.write(f,best[1],SR); open(mk,'w').write(t); return lev(best[1])
def words(a,say,show):
    ws=say.split(); sh=(show or say).split()
    e=np.array([np.sqrt((a[i:i+441]**2).mean()) for i in range(0,len(a)-441,441)]); q=e<.012; gaps=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if i>8 and j<len(q)-3 and j-i>=5: gaps.append((j-i,i*.01,j*.01))
            i=j
        else: i+=1
    end=(np.where(~q)[0][-1]+2)*.01
    for pat in (r'[.!?:,]$',r'[.!?:]$'):
        seg=[[]]
        for m,w in enumerate(ws):
            seg[-1].append(m)
            if re.search(pat,w) and m<len(ws)-1: seg.append([])
        if len(seg)-1<=len(gaps): break
    g=[]
    if 1<len(seg)<=len(gaps)+1:
        ch=[sum(len(ws[k])+1.5 for k in s) for s in seg]; bc=None
        for c in itertools.combinations(sorted(sorted(gaps,reverse=True)[:12],key=lambda y:y[1]),len(seg)-1):
            bb=[0]+[y for z in c for y in z[1:]]+[end]; rt=[np.log(max(.02,bb[2*i+1]-bb[2*i])/ch[i]) for i in range(len(seg))]; sc=np.var(rt)*len(seg)-sum(min(z[0],35) for z in c)*.012
            if bc is None or sc<bc[0]: bc=(sc,c)
        g=list(bc[1])
    if not g: seg=[list(range(len(ws)))]
    b=[0]+[y for z in g for y in z[1:]]+[end]; out=[]
    for s,m in enumerate(seg):
        t0,t1=b[2*s],b[2*s+1]; L=[len(ws[k])+1.5 for k in m]; c=t0
        for k,l in zip(m,L): d=(t1-t0)*l/sum(L); out.append((ws[k],c,c+d)); c+=d
    # gezeigte Woerter: gleich viele -> 1:1, sonst (Datum, Zahl) anteilig ueber passende Gruppen
    if len(sh)==len(ws): return out,[(w,o[1],o[2]) for w,o in zip(sh,out)]
    sm=difflib.SequenceMatcher(None,ws,sh,autojunk=False); res=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if j2==j1: continue
        t0=out[i1][1] if i1<len(out) else out[-1][2]; t1=out[i2-1][2] if i2>i1 else t0+.1; L=[len(w)+1.5 for w in sh[j1:j2]]; c=t0
        for w,l in zip(sh[j1:j2],L): d=(t1-t0)*l/sum(L); res.append((w,c,c+d)); c+=d
    return out,res
t=.05;T=[];P=[];SP={}
for sc,who,k,say,show,pause in LS:
    a=voice(who,k,say)*(1 if who=='n' else 1.12); sw,vw=words(a,say,show); SP[k]=[(w,x+t) for w,x,_ in sw]
    T.append(dict(scene=sc,who=who,k=k,text=show or say,t0=round(t,3),t1=round(t+len(a)/SR-.05,3),words=[dict(w=w,t0=round(x+t,3),t1=round(y+t,3)) for w,x,y in vw])); P.append((t,a)); t+=len(a)/SR+pause
LN={l['k']:l for l in T}
def at(s):
    m=re.match(r'^(.*?)([+-]\.?\d[\d.]*)?$',s); b,o=m.group(1),float(m.group(2) or 0)
    if b.endswith('$'): return LN[b[:-1]]['t1']+o
    if ':' in b:
        k,w=b.split(':',1); z=[x for v,x in SP[k] if v.startswith(w)] or [x for v,x in SP[k] if w in v]
        if not z: raise SystemExit(f'ANKER FEHLT: {s} (Woerter in {k}: '+' '.join(v for v,_ in SP[k])+')')
        return z[0]+o
    if b not in LN: raise SystemExit(f'ANKER FEHLT: {s}')
    return LN[b]['t0']+o
N=int(t*SR); v=np.zeros(N,np.float32)
for q,a in P: i=int(q*SR); v[i:i+len(a)]+=a[:N-i]
env=[float(np.sqrt((v[int(f/30*SR):int((f+1)/30*SR)]**2).mean()+1e-12)) for f in range(int(t*30))]
X=lambda d:np.arange(int(d*SR))/SR
def noise(d): return rng.standard_normal(int(d*SR))
def lp(a,c): A=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(A/(1+(f/c)**4),len(a))
S={}
S['click']=lambda *_:(lambda x:.5*np.sin(2*np.pi*1900*x)*np.exp(-x*160)+.45*np.sin(2*np.pi*240*x)*np.exp(-x*60))(X(.09))
S['pop']=lambda *_:(lambda x:.3*np.sin(2*np.pi*(520*x+900*x*x))*np.exp(-x*34))(X(.12))
S['yawnpop']=lambda *_:(lambda x:.12*np.sin(2*np.pi*(300*x-90*x*x))*np.sin(np.pi*x/.7))(X(.7))
S['ding']=lambda *_:(lambda x:.13*(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1977*x))*np.exp(-x*9))(X(.5))
S['ding2']=lambda *_:(lambda x:.13*(np.sin(2*np.pi*1568*x)+.5*np.sin(2*np.pi*2352*x))*np.exp(-x*9))(X(.5))
S['tick2']=lambda *_:(lambda x:.3*np.sin(2*np.pi*2600*x)*np.exp(-x*210)+.2*np.sin(2*np.pi*900*x)*np.exp(-x*120))(X(.06))
S['boom']=lambda *_:(lambda x:.75*np.sin(2*np.pi*(46*x+30*(1-np.exp(-x*18))/18*6))*np.exp(-x*6.5))(X(.7))
S['whoosh']=lambda *_:(lambda x,z:.55*(lp(z,900)*np.sin(np.pi*x/.42)**2+.35*(lp(z,3500)-lp(z,900))*np.sin(np.pi*x/.42)**2*x/.42))(X(.42),noise(.42))
S['chime']=lambda *_:sum(np.pad(.10*np.sin(2*np.pi*f*X(.7))*np.exp(-X(.7)*6),(int(i*.07*SR),int((3-i)*.07*SR)))[:int(.88*SR)] for i,f in enumerate((523,659,784,1046)))
S['coin']=lambda *_:sum(np.pad(.09*(np.sin(2*np.pi*2093*X(.3))+.7*np.sin(2*np.pi*3136*X(.3)))*np.exp(-X(.3)*16),(int(i*.07*SR),int((5-i)*.07*SR)))[:int(.6*SR)] for i in range(5))
S['tipp']=lambda *_:sum(np.pad((.30*np.sin(2*np.pi*(1500+rng.integers(0,700))*X(.03))*np.exp(-X(.03)*230)+.22*noise(.03)*np.exp(-X(.03)*170)),(int(i*(.075+.02*(i%3))*SR),int((9-i)*.1*SR)+9000))[:int(.95*SR)] for i in range(9))
S['stempel']=lambda *_:(lambda x:.9*np.sin(2*np.pi*(70*x+16*(1-np.exp(-x*40))/4))*np.exp(-x*15))(X(.4))+np.pad(.5*lp(noise(.06),2600)*np.exp(-X(.06)*60),(0,int(.34*SR)))[:int(.4*SR)]
S['alarm']=lambda *_:(lambda x:.10*np.sign(np.sin(2*np.pi*(740+190*(np.sin(2*np.pi*4*x)>0))*x))*np.minimum(1,x/.01)*np.minimum(1,(.75-x)/.05))(X(.75))
S['kasse']=lambda *_:(lambda x:.12*(np.sin(2*np.pi*2637*x)+.6*np.sin(2*np.pi*3520*x))*np.exp(-x*7))(X(.6))+np.pad(.25*lp(noise(.05),5000)*np.exp(-X(.05)*70),(0,int(.55*SR)))[:int(.6*SR)]
def fall(d): x=X(d); f=620*np.exp(-x/d*1.7); ph=2*np.pi*np.cumsum(f)/SR; return .10*(np.sin(ph)+.3*np.sin(2*ph))*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.08)
sfx=np.zeros(N+SR*3,np.float32)
for it in E['sfx']:
    q=at(it[0]); a=fall(it[2]) if it[1]=='fall' else S[it[1]]()*(it[2] if len(it)>2 else 1); i=max(0,int(q*SR)); sfx[i:i+len(a)]+=a.astype(np.float32)
sfx=sfx[:N]; m=np.zeros(N+3*SR,np.float32); beat=60/104; turn=at(E['turn'])-.1
MI=[[220,261.63,329.63],[174.61,220,261.63],[146.83,174.61,220],[164.81,207.65,246.94]]; DU=[[261.63,329.63,392],[196,246.94,293.66],[220,261.63,329.63],[174.61,220,261.63]]
def pl(f,d,a): x=X(d); return a*np.exp(-x*3.6)*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)*np.exp(-x*4)+.12*np.sin(6*np.pi*f*x)*np.exp(-x*7))*np.minimum(1,x/.005)
def add(q,a): i=int(q*SR); m[i:i+len(a)]+=a.astype(np.float32)[:len(m)-i]
KR=E.get('musik')=='krimi'
if KR: beat=60/92; MI=[[146.83,174.61,220],[138.59,174.61,207.65],[130.81,155.56,196],[138.59,164.81,220]]; DU=[[146.83,185,220],[196,246.94,293.66],[220,277.18,329.63],[146.83,185,220]]
WG=E.get('musik')=='wg'   # hell und huepfend
if WG: beat=60/112; MI=DU=[[261.63,329.63,392],[220,261.63,329.63],[174.61,220,261.63],[196,246.94,293.66]]
b=0; Q=[(at(x),at(y)) for x,y in E['quiet']]
while b*beat/2<t:
    q=b*beat/2; br=q>=turn; c=(DU if br else MI)[(b//8)%4]
    if not any(u<=q<w for u,w in Q):
        add(q,pl(c[[0,2,1,2][b%4]]*2,.8,.05 if br else .04))
        if b%2==0: x=X(.28); add(q,.13*np.sin(2*np.pi*(52*x+5*(1-np.exp(-x*30))/3))*np.exp(-x*13))
        if b%4==0: add(q,pl(c[0]/2,1.2,.10))
        if WG:
            if b%2==1: add(q,pl(c[(b//2)%3],.35,.06)); add(q,pl(c[(b//2+1)%3],.35,.05))
            if b%16 in (6,14): add(q+beat/4,pl(c[2]*2,.3,.035))
        if KR and not br:
            if b%8 in (0,3): x=X(1.6); add(q,.075*np.sin(2*np.pi*c[0]/2*x+.6*np.sin(2*np.pi*c[0]/4*x))*np.minimum(1,x/.02)*np.exp(-x*2.0))
            x=X(.03); add(q,(.05 if b%2 else .032)*np.sin(2*np.pi*(2400 if b%2 else 1900)*x)*np.exp(-x*190))
        if b%2==1: h=noise(.05); add(q,(h-lp(h,6000))*np.exp(-X(.05)*90)*.035)
    b+=1
m=m[:N]
for u,w in Q: m[int(u*SR):int(w*SR)]*=.12
e=np.convolve(np.repeat(np.array(env),SR//30)[:N],np.ones(4410)/4410,'same'); e=np.pad(e,(0,N-len(e))); duck=1-.6*np.clip(e/.06,0,1)
sf.write(B+'mix.wav',np.clip(v+sfx*.55+m*.5*duck,-1,1),SR)
for q_,s_ in [(k,v) for k,v in E['cues'].items()]: at(s_)
json.dump(dict(nr=n,total=t,lines=T,env=env,cue={k:round(at(s),3) for k,s in E['cues'].items()}),open(B+'timing.json','w'),ensure_ascii=False); print('DAUER',n,round(t,1),'s', '' if 30<=t<=50 else 'ZIEL 32 BIS 48 SEKUNDEN'); [print('ZEIT',l['scene'],l['k'],l['t0'],l['t1'],l['text']) for l in T]
