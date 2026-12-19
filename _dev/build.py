"""Build index.html. Run from anywhere: python _dev/build.py"""
import json,random,time,math
from pathlib import Path
R=Path(__file__).resolve().parent.parent
BASE='https://shaunvand.github.io/moreson-miss-molly/'
S='https://moreson.co.za'
r=random.Random(7)
WM='https://winemag.co.za/wine/best/cap-classique-2025/'
DC='https://www.decanter.com/wine-reviews/south-africa/franschhoek/moreson-petit-rose-miss-molly-franschhoek-south-africa-7025/'

def cap(score,col,ink):
    n=28;pts=[]
    for i in range(n*2):
        a=math.pi*i/n;q=96 if i%2 else 88;pts.append(f'{100+q*math.cos(a):.1f} {100+q*math.sin(a):.1f}')
    d='M'+'L'.join(pts)+'Z'
    return f'<svg class="cap" viewBox="0 0 200 200" aria-hidden="true"><path d="{d}" fill="{col}"/><circle cx="100" cy="100" r="80" fill="none" stroke="{ink}" stroke-opacity=".35" stroke-width="1.5"/><path d="M34 78A70 70 0 0 1 96 30" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="5" stroke-linecap="round"/><text x="100" y="131" text-anchor="middle" font-family="Rozha One" font-size="86" fill="{ink}">{score}</text></svg>'
M=[('93','#1f4a2c','#f5e3bd','Blanc de Blancs 2021','First place in the Winemag Cap Classique Report 2025, tasted blind against 37 others.',WM,'Read the report'),
('91','#dcb27c','#1c1110','Bubbly','Best buy in the same report: the best quality for its price.',WM,'Read the report'),
('90','#a9142c','#ffe9e2','Petit Rosé','Decanter called it sassy, and “very quaffable”.',DC,'Read the review')]
marks='\n'.join(f'<li>{cap(a,b,c)}<div><h3>{n}<span class="vh">, {a} points</span></h3><p>{t}</p><a href="{u}" rel="noopener">{l}</a></div></li>' for a,b,c,n,t,u,l in M)

P=[dict(k='bubbly',n='Bubbly',lead='Crisp apple, lemon and lime, then biscuit. This is the one for a long Tuesday.',g='Chardonnay',l='12 months',pr=1539,q=12,u='/products/miss-molly-bubbly-12-bottle-box-edition',alt='A Weimaraner in a tiara looks at a bottle of Miss Molly Bubbly'),
dict(k='rose',n='Petit Rosé',lead='Ripe pomegranate, fresh strawberries and the slightest hint of orange peel. Dress code: diamonds.',g='Pinot Noir and Chardonnay',l='12 to 18 months',pr=1539,q=12,u='/products/miss-molly-petit-rose-12-bottle-box-edition',alt='A Weimaraner in a diamond necklace stands beside a bottle of Petit Rosé on a chequerboard floor'),
dict(k='bdb',n='Blanc de Blancs',lead='All Chardonnay, all from 2021. Sharp citrus, a crisp mineral finish, and three years of patience.',g='Chardonnay, 2021',l='3 years',pr=1795,q=6,u='/products/miss-molly-blanc-de-blancs-15-12-bottle-box-edition',alt='A bottle of Blanc de Blancs among glasses, corks and wire cages in hard sunlight')]
rand=lambda v:f'R{v:,}'
wines='\n'.join(f'''<article class="wine {p['k']}" aria-labelledby="w-{p['k']}">
<div class="floor" aria-hidden="true"></div>
<div class="ph"><picture><source media="(max-width:900px)" srcset="assets/img/w-{p['k']}-m.webp"><img src="assets/img/w-{p['k']}.webp" loading="lazy" width="1400" height="1400" alt="{p['alt']}"></picture></div>
<div class="bt" aria-hidden="true"><img class="shd" src="assets/img/shadow.webp" loading="lazy" width="260" height="860" alt=""><img class="b" src="assets/img/b-{p['k']}.webp" loading="lazy" width="440" height="1638" alt=""></div>
<div class="tx"><h3 id="w-{p['k']}">{p['n']}</h3><p class="lead">{p['lead']}</p>
<dl><div><dt>Grape</dt><dd>{p['g']}</dd></div><div><dt>Time on the yeast</dt><dd>{p['l']}</dd></div></dl>
<p class="buy"><a class="btn" href="{S+p['u']}">Buy a case of {p['q']}</a><b>{rand(p['pr'])}</b></p></div></article>''' for p in P)

