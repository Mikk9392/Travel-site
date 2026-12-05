import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; DUR=27.62; N=int(SR*DUR)
rng=np.random.default_rng(3)
mus=np.zeros((N,2)); sfx=np.zeros((N,2))
tt=lambda d: np.arange(int(SR*d))/SR
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x,axis=0)
def add(buf,sig,t,gain=1.0,pan=0.0):
    i=int(t*SR)
    if i>=N: return
    if sig.ndim==1: sig=np.stack([sig*(1-pan)**.5*1.0, sig*(1+pan)**.5*1.0],1)/np.sqrt(2)*np.sqrt(2)
    j=min(N,i+len(sig)); buf[i:j]+=sig[:j-i]*gain
def env(n,a,d):  # attack/decay exp
    t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
# ---------- instruments
def kick(d=.45,f0=150,f1=42):
    t=tt(d); f=f1+(f0-f1)*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.tanh(2.2*np.sin(ph)*np.exp(-t*7))*0.9
def clap():
    t=tt(.3); n=rng.standard_normal(len(t)); e=np.zeros(len(t))
    for o in [0,.011,.022]: e+=np.where(t>=o,np.exp(-(t-o)*60),0)
    e+=np.exp(-t*14)*.4
    return bp(n*e,900,4000)*1.1
def hat(d=.06,o=False):
    t=tt(.25 if o else d); n=rng.standard_normal(len(t)); return hp(n,7000)*np.exp(-t*(12 if o else 70))*.35
def sub(freq,d):
    t=tt(d); s=np.sin(2*np.pi*freq*t)+.3*np.sin(4*np.pi*freq*t); e=np.minimum(1,t/.01)*np.minimum(1,(d-t)/.05)
    return np.tanh(1.5*s)*e*.55
def saw(freq,t,det=0):
    return 2*((freq*t+det)%1)-1
def pad(freqs,d,cut=1800):
    t=tt(d); s=np.zeros(len(t))
    for f in freqs:
        for dt in (-.12,0,.11): s+=saw(f*2**(dt/12),t,rng.random())
    s/=len(freqs)*3; e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3)
    return lp(s*e,cut)*.35
def whoosh(d=.7,rev=False):
    t=tt(d); n=rng.standard_normal(len(t)); x=t/d
    e=(np.sin(np.pi*x)**2); out=np.zeros(len(t))
    # sweep bandpass by chunks
    ch=512
    for i in range(0,len(t),ch):
        c=x[min(i,len(x)-1)]; fc=300+5000*(c if not rev else 1-c)
        out[i:i+ch]=bp(n[i:i+ch],max(80,fc*.5),min(18000,fc*1.6),1)
    return out*e*1.3
def impact(d=1.6,big=1.0):
    t=tt(d); k=kick(d,120,30)*1.2; n=lp(rng.standard_normal(len(t)),2500)*np.exp(-t*5)*.6
    boom=np.sin(2*np.pi*38*t)*np.exp(-t*2.2)*.8
    return np.tanh((k+n+boom)*1.4)*big
def riser(d,f0=200,f1=2400):
    t=tt(d); x=t/d; f=f0*(f1/f0)**x; ph=2*np.pi*np.cumsum(f)/SR
    s=(np.sign(np.sin(ph))*.3+np.sin(ph*1.01)*.5)*x**2
    n=hp(rng.standard_normal(len(t)),2000)*x**3*.5
    return lp(s,6000)*.5+n
def tick(f=2200,d=.035):
    t=tt(d); return np.sin(2*np.pi*f*t)*np.exp(-t*120)*.6
def click():
    t=tt(.08); n=rng.standard_normal(len(t)); return (bp(n,1500,6000)*np.exp(-t*90)+np.sin(2*np.pi*180*t)*np.exp(-t*40)*.6)
def chime(f,d=1.5):
    t=tt(d); return sum(np.sin(2*np.pi*f*m*t)*a for m,a in [(1,1),(2.01,.4),(3,.2)])*np.exp(-t*2.5)*.25
def beep(f,d=.12):
    t=tt(d); return np.sign(np.sin(2*np.pi*f*t))*.18*np.minimum(1,(d-t)/.01)



