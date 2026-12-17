import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OV="""
['cap','src','cta','handle','grain','n0','u0','stat','isl','menu','tip'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.visibility='hidden'});
const d=document.createElement('div');d.className='cap';d.style.cssText='left:0;width:1080px;top:285px;text-align:center;font-size:150px;line-height:1.05;transform:none';
d.innerHTML='<div style="font-size:100px;white-space:nowrap">TURN YOUR HUM</div><div style="margin-top:10px;font-size:112px;white-space:nowrap">INTO A</div><span class="k" style="font-size:140px;white-space:nowrap">FULL SONG?</span>';
document.getElementById('ui').appendChild(d);
"""
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
  pg.goto('http://localhost:8766/index.html');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.evaluate('renderAt(20.6)');pg.evaluate('window.thumbMode=true');pg.evaluate(OV);pg.evaluate('renderAt(20.6)')
  pg.screenshot(path='thumb_vertical.jpg',type='jpeg',quality=92)
  b.close()
srv.kill()
