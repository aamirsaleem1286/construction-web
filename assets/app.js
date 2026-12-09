(function(){
function ready(fn){if(document.readyState!=='loading'){fn();}else{document.addEventListener('DOMContentLoaded',fn);}}
function initReveal(){
if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){return;}
var sel='main section .section-head, main section .grid > *, main section .steps > li, main section .gallery > figure, main section .feature, main section .banner .container > *, main section .kvs > *, main section .table-wrap, main section .two-col > *';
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
ready(function(){
initReveal();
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
if(!reduceMotion){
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
})();
