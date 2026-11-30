(function(){
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
// mobile nav
const b=$('.burger');if(b)b.onclick=()=>{const o=$('.nav nav').classList.toggle('open');b.setAttribute('aria-expanded',o)};
// favourites
let favs=[];try{favs=JSON.parse(localStorage.getItem('ms_fav')||'[]')}catch(e){}
function syncFav(){$$('[data-fav]').forEach(x=>x.setAttribute('aria-pressed',favs.includes(x.dataset.fav)));$$('[data-slc]').forEach(x=>x.textContent=favs.length||'');try{localStorage.setItem('ms_fav',JSON.stringify(favs))}catch(e){}}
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
  const LIMIT=12;let expanded=false;const morew=$('#morew'),more=$('#more');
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
    under:c=>c.dataset.under==='1',
    wild:c=>c.dataset.wild==='1',
    new:c=>c.dataset.new==='1',
    saved:c=>favs.includes(c.dataset.slug)
  };
  const chipName=k=>{const c=$(`.chip[data-f="${k}"]`);return c?c.firstChild.textContent.trim():k};
  const match=(c,st)=>[...st.f].every(k=>tests[k](c))&&(!st.q||c.dataset.search.includes(st.q))&&(!st.atoll||c.dataset.atoll===st.atoll)&&(!st.tier||c.dataset.tier===st.tier)&&(!st.mins||+c.dataset.mins<=+st.mins);
  const cnt=st=>cards.filter(c=>match(c,st)).length;
  const clone=()=>({...state,f:new Set(state.f)});
  function pills(){const P=[];state.f.forEach(k=>P.push(['f',k,chipName(k)]));if(state.q)P.push(['q','','“'+state.q+'”']);if(state.atoll)P.push(['atoll','',state.atoll+' Atoll']);if(state.tier)P.push(['tier','','$'.repeat(+state.tier)]);if(state.mins)P.push(['mins','','≤ '+state.mins+' min']);if(state.w)P.push(['w','','Your weights']);return P}
  function drop(t,k){if(t==='f')state.f.delete(k);else if(t==='q'){state.q='';$$('.q').forEach(q=>q.value='')}else if(t==='w'){ws.forEach((i,j)=>i.value=wdef[j]);weigh();state.sort='score';$('#sort').value='score'}else{state[t]='';const el={atoll:fA,tier:fT,mins:fM}[t];if(el)el.value=''}syncChips();apply()}
  function apply(){
    let vis=cards.filter(c=>match(c,state));
    const P=pills(),active=P.length;if(clr){clr.hidden=!active;clr.textContent='Clear '+active+' filter'+(active===1?'':'s')+' ✕'}
    const ap=$('#apills');if(ap){ap.innerHTML=P.map(([t,k,n])=>`<button type="button" class="apill" data-t="${t}" data-k="${k}" aria-label="Remove filter ${n.replace(/"/g,'')}">${n.replace(/</g,'&lt;')} ✕</button>`).join('');$$('.apill',ap).forEach(x=>x.onclick=()=>drop(x.dataset.t,x.dataset.k))}
    const fbn=$('#fbn');if(fbn){const n=(state.atoll?1:0)+(state.tier?1:0)+(state.mins?1:0)+(state.sort!=='score'?1:0);fbn.textContent=n?'('+n+')':''}
    const key=state.sort;
    vis.sort((a,b)=>key==='mins'?a.dataset.mins-b.dataset.mins:key==='price'?a.dataset.tier-b.dataset.tier||b.dataset.score-a.dataset.score:b.dataset[key]-a.dataset[key]);
    const lim=!expanded&&!active&&key==='score'&&vis.length>LIMIT;
    cards.forEach(c=>c.style.display='none');
    vis.forEach((c,i)=>{c.style.display=lim&&i>=LIMIT?'none':'';grid.appendChild(c)});
    if(morew)morew.hidden=!lim;
    $('#count').textContent=vis.length+' resort'+(vis.length===1?'':'s')+(lim?` · showing top ${LIMIT}`:'');
    $('#empty').style.display=vis.length?'none':'block';
    // smart empty state: which single filter to drop
    const es=$('#esugg');if(es){es.innerHTML='';if(!vis.length){P.forEach(([t,k,n])=>{const st=clone();if(t==='f')st.f.delete(k);else if(t==='q')st.q='';else if(t!=='w')st[t]='';const m=cnt(st);if(m){const b=document.createElement('button');b.type='button';b.className='chip';b.textContent=`Remove ${n} → ${m} resort${m===1?'':'s'}`;b.onclick=()=>drop(t,k);es.appendChild(b)}})}}
    // live chip counts
    $$('.chip[data-f]').forEach(ch=>{const k=ch.dataset.f,st=clone();st.f.has(k)?null:st.f.add(k);const m=cnt(st),on=state.f.has(k);const cn=$('.cn',ch);if(cn)cn.textContent=m;ch.classList.toggle('zero',!m&&!on);ch.disabled=!m&&!on});
    const p=new URLSearchParams();if(state.f.size)p.set('f',[...state.f].join(','));if(state.q)p.set('q',state.q);if(key!=='score')p.set('sort',key);if(state.atoll)p.set('atoll',state.atoll);if(state.tier)p.set('tier',state.tier);if(state.mins)p.set('mins',state.mins);if(state.w)p.set('w',state.w);
    if(apply.ready)history.replaceState(null,'',(p.toString()?'?'+p:location.pathname)+(location.hash||''));
  }
  if(more)more.onclick=()=>{expanded=true;apply();const c=cards.filter(c=>c.style.display!=='none')[LIMIT];if(c){const a=c.querySelector('a');a&&a.focus({preventScroll:true})}};
  const syncChips=()=>$$('.chip[data-f]').forEach(c=>{const on=state.f.has(c.dataset.f);c.classList.toggle('on',on);c.setAttribute('aria-pressed',on)});
  $$('.chip[data-f]').forEach(ch=>ch.onclick=()=>{const k=ch.dataset.f;state.f.has(k)?state.f.delete(k):state.f.add(k);syncChips();apply()});
  [[fA,'atoll'],[fT,'tier'],[fM,'mins']].forEach(([el,k])=>{if(el)el.onchange=()=>{state[k]=el.value;apply()}});
  window.__apply=()=>{if(state.f.has('saved'))apply()};
  const qb=$('#qbanner');
  function reset(){if(typeof ws!=='undefined'){ws.forEach((i,k)=>i.value=wdef[k]);weigh()}state.f.clear();state.q='';state.atoll=state.tier=state.mins='';state.sort='score';[fA,fT,fM].forEach(e=>e&&(e.value=''));$('#sort').value='score';$$('.q').forEach(q=>q.value='');syncChips();if(qb)qb.hidden=true;apply()}
  if(clr)clr.onclick=reset;
  $('#sort').onchange=e=>{state.sort=e.target.value;apply()};
  const qs=$$('.q');qs.forEach(q=>q.addEventListener('input',e=>{state.q=e.target.value.toLowerCase().trim();qs.forEach(o=>{if(o!==e.target)o.value=e.target.value});apply()}));
  const hs=$('#heroSearch');if(hs)hs.addEventListener('submit',e=>{e.preventDefault();if(hs.dataset.go)return;$('#resorts').scrollIntoView({behavior:'smooth'})});
  // intent shortcuts
  $$('[data-intent]').forEach(a=>a.onclick=e=>{e.preventDefault();state.f=new Set([a.dataset.intent]);syncChips();apply();$('#resorts').scrollIntoView({behavior:'smooth'})});
  // view toggle
  const vt=$$('[data-view]');const setView=v=>{grid.classList.toggle('list',v==='list');vt.forEach(b=>b.setAttribute('aria-pressed',b.dataset.view===v));try{localStorage.setItem('ms_view',v)}catch(e){}};
  vt.forEach(b=>b.onclick=()=>setView(b.dataset.view));try{if(localStorage.getItem('ms_view')==='list')setView('list')}catch(e){}
  // mobile filter sheet
  const fb=$('#fbtn'),ts=$('#tsel');if(fb&&ts){const tog=o=>{ts.classList.toggle('open',o);fb.setAttribute('aria-expanded',o);document.body.classList.toggle('sheet',o);if(o){const s=$('select',ts);s&&s.focus()}else fb.focus()};fb.onclick=()=>tog(!ts.classList.contains('open'));$('#tselx').onclick=()=>tog(false);$('#tselgo').onclick=()=>{tog(false);$('#resorts').scrollIntoView({behavior:'smooth'})};document.addEventListener('keydown',e=>{if(e.key==='Escape'&&ts.classList.contains('open'))tog(false)});document.body.addEventListener('click',e=>{if(e.target===document.body&&ts.classList.contains('open'))tog(false)});
    const upd=()=>{$('#tselgo').textContent='Show '+cnt(state)+' resorts'};ts.addEventListener('change',upd);fb.addEventListener('click',upd)}
  // personal weights
  const ws=$$('[data-w]'),wdef=ws.map(i=>i.value);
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
  if(p.get('q')){state.q=p.get('q').toLowerCase();qs.forEach(q=>q.value=state.q)}
  if(p.get('w')){const W=p.get('w').split(',');if(W.length===ws.length){ws.forEach((i,k)=>i.value=W[k]);weigh();const wp=$('#wpanel');if(wp)wp.open=true}}
  if(p.get('sort')){state.sort=p.get('sort');$('#sort').value=state.sort}
  apply();apply.ready=true;
  window.__applyQuiz=(fs,sort)=>{state.f=new Set(fs);syncChips();state.sort=sort||'score';$('#sort').value=state.sort;apply();const vis=cards.filter(c=>c.style.display!=='none');if(qb){qb.hidden=false;qb.innerHTML=vis.length?`<b>✨ Your quiz matches:</b> ${vis.length} resort${vis.length===1?'':'s'} — top pick <a href="/resorts/${vis[0].dataset.slug}/">${vis[0].dataset.name}</a> (${vis[0].dataset.score}/100).<button type="button" class="btn btn-ghost clearf" id="qreset">Start over</button>`:'No exact match — showing everything.';const r=$('#qreset');if(r)r.onclick=reset}location.hash='resorts'};
}
// ===== instant search suggestions (hero + 404) =====
const sq=$('#heroQ'),sl=$('#sugg');
if(sq&&sl){let IDX=null,items=[],act=-1;
  const load=()=>IDX?Promise.resolve(IDX):fetch('/assets/search.json').then(r=>r.json()).then(d=>IDX=d).catch(()=>IDX=[]);
  sq.addEventListener('focus',load,{once:true});
  const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const close=()=>{sl.hidden=true;sq.setAttribute('aria-expanded','false');act=-1;sq.removeAttribute('aria-activedescendant')};
  const mark=()=>{$$('li',sl).forEach((li,i)=>li.setAttribute('aria-selected',i===act));if(act>=0)sq.setAttribute('aria-activedescendant','sg'+act)};
  async function show(){const q=sq.value.toLowerCase().trim();if(q.length<2){close();return}await load();const ws=q.split(/\s+/);
    items=IDX.map(x=>{const t=x.t.toLowerCase();let sc=ws.every(w=>x.s.includes(w)||t.includes(w))?1:0;if(sc&&t.startsWith(q))sc+=3;else if(sc&&t.includes(q))sc+=2;if(sc&&x.k==='Resort')sc+=.5;return[sc,x]}).filter(a=>a[0]).sort((a,b)=>b[0]-a[0]).slice(0,7).map(a=>a[1]);
    sl.innerHTML=items.length?items.map((x,i)=>`<li id="sg${i}" role="option" aria-selected="false"><a href="${x.u}" tabindex="-1">${x.p?`<img src="${x.p}" alt="" width="44" height="34" referrerpolicy="no-referrer" loading="lazy">`:`<i>${{Atoll:'📍',Ranking:'🏆',Guide:'📖',Planner:'🗓️',Tool:'⚖️','Dive site':'🤿','Surf break':'🏄'}[x.k]||'•'}</i>`}<span><b>${esc(x.t)}</b><small>${x.k} · ${esc(x.m)}</small></span></a></li>`).join('')+`<li class="all" role="option" id="sg${items.length}" aria-selected="false"><a href="#resorts" tabindex="-1">See all ranking matches for “${esc(sq.value)}” →</a></li>`:`<li class="none">No match — try an atoll, “surf” or “overwater”.</li>`;
    sl.hidden=false;sq.setAttribute('aria-expanded','true');act=-1;
    $$('li a',sl).forEach(a=>a.addEventListener('mousedown',e=>{if(a.getAttribute('href')==='#resorts'){e.preventDefault();close();$('#resorts').scrollIntoView({behavior:'smooth'})}}))}
  sq.addEventListener('input',show);
  sq.addEventListener('keydown',e=>{const n=$$('li[role=option]',sl).length;if(sl.hidden||!n)return;if(e.key==='ArrowDown'){e.preventDefault();act=(act+1)%n;mark()}else if(e.key==='ArrowUp'){e.preventDefault();act=(act-1+n)%n;mark()}else if(e.key==='Escape'){close()}else if(e.key==='Enter'&&act>=0){e.preventDefault();const a=$('#sg'+act+' a');if(a.getAttribute('href')==='#resorts'){close();$('#resorts').scrollIntoView({behavior:'smooth'})}else location.href=a.href}});
  sq.addEventListener('blur',()=>setTimeout(close,150));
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
$$('[data-addcmp]').forEach(b=>b.onclick=()=>{const k=b.dataset.addcmp;if(!picks.includes(k)){if(picks.length>=3)picks.shift();picks.push(k)}syncTray();alertMini('Added to compare — pick up to 3')});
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
/* batch 6: one shared lightbox for every photo set (resort gallery, vs, atoll tour, card photo buttons) */
(()=>{let L=[],i=0,last=null,lb=null,big,cap,thumbs,cta,rev,spin;
const build=()=>{if(lb)return;lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo gallery');
lb.innerHTML='<button class="lx" aria-label="Close gallery">×</button><button class="lp" aria-label="Previous photo">‹</button><div class="lstage"><span class="lspin" aria-hidden="true"></span><img alt=""></div><button class="ln" aria-label="Next photo">›</button><div class="lfoot"><div class="lc" aria-live="polite"></div><div class="lact"><a class="btn btn-ghost sm lrev" href="#">Full review</a><a class="btn btn-primary sm lcta" href="#" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div><div class="lth" role="group" aria-label="Thumbnails"></div><small class="lcr">Photos: Booking.com</small></div>';
document.body.appendChild(lb);big=lb.querySelector('.lstage img');cap=lb.querySelector('.lc');thumbs=lb.querySelector('.lth');cta=lb.querySelector('.lcta');rev=lb.querySelector('.lrev');spin=lb.querySelector('.lspin');
big.onload=()=>lb.classList.remove('loading');big.onerror=()=>lb.classList.remove('loading');
lb.querySelector('.lx').onclick=close;lb.querySelector('.lp').onclick=()=>show(i-1);lb.querySelector('.ln').onclick=()=>show(i+1);
lb.onclick=e=>{if(e.target===lb||e.target.classList.contains('lstage'))close()};
document.addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')show(i-1);else if(e.key==='ArrowRight')show(i+1);else if(e.key==='Tab'){const f=[...lb.querySelectorAll('button,a')].filter(x=>x.offsetParent),a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
let x0=null;lb.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)show(i+(dx<0?1:-1));x0=null})};
const pre=n=>{const it=L[(n+L.length)%L.length];if(it){const im=new Image();im.referrerPolicy='no-referrer';im.src=it.src}};
function show(n){i=(n+L.length)%L.length;const it=L[i];if(big.getAttribute('src')!==it.src){lb.classList.add('loading');big.src=it.src}big.alt=it.alt||'';cap.textContent=(it.cap||'')+(L.length>1?'  ·  '+(i+1)+' / '+L.length:'');
cta.hidden=!it.aff;if(it.aff)cta.href=it.aff;rev.hidden=!it.rev||location.pathname===it.rev;if(it.rev)rev.href=it.rev;
[...thumbs.children].forEach((t,k)=>{t.classList.toggle('on',k===i);t.setAttribute('aria-current',k===i)});const t=thumbs.children[i];t&&thumbs.scrollTo({left:t.offsetLeft-thumbs.clientWidth/2+t.clientWidth/2,behavior:'smooth'});pre(i+1);pre(i-1)}
function open(items,n){build();L=items;last=document.activeElement;thumbs.innerHTML='';
L.forEach((it,k)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Photo '+(k+1));b.innerHTML='<img alt="" loading="lazy" referrerpolicy="no-referrer">';b.firstChild.src=it.src;b.onclick=()=>show(k);thumbs.appendChild(b)});
thumbs.hidden=L.length<2;lb.querySelector('.lp').hidden=lb.querySelector('.ln').hidden=L.length<2;show(n||0);lb.classList.add('open');document.body.style.overflow='hidden';lb.querySelector('.lx').focus()}
function close(){lb.classList.remove('open');document.body.style.overflow='';last&&last.focus()}
window.MSLB=open;
document.querySelectorAll('.lbset').forEach(set=>{const ims=[...set.querySelectorAll('img')];const items=ims.map(im=>({src:im.currentSrc||im.src,alt:im.alt,cap:im.dataset.lb,aff:im.dataset.aff,rev:im.dataset.rev}));
ims.forEach((im,n)=>{im.tabIndex=0;im.setAttribute('role','button');im.setAttribute('aria-label','Open photo '+(n+1)+' of '+ims.length+(im.dataset.lb?' — '+im.dataset.lb.split(' · ')[0]:''));im.onclick=()=>open(items,n);im.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(items,n)}}});
const wrap=set.closest('.gal-wrap');const ga=wrap&&wrap.querySelector('.gall');if(ga)ga.onclick=()=>open(items,0);const gc=wrap&&wrap.querySelector('.gcount');if(gc)set.addEventListener('scroll',()=>{gc.textContent=(Math.round(set.scrollLeft/set.clientWidth)+1)+' / '+ims.length+' · swipe'},{passive:true})});
let PJ=null;const getP=()=>PJ||(PJ=fetch('/assets/photos.json').then(r=>r.json()));
document.addEventListener('click',e=>{const b=e.target.closest('.phbtn');if(!b)return;e.preventDefault();b.classList.add('busy');getP().then(P=>{const d=P[b.dataset.ph];b.classList.remove('busy');if(!d)return;
open(d.p.map((src,k)=>({src,alt:d.n+' photo '+(k+1),cap:d.n+' · MaldivesScore '+d.s+(d.g?' · guests '+d.g.toFixed(1)+'/10':''),aff:d.a,rev:'/resorts/'+b.dataset.ph+'/'})),0)}).catch(()=>{b.classList.remove('busy');location.href='/resorts/'+b.dataset.ph+'/'})});
document.addEventListener('pointerover',e=>{if(e.target.closest&&e.target.closest('.phbtn'))getP()},{passive:true});
/* broken remote photo -> clean placeholder instead of a broken-image icon */
document.addEventListener('error',e=>{const im=e.target;if(im.tagName!=='IMG'||!/bstatic/.test(im.src)||im.dataset.dead)return;im.dataset.dead=1;im.style.visibility='hidden';const p=im.parentElement;p&&p.classList.add('nophoto')},true);
})();
(()=>{const mb=document.getElementById('mbar'),hero=document.querySelector('.dhero');
if(mb&&hero){const on=()=>mb.classList.toggle('show',window.scrollY>hero.offsetHeight+200);addEventListener('scroll',on,{passive:true});on()}
const sn=document.querySelector('.secnav');if(sn&&'IntersectionObserver' in window){const links=[...sn.querySelectorAll('a')];const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>{const on=l.getAttribute('href')==='#'+e.target.id;l.classList.toggle('on',on);if(on)sn.scrollTo({left:l.offsetLeft-20,behavior:'smooth'})})}}),{rootMargin:'-140px 0px -60% 0px'});
links.forEach(l=>{const t=document.querySelector(l.getAttribute('href'));t?io.observe(t):l.remove()})}})();
/* batch 5: reading progress on guides */
(()=>{const pb=document.querySelector('.rprog b'),ar=document.querySelector('.article');if(!pb||!ar)return;const on=()=>{const r=ar.getBoundingClientRect(),h=r.height-innerHeight;pb.style.width=Math.max(0,Math.min(100,(-r.top)/(h>0?h:1)*100))+'%'};addEventListener('scroll',on,{passive:true});on()})();
// ===== sortable ranking tables + best-for filters (Batch 7) =====
document.querySelectorAll('table.rankt').forEach(tb=>{const body=tb.tBodies[0];if(!body)return;
  tb.querySelectorAll('.srt').forEach(btn=>btn.onclick=()=>{const k=btn.dataset.sk,th=btn.closest('th,td');const cur=th.getAttribute('aria-sort')||'none';
    const asc=k==='rank'||k==='m'||k==='t'?cur!=='ascending':cur==='descending';
    tb.querySelectorAll('thead [aria-sort]').forEach(x=>x.setAttribute('aria-sort','none'));th.setAttribute('aria-sort',asc?'ascending':'descending');
    [...body.rows].sort((a,b)=>((+a.dataset[k])-(+b.dataset[k]))*(asc?1:-1)).forEach(r=>body.appendChild(r))})});
