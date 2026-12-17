import sys,glob
from PIL import Image
fs=sorted(glob.glob('f_*.jpg'));ims=[Image.open(f).resize((360,640)) for f in fs]
o=Image.new('RGB',(360*len(ims),640));[o.paste(im,(i*360,0)) for i,im in enumerate(ims)];o.save('mont.jpg',quality=88)
