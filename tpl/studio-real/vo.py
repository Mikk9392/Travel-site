import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/work/tts/kokoro.onnx','/home/claude/work/tts/voices.bin')
L=["ChatGPT now texts YOU. Before you even ask.",
"It's called dots.",
"An AI agent with its own computer. It keeps working, even when the app is closed.",
"It can flag a bill that suddenly went up,",
"find apartments under your budget,",
"and catch when your plans clash.",
"The catch? You need ChatGPT Plus. Twenty dollars a month, and you have to be eighteen.",
"It asks before it acts. My take? Useful, but keep approvals on.",
"Would you let an AI text you first? Comment yes or no."]
out=[]
for i,l in enumerate(L):
  a,sr=k.create(l,voice='am_michael',speed=1.25,lang='en-us')
  thr=0.01*np.max(np.abs(a));nz=np.where(np.abs(a)>thr)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
  sf.write(f'l{i}.wav',a,sr);out.append(round(len(a)/sr,2))
print(out,sum(out))
json.dump(out,open('durs.json','w'))