(()=>{const bs=document.querySelectorAll('[data-bf]');if(!bs.length)return;const c=document.getElementById('bfc'),rows=[...document.querySelectorAll('.rankt tbody tr')],cards=[...document.querySelectorAll('#bgrid .card')];
  const test=(f,d)=>!f||(f[0]==='t'?d.t===f.slice(1)||d.tier===f.slice(1):f==='q'?+(d.m||d.mins)<=30:f==='k'?(d.k||d.kids)==='1':f==='s'?(d.sp?d.sp==='0':!/Seaplane/.test(d.transfer)):true);
  bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});const f=b.dataset.bf;let n=0;
    rows.forEach(r=>{const ok=test(f,r.dataset);r.hidden=!ok;n+=ok});cards.forEach(cd=>{cd.style.display=test(f,cd.dataset)?'':'none'});c.textContent=n+' resort'+(n===1?'':'s')})})();
// ===== interactive atoll map + atoll filters (Batch 8) =====
(()=>{const maps=document.querySelectorAll('.amap');if(!maps.length)return;let D=null,pt='mouse';
  const load=()=>D?Promise.resolve(D):fetch('/assets/atolls.json').then(r=>r.json()).then(j=>D=j).catch(()=>null);
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
  maps.forEach(m=>{const box=m.closest('.agrid');const info=box&&box.querySelector('.amapinfo');if(!info)return;
    const show=dot=>load().then(d=>{if(!d)return;const x=d[dot.dataset.a];if(!x)return;m.querySelectorAll('.adot').forEach(o=>o.classList.toggle('hl',o===dot));
      info.innerHTML=`${x.ph?`<img src="${esc(x.ph)}" alt="${esc(x.tn)}" loading="lazy" referrerpolicy="no-referrer" width="500" height="300">`:''}<div class="ai"><span class="kicker">${esc(x.r)} atolls</span><b class="serif">${esc(x.n)} Atoll</b><p>${esc(x.d)}</p><ul><li><b>${x.c}</b> resort${x.c===1?'':'s'} scored · avg <b>${x.avg}</b></li><li>${esc(x.tp)} · fastest ~${x.f} min</li><li>Price ${esc(x.p)}</li><li>Top pick: <a href="${esc(x.tu)}">${esc(x.tn)}</a> (${x.ts})</li></ul><a class="btn btn-primary sm" href="/atolls/${dot.dataset.a}/">Open ${esc(x.n)} Atoll →</a></div>`})
    const dd=info.dataset.def&&m.querySelector(`.adot[data-a="${info.dataset.def}"]`);if(dd){const ob=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){ob.disconnect();show(dd)}},{rootMargin:'200px'});ob.observe(m)}
    m.querySelectorAll('.adot').forEach(dot=>{dot.addEventListener('pointerdown',e=>pt=e.pointerType,{passive:true});
      dot.addEventListener('mouseenter',()=>show(dot));dot.addEventListener('focus',()=>show(dot));
      dot.addEventListener('click',e=>{if(pt==='touch'&&!dot.classList.contains('hl')){e.preventDefault();show(dot).then(()=>info.scrollIntoView({behavior:'smooth',block:'nearest'}))}})})});
  const fs=document.querySelectorAll('[data-af]');if(!fs.length)return;const cnt=document.getElementById('afc');
  fs.forEach(b=>b.onclick=()=>{fs.forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});const k=b.dataset.af,ok=el=>!k||(' '+el.dataset.tags+' ').includes(' '+k+' ');let n=0;
    document.querySelectorAll('.amap .adot').forEach(d=>{const y=ok(d);d.classList.toggle('dim',!y);n+=y});
    document.querySelectorAll('.acard').forEach(c=>c.style.display=ok(c)?'':'none');
    document.querySelectorAll('.atable tbody tr').forEach(r=>r.hidden=!ok(r));
    document.querySelectorAll('.aregion').forEach(g=>g.hidden=![...g.querySelectorAll('.acard')].some(c=>c.style.display!=='none'));
    if(cnt)cnt.textContent=n+' atoll'+(n===1?'':'s')})})();