# ---------- MUSIC
BEAT=.6; BAR=2.4; T0=3.39
A,F,C,G=55.0,43.65,65.41,49.0
prog=[A,F,C,G]
chords={A:[220,261.63,329.63],F:[174.61,220,261.63],C:[196,261.63,329.63],G:[196,246.94,293.66]}
add(mus,pad(chords[A],3.39,900),0,0.8)
for bi in range(11):
    t0=T0+bi*BAR
    if t0>=DUR: break
    root=prog[bi%4]
    add(mus,pad(chords[root],BAR,2200),t0,0.9)
    for st,ln in [(0,.55),(.9,.25),(1.2,.55),(2.1,.25)]: add(mus,sub(root,ln),t0+st,1.0)
    for b in range(4):
        tb=t0+b*BEAT
        if b in(0,2): add(mus,kick(),tb,1.0)
        if b in(1,3): add(mus,clap(),tb,.55)
        for h in range(2): add(mus,hat(),tb+h*BEAT/2,.8,pan=.3)
        if b==3 and bi%2==1:
            for h in range(4): add(mus,hat(.04),tb+BEAT/2+h*BEAT/8,.6,pan=-.3)
    add(mus,kick(.3),t0+1.65,.6)
i2=int(24.48*SR); mus[i2:]=lp(mus[i2:].copy(),1800)*1.05

# ---------- SFX
add(sfx,impact(1.2,.8),0.0,.85); add(sfx,chime(880,1.0),0.0,.4)
add(sfx,whoosh(1.25),0.05,.7,pan=-.3); add(sfx,whoosh(1.25),0.1,.6,pan=.3); add(sfx,riser(1.25,150,1800),0.05,.45)
add(sfx,impact(2.0,1.2),1.30,1.0); add(sfx,chime(1318.5,1.6),1.30,.45)
for tc in [3.39,5.46,9.85,12.92,16.82,22.19,24.48]: add(sfx,whoosh(.6),tc-.35,.5,pan=.25)
for i,tc in enumerate([3.43,3.92,4.66]):
    add(sfx,kick(.5,120,40),tc+.3,.7); add(sfx,click(),tc+.3,.5); add(sfx,chime(1046.5*2**(i*4/12),.8),tc+.3,.35)
add(sfx,chime(1318.5,.9),5.9,.45)
for i in range(4): add(sfx,tick(1600+i*220),7.1+i*.45,.55,pan=(i%2-.5)*.6); add(sfx,click(),7.1+i*.45,.3)
add(sfx,whoosh(.5),11.1,.5); add(sfx,kick(.5,110,40),11.55,.7); add(sfx,chime(1568,1.0),11.55,.45)
add(sfx,chime(1318.5,.9),13.75,.45)
add(sfx,whoosh(.5),15.75,.5); add(sfx,kick(.5,110,40),16.15,.6)
for i in range(10): add(sfx,tick(2600+(i%3)*300,.02),15.9+i*.085,.35,pan=(i%2-.5)*.4)
add(sfx,riser(1.3,300,1800),16.82,.35)
add(sfx,impact(1.2,.9),18.15,.7); add(sfx,chime(1318.5,1.0),18.15,.4)
add(sfx,chime(1760,1.2),19.2,.5)
for i in range(8): add(sfx,tick(2200+i*120,.03),19.3+i*.12,.3,pan=(i%2-.5)*.6)
add(sfx,chime(2093,1.2),21.0,.5); add(sfx,chime(1568,1.2),21.02,.35)
add(sfx,click(),22.25,.5); add(sfx,chime(1046.5,1.0),22.3,.35)
for i,tc in enumerate([24.6,24.78,24.96]): add(sfx,chime(880*2**(i*4/12),1.0),tc,.45)
add(sfx,impact(1.0,.6),25.99,.6); add(sfx,chime(1568,1.0),26.0,.4)

mix=mus*0.55+sfx*0.8
mix=np.tanh(mix*1.1); mix/=np.max(np.abs(mix))/0.89
mix[-1300:]*=np.linspace(1,0,1300)[:,None]
wavfile.write('music_sfx.wav',SR,(mix*32767).astype(np.int16)); print('ok')
