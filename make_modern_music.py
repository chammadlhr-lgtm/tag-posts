import sys, numpy as np, wave
from scipy.signal import butter, lfilter
out, dur = sys.argv[1], float(sys.argv[2])
sr=44100; n=int(sr*dur); L=np.zeros(n); R=np.zeros(n); rng=np.random.default_rng(5)
N=lambda m:440*2**((m-69)/12)
bpm=100; beat=60/bpm; bar=beat*4; t_all=np.arange(n)/sr
def add(x,s0,pan=0.5,g=1.0):
    i0=int(s0*sr)
    if i0>=n or i0<0: return
    x=x[:n-i0]; L[i0:i0+len(x)]+=x*g*(1-pan)*1.4; R[i0:i0+len(x)]+=x*g*pan*1.4
def lp(x,fc):
    b,a=butter(2,fc/(sr/2)); return lfilter(b,a,x)
def pluck(m,length,amp):   # modern soft synth pluck (filtered saw-ish)
    k=int(length*sr); t=np.arange(k)/sr; f=N(m)
    y=sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,9))*np.exp(-t*3.5)
    return amp*lp(y,2500)*np.clip(t*400,0,1)
def pad(m,length,amp):
    k=int(length*sr); t=np.arange(k)/sr; f=N(m)
    y=sum(np.sin(2*np.pi*f*(1+d)*t+d*90) for d in (-.005,-.002,.002,.005))/4
    return amp*y*np.clip(t/1.5,0,1)*np.clip((length-t)/1.5,0,1)
def sub(m,length,amp):
    k=int(length*sr); t=np.arange(k)/sr
    return amp*np.sin(2*np.pi*N(m)*t)*np.clip(t*80,0,1)*np.clip((length-t)/0.05,0,1)
def kick(amp):
    t=np.arange(int(.3*sr))/sr; f=45+110*np.exp(-t*35)
    return amp*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*10)
def hat(amp,o=False):
    t=np.arange(int((.18 if o else .05)*sr))/sr
    x=rng.standard_normal(len(t)); b,a=butter(2,8000/(sr/2),'high'); x=lfilter(b,a,x)
    return amp*x*np.exp(-t*(20 if o else 90))
def clap(amp):
    t=np.arange(int(.2*sr))/sr; x=rng.standard_normal(len(t)); x=lp(x,5000)-lp(x,900)
    return amp*x*np.exp(-t*22)
# Am - F - C - G  (modern, open, slightly emotional), root octave low
prog=[(33,[57,60,64,67]),(29,[57,60,65,69]),(36,[55,60,64,67]),(31,[55,59,62,67])]
arp=[0,2,1,3,2,1,3,2]
padL=np.zeros(n); kicks=[]
for b in range(int(dur/bar)+2):
    root,ch=prog[b%4]; s0=b*bar
    for m in ch: 
        x=pad(m,bar+1.0,0.05); i0=int(s0*sr)
        if i0<n: x=x[:n-i0]; padL[i0:i0+len(x)]+=x
    add(sub(root,beat*1.8,0.5),s0,0.5); add(sub(root,beat*1.8,0.5),s0+beat*2.5,0.5)
    for e in range(8):
        m=ch[arp[e]]+12; add(pluck(m,0.6,0.16),s0+e*beat/2,0.3+0.4*((e*3)%5)/4)
    if b>=1:
        for q in range(4): add(kick(0.55),s0+q*beat,0.5); kicks.append(s0+q*beat)
        for q in (1,3): add(clap(0.22),s0+q*beat,0.5)
        for e in range(8): add(hat(0.06+0.03*(e%2)),s0+e*beat/2+beat/4 if False else s0+e*beat/2+beat/2*0.5*0,0.55)
        add(hat(0.08,True),s0+beat*1.5,0.6); add(hat(0.08,True),s0+beat*3.5,0.4)
# sidechain pad to kick for a modern pumping feel
env=np.ones(n)
for s in kicks:
    i0=int(s*sr); k=int(0.35*sr)
    if i0<n: seg=min(k,n-i0); env[i0:i0+seg]=np.minimum(env[i0:i0+seg],0.35+0.65*np.linspace(0,1,k)[:seg]**1.5)
L+=padL*env*0.9; R+=padL*env*0.9
fade=np.clip(t_all/2.0,0,1)*np.clip((dur-t_all)/3,0,1); L*=fade; R*=fade
L=lp(L,9000); R=lp(R,9000)
for dl,g in ((0.031,.2),(0.077,.16),(0.14,.12),(0.23,.1)):
    k=int(dl*sr); L[k:]+=g*R[:-k]; R[k:]+=g*L[:-k]*0.8
m=max(abs(L).max(),abs(R).max()); L=L/m*0.75; R=R/m*0.75
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((np.stack([L,R],1)*32767).astype(np.int16).tobytes());w.close()
