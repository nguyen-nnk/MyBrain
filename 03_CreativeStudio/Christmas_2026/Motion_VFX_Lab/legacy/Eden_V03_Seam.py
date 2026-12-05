import cv2 as cv, numpy as np, subprocess, sys, importlib.util
from pathlib import Path
root=Path(__file__).resolve().parent
sys.argv=['renderer',str(root/'Eden_V02'),'unused','--preview']; code=(root/'Eden_V03_Render.py').read_text().split('if PRE:')[0];ns={};exec(code,ns)
a=ns['render'](0).astype(np.int16); b=ns['render'](479/480).astype(np.int16)
source=str(root/'Eden_V03_Living_Garden_FINAL.mp4');out=str(root/'Eden_V03_Loop_20s.mp4');cap=cv.VideoCapture(source);ok,f=cap.read();assert ok;cap.set(cv.CAP_PROP_POS_FRAMES,479);ok,l=cap.read();assert ok;cap.release()
corr=np.clip(f.astype(np.int16)-a-l.astype(np.int16)+b,-20,20).astype(np.float32)
cap=cv.VideoCapture(source);cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1440x960','-r','24','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','12','-g','48','-pix_fmt','yuv420p','-threads','3','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out];enc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(480):
 ok,im=cap.read();assert ok
 if i>=456:
  u=(i-456)/23;u=u*u*(3-2*u);im=np.clip(im.astype(np.float32)+corr*u,0,255).astype(np.uint8)
 enc.stdin.write(im.tobytes())
enc.stdin.close();assert enc.wait()==0;cap.release();print('done')