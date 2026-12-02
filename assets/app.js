(function(){
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
// ===== Batch 17: one search engine for the whole site (typo- and accent-tolerant, everyday-word synonyms) =====
const MS=(()=>{let IDX=null,PR=null;
  const norm=t=>(t||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[’']/g,'').replace(/&/g,' and ').replace(/[-_/·,.()]/g,' ');
  const hnorm=t=>(t||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
  const STOP=new Set(['the','a','an','in','at','of','for','and','with','to','on','is','maldives','maldive','maldivian','resort','resorts','best','top','me','my','show','find']);
  const SYN={kid:'kids',kids:'kids',child:'kids',children:'kids',childrens:'kids',family:'kids',families:'kids',toddler:'kids',baby:'kids',teen:'kids',teens:'kids',
    cheap:'value',budget:'value',affordable:'value',value:'value',inexpensive:'value',
    snorkeling:'snorkel',snorkelling:'snorkel',snorkel:'snorkel',reef:'reef',
    scuba:'diving',dive:'diving',diving:'diving',diver:'diving',divers:'diving',
    honeymoon:'romance',honeymooners:'romance',romantic:'romance',romance:'romance',couple:'romance',couples:'romance',
    adult:'adults',adults:'adults',adultsonly:'adults',
    ai:'allinc',allinclusive:'allinc',inclusive:'allinc',
    airport:'airport',close:'airport',near:'airport',nearest:'airport',quick:'airport',
    boat:'speedboat',speedboat:'speedboat',plane:'seaplane',seaplane:'seaplane',seaplanes:'seaplane',
    underwater:'under',undersea:'under',
    gym:'gym',fitness:'gym',workout:'gym',yoga:'gym',spa:'spa',wellness:'spa',
    food:'dining',restaurant:'dining',restaurants:'dining',dining:'dining',eat:'dining',
    surfing:'surf',surfer:'surf',surfers:'surf',waves:'surf',
    overwater:'water',bungalow:'water',bungalows:'water',
    christmas:'dec',xmas:'dec','new year':'dec',easter:'apr',summer:'summer',winter:'winter',
    whaleshark:'whale',whalesharks:'whale',mantas:'manta',turtles:'turtle',sharks:'shark',
    luxurious:'lux',luxury:'lux',splurge:'lux',
    male:'male',vs:'vs',versus:'vs'};
  const ALT={kids:['kid','children','famil'],value:['value','budget','affordable','cheap'],snorkel:['snorkel','house reef'],reef:['reef'],diving:['diving','dive'],romance:['romance','honeymoon','couples','adults'],adults:['adult'],allinc:['all inclusive'],airport:['airport','short transfer','speedboat'],speedboat:['speedboat','yacht'],seaplane:['seaplane'],under:['underwater','undersea'],gym:['gym','fitness','wellness'],spa:['spa','wellness'],dining:['dining','restaurant'],surf:['surf'],water:['overwater','water villa'],dec:['december'],apr:['april'],summer:['june','july','august'],winter:['december','january','february'],whale:['whale'],manta:['manta'],turtle:['turtle'],shark:['shark'],lux:['luxury'],male:['male'],vs:['vs']};
  const osa=(a,b)=>{const m=a.length,n=b.length;if(!m)return n;if(!n)return m;let p2=null,p=[...Array(n+1).keys()],c;for(let i=1;i<=m;i++){c=[i];for(let j=1;j<=n;j++){const k=a[i-1]===b[j-1]?0:1;c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+k);if(p2&&i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])c[j]=Math.min(c[j],p2[j-2]+1)}p2=p;p=c}return p[n]};
  const prep=d=>{d.forEach(x=>{x.tn=norm(x.t);x.n=x.tn+' '+norm(x.s)+' '+norm(x.m)+(x.x?' '+norm(x.x):'');x.w=[...new Set(x.n.split(/\s+/).filter(w=>w.length>2))]});return d};
  const ver=document.documentElement.dataset.idx;
  const deep=()=>fetch('/assets/search-deep.json').then(r=>r.json()).catch(()=>[]);// Batch 27: resort sub-pages + FAQ answers, merged in
  const load=()=>IDX?Promise.resolve(IDX):(PR||(PR=fetch(ver?`/assets/search.${ver}.json`:'/assets/search.json').then(r=>r.json()).then(d=>{IDX=prep(d);deep().then(x=>{if(x.length){IDX.push(...prep(x));document.dispatchEvent(new Event('ms-deep'))}});return IDX}).catch(()=>IDX=[])));
  const toks=q=>{const all=norm(q).split(/\s+/).filter(Boolean);const t=all.filter(w=>!STOP.has(w));return(t.length?t:all).map(w=>({w,alts:SYN[w]?[...new Set([w,...ALT[SYN[w]]])]:[w]}))};
  function tscore(tk,x){let best=0;for(const a of tk.alts){if(x.n.includes(a)){best=Math.max(best,x.tn.includes(a)?1.5:1);if(best>1)return best;continue}
      if(a.length>=4&&!a.includes(' ')){const tol=a.length>=7?2:1;for(const w of x.w){if(w[0]!==a[0]&&w[1]!==a[1])continue;if(w.length<a.length-tol)continue;const d=Math.min(osa(a,w.slice(0,a.length)),w.length<=a.length+tol?osa(a,w):9);if(d<=tol){best=Math.max(best,x.tn.split(' ').includes(w)?.9:.55);break}}}}
    return best}
  const KW={Resort:1.2,'New review':1.2,Atoll:1,Ranking:.9,Month:.8,Guide:.7,Planner:.6,Tool:.5,Site:.3,Restaurant:.4,"Kids' club":.3,'Dive site':.4,'Surf break':.4,'Head-to-head':.1,'Guide section':.15,'Guide FAQ':0,'Resort page':.35,FAQ:.05};
  function search(q,lim){if(!IDX)return[];const tk=toks(q);if(!tk.length)return[];const tq=tk.map(t=>t.w).join(' ');const vs=tk.some(t=>t.alts.includes('vs'));const out=[];
    for(const x of IDX){let s=0,ok=true;for(const t of tk){const v=tscore(t,x);if(!v){ok=false;break}s+=v}if(!ok)continue;s=s/tk.length;
      if(x.tn===tq)s+=6;else if(x.tn.startsWith(tq))s+=4;else if(x.tn.includes(tq))s+=2.5;
      s+=KW[x.k]||0;if(vs&&x.k==='Head-to-head')s+=2.5;const sc=/(\d+)\/100/.exec(x.m);if(sc)s+=+sc[1]/400;out.push([s,x])}
    return out.sort((a,b)=>b[0]-a[0]).slice(0,lim||400).map(a=>a[1])}
  function suggest(q){if(!IDX)return null;const nq=norm(q).trim();if(nq.length<3)return null;let best=null,bd=99;
    for(const x of IDX){if(!/Resort|New review|Atoll|Month/.test(x.k))continue;const cand=[x.tn,x.tn.replace(/ atoll$/,''),x.tn.replace(/^the maldives in /,'')];for(const c of cand){const d=Math.min(osa(nq,c),osa(nq,c.slice(0,nq.length))+1);if(d<bd){bd=d;best=x}}}
    return bd<=Math.max(2,Math.floor(nq.length/3))?best:null}
  const esc=t=>(t||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  function hl(t,q){const h=hnorm(t),R=[];toks(q).forEach(tk=>tk.alts.forEach(a=>{if(a.length<2)return;const i=h.indexOf(a);if(i>=0)R.push([i,i+a.length])}));if(!R.length||h.length!==t.length)return esc(t);
    R.sort((a,b)=>a[0]-b[0]);const M=[];R.forEach(r=>{const l=M[M.length-1];if(l&&r[0]<=l[1])l[1]=Math.max(l[1],r[1]);else M.push([...r])});let o='',p=0;M.forEach(([a,b])=>{o+=esc(t.slice(p,a))+'<mark>'+esc(t.slice(a,b))+'</mark>';p=b});return o+esc(t.slice(p))}
  const ICON={Atoll:'📍',Ranking:'🏆',Guide:'📖','Guide section':'📖','Guide FAQ':'❓',Planner:'🗓️',Month:'🗓️',Tool:'🧮','Dive site':'🤿','Surf break':'🏄',Restaurant:'🍽️',"Kids' club":'🧒','Head-to-head':'⚖️',Site:'ℹ️','Resort page':'🏝️',FAQ:'💬'};
  const GROUP=k=>({'New review':'Resort',"Kids' club":'Resort','Resort page':'Resort',FAQ:'Answer','Guide section':'Guide','Guide FAQ':'Guide',Planner:'Guide',Tool:'Guide',Site:'Guide','Dive site':'Water','Surf break':'Water'}[k]||k);
  function li(x,i,pre,q,qa){const pic=x.p?`<img src="${x.p}" alt="" width="${qa?96:44}" height="${qa?72:34}" referrerpolicy="no-referrer" loading="lazy">`:`<i>${ICON[x.k]||'🏝️'}</i>`;
    return `<li id="${pre}${i}" role="option" aria-selected="false"${qa?' class="qa"':''}><a href="${x.u}" tabindex="-1" data-rec="${esc(x.t)}">${pic}<span><b>${hl(x.t,q)}</b><small>${x.k} · ${esc(x.m)}</small>${(qa||x.k==='FAQ')&&x.x?`<small class="qx">${esc(x.x)}</small>`:''}</span></a>${qa&&x.a?`<a class="btn btn-primary sm qcp" href="${x.a}" target="_blank" rel="nofollow sponsored noopener" tabindex="-1">Check prices</a>`:''}</li>`}
  const isQA=(x,q)=>x&&/Resort|New review/.test(x.k)&&x.tn.includes(toks(q).map(t=>t.w).join(' '));
  const REC='ms_rs';const recent=()=>{try{return JSON.parse(localStorage.getItem(REC)||'[]')}catch(e){return[]}};
  const remember=t=>{t=(t||'').trim();if(t.length<2)return;try{localStorage.setItem(REC,JSON.stringify([t,...recent().filter(x=>x.toLowerCase()!==t.toLowerCase())].slice(0,6)))}catch(e){}};
  const qmatch=(n,q)=>{let W=null;return toks(q).every(tk=>tk.alts.some(a=>{if(n.includes(a))return true;if(a.length<4||a.includes(' '))return false;const tol=a.length>=7?2:1;W=W||n.split(/\s+/);return W.some(w=>(w[0]===a[0]||w[1]===a[1])&&w.length>=a.length-tol&&osa(a,w.slice(0,a.length))<=tol)}))};
  return{qmatch,load,search,suggest,li,hl,esc,isQA,GROUP,recent,remember,norm,toks,ready:()=>!!IDX}})();
window.MS=MS;
// listbox keyboard helper shared by every search box
function sNav(inp,box,onAll){let act=-1;const opts=()=>$$('li[role=option]',box);const mark=()=>{opts().forEach((li,i)=>li.setAttribute('aria-selected',i===act));const o=opts()[act];if(o){inp.setAttribute('aria-activedescendant',o.id);o.scrollIntoView({block:'nearest'})}else inp.removeAttribute('aria-activedescendant')};
  inp.addEventListener('keydown',e=>{const n=opts().length;if(!n)return;if(e.key==='ArrowDown'){e.preventDefault();act=(act+1)%n;mark()}else if(e.key==='ArrowUp'){e.preventDefault();act=(act-1+n)%n;mark()}else if(e.key==='Enter'&&act>=0){e.preventDefault();const a=$('a',opts()[act]);MS.remember(a.dataset.rec||inp.value);if(onAll&&a.getAttribute('href')==='#resorts')onAll();else location.href=a.href}});
  box.addEventListener('mousedown',e=>{const a=e.target.closest('a');if(a&&a.dataset.rec)MS.remember(a.dataset.rec)});
  return{reset:()=>{act=-1;mark()}}}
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
  const match=(c,st)=>[...st.f].every(k=>tests[k](c))&&(!st.q||MS.qmatch(c._n||(c._n=MS.norm(c.dataset.search)),st.q))&&(!st.atoll||c.dataset.atoll===st.atoll)&&(!st.tier||c.dataset.tier===st.tier)&&(!st.mins||+c.dataset.mins<=+st.mins);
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
  window.__applyQuiz=(fs,sort)=>{state.f=new Set(fs);syncChips();state.sort=sort||'score';$('#sort').value=state.sort;apply();const vis=cards.filter(c=>c.style.display!=='none');if(qb){qb.hidden=false;qb.innerHTML=vis.length?`<b>✨ Your quiz matches:</b> ${vis.length} resort${vis.length===1?'':'s'} — top pick <a href="/resorts/${vis[0].dataset.slug}/">${vis[0].dataset.name}</a> (${vis[0].dataset.score}/100).<button type="button" class="btn btn-ghost clearf" id="qreset">Start over</button>`:'No exact match — showing everything.';const r=$('#qreset');if(r)r.onclick=reset;if(vis.length)qcard(vis.slice(0,3).map(c=>({n:c.dataset.name,s:c.dataset.score,a:c.dataset.atoll,u:'/resorts/'+c.dataset.slug+'/'})),fs)}location.hash='resorts'};
  // Batch 27 (ROADMAP 71): shareable quiz result card — a PNG drawn on the device plus a link that reopens the same matches
  function qcard(top,fs){const u=location.origin+'/?f='+fs.join(',')+'#resorts';const b=document.createElement('button');b.type='button';b.className='btn btn-primary sm';b.id='qshare';b.textContent='📤 Share my result';qb.appendChild(b);
    b.onclick=async()=>{const cv=document.createElement('canvas');cv.width=1200;cv.height=630;const x=cv.getContext('2d');const g=x.createLinearGradient(0,0,1200,630);g.addColorStop(0,'#062a3d');g.addColorStop(1,'#0a6b73');x.fillStyle=g;x.fillRect(0,0,1200,630);
      x.fillStyle='#9be7df';x.font='600 30px Inter,sans-serif';x.fillText('MY MALDIVES MATCHES · MaldivesScore quiz',70,90);x.fillStyle='#fff';x.font='700 58px Fraunces,Georgia,serif';x.fillText('My top '+top.length+' resort'+(top.length>1?'s':''),70,170);
      top.forEach((t,k)=>{const y=260+k*110;x.fillStyle='rgba(255,255,255,.1)';x.fillRect(70,y-62,1060,92);x.fillStyle='#17c3b2';x.font='800 44px Inter,sans-serif';x.fillText(t.s,100,y);x.fillStyle='#fff';x.font='700 38px Fraunces,Georgia,serif';x.fillText((k+1)+'. '+t.n,220,y-6);x.fillStyle='#cfe6ea';x.font='500 24px Inter,sans-serif';x.fillText((t.a?t.a+' Atoll · ':'')+'score out of 100',220,y+22)});
      x.fillStyle='#9be7df';x.font='600 26px Inter,sans-serif';x.fillText('Take the 60-second quiz → '+location.host,70,590);
      const blob=await new Promise(r=>cv.toBlob(r,'image/png'));const file=blob&&new File([blob],'my-maldives-matches.png',{type:'image/png'});const txt='My Maldives resort matches: '+top.map(t=>t.n+' ('+t.s+')').join(', ');
      try{if(file&&navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],title:'My Maldives matches',text:txt,url:u});return}if(navigator.share){await navigator.share({title:'My Maldives matches',text:txt,url:u});return}}catch(e){return}
      const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='my-maldives-matches.png';a.click();try{await navigator.clipboard.writeText(u);alertMini('Card saved · link copied ✓')}catch(e){alertMini('Card saved ✓')}}}
}
// ===== instant search suggestions (home hero) =====
const sq=$('#heroQ'),sl=$('#sugg');
if(sq&&sl){
  sq.addEventListener('focus',MS.load,{once:true});
  const close=()=>{sl.hidden=true;sq.setAttribute('aria-expanded','false');nav.reset()};
  const toAll=()=>{close();$('#resorts').scrollIntoView({behavior:'smooth'})};
  const nav=sNav(sq,sl,toAll);
  async function show(){const q=sq.value.trim();if(q.length<2){close();return}await MS.load();const items=MS.search(q,7);
    const dym=!items.length&&MS.suggest(q);
    sl.innerHTML=items.length?items.map((x,i)=>MS.li(x,i,'sg',q,i===0&&MS.isQA(x,q))).join('')+`<li class="all" role="option" id="sg${items.length}" aria-selected="false"><a href="/search/?q=${encodeURIComponent(q)}" tabindex="-1" data-rec="${MS.esc(q)}">All site results for “${MS.esc(q)}” →</a></li><li class="all" role="option" id="sg${items.length+1}" aria-selected="false"><a href="#resorts" tabindex="-1">Filter the ranking by “${MS.esc(q)}” ↓</a></li>`:(dym?`<li role="option" id="sg0" aria-selected="false"><a href="${dym.u}" tabindex="-1" data-rec="${MS.esc(dym.t)}"><i>💡</i><span><b>Did you mean ${MS.esc(dym.t)}?</b><small>${dym.k} · ${MS.esc(dym.m)}</small></span></a></li>`:`<li class="none">No match — try an atoll, “surf” or “overwater”.</li>`);
    sl.hidden=false;sq.setAttribute('aria-expanded','true');nav.reset();
    $$('li a',sl).forEach(a=>{if(a.getAttribute('href')==='#resorts')a.addEventListener('mousedown',e=>{e.preventDefault();toAll()})})}
  sq.addEventListener('input',show);
  sq.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
  sq.addEventListener('blur',()=>setTimeout(close,150));
}
// ===== Batch 17: search overlay on every page (header 🔍, "/" or Ctrl/Cmd+K) =====
const srm=$('#srm');
if(srm){const q=$('#gsq'),R=$('#gsr'),dlg=$('.sdlg',srm);let opener=null,tm=0;const nav=sNav(q,R);
  const POP=['Overwater villa','Honeymoon','Kids club','All inclusive','Baa Atoll','Whale sharks','Speedboat','December'];
  const chips=(l,t)=>l.length?`<li class="sgh" role="presentation">${t}</li>`+l.map((x,i)=>`<li role="option" id="gr${t[0]}${i}" aria-selected="false"><a href="/search/?q=${encodeURIComponent(x)}" tabindex="-1" data-rec="${MS.esc(x)}"><i>${t[0]==='R'?'🕘':'🔥'}</i><span><b>${MS.esc(x)}</b></span></a></li>`).join(''):'';
  function empty(){R.innerHTML=`<ul role="presentation">${chips(MS.recent(),'Recent searches')}${chips(POP,'Popular searches')}</ul>`;nav.reset()}
  async function draw(){const v=q.value.trim();if(v.length<2){empty();return}await MS.load();const all=MS.search(v);const cap={'Head-to-head':3,'Guide section':3,'Guide FAQ':2,'Resort page':3,FAQ:2,Restaurant:4,'Dive site':3,'Surf break':3},seen={};const top=all.filter(x=>{seen[x.k]=(seen[x.k]||0)+1;return seen[x.k]<=(cap[x.k]||9)}).slice(0,9);
    if(!top.length){const d=MS.suggest(v);R.innerHTML=`<ul role="presentation">${d?`<li class="sgh" role="presentation">No exact match</li><li role="option" id="gr0" aria-selected="false"><a href="${d.u}" tabindex="-1" data-rec="${MS.esc(d.t)}"><i>💡</i><span><b>Did you mean ${MS.esc(d.t)}?</b><small>${d.k} · ${MS.esc(d.m)}</small></span></a></li>`:`<li class="none">Nothing found for “${MS.esc(v)}”. Try an atoll, a month, “kids club” or “overwater”.</li>`}${chips(POP.slice(0,5),'Popular searches')}</ul>`;nav.reset();return}
    let last='';R.innerHTML='<ul role="presentation">'+top.map((x,i)=>{const g=MS.GROUP(x.k);const hd=g!==last&&i>0&&g!==MS.GROUP(top[i-1].k)?'':'';last=g;return hd+MS.li(x,i,'gr',v,i===0&&MS.isQA(x,v))}).join('')+`<li class="all" role="option" id="gr${top.length}" aria-selected="false"><a href="/search/?q=${encodeURIComponent(v)}" tabindex="-1" data-rec="${MS.esc(v)}">See all ${all.length} result${all.length===1?'':'s'} for “${MS.esc(v)}” →</a></li></ul>`;nav.reset()}
  const open=e=>{if(e){if(e.ctrlKey||e.metaKey||e.shiftKey||e.button===1)return;e.preventDefault()}opener=document.activeElement;srm.classList.add('show');document.documentElement.classList.add('noscroll');MS.load().then(()=>{if(q.value.trim().length>1)draw()});q.focus();q.select();draw()};
  const close=()=>{srm.classList.remove('show');document.documentElement.classList.remove('noscroll');if(opener&&opener.focus)opener.focus()};
  window.__openSearch=open;document.addEventListener('ms-deep',()=>{if(srm.classList.contains('show')&&q.value.trim().length>1)draw()});
  $$('[data-search]').forEach(b=>{b.addEventListener('click',open);['pointerenter','focus','touchstart'].forEach(ev=>b.addEventListener(ev,MS.load,{once:true,passive:true}))});
  $('.sx',srm).onclick=close;srm.addEventListener('mousedown',e=>{if(e.target===srm)close()});
  q.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(draw,60)});
  $('form',srm).addEventListener('submit',()=>MS.remember(q.value));
  srm.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();close()}if(e.key==='Tab'){const f=$$('input,button',dlg);const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
  document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&!e.altKey&&e.key.toLowerCase()==='k'){e.preventDefault();srm.classList.contains('show')?close():open()}});
}
// ===== Batch 17: full search results page (/search/?q=) =====
const spq=$('#spq'),spr=$('#spr');
if(spq&&spr){const p0=$('#sp0'),tabs=$$('[data-st]');let kind='',res=[];
  const run=async(push)=>{const v=spq.value.trim();if(push!==false){const u=new URL(location);if(v)u.searchParams.set('q',v);else u.searchParams.delete('q');history.replaceState(null,'',u)}
    document.title=(v?`“${v}” — `:'')+'Search | MaldivesScore';
    if(v.length<2){spr.innerHTML='';p0.hidden=false;tabs.forEach(t=>$('small',t).textContent='');recentChips();return}
    p0.hidden=true;await MS.load();res=MS.search(v);const cnt={};res.forEach(x=>{const g=MS.GROUP(x.k);cnt[g]=(cnt[g]||0)+1});
    tabs.forEach(t=>{const k=t.dataset.st;const n=k?cnt[k]||0:res.length;$('small',t).textContent=n;t.disabled=!!k&&!n;if(k===kind&&!n){kind='';tabs.forEach(x=>{x.classList.toggle('on',!x.dataset.st);x.setAttribute('aria-pressed',!x.dataset.st)})}});
    const list=kind?res.filter(x=>MS.GROUP(x.k)===kind):res;
    if(!list.length){const d=MS.suggest(v);spr.innerHTML=`<div class="panel"><h2>No results for “${MS.esc(v)}”</h2>${d?`<p>💡 Did you mean <a href="${d.u}"><b>${MS.esc(d.t)}</b></a>? <a class="chip" href="/search/?q=${encodeURIComponent(d.t)}">Search “${MS.esc(d.t)}”</a></p>`:''}<p class="muted">Try fewer words, an atoll (“Baa”), a month (“March”) or a feature (“kids club”, “overwater”, “undersea”). Or take the <a href="/#quiz" data-quiz>60-second quiz</a>.</p></div>`;p0.hidden=false;return}
    const G=[['Resort','🏝️ Resorts'],['Atoll','📍 Atolls'],['Ranking','🏆 Rankings'],['Month','🗓️ Months'],['Guide','📖 Guides & tools'],['Restaurant','🍽️ Restaurants & bars'],['Water','🤿 Dive sites & surf breaks'],['Head-to-head','⚖️ Head-to-heads'],['Answer','💬 Answers from our FAQs']];
    let i=0,h=`<p class="spc"><b>${list.length}</b> result${list.length===1?'':'s'} for “${MS.esc(v)}”${kind?' in '+G.find(g=>g[0]===kind)[1].slice(3):''}</p>`;
    for(const [g,t] of G){const L=list.filter(x=>MS.GROUP(x.k)===g);if(!L.length)continue;const cap=kind?200:(g==='Resort'?12:6);
      h+=`<section class="spg"><h2>${t} <small>${L.length}</small></h2><ul class="sugg sres">${L.slice(0,cap).map(x=>MS.li(x,i++,'sp',v,g==='Resort'&&L.length<=3||(i===1&&MS.isQA(x,v)))).join('')}</ul>${L.length>cap?`<button type="button" class="btn btn-ghost sm" data-more="${g}">Show all ${L.length} ${t.slice(3).toLowerCase()} →</button>`:''}</section>`}
    spr.innerHTML=h;$$('.sres a',spr).forEach(a=>a.removeAttribute('tabindex'));
    $$('[data-more]',spr).forEach(b=>b.onclick=()=>{kind=b.dataset.more;tabs.forEach(x=>{x.classList.toggle('on',x.dataset.st===kind);x.setAttribute('aria-pressed',x.dataset.st===kind)});run(false);scrollTo({top:spr.offsetTop-90,behavior:'smooth'})})};
  function recentChips(){const r=MS.recent(),c=$('#sprec');if(c)c.innerHTML=r.length?'<h2 style="margin-top:18px">Your recent searches</h2><div class="chips" style="margin:6px 0 0">'+r.map(x=>`<a class="chip" href="/search/?q=${encodeURIComponent(x)}">🕘 ${MS.esc(x)}</a>`).join('')+'</div>':''}
  tabs.forEach(t=>t.onclick=()=>{kind=t.dataset.st;tabs.forEach(x=>{x.classList.toggle('on',x===t);x.setAttribute('aria-pressed',x===t)});run(false)});
  let tm=0;spq.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(run,80)});
  $('#spf').addEventListener('submit',e=>{e.preventDefault();MS.remember(spq.value);run()});
  spr.addEventListener('mousedown',e=>{const a=e.target.closest('a[data-rec]');if(a)MS.remember(spq.value)});
  spq.value=new URLSearchParams(location.search).get('q')||'';if(!spq.value)spq.focus();run(false);document.addEventListener('ms-deep',()=>{if(spq.value.trim().length>1)run(false)});
}
// ===== Batch 17: 404 — guess what the visitor wanted from the broken URL =====
const nfs=$('#nfsug');
if(nfs){const seg=decodeURIComponent(location.pathname).split('/').filter(Boolean).pop()||'';const g=seg.replace(/\.html?$/,'').replace(/[-_+]+/g,' ').replace(/\bvs\b/,' vs ').trim();
  if(g.length>2)MS.load().then(()=>{let L=MS.search(g,5);if(!L.length){const d=MS.suggest(g);if(d)L=[d]}if(!L.length)return;nfs.hidden=false;nfs.innerHTML=`<p style="margin:0 0 8px">Were you looking for one of these?</p><ul class="sugg sres">${L.map((x,i)=>MS.li(x,i,'nf',g,false)).join('')}</ul>`;$$('a',nfs).forEach(a=>a.removeAttribute('tabindex'))})}
