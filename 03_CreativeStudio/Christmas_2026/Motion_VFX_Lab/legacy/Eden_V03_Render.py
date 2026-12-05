#!/usr/bin/env python3
"""Eden V03: deterministic periodic masked scene compositor. Requires numpy, opencv, scipy, ffmpeg.
Run: python Eden_Alive_Render.py /path/to/Eden_V02 output.mp4 [--preview]
All phases are integer harmonics of a 20-second loop. Uses V02 motion and visibility mattes on the original master.
"""
import os, sys, glob, math, subprocess, time
import numpy as np
import cv2 as cv
cv.setNumThreads(2)
ROOT=sys.argv[1] if len(sys.argv)>1 else '/mnt/data/Eden_V02'
OUT=sys.argv[2] if len(sys.argv)>2 else '/mnt/data/Eden_V03_Living_Garden.mp4'
PRE='--preview' in sys.argv
W,H=1440,960; FPS=24; SEC=20; N=FPS*SEC; TAU=2*np.pi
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
# Freeze dark wood, tree cores and rocky regions; animate foliage only.
rigid=small(np.maximum(read(os.path.join(ROOT,'02_Visible_Masks','13_Foreground_Tree_Left.png'),0),read(os.path.join(ROOT,'02_Visible_Masks','14_Foreground_Tree_Right.png'),0))).astype(np.float32)/255
crown=np.maximum(weights[5],weights[6]);lum=(b+g+r)/3
wood=smoothstep((r-g+.04)/.09)*smoothstep((.25-lum)/.15)
for i in range(len(weights)):
    weights[i]*=soft(np.maximum(vegetation,flower) if i in (2,3,4) else vegetation,.45)*smoothstep((lum-.07)/.15)*(1-wood)*(1-rigid*(1-smoothstep(crown*1.5)))
    for cx,cy,sx,sy in [(.85,.48,.015,.10),(.66,.43,.016,.085),(.18,.49,.012,.07)]:
        weights[i]*=1-.95*gauss(X,Y,cx,cy,sx,sy)
wind_amp=[7.8,4.3,7.1,9.2,9.2,6.0,4.6,2.3]
wind_phase=[.3,1.1,2.1,.75,1.8,0.1,2.4,3.1]
# Precompute harmonic basis arrays; modulation shared by wind gusts.
# A single traveling wind field; slow envelope plus leaf-scale turbulence.
wind_weight=np.maximum.reduce([m*a*S for m,a in zip(weights,wind_amp)])
# Flower heads and slender stems: region-specific support, including purple blossoms.
purple=smoothstep((r-g-.015)/.075)*smoothstep((b-g-.005)/.075)*smoothstep((lum-.075)/.13)
petal=np.maximum(flower,purple)
flowers_region=np.maximum.reduce([gauss(X,Y,*s) for s in [(.16,.637,.09,.046),(.39,.603,.05,.028),(.10,.871,.09,.065),(.87,.826,.09,.055),(.97,.79,.028,.075),(.83,.587,.05,.035)]])
flower_weight=soft(flowers_region*petal,.6)*7.0
wind_weight=np.maximum(wind_weight,flower_weight)
def gust_field(t,x,y):
    u=(t-x*.24-y*.055)%1
    a=((u-.14+.5)%1)-.5;b=((u-.59+.5)%1)-.5
    return .10+1.05*np.exp(-.5*(a/.062)**2)+.87*np.exp(-.5*(b/.082)**2)
