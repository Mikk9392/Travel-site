import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin')
L=["Google's new AI turns your humming into a full song.",
"It's called Lyria four, and it just dropped.",
"One: hum a tune or play a riff, and it builds a track up to five minutes long.",
"Two: rewrite just one verse, or swap one instrument. The rest stays.",
"Three: there's a free plan in Flow Music, if you're eighteen or older.",
"The twist? Every song carries a hidden AI watermark you can check in Gemini.",
"My take? Amazing for demos. Just be honest that it's AI.",
"Which would you try first? Comment one, two, or three."]
out=[]
for i,l in enumerate(L):
  a,sr=k.create(l,voice='am_michael',speed=1.25,lang='en-us')
  thr=0.01*np.max(np.abs(a));nz=np.where(np.abs(a)>thr)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
  sf.write(f'l{i}.wav',a,sr);out.append(round(len(a)/sr,2))
print(out,sum(out))
json.dump(out,open('durs.json','w'))
