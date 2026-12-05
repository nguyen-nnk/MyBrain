import cv2 as cv, numpy as np, json, shutil, sys, math
from pathlib import Path
from scipy.ndimage import distance_transform_edt
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(4)
P=Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data/work_eden/Eden_V02'); O=Path(sys.argv[2] if len(sys.argv)>2 else '/mnt/data/Eden_V04'); S=P/'Original.jpg'
for k in ['01_Layers','02_Visible_Masks','03_Reconstruction_Masks','04_Motion_Mattes','05_Preview','06_Clean_Plates','07_Cloud_Assets']:(O/k).mkdir(parents=True,exist_ok=True)
shutil.copy2(S,O/'Original.jpg');I=np.asarray(Image.open(S).convert('RGB'));F=I.astype('float32')/255;H,W=I.shape[:2];Y,X=np.indices((H,W),dtype='float32'); R,G,B=F.transpose(2,0,1);L=cv.cvtColor(F,cv.COLOR_RGB2GRAY)
def ss(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def blur(a,s):return cv.GaussianBlur(a.astype('float32'),(0,0),s)
def dil(m,r):return cv.dilate(m.astype('uint8'),cv.getStructuringElement(cv.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def ero(m,r):return cv.erode(m.astype('uint8'),cv.getStructuringElement(cv.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def old(n):return np.asarray(Image.open(next((P/'02_Visible_Masks').glob(f'{n:02d}_*.png'))).convert('L'))>127
def poly(p):m=np.zeros((H,W),np.uint8);cv.fillPoly(m,[np.array(p,np.int32)],1);return m>0
def u8(a):return np.uint8(np.clip(a*255+.5,0,255))
def mask(p,a):Image.fromarray(u8(a),'L').save(p,compress_level=2)
def rgb(p,a):Image.fromarray(u8(a),'RGB').save(p,compress_level=2)
def rgba(p,c,a):q=u8(c);q[a<.5/255]=0;Image.fromarray(np.dstack([q,u8(a)]),'RGBA').save(p,compress_level=2)
def nearest(m,src):_,ij=distance_transform_edt(~m,return_indices=True);return src[ij[0],ij[1]]
def guided(src,p,r=4):
 g=cv.cvtColor(src,cv.COLOR_RGB2GRAY); k=(2*r+1,2*r+1);box=lambda x:cv.boxFilter(x,-1,k,normalize=True);mg=box(g);mp=box(p);a=(box(g*p)-mg*mp)/(box(g*g)-mg*mg+.0008);return np.clip(box(a)*g+box(mp-a*mg),0,1)
# Sky: refine coarse visibility using local color classification and ridge contour.
raw=old(0)|old(1); sh=610;sl=np.s_[:sh,:];rx=np.arange(803,1183);guide=np.interp(rx,np.array([565,580,600,620,640,658,670,682,693,707,720,740,760,772,785,800,810,830])*W/1440,np.array([283,280,274,260,253,251,253,243,235,241,247,261,277,283,273,266,264,276])*H/960);grad=-cv.Sobel(blur(L,1.2),cv.CV_32F,0,1);ridge=[]
for x,y in zip(rx,guide):z=np.arange(max(0,int(y)-10),min(sh,int(y)+11));ridge.append(z[np.argmax(grad[z,x]-.005*(z-y)**2)])
ridge=blur(np.array(ridge,np.float32)[None,:],1.5).ravel();rr=Y[:sh,803:1183]-ridge[None,:];like=(B[:sh,803:1183]>R[:sh,803:1183]-.07)&(G[:sh,803:1183]-B[:sh,803:1183]<.045)&(L[:sh,803:1183]>.36);raw[:sh,803:1183]=np.where(np.abs(rr)<25,(rr<0)&like,raw[:sh,803:1183]);near=dil(raw,18);clear=(B>R+.09)&(G>R+.075)&(B>G-.015)&(L>.35);cloud=(R>.57)&(G>.64)&(B>G-.11)&(G-R<.14)&(G-B<.085)
seed=np.zeros((sh,W),np.uint8);seed[near[sl]]=cv.GC_PR_BGD;seed[raw[sl]]=cv.GC_PR_FGD;seed[ero(raw,7)[sl]]=cv.GC_FGD;seed[(near&(clear|cloud)&~raw)[sl]]=cv.GC_PR_FGD;seed[(L[sl]<.19)&near[sl]]=cv.GC_BGD;seed[:,803:1183][(rr>3)&(rr<30)]=cv.GC_BGD;seed[:,803:1183][(rr<-4)&(rr>-23)&like]=cv.GC_FGD
cv.grabCut(cv.cvtColor(I[sl],cv.COLOR_RGB2BGR),seed,None,np.zeros((1,65),np.float64),np.zeros((1,65),np.float64),3,cv.GC_INIT_WITH_MASK)
s=(seed==cv.GC_FGD)|(seed==cv.GC_PR_FGD);s[:,803:1183]=np.where((np.abs(rr)<22)&like,rr<0,s[:,803:1183]);s&=~(((L[sl]<.20)|((G[sl]-B[sl]>.085)&(G[sl]>R[sl]-.04))|((R[sl]-B[sl]>.12)&(G[sl]-B[sl]>.045)))&dil(s,3));core=ero(s,1);bg=ero(~s,1);src=F[sl];ns=nearest(core,src);nb=nearest(bg,src);v=ns-nb;proj=np.sum((src-nb)*v,2)/(np.sum(v*v,2)+1e-5);conf=ss(np.sqrt(np.sum(v*v,2))/.13);a=np.where(core,1,np.where(bg,0,np.clip(proj,0,1)*conf+guided(src,s.astype('float32'),3)*(1-conf)));SKY=np.zeros((H,W),np.float32);SKY[sl]=a;SKY[SKY<.012]=0;SKY[SKY>.988]=1
# Sky base and cloud foreground unmixing; diffuse only unknown areas, not visible sky.
u=X/W-.5;v=Y/H;fit=(SKY>.999)&clear&(R<.58)&(B>.53)&(Y<360);idx=np.flatnonzero(fit)[::4];basis=lambda x,y:np.stack([np.ones_like(x),x,y,x*y,y*y],-1);af=basis(u.flat[idx],v.flat[idx]);cf=F.reshape(-1,3)[idx];coef=np.linalg.lstsq(af,cf,rcond=None)[0]
for _ in range(2):err=np.linalg.norm(af@coef-cf,axis=1);ok=err<np.quantile(err,.84);coef=np.linalg.lstsq(af[ok],cf[ok],rcond=None)[0]
vm=np.quantile(v[fit],.99);sky=np.clip(basis(u,np.minimum(v,vm))@coef,.08,.97).astype('float32');f=ss((v-vm)/.58)[...,None];sky=sky*(1-f)+np.array([.70,.82,.86],np.float32)*f
known=(SKY[sl]>.985)&(G[sl]-B[sl]<.07)&(R[sl]-B[sl]<.075);obs=nearest(known,F[sl]);b0=sky[sl];d=obs-b0
# Estimate cloud opacity primarily from observed desaturation relative to blue sky.
# Correct low-frequency blue sky using only verified clear pixels, never leaf or cloud colours.
blue=known&(B[sl]-R[sl]>.15)&(G[sl]-R[sl]>.12)&(R[sl]<.60)
# Keep a continuous smooth sky gradient; no nearest-neighbor color spill behind trees.
d=obs-b0
sat0=b0[:,:,2]-b0[:,:,0];sat1=obs[:,:,2]-obs[:,:,0];ca=np.clip((sat0-sat1)/np.maximum(sat0+.025,.10),0,1);ca=np.maximum(ca, np.clip(d[:,:,0]/np.maximum(.93-b0[:,:,0],.12),0,1)*.90);ca*=ss((obs[:,:,0]-.40)/.15);ca[blue]=np.minimum(ca[blue],.055);ca[ca<.022]=0
# Solve straight cloud color, then restrict chroma to soft white/gray. Near-blue pixels remain on sky plate.
cc0=np.clip(b0+d/np.maximum(ca[...,None],.035),0,1);lum0=cv.cvtColor(cc0,cv.COLOR_RGB2GRAY);cc0=lum0[...,None]+np.clip(cc0-lum0[...,None],-.038,.042);cc0=np.clip(cc0,.55,1)
# softly continue cloud structure under opaque trees, without copied leaf-shaped edges.
dist=cv.distanceTransform((~known).astype('uint8'),cv.DIST_L2,5);ac=nearest(known,ca)
for r0 in [22,11,5,2]:
 for _ in range(3):ac=np.where(known,ca,blur(ac,r0))
ac*=1-ss((dist-110)/80);ac*=ss((sh-Y[sl])/50);ac[known]=ca[known];cc=nearest(known&(ca>.055),cc0)
for r0 in [15,5,2]:
 for _ in range(2):cc=np.where((known&(ca>.055))[...,None],cc0,blur(cc,r0))
cc[known&(ca>.055)]=cc0[known&(ca>.055)];CA=np.zeros((H,W),np.float32);CA[sl]=ac;CC=np.zeros_like(F);CC[sl]=cc;skycomp=CC*CA[...,None]+sky*(1-CA[...,None]);OCC=1-SKY;d=F-skycomp;need=np.max(np.where(d>=0,d/np.maximum(1-skycomp,.003),-d/np.maximum(skycomp,.003)),2);edge=(OCC>0)&(OCC<1);OCC[edge]=np.maximum(OCC[edge],np.clip(need[edge],0,1));CO=F.copy();CO[edge]=np.clip(skycomp[edge]+d[edge]/np.maximum(OCC[edge,None],.003),0,1);CO[OCC==0]=0
print('sky done',flush=True)
# Region masks only seed material-specific segmentation. Leaves/stems are extracted instead of whole trees.
# format: name, polygon, material, old prior, pivot, max translation px
specs=[]
def add(n,p,k,pr,piv,disp):specs.append((n,poly(p),k,pr,piv,disp))
add('03_Crown_Left_Leaves',[(0,0),(1040,0),(1015,64),(932,113),(836,132),(782,186),(697,176),(626,109),(425,115),(285,123),(150,101),(0,112)],'leaf',13,[590,60],6)
add('04_Crown_Right_Leaves',[(1215,0),(2047,0),(2047,408),(1960,410),(1885,263),(1715,125),(1570,79),(1430,72),(1280,49)],'leaf',14,[1700,58],5)
add('05_Far_Forest_Left',[(733,195),(823,176),(887,212),(901,274),(840,340),(773,387),(729,367)],'leaf',3,[752,372],2)
add('06_Far_Forest_Center',[(717,401),(850,397),(965,474),(1030,553),(1190,559),(1220,667),(1135,794),(980,800),(862,745),(780,660),(703,540)],'leaf',4,[1010,780],3)
add('07_Left_Canopy_Upper',[(143,395),(267,370),(335,403),(389,431),(518,460),(611,520),(596,581),(497,625),(370,611),(234,588),(158,540)],'leaf',5,[342,714],6)
add('08_Left_Canopy_Lower',[(226,548),(355,513),(494,520),(603,561),(663,603),(609,665),(507,680),(411,644),(331,646),(246,625)],'leaf',5,[342,734],5)
add('09_Right_Canopy_High',[(1138,216),(1284,181),(1455,139),(1585,119),(1741,140),(1844,249),(1830,323),(1675,340),(1552,324),(1450,304),(1344,337),(1206,333),(1137,288)],'leaf',6,[1448,510],3.5)
add('10_Right_Canopy_Center',[(1070,410),(1160,323),(1320,302),(1466,310),(1550,278),(1650,285),(1759,332),(1728,425),(1650,474),(1532,447),(1391,473),(1274,493),(1133,509),(1067,476)],'leaf',6,[1370,640],4)
add('11_Right_Canopy_Near',[(1470,402),(1613,333),(1750,327),(1844,359),(1913,445),(1881,509),(1781,532),(1680,535),(1611,508),(1490,493),(1425,456)],'leaf',6,[1747,757],4)
add('12_Right_Lower_Boughs',[(1238,588),(1374,543),(1529,552),(1630,585),(1745,622),(1818,688),(1722,737),(1580,751),(1440,724),(1300,743),(1226,681)],'leaf',6,[1590,780],3.5)
add('13_Mid_Left_Flowers',[(185,791),(331,785),(480,822),(524,914),(412,969),(242,981),(180,929)],'flowers',12,[348,970],6)
add('14_Center_Left_Flowers',[(675,788),(753,768),(872,800),(935,848),(1057,873),(1042,922),(952,921),(863,883),(754,863),(676,837)],'flowers',12,[842,923],4)
add('15_Mid_Right_Shrubs',[(1217,780),(1365,728),(1509,750),(1647,782),(1805,771),(1921,796),(1892,864),(1730,891),(1585,908),(1430,875),(1280,889),(1204,839)],'flowers',12,[1540,899],4)
add('16_Foreground_Left_Plants',[(0,899),(116,875),(229,940),(299,1017),(319,1111),(380,1195),(345,1364),(0,1364)],'flowers',15,[140,1364],8)
add('17_Foreground_Right_Plants',[(1647,1105),(1742,1048),(1860,1046),(1962,1009),(2047,1010),(2047,1364),(1642,1364),(1610,1252)],'flowers',16,[1880,1364],8)
add('18_Left_Low_Ferns',[(0,733),(118,719),(205,760),(244,816),(199,909),(114,926),(0,918)],'flowers',12,[99,933],5)
add('19_Right_Edge_Flowers',[(1852,472),(2047,450),(2047,635),(1950,661),(1861,607),(1813,558)],'flowers',14,[1970,652],4)
add('20_Cliff_Cascade',[(674,298),(719,298),(728,414),(726,500),(731,630),(705,655),(674,645),(670,519)],'cascade',7,[704,332],0)
add('21_Distant_Cascade',[(1137,811),(1189,810),(1198,849),(1178,866),(1147,864)],'cascade',8,[1171,815],0)
add('22_Main_Waterfall',[(1083,864),(1136,859),(1202,864),(1261,867),(1323,876),(1368,892),(1352,943),(1336,992),(1290,1005),(1209,1009),(1134,996),(1094,960)],'cascade',9,[1220,877],0)
add('23_Stream_Surface',[(1116,967),(1200,970),(1290,985),(1284,1016),(1240,1046),(1175,1067),(1135,1088),(1084,1098),(1075,1127),(1102,1152),(1170,1166),(1233,1196),(1205,1223),(1165,1243),(1257,1277),(1322,1323),(1348,1364),(552,1364),(615,1328),(728,1285),(828,1256),(839,1225),(784,1195),(760,1160),(759,1122),(798,1087),(900,1059),(1010,1042),(1085,1014)],'water',10,[1040,1364],0)
leaf=ss((G-B-.028)/.12)*ss((G-R+.07)/.10)*ss((L-.10)/.17);leaf=np.maximum(leaf,ss((G-R-.012)/.052)*ss((G-B-.005)/.055)*ss((L-.025)/.09)*.86);red=ss((R-G-.055)/.14)*ss((R-B-.08)/.14)*ss((L-.15)/.18);purple=ss((R-G-.012)/.07)*ss((B-G-.008)/.06)*ss((L-.075)/.13);darkleaf=ss((G-R+.018)/.06)*ss((G-B+.005)/.07)*ss((L-.018)/.07);flower=np.maximum(np.maximum(leaf,darkleaf*.84),np.maximum(red,purple));rigid=ss(blur(np.maximum.reduce([poly(p) for p in [[(0,0),(259,0),(297,70),(410,44),(555,0),(699,0),(643,45),(428,89),(341,107),(260,194),(139,338),(86,435),(45,561),(0,611)],[(1510,0),(1644,0),(1667,77),(1759,169),(1853,253),(1889,361),(1938,427),(2047,448),(2047,0),(1901,0),(1881,152),(1781,105),(1690,0)],[(1687,383),(1722,386),(1752,491),(1762,593),(1747,775),(1707,778),(1719,598),(1709,490)],[(324,570),(346,572),(358,732),(335,739)],[(1294,421),(1319,424),(1352,557),(1368,646),(1343,654),(1329,560)],[(1058,646),(1076,646),(1093,783),(1071,791)],[(682,214),(724,215),(726,661),(684,659)]]]),1.1))
claimed=np.zeros((H,W),np.float32);entries=[]
for n,roi,k,pr,piv,disp in specs:
 if k=='water':roi=dil(old(pr),20)
 yy,xx=np.where(roi);y0=max(0,yy.min()-6);y1=min(H,yy.max()+7);x0=max(0,xx.min()-6);x1=min(W,xx.max()+7);sl2=np.s_[y0:y1,x0:x1];s=F[sl2];region=roi[sl2];r,g,b=s.transpose(2,0,1);l=L[sl2];pm=old(pr)[sl2];
 if k in ['leaf','flowers']:
  strength=(leaf if k=='leaf' else flower)[sl2].copy();strength*=1-rigid[sl2]*(.99 if k=='leaf' else .65);strength*=ss(OCC[sl2]/.9);strength*=.72+.28*blur(dil(pm,12),4);support=region
  rd=cv.distanceTransform(support.astype('uint8'),cv.DIST_L2,5);strength*=ss(rd/6);candidate=(strength>.20)&support
  # Fill small gaps inside the leaf mass, but keep distinct gaps and rigid structures.
  cl=cv.morphologyEx(candidate.astype('uint8'),cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7)))>0
  candidate|=cl&(rigid[sl2]<.25)&(OCC[sl2]>.75)&(strength>.075);candidate&=support
  strong=((strength>.61)|((ero(candidate,2))&(strength>.13)))&candidate
  num,lab,stats,_=cv.connectedComponentsWithStats(candidate.astype('uint8'),8);keep=np.flatnonzero(stats[:,cv.CC_STAT_AREA]>=8);keep=keep[keep!=0];candidate=np.isin(lab,keep);strong&=candidate
  p=np.maximum(strong.astype('float32'),np.maximum(strength,.48*cl)*candidate);a=np.where(strong,1,np.where(dil(candidate,2),.70*p+.30*guided(s,p,3),0))
 else:
  # Continuous water surface and three falls. V02 coarse contour is refined in narrow edge band,
  # not reduced to disconnected high-luminance patches. Preserve dark water and submerged stones.
  if pr==7:
   support=region&dil(pm,4);strength=ss((g-r-.001)/.07)*ss((l-.055)/.10);core=ero(pm,2)&region&(g>r+.012);p=np.where(core,1,strength*support)
  elif pr==8 or pr==9:
   support=region&dil(pm,6);strength=ss((b-r+.065)/.12)*ss((l-.075)/.17);core=ero(pm,2)&region&(g>r-.025)&(b>r-.045);p=np.where(core,np.maximum(.65,strength),strength*support)
  else:
   support=dil(pm,9);strength=np.maximum(ss((g-r+.01)/.085)*ss((b-r+.055)/.11),ss((l-.24)/.30)*ss((b-r+.06)/.12));core=ero(pm,4);p=np.where(core,1,np.where(pm,.65+.35*strength,strength*.80)*support)
   # Graph-cut refines just the uncertain shoreline; reliable water interiors stay foreground.
   gc=np.zeros(pm.shape,np.uint8);gc[support]=cv.GC_PR_BGD;gc[pm]=cv.GC_PR_FGD;gc[core]=cv.GC_FGD
   try:
    cv.grabCut(cv.cvtColor(u8(s),cv.COLOR_RGB2BGR),gc,None,np.zeros((1,65),np.float64),np.zeros((1,65),np.float64),3,cv.GC_INIT_WITH_MASK)
    edge=((gc==cv.GC_FGD)|(gc==cv.GC_PR_FGD));p=np.maximum(core.astype('float32'),edge.astype('float32')*.92);support=dil(edge,2)
   except cv.error:pass
  rd=cv.distanceTransform(support.astype('uint8'),cv.DIST_L2,5);a=np.where(core,np.maximum(p,.88),np.where(support,.62*p+.38*guided(s,p.astype('float32'),3),0))
 a*=ss(rd/3)*(1-claimed[sl2]);a[a<.035]=0;a[a>.985]=1;full=np.zeros((H,W),np.float32);full[sl2]=a;claimed=np.maximum(claimed,full);entries.append((n,full,k,piv,disp));print(n,round(float((full>0).mean()*100),2),flush=True)
# Local clean plate reconstruction behind the extracted animated material. Native narrow edges, coarse larger holes.
mov=np.maximum.reduce([e[1] for e in entries]);cut=dil((mov>.06)&(OCC>.9),2)&(OCC>.9);m=cut.astype('uint8')*255;sz=(W//2,H//2);sm=cv.resize(m,sz,interpolation=cv.INTER_AREA);sm=(sm>20).astype('uint8')*255;fill0=cv.resize(cv.inpaint(cv.resize(u8(CO),sz,interpolation=cv.INTER_AREA),sm,6,cv.INPAINT_TELEA),(W,H),interpolation=cv.INTER_CUBIC).astype('float32')/255;fill1=cv.inpaint(u8(CO),m,4,cv.INPAINT_TELEA).astype('float32')/255;dep=cv.distanceTransform(cut.astype('uint8'),cv.DIST_L2,5);f=ss((dep-5)/14);filled=fill1*(1-f[...,None])+fill0*f[...,None];hp=CO-blur(CO,2);filled=np.clip(filled+nearest((~cut)&(OCC>.97),hp)*.30*ss((dep-3)/6)[...,None],0,1);static=CO.copy();static[cut&(mov>0)]=filled[cut&(mov>0)]; wbase=np.maximum.reduce([e[1] for e in entries if e[2] in ('cascade','water')]); wl=blur(CO,3.5); static[wbase>.20]=wl[wbase>.20]
# Remove motion-bearing leaf silhouette from fixed sky occluder near sky only.
ns=cv.distanceTransform((SKY<.5).astype('uint8'),cv.DIST_L2,5);em=(mov>.15)&(ns<7)&(OCC>.1);sta=OCC.copy();sta[em]*=1-mov[em];recon=(cut&(mov>0))|em|(wbase>.20)
manifest=[];comp=np.zeros_like(F);acc=np.zeros((H,W),np.float32)
def save(n,c,a,vis,re,k,piv,disp):
 global comp,acc
 aa=u8(a);cc=u8(c);cc[aa==0]=0;rgba(O/'01_Layers'/f'{n}.png',cc.astype('float32')/255,aa.astype('float32')/255);mask(O/'02_Visible_Masks'/f'{n}.png',vis);mask(O/'03_Reconstruction_Masks'/f'{n}.png',re);af=aa.astype('float32')/255;comp=cc.astype('float32')/255*af[...,None]+comp*(1-af[...,None]);acc=af+acc*(1-af);yy,xx=np.where(aa>0);bb=[int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)] if len(xx) else [0,0,0,0];manifest.append(dict(name=n,z=len(manifest),kind=k,canvas=[W,H],offset=[0,0],bbox=bb,pivot_px=piv,motion_px=disp,alpha='straight',blend='normal',support_pct=round(float((aa>0).mean()*100),4),partial_alpha_pct=round(float(((aa>0)&(aa<255)).mean()*100),4),reconstruction_pct=round(float((re>0).mean()*100),4)));print('save',n,flush=True)
save('00_Sky_Clean',sky,np.ones_like(SKY),SKY*(1-CA),1-SKY,'sky',[W//2,H//2],0);save('01_Clouds_Extracted',CC,CA,SKY*CA,(CA>0)*(1-SKY),'cloud',[W//2,300],100);save('02_Static_Environment_Clean',static,sta,OCC*(1-mov),recon,'static',[W//2,H-1],0)
for n,a0,k,piv,disp in entries:
 a=a0.copy();support=a>0
 if support.sum()<30:continue
 delta=F[support]-comp[support];back=comp[support];minimum=np.max(np.where(delta>=0,delta/np.maximum(1-back,.003),-delta/np.maximum(back,.003)),1);a[support]=np.maximum(a[support],np.minimum(1,minimum));c=np.zeros_like(F);c[support]=np.clip(back+delta/np.maximum(a[support,None],.003),0,1);touch=support&(OCC<.98);a[touch]*=OCC[touch];c[touch]=CO[touch];save(n,c,a,a0,np.zeros_like(a),k,piv,disp)
 if k in ('leaf','flowers'):
  yy=np.where(a>.15)[0];top=float(np.quantile(yy,.03)) if len(yy) else piv[1]-30;weight=ss((piv[1]-Y)/max(piv[1]-top,30))*a*(1-rigid);mask(O/'04_Motion_Mattes'/f'{n}_Wind.png',weight)
 else:mask(O/'04_Motion_Mattes'/f'{n}_Holdout.png',a0)
mask(O/'04_Motion_Mattes'/'Sky_Transmission.png',SKY);mask(O/'04_Motion_Mattes'/'Rigid_Wood_Explicit.png',rigid);mask(O/'04_Motion_Mattes'/'Distant_Mountains_Static.png',old(2)*(1-SKY));mask(O/'04_Motion_Mattes'/'Terrain_Rocks_Static.png',old(11)*(1-mov));mask(O/'04_Motion_Mattes'/'Rigid_Structure_Keepout.png',np.maximum(rigid,(OCC>.9)*(1-mov)));water=entries[-1][1];zones=[]
for n,cx,cy,sx,sy,vx,vy,sp in [('A_Plunge_Pool',1195,1009,115,43,-.30,1,1.1),('B_Upper_Bend',1080,1066,92,44,-.85,.72,1.15),('C_Rock_Channel',985,1143,125,53,-.40,.9,1),('D_Shallow_Bend',1000,1234,135,51,.32,1,.8),('E_Foreground',990,1340,210,68,-.05,1,1.35)]:z=np.exp(-.5*((X-cx)/sx)**2-.5*((Y-cy)/sy)**2).astype('float32');zones.append((n,z,vx,vy,sp))
den=np.maximum(sum(z[1] for z in zones),1e-6);vx=np.zeros_like(water);vy=np.zeros_like(water)
for n,z,dx,dy,sp in zones:z=z/den;mask(O/'04_Motion_Mattes'/f'Flow_{n}.png',z*water);vx+=z*dx*sp;vy+=z*dy*sp
dd=cv.distanceTransform((water>.18).astype('uint8'),cv.DIST_L2,5);nx=cv.Sobel(blur(dd,1.1),cv.CV_32F,1,0);ny=cv.Sobel(blur(dd,1.1),cv.CV_32F,0,1);norm=np.maximum(np.hypot(nx,ny),.01);nx/=norm;ny/=norm;dot=vx*nx+vy*ny;edge=(1-ss(dd/16))*.95;vx-=dot*nx*edge;vy-=dot*ny*edge;np.savez_compressed(O/'04_Motion_Mattes'/'Stream_Flow_Field.npz',vx=(vx*water).astype('float16'),vy=(vy*water).astype('float16'),coverage=water.astype('float16'));mask(O/'04_Motion_Mattes'/'Water_Reflection_Highlights.png',ss((L-.40)/.34)*water*ss((B-R+.07)/.17));falls=np.maximum.reduce([a for n,a,k,p,d in entries if k=='cascade']);mask(O/'04_Motion_Mattes'/'Waterfall_Foam_Highlights.png',ss((L-.38)/.33)*falls)
rgba(O/'06_Clean_Plates'/'Static_Environment_Clean.png',static,sta);rgb(O/'06_Clean_Plates'/'Sky_With_Clouds.png',skycomp);crop=CA[:sh,450:1870].copy();x=np.arange(crop.shape[1]);crop*=ss(x/85)[None,:]*ss((crop.shape[1]-1-x)/85)[None,:];rgba(O/'07_Cloud_Assets'/'Cloud_Scroll_Strip_RGBA.png',CC[:sh,450:1870],crop)
rgb(O/'05_Preview'/'Composite_Static.png',comp);err=np.abs(u8(comp).astype('int16')-I.astype('int16'));metrics=dict(rgb_mae=float(err.mean()),within5=float((err.max(2)<=5).mean()*100),alpha_holes=float((acc<.999).mean()*100))
for sign in [-1,1]:
 out=np.zeros_like(F);alpha=np.zeros_like(SKY)
 for l in manifest:
  z=np.asarray(Image.open(O/'01_Layers'/f"{l['name']}.png"),dtype=np.float32)/255;a=z[:,:,3];p=z[:,:,:3]*a[...,None];dx=sign*l['motion_px'];dy=0 if l['kind']=='cloud' else -sign*dx*.12
  if dx:t=np.float32([[1,0,dx],[0,1,dy]]);p=cv.warpAffine(p,t,(W,H));a=cv.warpAffine(a,t,(W,H))
  out=p+out*(1-a[...,None]);alpha=a+alpha*(1-a)
 rgb(O/'05_Preview'/f'Stress_{"Left" if sign<0 else "Right"}.png',out);metrics[f'stress_holes_{sign}']=float((alpha<.999).mean()*100)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15);tw,th=360,250;sheet=Image.new('RGB',(tw*3,th*math.ceil(len(manifest)/3)),(24,27,29));draw=ImageDraw.Draw(sheet)
for i,l in enumerate(manifest):
 im=Image.open(O/'01_Layers'/f"{l['name']}.png").crop(l['bbox']);im.thumbnail((tw-12,th-32));w,h=im.size;yy,xx=np.indices((h,w));bg=Image.fromarray(np.where(((xx//12+yy//12)%2)[...,None],np.array([174,177,180]),np.array([107,111,115])).astype('uint8')).convert('RGBA');bg.alpha_composite(im);px=i%3*tw;py=i//3*th;sheet.paste(bg.convert('RGB'),(px+(tw-w)//2,py+4+(th-32-h)//2));draw.text((px+6,py+th-23),l['name'],font=font,fill='white')
sheet.save(O/'05_Preview'/'Contact_Sheet_Cropped.jpg',quality=92)
for n,col in [('Gray',[.5]*3),('White',[1]*3),('Black',[0]*3)]:o=CO*OCC[...,None]+np.array(col,np.float32)*(1-OCC[...,None]);rgb(O/'05_Preview'/f'Sky_Edge_{n}.png',o[:sh,450:1900])
(O/'manifest.json').write_text(json.dumps(dict(version='V04 motion-oriented draft',size=[W,H],alpha='straight',blend='source-over',camera='fixed',metrics=metrics,layers=manifest,flow_zones=[dict(name=z[0],direction=[z[2],z[3]],relative_speed=z[4]) for z in zones]),indent=2));print(metrics,flush=True)