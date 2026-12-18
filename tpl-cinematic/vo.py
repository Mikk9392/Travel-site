# Voice FIRST: edit LINES, run -> l*.wav, vo.wav, timing.json (line starts + speech segments). Calm pacing with pauses (Mikkel liked this).
import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
LINES=["Google's new AI turns your humming into a full song.","It's called Lyria four, and it just dropped."]
GAP=.72;TAIL=2.6
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin');SR=24000;t=.25;starts=[];segs=[];full=[]
for i,l in enumerate(LINES):
  a,sr=k.create(l,voice='am_michael',speed=1.25,lang='en-us');thr=0.01*np.max(np.abs(a));nz=np.where(np.abs(a)>thr)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
  sf.write(f'l{i}.wav',a,sr);starts.append(round(t,2))
  w=int(.02*SR);e=np.array([np.sqrt(np.mean(a[j:j+w]**2)) for j in range(0,len(a)-w,w)]);on=e>0.015;s=None;gap=0;ss=[];last=0
  for j,v in enumerate(on):
    if v:
      if s is None:s=j*.02
      last=j*.02;gap=0
    elif s is not None:
      gap+=1
      if gap>5:ss.append((round(t+s,2),round(t+last+.02,2)));s=None
  if s is not None:ss.append((round(t+s,2),round(t+last,2)))
  segs.append(ss);full.append((t,a));t+=len(a)/SR+(GAP if i<len(LINES)-1 else 0)
DUR=round(t+TAIL,2);out=np.zeros(int(DUR*SR))
for st,a in full:i=int(st*SR);out[i:i+len(a)]+=a
sf.write('vo.wav',out/np.max(np.abs(out))*.95,SR);json.dump({'starts':starts,'segs':segs,'dur':DUR},open('timing.json','w'))
print('DUR',DUR,starts);[print(i,s) for i,s in enumerate(segs)]
