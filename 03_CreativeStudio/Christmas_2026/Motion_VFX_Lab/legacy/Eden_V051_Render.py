#!/usr/bin/env python3
"""Eden V05.1 motion compositor. Original image + corrected V05.1 material masks.
Usage: python Eden_V051_Render.py /path/to/Eden_V05_1 output.mp4 [--preview]
Dependencies numpy, opencv-python, scipy, ffmpeg. No image-generation service.
"""
import os,sys,math,time,subprocess,json
from pathlib import Path
import numpy as np
import cv2 as cv
from scipy.ndimage import distance_transform_edt
cv.setNumThreads(2)
ROOT=Path(sys.argv[1]); OUT=Path(sys.argv[2]); PRE='--preview' in sys.argv
W,H=1920,1280;FPS=25;SEC=16;N=FPS*SEC;S=W/2048;TAU=2*np.pi
rng=np.random.default_rng(3955)
def rd(p,flag=cv.IMREAD_UNCHANGED):
 a=cv.imread(str(p),flag)
 if a is None:raise FileNotFoundError(p)
 return a
def resize(a,w=W,h=H):return cv.resize(a,(w,h),interpolation=cv.INTER_AREA if a.shape[1]>=w else cv.INTER_LINEAR)
def mask(p):
 a=rd(p)
 if a.ndim==3:a=a[:,:,3] if a.shape[2]==4 else cv.cvtColor(a,cv.COLOR_BGR2GRAY)
 return resize(a).astype(np.float32)/255
M=ROOT/'04_Motion_Mattes'; V=ROOT/'02_Visible_Masks'; L=ROOT/'01_Layers'
def m(n):return mask(M/(n+'.png'))
def v(n):return mask(V/(n+'.png'))
def blur(a,s):return cv.GaussianBlur(a,(0,0),s)
def ss(a):a=np.clip(a,0,1);return a*a*(3-2*a)
def gauss(x,y,cx,cy,sx,sy):return np.exp(-.5*((x-cx)/sx)**2-.5*((y-cy)/sy)**2).astype(np.float32)
base=resize(rd(ROOT/'Original.jpg',cv.IMREAD_COLOR)); basef=base.astype(np.float32)
# Rebuild wind maps from source L mattes, not invalid opaque RGBA groups.
ww,hh=W//4,H//4
x,y=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32));X=x/ww;Y=y/hh
fx,fy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def sm(a):return resize(a,ww,hh)
def up(a):return cv.resize(a,(W,H),interpolation=cv.INTER_LINEAR)
b,g,r=cv.split(basef/255);lum=(b+g+r)/3
leaf=ss((g-b-.013)/.095)*ss((g-r+.063)/.12)*ss((lum-.045)/.15)
leaf=np.maximum(leaf,ss((g-r-.008)/.055)*ss((g-b-.005)/.05)*ss((lum-.018)/.095)*.85)
flower=np.maximum(ss((r-g-.025)/.11)*ss((r-b-.05)/.12),ss((r-g-.008)/.065)*ss((b-g-.004)/.06))*ss((lum-.06)/.11)
wood=np.maximum.reduce([m('Rigid_Wood_Explicit'),m('V05_Left_Wood_Keepout'),m('V05_Right_Wood_Keepout')]); rigid=np.maximum(wood,m('Rigid_Structure_Keepout')); rocks=m('Stream_Exposed_Rocks_Keepout');terrain=m('Terrain_Rocks_Static')
# Keep explicit wood and stone exactly fixed. Broad structure matte used as confidence, not blanket suppression.
woodhard=cv.dilate((wood>.55).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32)
wind_names=sorted(M.glob('*_Wind.png'))
amp=[6.7,4.6,2.0,2.1,7.3,5.6,4.8,4.4,3.7,3.6,5.4,5.1,4.5,8.2,7.5,7.2,5.2]
weights=[]; plants=[]
for i,p in enumerate(wind_names):
 if p.name.startswith('V05_'):a=4.0 if 'Left' in p.name else 3.0;plant=False
 else:
  j=int(p.name[:2])-3;a=amp[j];plant=j>=10
 w=mask(p); mat=np.maximum(leaf,flower) if plant else leaf
 w*= (.32+.68*mat)*(1-woodhard)*(1-.70*terrain)*(1-.38*rigid)
 w*=1-m('Sky_Transmission') if i==0 else 1 # sky further protected below
 weights.append(w*a*S)
 if plant:plants.append(w*a*S)
