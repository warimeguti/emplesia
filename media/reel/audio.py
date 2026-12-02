import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; DUR=40.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*(1-pan)/1.0 if pan>0 else sig[:n]*g
    R[i:i+n]+=sig[:n]*g*(1+pan) if pan<0 else sig[:n]*g
def env(n,a,d):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-t/d); return e
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def bp(x,f1,f2): return sosfilt(butter(2,[f1,f2],'band',fs=SR,output='sos'),x)
# --- kundu drum: pitch-dropping membrane + slap
def kundu(big=1.0):
    n=int(SR*0.9); t=np.arange(n)/SR
    f=95+120*np.exp(-t/0.05); ph=2*np.pi*np.cumsum(f)/SR
    body=np.sin(ph)*env(n,0.002,0.28)+0.4*np.sin(2.3*ph)*env(n,0.002,0.12)
    slap=bp(rng.standard_normal(n),300,2500)*env(n,0.001,0.03)*0.6
    return (body+slap)*0.9*big
# --- whoosh: swept band noise
def whoosh(d=0.55):
    n=int(SR*d); t=np.linspace(0,1,n); x=rng.standard_normal(n)
    out=np.zeros(n); seg=512
    for i in range(0,n,seg):
        c=300+4000*np.sin(np.pi*t[i])**2
        out[i:i+seg]=bp(x[i:i+seg],max(60,c*0.6),min(18000,c*1.4))
    e=np.sin(np.pi*t)**2; return lp(out*e,9000)*0.5
def pop():
    n=int(SR*0.25); t=np.arange(n)/SR; f=600+900*np.exp(-t/0.02)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.001,0.06)*0.55
def ding(f=1318.5):
    n=int(SR*1.2); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*f*2.01*t))*env(n,0.002,0.35)*0.22
def tick():
    n=int(SR*0.04); return bp(rng.standard_normal(n),2000,7000)*env(n,0.0005,0.008)*0.25
def shimmer(d=2.0):
    n=int(SR*d); t=np.arange(n)/SR; out=np.zeros(n)
    for k,f in enumerate([1046.5,1318.5,1568,2093]):
        out+=np.sin(2*np.pi*f*t+k)*(0.5+0.5*np.sin(2*np.pi*(3+k)*t))
    e=np.sin(np.pi*t/d)**2; return out*e*0.035
# --- music bed 90 bpm, A minor -> F -> C -> G, marimba-like plucks + pad + soft bass
BPM=90; B=60/BPM
def note(m): return 440*2**((m-69)/12)
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
def pluck(f,d=0.9):
    n=int(SR*d); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+0.25*np.sin(2*np.pi*f*4*t)*np.exp(-t/0.05))*env(n,0.002,0.25)
def padnote(f,d):
    n=int(SR*d); t=np.arange(n)/SR
    x=sum(np.sin(2*np.pi*f*(1+det)*t) for det in (-0.004,0,0.004))/3
    a=np.minimum(1,t/0.6)*np.minimum(1,(d-t)/0.6); return lp(x*a,1800)*0.13
music=np.zeros(N); bar=4*B
pattern=[0,2,1,2,0,2,1,2]
for k in range(int(DUR/bar)+1):
    ch=chords[k%4]; t0=k*bar
    for j,idx in enumerate(pattern):
        tt=t0+j*B/2
        if tt>=DUR: break
        s=pluck(note(ch[idx]+12))*0.22; i=int(tt*SR); n=min(len(s),N-i); music[i:i+n]+=s[:n]
    p=sum(padnote(note(m),bar) for m in ch); i=int(t0*SR); n=min(len(p),N-i); music[i:i+n]+=p[:n]
    bs=pluck(note(ch[0]-12),bar*0.9)*0.35; bs=lp(bs,300); n=min(len(bs),N-i); music[i:i+n]+=bs[:n]
    for j in range(4):
        tt=t0+j*B
        if tt<DUR: 
            sh=bp(rng.standard_normal(int(SR*0.08)),5000,12000)*env(int(SR*0.08),0.001,0.02)*0.08; i=int((tt+B/2)*SR); n=min(len(sh),N-i)
            if n>0: music[i:i+n]+=sh[:n]
t=np.arange(N)/SR; music*=np.clip(t/1.5,0,1)*np.clip((DUR-t)/1.8,0,1)
L+=music; R+=music
# --- sound effects on the picture's cues
add(kundu(1.35),0.0); add(kundu(1.2),2.5)
for w in (2.3,5.25,9.75,17.75,27.75,34.25): add(whoosh(),w,g=0.9)
add(shimmer(2.6),10.4)
for k in range(3): add(pop(),10.0+3.2+1.0*k+0.45,pan=(-0.3,0.1,0.3)[k])
for k in range(6): add(kundu(0.32),18.0+0.6+0.6*k+0.05,pan=(-0.25 if k%2==0 else 0.25))
for k in range(3):
    t0=28+0.3+1.2*k
    for jj in range(18): add(tick(),t0+jj*0.08)
    add(ding((1318.5,1568,1760)[k]),t0+1.5)
add(kundu(1.1),34.7); add(kundu(1.3),38.5)
mix=np.stack([L,R],1); mix/=np.max(np.abs(mix))*1.12
wavfile.write('audio.wav',SR,(mix*32767).astype(np.int16)); print('ok',mix.shape)
