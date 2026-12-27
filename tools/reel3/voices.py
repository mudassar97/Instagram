# Mischt neue Stimmen aus den 10 Stilvektoren des Modells und testet sie mit den echten Pip-Saetzen
import os,sys,json,re,difflib,subprocess,struct,numpy as np,soundfile as sf,sherpa_onnx as so
os.chdir('/home/claude/tts'); D='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; OUT='/home/claude/reel3/'
b=open(D+'voice.bin','rb').read(); hd=b[:48]; f=np.frombuffer(b[48:],np.float32); A=f[:10*50*256].reshape(10,50,256); P=f[10*50*256:].reshape(10,8,16)
mean=lambda X:X.mean(0)
def mix(w): 
    return sum(A[s]*k for s,k in w.items()),sum(P[s]*k for s,k in w.items())
MIX={0:{4:1.0},1:{4:.55,8:.45},2:{4:.6,2:.4},3:{4:.6,6:.4},4:{4:.5,7:.5},5:{4:.5,9:.5},6:{2:.5,8:.5},7:{4:.4,2:.3,8:.3},8:{3:.5,8:.5},9:{4:.7,5:.3}}
a=np.stack([mix(MIX[i])[0] for i in range(10)]).astype(np.float32); p=np.stack([mix(MIX[i])[1] for i in range(10)]).astype(np.float32)
open('/home/claude/reel3/voice_mix.bin','wb').write(hd+a.tobytes()+p.tobytes())
m=so.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',OUT+'voice_mix.bin')
T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
def say(t,sid,sp,st=16):
    g=so.GenerationConfig(); g.sid=sid; g.speed=sp; g.num_steps=st; g.extra={'lang':'de'}; r=T.generate(t,g); return np.array(r.samples,np.float32),r.sample_rate
src=open('/home/claude/reel2/pipvoices.py').read(); pre=src[src.index("W='/home"):src.index("TX=[")]; exec(pre)
norm=lambda s:re.sub('[^a-zäöüß]','',s.lower())
TX={'welcher':'Welcher Klick?','ups':'Ups.','alle':'Alle verdienen Geld. Nur ich nicht!','rein':'Jetzt muss ich rein!','urlaub':'Das war mein Urlaub.','wenn':'Und wenn er nicht zurückkommt?'}
def best(t,sid,both,pit,sp,n=4):
    B=None
    for _ in range(n):
        x,sr=say(t,sid,sp); x=shape(trim(x),sr,both,pit); h=asr(x,sr); q=difflib.SequenceMatcher(None,norm(t),norm(h)).ratio()
        try: mm,span=f0(x,sr)
        except Exception: mm,span=0,0
        s=q*10+min(span,12)*.12
        if B is None or s>B[0]: B=(s,x,h,round(q,2),round(float(mm)),round(float(span),1))
    return B,sr
if __name__=='__main__':
    for sid,both,pit,sp in [(0,1,0,1.08),(1,1.2,0,1.08),(2,.8,0,1.08),(3,1,0,1.08),(4,1.2,0,1.08),(5,1.2,0,1.08),(6,1.0,0,1.08),(7,.8,0,1.08),(8,1,0,1.08),(9,1.2,0,1.08)]:
        R=[]
        for k,t in TX.items():
            B,sr=best(t,sid,both,pit,sp,3); sf.write(f'{OUT}m{sid}_{k}.wav',B[1],sr); R.append((B[2],B[3],B[4],B[5]))
        print('OUT',sid,MIX[sid],'F0',np.median([r[2] for r in R]),'Match',round(np.mean([r[1] for r in R]),2),'Spanne',round(np.mean([r[3] for r in R]),1),[r[0] for r in R],flush=True)
