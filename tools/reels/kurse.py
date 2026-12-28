# Echte Kurse (15 Minuten, deutsche Zeit): XAUUSD, EURUSD, GBPUSD, 2012 bis 04.03.2022. Quelle: ejtraderLabs/historical-data (Apache 2.0)
# python3 kurse.py XAUUSD "2021-10-13 00:00" "2021-10-13 21:45"          -> Kerzen als JSON (fuer daten.json)
# python3 kurse.py XAUUSD "2021-10-13 00:00" "2021-10-13 21:45" text     -> Tabelle zum Lesen
import sys,os,json,numpy as np,datetime as dt
Z=np.load(os.path.dirname(os.path.abspath(__file__))+'/kurse.npz')
def kerzen(s,a,b):
    k=100 if s=='XAUUSD' else 1e5; d=2 if s=='XAUUSD' else 5; p=lambda q:int(dt.datetime.fromisoformat(q).replace(tzinfo=dt.timezone.utc).timestamp()); t=Z[s+'_t']; i=(t>=p(a))&(t<=p(b))
    return [dict(time=int(x),open=round(y[0]/k,d),high=round(y[1]/k,d),low=round(y[2]/k,d),close=round(y[3]/k,d)) for x,y in zip(t[i],Z[s][i])]
if __name__=='__main__':
    r=kerzen(*sys.argv[1:4])
    if len(sys.argv)>4: [print(dt.datetime.fromtimestamp(c['time'],dt.timezone.utc).strftime('%d.%m.%Y %H:%M'),c['open'],c['high'],c['low'],c['close']) for c in r]
    else: print(json.dumps(r))
