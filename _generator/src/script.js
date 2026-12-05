(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const HRS={0:null,1:[8,17],2:[8,17],3:[8,17],4:[8,17],5:[8,17],6:[8,12]};
const DAYN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
const fmt=h=>h===12?'12 PM':h>12?(h-12)+' PM':h+' AM';
// intro
const intro=$('.intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('ss_intro')}catch(e){}
 if(RM||seen){intro.remove()}else{try{sessionStorage.setItem('ss_intro','1')}catch(e){}
  intro.hidden=false;let done=false;const end=()=>{if(done)return;done=true;intro.classList.add('out');setTimeout(()=>intro.remove(),460);removeEventListener('keydown',end)};
  intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2300)}}
// header
const hdr=$('.hdr'),mbar=$('.mbar');
const onS=()=>{const y=scrollY;hdr&&hdr.classList.toggle('sc',y>20);mbar&&mbar.classList.toggle('show',y>420);
 const h=document.documentElement.scrollHeight-innerHeight;document.documentElement.style.setProperty('--sp',h>0?Math.min(1,y/h):0)};
addEventListener('scroll',onS,{passive:true});onS();
const bg=$('.burger'),mn=$('#mnav');
bg&&bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;bg.setAttribute('aria-label',o?'Open menu':'Close menu')});
$$('.acc').forEach(b=>b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',!o);b.nextElementSibling.hidden=o}));
$$('.nv-dd').forEach(dd=>{const ddb=$('.dd-btn',dd);if(!ddb)return;
 ddb.addEventListener('click',e=>{e.stopPropagation();$$('.nv-dd').forEach(x=>{if(x!==dd){x.classList.remove('open');const b=$('.dd-btn',x);b&&b.setAttribute('aria-expanded','false')}});
  const o=dd.classList.toggle('open');ddb.setAttribute('aria-expanded',o)});
 dd.addEventListener('keydown',e=>{if(e.key==='Escape'){dd.classList.remove('open');ddb.setAttribute('aria-expanded','false');ddb.focus()}})});
document.addEventListener('click',e=>{$$('.nv-dd').forEach(dd=>{if(!dd.contains(e.target)){dd.classList.remove('open');const b=$('.dd-btn',dd);b&&b.setAttribute('aria-expanded','false')}})});
// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
// odometers
const oio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$$('.od-c',e.target).forEach((c,i)=>{const s=c.firstElementChild;s.style.transitionDelay=(i*120)+'ms';s.style.transform=`translateY(-${c.dataset.d}em)`});oio.unobserve(e.target)}}),{threshold:.4});
$$('.odo').forEach(o=>{if(RM)$$('.od-c',o).forEach(c=>c.firstElementChild.style.transform=`translateY(-${c.dataset.d}em)`);else oio.observe(o)});
// status
function nyNow(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>(p.find(x=>x.type===t)||{}).value;
 const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday'));let h=+g('hour');if(h===24)h=0;return{d:wd,h,m:+g('minute')}}
function status(){const n=nyNow(),t=n.h+n.m/60,today=HRS[n.d];let open=today&&t>=today[0]&&t<today[1],msg;
 if(open)msg=`Open now · until ${fmt(today[1])}`;else{let d=n.d,k=0;if(today&&t<today[0]){msg=`Closed · opens today at ${fmt(today[0])}`}else{do{d=(d+1)%7;k++}while(!HRS[d]);msg=`Closed · opens ${k===1?'tomorrow':DAYN[d]} at ${fmt(HRS[d][0])}`}}
 $$('[data-status]').forEach(s=>{s.classList.toggle('open',!!open);s.classList.toggle('closed',!open);$('.st-t',s).textContent=msg});
 $$('.hc-d').forEach(li=>{const today=+li.dataset.dow===n.d;li.classList.toggle('today',today);const old=$('.hc-now',li);old&&old.remove();
  if(today){const bar=$('.hc-bar',li);if(t>=7&&t<=18){const s=document.createElement('span');s.className='hc-now';s.style.left=((t-7)/11*100)+'%';bar.appendChild(s)}}})}
status();setInterval(status,60000);
// sign carousel
$$('.trailer').forEach(tr=>{const sl=$$('.sg-sl',tr);if(sl.length<2)return;const cap=$('.sg-cap',tr),wipe=$('.sg-wipe',tr);let i=0,timer,paused=false;
 const go=n=>{n=(n+sl.length)%sl.length;if(n===i)return;const nx=sl[n];const im=$('img',nx);im&&im.loading==='lazy'&&(im.loading='eager');
  const swap=()=>{sl[i].classList.remove('on');nx.classList.add('on');i=n;cap.textContent=nx.dataset.cap};
  if(RM){swap();return}wipe.classList.remove('go');void wipe.offsetWidth;wipe.classList.add('go');setTimeout(swap,330)};
 $('.sg-next',tr).addEventListener('click',()=>{go(i+1);restart()});$('.sg-prev',tr).addEventListener('click',()=>{go(i-1);restart()});
 const restart=()=>{clearInterval(timer);if(!RM)timer=setInterval(()=>{if(!paused&&!document.hidden&&vis)go(i+1)},5200)};
 let vis=true;new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(tr);
 tr.addEventListener('mouseenter',()=>paused=true);tr.addEventListener('mouseleave',()=>paused=false);tr.addEventListener('focusin',()=>paused=true);tr.addEventListener('focusout',()=>paused=false);
 setTimeout(()=>sl.forEach(s=>{const im=$('img',s);im&&(im.loading='eager')}),1200);restart()});
// standard visit mower
const vs=$('[data-visit]');
if(vs){const steps=$$('.vs-step',vs);const up=()=>{const r=vs.getBoundingClientRect();let q=(innerHeight*0.85-r.top)/(r.height+innerHeight*0.35);q=Math.max(0,Math.min(1,q));if(RM)q=1;vs.style.setProperty('--q',q.toFixed(3));steps.forEach((s,k)=>{if(q>=(k+.5)/steps.length*0.9)s.classList.add('on')})};
 addEventListener('scroll',up,{passive:true});addEventListener('resize',up);up()}
// before/after
$$('[data-ba]').forEach(b=>{const f=$('.ba-f',b),r=$('.ba-r',b);const set=v=>f.style.setProperty('--p',v+'%');r.addEventListener('input',()=>set(r.value));
 if(!RM){const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){o.disconnect();let t0=null;const an=ts=>{t0=t0||ts;const k=(ts-t0)/1400;if(k>=1){set(50);r.value=50;return}set(50+Math.sin(k*Math.PI*2)*22);requestAnimationFrame(an)};requestAnimationFrame(an)}},{threshold:.6});o.observe(b)}});
