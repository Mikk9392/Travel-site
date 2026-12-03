import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OV="""
const ui=document.getElementById('ui');[...ui.children].forEach(e=>e.style.display='none');
const d=document.createElement('div');d.innerHTML=`
<div style="position:absolute;left:0;right:0;top:250px;text-align:center;font-family:M;font-weight:900;color:#fff;text-transform:uppercase;letter-spacing:-4px;line-height:.92;-webkit-text-stroke:16px #000;paint-order:stroke fill;text-shadow:0 14px 0 rgba(0,0,0,.6)">
 <div style="font-size:150px">WHICH</div>
 <div style="font-size:250px;color:#ffd23a;transform:rotate(-3deg)">$20 AI</div>
 <div style="font-size:132px">SHOULD YOU</div>
 <div style="font-size:200px;color:#2fe39a">BUY?</div></div>
`;
document.body.appendChild(d);
"""
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page(viewport={'width':1080,'height':1920})
  pg.goto('http://localhost:8765/index.html');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.evaluate('renderAt(4.82)');pg.evaluate(OV)
  pg.evaluate("""renderer.domElement""") if False else None
  pg.screenshot(path='thumb_vertical.jpg',type='jpeg',quality=92)
  b.close()
srv.kill()
