# Gemeinsames: Pfade, Stimmen (Erzaehler, Pip), Spracherkennung
import os,sys,re,subprocess,shutil,difflib,numpy as np,soundfile as sf,sherpa_onnx as so,parselmouth
from parselmouth.praat import call
from num2words import num2words
R=os.path.dirname(os.path.abspath(__file__))+'/'; WERK=os.environ.get('REELWERK','/home/claude/reelwerk').rstrip('/')+'/'; MOD=WERK+'modelle/'; SR=44100
D=MOD+'sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; A_=MOD+'sherpa-onnx-whisper-small/'; TMP=WERK+f'tmp{os.getpid()}_'
CHROME=next((shutil.which(c) for c in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if shutil.which(c)),None)
_c={}
def _tts(voice):
    if voice not in _c:
        m=so.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',voice); _c[voice]=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
    return _c[voice]
def _say(t,sid,sp): q=so.GenerationConfig(); q.sid=sid; q.speed=sp; q.num_steps=16; q.extra={'lang':'de'}; return np.array(_tts(D+'voice.bin').generate(t,q).samples,np.float32)
def trim(a,e=3300): i=np.where(abs(a)>.006)[0]; return a[max(0,i[0]-300):min(len(a),i[-1]+e)] if len(i) else a
def lev(a): return a/(np.sqrt((a[abs(a)>.02]**2).mean())+1e-9)*.11
def ton(a):
    v=parselmouth.Sound(a.astype(np.float64),SR).to_pitch_ac(.01,75,very_accurate=False,pitch_ceiling=650).selected_array['frequency']; v=v[v>0]
    return (float(np.median(v)),float(12*np.log2(np.percentile(v,92)/np.percentile(v,8)))) if len(v)>4 else (0.,0.)
def _ff(a,f): sf.write(TMP+'a.wav',a,SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',TMP+'a.wav','-af',f,TMP+'b.wav'],check=True); return sf.read(TMP+'b.wav',dtype='float32')[0]
def erzaehler(t,sp=1.22): return trim(_say(t,5,sp))           # Kommentator: Sprecher 5, nicht aendern
def pip(t,sp=1.0):                                             # Pip: Stimme 3 aus der Auswahl vom 28.12.2026, nicht aendern
    a=trim(_say(t,1,1.05*sp/1.12)); a=_ff(a,f'asetrate={int(SR*1.12)},aresample={SR}:resampler=soxr:precision=28'); m,_=ton(a)
    if m>0: a=call(parselmouth.Sound(a.astype(np.float64),SR),'Change gender',90,650,1.0,m*1.02,1.1,1.0).values[0].astype(np.float32)
    return trim(_ff(a/(abs(a).max()+1e-9)*.8,'highpass=f=110,equalizer=f=3000:t=q:w=1.1:g=1.8,equalizer=f=7500:t=q:w=1.5:g=-1.5,acompressor=threshold=-20dB:ratio=2:attack=8:release=90'))
# Boersen-WG: b = Bitcoin, o = Oel, d = DAX -> (Sprecher, Tonhoehe, Tempo). Gold ist Pip.
ROLLEN={'b':(8,.97,1.08),'o':(6,.92,1.10),'d':(9,1.20,1.06)}
def rolle(who,t,sp=1.0):
    sid,f,v=ROLLEN[who]; a=trim(_say(t,sid,v*sp/f)); a=_ff(a,f'asetrate={int(SR*f)},aresample={SR}:resampler=soxr:precision=28')
    return trim(_ff(a/(abs(a).max()+1e-9)*.8,'highpass=f=80,equalizer=f=3000:t=q:w=1.1:g=2.5,acompressor=threshold=-20dB:ratio=2:attack=8:release=90'))
def hoere(a,sr=SR):
    if 'asr' not in _c: _c['asr']=so.OfflineRecognizer.from_whisper(encoder=A_+'small-encoder.int8.onnx',decoder=A_+'small-decoder.int8.onnx',tokens=A_+'small-tokens.txt',language='de',num_threads=2)
    s=_c['asr'].create_stream(); s.accept_waveform(sr,a.astype(np.float32)); _c['asr'].decode_stream(s); return s.result.text.strip()
MON='januar februar märz april mai juni juli august september oktober november dezember'.split()
def norm(s):
    s=s.lower().replace('%',' prozent').replace('$',' dollar').replace('€',' euro').replace('stop loss','stop-loss')
    s=re.sub(r'(\d+)\.\s*(?='+'|'.join(MON)+')',lambda m:num2words(int(m[1]),lang='de',to='ordinal')+'r ',s); s=re.sub(r'(?<=\d)\.(?=\d{3})','',s)
    s=re.sub(r'\d+,\d+|\d+',lambda m:num2words(float(m[0].replace(',','.')) if ',' in m[0] else int(m[0]),lang='de'),s); s=re.sub('[^a-zäöüß]','',s)
    for w,e in zip('elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn'.split(),'ein zwei drei vier fünf sechs sieben acht neun'.split()): s=s.replace(w+'hundert','eintausend'+e+'hundert')   # zwoelfhundert = 1200
    return s
def gleich(a,b): return difflib.SequenceMatcher(None,norm(a),norm(b)).ratio()
def folge(n):
    g={}; exec(open(f'{R}folgen/{n}/skript.py').read(),g); return g['E']
