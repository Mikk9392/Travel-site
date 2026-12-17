import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; DUR=25.1; N=int(SR*DUR)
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
BEAT=.6; BAR=2.4; T0=2.5
A,F,C,G=55.0,43.65,65.41,49.0
prog=[A,F,C,G]
chords={A:[220,261.63,329.63],F:[174.61,220,261.63],C:[196,261.63,329.63],G:[196,246.94,293.66]}
add(mus,pad(chords[A],2.5,900),0,0.8)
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
i2=int(22.4*SR); mus[i2:]=lp(mus[i2:].copy(),1800)*1.05

# ---------- SFX: real recorded effects (Mixkit free SFX, assets/sfx) + soft synth accents
import soundfile as _sf
def S(id,maxd=None):
    x,_=_sf.read(f'assets/sfx/{id}.wav');x=x if x.ndim==2 else np.stack([x,x],1)
    if maxd: n=int(maxd*SR);x=x[:n].copy();x[-2000:]*=np.linspace(1,0,2000)[:,None]
    return x/np.max(np.abs(x))
add(sfx,S(2152),0.0,.8); add(sfx,chime(880,1.0),0.0,.25)
add(sfx,S(1489,1.2),0.32,.45); add(sfx,S(1485),0.95,.35)
add(sfx,S(2152),1.15,.9); add(sfx,chime(1318.5,1.4),1.15,.3)
add(sfx,S(1485),1.95,.35); add(sfx,S(2356),2.34,.6)
for tc in [2.5,4.58,6.3,8.32,10.7,11.84,13.7,15.12,17.2,19.25,22.4]: add(sfx,S(1485),tc-.3,.5)
add(sfx,S(2152),2.92,.7); add(sfx,chime(1046.5,.9),2.95,.25); add(sfx,S(2356),3.15,.4)
for i in range(6): add(sfx,chime(1046.5*2**([0,4,7,12,7,4][i]/12),.6),3.25+i*.09,.14)
add(sfx,S(2356),4.62,.5); add(sfx,S(2356),5.0,.35)
for i in range(4): add(sfx,chime(659.3*2**(i*2/12),.9),4.75+i*.32,.12)
add(sfx,S(1489,.8),6.7,.45); add(sfx,S(2356),7.2,.3)
for i in range(12): add(sfx,tick(1800+i*90,.025),7.0+i*.11,.22,pan=.4)
add(sfx,chime(2093,1.0),8.3,.3)
add(sfx,S(2356),8.36,.5); add(sfx,S(2354),8.55,.35); add(sfx,S(2356),9.6,.35)
add(sfx,S(1489,.8),9.5,.45); add(sfx,S(2152),10.3,.5); add(sfx,chime(1568,1.0),10.32,.22)
add(sfx,S(2356),10.8,.35)
add(sfx,S(2356),11.88,.5); add(sfx,S(2152),12.8,.55); add(sfx,chime(1760,1.0),12.82,.25); add(sfx,S(2354),13.8,.35); add(sfx,S(2356),14.2,.35)
add(sfx,S(1489,.8),15.25,.4); add(sfx,S(2152),15.75,.6)
for i in range(3): add(sfx,S(1485),16.0+i*1.3,.12)
add(sfx,S(2356),16.8,.35); add(sfx,S(2356),18.0,.35); add(sfx,chime(2093,1.0),18.0,.22)
add(sfx,S(2354),19.8,.35); add(sfx,S(2356),21.0,.35)
for i,tc in enumerate([22.5,22.68,22.86]): add(sfx,chime(880*2**(i*4/12),1.0),tc,.3); add(sfx,S(2356),tc,.3)
add(sfx,S(2356),23.45,.45); add(sfx,S(1489,.8),24.5,.45)


# Apple motion system: presses, toggles, morphs, checkmarks
for tp in [0.3,9.47,18.12,24.1]: add(sfx,click(),tp,.35); add(sfx,tick(3200,.03),tp+.02,.25)
for tp in [12.95,21.45]: add(sfx,click(),tp,.3); add(sfx,chime(1318.5,.5),tp+.1,.12)
for tp in [4.6,5.0,6.3,7.15,8.32,9.35,10.7,11.84,12.6,13.7,14.2,15.12,16.75,17.95,18.25,18.95,19.25,19.7,20.95]: add(sfx,tick(2600,.03),tp,.18,pan=-.2)
for tp in [10.85,13.85,19.1]: add(sfx,chime(1568,.8),tp,.2); add(sfx,chime(2093,.6),tp+.08,.14)
for i in range(10): add(sfx,tick(1500+i*120,.02),7.3+i*.095,.15,pan=.3)
add(sfx,S(1489,.9),2.3,.35)
mix=mus*0.55+sfx*0.8
mix=np.tanh(mix*1.1); mix/=np.max(np.abs(mix))/0.89
mix[-1300:]*=np.linspace(1,0,1300)[:,None]
wavfile.write('music_sfx.wav',SR,(mix*32767).astype(np.int16)); print('ok')
