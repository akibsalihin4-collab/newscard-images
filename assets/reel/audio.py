import numpy as np, soundfile as sf, json
sr=44100; d=json.load(open('dur.json'))
D=[x+(0.9 if i==4 else 0.5) for i,x in enumerate(d)]; T=sum(D); N=int(T*sr)+sr
rng=np.random.default_rng(1)
def lp(x,a):  # one-pole lowpass, a can be array
  y=np.zeros_like(x); s=0.0; a=np.broadcast_to(a,x.shape)
  for i in range(len(x)): s+= a[i]*(x[i]-s); y[i]=s
  return y
m=np.zeros(N)
beat=60/100
t=np.arange(int(.35*sr))/sr
kick=np.sin(2*np.pi*(45*t+ (120-45)*(1-np.exp(-t*25))/25))*np.exp(-t*9)
hat=lp(rng.normal(0,1,int(.05*sr)),0.9); hat=(rng.normal(0,1,int(.05*sr))-hat)*np.exp(-np.arange(int(.05*sr))/sr*90)
roots=[55,43.65,65.41,49.0]; thirds=[65.41,55,82.41,61.74]; fifths=[82.41,65.41,98,73.42]
nb=int(T/beat)+2
for b in range(nb):
  st=int(b*beat*sr)
  if b>=1:
    e=min(N,st+len(kick))
    if e>st: m[st:e]+=0.9*kick[:e-st]
  for h in range(2):
    s2=int((b+h*0.5)*beat*sr); e=min(N,s2+len(hat))
    if e>s2: m[s2:e]+=0.12*hat[:e-s2]*(1.6 if h else 1)
  ch=(b//8)%4
  for q in range(4):
    s3=int((b+q*.25)*beat*sr); L=int(.14*sr); tt=np.arange(L)/sr; f=roots[ch]
    w=sum(np.sin(2*np.pi*f*k*tt)/k for k in range(1,6))*np.exp(-tt*14)
    e=min(N,s3+L)
    if e>s3: m[s3:e]+=0.22*w[:e-s3]
tt=np.arange(N)/sr; pad=np.zeros(N)
for c in range(int(T/(8*beat))+2):
  s=int(c*8*beat*sr); L=int(8*beat*sr); ch=c%4; x=np.arange(L)/sr
  env=np.minimum(1,x/1.2)*np.minimum(1,(8*beat-x)/0.6)
  w=sum(np.sin(2*np.pi*f*2*x+k) for k,f in enumerate([roots[ch],thirds[ch],fifths[ch]]))
  e=min(N,s+L)
  if e>s: pad[s:e]+=0.07*(w*env)[:e-s]
m+=pad
m[:int(0.5*sr)]*=np.linspace(0,1,int(0.5*sr))  # music enters after riser
m=m/np.max(np.abs(m))*0.9
sf.write('music.wav',m,sr)
# SFX
fx=np.zeros(N)
def add(sig,at,g=1):
  s=max(0,int(at*sr)); e=min(N,s+len(sig))
  if e>s: fx[s:e]+=g*sig[:e-s]
def whoosh(L=.55):
  n=int(L*sr); x=rng.normal(0,1,n); env=np.sin(np.pi*np.arange(n)/n)**2
  a=0.02+0.5*np.sin(np.pi*np.arange(n)/n)**3; return lp(x,a)*env*1.6
def impact():
  n=int(1.6*sr); t=np.arange(n)/sr
  boom=np.sin(2*np.pi*(32*t+(90-32)*(1-np.exp(-t*12))/12))*np.exp(-t*3.2)
  crack=lp(rng.normal(0,1,n),0.25)*np.exp(-t*18)
  return boom*1.0+crack*0.8
def riser(L=.55):
  n=int(L*sr); t=np.arange(n)/sr; x=rng.normal(0,1,n)
  return lp(x,0.02+0.4*(t/L)**2)*(t/L)**2*1.5+0.25*np.sin(2*np.pi*(200*t+600*t*t/L))*(t/L)
def tick():
  n=int(.04*sr); t=np.arange(n)/sr; return np.sin(2*np.pi*2200*t)*np.exp(-t*120)
add(riser(),0); add(impact(),0.55,0.9)
acc=0
for i in range(5):
  if i>0: add(whoosh(),acc-0.3,0.8)
  add(tick(),acc+0.2,0.35)
  if i==3: add(impact(),acc+0.6,0.8)
  if i==4: add(impact(),acc+0.3,0.6)
  acc+=D[i]
fx=fx/np.max(np.abs(fx))*0.95
sf.write('sfx.wav',fx,sr); json.dump(D,open('D.json','w')); print(T)