// Batch 11: guide ToC active section + sticky guide price bar
(()=>{const links=[...document.querySelectorAll('.gside .toc a')];if(links.length&&'IntersectionObserver' in window){const m=new Map(links.map(a=>[a.getAttribute('href').slice(1),a]));const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.remove('on'));const a=m.get(e.target.id);a&&a.classList.add('on')}})},{rootMargin:'-80px 0px -70% 0px'});m.forEach((a,id)=>{const el=document.getElementById(id);el&&io.observe(el)})}
const bar=document.querySelector('.gpbar'),ar=document.querySelector('.article,[data-barzone]');if(!bar||!ar)return;const ft=document.querySelector('footer');const on=()=>{const r=ar.getBoundingClientRect();const f=ft?ft.getBoundingClientRect().top<innerHeight:false;bar.hidden=!(r.top<-300&&!f)};addEventListener('scroll',on,{passive:true});on()})();
// ===== Batch 13: trip dates (ms_trip) — remembered on this device and passed to Booking.com on every Check prices link =====
(()=>{const K='ms_trip',p2=n=>String(n).padStart(2,'0'),ymd=x=>x.getFullYear()+'-'+p2(x.getMonth()+1)+'-'+p2(x.getDate()),td=ymd(new Date());
const add=(d,n)=>{const x=new Date(d+'T00:00');x.setDate(x.getDate()+n);return ymd(x)};
let T=null;try{T=JSON.parse(localStorage.getItem(K)||'null')}catch(e){}
const ok=t=>t&&t.ci&&t.co&&t.ci>=td&&t.co>t.ci;if(T&&!ok(T))T=null;
const nights=t=>Math.round((new Date(t.co+'T00:00')-new Date(t.ci+'T00:00'))/864e5);
const fmt=d=>new Date(d+'T00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short'});
const pl=(n,w,s='s')=>n+' '+w+(n==1?'':s);
const lab=t=>`${fmt(t.ci)} – ${fmt(t.co)} · ${pl(nights(t),'night')} · ${pl(+t.ad,'adult')}${+t.ch?' · '+pl(+t.ch,'child','ren'):''}`;
function dl(a){if(a.dataset.md)return;const o=a.dataset.o||(a.dataset.o=a.getAttribute('href'));if(!T){if(a.getAttribute('href')!==o)a.href=o;return}
  try{const u=new URL(o),b=new URL(u.searchParams.get('url'));['checkin','checkout','group_adults','group_children','no_rooms'].forEach(k=>b.searchParams.delete(k));
  b.searchParams.set('checkin',T.ci);b.searchParams.set('checkout',T.co);b.searchParams.set('group_adults',T.ad);b.searchParams.set('group_children',T.ch);b.searchParams.set('no_rooms','1');u.searchParams.set('url',b.toString());a.href=u.toString()}catch(e){}}
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="kqzyfj.com"]');if(a)dl(a)},true);
function sync(){
  document.querySelectorAll('[data-avail]').forEach(b=>{const f=n=>b.querySelector(`[name=${n}]`);f('ci').min=td;f('co').min=T?add(T.ci,1):add(td,1);
    if(T){f('ci').value=T.ci;f('co').value=T.co;f('ad').value=T.ad;f('ch').value=T.ch}else{f('ci').value='';f('co').value=''}
    b.querySelector('.avn').textContent=T?lab(T):'Add your dates to see live prices';b.querySelector('.avx').hidden=!T;
    const gs=b.querySelectorAll('.avgo');gs.forEach(a=>{if(!a.dataset.t)a.dataset.t=a.textContent;a.textContent=T?(gs.length>1?a.dataset.n:a.dataset.n?'See prices':a.dataset.t)+' · '+fmt(T.ci)+' – '+fmt(T.co):a.dataset.t})});
  document.querySelectorAll('[data-tripchip]').forEach(c=>c.textContent=T?'📅 '+fmt(T.ci)+' – '+fmt(T.co):'📅 Add dates');
  document.querySelectorAll('a[href*="kqzyfj.com"]').forEach(dl);
  document.querySelectorAll('[data-tcalc]').forEach(c=>{if(T&&!c.dataset.touched){c.querySelector('[name=n]').value=nights(T);c.querySelector('[name=g]').value=(+T.ad)+(+T.ch)}c.dispatchEvent(new Event('input'))})}