wind=np.maximum.reduce(weights); skyvis=m('Sky_Transmission');wind*=1-skyvis;wind*=1-woodhard
# Damp movement where reconstruction is unreliable; local motion can expose only a few pixels.
wind=blur(wind,.65)*(1-woodhard)*(1-skyvis)
windlo=sm(wind); plantlo=sm(np.maximum.reduce(plants));del weights,plants
# Source sky plate plus extracted real cloud strip. Use two moving copies of a premultiplied texture;
# crossfade during wrap while both copies continue to move right, avoiding ping-pong.
skyH=round(610*S);skybase=resize(rd(L/'00_Sky_Clean.png')[:,:,:3])[:skyH].astype(np.float32)
cloud=rd(ROOT/'07_Cloud_Assets/Cloud_Scroll_Strip_RGBA.png');cloud=cv.resize(cloud,(round(cloud.shape[1]*S),skyH),interpolation=cv.INTER_LINEAR).astype(np.float32)
ca=cloud[:,:,3]/255; cc=cloud[:,:,:3]; grey=cc.mean(2);cc=.70*cc+.30*grey[...,None];cc=np.clip(cc,0,255);cloud=np.dstack([cc*ca[...,None],ca]).astype(np.float32)
# Tile on transparent padded canvas and repeat. Offset matches original crop.
period=cloud.shape[1]+round(190*S);tex=np.zeros((skyH,period,4),np.float32);tex[:,:cloud.shape[1]]=cloud
cx,cy=np.meshgrid(np.arange(W,dtype=np.float32)-450*S,np.arange(skyH,dtype=np.float32));skyM=skyvis[:skyH].copy()
# Protect original birds, foliage edges and ridge pixels from broad matte.
# Sky visibility comes from V05.1; low-luminance pixels are kept as opaque foreground.
slum=lum[:skyH];skyM*=ss((slum-.23)/.20);skyM=np.clip(skyM,0,1)[...,None]
def cloud_pass(im,t):
 p=t%1; p2=(p+.5)%1; f=.5-.5*np.cos(TAU*p);travel=240*S
 def sample(u):return cv.remap(tex,np.mod(cx+travel*.5-u*travel,period).astype(np.float32),cy,cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
 c=sample(p)*f+sample(p2)*(1-f); sk=skybase*(1-c[:,:,3:])+c[:,:,:3]
 im[:skyH]=np.clip(im[:skyH]*(1-skyM)+sk*skyM,0,255).astype(np.uint8)
def gust(t,x,y):
 u=t-x*.18-y*.06
 d1=(u-.19+.5)%1-.5;d2=(u-.60+.5)%1-.5
 return (.12+.90*np.exp(-.5*(d1/.050)**2)+1.10*np.exp(-.5*(d2/.069)**2)).astype(np.float32)
# Source-based water material, use real V05.1 vectors and all 5 flow zones. No RGB from the broken mask.
flow=np.load(M/'Stream_Flow_Field.npz');vxall=resize(flow['vx'].astype(np.float32));vyall=resize(flow['vy'].astype(np.float32))
zones=[m(n) for n in ['Flow_A_Plunge_Pool','Flow_B_Upper_Bend','Flow_C_Rock_Channel','Flow_D_Shallow_Bend','Flow_E_Foreground']];zd=np.maximum(sum(zones),1e-5)
vel=sum(z*s for z,s in zip(zones,[.90,.95,1.25,.70,.76]))/zd
zoneph=sum(z*s for z,s in zip(zones,[.05,.18,.34,.52,.68]))/zd
stream=m('23_Stream_Surface_Holdout')*(1-cv.dilate(rocks,np.ones((5,5),np.uint8)))
# Save corrected mask assets, for reuse by the next production pass.
fixdir=OUT.parent/'Eden_V051_Mask_Fixes';fixdir.mkdir(exist_ok=True)
for name,ids in {'Left_Canopy':[4,7,11,12],'Right_Canopy':[6,8,13,14,15,16],'Midground_Plants':[17,18,19],'Foreground_Plants':[20,21,22,23]}.items():
 fs=sorted(V.glob('*.png'));ma=np.maximum.reduce([rd(fs[j],cv.IMREAD_GRAYSCALE) for j in ids]);cv.imwrite(str(fixdir/('Wind_Group_'+name+'.png')),ma)
cv.imwrite(str(fixdir/'Stream_Flowable_Matte.png'),np.round(stream*255).astype(np.uint8));cv.imwrite(str(fixdir/'Wind_Weight_Preview.png'),np.round(np.clip(wind/8,0,1)*255).astype(np.uint8))
class Water:
 def __init__(self,mat,fall,rate,dist):
  ys,xs=np.where(mat>.025);pad=30;xa=max(0,xs.min()-pad);xb=min(W,xs.max()+pad+1);ya=max(0,ys.min()-pad);yb=min(H,ys.max()+pad+1);self.sl=np.s_[ya:yb,xa:xb];self.fall=fall;self.rate=rate;self.dist=dist*S
  self.mask=mat[self.sl].copy();self.src=basef[self.sl].copy();h,w=self.mask.shape;self.x,self.y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));self.X=(self.x+xa)/W;self.Y=(self.y+ya)/H
  dd=cv.distanceTransform((self.mask>.25).astype(np.uint8),cv.DIST_L2,5)
  self.mask*=ss(dd/(2.8 if fall else 4.7));bb,gg,rr=cv.split(self.src/255)
  if fall:self.mask*=blur(ss((bb-rr+.045)/.12)*ss(((bb+gg+rr)/3-.105)/.26),.65)
  else:
   cool=ss((bb-rr+.045)/.12)*ss((gg-rr+.025)/.10);self.mask*= (1-rocks[self.sl])*(.12+.88*cool)
  self.mask3=self.mask[...,None];low=blur(self.src,4.5 if fall else 5.0);self.tex=self.src-low
  # Extend water texture into invisible sampling region only; land is never sampled into moving water.
  valid=self.mask>.13; _,idx=distance_transform_edt(~valid,return_indices=True);self.tex=self.tex[idx[0],idx[1]].copy();self.low=low
  if fall:self.vx=.12*np.sin(self.x*.22);self.vy=np.ones_like(self.x);self.phase=.10*np.sin(self.x*.06)+.03*np.cos(self.x*.15)
  else:
   self.vx=vxall[self.sl]*vel[self.sl];self.vy=vyall[self.sl]*vel[self.sl];self.phase=zoneph[self.sl];self.depth=np.clip((self.Y-.68)/.32,.1,1)
   # Remove the normal component at shore/rock edges; permit flow tangent to the banks.
   nx=cv.Sobel(blur(dd,1),cv.CV_32F,1,0);ny=cv.Sobel(blur(dd,1),cv.CV_32F,0,1);norm=np.maximum(np.hypot(nx,ny),.01);nx/=norm;ny/=norm;dot=self.vx*nx+self.vy*ny;edge=1-ss(dd/15);self.vx-=dot*nx*edge;self.vy-=dot*ny*edge
   for ex,ey,rx,spin in [(.48,.842,.020,1),(.435,.906,.025,-1)]:
    dx=self.X-ex;dy=self.Y-ey;k=np.exp(-(dx*dx+dy*dy)/rx**2)*spin*.22;self.vx-=dy/rx*k;self.vy+=dx/rx*k
   self.vx*=.55+.65*self.depth;self.vy*=.55+.65*self.depth
   self.ripple=(self.y/(2.9+6*self.depth)+1.4*np.sin(self.x*.021)+.5*np.sin(self.x*.071+self.y*.037));self.lat=np.sin(self.x*.10+self.y*.016)
 def draw(self,im,t,light):
  phase=(t*self.rate+self.phase)%1;p2=(phase+.5)%1;blend=(.5-.5*np.cos(TAU*phase))[...,None]
  def sample(p):
   dx=self.vx*p*self.dist;dy=self.vy*p*self.dist
   if not self.fall:dx+=1.1*self.depth*np.sin(self.y*.085-TAU*t*5+self.x*.024);dy+=.7*self.depth*np.sin(self.x*.065-TAU*t*7+self.y*.03)
   return cv.remap(self.tex,(self.x-dx).astype(np.float32),(self.y-dy).astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT101)
  moving=sample(phase)*blend+sample(p2)*(1-blend);patch=im[self.sl].astype(np.float32)+(moving-self.tex)*self.mask3*(.78 if self.fall else .63)
  if self.fall:
   a=np.sin(self.y*.16-TAU*t*29+self.x*.31)+.45*np.sin(self.y*.28-TAU*t*43+self.x*.54);gl=(a*5.5+1.0)*self.mask
  else:
   a=np.sin(self.ripple-TAU*t*11+self.phase*4)+.48*np.sin(self.ripple*1.47-TAU*t*17+self.lat*2);g=np.maximum(0,a-.76)**2
   illumination=gauss(self.X,self.Y,.54+.018*np.sin(TAU*t),.84,.09,.16);gl=g*self.mask*illumination*(15+27*light)*(.42+.58*ss((self.lat+1)/2))
  patch+=gl[...,None]*np.array([.77,.95,1.0],np.float32);im[self.sl]=np.clip(patch,0,255).astype(np.uint8)
