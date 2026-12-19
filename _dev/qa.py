"""python qa.py d|m|t|l|r|w [url] : viewport screenshots down the page + overflow/console/broken-image checks"""
import sys,asyncio,functools,threading,http.server,os
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
R=Path(__file__).resolve().parent.parent;os.makedirs(R/'_dev/shots',exist_ok=True)
Z=dict(d=(1440,900,0),m=(390,844,1),t=(820,1180,1),l=(1366,650,0),r=(1440,900,0),w=(1920,1080,0),s=(360,640,1))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();return f'http://127.0.0.1:{s.server_port}/'
async def one(b,k,u):
    w,h,mob=Z[k];c=await b.new_context(viewport={'width':w,'height':h},is_mobile=bool(mob),has_touch=bool(mob),reduced_motion='reduce' if k=='r' else 'no-preference')
    p=await c.new_page();err=[];p.on('console',lambda m:err.append(m.text[:150]) if m.type=='error' else None);p.on('pageerror',lambda e:err.append(str(e)[:150]));p.on('response',lambda r:err.append(f'{r.status} {r.url}') if r.status>=400 else None)
    await p.goto(u+'?age=ok',wait_until='load');await p.wait_for_timeout(3600)
    n=0;F=[];y=0;step=int(h*.8)
    while True:
        f=R/f'_dev/shots/{k}{n:02d}.jpg';await p.screenshot(path=str(f),type='jpeg',quality=70);F.append(f);n+=1
        H_=await p.evaluate('document.documentElement.scrollHeight');
        if y>=H_-h-2:break
        y=min(y+step,H_-h)
        if mob or k=='r': await p.evaluate(f'scrollTo(0,{y})')
        else:
            for _ in range(5): await p.mouse.wheel(0,step/5);await p.wait_for_timeout(40)
            y=await p.evaluate('scrollY') if False else y
        await p.wait_for_timeout(900)
    o=await p.evaluate('''()=>({over:document.documentElement.scrollWidth-innerWidth,broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src),small:[...document.querySelectorAll('main *,footer *')].filter(e=>!e.closest('svg')&&e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType==3&&n.data.trim())&&parseFloat(getComputedStyle(e).fontSize)<15).length})''')
    print(k,'frames',n,'height',H_,o,'ERR',err[:5]);await c.close()
    cols=4 if w>h else 7;tw=470 if w>h else 260;th=round(tw*h/w)
    for s in range(0,n,cols*3):
        part=F[s:s+cols*3];im=Image.new('RGB',(cols*tw,-(-len(part)//cols)*th))
        for i,f in enumerate(part): im.paste(Image.open(f).resize((tw-4,th-4)),(i%cols*tw,i//cols*th))
        im.save(R/f'_dev/shots/sheet_{k}{s//(cols*3)}.jpg',quality=82)
async def main():
    ks=sys.argv[1] if len(sys.argv)>1 else 'd';u=sys.argv[2] if len(sys.argv)>2 else serve()
    async with async_playwright() as pw:
        b=await pw.chromium.launch();await asyncio.gather(*[one(b,k,u) for k in ks]);await b.close()
asyncio.run(main())
