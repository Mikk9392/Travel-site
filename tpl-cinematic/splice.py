# python3 splice.py <start_seconds>  : replaces frames of video_noaudio.mp4 from start with patch.mp4 (same length as the patch)
import sys,subprocess,json
FPS=30;s=round(float(sys.argv[1])*FPS)/FPS
pd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','patch.mp4']).decode())
e=s+pd
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','video_noaudio.mp4','-i','patch.mp4','-filter_complex',
 f"[0:v]trim=0:{s},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:v]trim={e},setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1[v]",
 '-map','[v]','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-r','30','spliced.mp4'],check=True)
import os;os.replace('spliced.mp4','video_noaudio.mp4');print('spliced',s,e)
