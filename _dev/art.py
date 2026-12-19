import sys,re,html
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8',errors='replace').read()
    m=re.search(r'<article.*?</article>',t,re.S) or re.search(r'(?s)<div class="[^"]*(?:article|rte|blog)[^"]*".*?<footer',t)
    b=m.group(0) if m else t
    d=re.search(r'"datePublished":\s*"([^"]+)',t)
    imgs=set(re.findall(r'(?:src|data-src)="([^"]+?\.(?:jpe?g|png)[^"]*)"',b))
    b=re.sub(r'(?s)<(script|style|svg|noscript).*?</\1>',' ',b)
    b=html.unescape(re.sub(r'<[^>]+>',' ',b)); b=re.sub(r'\s+',' ',b)
    print('=====',f,d.group(1) if d else '');print(b[:2600]);print('IMGS',list(imgs)[:8])
