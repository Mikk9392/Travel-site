import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=44100;DUR=34.56;N=int(SR*DUR);rng=np.random.default_rng(5)
mus=np.zeros((N,2));sfx=np.zeros((N,2))
tt=lambda d:np.arange(int(SR*d))/SR
def lp(x,f):return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,f):return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x,axis=0)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x,axis=0)
def add(buf,sig,t,g=1.,pan=0.):
  i=int(t*SR)
  if i>=N:return
  if sig.ndim==1:sig=np.stack([sig*np.sqrt((1-pan)/2),sig*np.sqrt((1+pan)/2)],1)*1.41
  j=min(N,i+len(sig));buf[i:j]+=sig[:j-i]*g
mid=lambda m:440*2**((m-69)/12)
def piano(m,d=2.4,v=1.):
  t=tt(d);f=mid(m);s=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*a*np.exp(-t*(1.2+k*.9)) for k,a in [(1,1),(2,.45),(3,.22),(4,.12),(5,.06)])
  s*=np.minimum(1,t/.004);return lp(s*.28*v,5200)
def pluck(m,d=2.2,v=1.):  # Karplus-Strong guitar
  f=mid(m);n=int(SR/f);buf=rng.uniform(-1,1,n)*v;out=np.zeros(int(SR*d))
  for i in range(len(out)):out[i]=buf[i%n];buf[i%n]=.4985*(buf[i%n]+buf[(i+1)%n])
  return lp(out*.5,4500)
def pad(ms,d):
  t=tt(d);s=np.zeros(len(t))
  for m in ms:
    for dt in(-.07,0,.06):s+=np.sin(2*np.pi*mid(m)*2**(dt/12)*t+rng.random()*6)
  e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return lp(s/len(ms)/3*e*.22,2200)
def kick(v=1.):t=tt(.4);f=45+90*np.exp(-t*30);return np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8))*.55*v
def hat():t=tt(.08);return hp(rng.standard_normal(len(t)),8000)*np.exp(-t*60)*.08
def shaker():t=tt(.12);return bp(rng.standard_normal(len(t)),4000,9000)*np.sin(np.pi*t/.12)*.06
def whoosh(d=1.6,g=1.):
  t=tt(d);n=rng.standard_normal(len(t));x=t/d;out=np.zeros(len(t));ch=1024
  for i in range(0,len(t),ch):c=x[min(i,len(x)-1)];fc=250+2200*np.sin(np.pi*c);out[i:i+ch]=bp(n[i:i+ch],fc*.6,fc*1.5)
  return out*np.sin(np.pi*x)**2*.22*g
def tick():t=tt(.05);return np.sin(2*np.pi*2400*t)*np.exp(-t*90)*.25
def chime(m,d=2.):t=tt(d);return sum(np.sin(2*np.pi*mid(m)*k*t)*a for k,a in[(1,1),(2.01,.35),(3.02,.15)])*np.exp(-t*2.2)*.14
# ---- music: Dmaj9 – Bm7 – Gmaj7 – Aadd9 (warm), 76 bpm feel
prog=[[62,66,69,73,76],[59,62,66,69,74],[55,59,62,66,71],[57,61,64,69,71]]
bar=3.15
for b in range(12):
  t0=b*bar-.2
  if t0>DUR:break
  ch=prog[b%4];add(mus,pad(ch,bar+1.3),max(0,t0),1.0)
  if t0>2.5:add(mus,piano(ch[0]-12,3.0,.55),t0,1);[add(mus,piano(m,2.6,.35),t0+.02*k,1,pan=(k-2)*.15) for k,m in enumerate(ch[1:4])]
# gentle pulse once the track "builds" (9 s) and fuller after 24 s
beat=.6
for k in range(int((DUR-9)/beat)):
  tb=9+k*beat
  if tb>33.2:break
  add(mus,kick(.6 if tb<24.8 else .8),tb,1)
  add(mus,hat(),tb+beat/2,1,pan=.3);add(mus,shaker(),tb+beat*.75,1,pan=-.3)
# ---- story sounds synced to picture
add(sfx,lp(rng.standard_normal(int(SR*1.6))*np.exp(-tt(1.6)*3)*.18,900),0,1)   # soft air swell at the cut-in
add(sfx,chime(81,2.5),0.02,.7)
hum=tt(2.2);add(sfx,np.sin(2*np.pi*mid(62)*hum+2*np.sin(2*np.pi*5*hum))*np.minimum(1,hum/.3)*np.minimum(1,(2.2-hum)/.5)*.05,1.35,1)  # the "hum" itself
for t,g in[(3.3,1),(6.3,.8),(7.2,.8),(10.9,.7),(15.4,.7),(19.8,.8),(25.2,1),(29.6,.8)]:add(sfx,whoosh(1.8,g),t-.6,1)
for k,m in enumerate([50,55,59,62,64,67]):add(sfx,pluck(m,2.4,.8),7.8+k*.035,1,pan=.4)   # riff strum
for k,m in enumerate([62,66,69,74]):add(sfx,pluck(m,1.6,.6),8.35+k*.11,1,pan=.4)
for k,m in enumerate([50,57,62,66,69]):add(sfx,pluck(m,2.4,.7),8.9+k*.03,1,pan=.4)
mel=[14,16,18,21,18,16,14,11,14,18,21,23,21,18,16,14]
wkeys=[0,2,4,5,7,9,11];
def keymidi(i):return 48+12*(i//7)+wkeys[i%7]
for n in range(16):
  t=11.4+n*.26
  if t>15.5:break
  add(sfx,piano(keymidi(mel[n]),1.4,.55),t+.03,1,pan=-.1)
add(sfx,tick(),17.02,1);add(sfx,chime(88,1.2),17.1,.5)      # toggle
for k in range(10):add(sfx,chime(93+(k%3)*2,.5),21.3+k*.2,.25,pan=-.5+k*.1)  # watermark sweep sparkle
add(sfx,chime(86,2.2),22.35,.8)                              # SynthID found
add(sfx,chime(74,3),30.6,.6);add(sfx,chime(78,3),30.7,.5)   # final settle
mix=mus*.7+sfx*.9;e=np.ones(N);e[int(33.0*SR):]=np.linspace(1,0,N-int(33.0*SR))**1.5;mix*=e[:,None]
mix/=np.max(np.abs(mix))/.89;sf.write('music_sfx.wav',mix,SR);print('ok')