// season tabs
$$('.season').forEach(s=>{const tabs=$$('[role=tab]',s);const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1});s.dataset.season=t.dataset.s};
 tabs.forEach((t,k)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=tabs[(k+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length];sel(n);n.focus();e.preventDefault()}})})});
// gallery
const gal=$('.gal');
if(gal){const items=$$('.gi',gal);$$('.chip').forEach(c=>c.addEventListener('click',()=>{$$('.chip').forEach(x=>{x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c)});const f=c.dataset.f;items.forEach(it=>it.hidden=!(f==='all'||it.dataset.cat===f))}));
 const lb=$('.tlb'),li=$('img',lb),lc=$('figcaption',lb);let cur=0,last=null,list=[];
 const show=k=>{cur=(k+list.length)%list.length;const it=list[cur];li.src=it.dataset.full;li.alt=it.dataset.alt;lc.textContent=it.dataset.alt};
 const close=()=>{lb.hidden=true;li.removeAttribute('src');last&&last.focus()};
 items.forEach(it=>it.addEventListener('click',()=>{list=items.filter(x=>!x.hidden);last=it;show(list.indexOf(it));lb.hidden=false;$('.tlb-x',lb).focus()}));
 $('.tlb-x',lb).addEventListener('click',close);$('.tlb-p',lb).addEventListener('click',()=>show(cur-1));$('.tlb-n',lb).addEventListener('click',()=>show(cur+1));
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 lb.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=0;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(cur+(dx<0?1:-1))})}
// route card form
const rc=$('#route');
if(rc){const q=new URLSearchParams(location.search);const sv=q.get('service');if(sv){const c=$(`input[data-slug="${sv}"]`,rc);c&&(c.checked=true)}
 if(q.get('type')==='commercial'){const c=$('input[value="Commercial / HOA"]',rc);c&&(c.checked=true)}
 const tn=q.get('town');if(tn){const sel=$('select[name=town]',rc);if(sel){const opt=[...sel.options].find(o=>o.value.toLowerCase()===tn.toLowerCase());if(opt)sel.value=opt.value}}
 const sum=$('.rc-sum',rc);
 const build=()=>{const fd=new FormData(rc);const svc=fd.getAll('svc');return{fd,svc,txt:`${fd.get('type')} · ${svc.length?svc.join(', '):'services not picked yet'} · ${fd.get('freq')}${fd.get('town')?' · '+fd.get('town'):''}`}};
 const upd=()=>{sum.textContent='Route card: '+build().txt};rc.addEventListener('change',upd);upd();rc._build=build;
 rc.addEventListener('submit',e=>{e.preventDefault();const {fd,svc}=build();let ok=true;['name','phone'].forEach(n=>{const el=rc.elements[n];const bad=!el.value.trim();el.classList.toggle('bad',bad);if(bad&&ok){el.focus();ok=false}});if(!ok){sum.textContent='Please add your name and phone so John can reach you.';return}
  const body=`Hi John,\n\nI'd like a free estimate.\n\nProperty: ${fd.get('type')}\nServices: ${svc.join(', ')||'Not sure yet'}\nHow often: ${fd.get('freq')}\nTown: ${fd.get('town')}\nAddress: ${fd.get('addr')||'-'}\n\nName: ${fd.get('name')}\nPhone: ${fd.get('phone')}\n\n${fd.get('msg')||''}`;
  location.href=`mailto:johnivanscarlett@gmail.com?subject=${encodeURIComponent('Free estimate request: '+fd.get('town'))}&body=${encodeURIComponent(body)}`})}