# Sky holdout in front of a horizontally periodic cloud texture. Mountains and canopy are never translated.
files=sorted(glob.glob(os.path.join(ROOT,'02_Visible_Masks','0[01]*.png')))
sky_union=np.maximum.reduce([read(f,0) for f in files]).astype(np.float32)/255
skyH=int(H*.37)
# Refine coarse visibility at ridgeline using local master brightness, and fill tiny holes inside open sky.
raw=sky_union[:skyH]; B,G,R=cv.split(base[:skyH].astype(np.float32)/255); L=(B+G+R)/3
expanded=cv.dilate(raw,np.ones((17,17),np.uint8));closed=cv.morphologyEx(raw,cv.MORPH_CLOSE,np.ones((5,5),np.uint8))
bright=smoothstep((L-.51)/.16)*smoothstep((B-R+.055)/.12)
refined=np.maximum(closed,expanded*bright);refined*=np.maximum(smoothstep((L-.28)/.18),smoothstep((raw-.91)/.09)*.86)
# dark birds and thin branches remain occluders
# Preserve the actual mountain silhouette using ridge coordinates from master, then refine with image gradient.
# Coordinates are defined for the 1440x960 render.
rx=np.arange(565,831); guide=np.interp(rx,[565,580,600,620,640,658,670,682,693,707,720,740,760,772,785,800,810,830],[283,280,274,260,253,251,253,243,235,241,247,261,277,283,273,266,264,276]);
grad=-cv.Sobel(soft(L,1.1),cv.CV_32F,0,1,ksize=3)
ridge=[]
for x,y in zip(rx,guide):
    z=np.arange(max(0,int(y)-6),min(skyH,int(y)+7));score=grad[z,x]-.009*(z-y)**2
    ridge.append(z[np.argmax(score)])
