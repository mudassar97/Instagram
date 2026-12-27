import sherpa_onnx as so, soundfile as sf, numpy as np, time
D='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
_t=None
def eng():
    global _t
    if _t is None:
        m=so.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',D+'voice.bin')
        _t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
    return _t
def say(text,sid=0,speed=1.05,steps=12):
    g=so.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={'lang':'de'}
    a=eng().generate(text,g); return np.array(a.samples,dtype=np.float32),a.sample_rate
if __name__=='__main__':
    e=eng(); print('speakers',e.num_speakers,e.sample_rate)
    T='Du siehst, wie Gold steigt, und denkst: Jetzt muss ich rein! Genau das ist der teuerste Moment.'
    for s in range(e.num_speakers):
        t=time.time(); a,sr=say(T,s); sf.write(f's{s}.wav',a,sr)
        f=np.abs(np.fft.rfft(a))**2; fr=np.fft.rfftfreq(len(a),1/sr)
        # Grundfrequenz grob per Autokorrelation, Median und Streuung (Lebendigkeit)
        w=int(.04*sr);P=[]
        for i in range(0,len(a)-w,w//2):
            x=a[i:i+w]-a[i:i+w].mean()
            if (x**2).mean()<1e-4: continue
            r=np.correlate(x,x,'full')[w-1:]; lo,hi=int(sr/400),int(sr/70); k=lo+r[lo:hi].argmax()
            if r[k]>.5*r[0]: P.append(sr/k)
        P=np.array(P); st=12*np.log2(P/np.median(P)); st=st[abs(st)<9]
        print(s,round(len(a)/sr,2),'s F0',round(np.median(P)),'Hz Spanne',round(np.percentile(st,95)-np.percentile(st,5),1),'HT','Sprachband',round(f[(fr>300)&(fr<4000)].sum()/f.sum(),2),round(time.time()-t,1))