grapes=''.join(f'<circle cx="{170+((i%9)*22)+(11 if (i//9)%2 else 0)}" cy="{92+(i//9)*19}" r="12.5" fill="{r.choice(["#b9c46a","#a7b557","#c8cf82"])}"/>' for i in range(36))
def jar(x,t,h,c): return f'<g transform="translate({x} 238)"><path class="drip" d="M50 -54V{120-h}" stroke="{c}" stroke-width="5"/><g class="fill"><rect x="4" y="{120-h}" width="92" height="{h}" fill="{c}"/></g><path d="M0 0V112Q0 122 10 122H90Q100 122 100 112V0" fill="none" stroke="#1c1110" stroke-width="4"/><text x="50" y="152" text-anchor="middle" font-family="Hanken Grotesk" font-weight="600" font-size="17" fill="#1c1110">{t}</text></g>'
press=f'<path d="M150 70V178H370V70" fill="none" stroke="#1c1110" stroke-width="5"/>{grapes}<g class="plate-p"><path d="M256 -60H264V52H256Z" fill="#1c1110"/><path d="M158 50H362V66H158Z" fill="#a9142c"/></g>'+jar(40,'Cuvée',92,'#f0d778')+jar(210,'Première taille',62,'#e2bd5c')+jar(380,'Deuxième taille',40,'#c9952f')
lees='<svg viewBox="0 0 100 372">'+''.join(f'<circle class="y" cx="{r.uniform(20,80):.0f}" cy="{r.uniform(190,350):.0f}" r="{r.uniform(1.2,2.8):.1f}" fill="#f3e2b4"/>' for _ in range(46))+'</svg>'

B=S+'/blogs/moreson/'
RAP=[('July 2011','Biting the help','Tried to eat the vet on three separate occasions. He turned out to be a big fan of her wines.',B+'7805531-miss-molly-1-vet-0'),
('March 2011','Landscaping, no permit','Metre-deep holes, all over the farm.',B+'7805515-miss-molly'),
('On file','Theft of one steak','Taken from the kitchen counter. She has since moved on to foie gras, a gift from fans.',S+'/pages/miss-molly-petit-rose-bubbly'),
('On file','Entering a bed uninvited','Then a full afternoon in the finest leather wingback chair.',S+'/pages/wine-overview-miss-molly-bubbly'),
('November 2016','Eating the harvest','She knows when the grapes are perfectly ripe. She proves it by having some.',B+'miss-mollys-nose-knows')]
rap='\n'.join(f'<li><span class="dt">{d}</span><div><h3>{h}</h3><p>{t} <a href="{u}" rel="noopener">See the file<span class="vh">: {h}</span></a></p></div><span class="stamp" aria-hidden="true">Guilty</span></li>' for d,h,t,u in RAP)

paw='<svg viewBox="0 0 40 40"><ellipse cx="20" cy="27" rx="9.5" ry="8"/><ellipse cx="7.5" cy="18" rx="4" ry="5.5" transform="rotate(-22 7.5 18)"/><ellipse cx="15" cy="10" rx="4" ry="6" transform="rotate(-8 15 10)"/><ellipse cx="25" cy="10" rx="4" ry="6" transform="rotate(8 25 10)"/><ellipse cx="32.5" cy="18" rx="4" ry="5.5" transform="rotate(22 32.5 18)"/></svg>'

