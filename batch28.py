# ===== Batch 28 (1-dec-2026): resort finder map with combinable filters (ROADMAP 70 + 67), per-resort map on every
# location sub-page (25, in hotelpages.py), trip planner on /expert/ (59), Expert answer cards for every resort it
# links (58, assets/expert.js), internal-linking guard + fixes (87). exec'd inside build.py after batch27.py.
import hotelpages as _HP28

SEASON_OF_MONTH = ["peak", "peak", "peak", "peak", "shoulder", "shoulder", "low", "low", "low", "shoulder", "shoulder", "peak"]
TKEY = {"Seaplane": "seaplane", "Speedboat": "speedboat", "Domestic flight + boat": "flight", "Yacht": "yacht"}
_PX = json.load(open("prices.json"))
_FX = json.load(open("facts.json"))


def _pn(r):
    p = _PX.get(r["slug"]) or {}
    return {k: round(p[k] / 3) for k in ("peak", "shoulder", "low") if p.get(k)}


def finder_data():
    "one compact record per resort, shared by /map/ and the /expert/ trip planner (assets/finder.json)"
    out = []
    for r in RESORTS:
        c = _HP28.coords(r)
        fx = _FX.get(r["slug"]) or {}
        out.append(dict(
            s=r["slug"], n=r["name"], sc=r["score"], rk=r["rank"], at=r["atoll"], au=aslug(r["atoll"]),
            la=round(c[0], 4) if c else None, lo=round(c[1], 4) if c else None,
            t=TKEY.get(r["transfer"], "other"), tr=r["transfer"], m=r["mins"], ad=1 if r["adults"] else 0,
            k=1 if has_kids(r) else 0, rf=r["s"]["reef"], hr=1 if (fx.get("house_reef") or r["d"].get("house_reef")) else 0,
            ai=1 if "all-inclusive" in r["tags"] else 0, w=1 if has_water(r) else 0, ti=r["tier"],
            px=_pn(r), g=bkd(r)["score"] if bkd(r) else None, p=photo(r, 0) or (TVP.get(r["slug"]) or {}).get("photo") or "",
            a=aff(r, "finder"), sub={k: r["s"][k] for k in WEIGHTS},
            mf=[round(mfit(r, i)[0], 1) for i in range(12)], mw=[mfit(r, i)[1] for i in range(12)], why=r["best"]))
    return out


def _proj(la, lo, box, W, H):
    (la0, la1, lo0, lo1) = box
    return ((lo - lo0) / (lo1 - lo0) * W, (la1 - la) / (la1 - la0) * H)


MAP_PANELS = [("North &amp; central atolls", (3.55, 6.45, 72.75, 73.75)), ("Southern atolls", (0.35, 3.25, 72.75, 73.75))]


def finder_svg(fd):
    W, H = 220, 640
    out = []
    for pi, (label, box) in enumerate(MAP_PANELS):
        pts = [x for x in fd if x["la"] and box[0] <= x["la"] <= box[1]]
        cen = {}
        for x in pts: cen.setdefault(x["at"], []).append((x["la"], x["lo"]))
        g = ""
        for at, ll in sorted(cen.items()):
            la = sum(a for a, _ in ll) / len(ll); lo = sum(b for _, b in ll) / len(ll)
            px, py = _proj(la, lo, box, W, H)
            g += f'<circle class="fat" cx="{px:.1f}" cy="{py:.1f}" r="{14 + 4 * min(len(ll), 6)}"/>'
            tx = px - 36 if px > W * 0.55 else px + 22
            g += f'<text class="fal" x="{tx:.1f}" y="{py + 4:.1f}" text-anchor="{"end" if px > W * 0.55 else "start"}">{E(at)}</text>'
        if box[0] <= MLE_[0] <= box[1]:
            px, py = _proj(MLE_[0], MLE_[1], box, W, H)
            g += f'<g class="fap"><rect x="{px - 5:.1f}" y="{py - 5:.1f}" width="10" height="10" rx="2"/><text x="{px + 9:.1f}" y="{py + 4:.1f}">Malé airport</text></g>'
        for x in sorted(pts, key=lambda x: x["sc"]):
            px, py = _proj(x["la"], x["lo"], box, W, H)
            g += f'<a href="/resorts/{x["s"]}/" class="fdot" data-s="{x["s"]}"><circle cx="{px:.1f}" cy="{py:.1f}" r="6.5"/><title>{E(x["n"])} — {x["sc"]}/100, {E(x["at"])}</title></a>'
        out.append(f'<figure class="fmapp"><figcaption>{label}</figcaption><svg viewBox="0 0 {W} {H}" role="group" aria-label="Map of {label.replace("&amp;", "and")} with the resorts we score"><rect width="{W}" height="{H}" rx="18" class="fsea"/>{g}</svg></figure>')
    return '<div class="fmap">' + "".join(out) + '</div>'


