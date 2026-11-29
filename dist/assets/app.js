(function(){
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
// mobile nav
const b=$('.burger');if(b)b.onclick=()=>{const o=$('.nav nav').classList.toggle('open');b.setAttribute('aria-expanded',o)};
// favourites
let favs=[];try{favs=JSON.parse(localStorage.getItem('ms_fav')||'[]')}catch(e){}
function syncFav(){$$('[data-fav]').forEach(x=>x.setAttribute('aria-pressed',favs.includes(x.dataset.fav)));try{localStorage.setItem('ms_fav',JSON.stringify(favs))}catch(e){}}
$$('[data-fav]').forEach(x=>x.onclick=e=>{e.preventDefault();const k=x.dataset.fav;favs=favs.includes(k)?favs.filter(f=>f!==k):[...favs,k];syncFav();alertMini(favs.includes(k)?'Saved ♥':'Removed from saved');if(window.__apply)window.__apply()});
syncFav();
// share
$$('[data-share]').forEach(x=>x.onclick=async()=>{const d={title:document.title,text:x.dataset.share,url:location.href};try{if(navigator.share){await navigator.share(d)}else{await navigator.clipboard.writeText(location.href);alertMini('Link copied ✓')}}catch(e){}});
// back to top
const tt=$('#totop');if(tt){addEventListener('scroll',()=>tt.classList.toggle('show',scrollY>900),{passive:true});tt.onclick=()=>scrollTo({top:0,behavior:'smooth'})}
// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.08});
$$('.fade').forEach(el=>io.observe(el));
// ===== listing =====
const grid=$('#grid');
if(grid){
  const cards=$$('.card',grid);const state={f:new Set(),q:'',sort:'score',atoll:'',tier:'',mins:''};const fA=$('#fAtoll'),fT=$('#fTier'),fM=$('#fMins'),clr=$('#clearF');
  const tests={
    overwater:c=>c.dataset.tags.includes('overwater'),
    family:c=>+c.dataset.family>=9,
    adults:c=>c.dataset.adults==='1'||c.dataset.tags.includes('romance'),
    reef:c=>+c.dataset.reef>=9,
    fitness:c=>+c.dataset.fitness>=9,
    dining:c=>+c.dataset.dining>=10,
    allinc:c=>c.dataset.tags.includes('all-inclusive'),
    short:c=>+c.dataset.mins<=30&&!/Seaplane|flight/.test(c.dataset.transfer),
    kids:c=>c.dataset.kids==='1',
    noseaplane:c=>!/Seaplane|flight/.test(c.dataset.transfer),
    value:c=>+c.dataset.value>=8,
    surf:c=>c.dataset.tags.includes('surf'),
    lux:c=>+c.dataset.tier===5,
    saved:c=>favs.includes(c.dataset.slug)
  };
  function apply(){
    let vis=cards.filter(c=>[...state.f].every(k=>tests[k](c))&&(!state.q||c.dataset.search.includes(state.q))&&(!state.atoll||c.dataset.atoll===state.atoll)&&(!state.tier||c.dataset.tier===state.tier)&&(!state.mins||+c.dataset.mins<=+state.mins));
    const active=(state.w?1:0)+state.f.size+(state.q?1:0)+(state.atoll?1:0)+(state.tier?1:0)+(state.mins?1:0);if(clr){clr.hidden=!active;clr.textContent='Clear '+active+' filter'+(active===1?'':'s')+' ✕'}
    const key=state.sort;
    vis.sort((a,b)=>key==='mins'?a.dataset.mins-b.dataset.mins:key==='price'?a.dataset.tier-b.dataset.tier||b.dataset.score-a.dataset.score:b.dataset[key]-a.dataset[key]);
    cards.forEach(c=>c.style.display='none');
    vis.forEach(c=>{c.style.display='';grid.appendChild(c)});
    $('#count').textContent=vis.length+' resort'+(vis.length===1?'':'s');
    $('#empty').style.display=vis.length?'none':'block';
    const p=new URLSearchParams();if(state.f.size)p.set('f',[...state.f].join(','));if(state.q)p.set('q',state.q);if(key!=='score')p.set('sort',key);if(state.atoll)p.set('atoll',state.atoll);if(state.tier)p.set('tier',state.tier);if(state.mins)p.set('mins',state.mins);if(state.w)p.set('w',state.w);
    history.replaceState(null,'',(p.toString()?'?'+p:location.pathname)+'#resorts');
  }
  const syncChips=()=>$$('.chip[data-f]').forEach(c=>{const on=state.f.has(c.dataset.f);c.classList.toggle('on',on);c.setAttribute('aria-pressed',on)});
  $$('.chip[data-f]').forEach(ch=>ch.onclick=()=>{const k=ch.dataset.f;state.f.has(k)?state.f.delete(k):state.f.add(k);syncChips();apply()});
  [[fA,'atoll'],[fT,'tier'],[fM,'mins']].forEach(([el,k])=>{if(el)el.onchange=()=>{state[k]=el.value;apply()}});
  window.__apply=()=>{if(state.f.has('saved'))apply()};
  const qb=$('#qbanner');
  function reset(){if(typeof ws!=='undefined'){ws.forEach((i,k)=>i.value=wdef[k]);weigh()}state.f.clear();state.q='';state.atoll=state.tier=state.mins='';state.sort='score';[fA,fT,fM].forEach(e=>e&&(e.value=''));$('#sort').value='score';$$('.q').forEach(q=>q.value='');syncChips();if(qb)qb.hidden=true;apply()}
  if(clr)clr.onclick=reset;
  $('#sort').onchange=e=>{state.sort=e.target.value;apply()};
  const qs=$$('.q');qs.forEach(q=>q.oninput=e=>{state.q=e.target.value.toLowerCase().trim();qs.forEach(o=>{if(o!==e.target)o.value=e.target.value});apply()});
  const hs=$('#heroSearch');if(hs)hs.onsubmit=e=>{e.preventDefault();location.hash='resorts';apply()};
  // personal weights
  const ws=$$('[data-w]'),wdef=ws.map(i=>i.value),yours=$$('.yours',grid);
  function weigh(){const W=ws.map(i=>+i.value),tot=W.reduce((a,b)=>a+b,0)||1,custom=W.join(',')!==wdef.join(',');
    ws.forEach(i=>i.previousElementSibling.querySelector('output').textContent=i.value);
    cards.forEach(c=>{const v=Math.round(ws.reduce((a,i,k)=>a+(+c.dataset[i.dataset.w])*W[k],0)/tot*10);c.dataset.custom=v;const y=$('.yours',c);if(y){y.hidden=!custom;y.textContent='You: '+v}});
    state.w=custom?W.join(','):'';return custom}
  ws.forEach(i=>i.oninput=()=>{const c=weigh();state.sort=c?'custom':'score';$('#sort').value=state.sort;apply()});
  const wr=$('#wreset');if(wr)wr.onclick=()=>{ws.forEach((i,k)=>i.value=wdef[k]);weigh();state.sort='score';$('#sort').value='score';apply()};
  weigh();
  // restore from URL
  const p=new URLSearchParams(location.search);
  (p.get('f')||'').split(',').filter(Boolean).forEach(k=>{if(tests[k])state.f.add(k)});syncChips();
  [[fA,'atoll'],[fT,'tier'],[fM,'mins']].forEach(([el,k])=>{if(p.get(k)&&el){state[k]=p.get(k);el.value=state[k]}});
  if(p.get('q')){state.q=p.get('q');qs.forEach(q=>q.value=state.q)}
  if(p.get('w')){const W=p.get('w').split(',');if(W.length===ws.length){ws.forEach((i,k)=>i.value=W[k]);weigh();const wp=$('#wpanel');if(wp)wp.open=true}}
  if(p.get('sort')){state.sort=p.get('sort');$('#sort').value=state.sort}
  if(p.toString())apply();
  window.__applyQuiz=(fs,sort)=>{state.f=new Set(fs);syncChips();state.sort=sort||'score';$('#sort').value=state.sort;apply();const vis=cards.filter(c=>c.style.display!=='none');if(qb){qb.hidden=false;qb.innerHTML=vis.length?`<b>✨ Your quiz matches:</b> ${vis.length} resort${vis.length===1?'':'s'} — top pick <a href="/resorts/${vis[0].dataset.slug}/">${vis[0].querySelector('h3').textContent}</a> (${vis[0].dataset.score}/100).<button type="button" class="btn btn-ghost clearf" id="qreset">Start over</button>`:'No exact match — showing everything.';const r=$('#qreset');if(r)r.onclick=reset}location.hash='resorts'};
}
// ===== compare =====
const tray=$('#tray');let picks=[];
try{picks=JSON.parse(localStorage.getItem('ms_cmp')||'[]')}catch(e){}
function syncTray(){
  if(!tray)return;
  $$('.cmp input').forEach(i=>i.checked=picks.includes(i.value));
  tray.classList.toggle('show',picks.length>0);
  $('.names',tray).textContent=picks.length+'/3 selected';
  $('#cmpGo').href='/compare/?r='+picks.join(',');
  try{localStorage.setItem('ms_cmp',JSON.stringify(picks))}catch(e){}
}
$$('.cmp input').forEach(i=>i.onchange=()=>{if(i.checked){if(picks.length>=3){i.checked=false;alertMini('Compare up to 3 resorts');return}picks.push(i.value)}else picks=picks.filter(x=>x!==i.value);syncTray()});
const clr=$('#cmpClear');if(clr)clr.onclick=()=>{picks=[];syncTray()};
syncTray();
function alertMini(t){const d=document.createElement('div');d.textContent=t;d.style.cssText='position:fixed;top:80px;left:50%;transform:translateX(-50%);background:#062a3d;color:#fff;padding:10px 18px;border-radius:999px;z-index:200;font-size:14px';document.body.appendChild(d);setTimeout(()=>d.remove(),1800)}
// ===== quiz =====
const modal=$('#quiz');
if(modal){
  const Q=[
    {t:'Who is travelling?',o:[['💑','Just us two',['adults']],['👨‍👩‍👧','Family with kids',['family']],['🧘','Solo / wellness reset',['fitness']],['🎉','Friends',[]]]},
    {t:'What matters most?',o:[['🐠','Snorkelling straight from the beach',['reef']],['🍽️','Incredible food',['dining']],['🏋️','Gym, yoga & wellness',['fitness']],['🏄','Surf',['surf']]]},
    {t:'Budget per night?',o:[['💎','Sky is the limit',['lux']],['✨','Luxury but sensible',[]],['🌴','Best value / all-inclusive',['value']]]},
    {t:'Transfer from Malé?',o:[['🛩️','Seaplane — part of the magic',[]],['🚤','Speedboat only, keep it short',['noseaplane']]]}
  ];
  let i=0,acc=[];
  const body=$('.qbody',modal);
  function render(){
    if(i>=Q.length){
      const fs=[...new Set(acc)];close();
      if(!window.__applyQuiz){location.href='/?f='+fs.join(',')+'#resorts';return}
      // relax if empty
      window.__applyQuiz(fs,'score');
      setTimeout(()=>{if($('#count').textContent.startsWith('0 ')){window.__applyQuiz(fs.slice(0,2),'score')}},50);
      return;
    }
    const q=Q[i];
    body.innerHTML=`<div class="progress"><b style="width:${(i/Q.length)*100}%"></b></div><p class="kicker" style="margin-top:18px">Question ${i+1} of ${Q.length}</p><h2 class="serif" style="margin:6px 0 0;font-size:28px">${q.t}</h2><div class="opts">${q.o.map((o,k)=>`<button class="opt" data-k="${k}"><span style="font-size:22px">${o[0]}</span>${o[1]}</button>`).join('')}</div>`;
    $$('.opt',body).forEach(b=>b.onclick=()=>{acc.push(...q.o[b.dataset.k][2]);i++;render();const f=$('.opt',body);if(f)f.focus()});
  }
  let opener=null;const dlg=$('.dialog',modal);
  function close(){modal.classList.remove('show');if(opener)opener.focus()}
  $$('[data-quiz]').forEach(x=>x.onclick=e=>{e.preventDefault();opener=x;i=0;acc=[];render();modal.classList.add('show');setTimeout(()=>{const f=$('.opt',body);(f||dlg).focus()},30)});
  $('.x',modal).onclick=close;
  modal.onclick=e=>{if(e.target===modal)close()};
  document.addEventListener('keydown',e=>{if(!modal.classList.contains('show'))return;if(e.key==='Escape')close();if(e.key==='Tab'){const f=$$('button',dlg);const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
}
// recently viewed
let rv=[];try{rv=JSON.parse(localStorage.getItem('ms_rv')||'[]')}catch(e){}
const me=$('#rv');if(me){rv=[{s:me.dataset.slug,n:me.dataset.name,v:me.dataset.score},...rv.filter(x=>x.s!==me.dataset.slug)].slice(0,6);try{localStorage.setItem('ms_rv',JSON.stringify(rv))}catch(e){}}
const rec=$('#recent');if(rec&&rv.length){rec.hidden=false;rec.innerHTML='<b>🕘 Recently viewed:</b> '+rv.map(x=>`<a class="chip" href="/resorts/${x.s}/">${x.n.replace(/</g,'&lt;')} <small>${+x.v}</small></a>`).join('')}
// "/" focuses search
document.addEventListener('keydown',e=>{if(e.key!=='/'||/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName))return;const q=$('#resorts .q')||$('.q');if(q){e.preventDefault();q.focus()}});
// newsletter
$$('form.news').forEach(f=>f.onsubmit=e=>{e.preventDefault();f.innerHTML='<span style="color:#9be7df;font-weight:600">You\'re in. Watch your inbox 🌊</span>'});
})();
/* batch 4: gallery lightbox, sticky price bar, section nav */
(()=>{const g=document.querySelector('.gal');if(g){const ims=[...g.querySelectorAll('img')];let i=0,last=null;
const lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo gallery');
lb.innerHTML='<button class="lx" aria-label="Close gallery">×</button><button class="lp" aria-label="Previous photo">‹</button><img alt=""><button class="ln" aria-label="Next photo">›</button><div class="lc" aria-live="polite"></div>';document.body.appendChild(lb);
const big=lb.querySelector('img'),cnt=lb.querySelector('.lc');
const show=n=>{i=(n+ims.length)%ims.length;big.src=ims[i].currentSrc||ims[i].src;big.alt=ims[i].alt;cnt.textContent=(i+1)+' / '+ims.length+' · Photos: Booking.com'};
const open=n=>{last=document.activeElement;show(n);lb.classList.add('open');document.body.style.overflow='hidden';lb.querySelector('.lx').focus()};
const close=()=>{lb.classList.remove('open');document.body.style.overflow='';last&&last.focus()};
ims.forEach((im,n)=>{im.tabIndex=0;im.setAttribute('role','button');im.setAttribute('aria-label','Open photo '+(n+1)+' of '+ims.length);im.onclick=()=>open(n);im.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(n)}}});
lb.querySelector('.lx').onclick=close;lb.querySelector('.lp').onclick=()=>show(i-1);lb.querySelector('.ln').onclick=()=>show(i+1);
lb.onclick=e=>{if(e.target===lb)close()};
document.addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')show(i-1);else if(e.key==='ArrowRight')show(i+1);else if(e.key==='Tab'){const f=[...lb.querySelectorAll('button')],a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
let x0=null;lb.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)show(i+(dx<0?1:-1));x0=null});}
const mb=document.getElementById('mbar'),hero=document.querySelector('.dhero');
if(mb&&hero){const on=()=>mb.classList.toggle('show',window.scrollY>hero.offsetHeight+200);addEventListener('scroll',on,{passive:true});on()}
const sn=document.querySelector('.secnav');if(sn&&'IntersectionObserver' in window){const links=[...sn.querySelectorAll('a')];const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>{const on=l.getAttribute('href')==='#'+e.target.id;l.classList.toggle('on',on);if(on)sn.scrollTo({left:l.offsetLeft-20,behavior:'smooth'})})}}),{rootMargin:'-140px 0px -60% 0px'});
links.forEach(l=>{const t=document.querySelector(l.getAttribute('href'));t?io.observe(t):l.remove()})}})();
