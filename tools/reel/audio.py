import json,numpy as np,soundfile as sf,subprocess,sys
SR=44100; sid=5; S=json.load(open('script.json')); by={s['id']:s for s in S}
def load(f):
    a,sr=sf.read(f,dtype='float32'); assert sr==SR; return a/ (np.sqrt((a[abs(a)>.02]**2).mean())+1e-9)*.11
import os
sys.path.insert(0,'/home/claude/tts')
def tts_line(name,text,sp):
    f=f'v{sid}_{name}.wav'
    if not os.path.exists(f) or '--re' in sys.argv:
        cwd=os.getcwd(); os.chdir('/home/claude/tts'); import tts; a,sr=tts.say(text,sid,sp,16); os.chdir(cwd)
        i=np.where(abs(a)>.01)[0]; sf.write(f,a[max(0,i[0]-400):i[-1]+1500],sr)
    return load(f)
subprocess.run('ffmpeg -y -loglevel error -i /home/claude/myvoice/P1_Pip_jung.m4a -ac 1 -ar 44100 p1.wav',shell=True); P=load('p1.wav')
U=json.load(open('user_cuts.json')); cut=lambda k:P[int(U[k][0]*SR):int(U[k][1]*SR)]
# Ablauf: (Szene, wer, Text, Audio, Pause danach)
L=[('hook','n',by['hook']['say'],None,.35),('problem','n',by['problem']['say'],None,.4),
('wirk1','n','Das ist Gold am vierundzwanzigsten Februar zweitausendzweiundzwanzig. Der Kurs schießt nach oben. Pip hält es nicht mehr aus.','a',.1),
('wirk1','p','Jetzt muss ich rein!','rein',.45),
('wirk2','n',by['wirk2']['say'],None,.15),('wirk2','p','Tja, genau ganz oben gekauft.','oben',.45),
('loes1','n',by['loes1']['say'],None,.25),('loes2','n',by['loes2']['say'],None,1.3),('vorteil','n',by['vorteil']['say'],None,.4),('cta','n',by['cta']['say'],None,1.4)]
t=.15; T=[]; out=[]
for i,(sc,who,txt,k,pause) in enumerate(L):
    a=cut(k) if who=='p' else tts_line(sc+('b' if k=='a' else ''),txt,by[sc]['sp'])
    if who=='p': a=a*1.1
    T.append(dict(scene=sc,who=who,text=txt,t0=round(t,3),t1=round(t+len(a)/SR,3))); out.append((t,a)); t+=len(a)/SR+pause
N=int(t*SR); v=np.zeros(N,np.float32)
for t0,a in out: i=int(t0*SR); v[i:i+len(a)]+=a[:N-i]
env=[float(np.sqrt((v[int(f/30*SR):int((f+1)/30*SR)]**2).mean())) if int((f+1)/30*SR)<=N else 0 for f in range(int(t*30))]
# eigene leise Musik: gezupfte Akkorde, keine fremden Rechte
m=np.zeros(N,np.float32); beat=60/96; ch=[[220,261.63,329.63],[174.61,220,261.63],[261.63,329.63,392],[196,246.94,293.66]]
def note(f,d,amp):
    x=np.arange(int(d*SR))/SR; return amp*np.exp(-x*3.2)*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)*np.exp(-x*4))*np.minimum(1,x/.006)
b=0
while b*beat/2<t:
    c=ch[(b//8)%4]; tt=b*beat/2
    for f,am in ([(c[b%3]*2,.05)]+([(c[0]/2,.09)] if b%4==0 else [])):
        n=note(f,1.1,am).astype(np.float32); i=int(tt*SR); m[i:i+len(n)]+=n[:max(0,N-i)]
    b+=1
fade=np.ones(N); fade[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR)); sf.write('mix.wav',v+m*.38*fade,SR)
json.dump(dict(total=t,lines=T,env=env),open('timing.json','w'),ensure_ascii=False); print(round(t,1)); [print(x) for x in T]
