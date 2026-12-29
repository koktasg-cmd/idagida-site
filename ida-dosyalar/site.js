{// Menü, başlık ve fotoğraf büyütme
const $=i=>document.getElementById(i),hd=$('hd'),mb=$('mbtn'),mn=$('menu'),gr=[...mn.querySelectorAll('.grp')];
const ac=(g,o)=>gr.forEach(x=>{const v=x===g&&o;x.classList.toggle('ac',v);x.firstElementChild.setAttribute('aria-expanded',v)});
const menu=o=>{mn.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);mb.textContent=mb.dataset[o?'kapat':'ac'];document.body.style.overflow=o?'hidden':''};
mb.addEventListener('click',()=>menu(!mn.classList.contains('open')));
gr.forEach(g=>g.firstElementChild.addEventListener('click',()=>ac(g,!g.classList.contains('ac'))));
mn.addEventListener('click',e=>{if(e.target.closest('a')){menu(false);ac()}});
document.addEventListener('click',e=>{if(!e.target.closest('.grp'))ac()});
addEventListener('keydown',e=>{if(e.key==='Escape'){menu(false);ac()}});
const bas=()=>hd.classList.toggle('on',scrollY>60);addEventListener('scroll',bas,{passive:true});bas();
const foto=[...document.querySelectorAll('a[data-foto]')];
if(foto.length&&window.HTMLDialogElement){const d=document.createElement('dialog'),im=document.createElement('img'),b=document.createElement('button');b.textContent=mb.dataset.kapat;d.append(im,b);document.body.append(d);
b.addEventListener('click',()=>d.close());d.addEventListener('click',e=>{if(e.target===d)d.close()});
foto.forEach(a=>a.addEventListener('click',e=>{e.preventDefault();im.src=a.href;im.alt=a.firstElementChild.alt;d.showModal()}))}
}
