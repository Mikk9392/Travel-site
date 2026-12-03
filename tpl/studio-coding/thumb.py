import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OV="""
const ui=document.getElementById('ui');[...ui.children].forEach(e=>e.style.display='none');
const d=document.createElement('div');d.innerHTML=`
<div style="position:absolute;left:0;right:0;top:150px;text-align:center;font-family:M;font-weight:900;color:#fff;text-transform:uppercase;letter-spacing:-4px;line-height:.92;-webkit-text-stroke:16px #000;paint-order:stroke fill;text-shadow:0 14px 0 rgba(0,0,0,.6)">
 <div style="font-size:150px">WHICH AI</div>
 <div style="font-size:136px;color:#38bdf8">CODING TOOL?</div>
 <div style="font-size:210px;transform:rotate(-3deg);margin-top:16px"><span style="color:#c084fc">$10</span> <span style="font-size:120px">OR</span> <span style="color:#ffd23a">$20</span></div></div>
`;
document.body.appendChild(d);
"""
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page(viewport={'width':1080,'height':1920})
  pg.goto('http://localhost:8765/index.html');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.evaluate('renderAt(5.3)');pg.evaluate(OV)
  pg.evaluate("""renderer.domElement""") if False else None
  pg.screenshot(path='thumb_vertical.jpg',type='jpeg',quality=92)
  b.close()
srv.kill()
