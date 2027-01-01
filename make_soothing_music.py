import sys, numpy as np, wave
out, dur = sys.argv[1], float(sys.argv[2])
sr = 44100; n = int(sr*dur); t = np.arange(n)/sr
# slow ambient pad: four 6.5 s chords (Cmaj9, Am9, Fmaj9, Gsus2) crossfading, plus soft high notes
chords = [[130.81,196.0,246.94,329.63,392.0],[110.0,164.81,246.94,329.63,392.0],
          [87.31,174.61,261.63,329.63,392.0],[98.0,146.83,196.0,293.66,392.0]]
seg = 6.5; y = np.zeros(n)
for i in range(int(dur//seg)+2):
    c = chords[i % 4]; s0 = i*seg - 1.5; 
    env = np.clip((t-s0)/2.5,0,1)*np.clip((s0+seg+2.5-t)/2.5,0,1)
    env = np.where((t>=s0)&(t<=s0+seg+2.5), env, 0)
    for f in c:
        for d in (-0.6,0.6):
            y += env*np.sin(2*np.pi*(f+d*0.3)*t + d)*(0.12 if f<200 else 0.07)
# gentle shimmer notes
rng = np.random.default_rng(7)
for k in range(int(dur//3)):
    f = [659.25,783.99,880.0,987.77][rng.integers(0,4)]; s0 = k*3+1.0
    e = np.exp(-(t-s0)*1.1)*(t>=s0)*np.clip((t-s0)*30,0,1)
    y += 0.025*e*np.sin(2*np.pi*f*t)
y *= np.clip(t/3,0,1)*np.clip((dur-t)/3,0,1)
y = y/np.max(np.abs(y))*0.6
# simple echo/reverb tail
for dl,g in ((0.37,0.35),(0.71,0.25),(1.13,0.18)):
    k=int(dl*sr); y[k:] += g*y[:-k]
y = y/np.max(np.abs(y))*0.7
w = wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
