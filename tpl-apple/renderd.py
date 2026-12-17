import subprocess,time,sys
from playwright.sync_api import sync_playwright
page,DUR,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];FPS=30
srv=subprocess.Popen(['python3','-m','http.server','8772'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',out],stdin=subprocess.PIPE)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
  pg.goto(f'http://localhost:8772/{page}');pg.wait_for_function('window.ready===true',timeout=60000)
  for i in range(int(DUR*FPS)): pg.evaluate(f'renderAt({i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=95))
  b.close()
ff.stdin.close();ff.wait();srv.kill();print('DONE')
