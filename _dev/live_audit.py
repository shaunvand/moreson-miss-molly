import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,w,h,mob in(('d',1440,900,False),('m',390,844,True)):
            c=await b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob,ignore_https_errors=True)
            pg=await c.new_page(); err=[];tot=[0,0]
            pg.on('console',lambda m:err.append(m.text[:160]) if m.type=='error' else None)
            async def r(resp):
                try:tot[0]+=len(await resp.body());tot[1]+=1
                except Exception:pass
            pg.on('response',r)
            await pg.goto('https://moreson.co.za/',wait_until='load',timeout=60000); await pg.wait_for_timeout(4000)
            H=await pg.evaluate('document.documentElement.scrollHeight')
            y=0
            while y<H: await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(250);y+=h
            await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'live_{n}.png',full_page=True)
            vis=await pg.evaluate('''()=>{const keys=["Your product's name","Uniquely cool","doesn’t currently include any content","Your headline","Image caption appears","Add your deal","mischevious","collection full today","Forget flat personalities","From the flirtatious","We believe great taste","18","drink responsibly"];
            const o={};const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){for(const k of keys)if(n.data.includes(k)){const e=n.parentElement;if(['SCRIPT','STYLE'].includes(e.tagName))continue;const r=e.getBoundingClientRect();const v=e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})&&r.width>1&&r.height>1&&r.right>0&&r.left<innerWidth;(o[k]=o[k]||[]).push([v,Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)])}}
            o.ig=[...document.querySelectorAll('a[href*=instagram]')].map(a=>[a.getAttribute('href'),a.href,a.checkVisibility(),a.innerText.trim()]);o.noalt=[...document.images].filter(i=>!i.alt).length+'/'+document.images.length;return o}''')
            print(n,'height',H,'bytes',tot,'errs',len(err),err[:4]);print(json.dumps(vis,indent=0,ensure_ascii=False))
            await c.close()
        await b.close()
asyncio.run(main())
