(function(){
function ready(fn){if(document.readyState!=='loading'){fn();}else{document.addEventListener('DOMContentLoaded',fn);}}
function initReveal(){
if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){return;}
var sel='main section .section-head, main section .grid > *, main section .steps > li, main section .gallery > figure, main section .feature, main section .banner .container > *, main section .kvs > *, main section .table-wrap, main section .two-col > *, main section .stats-grid > *, main section .why-grid > *, main section .process-steps > li, main section .industry-grid > *';
var els=[];
var sections=Array.prototype.slice.call(document.querySelectorAll('main section'));
document.querySelectorAll(sel).forEach(function(el){
if(el.closest('.hero')||el.classList.contains('reveal')){return;}
var dir='reveal-up';
if(el.classList.contains('section-head')){
var sec=el.closest('section');
dir=(sections.indexOf(sec)%2===0)?'reveal-l':'reveal-r';
}else if(el.matches('.banner .container > *, .kvs > *, .table-wrap')){
dir='reveal-up';
}else{
var p=el.parentNode;
var idx=p?Array.prototype.indexOf.call(p.children,el):0;
dir=(idx%2===0)?'reveal-l':'reveal-r';
}
el.classList.add('reveal',dir);
el.addEventListener('transitionend',function onEnd(ev){
if(ev.target===el&&ev.propertyName==='opacity'){el.style.transitionDelay='0ms';el.removeEventListener('transitionend',onEnd);}
});
els.push(el);
});
if(!els.length){return;}
if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('is-visible');});return;}
var io=new IntersectionObserver(function(entries){
entries.forEach(function(en){
if(en.isIntersecting){en.target.classList.add('is-visible');io.unobserve(en.target);}
});
},{threshold:0.12,rootMargin:'0px 0px -6% 0px'});
els.forEach(function(el){
var parent=el.parentNode;
var idx=parent?Array.prototype.indexOf.call(parent.children,el):0;
el.style.transitionDelay=Math.min(idx,8)*60+'ms';
io.observe(el);
});
}
function initCounters(){
var els=document.querySelectorAll('.stat-num[data-count]');
if(!els.length){return;}
function finalText(el){return (el.getAttribute('data-count')||'0')+(el.getAttribute('data-suffix')||'');}
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(reduce||!('IntersectionObserver' in window)||!window.requestAnimationFrame){
els.forEach(function(el){el.textContent=finalText(el);});
return;
}
function run(el){
var target=parseFloat(el.getAttribute('data-count'))||0;
var suffix=el.getAttribute('data-suffix')||'';
var dur=1600;
var startTime=null;
function step(ts){
if(startTime===null){startTime=ts;}
var p=Math.min((ts-startTime)/dur,1);
var eased=1-Math.pow(1-p,3);
el.textContent=Math.round(target*eased)+suffix;
if(p<1){requestAnimationFrame(step);}else{el.textContent=target+suffix;}
}
requestAnimationFrame(step);
}
var io=new IntersectionObserver(function(entries){
entries.forEach(function(en){
if(en.isIntersecting){run(en.target);io.unobserve(en.target);}
});
},{threshold:0.4});
els.forEach(function(el){el.textContent='0'+(el.getAttribute('data-suffix')||'');io.observe(el);});
}
function initPageFx(){
var progress=document.getElementById('scrollProgress');
var header=document.querySelector('header.site');
var toTop=document.getElementById('toTop');
var ticking=false;
function update(){
var top=window.pageYOffset||document.documentElement.scrollTop||0;
var max=document.documentElement.scrollHeight-window.innerHeight;
if(progress){progress.style.width=(max>0?Math.min(top/max*100,100):0)+'%';}
if(header){header.classList.toggle('is-scrolled',top>8);}
if(toTop){toTop.classList.toggle('is-visible',top>480);}
ticking=false;
}
function onScroll(){
if(!ticking){ticking=true;window.requestAnimationFrame(update);}
}
window.addEventListener('scroll',onScroll,{passive:true});
window.addEventListener('resize',onScroll);
if(toTop){toTop.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});}
update();
}
function initCart(){
var openBtn=document.getElementById('cartOpen');
var drawer=document.getElementById('cartDrawer');
var overlay=document.getElementById('cartOverlay');
var closeBtn=document.getElementById('cartClose');
var itemsEl=document.getElementById('cartItems');
var countEl=document.getElementById('cartCount');
var emptyEl=document.getElementById('cartEmpty');
if(!drawer||!itemsEl){return;}
var KEY='nexa_cart_v1';
function load(){try{var v=JSON.parse(localStorage.getItem(KEY));return Array.isArray(v)?v:[];}catch(e){return[];}}
function save(list){try{localStorage.setItem(KEY,JSON.stringify(list));}catch(e){}}
function esc(s){return String(s).replace(/[&<>"']/g,function(ch){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch];});}
function totalQty(list){return list.reduce(function(n,it){return n+(it.qty||1);},0);}
function updateCount(list){var n=totalQty(list);if(countEl){countEl.textContent=n;countEl.classList.toggle('is-empty',n===0);}}
function render(){
var list=load();
itemsEl.innerHTML='';
if(emptyEl){emptyEl.style.display=list.length?'none':'block';}
list.forEach(function(it,idx){
var row=document.createElement('div');row.className='cart-item';
row.innerHTML='<div class="cart-item-info"><strong>'+esc(it.name)+'</strong><span class="cart-qty">Qty: '+(it.qty||1)+'</span><a href="'+esc(it.href)+'">View details</a></div><button class="cart-remove" type="button" data-i="'+idx+'">Remove</button>';
itemsEl.appendChild(row);
});
updateCount(list);
}
function open(){
drawer.classList.add('open');drawer.setAttribute('aria-hidden','false');
if(overlay){overlay.hidden=false;overlay.classList.add('show');}
if(openBtn){openBtn.setAttribute('aria-expanded','true');}
document.body.style.overflow='hidden';
}
function close(){
drawer.classList.remove('open');drawer.setAttribute('aria-hidden','true');
if(overlay){overlay.classList.remove('show');overlay.hidden=true;}
if(openBtn){openBtn.setAttribute('aria-expanded','false');}
document.body.style.overflow='';
}
document.querySelectorAll('.btn-add').forEach(function(btn){
btn.addEventListener('click',function(e){
e.preventDefault();
var name=btn.getAttribute('data-name')||'Service';
var href=btn.getAttribute('data-href')||'#';
var list=load();var found=null;
for(var i=0;i<list.length;i++){if(list[i].href===href){found=list[i];break;}}
if(found){found.qty=(found.qty||1)+1;}else{list.push({name:name,href:href,qty:1});}
save(list);render();
var old=btn.textContent;btn.textContent='Added';btn.classList.add('is-added');
setTimeout(function(){btn.textContent=old;btn.classList.remove('is-added');},1100);
open();
});
});
itemsEl.addEventListener('click',function(e){
var t=e.target;
if(t&&t.classList.contains('cart-remove')){
var i=parseInt(t.getAttribute('data-i'),10);
var list=load();
if(!isNaN(i)&&list[i]){list.splice(i,1);save(list);render();}
}
});
if(openBtn){openBtn.addEventListener('click',open);}
if(closeBtn){closeBtn.addEventListener('click',close);}
if(overlay){overlay.addEventListener('click',close);}
document.addEventListener('keydown',function(e){if(e.key==='Escape'){close();}});
render();
}
function initServicesHover(){
var mq=window.matchMedia('(min-width: 1101px)');
document.querySelectorAll('nav.menu details.has-dropdown').forEach(function(dd){
var timer=null;var pointer='';
var toggle=dd.querySelector('summary');
dd.addEventListener('pointerenter',function(e){
if(e.pointerType!=='mouse'||!mq.matches){return;}
clearTimeout(timer);dd.open=true;
});
dd.addEventListener('pointerleave',function(e){
if(e.pointerType!=='mouse'||!mq.matches){return;}
clearTimeout(timer);timer=setTimeout(function(){dd.open=false;},150);
});
if(toggle){
toggle.addEventListener('pointerdown',function(e){pointer=e.pointerType;});
/* Mouse clicks must not close the hovered menu; touch and keyboard still toggle it. */
toggle.addEventListener('click',function(e){if(e.detail>0&&pointer==='mouse'&&mq.matches){e.preventDefault();}});
}
});
}
ready(function(){
initServicesHover();
initReveal();
initCounters();
initPageFx();
initCart();
var ham=document.querySelector('.hamburger');
var menu=document.querySelector('nav.menu');
if(ham&&menu){
ham.addEventListener('click',function(){
var open=menu.classList.toggle('open');
ham.setAttribute('aria-expanded',open?'true':'false');
});
menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){menu.classList.remove('open');ham.setAttribute('aria-expanded','false');});});}
document.querySelectorAll('form.rfq').forEach(function(form){
form.addEventListener('submit',function(e){
e.preventDefault();
var ok=true;
form.querySelectorAll('[required]').forEach(function(el){
var field=el.closest('.field')||el.parentNode;
var msg=field.querySelector('.err');
if(msg){msg.textContent='';}
var valid=el.checkValidity();
if(el.type==='email'&&el.value&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value)){valid=false;}
if(el.type==='file'&&el.required&&(!el.files||!el.files.length)){valid=false;}
if(!valid){
ok=false;el.setAttribute('aria-invalid','true');
if(msg){msg.textContent=el.dataset.err||form.dataset.errMsg||'This field is required.';}
}else{el.removeAttribute('aria-invalid');}
});
if(!ok){return;}
var okBox=form.querySelector('.alert-ok');
var errBox=form.querySelector('.alert-err');
if(errBox){errBox.classList.add('hidden');}
if(okBox){okBox.classList.remove('hidden');okBox.scrollIntoView({behavior:'smooth',block:'center'});}
var mailto=form.getAttribute('data-mailto');
if(mailto){
var subject=form.getAttribute('data-subject')||'Website inquiry';
var lines=[];var fd=new FormData(form);
fd.forEach(function(v,k){if(typeof v==='string'){lines.push(k+': '+v);}});
var href='mailto:'+mailto+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(lines.join('\n'));
var link=document.createElement('a');link.href=href;document.body.appendChild(link);link.click();link.remove();
}
});
});
var heroCard=document.querySelector('.photo-3d');
var heroInner=document.querySelector('.photo-3d-inner');
if(heroCard&&heroInner&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches){
heroCard.addEventListener('mousemove',function(e){
var r=heroCard.getBoundingClientRect();
var x=(e.clientX-r.left)/r.width-0.5;
var y=(e.clientY-r.top)/r.height-0.5;
heroInner.style.animation='none';
heroInner.style.transition='transform .1s ease-out';
heroInner.style.transform='rotateX('+(-y*22+8)+'deg) rotateY('+(x*28-10)+'deg) translateZ(20px)';
});
heroCard.addEventListener('mouseleave',function(){
heroInner.style.transition='transform .6s ease';
heroInner.style.transform='';
heroInner.style.animation='';
});
}
var reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var canHover=window.matchMedia('(hover: hover) and (pointer: fine)').matches;
if(!reduceMotion&&canHover){
var heroSide=document.querySelector('.hero-side');
var heroImg=document.querySelector('.hero-side-img-main');
if(heroSide&&heroImg){
heroSide.addEventListener('mousemove',function(e){
var r=heroSide.getBoundingClientRect();
var x=(e.clientX-r.left)/r.width-0.5;
var y=(e.clientY-r.top)/r.height-0.5;
heroImg.style.transform='perspective(1100px) rotateX('+(-y*16).toFixed(2)+'deg) rotateY('+(x*26).toFixed(2)+'deg) scale(1.06)';
});
heroSide.addEventListener('mouseleave',function(){heroImg.style.transform='';});
}
document.querySelectorAll('.card').forEach(function(card){
card.addEventListener('mouseenter',function(){card.style.transition='transform .09s ease-out, box-shadow .25s ease';});
card.addEventListener('mousemove',function(e){
var r=card.getBoundingClientRect();
var x=(e.clientX-r.left)/r.width-0.5;
var y=(e.clientY-r.top)/r.height-0.5;
card.style.transform='perspective(900px) rotateX('+(-y*14).toFixed(2)+'deg) rotateY('+(x*20).toFixed(2)+'deg) translateY(-12px) scale(1.04)';
});
card.addEventListener('mouseleave',function(){card.style.transition='transform .3s ease, box-shadow .25s ease';card.style.transform='';});
});
}
});
function initIntro3d(){
if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window)){return;}
var hover=window.matchMedia('(hover: hover) and (pointer: fine)').matches;
var clamp=function(v,a,b){return Math.max(a,Math.min(b,v));};
document.querySelectorAll('.structural-photo').forEach(function(fig){
var tilt=fig.querySelector('.photo-tilt');
if(!tilt){return;}
var running=false,rx=0,ry=0,px=0,py=0,over=false,last=0;
function frame(t){
if(!running){return;}
var dt=last?Math.min(t-last,60):16;last=t;
var r=fig.getBoundingClientRect(),vh=window.innerHeight;
var side=(r.left+r.width/2)>=window.innerWidth/2?-1:1;
var p=clamp((r.top+r.height/2-vh/2)/(vh/2+r.height/2),-1,1);
var turn=Math.max(0,Math.abs(p)-0.12)*(p<0?-1:1);
var ty=side*(turn*34+5)+Math.sin(t/1900)*4;
var tx=turn*16+Math.cos(t/2300)*2.5;
if(over){ty=px*24;tx=-py*18;}
var k=1-Math.exp(-dt/140);
rx+=(tx-rx)*k;ry+=(ty-ry)*k;
tilt.style.setProperty('--rx',rx.toFixed(2)+'deg');
tilt.style.setProperty('--ry',ry.toFixed(2)+'deg');
tilt.style.setProperty('--sc',(1-Math.abs(turn)*0.12).toFixed(3));
tilt.style.setProperty('--gx',(50+ry*2.2).toFixed(1)+'%');
tilt.style.setProperty('--gy',(20-rx*2.2).toFixed(1)+'%');
requestAnimationFrame(frame);
}
new IntersectionObserver(function(en){
var on=en[en.length-1].isIntersecting;
if(on&&!running){running=true;last=0;requestAnimationFrame(frame);}
else if(!on){running=false;}
},{rootMargin:'80px'}).observe(fig);
if(hover){
fig.addEventListener('mousemove',function(e){
var r=fig.getBoundingClientRect();
over=true;px=clamp((e.clientX-r.left)/r.width-0.5,-0.5,0.5);py=clamp((e.clientY-r.top)/r.height-0.5,-0.5,0.5);
});
fig.addEventListener('mouseleave',function(){over=false;});
}
});
}
ready(initIntro3d);
})();
