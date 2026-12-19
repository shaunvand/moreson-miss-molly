import numpy as np,json
from PIL import Image,ImageFilter
from rembg import remove,new_session
O='../assets/img/'
def sv(i,n,w=None,q=80):
    if w: i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i.save(O+n+'.webp',quality=q,method=6);import os;print(n,i.size,os.path.getsize(O+n+'.webp')//1024,'KB')
# wide hero plate
N=4305;p=Image.open('scrape/plate.png').convert('RGB').resize((1600,1600),Image.LANCZOS);a=np.asarray(p).astype(np.float32);n=1600
from PIL import ImageFilter as F
px,pt=round(n*.5),round(n*.3)
def vs(c,k=41):
    pad=np.pad(c,((k//2,k//2),(0,0)),'edge');return np.stack([np.convolve(pad[:,j],np.ones(k)/k,'valid') for j in range(3)],1)
L=vs(np.median(a[:,:6],1));R=vs(np.median(a[:,-6:],1));L[1540:]=L[1500];R[1540:]=R[1500]
W=np.concatenate([np.repeat(L[:,None],px,1),a,np.repeat(R[:,None],px,1)],1)
T=np.median(W[:8],0);kk=61;tp=np.pad(T,((kk//2,kk//2),(0,0)),'edge');T=np.stack([np.convolve(tp[:,j],np.ones(kk)/kk,'valid') for j in range(3)],1)
W=np.concatenate([np.repeat(T[None],pt,0),W],0)
b=24;m=W.copy()                                  # soften the top seam
for k in range(b): t=k/b; m[pt+k]=W[pt+k]*t+T*(1-t)
m+=np.random.default_rng(2).normal(0,1.2,m.shape[:2])[...,None]
im=Image.fromarray(m.clip(0,255).astype('uint8'));print(im.size)
sv(im,'plate',q=84);sv(im,'plate-m',1800,78);import sys
if len(sys.argv)>1: sys.exit()
d=Image.open('scrape/dog.png');f=Image.open('scrape/fg.png')
sv(d,'dog',620,84);sv(f,'fg',760,84)
TW,TH=im.size;k=n/N
pct=lambda x,y,w,h:[round(100*(px+x*k)/TW,3),round(100*(pt+y*k)/TH,3),round(100*w*k/TW,3),round(100*h*k/TH,3)]
print('SCENE',TW/TH,'dog',pct(1780,2160,880,1022),'fg',pct(1540,2330,1360,1030))
# bottles
for q in('bubbly','bdb','rose'):
    i=Image.open(f'scrape/{q}.png')
    if q=='rose':
        al=i.getchannel('A').filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1));i.putalpha(al)
    i=i.resize((440,round(i.height*440/i.width)),Image.LANCZOS);sv(i,'b-'+q,q=86)
    if q=='bubbly':
        s=Image.new('RGBA',(i.width+80,i.height+80),(0,0,0,0));s.paste(Image.new('RGBA',i.size,(30,12,8,255)),(40,40),i.getchannel('A'));s=s.filter(ImageFilter.GaussianBlur(9)).resize((260,round((i.height+80)/2)));sv(s,'shadow',q=70)
for s,o in(('Moreson_Final_Comps_000003','w-bubbly'),('Moreson_Final_Comps_000009','w-rose'),('Moreson_Final_Comps_000015','w-bdb'),('Moreson_Final_Comps_000008','dogboard')):
    i=Image.open(f'full/{s}.jpg').convert('RGB');sv(i,o,1400,76);sv(i,o+'-m',800,72)
for s,o,w in(('24','vines',659),('13','b7',913),('00','line',1100)): sv(Image.open(f'farm/{s}.jpg').convert('RGB'),o,w,76)
g=Image.open('img/Miss_Molly_Favicon.png');sv(g,'crest',600,88)
g=Image.open('img/Miss_Molly_Cap_Classique_logo.png');print(g.getbbox());sv(g.crop(g.getbbox()),'logo',q=90)
g.crop(g.getbbox()).save(O+'logo.png')
x=Image.open('img/MoresonDRW2019_9cb78792-b49b-40e9-8e0b-2bd2180a2c0f.png').convert('RGB').crop((300,760,680,1760));x.save('scrape/drw_c.png')
c=x.convert('RGBA');c.putalpha(remove(x,session=new_session('u2net'),only_mask=True));c=c.crop(c.getbbox());c.save('scrape/drw.png');sv(c,'b-drw',160,86)
fv=Image.open('img/Miss_Molly_Favicon.png');fv.resize((180,180)).save('../assets/img/icon.png')
