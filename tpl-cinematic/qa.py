# python3 qa.py final.mp4 t1 t2 ...   -> qa/sheetN.jpg (14 labelled frames per sheet). Look at EVERY sheet.
import sys,subprocess,os,glob
from PIL import Image,ImageDraw
f=sys.argv[1];T=sys.argv[2:];os.makedirs('qa',exist_ok=True);[os.remove(x) for x in glob.glob('qa/*')]
for i,t in enumerate(T):subprocess.run(['ffmpeg','-loglevel','error','-ss',t,'-i',f,'-frames:v','1','-vf','scale=360:640',f'qa/q_{i:03d}.jpg'])
fs=sorted(glob.glob('qa/q_*.jpg'))
for s in range(0,len(fs),14):
  o=Image.new('RGB',(360*7,640*2),'white');d=ImageDraw.Draw(o)
  for j,p in enumerate(fs[s:s+14]):
    x,y=(j%7)*360,(j//7)*640;o.paste(Image.open(p),(x,y));d.rectangle([x,y,x+70,y+26],fill='red');d.text((x+5,y+5),T[s+j],fill='white')
  o.save(f'qa/sheet{s//14}.jpg',quality=85)
print(sorted(glob.glob('qa/sheet*')))
