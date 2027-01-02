import numpy as np,soundfile as sf,subprocess as sp
SR=48000;D=40.6;N=int(SR*D);rng=np.random.default_rng(5)
cuts=[3.65,5.85,9.4,11.05,15.45,20.4,23.35,28.65,32.3,37.0]
bed=np.zeros(N);bpm=92;b=60/bpm
def add(buf,x,t,g=1):
    i=int(t*SR);
    if i>=N: return
    x=x[:N-i];buf[i:i+len(x)]+=x*g
def pluck(f,L=1.4):
    t=np.arange(int(L*SR))/SR;return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-5*t)+.12*np.sin(6*np.pi*f*t)*np.exp(-9*t))*np.exp(-3.2*t)*np.minimum(1,t/.004)
def pad(fs,L):
    t=np.arange(int(L*SR))/SR;x=sum(np.sin(2*np.pi*f*d*t+p) for f in fs for d,p in((1,0),(1.004,1),(.996,2)));return x*np.minimum(1,t/.5)*np.minimum(1,(L-t)/.5)/len(fs)/3
def kick():
    t=np.arange(int(.32*SR))/SR;return np.sin(2*np.pi*(48*t+5*(1-np.exp(-28*t))))*np.exp(-11*t)
def hat():
    n=int(.06*SR);x=np.diff(rng.normal(0,1,n+1));return x*np.exp(-np.arange(n)/SR*75)
m=lambda n:440*2**((n-69)/12)
prog=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)]   # Am F C G
bar=4*b;k=0;t=0
while t<D:
    c=prog[k%4];add(bed,pad([m(x) for x in c]+[m(c[0]-12)],bar+.5),t,.20)
    for j,s in enumerate([0,1,2,1,2,1,0,2]): add(bed,pluck(m(c[s]+12+(12 if j in(4,) else 0))),t+j*b/2,.10)
    if 3.6<t<36.5:
        for q in(0,2): add(bed,kick(),t+q*b,.42)
        if t>9:
            for q in range(8): add(bed,hat(),t+q*b/2+(.01 if q%2 else 0),.028)
            add(bed,kick(),t+2.75*b,.2)
    t+=bar;k+=1
bed*=np.minimum(1,(D-np.arange(N)/SR)/1.5)
v,_=sf.read('au/voice.wav') if False else (None,None)
sp.run('ffmpeg -v error -y -i au/voice.wav -ar 48000 -ac 1 au/v48.wav',shell=True,check=True)
v,_=sf.read('au/v48.wav');V=np.zeros(N);V[:min(N,len(v))]=v[:N]
S='/home/user/newscard-images/assets/reel/sfx/'
def sfx(n):
    x,r=sf.read(S+n+'.wav');x=x if x.ndim==2 else np.stack([x,x],1)
    return x if r==SR else np.stack([np.interp(np.arange(int(len(x)*SR/r))*r/SR,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
F=np.zeros((N,2))
def ev(n,t,g):
    x=sfx(n);i=max(0,int(t*SR));x=x[:N-i];F[i:i+len(x)]+=x*g
for i,c in enumerate(cuts): ev('whoosh_soft' if i%2 else 'whoosh_fast',c-.12,.5)
for n,t,g in[('shutter',.15,.45),('impact_soft',4.44,.5),('impact_deep',6.1,.45),('paper',9.55,.5),('shutter',13.6,.35),('paper',21.5,.55),('riser',22.3,.25),('impact_deep',23.5,.45),('impact_soft',30.8,.55),('chime',37.1,.35)]: ev(n,t,g)
env=np.abs(V);w=int(.12*SR);env=np.convolve(env,np.ones(w)/w,'same');duck=1-.55*np.clip(env/.05,0,1)
bed=bed/np.abs(bed).max()*.30*duck
mix=np.stack([V+bed]*2,1)*1.0+F*.5
sf.write('au/mix.wav',mix/max(1,np.abs(mix).max()/.97),SR)
sp.run('ffmpeg -v error -y -i au/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 au/final.wav',shell=True,check=True)
