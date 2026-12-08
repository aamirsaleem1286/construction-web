(function(){
function ready(fn){if(document.readyState!=='loading'){fn();}else{document.addEventListener('DOMContentLoaded',fn);}}
ready(function(){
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
});
});
})();
