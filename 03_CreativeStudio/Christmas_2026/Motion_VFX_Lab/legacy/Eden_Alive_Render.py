#!/usr/bin/env python3
"""Eden Alive: deterministic periodic masked scene compositor. Requires numpy, opencv, scipy, ffmpeg.
Run: python Eden_Alive_Render.py /path/to/Eden_V02 output.mp4 [--preview]
All phases are integer harmonics of a 16-second loop. Uses V02 motion and visibility mattes on the original master.
"""
import os, sys, glob, math, subprocess, time
import numpy as np
import cv2 as cv
cv.setNumThreads(2)
ROOT=sys.argv[1] if len(sys.argv)>1 else '/mnt/data/Eden_V02'
OUT=sys.argv[2] if len(sys.argv)>2 else '/mnt/data/Eden_Alive_16s.mp4'
PRE='--preview' in sys.argv
W,H=1920,1280; FPS=24; SEC=16; N=FPS*SEC; TAU=2*np.pi
S=W/2048
rng=np.random.default_rng(3841)
def read(f,flag=cv.IMREAD_UNCHANGED):
    a=cv.imread(f,flag)
    if a is None: raise ValueError(f)
    return cv.resize(a,(W,H),interpolation=cv.INTER_AREA)
def matte(n):return read(os.path.join(ROOT,'04_Motion_Mattes',n+'.png'),0).astype(np.float32)/255
base=read(os.path.join(ROOT,'05_Preview','Composite_Static.png'),cv.IMREAD_COLOR)
original=read(os.path.join(ROOT,'Original.jpg'),cv.IMREAD_COLOR)
# Preserve exact master where the experimental composite has small edge defects.
base=original.copy()
# All maps at quarter resolution, evaluated in native image coordinates.
w,h=W//4,H//4
xx,yy=np.meshgrid(np.arange(w,dtype=np.float32)*4,np.arange(h,dtype=np.float32)*4); X=xx/W;Y=yy/H
fx,fy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def small(a):return cv.resize(a,(w,h),interpolation=cv.INTER_AREA)
def up(a):return cv.resize(a,(W,H),interpolation=cv.INTER_LINEAR)
def soft(a,s=1.1):return cv.GaussianBlur(a,(0,0),s)
def gauss(x,y,cx,cy,sx,sy):return np.exp(-.5*((x-cx)/sx)**2-.5*((y-cy)/sy)**2).astype(np.float32)
def smoothstep(a):a=np.clip(a,0,1);return a*a*(3-2*a)
# Wind weights: the matte itself encodes anchoring. Wind fields have spatial phase,
# varying amplitudes and independent leaf tremor, not rigid affine translations.
wind_names=['Canopy_Left_Wind','Canopy_Right_Wind','Shrubs_Wind','Foreground_Left_Plants_Wind','Foreground_Right_Plants_Wind','Foreground_Crown_Left','Foreground_Crown_Right']
weights=[soft(small(matte(n)),1.0) for n in wind_names]
# Restrict wind on midground shrub matte to green/red flower chroma, prevent moving rock banks.
bgr=small(original).astype(np.float32)/255;b,g,r=cv.split(bgr)
vegetation=smoothstep((g-b-.025)/.085)*smoothstep((g-r+.11)/.16)
flower=smoothstep((r-g-.015)/.12)*smoothstep((r-b-.08)/.13)
weights[2]*=soft(np.maximum(vegetation,flower),1.0)
# Ambient wind in far forest, lower amplitude than midground.
far=read(os.path.join(ROOT,'02_Visible_Masks','04_Far_Forest_Center.png'),0).astype(np.float32)/255
weights.append(soft(small(far),1.5)*vegetation*.55)
wind_amp=[9.2,10.8,6.1,12.0,12.2,6.0,6.0,3.1]
wind_phase=[.3,1.1,2.1,.75,1.8,0.1,2.4,3.1]
# Precompute harmonic basis arrays; modulation shared by wind gusts.
wx=[];wy=[]
for i,(m,a,p) in enumerate(zip(weights,wind_amp,wind_phase)):
    phase=TAU*(X*.92+Y*.38)+p
    for k,amp,phi in [(2,.68,phase),(3,.23,phase*1.5+1.3),(7,.09,phase*4.4-.7)]:
        wx.append((k,(m*a*amp*np.cos(phi)).astype(np.float32),(m*a*amp*np.sin(phi)).astype(np.float32)))
        wy.append((k,(m*a*amp*.27*np.cos(phi+1.15)).astype(np.float32),(m*a*amp*.27*np.sin(phi+1.15)).astype(np.float32)))
