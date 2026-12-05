"""Compensate the decoded H.264 endpoint residual while retaining render motion."""
import cv2 as cv,numpy as np,sys,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
src=root/'Eden_V051_Living_Garden.mp4';out=root/'Eden_V051_LED_Loop_16s.mp4'
sys.argv=['renderer',str(root/'Eden_V05_1'),str(root/'unused.mp4'),'--preview'];ns={};exec((root/'Eden_V051_Render.py').read_text().split('if PRE:')[0],ns)
a=ns['render'](0).astype(np.int16);b=ns['render'](399/400).astype(np.int16)
c=cv.VideoCapture(str(src));ok,f=c.read();assert ok;c.set(cv.CAP_PROP_POS_FRAMES,399);ok,l=c.read();assert ok;c.release()
print('raw next seam',np.abs(a-b).mean(),'decoded seam',np.abs(f.astype(np.int16)-l.astype(np.int16)).mean(),flush=True)
corr=np.clip(f.astype(np.int16)-a-l.astype(np.int16)+b,-18,18).astype(np.float32)
c=cv.VideoCapture(str(src));cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1280','-r','25','-i','-','-an','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','veryfast','-crf','12','-g','50','-pix_fmt','yuv420p','-threads','3','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)];p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(400):
 ok,im=c.read();assert ok
 if i>=376:
  u=(i-376)/23;u=u*u*(3-2*u);im=np.clip(im.astype(np.float32)+corr*u,0,255).astype(np.uint8)
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0;c.release();print('complete',flush=True)