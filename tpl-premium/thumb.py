import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OV="""
['cap','src','cta','handle','grain'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.visibility='hidden'});
const d=document.createElement('div');d.className='cap';d.style.cssText='left:0;width:1080px;top:330px;text-align:center;font-size:150px;line-height:1.05;transform:none';
d.innerHTML='<span class="k">FREE AI</span><div style="font-size:112px;white-space:nowrap;margin-top:10px">FOR STUDENTS</div><div style="margin-top:14px;font-size:124px;white-space:nowrap">WHICH ONE?</div>';
document.getElementById('ui').appendChild(d);
"""
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
  pg.goto('http://localhost:8766/index.html');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.evaluate('renderAt(4.95)');pg.evaluate(OV);pg.evaluate('renderAt(4.95)')
  pg.screenshot(path='thumb_vertical.jpg',type='jpeg',quality=92)
  b.close()
srv.kill()
