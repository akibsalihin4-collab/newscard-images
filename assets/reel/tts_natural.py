"""Expressive, natural narration with Kokoro.
Script lines: (text, mood) where mood in hook/fact/pause/close/sad. Each line is split into phrases at , ; ... ?
Each phrase gets its own speed and a small pitch shift (rubberband) to create intonation; sentences end slightly
lower and slower; soft synthetic breaths between sentences; light room tone; final polish."""
import os,sys,json,subprocess as sp,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(os.path.expanduser('~/kokoro/kokoro-v1.0.onnx'),os.path.expanduser('~/kokoro/voices-v1.0.bin'))
rng=np.random.default_rng(3); SR=24000
MOOD={'hook':(1.06,1.03),'fact':(0.99,1.0),'close':(0.97,1.01),'sad':(0.92,0.98),'pause':(1.0,1.0)}
def shift(a,semi):
  if abs(semi)<0.05: return a
  sf.write('_i.wav',a,SR); sp.run(f'ffmpeg -v error -y -i _i.wav -af rubberband=pitch={2**(semi/12):.4f}:formant=preserved _o.wav',shell=True,check=True)
  b,_=sf.read('_o.wav'); return b
def breath(L=.32):
  n=int(L*SR); t=np.arange(n)/n; x=rng.normal(0,1,n); 
  from scipy.signal import butter,sosfilt
  x=sosfilt(butter(2,[500,3500],'band',fs=SR,output='sos'),x)*np.sin(np.pi*t)**2*0.012; return x
def line(text,voice,mood):
  spd,_=MOOD[mood]; parts=[p for p in re.split(r'(?<=[,;?])\s+|(?<=\.\.\.)\s*',text) if p.strip()]
  out=[]
  for j,p in enumerate(parts):
    last=j==len(parts)-1
    s=spd*rng.uniform(0.97,1.03)*(0.97 if last else 1.0)
    a,_=k.create(p,voice=voice,speed=s,lang='en-us')
    semi={'hook':0.6,'fact':0.0,'close':0.2,'sad':-0.4,'pause':0}[mood]+(-0.35 if last and not p.endswith('?') else 0.25)+rng.uniform(-.15,.15)
    out.append(shift(a,semi)); out.append(np.zeros(int(SR*(0.08 if not last else 0))))
  return np.concatenate(out)
def narrate(lines,voice,outfile,gaps=None):
  segs=[]
  for i,(t,m) in enumerate(lines):
    segs.append(line(t,voice,m))
    if i<len(lines)-1: segs+= [np.zeros(int(SR*.12)),breath(),np.zeros(int(SR*(gaps[i] if gaps else .15)))]
  a=np.concatenate(segs); a+=rng.normal(0,1,len(a))*0.0008
  sf.write('_n.wav',a,SR)
  sp.run(f'ffmpeg -v error -y -i _n.wav -af "highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,aecho=0.8:0.5:22:0.05,loudnorm=I=-15" {outfile}',shell=True,check=True)
if __name__=='__main__':
  L=[("Big trouble in Bhanga today.",'hook'),("Activists of the banned Awami League... attacked Border Guard personnel.",'fact'),
     ("And it didn't stop there.",'hook'),("A BNP office, and a local leader's home, were set on fire.",'fact'),
     ("Now? Seven BGB platoons are on the ground.",'fact'),("Follow us, for more news like this.",'close')]
  for v in ['af_heart','am_michael','am_fenrir']: narrate(L,v,f'nat-{v.split("_")[1]}.mp3')
