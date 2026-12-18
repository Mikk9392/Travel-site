import subprocess,time,os,sys
from playwright.sync_api import sync_playwright
FPS=30;DUR=34.56;N=int(DUR*FPS);DPR=float(os.environ.get('DPR','1.5'))
srv=subprocess.Popen(['python3','-m','http.server','8776'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-r','30','video_tmp.mp4'],stdin=subprocess.PIPE)
t0=time.time()
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=DPR)
  pg.add_init_script('window.SHOTS=null;')
  pg.goto('http://localhost:8776/index.html');pg.wait_for_function('window.ready===true',timeout=300000)
  for i in range(N):
    pg.evaluate(f'renderAt({i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=95))
    if i%60==0:print(i,round(time.time()-t0),flush=True)
  b.close()
ff.stdin.close();rc=ff.wait();srv.kill()
if rc==0: os.replace('video_tmp.mp4','video_noaudio.mp4');print('DONE',round(time.time()-t0))
