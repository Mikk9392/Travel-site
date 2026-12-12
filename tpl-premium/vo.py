import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin')
L=["This free AI deal for students dies in nineteen days.",
"Gemini. ChatGPT. Perplexity.",
"Gemini: a free year of AI Pro for US college students. Claim by December thirty-first.",
"ChatGPT: a hundred bucks in Codex credits. US and Canada only.",
"Perplexity Education Pro: ten bucks a month, not twenty. That's half off.",
"The twist? Gemini wants your card. After the year, it's nineteen ninety-nine a month.",
"My take? Free is only free if you remember to cancel.",
"Comment one, two, or three."]
out=[]
for i,l in enumerate(L):
  a,sr=k.create(l,voice='am_michael',speed=1.25,lang='en-us')
  thr=0.01*np.max(np.abs(a));nz=np.where(np.abs(a)>thr)[0];a=a[max(0,nz[0]-240):nz[-1]+1200]
  sf.write(f'l{i}.wav',a,sr);out.append(round(len(a)/sr,2))
print(out,sum(out))
json.dump(out,open('durs.json','w'))
