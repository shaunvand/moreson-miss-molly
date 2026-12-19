import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import sys;src=open(Path(__file__).parent/'qa.py',encoding='utf-8').read().split('async def one')[0];exec(src)
async def main():
    U=serve()
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1200,'height':630});await p.goto(U+'?age=ok');await p.add_style_tag(content='.top,.hero-b,.tw{display:none!important}.hero{--hide:.16!important}.hero-t{top:44px!important}');await p.wait_for_timeout(4200);await p.screenshot(path=str(R/'assets/img/og.jpg'),type='jpeg',quality=84)
        p=await b.new_page(viewport={'width':1440,'height':900});await p.goto(U+'?age=ok');await p.wait_for_timeout(4000);await p.screenshot(path=str(R/'_dev/shots/edge2.png'),clip=dict(x=520,y=560,width=460,height=200))
        for n,s in(('g','.guide'),('f','.farm')):
            await p.evaluate(f"scrollTo(0,document.querySelector('{s}').getBoundingClientRect().top+scrollY)");await p.wait_for_timeout(2000);await p.screenshot(path=str(R/f'_dev/shots/x_{n}.jpg'),type='jpeg')
        await b.close()
asyncio.run(main())
