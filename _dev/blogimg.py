import re,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
UA={'User-Agent':'Mozilla/5.0 Chrome/131 Safari/537.36'};os.makedirs('farm',exist_ok=True)
base='https://moreson.co.za/blogs/moreson/'
S=['a-walk-around-the-farm','7805515-miss-molly','7805561-miss-molly-update','7805471-introducing-miss-molly-bubbly','a-river-runs-through-it','71135493-take-me-to-the-river','harvest-2018-moreson-franschhoek-part-1','73220165-harvest-2016','miss-mollys-nose-knows','miss-molly-stars-at-the-franschhoek-bastille-festival-2017','76444165-vote-for-miss-molly','7805575-the-morning-walk','a-vineyard-eulogy-for-b7','116028997-off-the-grid','de-gorgeous','48629829-our-new-disgorging-line','summer-dreaming','7805493-snow-on-the-franschhoek-mountains','14191293-snoopy-the-poop-friedman','48622725-building-for-the-future-at-moreson','71352709-an-ode-to-dogs','71757061-the-dog-s-nose-knows']
import glob
def pg(f):
    t=open(f,encoding='utf-8',errors='replace').read();i=t.find('Related Blog');b=t[max(0,i-14000):i]
    return [(os.path.basename(f),u) for u in dict.fromkeys(re.findall(r'(?:src|href)="([^"]+?\.(?:jpe?g|png)[^"]*)"',b)) if 'logo' not in u.lower()][:8]
S=glob.glob('scrape/blog/*.html')
L=[x for r in ThreadPoolExecutor(8).map(pg,S) for x in r]
def g(x):
    k,(s,u)=x;u='https:'+u if u.startswith('//') else u.replace('http:','https:')
    u=re.sub(r'_(large|medium|grande|1024x1024)(?=\.)','',u);f=f'farm/{k:02d}.jpg'
    try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read());return k,f,s,Image.open(f).size
    except Exception as e:return None
R=[r for r in ThreadPoolExecutor(8).map(g,enumerate(L)) if r];W=200
sh=Image.new('RGB',(W*8,(W+14)*((len(R)+7)//8)),'#ccc');d=ImageDraw.Draw(sh)
for j,(k,f,s,z) in enumerate(R):
    i=Image.open(f).convert('RGB');i.thumbnail((W,W));sh.paste(i,(j%8*W,j//8*(W+14)+14));d.text((j%8*W,j//8*(W+14)),f'{k} {z[0]} {s[:20]}',fill='black')
sh.save('scrape/farm.jpg',quality=80);print(len(R))
