from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for n,w,h,m in(('d',1440,900,False),('m',390,844,True)):
        c=b.new_context(viewport={'width':w,'height':h},is_mobile=m,has_touch=m);p=c.new_page();R=[];p.on('response',lambda r:R.append(r));p.goto('https://shaunvand.github.io/moreson-miss-molly/?age=ok',wait_until='load');p.wait_for_timeout(1500)
        p.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')");p.wait_for_timeout(2500);t=0
        for r in R:
            try:t+=len(r.body())
            except Exception:pass
        print(n,t,len(R))
