import re,json,os,urllib.request,io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
UA={'User-Agent':'Mozilla/5.0 Chrome/131 Safari/537.36'}
urls=set()
for p in json.load(open('scrape/products.json',encoding='utf-8'))['products']:
    for i in p['images']: urls.add(i['src'])
h=open('scrape/home.html',encoding='utf-8').read()
for m in re.findall(r'(?://|https://)[^"\'\s\\]+?/(?:files|products|collections)/[^"\'\s?\\]+\.(?:jpe?g|png|webp|svg)(?:\?v=\d+)?',h):
    u=m if m.startswith('http') else 'https:'+m
    u=re.sub(r'_(\{width\}x|\d+x\d*(?:_crop_\w+)?(?:@2x)?|large|medium|small|grande|master)(?=\.\w+(\?|$))','',u); urls.add(u)
urls|={'https://cdn.shopify.com/s/files/1/0211/8204/collections/Moreson_Final_Comps_000001.jpg'}
def g(u):
    f='img/'+u.split('?')[0].split('/')[-1]
    try:
        if not os.path.exists(f):
            s=u+('&' if '?' in u else '?')+'width=2400'
            open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(s,headers=UA),timeout=40).read())
        return f
    except Exception as e: return (u,str(e))
r=list(ThreadPoolExecutor(8).map(g,sorted(urls)))
ok=sorted({x for x in r if isinstance(x,str)});print([x for x in r if not isinstance(x,str)])
W=230;S=Image.new('RGB',(W*7,(W+16)*((len(ok)+6)//7)),'#ccc');d=ImageDraw.Draw(S)
for k,f in enumerate(ok):
    try:
        i=Image.open(f);print(f,i.size,i.mode);i=i.convert('RGBA');i.thumbnail((W,W));x,y=k%7*W,k//7*(W+16);S.paste(i,(x,y+16),i);d.text((x+2,y+2),f[4:40],fill='black')
    except Exception as e:print(f,e)
S.save('scrape/sheet.jpg',quality=85)
