import sys,json,subprocess,glob; sys.path.insert(0,'/home/claude/reel3'); import voices as V,soundfile as sf
for n in ('26','27','28','29'):
    f=glob.glob(f'/home/claude/reel3/fertig/*_{n}_*.mp4')[0]; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','16000','/tmp/c.wav']); a,sr=sf.read('/tmp/c.wav',dtype='float32')
    print('OUT',n,subprocess.run(f'ffmpeg -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | tr -s " " | tr "\n" " "',shell=True,capture_output=True,text=True).stdout)
    for l in json.load(open(f'/home/claude/reel3/build/{n}/timing.json'))['lines']: print('OUT',l['who'],l['k'],V.asr(a[max(0,int((l['t0']-.08)*sr)):int((l['t1']+.25)*sr)],sr))
