# Full render: python3 render.py            Partial re-render (QA fix): START=12.0 END=16.5 python3 render.py  -> patch.mp4, then python3 splice.py 12.0
import subprocess,time,os,json
from playwright.sync_api import sync_playwright
FPS=30;DUR=json.load(open('timing.json'))['dur'];DPR=float(os.environ.get('DPR','1.5'))
S=int(float(os.environ.get('START','0'))*FPS);E=int(float(os.environ.get('END',str(DUR)))*FPS);E=min(E,int(DUR*FPS))
out='video_tmp.mp4' if S==0 and E==int(DUR*FPS) else 'patch_tmp.mp4'
srv=subprocess.Popen(['python3','-m','http.server','8776'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-r','30',out],stdin=subprocess.PIPE)
t0=time.time()
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=DPR)
  pg.add_init_script('window.SHOTS=null;')
  pg.goto('http://localhost:8776/index.html');pg.wait_for_function('window.ready===true',timeout=300000)
  for i in range(S,E):
    pg.evaluate(f'renderAt({i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=95))
    if (i-S)%60==0:print(i,round(time.time()-t0),flush=True)
  b.close()
ff.stdin.close();rc=ff.wait();srv.kill()
if rc==0:
  os.replace(out,'video_noaudio.mp4' if out=='video_tmp.mp4' else 'patch.mp4');print('DONE',round(time.time()-t0))