// ===== Batch 17: "pick a resort by typing" boxes (compare, vs pages, resort pages, shortlist) =====
$$('[data-rp]').forEach(w=>{const inp=$('input',w),box=$('ul',w),mode=w.dataset.rp,base=w.dataset.base||'';const nav=sNav(inp,box);
  const close=()=>{box.hidden=true;inp.setAttribute('aria-expanded','false')};
  const choose=async x=>{const s=x.r;MS.remember(x.t);close();
    if(mode==='cmp'){const sels=$$('.pick');const vals=sels.map(z=>z.value);if(vals.includes(s)){alertMini(x.t+' is already in the comparison');return}const k=vals.indexOf('')>=0?vals.indexOf(''):sels.length-1;const old=sels[k].options[sels[k].selectedIndex];sels[k].value=s;sels[k].dispatchEvent(new Event('change',{bubbles:true}));inp.value='';const lv=$('[data-rpl]',w);if(lv)lv.textContent=`Added ${x.t}${old&&old.value?' in place of '+old.text:''}.`}
    else if(mode==='vs'){const ab=[base,s].sort();const vs=MS.search(x.t+' vs',400).find(y=>y.k==='Head-to-head'&&y.u==='/vs/'+ab[0]+'-vs-'+ab[1]+'/');location.href=vs?vs.u:'/compare/?r='+base+','+s}
    else if(mode==='atoll'){const at=x.m.split(' Atoll')[0];location.href='/atolls/'+MS.norm(at).trim().replace(/\s+/g,'-')+'/#ranked'}
    else if(mode==='fav'){let f=[];try{f=JSON.parse(localStorage.getItem('ms_fav')||'[]')}catch(e){}if(!f.includes(s))f.push(s);try{localStorage.setItem('ms_fav',JSON.stringify(f))}catch(e){}location.reload()}};
  const show=async()=>{const v=inp.value.trim();if(v.length<2){close();return}await MS.load();const L=MS.search(v,60).filter(x=>x.r&&x.r!==base).slice(0,6);
    box.innerHTML=L.length?L.map((x,i)=>MS.li(x,i,w.id+'o',v,false)).join(''):`<li class="none">No resort matches “${MS.esc(v)}”.</li>`;box.hidden=false;inp.setAttribute('aria-expanded','true');nav.reset();
    $$('li[role=option] a',box).forEach((a,i)=>{a.addEventListener('click',e=>{e.preventDefault();choose(L[i])})})};
  inp.addEventListener('focus',MS.load,{once:true});inp.addEventListener('input',show);inp.addEventListener('blur',()=>setTimeout(close,180));
  inp.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='Enter'){const o=$('li[aria-selected=true] a',box)||$('li[role=option] a',box);if(o){e.preventDefault();e.stopImmediatePropagation();o.click()}}},true);
});
// ===== compare =====
const tray=$('#tray');let picks=[];
try{picks=JSON.parse(localStorage.getItem('ms_cmp')||'[]')}catch(e){}
function syncTray(){
  if(!tray)return;
  $$('.cmp input').forEach(i=>i.checked=picks.includes(i.value));
  tray.classList.toggle('show',picks.length>0);
  $('.names',tray).textContent=picks.length+'/4 selected';
  $('#cmpGo').href='/compare/?r='+picks.join(',');
  try{localStorage.setItem('ms_cmp',JSON.stringify(picks))}catch(e){}
}
$$('.cmp input').forEach(i=>i.onchange=()=>{if(i.checked){if(picks.length>=4){i.checked=false;alertMini('Compare up to 4 resorts');return}picks.push(i.value)}else picks=picks.filter(x=>x!==i.value);syncTray()});
$$('[data-addcmp]').forEach(b=>b.onclick=()=>{const k=b.dataset.addcmp;if(!picks.includes(k)){if(picks.length>=4)picks.shift();picks.push(k)}syncTray();alertMini('Added to compare — pick up to 4')});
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
// Batch 27 (ROADMAP 66/68): dates travel in shared links (?ci=YYYY-MM-DD&co=…&ad=2&ch=0) and are remembered on the new device
{const q=new URLSearchParams(location.search),U={ci:q.get('ci'),co:q.get('co'),ad:q.get('ad')||'2',ch:q.get('ch')||'0'};if(/^\d{4}-\d\d-\d\d$/.test(U.ci||'')&&/^\d{4}-\d\d-\d\d$/.test(U.co||'')&&ok(U)){T=U;try{localStorage.setItem(K,JSON.stringify(T))}catch(e){}}}
window.__trip=()=>T;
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
// Batch 17: with no search box on the page, "/" opens the site-wide search overlay
(()=>{const q=document.querySelector('#resorts .q')||[...document.querySelectorAll('input.q,#gq,#vq,#spq,input[type=search]')].find(x=>!x.closest('#srm,[data-rp]'));
document.addEventListener('keydown',e=>{if(e.key!=='/'||e.ctrlKey||e.metaKey||e.altKey)return;const t=e.target;if(t&&(t.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)))return;e.preventDefault();if(q){q.focus();q.select&&q.select()}else if(window.__openSearch)window.__openSearch()});
if(!q)return;if(!q.getAttribute('aria-keyshortcuts'))q.setAttribute('aria-keyshortcuts','/');
if(!q.title)q.title='Press / to search'})();
// ===== Batch 17: shareable section links on guides (search deep-links land on these headings) =====
document.querySelectorAll('.article h2[id]').forEach(h=>{const a=document.createElement('a');a.className='hanc';a.href='#'+h.id;a.textContent='#';a.setAttribute('aria-label','Copy link to “'+h.textContent+'”');a.onclick=e=>{const u=location.origin+location.pathname+'#'+h.id;try{navigator.clipboard.writeText(u);a.textContent='✓ link copied';setTimeout(()=>a.textContent='#',1600)}catch(x){}};h.appendChild(a)});
// ===== Batch 17: "find a resort in this table" on ranking tables (best-for and atoll pages) =====
document.querySelectorAll('table.rankt:not(.mtab):not(.atable)').forEach((t,ti)=>{const rows=[...t.tBodies[0].rows];if(rows.length<8)return;const host=t.parentElement.style.overflowX?t.parentElement:t;
  const w=document.createElement('div');w.className='tfind';w.innerHTML=`<input type="search" id="tf${ti}" placeholder="Find a resort in this table…" aria-label="Find a resort in this table"><span aria-live="polite">${rows.length} resorts</span>`;host.parentNode.insertBefore(w,host);
  const i=w.querySelector('input'),n=w.querySelector('span');i.addEventListener('input',()=>{const v=i.value.trim();let c=0;rows.forEach(r=>{const ok=!v||(window.MS?MS.qmatch(r._n||(r._n=MS.norm(r.cells[0].textContent)),v):r.cells[0].textContent.toLowerCase().includes(v.toLowerCase()));r.style.display=ok?'':'none';r.classList.toggle('tfhit',!!v&&ok);c+=ok});n.textContent=v?`${c} of ${rows.length} match`:`${rows.length} resorts`})});
