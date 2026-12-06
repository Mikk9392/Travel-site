import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OV="""
['cap','src','cta','ar','n0','n1','n2','u0','u1','u2','c3'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.visibility='hidden'});
const d=document.createElement('div');d.className='cap';d.style.cssText='left:0;width:1080px;top:300px;text-align:center;font-size:140px;line-height:1.0;transform:none';
d.innerHTML='CHATGPT NOW<div style="margin-top:30px;font-size:150px;white-space:nowrap"><span class="k">TEXTS YOU</span></div><div style="font-size:110px;margin-top:20px">FIRST</div>';
document.getElementById('ui').appendChild(d);
"""
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
  pg.goto('http://localhost:8766/index.html');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.evaluate('window.thumbMode=true;renderAt(1.25)');pg.evaluate(OV);pg.evaluate("['n0','n1','n2'].forEach(i=>document.getElementById(i).style.visibility='hidden')")
  pg.screenshot(path='thumb_vertical.jpg',type='jpeg',quality=92)
  b.close()
srv.kill()
