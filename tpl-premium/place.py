import numpy as np,soundfile as sf,subprocess,json
SR=24000;starts=[];t=0.0;segs=[];full=[]
for i in range(8):
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'l{i}.wav','-af','atempo=1.1',f't{i}.wav']);a,_=sf.read(f't{i}.wav')
  starts.append(round(t,2));full.append((t,a))
  w=int(.02*SR);e=np.array([np.sqrt(np.mean(a[j:j+w]**2)) for j in range(0,len(a)-w,w)]);on=e>0.015
  s=None;gap=0;ss=[]
  for j,v in enumerate(on):
    if v:
      if s is None:s=j*.02
      last=j*.02;gap=0
    elif s is not None:
      gap+=1
      if gap>5:ss.append((round(t+s,2),round(t+last+.02,2)));s=None
  if s is not None:ss.append((round(t+s,2),round(t+last,2)))
  segs.append(ss);t+=len(a)/SR+0.08
DUR=round(t+0.25,2)
out=np.zeros(int(DUR*SR))
for st,a in full: i=int(st*SR);out[i:i+len(a)]+=a
sf.write('vo.wav',out/np.max(np.abs(out))*.95,SR)
print('DUR',DUR);print(starts)
for i,s in enumerate(segs):print(i,s)
json.dump({'starts':starts,'segs':segs,'dur':DUR},open('timing.json','w'))