MLE_ = _HP28.MLE


def finder_page():
    fd = finder_data()
    nopx = sum(1 for x in fd if not x["px"])
    cards = "".join(
        f'<article class="fcard" data-s="{x["s"]}"><a href="/resorts/{x["s"]}/" tabindex="-1" aria-hidden="true">'
        + (f'<img src="{x["p"]}" alt="{E(x["n"])} — photo via {"Booking.com" if photo(BY[x["s"]], 0) else "trivago"}" width="160" height="107" loading="lazy" decoding="async" referrerpolicy="no-referrer">' if x["p"] else f'<span class="fph">{art(x["s"])}</span>')
        + f'</a><div><a href="/resorts/{x["s"]}/"><b>#{x["rk"]} {E(x["n"])}</b></a><span>{x["sc"]}/100 · {E(x["at"])} · {E(x["tr"])} ~{x["m"]} min</span><small class="fpx">'
        + (f'From ~${x["px"].get("peak") or min(x["px"].values()):,}/night (Feb 2027 snapshot)' if x["px"] else "No price snapshot")
        + f'</small><span class="ftags">{"Adults only · " if x["ad"] else ""}{"Kids&#39; club · " if x["k"] else ""}{"Overwater · " if x["w"] else ""}{"All-inclusive option · " if x["ai"] else ""}Reef {x["rf"]}/10</span>'
        + f'<a class="btn btn-primary sm" href="{x["a"]}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></article>' for x in sorted(fd, key=lambda x: x["rk"]))
    mopts = "".join(f'<option value="{i}">{MONTHS[i][0]}</option>' for i in range(12))
    atopts = "".join(f'<option value="{aslug(a)}">{E(a)}</option>' for a in ATOLLS)
    faq = [("How does the resort finder work?", f"Every filter narrows the same list of {len(RESORTS)} resorts, and they combine: pick a budget, a transfer type, a maximum transfer time and any of the switches, and only resorts that pass every filter stay on the map and in the list. The link in your address bar keeps your filters, so you can share it."),
           ("Where do the prices come from?", f"From dated Booking.com snapshots captured on {_PX['_meta']['captured']}: the cheapest available stay for 2 adults over 3 nights, divided by three, for stays in February, May and August 2027. They are snapshots, not quotes — press Check prices for live prices. {nopx} resorts had no snapshot and are hidden when a budget is set."),
           ("What does “top house reef” mean?", "Resorts whose house reef scores 8/10 or more in our method: reef you can swim to from the beach or jetty, with coral and fish worth the effort. See the house-reef ranking for the detail."),
           ("Why is the map split in two?", "The Maldives runs about 800 km north to south, mostly open ocean between the atolls. Showing it at one scale would make every resort a dot in a long thin strip, so the southern atolls get their own panel at the same scale."),
           ("Is the map exact?", "Resort positions come from each resort's Booking.com or trivago listing coordinates. Atoll circles are drawn around the resorts we score, not the real reef outlines.")]
    ld = [crumbs_ld([("Home", "/"), ("Resort finder map", "/map/")]),
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "WebApplication", "name": "MaldivesScore resort finder", "url": f"{SITE}/map/", "applicationCategory": "TravelApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}]
    js = """<script>(()=>{const D=JSON.parse(document.getElementById('fdata').textContent),$=s=>document.querySelector(s),F=$('#ffilt'),L=$('#flist'),C=$('#fcount');
const by=Object.fromEntries(D.map(x=>[x.s,x])),cards=Object.fromEntries([...L.children].map(c=>[c.dataset.s,c])),dots=[...document.querySelectorAll('.fdot')];
const SEA=['peak','peak','peak','peak','shoulder','shoulder','low','low','low','shoulder','shoulder','peak'],SN={peak:'Feb',shoulder:'May',low:'Aug'};
function st(){const f=new FormData(F),o={};for(const[k,v]of f.entries()){if(v!=='')o[k]=o[k]?o[k]+','+v:v}return o}
function load(){const q=new URLSearchParams(location.search);for(const el of F.elements){if(!el.name||!q.has(el.name))continue;const v=q.get(el.name);if(el.type==='checkbox')el.checked=v.split(',').includes(el.value);else el.value=v}}
function run(push){const o=st(),m=o.m!==undefined?+o.m:null,sea=m===null?(o.sea||'peak'):SEA[m],ts=(o.t||'').split(',').filter(Boolean),mx=(+o.mx||999)>=240?999:+o.mx,bud=+o.b||0;
 $('#mxv').textContent=mx>=999?'any':mx+' min';
 let R=D.filter(x=>(!ts.length||ts.includes(x.t))&&x.m<=mx&&(!o.ad||x.ad)&&(!o.k||x.k)&&(!o.rf||x.rf>=8)&&(!o.ai||x.ai)&&(!o.w||x.w)&&(!o.g||(x.g&&x.g>=9))&&(!o.a||x.au===o.a)&&(!bud||(x.px[sea]&&x.px[sea]<=bud)));
 const so=o.so||(m!==null?'month':'score');
 R.sort((a,b)=>so==='price'?((a.px[sea]||1e9)-(b.px[sea]||1e9)):so==='transfer'?(a.m-b.m):so==='month'&&m!==null?(b.mf[m]-a.mf[m]):(b.sc-a.sc));
 const keep=new Set(R.map(x=>x.s));
 for(const c of Object.values(cards)){c.hidden=!keep.has(c.dataset.s)}
 R.forEach(x=>{const c=cards[x.s];L.appendChild(c);const p=c.querySelector('.fpx');p.textContent=x.px[sea]?`From ~$${x.px[sea].toLocaleString('en-US')}/night (${m!==null?'nearest snapshot: ':''}${SN[sea]} 2027)`:'No price snapshot';
  const w=c.querySelector('.fmw');if(m!==null){(w||c.querySelector('.ftags').insertAdjacentElement('afterend',Object.assign(document.createElement('small'),{className:'fmw'}))).textContent='In this month: '+x.mw[m]}else if(w)w.remove()});
 dots.forEach(d=>d.classList.toggle('off',!keep.has(d.dataset.s)));
 C.textContent=R.length+' of '+D.length+' resorts match';$('#fnone').hidden=!!R.length;
 const qs=new URLSearchParams(o).toString();history.replaceState(null,'',qs?'?'+qs:location.pathname);
 const sl=R.slice(0,4).map(x=>x.s).join(',');const cl=$('#fcmp');cl.hidden=R.length<2;cl.href='/compare/?r='+sl}
load();F.addEventListener('input',()=>run());F.addEventListener('reset',()=>setTimeout(()=>{history.replaceState(null,'',location.pathname);run()},0));
dots.forEach(d=>{d.addEventListener('mouseenter',()=>{const c=cards[d.dataset.s];c&&c.classList.add('hl')});d.addEventListener('mouseleave',()=>{const c=cards[d.dataset.s];c&&c.classList.remove('hl')})});
Object.values(cards).forEach(c=>{c.addEventListener('mouseenter',()=>{const d=dots.find(x=>x.dataset.s===c.dataset.s);d&&d.classList.add('hl')});c.addEventListener('mouseleave',()=>dots.forEach(x=>x.classList.remove('hl')))});
run()})()</script>"""
    slim = [{k: x[k] for k in ("s", "n", "sc", "at", "au", "t", "m", "ad", "k", "rf", "ai", "w", "px", "g", "mf", "mw")} for x in fd]
    body = f'''<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(32px,5vw,54px);margin:0">Maldives resort finder: map + filters that combine</h1><p style="opacity:.88;max-width:720px">All {len(RESORTS)} resorts we score on one map. Set a nightly budget, transfer type, maximum transfer time, adults-only, kids&#39; club, top house reef, all-inclusive, overwater villas or a great guest score — every filter narrows the same list, and the link keeps your choices.</p></div></section>
<section style="padding-top:28px"><div class="wrap"><form class="ffilt panel" id="ffilt" onsubmit="return false" aria-label="Filter resorts">
<div class="frow"><label>Budget per night<select name="b"><option value="">Any</option><option value="500">Under $500</option><option value="800">Under $800</option><option value="1200">Under $1,200</option><option value="2000">Under $2,000</option><option value="3500">Under $3,500</option></select></label>
<label>Price season<select name="sea"><option value="peak">Peak (Feb snapshot)</option><option value="shoulder">Shoulder (May)</option><option value="low">Low (Aug)</option></select></label>
<label>Travel month<select name="m"><option value="">Any month</option>{mopts}</select></label>
<label>Atoll<select name="a"><option value="">All atolls</option>{atopts}</select></label>
<label>Sort by<select name="so"><option value="">Best match</option><option value="score">Our score</option><option value="price">Price</option><option value="transfer">Shortest transfer</option><option value="month">Best in that month</option></select></label></div>
<fieldset class="frow"><legend>Transfer</legend><label class="fck"><input type="checkbox" name="t" value="speedboat"> 🚤 Speedboat</label><label class="fck"><input type="checkbox" name="t" value="seaplane"> 🛩️ Seaplane</label><label class="fck"><input type="checkbox" name="t" value="flight"> ✈️ Domestic flight + boat</label><label class="fck"><input type="checkbox" name="t" value="yacht"> ⛵ Yacht</label>
<label class="frange">Max transfer time: <b id="mxv">any</b><input type="range" name="mx" min="15" max="240" step="5" value="240" aria-label="Maximum transfer time in minutes"></label></fieldset>
<fieldset class="frow"><legend>Must have</legend><label class="fck"><input type="checkbox" name="ad" value="1"> 💑 Adults only</label><label class="fck"><input type="checkbox" name="k" value="1"> 🧒 Kids&#39; club</label><label class="fck"><input type="checkbox" name="rf" value="1"> 🐠 Top house reef (8+/10)</label><label class="fck"><input type="checkbox" name="ai" value="1"> 🍹 All-inclusive option</label><label class="fck"><input type="checkbox" name="w" value="1"> 🏝️ Overwater villas</label><label class="fck"><input type="checkbox" name="g" value="1"> ⭐ Guest score 9+</label></fieldset>
<p class="fbar"><b id="fcount" aria-live="polite">{len(RESORTS)} of {len(RESORTS)} resorts match</b> <button type="reset" class="btn btn-ghost sm">Reset</button> <a class="btn btn-lagoon sm" id="fcmp" href="/compare/">⚖️ Compare the top 4</a></p></form>
<div class="fgrid">{finder_svg(fd)}<div><div class="flist" id="flist">{cards}</div><p id="fnone" class="panel" hidden>No resort passes every filter. Loosen one — the transfer time or the budget usually — or <a href="/expert/">ask the Maldives Expert</a>.</p></div></div>
<div class="panel"><h2>Shortcuts</h2><ul class="ticks"><li><a href="/map/?t=speedboat&amp;k=1">Families who want to skip the seaplane: speedboat + kids&#39; club</a></li><li><a href="/map/?ad=1&amp;w=1">Honeymoon: adults only with overwater villas</a></li><li><a href="/map/?rf=1&amp;mx=60">Great house reef, transfer under an hour</a></li><li><a href="/map/?ai=1&amp;b=1200">All-inclusive option under $1,200 a night (peak)</a></li><li><a href="/map/?b=800&amp;sea=low">Under $800 a night in the low season</a></li><li><a href="/map/?m=6&amp;so=month">Best picks for July</a></li></ul>
<p>Prefer a list? See the <a href="/best/">{len(BESTS)} best-for rankings</a>, the <a href="/atolls/">atoll guide</a>, or let the <a href="/expert/#plan">trip planner</a> build a shortlist from your dates and budget.</p></div>
<div class="panel faq" id="faq"><h2>Questions about the finder</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)}</div></div></section>
<script type="application/json" id="fdata">{json.dumps(slim, separators=(",", ":"))}</script>{js}'''
    return head(f"Maldives Resort Map & Finder: Filter {len(RESORTS)} Resorts ({YEAR})", f"Map of all {len(RESORTS)} Maldives resorts we score, with filters that combine: budget per night, seaplane or speedboat, transfer time, adults-only, kids' club, house reef, all-inclusive.", "/map/", "".join(ldtag(x) for x in ld)) + body + foot()


# ---------- trip planner on /expert/ (ROADMAP 59) ----------
PLANNER = '''<div class="panel" id="plan"><h2>🧭 Trip planner: your dates, budget and who&#39;s going → a ranked shortlist</h2>
<p class="muted" style="margin-top:-6px">Runs on our scores, the month-by-month planner and dated Booking.com price snapshots. No sign-up, nothing sent anywhere.</p>
<form class="ffilt" id="tplan" onsubmit="return false"><div class="frow">
<label>Month<select name="m">__M__</select></label><label>Nights<input name="n" type="number" min="2" max="30" value="7"></label>
<label>Who&#39;s going<select name="w"><option value="couple">Couple / honeymoon</option><option value="family">Family with kids</option><option value="solo">Solo</option><option value="friends">Friends</option></select></label>
<label>Budget per night (room)<select name="b"><option value="0">No limit</option><option value="500">Up to $500</option><option value="800">Up to $800</option><option value="1200">Up to $1,200</option><option value="2000">Up to $2,000</option><option value="3500">Up to $3,500</option></select></label>
<label>What matters most<select name="p"><option value="">Overall quality</option><option value="reef">Snorkelling &amp; diving</option><option value="villas">Villas</option><option value="dining">Food</option><option value="fitness">Gym &amp; wellness</option><option value="value">Value</option><option value="service">Service</option></select></label>
<label class="fck"><input type="checkbox" name="ns" value="1"> No seaplane</label></div>
<p><button class="btn btn-primary" type="submit" id="tgo">Build my shortlist</button></p></form><div id="tout" aria-live="polite"></div></div>
<script>(()=>{const F=document.getElementById('tplan'),O=document.getElementById('tout');let D=null;const SEA=['peak','peak','peak','peak','shoulder','shoulder','low','low','low','shoulder','shoulder','peak'],SN={peak:'February',shoulder:'May',low:'August'},MN=__MN__,MU=__MU__,MS=__MS__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
F.m.value=String(new Date().getMonth());
async function go(){if(!D)D=await(await fetch('/assets/finder.json')).json();const f=Object.fromEntries(new FormData(F)),m=+f.m,sea=SEA[m],b=+f.b,n=Math.max(2,+f.n||7);
 let R=D.filter(x=>(f.w!=='family'||!x.ad)&&(!f.ns||x.t!=='seaplane')&&(!b||(x.px[sea]&&x.px[sea]<=b)));
 R.forEach(x=>{x._s=x.mf[m]+(f.p?(x.sub[f.p]-7)*3:0)+(f.w==='family'?(x.k?4:-6)+(x.sub.family-7)*2:0)+(f.w==='couple'&&x.ad?3:0)+(f.w==='solo'?(x.sub.value-7):0)+(f.w==='friends'&&x.k?0:0)});
 R.sort((a,b)=>b._s-a._s);const top=R.slice(0,5);
 const mm=`<p><b>${MN[m]}:</b> ${esc(MS[m])} <a href="${MU[m]}">The Maldives in ${MN[m]} →</a></p>`;
 if(!top.length){O.innerHTML=mm+'<p>No resort fits that budget in this season. Raise the budget or try a lower-season month.</p>';return}
 O.innerHTML=mm+'<ol class="tlist">'+top.map((x,i)=>`<li class="fcard">${x.p?`<img src="${esc(x.p)}" alt="${esc(x.n)}" width="160" height="107" loading="lazy" referrerpolicy="no-referrer">`:''}<div><a href="/resorts/${x.s}/"><b>${i+1}. ${esc(x.n)}</b></a><span>${x.sc}/100 · ${esc(x.at)} · ${esc(x.tr)} ~${x.m} min${x.g?' · guests '+x.g:''}</span><small class="fmw">Why in ${MN[m]}: ${esc(x.mw[m])}</small><small class="fpx">${x.px[sea]?`~$${x.px[sea].toLocaleString('en-US')}/night × ${n} nights ≈ $${(x.px[sea]*n).toLocaleString('en-US')} (${SN[sea]} 2027 snapshot, room only, before transfers and taxes)`:'No price snapshot'}</small><a class="btn btn-primary sm" href="${esc(x.a)}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></li>`).join('')+'</ol>'
  +`<p class="btnrow"><a class="btn btn-lagoon sm" href="/compare/?r=${top.slice(0,4).map(x=>x.s).join(',')}">⚖️ Compare these side by side</a> <a class="btn btn-ghost sm" href="/map/?m=${m}&so=month${b?'&b='+b:''}${f.w==='family'?'&k=1':''}${f.ns?'&t=speedboat&t=flight&t=yacht':''}">🗺️ See them on the map</a> <button type="button" class="btn btn-ghost sm" id="task">🏝️ Ask the Expert about this shortlist</button></p><p class="muted">Add the 10% service charge, 17% T-GST, the US$12 green tax per guest per night and transfers — see <a href="/blog/maldives-trip-cost/">what a Maldives trip really costs</a>.</p>`;
 document.getElementById('task').onclick=()=>{const ta=document.getElementById('xq');ta.value=`${f.w==='family'?'Family':f.w==='couple'?'Couple':f.w==='solo'?'Solo trip':'Friends'} in ${MN[m]}, ${n} nights${b?', budget up to $'+b+' a night':''}: which is best between ${top.slice(0,3).map(x=>x.n).join(', ')}?`;document.getElementById('xform').requestSubmit();ta.scrollIntoView({behavior:'smooth',block:'center'})};
 try{gtag('event','trip_planner',{month:m,who:f.w})}catch(e){}}
F.addEventListener('submit',go)})()</script>'''


def planner_html():
    return (PLANNER.replace("__M__", "".join(f'<option value="{i}">{MONTHS[i][0]}</option>' for i in range(12)))
            .replace("__MN__", json.dumps([m[0] for m in MONTHS])).replace("__MU__", json.dumps([murl(i) for i in range(12)]))
            .replace("__MS__", json.dumps([f"{m[1]} season, {m[2].lower()} demand. {m[3]}" for m in MONTHS])))


# ---------- internal linking (ROADMAP 87) ----------
_GUIDE_KEYS = [("honeymoon", "honeymoon"), ("couple", "honeymoon"), ("famil", "families"), ("kid", "families"), ("baby", "families"), ("dive", "diving"), ("diving", "diving"),
               ("manta", "diving"), ("snorkel", "snorkelling"), ("reef", "snorkelling"), ("budget", "value"), ("cost", "value"), ("cheap", "value"), ("overwater", "overwater"),
               ("villa", "overwater"), ("all-inclusive", "all-inclusive"), ("meal", "all-inclusive"), ("surf", "surf"), ("seaplane", "no-seaplane"), ("airport", "no-seaplane"),
               ("wellness", "gym-wellness"), ("yoga", "gym-wellness"), ("food", "food"), ("dining", "food")]
LINKFIX = {"guides": 0, "resorts": 0}


def _guide_more(path, content):
    have = set(re.findall(r'href="/resorts/([a-z0-9-]+)/"', content)) & set(BY)
    if len(have) >= 10: return content
    sl = path.strip("/").split("/")[-1]
    key = next((b for k, b in _GUIDE_KEYS if k in sl and b in BESTS_BY), None)
    pool = best_list(BESTS_BY[key]) if key else RESORTS
    add = [r for r in pool if r["slug"] not in have][:10 - len(have)]
    if not add: return content
    LINKFIX["guides"] += 1
    t = BESTS_BY[key]["title"].lower() if key else "this trip"
    panel = (f'<section><div class="wrap"><div class="panel"><h2>Resorts to read next for {E(t)}</h2><p class="muted" style="margin-top:-6px">'
             + (f'From our <a href="/best/{key}/">{E(BESTS_BY[key]["title"])} ranking</a>' if key else 'From our overall ranking') + ' — each with verified villa, dining and reef facts.</p>'
             + f'<div class="minis">{"".join(mini(r, "guide-next") for r in add)}</div><p><a href="/map/">Filter all {len(RESORTS)} on the map →</a></p></div></div></section>')
    return content.replace('<section class="nbp"', panel + '<section class="nbp"', 1)


def _resort_more(r, content):
    "every resort overview must link its atoll, a month page, each best-for list it is ranked in, and 5 rivals"
    miss = []
    if f'href="/atolls/{aslug(r["atoll"])}/"' not in content: miss.append(f'<a href="/atolls/{aslug(r["atoll"])}/">{E(r["atoll"])} Atoll</a>')
    ms = [i for i in rmonths(r)]
    if not any(f'href="{murl(i)}"' in content for i in range(12)): miss += [f'<a href="{murl(i)}">{MONTHS[i][0]}</a>' for i in ms[:3]]
    for b in BESTS:
        lst = best_list(b)
        if r in lst[:10] and f'href="/best/{b["slug"]}/"' not in content: miss.append(f'<a href="/best/{b["slug"]}/">{E(b["title"])} (#{lst.index(r) + 1})</a>')
    riv = set(re.findall(r'href="/resorts/([a-z0-9-]+)/"', content)) - {r["slug"]}
    if len(riv) < 5:
        miss += [f'<a href="/resorts/{x["slug"]}/">{E(x["name"])}</a>' for x in nearest3(r) + [y for y in RESORTS if y is not r][:5] if x["slug"] not in riv][:5 - len(riv)]
    miss.append(f'<a href="/map/?a={aslug(r["atoll"])}">{E(r["atoll"])} on the resort map</a>')
    if len(miss) > 1: LINKFIX["resorts"] += 1
    return content.replace('<section class="nbp"', f'<section><div class="wrap"><p class="relinks"><b>Also on MaldivesScore:</b> {" · ".join(miss)}</p></div></section><section class="nbp"', 1)


# ---------- every page type: entry points to the finder ----------
def _b28_post(path, content):
    seg = [s for s in path.strip("/").split("/") if s]
    if path == "/":
        content = content.replace('<a class="btn btn-ghost" href="/atolls/">', '<a class="btn btn-ghost" href="/map/">🗺️ Resort finder map</a> <a class="btn btn-ghost" href="/atolls/">', 1)
    if len(seg) == 2 and seg[0] == "resorts" and seg[1] in BY:
        content = _resort_more(BY[seg[1]], content)
    elif len(seg) == 2 and seg[0] == "blog":
        content = _guide_more(path, content)
    elif len(seg) == 2 and seg[0] == "best" and seg[1] in BESTS_BY:
        q = {"families": "k=1", "honeymoon": "ad=1", "snorkelling": "rf=1", "diving": "rf=1", "overwater": "w=1", "all-inclusive": "ai=1", "no-seaplane": "t=speedboat&amp;t=flight&amp;t=yacht", "value": "so=price"}.get(seg[1], "")
        content = content.replace('<section class="nbp"', f'<section><div class="wrap"><p class="relinks">🗺️ <a href="/map/{("?" + q) if q else ""}">See this list on the resort map and combine it with a budget, transfer time or month →</a></p></div></section><section class="nbp"', 1)
    elif len(seg) == 2 and seg[0] == "atolls":
        content = content.replace('<section class="nbp"', f'<section><div class="wrap"><p class="relinks">🗺️ <a href="/map/?a={seg[1]}">Filter this atoll&#39;s resorts by budget, transfer and must-haves on the resort map →</a></p></div></section><section class="nbp"', 1)
    elif len(seg) == 2 and seg[0] == "when-to-go" and seg[1] in MSLUG:
        i = MSLUG.index(seg[1])
        content = content.replace('<section class="nbp"', f'<section><div class="wrap"><p class="relinks">🗺️ <a href="/map/?m={i}&amp;so=month">Every resort ranked for {MONTHS[i][0]} on the map, with the nearest-season price →</a> · 🧭 <a href="/expert/#plan">Build a {MONTHS[i][0]} shortlist in the trip planner</a></p></div></section><section class="nbp"', 1)
    elif len(seg) == 2 and seg[0] == "vs":
        content = content.replace('<section class="nbp"', '<section><div class="wrap"><p class="relinks">🗺️ <a href="/map/">Not sold on either? Filter every resort on the map →</a></p></div></section><section class="nbp"', 1)
    elif path.startswith("/expert/"):
        content = content.replace('<div class="panel"><h2>What the Expert knows</h2>', planner_html() + '<div class="panel"><h2>What the Expert knows</h2>', 1)
    elif path == "/atolls/":
        content = content.replace('<section class="nbp"', '<section><div class="wrap"><p class="relinks">🗺️ Want to filter as well? <a href="/map/">Open the resort finder map</a> — budget, transfer, kids&#39; club, house reef and more.</p></div></section><section class="nbp"', 1)
    return content


def write(path, content):
    if path.endswith("/") or path.endswith(".html"):
        content = post(path, content)
        if "<html" in content[:300]: content = _b28_post(path if path.endswith("/") else path.replace("index.html", ""), content)
    _write0(path, content)
