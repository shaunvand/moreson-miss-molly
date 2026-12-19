import asyncio,sys
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
sys.argv=['x'];src=open(Path(__file__).parent/'qa.py',encoding='utf-8').read().split('async def one')[0];exec(src)
async def shot(b,n,w,h,mob,js,q='?age=ok',wait=3700):
    c=await b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob);p=await c.new_page();await p.goto(U+q,wait_until='load');await p.wait_for_timeout(wait)
    if js: 
        await p.evaluate(js);await p.wait_for_timeout(1800)
    await p.screenshot(path=str(R/f'_dev/shots/s_{n}.jpg'),type='jpeg',quality=80)
    if n.startswith('h'):
        o=await p.evaluate('''()=>{const r=s=>document.querySelector(s).getBoundingClientRect();const d=document.querySelector('.dog').getBoundingClientRect(),h=[...document.querySelectorAll('.ln>span')].pop().getBoundingClientRect(),b=r('.hero-b p'),f=r('.fg');return {h1b:Math.round(h.bottom-h.height*.22),tiara:Math.round(d.top),h1r:Math.round(h.right),copyTop:Math.round(b.top),bottleBase:Math.round(f.bottom),sw:document.documentElement.scrollWidth}}''');print(n,w,h,o)
    await c.close()
async def main():
    global U;U=serve()
    S=lambda s,o=0:f"(()=>{{const e=document.querySelector('{s}');let y=0,x=e;if(getComputedStyle(e).position=='sticky'){{y=e.parentNode.offsetTop;for(let k of e.parentNode.children){{if(k==e)break;y+=k.offsetHeight}}}}else y=e.getBoundingClientRect().top+scrollY;scrollTo(0,y+{o})}})()"
    J=[('h_d',1440,900,False,None),('h_w',1920,1080,False,None),('h_l',1366,650,False,None),('h_t',820,1180,True,None),('h_m',390,844,True,None),('h_s',360,640,True,None),('h_n',1024,768,False,None),('h_mw',844,390,True,None),
       ('w1',1440,900,False,S('.bubbly')),('w2',1440,900,False,S('.rose')),('w3',1440,900,False,S('.bdb')),('w2l',1366,650,False,S('.rose')),('gate',1440,900,False,None),('gatem',390,844,True,None)]
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        sem=asyncio.Semaphore(5)
        async def g(j):
            async with sem: await shot(b,*j,q='' if j[0].startswith('gate') else '?age=ok',wait=900 if j[0].startswith('gate') else 3700)
        await asyncio.gather(*[g(j) for j in J]);await b.close()
    def sheet(N,o,W,H,c):
        im=Image.new('RGB',(W*c,H*-(-len(N)//c)))
        for i,n in enumerate(N):
            k=Image.open(R/f'_dev/shots/s_{n}.jpg');k.thumbnail((W-6,H-6));im.paste(k,(i%c*W,i//c*H))
        im.save(R/f'_dev/shots/{o}.jpg',quality=85)
    sheet(['h_w','h_l','h_n','h_t','h_m','h_s','h_mw','gatem'],'hs',480,480,4);sheet(['w1','w2','w3','w2l','gate','h_d'],'ws',760,480,2)
asyncio.run(main())