ridge=np.array(ridge,np.float32);ridge=cv.GaussianBlur(ridge[None,:],(9,1),1.5).ravel()
ry=np.arange(skyH)[:,None]; rr=ry-ridge[None,:]; target=smoothstep((1.2-rr)/2.4)
# Only change narrow band around mountain; preserve leaves at left/right boundaries.
region=smoothstep((rx-565)/26)*smoothstep((831-rx)/24)
band=smoothstep((25-np.abs(rr))/11)*region[None,:]
existing=refined[:,565:831]; corrected=target
# don't replace yellow-green canopies or dark branches in ridge band.
protected=smoothstep((G[:,565:831]-B[:,565:831]-.025)/.13)
corrected*=1-protected
refined[:,565:831]=existing*(1-band)+corrected*band
sky_m=soft(np.clip(refined,0,1),.55)[...,None]
sky_plate=read(os.path.join(ROOT,'01_Layers','00_Sky_CleanPlate.png'),cv.IMREAD_COLOR)[:skyH].astype(np.float32)
# Cumulus banks, synthesized from multiscale periodic noise and rounded forms to avoid baked-in branch edges.
P=720;cx,cy=np.meshgrid(np.arange(P,dtype=np.float32),np.arange(skyH,dtype=np.float32));noise=np.zeros_like(cx)
for nx,ny,a in [(5,3,.42),(10,5,.24),(20,10,.15),(40,20,.09),(80,40,.055),(160,80,.025)]:
    k=rng.random((ny,nx),dtype=np.float32);k=np.concatenate([k,k[:,:1]],axis=1)
    noise+=a*cv.resize(k,(P+P//nx,skyH),interpolation=cv.INTER_CUBIC)[:,P//nx//2:P//nx//2+P]
bank=np.zeros_like(noise)
for x,y,sx,sy in [(105,95,106,63),(338,178,130,70),(590,78,95,55),(690,225,80,55)]:
    d=((cx-x+P/2)%P)-P/2
    bank=np.maximum(bank,np.exp(-.5*(d/sx)**2-.5*((cy-y)/sy)**2))
ca=soft(smoothstep((noise+bank*.52-.57)/.26),.65)*smoothstep((skyH-cy)/35)
sh=np.clip(.70+noise*.32+.10*np.cos(cy/skyH*3),.65,1)
cloudtex=np.stack([199+sh*46,204+sh*43,197+sh*56,ca],axis=2).astype(np.float32)
cloudX,cloudY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(skyH,dtype=np.float32))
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
      self.m*=smoothstep(inner/5)*np.maximum(.05,smoothstep((bb-rr+.05)/.13)*smoothstep((gg-rr+.05)/.10))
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
      spec=[(.58,.735,.06,.035,-.22,.95,1.3),(.56,.78,.052,.035,-.85,.76,1.1),(.49,.83,.075,.037,-.55,.87,.9),(.48,.89,.077,.04,.38,1.,.72),(.49,.965,.11,.06,-.08,1.,1.15)]
      zones=[gauss(self.gx,self.gy,*s[:4]) for s in spec];den=np.maximum(sum(zones),1e-5)
      self.vx=sum(z*s[4]*s[6] for z,s in zip(zones,spec))/den
      self.vy=sum(z*s[5]*s[6] for z,s in zip(zones,spec))/den
      # Tangential flow at banks, including small rocks isolated by water matte.
      dd=cv.distanceTransform((self.m>.18).astype(np.uint8),cv.DIST_L2,5)
      nx=cv.Sobel(soft(dd,1.3),cv.CV_32F,1,0,ksize=3);ny=cv.Sobel(soft(dd,1.3),cv.CV_32F,0,1,ksize=3)
      norm=np.maximum(np.sqrt(nx*nx+ny*ny),.01);nx/=norm;ny/=norm
      dot=self.vx*nx+self.vy*ny;edge=(1-smoothstep(dd/18))*.92
      self.vx-=dot*nx*edge;self.vy-=dot*ny*edge
      for ex,ey,rad,spin in [(.518,.848,.027,1),(.421,.91,.03,-1)]:
        dx=self.gx-ex;dy=self.gy-ey;k=np.exp(-(dx*dx+dy*dy)/(rad*rad))*spin
        self.vx-=dy/rad*k*.62;self.vy+=dx/rad*k*.62
      self.vx*=.40+.70*self.depth;self.vy*=.40+.70*self.depth
      self.zone_phase=sum(z*i*.21 for i,z in enumerate(zones))/den
      self.along=self.x*self.vx+self.y*self.vy;self.across=self.x*self.vy-self.y*self.vx
    self.m3=self.m[...,None]
 def draw(self,im,t,light):
    phase=(t*self.rate+(0 if self.fall else self.zone_phase))%1.;p2=(phase+.5)%1.; blend=.5-.5*np.cos(TAU*phase)
    if not self.fall:blend=blend[...,None]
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
      u=self.gx*W;v=self.gy*H; z=self.along/(2.3+4*self.depth)
      wave=np.sin(z-TAU*13*t+.7*np.sin(self.across*.08))+ .5*np.sin(z*1.7-TAU*19*t-self.across*.12)
      peaks=np.maximum(0,wave-.83)**2
      lateral=smoothstep((np.sin(self.across*.14+TAU*t*3+np.sin(z*.32))+.4)/1.4)
      illumination=gauss(self.gx,self.gy,.515+.025*np.sin(TAU*t),.84,.105,.14)
      glint=peaks*lateral*self.m*illumination*(19+31*light)
      patch+=glint[...,None]*np.array([.72,.93,1.0],np.float32)
    im[self.sl]=np.clip(patch,0,255).astype(np.uint8)
waters=[Water('Cliff_Cascade_Holdout',True,13,52),Water('Distant_Cascade_Holdout',True,12,40),Water('Main_Waterfall_Holdout',True,15,77),Water('Stream_Holdout',False,11,41)]
# Light fields: volumetric shafts with soft edges, curved bands reminiscent of aurora.
# Source is upper-center sky, light reaches open garden; dark trunk framing largely protected.
luma=cv.cvtColor(small(original),cv.COLOR_BGR2GRAY).astype(np.float32)/255
open_scene=gauss(X,Y,.53,.48,.38,.46)*smoothstep((luma-.025)/.17)
# Dappled light on lit foliage and banks, not across dark tree silhouettes.
receivers=soft(smoothstep((luma-.10)/.27)*gauss(X,Y,.53,.58,.35,.33),1.6)
# Sparse atmospheric pollen on separate depth bands; no flashes.
particles=[]
for i in range(170):
    x=float(rng.uniform(.14,.89));y=float(rng.uniform(.29,.92));depth=float(rng.uniform(.25,1));p=float(rng.uniform(0,TAU));a=float(rng.uniform(.10,.47));size=float(rng.uniform(.8,2.8))*depth
    particles.append((x,y,depth,p,a,size))
# Projected dapple mask. Its position depends on the same moving gust field as the canopy.
dapple_tex=soft(smoothstep((np.sin(X*117+np.sin(Y*38)*2)+np.sin(Y*93+X*48)+.6*np.sin(X*189-Y*143)+.25)/1.8),.85)
mx,my=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def lighting(im,t,G):
    q=TAU*t; sx=.66+.026*np.sin(q);sy=-.14
    dy=np.maximum(Y-sy,.07); ang=(X-sx)/dy
    wave=.052*np.sin(q+Y*6.1)+.025*np.sin(2*q-Y*11.0)
    rays=np.zeros_like(X)
    for i,(center,width,amp) in enumerate([(-.58,.055,.65),(-.43,.075,.78),(-.24,.044,.46),(-.07,.08,.42),(.10,.055,.27)]):
      sweep=center+wave+.045*np.sin(q+1.3*i)
      core=np.exp(-.5*((ang-sweep)/width)**2)
      pulse=.57+.22*np.sin(q*2-i*1.24)+.15*gust_field(t,.25+i*.13,.15)*np.sin(q*7-i)
      rays+=core*amp*pulse
    fade=smoothstep((Y-.015)/.18)*np.exp(-((Y-.46)/.48)**2)
    volum=soft(rays*fade*open_scene,1.6)
    # Slowly moving light ribbons on foliage and earth, coupled to shaft angle.
    caustic=(.5+.5*np.sin(ang*19+q*2+Y*6))**2
    moving=cv.remap(dapple_tex,(mx-G*2.4*np.sin(q*5-X*9)).astype(np.float32),(my-G*.8*np.cos(q*5-X*9)).astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT101)
    dapple=((moving-dapple_tex)*.16+(moving-.48)*(.035+.033*G))*receivers*smoothstep((Y-.36)/.14)
    bounce=receivers*(.15+.50*caustic)*(.6+.4*np.sin(q-.4))+np.maximum(dapple,0)
    shadows=up(np.maximum(-dapple,0))
    # Feathered warm shafts and a little cool atmospheric depth near the waterfall.
    mist=gauss(X,Y,.594,.724,.078,.034)*(.55+.45*np.sin(q*3+X*14))* .065
    intensity=up(np.clip(volum*.48+bounce*.12,0,.32)); haze=up(mist)
    # screen-like blend: highlights brighten less; no global flicker.
    out=im.astype(np.float32);out*=1-shadows[...,None];out+=(255-out)*intensity[...,None]*np.array([.48,.83,1.0],np.float32)
    out+=(255-out)*haze[...,None]*np.array([1,.91,.72],np.float32)
    return np.clip(out,0,255).astype(np.uint8),volum
def pollen(im,t,vol):
    q=TAU*t
    # Render at output size with small anti-aliased cores and soft halos on separate pass.
    overlay=np.zeros_like(im)
    for i,(x,y,d,p,a,s) in enumerate(particles):
      px=int(W*(x+.014*d*np.sin(q*(1+i%2)+p)+.009*d*np.sin(3*q+p)+.015*d*gust_field(t,x,y)));py=int(H*(y+.021*d*np.sin(q+p+1.3)))
      lum=float(luma[min(h-1,max(0,py//4)),min(w-1,max(0,px//4))]); beam=float(vol[min(h-1,max(0,py//4)),min(w-1,max(0,px//4))]); strength=a*(.09+min(1,beam*3.8))*(.65+.35*np.sin(q*2+p)**2)
      if 0<=px<W and 0<=py<H:
        v=int(255*strength);cv.circle(overlay,(px,py),max(1,int(round(s))), (int(v*.48),int(v*.88),v),-1,cv.LINE_AA)
    halo=cv.GaussianBlur(overlay,(0,0),2.6);return cv.add(im,cv.add(overlay,halo))
# Twelve gust-triggered falling leaves from actual visible crown locations, individually timed.
leaf_events=[]
for st,x,y,d in [(3.4,.20,.22,.83),(4.1,.32,.07,.80),(4.8,.69,.26,.52),(5.2,.78,.28,.75),(5.8,.91,.15,.96),(6.5,.55,.36,.33),(12.1,.25,.23,.75),(12.7,.36,.09,.65),(13.5,.68,.24,.62),(14.1,.79,.26,.79),(14.5,.90,.18,.9),(15.0,.61,.37,.40)]:
    leaf_events.append((st,x,y,d,float(rng.uniform(3.0,5.3)),float(rng.uniform(0,TAU)),float(rng.uniform(.065,.14))))
def falling(im,t,vol):
    for st,x,y,d,dur,p,dr in leaf_events:
      age=(t*SEC-st)%SEC
      if age>=dur:continue
      u=age/dur; gust=gust_field(t,x,y);px=x+dr*u+.013*d*np.sin(u*12+p)*np.sin(np.pi*u)+.01*gust*u;py=y+(.18+.25*d)*u+.014*np.sin(u*11+p)*np.sin(np.pi*u)
      ix,iy=int(px*W),int(py*H);R=12
      if not(R<=ix<W-R and R<=iy<H-R):continue
      fade=float(smoothstep(u/.12)*smoothstep((1-u)/.18));length=2+5*d;width=(.9+2*d)*(.23+.77*abs(np.cos(u*18+p)));angle=(p+u*10)*180/np.pi
      light=float(vol[min(h-1,max(0,iy//4)),min(w-1,max(0,ix//4))]);col=np.array([38,123,146] if p>3 else [37,111,84])*(.76+.67*light)
      spr=np.zeros((2*R+1,2*R+1),np.uint8);cv.ellipse(spr,(R,R),(int(length),max(1,int(width))),angle,0,360,255,-1,cv.LINE_AA)
      pa=im[iy-R:iy+R+1,ix-R:ix+R+1];aa=spr.astype(np.float32)/255*fade*.85;pa[:]=np.clip(pa*(1-aa[...,None])+col*aa[...,None],0,255).astype(np.uint8)
    return im
def render(t):
    t=t%1.;q=TAU*t
    G=gust_field(t,X,Y).astype(np.float32);phase=q*5-X*8-Y*3
    trem=np.sin(phase)+.31*np.sin(2*phase+X*63)+.12*np.sin(q*17+X*121+Y*94)
    dx=wind_weight*G*(.62+.48*trem);dy=wind_weight*G*.30*np.cos(phase+X*14)
    im=base.copy()
    c=cv.remap(cloudtex,((cloudX-t*P)%P).astype(np.float32),cloudY,cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
    sk=sky_plate*(1-c[...,3:])+c[...,:3]*c[...,3:]
    im[:skyH]=np.clip(im[:skyH].astype(np.float32)*(1-sky_m)+sk*sky_m,0,255).astype(np.uint8)
    im=cv.remap(im,(fx-up(dx)).astype(np.float32),(fy-up(dy)).astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT101)
    light=.55+.35*np.sin(q*2)
    for water in waters:water.draw(im,t,light)
    im,vol=lighting(im,t,G);im=pollen(im,t,vol);im=falling(im,t,vol)
    return im
if PRE:
 for i,t in enumerate([0,.21,.32,.47,.72,.83,1]):cv.imwrite('/mnt/data/Eden_V03_test_%d.jpg'%i,render(t),[cv.IMWRITE_JPEG_QUALITY,94])
 a=render(0);b=render(1);print('endpoint max delta',np.abs(a.astype(np.int16)-b.astype(np.int16)).max(),flush=True)
else:
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',OUT]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE);start=time.time()
 for i in range(N):
    f=render(i/N);p.stdin.write(f.tobytes())
    if i%48==0:print(f'{i}/{N} {time.time()-start:.1f}s',flush=True)
 p.stdin.close();rc=p.wait(); print('render exit',rc, 'seconds',time.time()-start,flush=True)
 if rc:sys.exit(rc)