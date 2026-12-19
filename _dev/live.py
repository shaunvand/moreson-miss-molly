import time,urllib.request
from playwright.sync_api import sync_playwright
from pathlib import Path
U='https://shaunvand.github.io/moreson-miss-molly/'
want=(Path(__file__).parent.parent/'index.html').read_text(encoding='utf-8').split('site.css?v=')[1][:10]
for i in range(9):
    try:
        if want in urllib.request.urlopen(U+f'?{time.time()}',timeout=8).read().decode():print('live build ok');break
    except Exception:pass
    time.sleep(6)
else:print('NOT UPDATED')
W="performance.getEntriesByType('resource').concat(performance.getEntriesByType('navigation')).reduce((a,r)=>a+r.transferSize,0)"
with sync_playwright() as pw:
    b=pw.chromium.launch();R={}
    for n,w,h,m in(('desktop',1440,900,False),('phone',390,844,True)):
        c=b.new_context(viewport={'width':w,'height':h},is_mobile=m,has_touch=m);p=c.new_page();E=[];ext=set()
        p.on('console',lambda x:E.append(x.text) if x.type=='error' else None);p.on('pageerror',lambda e:E.append(str(e)))
        p.on('response',lambda r:(E.append(f'{r.status} {r.url}') if r.status>=400 else None,ext.add(r.url) if 'shaunvand.github.io' not in r.url and r.url.startswith('http') else None))
        t=time.time();p.goto(U,wait_until='load');s=time.time()-t;i=p.evaluate(W);p.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')");p.wait_for_timeout(2500);R[n]=p.evaluate(W);print(n,'load',round(s,2),'initial',i,'all',R[n],'err',E,'ext',ext)
    H=Path('findings.html').read_text(encoding='utf-8').replace('{{NEW}}',f"{R['phone']/1e6:.1f}");Path('findings_out.html').write_text(H,encoding='utf-8')
    q=b.new_page();q.goto(Path('findings_out.html').resolve().as_uri());q.wait_for_timeout(600);q.pdf(path=r'C:\Users\shaun\Desktop\Moreson_website_review.pdf',prefer_css_page_size=True,print_background=True)
    q.set_viewport_size({'width':794,'height':2246});q.screenshot(path='shots/pdf.png');print('overflow',q.evaluate("[...document.querySelectorAll('.p')].map(e=>e.scrollHeight-e.clientHeight)"));b.close()
