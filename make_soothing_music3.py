import sys, numpy as np, wave
from scipy.signal import butter, lfilter
out, dur = sys.argv[1], float(sys.argv[2])
sr=44100; n=int(sr*dur); L=np.zeros(n); R=np.zeros(n)
N=lambda m:440*2**((m-69)/12)
def note(m,s0,length,amp,pan,piano=True):
    i0=int(s0*sr); k=int(min(length,dur-s0)*sr)
    if k<=0: return
    tt=np.arange(k)/sr; f=N(m)
    if piano:  # felt piano: few partials, soft attack, slow decay
        e=np.exp(-tt*1.3)*np.clip(tt*60,0,1)
        w=sum(a*np.sin(2*np.pi*f*h*tt*(1+0.0004*h*h))*np.exp(-tt*(h-1)*1.2) for h,a in ((1,1),(2,.35),(3,.12),(4,.05)))
    else:      # soft string pad
        e=np.clip(tt/1.8,0,1)*np.clip((length-tt)/1.8,0,1)
        w=sum(np.sin(2*np.pi*f*(1+d)*tt+d*50) for d in (-.003,0,.003))/3+0.2*np.sin(4*np.pi*f*tt)
    s=amp*e*w; 
    L[i0:i0+k]+=s*(1-pan); R[i0:i0+k]+=s*pan
beat=60/66
# I - vi - IV - V style progression in C: C, Am, F, G (each 4 beats x2 = ~7.3s)
chords=[(48,[60,64,67,71]),(45,[57,60,64,67]),(41,[57,60,65,69]),(43,[59,62,67,71])]
mel=[[76,0,74,72],[72,0,69,72],[69,0,72,74],[71,0,74,67]]  # gentle top line, 0 = rest
bars=int(dur/(beat*4))+1
for b in range(bars):
    bass,ch=chords[b%4]; s0=b*beat*4
    note(bass-12,s0,beat*4.5,0.16,0.5)
    for j,m in enumerate(ch): note(m+12 if False else m,s0+j*beat*0.5*0+j*0.0,beat*4+1.5,0.05,0.5,piano=False)
    for j in range(4):           # arpeggio
        note(ch[j]+12,s0+j*beat,3.0,0.10,0.35+0.1*j)
    for j,m in enumerate(mel[b%4]):
        if m and b>=1: note(m,s0+j*beat+beat*0.5,3.5,0.12,0.6)
t=np.arange(n)/sr; fade=np.clip(t/2.5,0,1)*np.clip((dur-t)/3,0,1)
L*=fade;R*=fade
b_,a_=butter(2,3800/(sr/2)); L=lfilter(b_,a_,L); R=lfilter(b_,a_,R)
# light stereo reverb
for dl,g,c in ((0.043,.25,0),(0.071,.2,1),(0.113,.18,0),(0.167,.15,1),(0.29,.12,0),(0.41,.1,1)):
    k=int(dl*sr); 
    if c==0: L[k:]+=g*R[:-k]; R[k:]+=g*L[:-k]*0.6
    else: R[k:]+=g*L[:-k]; L[k:]+=g*R[:-k]*0.6
m=max(abs(L).max(),abs(R).max()); L=L/m*0.75; R=R/m*0.75
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr)
w.writeframes(np.stack([L,R],1).astype(np.float32).__mul__(32767).astype(np.int16).tobytes());w.close()
