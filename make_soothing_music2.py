import sys, numpy as np, wave
out, dur = sys.argv[1], float(sys.argv[2])
sr=44100; n=int(sr*dur); t=np.arange(n)/sr; y=np.zeros(n)
# soft piano-like arpeggios (Dmaj7 / Bm7 / Gmaj7 / A6) over a warm low pad, 72 bpm
N=lambda m:440*2**((m-69)/12)
prog=[[50,57,61,64,66],[47,54,57,62,66],[43,50,54,59,62],[45,52,57,61,66]]
beat=60/72
for i in range(int(dur/(beat*2))+1):
    ch=prog[(i//4)%4]; m=ch[[1,2,3,4,3,2,1,0][i%8] if False else [0,2,3,4,3,2,4,3][i%8]]+12
    s0=i*beat*2; f=N(m); e=np.exp(-(t-s0)*1.6)*(t>=s0)*np.clip((t-s0)*80,0,1)
    y+=0.22*e*(np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t)*np.exp(-(t-s0)*3)+0.1*np.sin(6*np.pi*f*t))
for i in range(int(dur/(beat*8))+1):
    ch=prog[i%4]; s0=i*beat*8
    env=np.clip((t-s0)/1.5,0,1)*np.clip((s0+beat*8+1.5-t)/1.5,0,1)*((t>=s0)&(t<=s0+beat*8+1.5))
    for m in ch[:3]:
        y+=0.07*env*np.sin(2*np.pi*N(m)*t)
y*=np.clip(t/2,0,1)*np.clip((dur-t)/3,0,1)
for dl,g in ((0.3,0.4),(0.6,0.3),(0.95,0.22),(1.4,0.15)):
    k=int(dl*sr); y[k:]+=g*y[:-k]
y=y/np.max(np.abs(y))*0.7
w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