# Clouds: use sky/ cloud visibility masks, and move the observed cloud texture within
# that region. The V02 reconstructed cloud plate has halos; distance-to-occluder
# weighting protects the original mountain ridge and branches from those artifacts.
files=sorted(glob.glob(os.path.join(ROOT,'02_Visible_Masks','0[01]*.png')))
sky_union=np.maximum.reduce([read(f,0) for f in files]); sky_dist=cv.distanceTransform((sky_union>150).astype(np.uint8),cv.DIST_L2,5)
sky_weight=small(smoothstep(sky_dist/38))
# Broad cloud drift, with subtle shear and vertical billowing within sky only.
# Independent water flow patches. Texture is advected in two overlapping phases
# (cosine crossfade at reset); texture travels downstream rather than reversing.
class Water:
 def __init__(self,name,fall,rate,dist):
    a=matte(name); ys,xs=np.where(a>.01); pad=52
    self.x0=max(0,xs.min()-pad);self.x1=min(W,xs.max()+pad+1);self.y0=max(0,ys.min()-pad);self.y1=min(H,ys.max()+pad+1)
    self.sl=np.s_[self.y0:self.y1,self.x0:self.x1];self.m=a[self.sl];self.fall=fall; self.rate=rate;self.dist=dist*S
    self.src=base[self.sl].copy();self.x,self.y=np.meshgrid(np.arange(self.src.shape[1],dtype=np.float32),np.arange(self.src.shape[0],dtype=np.float32));self.gx=(self.x+self.x0)/W;self.gy=(self.y+self.y0)/H
    # Keep edges static. Restrict waterfalls to pale/cool streams, not dark rock columns.
    bb,gg,rr=cv.split(self.src.astype(np.float32)/255)
    if fall:
      lum=(bb+gg+rr)/3; cool=smoothstep((bb-rr+.055)/.12); pale=smoothstep((lum-.13)/.28)
      self.m*=soft(cool*pale,.8)
    self.m=soft(self.m,1.1)
    if not fall:
      inner=cv.distanceTransform((self.m>.35).astype(np.uint8),cv.DIST_L2,5)
      self.m*=smoothstep(inner/8)
    self.depth=np.clip((self.gy-.69)/.31,.08,1).astype(np.float32)
    # High frequency advection from original water texture with low-frequency lighting held stable.
    self.low=cv.GaussianBlur(self.src.astype(np.float32),(0,0),4 if fall else 6)
    self.tex=(self.src.astype(np.float32)-self.low)
    self.tex+=.045*(self.low-self.low.mean(axis=(0,1),keepdims=True))
    from scipy.ndimage import distance_transform_edt
    valid=self.m>.15
    if np.any(valid):
      _, idx=distance_transform_edt(~valid,return_indices=True)
      self.tex=self.tex[idx[0],idx[1]].copy()
    # Main stream curves towards left then out towards viewer; drift proportional to perspective.
    if fall:self.vx=np.sin(self.x*.10)*.7;self.vy=np.ones_like(self.x)
    else:
      self.vx=(-.48*np.exp(-((self.gy-.80)/.06)**2)+.26*np.exp(-((self.gy-.91)/.045)**2))*self.depth
      self.vy=.24+.95*self.depth
    self.m3=self.m[...,None]
 def draw(self,im,t,light):
    phase=(t*self.rate)%1.;p2=(phase+.5)%1.; blend=.5-.5*np.cos(TAU*phase)
    # offset grows continuously; each texture reset occurs at zero blend weight.
    def sample(p):
      if self.fall:
        wave=.65*np.sin(self.y*.065+TAU*(t*8+self.gx*9))
        dx=self.vx*p*2+wave;dy=self.vy*p*self.dist
      else:
        dx=self.vx*p*self.dist+1.8*np.sin(self.y*.08-TAU*t*4+self.x*.013)*self.depth
        dy=self.vy*p*self.dist+1.15*np.sin(self.x*.027+TAU*t*5+self.y*.031)*self.depth
      return cv.remap(self.tex,(self.x-dx).astype(np.float32),(self.y-dy).astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
    a=sample(phase); b=sample(p2);delta=(a*blend+b*(1-blend)-self.tex)*self.m3*(.87 if self.fall else .94)
    patch=im[self.sl].astype(np.float32)+delta
    if self.fall:
      # Descending fine streaks, variable across the curtain, modulated by original luminance.
      streak=(.6*np.sin(self.y*.15-TAU*t*28+self.x*.27)+.4*np.sin(self.y*.34-TAU*t*53+self.x*.65))
      flick=(streak*12+2)*self.m
      patch+=flick[...,None]*np.array([1.1,1.02,.9],np.float32)
    else:
      # Perspective-compressed waves; multi-harmonic glints move downstream.
      u=self.gx*W;v=self.gy*H; z=np.log(np.maximum(v-H*.68,12))*18
      wave=np.sin(z-TAU*12*t+u*.027)+.5*np.sin(z*1.7-TAU*19*t-u*.043)
      peaks=np.maximum(0,wave-.83)**2
      lateral=.55+.45*np.sin(u*.074+TAU*t*3+np.sin(z*.32))
      illumination=gauss(self.gx,self.gy,.515+.025*np.sin(TAU*t),.84,.105,.14)
      glint=peaks*lateral*self.m*illumination*(19+31*light)
      patch+=glint[...,None]*np.array([.72,.93,1.0],np.float32)
    im[self.sl]=np.clip(patch,0,255).astype(np.uint8)
waters=[Water('Cliff_Cascade_Holdout',True,13,52),Water('Distant_Cascade_Holdout',True,12,40),Water('Main_Waterfall_Holdout',True,15,77),Water('Stream_Holdout',False,7,68)]
# Light fields: volumetric shafts with soft edges, curved bands reminiscent of aurora.
# Source is upper-center sky, light reaches open garden; dark trunk framing largely protected.
luma=cv.cvtColor(small(original),cv.COLOR_BGR2GRAY).astype(np.float32)/255
open_scene=gauss(X,Y,.53,.48,.38,.46)*smoothstep((luma-.025)/.17)
# Dappled light on lit foliage and banks, not across dark tree silhouettes.
receivers=soft(smoothstep((luma-.10)/.27)*gauss(X,Y,.53,.58,.35,.33),1.6)
# Sparse atmospheric pollen on separate depth bands; no flashes.
particles=[]
for i in range(58):
    x=float(rng.uniform(.14,.89));y=float(rng.uniform(.29,.92));depth=float(rng.uniform(.25,1));p=float(rng.uniform(0,TAU));a=float(rng.uniform(.035,.23));size=float(rng.uniform(.6,2.3))*depth
    particles.append((x,y,depth,p,a,size))
def lighting(im,t):
    q=TAU*t; sx=.66+.026*np.sin(q);sy=-.14
    dy=np.maximum(Y-sy,.07); ang=(X-sx)/dy
    wave=.052*np.sin(q+Y*6.1)+.025*np.sin(2*q-Y*11.0)
    rays=np.zeros_like(X)
    for i,(center,width,amp) in enumerate([(-.58,.055,.65),(-.43,.075,.78),(-.24,.044,.46),(-.07,.08,.42),(.10,.055,.27)]):
      sweep=center+wave+.045*np.sin(q+1.3*i)
      core=np.exp(-.5*((ang-sweep)/width)**2)
      pulse=.55+.45*np.sin(q*2-i*1.24+.3*np.sin(q))
      rays+=core*amp*pulse
    fade=smoothstep((Y-.015)/.18)*np.exp(-((Y-.46)/.48)**2)
    volum=soft(rays*fade*open_scene,1.6)
    # Slowly moving light ribbons on foliage and earth, coupled to shaft angle.
    caustic=(.5+.5*np.sin(ang*19+q*2+Y*6))**2
    bounce=receivers*(.22+.78*caustic)*(.55+.45*np.sin(q-.4))
    # Feathered warm shafts and a little cool atmospheric depth near the waterfall.
    mist=gauss(X,Y,.594,.724,.078,.034)*(.55+.45*np.sin(q*3+X*14))* .065
    intensity=up(np.clip(volum*.43+bounce*.10,0,.32)); haze=up(mist)
    # screen-like blend: highlights brighten less; no global flicker.
    out=im.astype(np.float32);out+=(255-out)*intensity[...,None]*np.array([.48,.83,1.0],np.float32)
    out+=(255-out)*haze[...,None]*np.array([1,.91,.72],np.float32)
    return np.clip(out,0,255).astype(np.uint8)
def pollen(im,t):
    q=TAU*t
    # Render at output size with small anti-aliased cores and soft halos on separate pass.
    overlay=np.zeros_like(im)
    for i,(x,y,d,p,a,s) in enumerate(particles):
      px=int(W*(x+.014*d*np.sin(q*(1+i%2)+p)+.008*d*np.sin(3*q+p)));py=int(H*(y+.021*d*np.sin(q+p+1.3)))
      lum=float(luma[min(h-1,max(0,py//4)),min(w-1,max(0,px//4))]); strength=a*(.30+.70*(.5+.5*np.sin(q*(2+i%3)+p))**2)*(.55+.45*lum)
      if 0<=px<W and 0<=py<H:
        v=int(255*strength);cv.circle(overlay,(px,py),max(1,int(round(s))), (int(v*.48),int(v*.88),v),-1,cv.LINE_AA)
    halo=cv.GaussianBlur(overlay,(0,0),2.6);return cv.add(im,cv.add(overlay,halo))
def render(t):
    t=t%1.0
    q=TAU*t
    dx=np.zeros_like(X);dy=np.zeros_like(Y)
    for k,c,s in wx:dx+=c*np.sin(k*q)+s*np.cos(k*q)
    for k,c,s in wy:dy+=c*np.sin(k*q)+s*np.cos(k*q)
    gust=.76+.24*np.sin(q+.25)
    # Cloud displacement changes slowly with height; anchored around occluders.
    dx+=sky_weight*(29*S*np.sin(q-.5)+6*S*np.sin(2*q+Y*9))
    dy+=sky_weight*(7*S*np.sin(q+.7+X*5)+2*S*np.sin(2*q-X*10))
    # One remap; stationary terrain and structural objects have zero displacement.
    im=cv.remap(base,(fx-up(dx)*gust).astype(np.float32),(fy-up(dy)*gust).astype(np.float32),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
    light=.5+.5*np.sin(q-.3)
    for water in waters:water.draw(im,t,light)
    im=lighting(im,t);im=pollen(im,t)
    return im
if PRE:
 for i,t in enumerate([0,.21,.47,.72,1]):cv.imwrite('/mnt/data/eden_preview_%d.jpg'%i,render(t),[cv.IMWRITE_JPEG_QUALITY,94])
 a=render(0);b=render(1);print('endpoint max delta',np.abs(a.astype(np.int16)-b.astype(np.int16)).max(),flush=True)
else:
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-threads','3','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',OUT]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE);start=time.time()
 for i in range(N):
    f=render(i/N);p.stdin.write(f.tobytes())
    if i%48==0:print(f'{i}/{N} {time.time()-start:.1f}s',flush=True)
 p.stdin.close();rc=p.wait(); print('render exit',rc, 'seconds',time.time()-start,flush=True)
 if rc:sys.exit(rc)