import asyncio,sys
from pathlib import Path
from playwright.async_api import async_playwright
A=sys.argv[1] if len(sys.argv)>1 else '';src=open(Path(__file__).parent/'qa.py',encoding='utf-8').read().split('async def one')[0];exec(src)
async def main():
    U=A or serve()
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        async def gate():
            c=await b.new_context(viewport={'width':1280,'height':800});p=await c.new_page();await p.goto(U);await p.wait_for_timeout(500)
            op=lambda:p.evaluate("document.querySelector('#gate').open")
            print('gate open',await op(),'focus',await p.evaluate('document.activeElement.id'));await p.keyboard.press('Escape');await p.keyboard.press('Escape');await p.wait_for_timeout(200);print('after Esc still open',await op())
            await p.click('#gate-no');print('no ->',await p.inner_text('.gate-no h2'));await p.reload();await p.wait_for_timeout(400);print('reload asks again',await op());await p.keyboard.press('Enter');await p.wait_for_timeout(4300);print('yes closes',not await op(),'dog y',await p.evaluate("getComputedStyle(document.querySelector('.dogw')).transform"))
            await p.screenshot(path=str(R/'_dev/shots/after_gate.jpg'),type='jpeg');await p.reload();await p.wait_for_timeout(400);print('remembered',not await op())
            await p.evaluate("const r=document.querySelector('#cases');r.value=1;r.dispatchEvent(new Event('input'))");print(await p.inner_text('.calc label'),await p.inner_text('#c-r'))
            await p.evaluate("const r=document.querySelector('#cases');r.value=20;r.dispatchEvent(new Event('input'))");print(await p.inner_text('.calc label'),await p.inner_text('#c-r'),await p.locator('.paws .on').count())
            for h in ['wines','method','molly','guide-dogs','farm','shop']:
                await p.goto(U+'?x='+h);await p.wait_for_timeout(2600);await p.click(f'.top a[href="#{h}"]');await p.wait_for_timeout(2300);print(h,round(await p.evaluate(f"document.getElementById('{h}').getBoundingClientRect().top")),end=' | ')
            print();await c.close()
        async def mob():
            c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);p=await c.new_page();await p.goto(U+'?age=ok');await p.wait_for_timeout(3000);await p.tap('.burger');await p.wait_for_timeout(700);await p.screenshot(path=str(R/'_dev/shots/menu.jpg'),type='jpeg')
            await p.tap('#nav a[href="#guide-dogs"]');await p.wait_for_timeout(1200);print('menu link',round(await p.evaluate("document.getElementById('guide-dogs').getBoundingClientRect().top")),'closed',await p.evaluate("!document.documentElement.classList.contains('open')"))
            s=await p.evaluate("[...document.querySelectorAll('a,button,input')].filter(e=>e.checkVisibility()&&!e.closest('p')&&!e.matches('.skip')).map(e=>{const r=e.getBoundingClientRect();return [e.innerText||e.id,Math.round(r.height)]}).filter(x=>x[1]<40)");print('small targets',s);await c.close()
        async def nojs():
            c=await b.new_context(viewport={'width':1280,'height':800},java_script_enabled=False);p=await c.new_page();await p.goto(U);await p.wait_for_timeout(500);await p.screenshot(path=str(R/'_dev/shots/nojs.jpg'),type='jpeg');print('nojs text',len(await p.inner_text('main')));await c.close()
        await asyncio.gather(gate(),mob(),nojs());await b.close()
asyncio.run(main())