X=P+[dict(k='drw',n='Dr Reason Why 2022',pr=1100,q=12,u='/products/copy-of-dr-reason-why-2022-12-bottle-edition')]
D=dict(bubbly='Cap Classique, brut',rose='Cap Classique, brut',bdb='Cap Classique, vintage 2021',drw='Unwooded Chardonnay, under the Môreson label')
rows='\n'.join(f'''<li><a href="{S+p['u']}"><span class="rb"><img src="assets/img/b-{p['k']}.webp" loading="lazy" alt="" width="{160 if p['k']=='drw' else 440}" height="{510 if p['k']=='drw' else 1638}"></span><span class="rn"><b>{p['n']}</b><small>{D[p['k']]}</small></span><span class="rc">Case of {p['q']}<small>about {rand(round(p['pr']/p['q']))} a bottle</small></span><span class="rp">{rand(p['pr'])}</span><span class="btn">Buy</span></a></li>''' for p in X)

def ridge(y,amp,seed,col,n=7):
    q=random.Random(seed);pts=[y+q.uniform(-amp,amp) for _ in range(5)];xs=[i*400 for i in range(5)]
    for _ in range(n-2):
        amp*=.52;nx,ny=[],[]
        for i in range(len(pts)-1):
            nx+=[xs[i],(xs[i]+xs[i+1])/2];ny+=[pts[i],(pts[i]+pts[i+1])/2+q.uniform(-amp,amp)]
        xs,pts=nx+[xs[-1]],ny+[pts[-1]]
    return '<path d="M-20 640'+''.join(f'L{x:.0f} {y:.0f}' for x,y in zip(xs,pts))+f'L1620 640Z" fill="{col}"/>'
vines=''.join(f'<path d="M{800+(i-14)*26} 500L{800+(i-14)*190} 640" stroke="{"#4f7a35" if i%2 else "#5f8b40"}" stroke-width="{6+abs(i-14)*.7:.1f}"/>' for i in range(29))
hills='<defs><radialGradient id="sg"><stop offset="0" stop-color="#fff3c4"/><stop offset=".55" stop-color="#ffd36b"/><stop offset="1" stop-color="#ffd36b" stop-opacity="0"/></radialGradient></defs><g id="sun"><circle cx="1130" cy="330" r="250" fill="url(#sg)" opacity=".6"/><circle cx="1130" cy="330" r="84" fill="#ffe28a"/></g>'+ridge(330,95,11,'#b98aa0')+ridge(400,60,5,'#8d6d8c')+ridge(465,26,9,'#5f7f55')+'<path d="M-20 498Q800 478 1620 498V640H-20Z" fill="#6f9a4b"/>'+vines

ld={"@context":"https://schema.org","@type":"ItemList","name":"Miss Molly Cap Classique","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Product","name":f"Miss Molly {p['n']}, case of {p['q']}","brand":{"@type":"Brand","name":"Miss Molly"},"description":p['lead'],"image":BASE+f"assets/img/b-{p['k']}.webp","offers":{"@type":"Offer","price":f"{p['pr']}.00","priceCurrency":"ZAR","availability":"https://schema.org/InStock","url":S+p['u']}}} for i,p in enumerate(P)]}
t=(R/'index.template.html').read_text(encoding='utf-8')
for k,v in dict(BASE=BASE,V=str(int(time.time())),JSONLD=json.dumps(ld,ensure_ascii=False),LW='380',LH='200',MARKS=marks,WINES=wines,PRESS=press,LEES=lees,RAP=rap,PAWS=paw*20,ROWS=rows,HILLS=hills).items(): t=t.replace('{{'+k+'}}',v)
assert '{{' not in t
import re
h,b=t.split('<body>');b=re.sub(r"(>[^<>]*)",lambda m:re.sub(r"(?<=\w)'(?=\w)",'’',m[1]),b);t=h+'<body>'+b
(R/'index.html').write_text(t,encoding='utf-8',newline='\n');print(len(t)//1024,'KB')
