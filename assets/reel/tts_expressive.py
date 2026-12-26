import os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(os.path.expanduser('~/kokoro/kokoro-v1.0.onnx'),os.path.expanduser('~/kokoro/voices-v1.0.bin'))
heart=k.get_voice_style('af_heart'); bella=k.get_voice_style('af_bella'); nicole=k.get_voice_style('af_nicole')
# (text, speed, style mix, pause after)
lines=[("Big trouble in Bhanga today!",1.08,0.75,0.35),
("Activists of the banned Awami League... attacked Border Guard personnel.",1.0,0.85,0.45),
("And it didn't stop there.",1.05,0.7,0.25),
("A BNP office, and a local leader's home, were set on fire.",0.97,0.85,0.5),
("Now? Seven BGB platoons are on the ground.",1.0,0.8,0.3),
("Follow us, for more news like this.",0.98,0.9,0.2)]
sr=24000;out=[]
for t,sp,mix,p in lines:
  st=heart*mix+bella*(1-mix)
  a,sr=k.create(t,voice=st,speed=sp,lang='en-us')
  out+=[a,np.zeros(int(sr*p))]
sf.write('expr.wav',np.concatenate(out),sr)
