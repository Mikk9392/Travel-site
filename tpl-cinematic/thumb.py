import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8777'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OV="""['cap','sub','cta','handle','fade'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.visibility='hidden'});
const d=document.createElement('div');d.style.cssText="position:absolute;left:0;right:0;top:330px;text-align:center;font-family:SF;font-weight:500;color:#fffaf2;text-transform:uppercase;letter-spacing:-1px;text-shadow:0 2px 30px rgba(20,12,6,.55)";
d.innerHTML='<div style="font-size:120px;line-height:1">Your hum</div><div style="font-size:66px;margin:18px 0 10px;font-family:AF;font-weight:600;letter-spacing:6px">INTO A</div><div style="font-size:138px;line-height:1;font-style:italic;color:#ffe2b8">full song?</div>';
document.getElementById('ui').appendChild(d);"""
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1.5)
  pg.add_init_script('window.SHOTS=null;')
  pg.goto('http://localhost:8777/index.html');pg.wait_for_function('window.ready===true',timeout=300000)
  pg.evaluate('renderAt(32.4)');pg.evaluate(OV);pg.evaluate('renderAt(32.4)')
  pg.screenshot(path='thumb_raw.jpg',type='jpeg',quality=94);b.close()
srv.kill()
from PIL import Image;Image.open('thumb_raw.jpg').resize((1080,1920),Image.LANCZOS).save('thumb_vertical.jpg',quality=92)
