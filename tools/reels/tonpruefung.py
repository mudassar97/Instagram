# python3 tonpruefung.py <folge> <video.mp4>   hoert das fertige Video ab, Satz fuer Satz
import sys,os,json,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kern as V,soundfile as sf
n,f=sys.argv[1:3]; w=V.TMP+'c.wav'; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','16000',w],check=True); a,sr=sf.read(w,dtype='float32'); E=V.folge(n); say={l[2]:l[3] for l in E['lines']}; bad=0
for l in json.load(open(f'{V.WERK}build/{n}/timing.json'))['lines']:
    z=[(V.gleich(say[l['k']],h),h) for h in (V.hoere(a[max(0,int((l['t0']-x)*sr)):int((l['t1']+y)*sr)],sr) for x,y in ((.08,.25),(.15,.4)))]; q,h=max(z); ok=q>.8; bad+=not ok; print('OK ' if ok else 'UNDEUTLICH',l['who'],l['k'],round(q,2),'' if ok else f'gehoert: {h}')
print('TONPRUEFUNG',bad,'undeutlich'); os.remove(w)
