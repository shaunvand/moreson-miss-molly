import asyncio
from playwright.async_api import async_playwright
L=dict(lelude='https://www.lelude.co.za/',colmant='https://www.colmant.co.za/',beck='https://grahambeck.com/',cabriere='https://www.cabriere.co.za/')
async def one(b,n,u):
    try:
        c=await b.new_context(viewport={'width':1280,'height':800},ignore_https_errors=True);p=await c.new_page();await p.goto(u,timeout=30000,wait_until='domcontentloaded');await p.wait_for_timeout(5000);await p.screenshot(path=f'comp_{n}.jpg',type='jpeg',quality=60)
        t=(await p.evaluate('document.body.innerText')); print(n,'AGE' if any(k in t.lower() for k in('legal drinking','over 18','18 years','of age','under 18','under the age')) else 'no-age',t[:300].replace('\n',' | '))
    except Exception as e: print(n,str(e)[:100])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();await asyncio.gather(*[one(b,n,u) for n,u in L.items()]);await b.close()
asyncio.run(main())
