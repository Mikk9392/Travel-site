import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/work/tts/kokoro.onnx','/home/claude/work/tts/voices.bin')
L=["One AI coding tool costs DOUBLE the other. Which one is worth it?",
"Cursor. GitHub Copilot. Claude Code.",
"Copilot Pro is ten dollars, and it works in VS Code, JetBrains, and more.",
"Cursor Pro is twenty, but it's a whole AI-first editor.",
"Claude Code? It comes with Claude Pro for twenty a month, right in your terminal.",
"And the twist? Copilot has a free plan. Two thousand code completions a month, for zero dollars.",
"My take? Start free. Pay when you hit the limit.",
"So, which one would YOU code with?",
"Comment one, two, or three."]
out=[]
for i,l in enumerate(L):
  a,sr=k.create(l,voice='am_michael',speed=1.25,lang='en-us')
  thr=0.01*np.max(np.abs(a));nz=np.where(np.abs(a)>thr)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
  sf.write(f'l{i}.wav',a,sr);out.append(round(len(a)/sr,2))
print(out,sum(out))
json.dump(out,open('durs.json','w'))
