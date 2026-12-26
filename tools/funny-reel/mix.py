"""mix.py <voice.wav 48k stereo> <out.wav>: supplied voice untouched, plus quiet generated comedy sounds"""
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
v,SR=sf.read(sys.argv[1]);v=v if v.ndim>1 else np.c_[v,v];N=int(17.6*SR);T=np.arange(N)/SR;rg=np.random.default_rng(1);fx=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(t,x,g):
    i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x*g
u=lambda d:np.arange(int(d*SR))/SR
def sweep(d,a,b,k=4):q=u(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*q/d)/SR)*np.exp(-q*k)
def boing(d=.45):q=u(d);return np.sin(2*np.pi*(190*q+16*np.sin(2*np.pi*9*q)*np.exp(-q*3)))*np.exp(-q*6)
def thud():q=u(.3);return np.sin(2*np.pi*70*q)*np.exp(-q*16)+.4*rg.normal(0,1,len(q))*np.exp(-q*50)
def chatter(d):q=u(d);return bp(rg.normal(0,1,len(q)),1500,4500)*(np.sin(2*np.pi*14*q)>.8)
def ice():return sum(np.pad(np.sin(2*np.pi*f*u(.7))*np.exp(-u(.7)*8),(int(i*.03*SR),int((6-i)*.03*SR))) for i,f in enumerate((2093,2637,3136,3951,4699,5274)))
def bleat(d,f):q=u(d);ph=2*np.pi*np.cumsum(f*(1-.12*q/d)*(1+.05*np.sin(2*np.pi*9*q)))/SR;x=sum(np.sin(k*ph)/k for k in range(1,14));return (bp(x,500,1100)+.7*bp(x,1600,2600))*(.65+.35*np.sin(2*np.pi*9*q))*np.minimum(1,q/.04)*np.minimum(1,(d-q)/.12)
def pop():return sweep(.09,400,1100,20)
add(.05,chatter(1.2),.10);add(1.25,sweep(.35,1500,500,1),.07);add(1.6,thud(),.35);add(1.62,ice(),.03)
add(3.22,sweep(.4,300,900,3),.06);add(3.62,boing(),.2)
for t in(5.27,5.8,6.3):add(t,boing(.35),.22)
q=u(.4);add(7.32,bp(rg.normal(0,1,len(q)),500,3500)*np.sin(np.pi*q/.4),.22);add(7.78,ice(),.07);add(7.78,thud(),.2)
add(9.24,pop(),.18);add(10.74,thud(),.3);add(11.26,thud(),.35)
add(12.36,bp(rg.normal(0,1,N),900,5000)[:int(4*SR)]*(rg.random(int(4*SR))>.9985).astype(float),1.0)
add(14.72,bleat(.55,330),.16);add(15.16,sweep(.4,250,1100,2),.09);add(16.1,bleat(.6,210),.24)
for i,f in enumerate((311,294,277,233)):q=u(.24 if i<3 else .42);add(16.12+i*.24,(np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q)+.25*np.sin(6*np.pi*f*q))*np.minimum(1,q/.02)*np.minimum(1,(q[-1]-q)/.05),.13)
o=np.zeros((N,2));n=min(N,len(v));o[:n]=v[:n];o+=fx[:,None]*.8;o*=np.minimum(1,(17.6-T)/.08)[:,None]
print('peak',abs(o).max());sf.write(sys.argv[2],np.clip(o,-.98,.98),SR)