// ===== Batch 27: dark mode toggle (ROADMAP 74) + offline / install support (ROADMAP 80) =====
(()=>{const r=document.documentElement;const lab=()=>{const d=r.dataset.theme==='dark';document.querySelectorAll('[data-theme-toggle]').forEach(b=>{b.setAttribute('aria-label',d?'Switch to light mode':'Switch to dark mode');b.setAttribute('aria-pressed',d);b.firstChild.textContent=d?'☀️':'🌙'});const m=document.querySelector('meta[name=theme-color]');if(m)m.content=d?'#081820':'#062a3d'};
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-theme-toggle]');if(!b)return;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('ms_theme',r.dataset.theme)}catch(x){}lab()});lab();
if('serviceWorker' in navigator&&location.protocol==='https:')addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}))})();
// Batch 29: official video embeds load only on click (privacy-enhanced youtube-nocookie)
document.addEventListener("click", function (e) {
  var b = e.target.closest && e.target.closest(".ytlite[data-yt]");
  if (!b) return;
  var f = document.createElement("iframe");
  f.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(b.getAttribute("data-yt")) + "?autoplay=1&rel=0";
  f.title = b.getAttribute("aria-label") || "Video";
  f.allow = "accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture";
  f.allowFullscreen = true; f.loading = "lazy"; f.className = "ytframe";
  b.replaceWith(f);
});
// Batch 29: moderated reader tips (form shown only when the tip store is switched on)
(function () {
  var box = document.querySelector(".tipbox[data-slug]");
  if (!box || !window.fetch) return;
  fetch("/api/tip").then(function (r) { return r.json(); }).then(function (j) {
    if (!j.enabled) return;
    box.hidden = false;
    var f = box.querySelector("form"), msg = box.querySelector(".tipmsg");
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = { slug: box.getAttribute("data-slug") };
      ["tip", "when", "name", "website"].forEach(function (k) { d[k] = f.elements[k].value; });
      msg.textContent = "Sending…";
      fetch("/api/tip", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(d) })
        .then(function (r) { return r.json(); }).then(function (j) {
          msg.textContent = j.ok ? "Thank you — we will read it before publishing." : (j.error || "Could not send.");
          if (j.ok) f.reset();
        }).catch(function () { msg.textContent = "Could not send — please try again."; });
    });
  }).catch(function () {});
})();

