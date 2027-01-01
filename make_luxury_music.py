import sys, numpy as np, wave
from scipy.signal import butter, lfilter
out, dur = sys.argv[1], float(sys.argv[2])
sr=44100; n=int(sr*dur); L=np.zeros(n); R=np.zeros(n); rng=np.random.default_rng(3)
N=lambda m:440*2**((m-69)/12)
def add(x,s0,pan=0.5,g=1.0):
    i0=int(s0*sr)
    if i0>=n: return
    x=x[:n-i0]; L[i0:i0+len(x)]+=x*g*(1-pan)*2*0.5+x*g*0.0; R[i0:i0+len(x)]+=x*g*pan*2*0.5
def rhodes(m,length,amp):  # FM electric piano, soft and warm
    k=int(length*sr); t=np.arange(k)/sr; f=N(m)
    mod=np.sin(2*np.pi*f*t)*1.6*np.exp(-t*3.0)
    y=np.sin(2*np.pi*f*t+mod)*np.exp(-t*1.1)+0.25*np.sin(2*np.pi*f*2*t)*np.exp(-t*2.5)
    return amp*y*np.clip(t*150,0,1)*np.clip((length-t)/0.3,0,1)
def pad(m,length,amp):
    k=int(length*sr); t=np.arange(k)/sr; f=N(m)
    y=sum(np.sin(2*np.pi*f*(1+d)*t+d*80) for d in (-.004,-.001,.002,.005))/4
    return amp*y*np.clip(t/2.0,0,1)*np.clip((length-t)/2.0,0,1)
def sub(m,length,amp):
    k=int(length*sr); t=np.arange(k)/sr
    return amp*np.sin(2*np.pi*N(m)*t)*np.clip(t*60,0,1)*np.exp(-t*0.9)*np.clip((length-t)/0.1,0,1)
def kick(amp):
    t=np.arange(int(.35*sr))/sr; f=50+90*np.exp(-t*30)
    return amp*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*9)
def hat(amp,open_=False):
    t=np.arange(int((.22 if open_ else .06)*sr))/sr
    x=rng.standard_normal(len(t)); b,a=butter(2,7000/(sr/2),'high'); x=lfilter(b,a,x)
    return amp*x*np.exp(-t*(18 if open_ else 70))
def bell(m,amp):
    t=np.arange(int(2.5*sr))/sr; f=N(m)
    return amp*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*3))*np.exp(-t*1.8)*np.clip(t*300,0,1)
bpm=88; beat=60/bpm; bar=beat*4
# Cmaj9 - Am9 - Fmaj9 - Em7/ G13-ish : lush jazz-lounge progression
prog=[(36,[55,59,62,64,71]),(33,[55,60,64,67,71]),(29,[57,60,64,67,72]),(31,[55,59,62,65,69])]
for b in range(int(dur/bar)+2):
    root,ch=prog[b%4]; s0=b*bar
    add(sub(root,bar*0.95,0.55),s0,0.5)
    for m in ch: add(pad(m-12,bar+1.5,0.05),s0,0.5)
    # rhodes chord stabs, gentle
    for off,g in ((0,1.0),(beat*1.5,0.7),(beat*2.5,0.8)):
        for j,m in enumerate(ch[:4]): add(rhodes(m,1.6,0.05*g),s0+off+j*0.012,0.3+0.13*j)
    # bell sparkle
    for off,m in ((beat*0.5,ch[4]+12),(beat*3,ch[3]+12)):
        if b>=1: add(bell(m,0.05),s0+off,0.7 if m%2 else 0.3)
    if b>=1:
        for q in (0,2): add(kick(0.55),s0+q*beat,0.5)
        for e in range(8): add(hat(0.05+0.03*(e%2==1)),s0+e*beat/2,0.6 if e%2 else 0.4)
        add(hat(0.08,True),s0+beat*3.5,0.55)
t=np.arange(n)/sr; fade=np.clip(t/2.5,0,1)*np.clip((dur-t)/3,0,1); L*=fade; R*=fade
b_,a_=butter(2,6500/(sr/2)); L=lfilter(b_,a_,L); R=lfilter(b_,a_,R)
for dl,g in ((0.037,.22),(0.089,.18),(0.151,.15),(0.263,.12),(0.37,.1)):
    k=int(dl*sr); L[k:]+=g*R[:-k]; R[k:]+=g*L[:-k]*0.8
m=max(abs(L).max(),abs(R).max()); L=L/m*0.8; R=R/m*0.8
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((np.stack([L,R],1)*32767).astype(np.int16).tobytes());w.close()
