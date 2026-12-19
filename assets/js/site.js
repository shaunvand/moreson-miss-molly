(()=>{
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)],root=document.documentElement;
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;

// age gate
const gate=$('#gate');let begin=()=>{};
const enter=()=>{begin();begin=()=>{}};
if(!root.classList.contains('aged')){
  gate.showModal();
  gate.addEventListener('cancel',e=>e.preventDefault());
  gate.addEventListener('keydown',e=>{if(e.key==='Escape')e.preventDefault()});
  $('#gate-yes').onclick=()=>{try{localStorage.setItem('mm18','1')}catch(e){}gate.classList.add('bye');setTimeout(()=>{gate.close();gate.classList.remove('bye')},still?0:580);enter()};
  $('#gate-no').onclick=()=>{$('.gate-ask').hidden=true;$('.gate-no').hidden=false;$('.gate-no a').focus()};
}

// menu and header
const bg=$('.burger'),menu=o=>{root.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''};
bg.onclick=()=>menu(!root.classList.contains('open'));
$$('#nav a').forEach(a=>a.addEventListener('click',()=>menu(false)));
addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
let ly=0;const top=$('#top');
addEventListener('scroll',()=>{const y=scrollY;top.classList.toggle('on',y>innerHeight*.1);top.style.transform=(y>ly&&y>innerHeight&&!root.classList.contains('open'))?'translateY(-100%)':'';ly=y},{passive:true});

// guide-dog sum: R1 a bottle, 12 bottles a case
const cs=$('#cases'),pw=$$('.paws svg');
const sum=()=>{const n=+cs.value;$('#c-n').textContent=n+(n===1?' case':' cases');$('#c-r').textContent='R'+n*12;pw.forEach((p,i)=>p.classList.toggle('on',i<n))};
cs.addEventListener('input',sum);sum();
if(still||!window.gsap){root.classList.add('rdy');return}

gsap.registerPlugin(ScrollTrigger);ScrollTrigger.config({ignoreMobileResize:true});
if(matchMedia('(pointer:fine)').matches&&window.Lenis){const l=new Lenis({anchors:true});l.on('scroll',ScrollTrigger.update);gsap.ticker.add(t=>l.raf(t*1000));gsap.ticker.lagSmoothing(0)}

// hero: the sun comes up, then she does
gsap.set('.dawn',{opacity:.88});gsap.set('.dogw',{yPercent:104});gsap.set('.ln>span',{yPercent:125});gsap.set('.hero-b>*',{opacity:0,y:18});gsap.set('.sp',{scale:0,transformOrigin:'50% 50%'});
root.classList.add('rdy');
const tl=gsap.timeline({paused:true});
tl.to('.dawn',{opacity:0,duration:1.9,ease:'sine.inOut'},0)
 .to('.ln>span',{yPercent:0,duration:1,stagger:.16,ease:'power4.out'},.75)
 .to('.dogw',{yPercent:62,duration:.5,ease:'power2.out'},1.15)
 .to('.hero-b>*',{opacity:1,y:0,duration:.6,stagger:.08,ease:'power2.out'},1.7)
 .to('.dogw',{yPercent:0,duration:.75,ease:'back.out(1.5)'},2.05)
 .add(()=>gsap.to('.sp',{scale:1,duration:.45,stagger:{each:.5,repeat:-1,repeatDelay:1.2,yoyo:true},ease:'power2.out'}),2.7);
begin=()=>tl.play();if(root.classList.contains('aged'))enter();
gsap.fromTo('.dog,.tw',{yPercent:0},{yPercent:70,ease:'none',scrollTrigger:{trigger:'.hero',start:'40% top',end:'bottom top',scrub:true}});
gsap.to('.hero-t',{yPercent:-40,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});

// scores
$$('.marks li').forEach(li=>gsap.from($('.cap',li),{rotation:-200,scale:.2,duration:1.1,ease:'back.out(1.4)',scrollTrigger:{trigger:li,start:'top 88%'}}));