// Batch 31 (ROADMAP 72): opt-in price alerts (form shown only when /api/alert is switched on; double opt-in by email)
(function () {
  var box = document.querySelector(".alertbox[data-slug]");
  if (!box || !window.fetch) return;
  fetch("/api/alert").then(function (r) { return r.json(); }).then(function (j) {
    if (!j.enabled) return;
    box.hidden = false;
    var f = box.querySelector("form"), msg = box.querySelector(".tipmsg");
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var q = new URLSearchParams(location.search), d = { slug: box.getAttribute("data-slug"), name: box.getAttribute("data-name"), email: f.elements.email.value, max: f.elements.max.value, consent: f.elements.consent.checked, website: f.elements.website.value, ci: q.get("ci") || "", co: q.get("co") || "", lang: document.documentElement.lang };
      msg.textContent = "Sending…";
      fetch("/api/alert", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(d) })
        .then(function (r) { return r.json(); }).then(function (j) {
          msg.textContent = j.ok ? "Check your inbox and confirm — the alert starts only after you click the link." : (j.error || "Could not send.");
          if (j.ok) f.reset();
        }).catch(function () { msg.textContent = "Could not send — please try again."; });
    });
  }).catch(function () {});
})();
// 2-dec: resort dashboards — anonymous page-view and Booking-click counters (aggregate per resort per day, no personal data)
(function () {
  var m = location.pathname.match(/^\/resorts\/([a-z0-9-]+)\//), slug = m && m[1];
  function hit(s, k) { try { navigator.sendBeacon("/api/hit", JSON.stringify({ s: s, k: k })); } catch (e) {} }
  if (slug) hit(slug, "v");
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="kqzyfj.com"]');
    if (!a) return;
    var s = slug;
    if (!s) { var box = a.closest("li,article,tr,.panel,.card,.post") ; var l = box && box.querySelector('a[href^="/resorts/"]'); var mm = l && l.getAttribute("href").match(/^\/resorts\/([a-z0-9-]+)\//); s = mm && mm[1]; }
    if (s) hit(s, "c");
  }, true);
  var f = document.querySelector("form[data-pfind]");
  if (f) f.addEventListener("submit", function (e) { e.preventDefault(); if (f.s.value) location.href = "/partners/" + f.s.value + "/"; });
  var c = document.querySelector("[data-pstats]");
  if (c) fetch("/api/stats?s=" + encodeURIComponent(c.getAttribute("data-pstats"))).then(function (r) { return r.json(); }).then(function (d) {
    var days = d.days || [], mx = Math.max.apply(null, [1].concat(days.map(function (x) { return x.v; })));
    var tv = 0, tc = 0;
    c.innerHTML = days.map(function (x) { tv += x.v; tc += x.c; return '<i style="height:' + (x.v / mx * 100) + '%" title="' + x.d + ": " + x.v + " views, " + x.c + ' clicks"><em style="height:' + (x.v ? x.c / x.v * 100 : 0) + '%"></em></i>'; }).join("") || '<p class="muted">No data yet.</p>';
    document.querySelectorAll("[data-pst]").forEach(function (b) { b.textContent = (b.getAttribute("data-pst") === "v" ? tv : tc).toLocaleString(); });
  }).catch(function () { c.innerHTML = '<p class="muted">Live counters are not available right now.</p>'; });
  var p = document.querySelector("form[data-partner]");
  if (p) p.addEventListener("submit", function (e) {
    e.preventDefault();
    var o = {}, msg = p.querySelector(".pmsg"); new FormData(p).forEach(function (v, k) { if (k === "want") (o.want = o.want || []).push(v); else o[k] = v; });
    if (!o.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(o.email || "")) { msg.textContent = "Please add your name and a valid work email."; return; }
    msg.textContent = "Sending…";
    fetch("/api/partner", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(o) }).then(function (r) { return r.json(); })
      .then(function (d) { msg.textContent = d.ok ? "Thanks — we will reply by email." : (d.error || "Could not send. Please try again."); if (d.ok) p.reset(); })
      .catch(function () { msg.textContent = "Could not send. Please try again."; });
  });
})();
