import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
sr=44100; rng=np.random.default_rng(5)
def pink(n):
  w=rng.normal(0,1,n); f=np.fft.rfft(w); k=np.arange(len(f)); k[0]=1; f/=np.sqrt(k); x=np.fft.irfft(f,n); return x/np.max(np.abs(x))
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=sr,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
def ir(t=1.6,damp=3.0):
  n=int(t*sr); e=np.exp(-np.arange(n)/sr*damp); L=lp(rng.normal(0,1,n),6000)*e; R=lp(rng.normal(0,1,n),6000)*e; return L,R
IRL,IRR=ir()
def verb(x,wet=.25):
  L=fftconvolve(x,IRL)[:len(x)+len(IRL)]; R=fftconvolve(x,IRR)[:len(x)+len(IRR)]
  dry=np.pad(x,(0,len(L)-len(x))); L=dry+wet*L/np.max(np.abs(L)+1e-9)*np.max(np.abs(x)); R=dry+wet*R/np.max(np.abs(R)+1e-9)*np.max(np.abs(x))
  return np.stack([L,R],1)
def save(name,st,peak=.9):
  if st.ndim==1: st=np.stack([st,st],1)
  st=st/np.max(np.abs(st))*peak; f=int(.004*sr); st[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(f'lib/{name}.wav',st,sr)
def whoosh(L=.7,lo=300,hi=5000,pan=True):
  n=int(L*sr); t=np.arange(n)/n; x=pink(n)
  env=np.sin(np.pi*t)**2.2
  # time-varying band: process in chunks
  out=np.zeros(n); ch=1024
  for i in range(0,n,ch):
    c=t[min(i,n-1)]; f0=lo+(hi-lo)*np.sin(np.pi*c)**1.5
    seg=x[max(0,i-256):i+ch]; y=bp(seg,max(80,f0*0.5),min(sr/2-100,f0*1.6))[-(min(ch,n-i)):]
    out[i:i+len(y)]=y
  out*=env
  if pan:
    p=t; Lc=out*np.cos(p*np.pi/2); Rc=out*np.sin(p*np.pi/2); return np.stack([Lc+0.3*Rc,Rc+0.3*Lc],1)
  return out
def impact(deep=True):
  n=int(2.2*sr); t=np.arange(n)/sr
  sub=np.sin(2*np.pi*(38*t+(70-38)*(1-np.exp(-t*8))/8))*np.exp(-t*2.6)
  thud=lp(rng.normal(0,1,n),180)*np.exp(-t*14)*3
  air=hp(pink(n),2000)*np.exp(-t*20)*0.25
  x=sub*(1.0 if deep else .5)+thud+air
  return verb(x,.35)
def riser(L=1.2):
  n=int(L*sr); t=np.arange(n)/n; x=pink(n); out=np.zeros(n); ch=1024
  for i in range(0,n,ch):
    f0=300+5000*t[min(i,n-1)]**2; seg=x[max(0,i-256):i+ch]; y=bp(seg,f0*.6,min(f0*1.8,20000))[-(min(ch,n-i)):]; out[i:i+len(y)]=y
  out*=t**2.5*(1-np.clip((t-.96)/.04,0,1)); return verb(out,.2)
def click():
  n=int(.06*sr); t=np.arange(n)/sr; x=bp(rng.normal(0,1,n),1500,6000)*np.exp(-t*160)+0.4*np.sin(2*np.pi*1100*t)*np.exp(-t*120); return verb(x,.12)
def shutter():
  n=int(.25*sr); x=np.zeros(n)
  for at,g in [(0,1),(0.085,.8)]:
    i=int(at*sr); m=int(.03*sr); tt=np.arange(m)/sr; x[i:i+m]+=g*(bp(rng.normal(0,1,m),800,7000)*np.exp(-tt*120)+0.5*np.sin(2*np.pi*600*tt)*np.exp(-tt*90))
  return verb(x,.1)
def paper(L=.5):
  n=int(L*sr); t=np.arange(n)/n; c=(rng.random(n)<0.02)*rng.normal(0,1,n); x=bp(lp(c,8000)+0.3*pink(n),600,9000)*np.sin(np.pi*t); return verb(x,.1)
def typing(k=6):
  out=np.zeros(int(.12*sr*k)+sr//10)
  for j in range(k):
    i=int(j*.12*sr+rng.integers(0,800)); m=int(.025*sr); tt=np.arange(m)/sr
    out[i:i+m]+=bp(rng.normal(0,1,m),1200,5000)*np.exp(-tt*220)*rng.uniform(.6,1)
  return verb(out,.1)
def chime():
  n=int(2.0*sr); t=np.arange(n)/sr; x=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in [(1046.5,1,2.2),(1568,.5,3),(2093,.25,4),(2637,.12,5)]); return verb(x,.3)
def tom():  # soft low drum hit for transitions on serious news
  n=int(1.2*sr); t=np.arange(n)/sr; x=np.sin(2*np.pi*(70*t+30*(1-np.exp(-t*20))/20))*np.exp(-t*5)+lp(rng.normal(0,1,n),400)*np.exp(-t*30)*.5; return verb(x,.3)
save('whoosh_soft',whoosh(.8,250,3500)); save('whoosh_fast',whoosh(.45,500,7000)); save('impact_deep',impact(True)); save('impact_soft',impact(False))
save('riser',riser()); save('click',click()); save('shutter',shutter()); save('paper',paper()); save('typing',typing())
save('chime',chime()); save('tom',tom())
print('ok')