// grass clippings canvas
const cv=$('.clip-cv');
if(cv){const ctx=cv.getContext('2d');let W,H,ps=[],run=true,dpr=Math.min(2,devicePixelRatio||1);
 const rs=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);const n=Math.min(90,Math.round(W*H/16000));ps=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,l:6+Math.random()*10,a:Math.random()*6.28,va:(Math.random()-.5)*.03,vx:.2+Math.random()*.5,vy:.15+Math.random()*.4,c:['#5fb43c','#8cc63f','#c6e04a','#3f9f36'][Math.random()*4|0],o:.25+Math.random()*.45}))};
 const draw=()=>{ctx.clearRect(0,0,W,H);ps.forEach(p=>{ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.a);ctx.globalAlpha=p.o;ctx.fillStyle=p.c;ctx.beginPath();ctx.ellipse(0,0,1.4,p.l/2,0,0,6.28);ctx.fill();ctx.restore()})};
 const step=()=>{if(!run)return;ps.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.a+=p.va;if(p.x>W+20)p.x=-20;if(p.y>H+20){p.y=-20;p.x=Math.random()*W}});draw();requestAnimationFrame(step)};
 rs();addEventListener('resize',rs);if(RM){draw()}else{new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v&&!run){run=true;step()}else if(!v)run=false}).observe(cv);step()}}
// easter egg: type mow
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea,select'))return;buf=(buf+e.key.toLowerCase()).slice(-3);if(buf==='mow'){buf='';egg()}});
function egg(){const m=document.createElement('div');m.className='egg-mower';m.innerHTML=$('.mb-mower').innerHTML;const b=document.createElement('div');b.className='egg-badge';b.textContent='Fresh cut!';document.body.append(m,b);
 if(!RM){let k=0;const iv=setInterval(()=>{const r=m.getBoundingClientRect();for(let j=0;j<3;j++){const c=document.createElement('i');c.className='clipping';c.style.left=r.left+'px';c.style.top=(r.top+70)+'px';c.style.setProperty('--dx',(-40-Math.random()*60)+'px');c.style.setProperty('--dy',(-30-Math.random()*60)+'px');c.style.setProperty('--rr',(Math.random()*360)+'deg');document.body.appendChild(c);setTimeout(()=>c.remove(),1400)}if(++k>24)clearInterval(iv)},100)}else{m.style.display='none'}
 setTimeout(()=>{m.remove();b.remove()},4000)}
// demo pill
const dm=$('.demo button');dm&&dm.addEventListener('click',()=>dm.parentElement.remove());
})();
