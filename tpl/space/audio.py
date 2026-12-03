import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; DUR=24.0; N=int(SR*DUR)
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

# ---------- MUSIC (100 BPM, bar=2.4s, starts at 2.4 drop; intro pad)
BEAT=.6; BAR=2.4
A,F,C,G=55.0,43.65,65.41,49.0
prog=[A,F,C,G]
chords={A:[220,261.63,329.63],F:[174.61,220,261.63],C:[196,261.63,329.63],G:[196,246.94,293.66]}
add(mus,pad(chords[A],2.4,900),0,0.8)
for bi in range(9):
    t0=2.4+bi*BAR
    if t0>=DUR: break
    root=prog[bi%4]
    add(mus,pad(chords[root],BAR,2200 if bi<6 else 1400),t0,0.9)
    # bass pattern
    for st,ln in [(0,.55),(.9,.25),(1.2,.55),(2.1,.25)]:
        add(mus,sub(root,ln),t0+st,1.0)
    for b in range(4):
        tb=t0+b*BEAT
        if b in(0,2): add(mus,kick(),tb,1.0)
        if b in(1,3): add(mus,clap(),tb,.55)
        for h in range(2): add(mus,hat(),tb+h*BEAT/2,.8,pan=.3)
        if b==3 and bi%2==1:
            for h in range(4): add(mus,hat(.04),tb+BEAT/2+h*BEAT/8,.6,pan=-.3)
    add(mus,kick(.3),t0+1.65,.6)
# tension section 18.4-21.4: lowpass music
i0,i1=int(18.4*SR),int(21.4*SR)
mus[i0:i1]=lp(mus[i0:i1],500,2)*1.4
# small fades at edges of section
for i,(a,b) in enumerate([(i0-2000,i0),(i1,i1+2000)]): pass
# outro filter sweep 21.4-24
i2=int(21.4*SR); seg=mus[i2:].copy()
mus[i2:]=lp(seg,1600)*1.1

# ---------- SFX
add(sfx,impact(1.4,1.0),0.0,.9)
add(sfx,chime(880,1.2),0.0,.5)
add(sfx,whoosh(1.65),0.05,.7,pan=-.2)
add(sfx,riser(1.65,150,1800),0.05,.45)
add(sfx,whoosh(.35,True),1.38,.5)
add(sfx,impact(2.0,1.2),1.72,1.0)
add(sfx,chime(1318.5,1.8),1.72,.5)
for tcut in [2.4,5.6,8.2,11.2,15.0,18.4,21.4]:
    add(sfx,whoosh(.6),tcut-.35,.55,pan=.25)
# LED counting ticks (2.9-5.0, ease-out)
for i in range(24):
    x=i/23; tt_=2.9+2.1*(1-(1-x)**(1/3)) if False else 2.9+2.1*(1-np.cbrt(1-x))
    add(sfx,tick(1600+i*40),tt_,.55,pan=(i%2-.5)*.6)
add(sfx,chime(1760,.8),5.0,.5)
# shrink: pitch-down sweep + thud
t=tt(1.0); f=900*np.exp(-t*3); add(sfx,np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.5)*.25,6.5,1)
add(sfx,kick(.6,110,35),7.0,.9); add(sfx,click(),7.0,.5)
# rocket rumble
t=tt(2.6); n=lp(rng.standard_normal(len(t)),300,4); e=np.minimum(1,t/.4)*np.minimum(1,(2.6-t)/.5)
add(sfx,np.tanh(n*3)*e*.55,8.7,1)
add(sfx,lp(rng.standard_normal(len(t)),1500)*e*.18,8.7,1)
add(sfx,impact(1.0,.6),8.7,.6)
# wing unfold clicks
for k,tc in enumerate([11.6,11.95,12.3,12.65]): add(sfx,click(),tc,.8,pan=(-1)**k*.5)
add(sfx,chime(1046.5,1.6),13.55,.6); add(sfx,chime(1568,1.6),13.6,.4)
# counter ticks accelerating 15.6-17.9
ts=[15.6+2.3*(1-(1-x)**2) for x in np.linspace(0,1,34)]
for i,tc in enumerate(ts): add(sfx,tick(1200+i*45,.03),tc,.45,pan=(i%2-.5)*.5)
add(sfx,impact(1.6,1.0),17.9,.9); add(sfx,chime(1760,1.4),17.9,.45)
# geiger + glitch + alarm
for k in range(260):
    tc=18.6+rng.random()*2.8;
    if tc<21.3: add(sfx,click()[:600]*(.4+.6*(tc>19.0)),tc,.35,pan=rng.uniform(-.8,.8))
for tc in np.arange(19.0,21.3,.5):
    add(sfx,beep(988),tc,1); add(sfx,beep(784),tc+.15,1)
for tc in [19.0,19.45,20.0,20.85]:
    t=tt(.12); add(sfx,bp(rng.standard_normal(len(t)),400,3000)*.5,tc,1)
add(sfx,impact(1.0,.7),19.0,.6)
# outro riser into loop
add(sfx,riser(2.6,120,2600),21.4,.5)
add(sfx,whoosh(.9),23.1,.7)

mix=mus*0.55+sfx*0.8
mix=np.tanh(mix*1.1)
mix/=np.max(np.abs(mix))/0.89
# tiny fade-out last 30ms to avoid click
mix[-1300:]*=np.linspace(1,0,1300)[:,None]
wavfile.write('music_sfx.wav',SR,(mix*32767).astype(np.int16))
wavfile.write('music_only.wav',SR,(np.tanh(mus*0.6)/1.2*32767).astype(np.int16))
print('ok',mix.shape)