// the sun crosses each wine, so its shadow swings round
$$('.wine').forEach((w,i)=>{
  const s=i%2?-1:1;
  gsap.fromTo($('.shd',w),{skewX:-62*s,scaleY:.5},{skewX:46*s,scaleY:.7,ease:'none',scrollTrigger:{trigger:w,start:'top bottom',end:()=>'+='+innerHeight*2,scrub:true}});
  gsap.fromTo($('.ph img',w),{yPercent:-10},{yPercent:0,ease:'none',scrollTrigger:{trigger:w,start:'top bottom',end:()=>'+='+innerHeight*2,scrub:true}});
  gsap.from($('.bt .b',w),{yPercent:-12,rotation:5*s,transformOrigin:'50% 100%',duration:.9,ease:'bounce.out',scrollTrigger:{trigger:w,start:'top 45%'}});
});
gsap.fromTo('.guide-ph img',{yPercent:-10},{yPercent:0,ease:'none',scrollTrigger:{trigger:'.guide',start:'top bottom',end:'bottom top',scrub:true}});

// method: press, lay down, tip, pop
const st=$$('.step'),at=(i,a='top 70%',b='top 20%')=>({trigger:st[i],start:a,end:b,scrub:.6});
gsap.set('.fill',{scaleY:0,transformOrigin:'50% 100%'});gsap.set('.drip',{opacity:0});
gsap.timeline({scrollTrigger:{trigger:'.method',start:'top 55%',end:()=>'+='+innerHeight*1.05,scrub:.6}})
 .to('.plate-p',{y:34,duration:1,ease:'none'},0).to('.drip',{opacity:1,duration:.1},.1).to('.fill',{scaleY:1,duration:.9,stagger:.12,ease:'none'},.12).to('.drip',{opacity:0,duration:.1},1.15);
gsap.timeline({scrollTrigger:at(1)}).to('.press',{opacity:0,y:-60,duration:.35},0).fromTo('#bot',{opacity:0},{opacity:1,duration:.25},.3);
gsap.timeline({scrollTrigger:at(1,'top 55%','top 15%')}).fromTo('#bot',{rotation:20},{rotation:90,ease:'power1.inOut'});
gsap.timeline({scrollTrigger:at(2,'top 75%','top 10%')}).fromTo('#bot',{rotation:90},{rotation:158,duration:.6,ease:'power1.inOut',immediateRender:false},0).to('.y',{attr:{cy:i=>8+i%7*6,cx:i=>42+i%9*2},duration:.6,stagger:.006,ease:'power1.in'},.2);
gsap.timeline({scrollTrigger:at(3,'top 85%','top 35%')}).fromTo('#bot',{rotation:158},{rotation:360,duration:.7,ease:'power2.inOut',immediateRender:false},0).to('.lees',{opacity:0,duration:.1},.62);
const cv=$('#fizz'),cx=cv.getContext('2d');let pt=[],on=false,run=false;
const tick=()=>{
  cx.clearRect(0,0,600,700);
  if(on&&pt.length<170)for(let k=0;k<4;k++)pt.push({x:300,y:700,vx:(Math.random()-.5)*7,vy:-9-Math.random()*13,r:2+Math.random()*8,l:1});
  pt=pt.filter(p=>p.l>0&&p.y<720);
  for(const p of pt){p.x+=p.vx;p.y+=p.vy;p.vy+=.28;p.l-=.011;cx.globalAlpha=Math.max(0,Math.min(1,p.l*1.6));cx.fillStyle='#fff6dc';cx.beginPath();cx.arc(p.x,p.y,p.r,0,7);cx.fill()}
  if(on||pt.length)requestAnimationFrame(tick);else{run=false;cx.clearRect(0,0,600,700)}
};
ScrollTrigger.create({trigger:st[3],start:'top 38%',end:'bottom 10%',onToggle:s=>{on=s.isActive;if(on&&!run){run=true;tick()}}});

// rap sheet stamps
$$('.stamp').forEach(s=>gsap.from(s,{scale:2.6,opacity:0,duration:.28,ease:'power4.in',scrollTrigger:{trigger:s.parentNode,start:'top 72%'}}));

// sunrise over the farm
gsap.fromTo('#sun',{y:230},{y:-150,ease:'none',scrollTrigger:{trigger:'.farm',start:'top 70%',end:'bottom bottom',scrub:true}});
gsap.from('.card',{y:120,rotation:i=>i?-14:14,duration:.9,stagger:.12,ease:'power3.out',scrollTrigger:{trigger:'.cards',start:'top 85%'}});
document.fonts.ready.then(()=>ScrollTrigger.refresh());
})();
