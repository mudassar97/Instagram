# Pips feste Stimme (Auswahl vom 28.12.2026, Stimme 3 = c04): Sprecher mischen, kleinerer Mundraum (Resampling), Tonhoehe und Betonung natuerlich anheben (Praat PSOLA)
import os,sys,json,re,difflib,subprocess,numpy as np,soundfile as sf,sherpa_onnx as so,parselmouth
from parselmouth.praat import call
O='/home/claude/reel3/pipv/'; os.makedirs(O,exist_ok=True); os.chdir('/home/claude/tts'); D='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; SR=44100
b=open(D+'voice.bin','rb').read(); f=np.frombuffer(b[48:],np.float32); A=f[:128000].reshape(10,50,256); P=f[128000:].reshape(10,8,16)
# name: (Mischung, r = kleinerer Mundraum, Zielton Hz, Betonung, Tempo)
C={'c04':({1:1},1.12,250,1.1,1.05)}; FAC=1.02  # feste Anhebung, damit jeder Satz dieselbe Figur bleibt
K=list(C)
for g in range(0,len(K),10):
    k=K[g:g+10]; a=np.zeros((10,50,256),np.float32); p=np.zeros((10,8,16),np.float32)
    for i,n in enumerate(k): a[i]=sum(A[s]*w for s,w in C[n][0].items()); p[i]=sum(P[s]*w for s,w in C[n][0].items())
    open(f'{O}v{g//10}.bin','wb').write(b[:48]+a.tobytes()+p.tobytes())
_e={}
def eng(g):
    if g not in _e:
        _e.clear(); m=so.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',f'{O}v{g}.bin'); _e[g]=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
    return _e[g]
def raw(n,t,sp):
    i=K.index(n); q=so.GenerationConfig(); q.sid=i%10; q.speed=sp; q.num_steps=16; q.extra={'lang':'de'}; return np.array(eng(i//10).generate(t,q).samples,np.float32)
def trim(a): i=np.where(abs(a)>.006)[0]; return a[max(0,i[0]-300):min(len(a),i[-1]+3500)] if len(i) else a
def med(a): 
    p=parselmouth.Sound(a.astype(np.float64),SR).to_pitch_ac(.01,75,very_accurate=False,pitch_ceiling=650); v=p.selected_array['frequency']; v=v[v>0]; return (np.median(v),12*np.log2(np.percentile(v,92)/np.percentile(v,8))) if len(v)>4 else (0,0)
def up(a,r): 
    sf.write('/tmp/u.wav',a,SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/u.wav','-af',f'asetrate={int(SR*r)},aresample={SR}:resampler=soxr:precision=28','/tmp/u2.wav'],check=False)
    if not os.path.exists('/tmp/u2.wav'): raise SystemExit('ffmpeg')
    return sf.read('/tmp/u2.wav',dtype='float32')[0]
def gender(a,fac,rng,m): 
    if m<=0: return a
    s=parselmouth.Sound(a.astype(np.float64),SR); return call(s,'Change gender',90,650,1.0,m*fac,rng,1.0).values[0].astype(np.float32)
def fin(a):
    sf.write('/tmp/g.wav',a/(abs(a).max()+1e-9)*.8,SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/g.wav','-af','highpass=f=110,equalizer=f=3000:t=q:w=1.1:g=1.8,equalizer=f=7500:t=q:w=1.5:g=-1.5,acompressor=threshold=-20dB:ratio=2:attack=8:release=90','/tmp/g2.wav']); return trim(sf.read('/tmp/g2.wav',dtype='float32')[0])

def take(t,sp=1.0):
    w,r,hz,rg,s=C['c04']; a=up(trim(raw('c04',t,s*sp/r)),r); m,_=med(a); y=fin(gender(a,FAC,rg,m)); return y,med(y)[0],med(y)[1]
