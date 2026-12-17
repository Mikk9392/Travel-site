import sys,subprocess,time
from playwright.sync_api import sync_playwright
ts=[float(x) for x in sys.argv[1:]]
srv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
    pg.on('console',lambda m:print('CONSOLE',m.text) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_function('window.ready===true',timeout=60000)
    for t in ts:
      t0=time.time();pg.evaluate(f'renderAt({t})');pg.screenshot(path=f'f_{t:05.2f}.jpg',type='jpeg',quality=85);print(t,round(time.time()-t0,2))
    b.close()
finally: srv.kill()
