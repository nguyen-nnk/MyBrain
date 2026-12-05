import cv2 as cv, numpy as np, subprocess, sys
p='/mnt/data/Eden_Alive_Render.py';s=open(p).read().split('if PRE:')[0];sys.argv=[p,'/mnt/data/Eden_V02'];ns={};exec(s,ns);render=ns['render'];raw0=render(0).astype(np.int16);rawlast=render(383/384).astype(np.int16)
source='/mnt/data/Eden_Alive_16s.mp4';out='/mnt/data/Eden_Alive_Loop_16s.mp4';c=cv.VideoCapture(source);ok,first=c.read();assert ok;c.set(cv.CAP_PROP_POS_FRAMES,383);ok,last=c.read();assert ok;c.release()
# Codec residual correction, smoothly ramped only at the tail; retains the raw frame-to-frame physical motion.
correction=np.clip(first.astype(np.int16)-raw0-last.astype(np.int16)+rawlast,-14,14).astype(np.float32)
c=cv.VideoCapture(source);cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1280','-r','24','-i','-','-an','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','veryfast','-crf','13','-g','48','-pix_fmt','yuv420p','-threads','3','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out];enc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(384):
 ok,im=c.read();assert ok
 if i>=368:
  a=(i-368)/15; a=a*a*(3-2*a); im=np.clip(im.astype(np.float32)+correction*a,0,255).astype(np.uint8)
 enc.stdin.write(im.tobytes())
enc.stdin.close();assert enc.wait()==0;c.release();print('finished',flush=True)