waters=[Water(m('20_Cliff_Cascade_Holdout'),True,11,36),Water(m('21_Distant_Cascade_Holdout'),True,10,28),Water(m('22_Main_Waterfall_Holdout'),True,14,56),Water(stream,False,9,30)]
# Light receives original scene depth; rays shift in a narrow cone from a fixed light source.
ll=sm(lum);recv=sm(m('Dappled_Light_Receivers'));canopy=sm(np.clip(wind/5,0,1));treeocc=sm(woodhard);openfield=gauss(X,Y,.53,.46,.36,.47)*(1-.88*treeocc)*ss((ll-.025)/.15)
# Dapple texture from actual foliage silhouettes + smoothly varying apertures.
texD=blur(ss((np.sin(X*108+2.2*np.sin(Y*35))+np.sin(Y*119+X*43)+.7*np.sin(X*181-Y*102))/2.1+.48),1.05)
# Foliage-derived projected mask (vertical light path approximately down/right).
proj=cv.remap(canopy,(x-ww*.12).astype(np.float32),(y-hh*.37).astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT);proj=blur(proj,2)
recv=np.maximum(recv*.85,gauss(X,Y,.49,.70,.32,.19)*ss((ll-.14)/.3)*.27);recv*=1-treeocc
particles=[(rng.uniform(.16,.91),rng.uniform(.22,.91),rng.uniform(.25,1),rng.uniform(0,TAU),rng.uniform(.16,.55),rng.uniform(.8,2.6)) for _ in range(190)]
leaf_events=[(3.45,.22,.36,.78),(3.95,.39,.09,.75),(4.5,.66,.27,.55),(5.0,.83,.23,.85),(9.85,.23,.35,.86),(10.4,.36,.08,.65),(10.95,.68,.30,.65),(11.5,.85,.25,.8),(12.0,.90,.14,.92)]
leaf_events=[(st,x,y,d,float(rng.uniform(3.1,4.7)),float(rng.uniform(0,TAU))) for st,x,y,d in leaf_events]
def lighting(im,t,G):
 q=TAU*t;ang=(X-(.65+.012*np.sin(q)))/np.maximum(Y+.11,.08);rays=np.zeros_like(X);wave=.035*np.sin(q+Y*6)+.018*np.sin(q*2-Y*10)
 for i,(a,w,k) in enumerate([(-.57,.037,.72),(-.45,.055,.95),(-.31,.031,.52),(-.18,.049,.56),(.01,.033,.34)]):
  core=np.exp(-.5*((ang-a-wave-.028*np.sin(q+1.1*i))/w)**2);pulse=.51+.18*np.sin(q*2-i*.85)+.20*gust(t,.18+i*.14,.22);rays+=core*k*pulse
 vol=blur(rays*ss((Y-.04)/.18)*np.exp(-((Y-.45)/.40)**2)*openfield,1.1)
 # Linked dapple motion: gust drives local translation of projected apertures. Small contrast modulation only.
 dshift=G*2.6*np.sin(q*4-X*7);moving=cv.remap(texD,(x-dshift).astype(np.float32),(y-G*.65*np.cos(q*4-X*6)).astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT101)
 dapple=(moving-texD)*(.13+.045*G)*recv*(.45+.55*proj); direct=recv*(.022+.045*vol+.025*G)*moving
 shadow=up(np.maximum(-dapple,0)); intensity=up(np.clip(vol*.40+direct+np.maximum(dapple,0),0,.23)); mist=up(gauss(X,Y,.59,.723,.055,.019)*(.55+.28*np.sin(q*3+X*18))*.055)
 # use one full-res float buffer, no global contrast pulsing
 out=im.astype(np.float32);out*=1-shadow[...,None];out+=(255-out)*intensity[...,None]*np.array([.42,.77,1],np.float32);out+=(255-out)*mist[...,None]*np.array([1,.95,.84],np.float32)
 return np.clip(out,0,255).astype(np.uint8),vol

