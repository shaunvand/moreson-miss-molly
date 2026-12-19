import numpy as np
from rembg import remove,new_session
from PIL import Image,ImageFilter
s=new_session('u2net')
O='../assets/img/'
# hero: dog between the bottles
im=Image.open('full/Moreson_Final_Comps_000002.jpg').convert('RGB')
box=(1780,2120,2700,3215)   # generous crop
c=im.crop(box); m=remove(c,session=s,only_mask=True,post_process_mask=False); m.save('scrape/dog_m.png')
t=c.convert('RGBA');t.putalpha(m);bg=Image.new('RGBA',c.size,(40,120,200,255));bg.alpha_composite(t);bg.convert('RGB').save('scrape/dog_t.jpg')
# bottles: straight product shots
for f,n in (('img/Miss_Moly_Bubbly_CapClas_Brut_1.png','bubbly'),('img/Miss_Moly_BdB_CC_2021_1.png','bdb'),('full/MissMolyPetitRoseCCBrut.jpg','rose')):
    i=Image.open(f)
    if i.mode!='RGBA' or np.array(i)[...,3].min()>250:
        r=i.convert('RGB');k=remove(r,session=s,only_mask=True);i=r.convert('RGBA');i.putalpha(k)
    a=np.array(i);print(n,i.size,i.getbbox(),a[...,3].min());i=i.crop(i.getchannel('A').point(lambda v:255*(v>20)).getbbox());i.save(f'scrape/{n}.png')
S=Image.new('RGB',(1500,1300),(40,120,200));x=0
for n in('bubbly','rose','bdb'):
    i=Image.open(f'scrape/{n}.png');i.thumbnail((430,1250));S.paste(i,(x+20,20),i);x+=480
S.save('scrape/bot.jpg')