document.addEventListener('change',e=>{const b=e.target.closest&&e.target.closest('[data-avail]');if(!b)return;const f=n=>b.querySelector(`[name=${n}]`);
  let ci=f('ci').value,co=f('co').value;if(ci&&ci<td)ci=td;if(ci&&(!co||co<=ci))co=add(ci,7);
  if(ci&&co){T={ci,co,ad:f('ad').value,ch:f('ch').value};try{localStorage.setItem(K,JSON.stringify(T))}catch(e){}}else if(T){T.ad=f('ad').value;T.ch=f('ch').value}
  sync()});
document.addEventListener('click',e=>{const x=e.target.closest&&e.target.closest('.avx');if(x){T=null;try{localStorage.removeItem(K)}catch(e){}sync();return}
  const c=e.target.closest&&e.target.closest('[data-tripchip]');if(c){const b=[...document.querySelectorAll('[data-avail]')].find(x=>x.offsetParent!==null);if(b){b.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(()=>{const i=b.querySelector('[name=ci]');i.focus({preventScroll:true});try{i.showPicker&&i.showPicker()}catch(e){}},400)}}});
// true-cost calculator: 10% service charge, 17% T-GST on price + service charge, US$12 green tax per guest (2+) per night
document.querySelectorAll('[data-tcalc]').forEach(c=>{const g=n=>c.querySelector(`[name=${n}]`),o=k=>c.querySelector(`[data-o=${k}]`),M=v=>'US$'+Math.round(v).toLocaleString('en-US');
  c.addEventListener('input',e=>{if(e.isTrusted)c.dataset.touched=1;const r=+g('rate').value,n=Math.max(1,+g('n').value||1),q=Math.max(1,+g('g').value||1),inc=g('inc').checked,green=12*q*n;let room,sc,gst,tot;
    if(!r){['room','sc','gst','green','tot','pn'].forEach(k=>o(k).textContent='—');c.querySelector('.tcnote').textContent='Type a nightly price to see the total.';return}
    if(inc){tot=r*n;room=Math.max(0,(tot-green)/1.1/1.17);sc=room*.1;gst=(room+sc)*.17}else{room=r*n;sc=room*.1;gst=(room+sc)*.17;tot=room+sc+gst+green}
    o('room').textContent=M(room);o('sc').textContent=M(sc);o('gst').textContent=M(gst);o('green').textContent=M(green);o('tot').textContent=M(tot);o('pn').textContent=M(tot/n);
    c.querySelector('.tcnote').textContent=inc?`Your price already includes taxes: about ${M(room/n)} a night is the room itself, ${M((tot-room)/n)} a night is tax.`:`Taxes and fees add ${M(tot-room)} — ${Math.round((tot-room)/room*100)}% on top of the price you typed.`})});
sync()})();
// ===== Batch 14: accessibility helpers =====
(()=>{const b=document.querySelector('.burger'),nv=document.querySelector('.nav nav');if(!b||!nv)return;
const set=o=>{nv.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');b.textContent=o?'✕':'☰'};
b.onclick=()=>{const o=!nv.classList.contains('open');set(o);if(o){const f=nv.querySelector('a');f&&f.focus()}};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nv.classList.contains('open')){set(false);b.focus()}});
document.addEventListener('click',e=>{if(nv.classList.contains('open')&&!nv.contains(e.target)&&!b.contains(e.target))set(false)});
nv.addEventListener('click',e=>{if(e.target.closest('a'))set(false)})})();
// "/" jumps to the page's search box (like GitHub, YouTube); ignored while typing
(()=>{const q=document.querySelector('input.q,#gq,input[type=search]');if(!q)return;
document.addEventListener('keydown',e=>{if(e.key!=='/'||e.ctrlKey||e.metaKey||e.altKey)return;const t=e.target;if(t&&(t.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)))return;e.preventDefault();q.focus();q.select&&q.select()});
if(!q.getAttribute('aria-keyshortcuts'))q.setAttribute('aria-keyshortcuts','/');
if(!q.title)q.title='Press / to search'})();
