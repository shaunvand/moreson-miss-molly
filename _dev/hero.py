import numpy as np
from PIL import Image,ImageFilter
from rembg import remove,new_session
s=new_session('u2net')
im=Image.open('full/Moreson_Final_Comps_000002.jpg').convert('RGB');A=np.asarray(im).astype(np.float32);N=im.width
X0,Y0=1780,2120
# dog mask
m=np.asarray(Image.open('scrape/dog_m.png')).astype(np.float32)/255
c=A[Y0:3215,X0:2700]; mx,mn=c.max(2),c.min(2);sat=(mx-mn)/np.maximum(mx,1)
key=np.clip((.42-sat)/.12,0,1)            # grey tiara stays, apricot goes
yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]]
tz=(yy<300)|((xx<262)&(yy<480)&(yy>370)&(xx>225)); m=np.where(tz,np.minimum(m,key),m)
m[:,862:]=0; m[(xx<62)&(yy>640)]=np.minimum(m,0)[(xx<62)&(yy>640)]
m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)))
dog=Image.fromarray(c.astype('uint8')).convert('RGBA');dog.putalpha(Image.fromarray(m));dog=dog.crop((0,40,880,1062));_d=np.asarray(dog).copy();_d[1012:]=_d[1010];dog=Image.fromarray(_d)
# plate: fill the dog area from the backdrop on both sides, row by row
P=A.copy(); xl,xr=1782,2700; 
cols=lambda a,b,y0,y1:np.median(A[y0:y1,a:b],axis=1)
y0,y1=2100,3196
L=cols(1590,1620,y0,y1) ;
# clean backdrop columns: just right of left bottle neck is dog-side, so sample above bottles and extend by ratio
top=np.median(A[2000:2100,1780:2700],axis=0);ref=np.median(A[:, 1845:1860],axis=1)
g=[]
for y in range(y0,y1): g.append(np.median(A[y,540:560] if y<2400 else A[y,20:60],axis=0))
g=np.array(g);g=g/g[0]
np.save('scrape/g.npy',g)
fill=top[None]*np.ones((y1-y0,1,1))*(1+(g[:,None]-1)*.6)
rng=np.random.default_rng(1);fill+=rng.normal(0,1.6,fill.shape)
dm=np.asarray(Image.fromarray((np.pad((np.asarray(Image.open('scrape/dog_m.png'))>8),((0,0),(0,0)))*255).astype('uint8')).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(9))).astype(np.float32)/255
# bottle masks so they are kept
def bm(x0,x1):
    k=np.asarray(remove(im.crop((x0,2330,x1,3360)),session=s,only_mask=True)).astype(np.float32)/255;return k
FG=np.zeros((N,N),np.float32)
for x0,x1 in((1540,1870),(2590,2900)):
    k=bm(x0,x1);FG[2330:3360,x0:x1]=np.maximum(FG[2330:3360,x0:x1],k)
Image.fromarray((FG*255).astype('uint8')).resize((900,900)).save('scrape/fg_m.png')
pt=A[3182:3262,1960:2080].copy();w=np.clip((119-np.arange(120))/60,0,1)[None,:]*np.clip((79-np.arange(80))/40,0,1)[:,None]
w=w*(1-np.clip(FG[3182:3262,1822:1942]*1.1,0,1));A[3182:3262,1822:1942]=A[3182:3262,1822:1942]*(1-w[...,None])+pt*w[...,None]
ya,yb=Y0,3215;D=np.zeros((N,N),np.float32);D[ya:yb,X0:2700]=dm
D[3182:]=0;D*=1-np.clip(FG*1.2,0,1)
F=np.zeros_like(A);F[y0:y1,1780:2700]=fill
P=A*(1-D[...,None])+F*D[...,None]
Image.fromarray(P.clip(0,255).astype('uint8')).save('scrape/plate.png')
# table front + 2 neighbour bottles as foreground
T=np.zeros((N,N),np.float32);T[3182:]=1
al=np.maximum(FG,T);al[:,:1400]=0;al[:,3000:]=0
fg=Image.fromarray(A.clip(0,255).astype('uint8')).convert('RGBA');fg.putalpha(Image.fromarray((al*255).astype('uint8')))
fg=fg.crop((1540,2330,2900,3360));fg.save('scrape/fg.png');dog.save('scrape/dog.png');print(dog.size)
t=Image.open('scrape/plate.png').convert('RGBA');t.save
u=t.copy();u.alpha_composite(dog,(X0,Y0+40));u.alpha_composite(fg,(1540,2330))
o=Image.new('RGB',(2000,1000));cr=lambda z:z.convert('RGB').crop((1200,1900,3300,4000)).resize((1000,1000));o.paste(cr(t),(0,0));o.paste(cr(u),(1000,0));o.save('scrape/hero_t.jpg',quality=88);t.convert('RGB').crop((1700,3000,2700,3300)).save('scrape/edge.jpg')