def fx_particles(im,t,vol):
 q=TAU*t;overlay=np.zeros_like(im)
 for i,(px,py,d,p,a,s) in enumerate(particles):
  gx=float(gust(t,px,py));xx=px+.013*d*np.sin(q*(1+i%2)+p)+.014*d*gx;yy=py+.022*d*np.sin(q+p+1.1)+.005*np.cos(q*2+p)
  ix=int(xx*W);iy=int(yy*H)
  if not(0<=ix<W and 0<=iy<H):continue
  beam=float(vol[min(hh-1,iy//4),min(ww-1,ix//4)]);vis=a*(.025+min(1,beam*4.3))*(.82+.18*np.cos(q*2+p));val=int(210*vis)
  if val<3:continue
  cv.circle(overlay,(int(xx*W*16),int(yy*H*16)),int(max(.55,s*d)*16),(int(val*.43),int(val*.79),val),-1,cv.LINE_AA,shift=4)
 im=cv.add(im,cv.add(overlay,blur(overlay,2.1)))
 for st,px,py,d,dur,p in leaf_events:
  age=(t*SEC-st)%SEC
  if age>=dur:continue
  u=age/dur;xx=px+(.055+.055*d)*u+.012*np.sin(u*12+p)*np.sin(np.pi*u);yy=py+(.21+.19*d)*u+.014*np.sin(u*10+p)*np.sin(np.pi*u);ix=int(xx*W);iy=int(yy*H)
  R=16
  if not(R<ix<W-R and R<iy<H-R):continue
  alpha=float(ss(u/.10)*ss((1-u)/.22))*.85;length=(3.5+5.5*d);width=length*(.25+.32*abs(np.sin(u*19+p)));angle=p+u*9+1.0*np.sin(u*13);c=np.cos(angle);s=np.sin(angle);pts=np.array([[0,-length],[width*.9,-length*.35],[width,.15*length],[width*.35,length*.70],[0,length],[-width*.55,length*.45],[-width,-length*.16],[-width*.55,-length*.66]],np.float32);rot=np.array([[c,-s],[s,c]],np.float32);pts=pts@rot.T+R
  spr=np.zeros((2*R+1,2*R+1),np.uint8);cv.fillPoly(spr,[np.round(pts*16).astype(np.int32)],255,cv.LINE_AA,shift=4);beam=float(vol[iy//4,ix//4]);col=np.array([39,113,118] if p>3 else [37,120,81],np.float32)*(.78+.85*beam);aa=spr.astype(np.float32)/255*alpha;patch=im[iy-R:iy+R+1,ix-R:ix+R+1];patch[:]=np.clip(patch*(1-aa[...,None])+col*aa[...,None],0,255).astype(np.uint8)
 return im

def render(t):
 t=t%1;q=TAU*t;im=base.copy();cloud_pass(im,t);G=gust(t,X,Y)
 # Local canopy deflection: spatially coherent gust, slow recovery, finer leaf flutter.
 phase=q*4-X*9-Y*4;flex=.50+.32*np.sin(phase)+.15*np.sin(q*7-X*23-Y*9);micro=.11*np.sin(q*13-X*94+Y*57)+.07*np.sin(q*19+X*55+Y*99)
 dx=up(windlo*G*(flex+micro));dy=up(windlo*G*(.18*np.sin(phase+1.2)+.10*np.sin(q*9+X*39)))
 # Enforce explicit zero displacement at protected destinations even after interpolation.
 guard=(1-woodhard)*(1-skyvis)*(1-.95*terrain);dx*=guard;dy*=guard
 im=cv.remap(im,fx-dx,fy-dy,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT101)
 light=.45+.25*np.sin(q*2-.5)+.25*float(gust(t,.5,.6));
 for a in waters:a.draw(im,t,light)
 im,vol=lighting(im,t,G);im=fx_particles(im,t,vol);return im

if PRE:
 for i,t in enumerate([0,.20,.35,.52,.71,.88,1]):cv.imwrite(str(OUT.parent/f'Eden_V051_test_{i}.jpg'),render(t),[cv.IMWRITE_JPEG_QUALITY,93])
 print('endpoint exact',np.array_equal(render(0),render(1)),flush=True)
else:
 args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','3','-g','50','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(OUT)]
 p=subprocess.Popen(args,stdin=subprocess.PIPE);st=time.time()
 for i in range(N):
  a=render(i/N);p.stdin.write(a.tobytes())
  if i%40==0:print(f'{i}/{N} {time.time()-st:.1f}s',flush=True)
 p.stdin.close();rc=p.wait();print('done',rc,time.time()-st,flush=True);sys.exit(rc)