import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':1440,'height':900},ignore_https_errors=True);pg=await c.new_page()
        await pg.goto('https://moreson.co.za/',wait_until='load',timeout=45000);await pg.wait_for_timeout(1500)
        J='''()=>[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&/Your product's name|Uniquely cool|Image caption appears|Your headline/.test(e.textContent)&&e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})).length'''
        for t in ('Home','Shop','Contact'):
            for l in await pg.locator(f'header a:has-text("{t}"), nav a:has-text("{t}")').all():
                if await l.is_visible():
                    await l.hover();await pg.wait_for_timeout(700);print(t,await pg.evaluate(J));break
        print(await pg.evaluate('''()=>{const e=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/Uniquely cool/.test(e.textContent));let o=[];for(let x=e;x&&o.length<9;x=x.parentElement)o.push(x.tagName+'.'+x.className+' '+getComputedStyle(x).display);return o}'''))
        await b.close()
asyncio.run(main())
