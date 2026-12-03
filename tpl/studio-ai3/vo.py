import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin')
L=["You might be paying twenty dollars a month, for the WRONG AI.",
"ChatGPT. Claude. Gemini. All about twenty bucks.",
"But Google's AI Pro throws in five terabytes of storage.",
"Claude Pro includes Claude Code, and drops to seventeen a month if you pay yearly.",
"ChatGPT Plus? Thinking models, deep research, and scheduled tasks.",
"And the twist? Google AI Plus is just four ninety-nine. ChatGPT Go is eight, but it's testing ads.",
"So, which one would YOU pay for?",
"Comment one, two, or three."]
out=[]
for i,l in enumerate(L):
  a,sr=k.create(l,voice='am_michael',speed=1.25,lang='en-us')
  thr=0.01*np.max(np.abs(a));nz=np.where(np.abs(a)>thr)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
  sf.write(f'l{i}.wav',a,sr);out.append(round(len(a)/sr,2))
print(out,sum(out))
json.dump(out,open('durs.json','w'))
