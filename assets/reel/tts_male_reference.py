import os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(os.path.expanduser('~/kokoro/kokoro-v1.0.onnx'),os.path.expanduser('~/kokoro/voices-v1.0.bin'))
V=lambda n:k.get_voice_style(n)
lines=[("Big trouble in Bhanga today!",1.06,0.0,0.35),
("Activists of the banned Awami League... attacked Border Guard personnel.",0.98,0.15,0.45),
("And it didn't stop there.",1.04,0.0,0.25),
("A BNP office, and a local leader's home, were set on fire.",0.96,0.1,0.5),
("Now? Seven BGB platoons are on the ground.",1.0,0.05,0.3),
("Follow us, for more news like this.",0.97,0.1,0.2)]
combos={'m1-michael-fenrir':('am_michael','am_fenrir','en-us',0.7),'m2-fenrir-puck':('am_fenrir','am_puck','en-us',0.75),
'm3-george-lewis':('bm_george','bm_lewis','en-gb',0.7),'m4-liam-michael':('am_liam','am_michael','en-us',0.6)}
for name,(a,b,lang,base) in combos.items():
  out=[];sr=24000
  for t,sp,var,p in lines:
    mix=min(1,base+var); st=V(a)*mix+V(b)*(1-mix)
    au,sr=k.create(t,voice=st,speed=sp,lang=lang); out+=[au,np.zeros(int(sr*p))]
  sf.write(name+'.wav',np.concatenate(out),sr)
