# ===== Batch 13: conversion — trip dates, availability boxes, true-cost calculator, price guide, value module, shortlist =====
# This file is exec'd inside build.py (it uses build.py helpers: aff, img, art, E, TIER, RESORTS, MONTHS, mrate, ...).
# Tax facts (checked 30 Nov 2026, KPMG / MIRA): T-GST 17% since 1 Jul 2025, green tax US$12 per guest per night at resorts
# since 1 Jan 2025 (under-twos exempt), most resorts add a 10% service charge.
TAX_SRC = PSRC["tax"]
DISC = '<p class="cdisc">Free to check on Booking.com · you pay the same price · we may earn a commission, which never changes our scores. <a href="/methodology/#money">How we make money</a></p>'

def aff_url(u, where): return CJ.format(where, _q(u, safe=""))
def aff_search(where, q="Maldives"): return aff_url("https://www.booking.com/searchresults.html?ss=" + _q(q), where)

def month_dates(i):
    "next 7-night stay in month i, from the first Saturday on/after the 8th"
    t = datetime.date.today()
    y = t.year if (i + 1 > t.month or (i + 1 == t.month and t.day <= 1)) else t.year + 1
    d = datetime.date(y, i + 1, 8); d += datetime.timedelta((5 - d.weekday()) % 7)
    return d, d + datetime.timedelta(7)
def fmt_range(ci, co): return f"{ci.strftime('%a %-d')} – {co.strftime('%a %-d %b %Y')}"
def dated(html_, ci, co, adults=2):
    "add check-in/out to every CJ link in a chunk of HTML (Booking.com reads checkin/checkout/group_adults/no_rooms)"
    q = _q(f"checkin={ci.isoformat()}&checkout={co.isoformat()}&group_adults={adults}&no_rooms=1&group_children=0", safe="")
    def f(m):
        u = m.group(1)
        return f'href="{u}{"%26" if "%3F" in u else "%3F"}{q}" data-md="1"'
    return re.sub(r'href="(https://www\.kqzyfj\.com/[^"]+)"', f, html_)

def _opts(a, b, d): return "".join(f'<option{" selected" if k == d else ""}>{k}</option>' for k in range(a, b + 1))
def avail(rs=None, where="avail", title="Check availability", cls="", search=None, note=""):
    "date + guest picker; every CJ link on the page picks up the dates (assets/app.js, ms_trip)"
    rs = [rs] if isinstance(rs, dict) else (rs or [])
    if rs:
        btns = "".join(f'<a class="btn {"btn-primary" if k == 0 else "btn-ghost"} avgo" href="{aff(r, where)}" rel="nofollow sponsored noopener" target="_blank" data-n="{E(r["name"])}">{"See prices & availability" if len(rs) == 1 else "Prices at " + E(r["name"])}</a>' for k, r in enumerate(rs))
    else:
        btns = f'<a class="btn btn-primary avgo" href="{aff_search(where, search or "Maldives")}" rel="nofollow sponsored noopener" target="_blank">Search {E(search or "Maldives")} resorts</a>'
    return f'''<div class="avail {cls}" data-avail><div class="avh"><b>📅 {E(title)}</b><span class="avn" aria-live="polite">Add your dates to see live prices</span></div>{note}<div class="avf"><label>Check-in<input type="date" name="ci"></label><label>Check-out<input type="date" name="co"></label><label>Adults<select name="ad">{_opts(1, 6, 2)}</select></label><label>Children<select name="ch">{_opts(0, 4, 0)}</select></label></div><div class="avb">{btns}</div><button type="button" class="avx" hidden>Clear dates</button>{DISC}</div>'''

def tcalc(r=None, where="calc"):
    nm = E(r["name"]) if r else "your resort"
    cta = (f'<p class="btnrow" style="margin:14px 0 0"><a class="btn btn-primary" href="{aff(r, where)}" rel="nofollow sponsored noopener" target="_blank">Get the live price for {nm}</a></p>') if r else ""
    rows = "".join(f'<tr{" class=tot" if k == "tot" else ""}><th scope="row">{l}</th><td data-o="{k}">—</td></tr>' for k, l in [("room", "Room price"), ("sc", "Service charge (10%)"), ("gst", "T-GST (17%)"), ("green", "Green tax (US$12 × guests × nights)"), ("tot", "Estimated total"), ("pn", "Per night, all in")])
    return f'''<div class="panel tcalc" id="cost" data-tcalc><h2>💵 What will you really pay?</h2><p class="muted" style="margin-top:-4px">Maldives resort prices are often shown before tax. Type the nightly price you see for {nm} and we add what the Maldives charges on top — so you compare totals, not teaser rates.</p>
<div class="tcf"><label>Nightly price (US$)<input type="number" name="rate" min="0" step="10" inputmode="decimal" placeholder="e.g. 900"></label><label>Nights<input type="number" name="n" min="1" max="60" value="7"></label><label>Guests aged 2+<input type="number" name="g" min="1" max="12" value="2"></label><label class="tck"><input type="checkbox" name="inc"> My price already includes taxes &amp; fees</label></div>
<table class="tct"><caption class="sr">Estimated total with Maldives taxes</caption><tbody>{rows}</tbody></table><p class="tcnote" aria-live="polite"></p>
<p class="srcs">Rates used: 10% service charge (added by most resorts), 17% T-GST since 1 July 2025 (usually charged on the price plus service charge) and a green tax of US$12 per guest per night at resorts since 1 January 2025 — infants under two are exempt. <a href="{TAX_SRC}" rel="nofollow noopener" target="_blank">Source: KPMG</a>. Transfers and meals are extra unless your rate includes them. This is an estimate: the booking page shows the final price.</p>{cta}</div>'''

VALUE_MONTHS = sorted(range(12), key=lambda i: (-mrate(i)["Value"], -moverall(i)))[:4]
def band_count(t): return sum(1 for x in RESORTS if x["tier"] == t)
def value_rank(r):
    band = sorted([x for x in RESORTS if x["tier"] == r["tier"]], key=lambda x: (-x["s"]["value"], -x["score"]))
    return band.index(r) + 1, len(band)
def cheaper_alt(r):
    c = [x for x in RESORTS if x["tier"] < r["tier"] and x["score"] >= r["score"] - 6 and set(x["tags"]) & set(r["tags"])]
    c = c or [x for x in RESORTS if x["tier"] < r["tier"] and x["score"] >= r["score"] - 6]
    return max(c, key=lambda x: (x["score"] + x["s"]["value"], x["s"]["value"])) if c else None
def price_panel(r):
    vr, vn = value_rank(r)
    vm = sorted(VALUE_MONTHS, key=lambda i: mrank(i)[r["slug"]])[:2]
    alt = cheaper_alt(r)
    band = "".join(f'<span class="pband{" on" if t == r["tier"] else ""}"><b>{TIER[t]}</b>{TIER_TXT[t]} · {band_count(t)}</span>' for t in (3, 4, 5))
    alt_html = (f'<div class="palt">{img(alt, 0, "ph") or art(alt["slug"])}<div><small>Similar feel for less</small><a href="/resorts/{alt["slug"]}/"><b>{E(alt["name"])}</b></a><span class="muted">{alt["score"]}/100 · {TIER[alt["tier"]]} · value {alt["s"]["value"]}/10</span><a class="btn btn-ghost sm" href="{aff(alt, "price-alt")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>') if alt else '<p class="muted">It already sits in our lowest price band — few resorts we score cost less.</p>'
    return f'''<div class="panel ppanel" id="price"><h2>💰 Price guide</h2><p class="muted" style="margin-top:-4px">We never quote prices — they change daily. Here is where {E(r["name"])} sits, and how to pay less.</p>
<div class="pbands" aria-label="Price band">{band}</div>
<ul class="ticks"><li><b>Price band:</b> {TIER[r["tier"]]} {TIER_TXT[r["tier"]].lower()} — {band_count(r["tier"])} of the {len(RESORTS)} resorts we score share it.</li><li><b>Value for money:</b> {r["s"]["value"]}/10 — #{vr} of {vn} in its band.</li><li><b>Cheapest months to check:</b> {", ".join(f'<a href="{murl(i)}">{MONTHS[i][0]}</a> ({MONTHS[i][2].lower()} prices, #{mrank(i)[r["slug"]]} for that month)' for i in vm)}.</li><li><b>Compare totals:</b> add 10% service charge, 17% T-GST and US$12 green tax per guest per night — <a href="#cost">use the calculator</a>.</li></ul>{alt_html}</div>'''

def band_strip(lst, where, label):
    "price-band mix of a list + the strongest pick in the cheapest band present"
    cnt = {t: sum(1 for x in lst if x["tier"] == t) for t in (5, 4, 3)}
    lo = min(x["tier"] for x in lst)
    pick = max([x for x in lst if x["tier"] == lo], key=lambda x: (x["score"], x["s"]["value"]))
    mix = " · ".join(f'<b>{cnt[t]}×</b> {TIER[t]}' for t in (5, 4, 3) if cnt[t])
    return f'''<div class="bstrip"><div><span class="kicker">💰 Price check</span><p>Price bands {E(label)}: {mix}. Strongest pick in the {TIER_TXT[lo].lower()} band: <a href="/resorts/{pick["slug"]}/"><b>{E(pick["name"])}</b></a> ({pick["score"]}/100, value {pick["s"]["value"]}/10).</p></div><a class="btn btn-primary sm" href="{aff(pick, where)}" rel="nofollow sponsored noopener" target="_blank">Check its prices</a></div>'''

def cost_faq(r):
    vm = sorted(VALUE_MONTHS, key=lambda i: mrank(i)[r["slug"]])[:2]
    import prices as _PR
    _p = _PR.get(r["slug"])
    _snap = (f"On {_PR.CAPTURED} Booking.com showed from " + ", ".join(f"{_PR.usd(_p[k])} a night for a {_PR.stay(k)} stay" for k, _ in _PR.SEASONS if k in _p) + " (2 adults, 3 nights; a snapshot, not a quote). ") if _p else "Prices change daily, so we don't quote them. "
    return (f"How much does {r['name']} cost?", _snap + f"{r['name']} is in our {TIER[r['tier']]} {TIER_TXT[r['tier']].lower()} band ({band_count(r['tier'])} of {len(RESORTS)} resorts we score) and gets {r['s']['value']}/10 for value. If a price is shown before tax, add a 10% service charge, 17% T-GST and a green tax of US$12 per guest per night. The cheapest months to check are usually {MONTHS[vm[0]][0]} and {MONTHS[vm[1]][0]}.")
def list_cost_faq(lst, what):
    cnt = {t: sum(1 for x in lst if x["tier"] == t) for t in (5, 4, 3)}
    mix = ", ".join(f"{cnt[t]} {TIER_TXT[t].lower()}" for t in (5, 4, 3) if cnt[t])
    lo = min(lst, key=lambda x: (x["tier"], -x["score"]))
    return (f"How much do {what} cost?", f"We don't quote prices because they change daily. By price band, the resorts here are: {mix}. The strongest pick in the lowest band is {lo['name']} ({lo['score']}/100). Prices shown before tax rise by roughly a third once the 10% service charge, 17% T-GST and US$12-per-guest-per-night green tax are added; {MONTHS[VALUE_MONTHS[0]][0]} and {MONTHS[VALUE_MONTHS[1]][0]} are usually the cheapest months.")

def value_module():
    picks = [max([x for x in RESORTS if x["tier"] == t], key=lambda x: (x["s"]["value"] * 10 + x["score"])) for t in (5, 4, 3)]
    cards = "".join(f'''<div class="vcard"><a class="vci" href="/resorts/{r["slug"]}/" tabindex="-1" aria-hidden="true">{img(r, 0, "ph") or art(r["slug"])}</a><div class="vcb"><span class="kicker">Best value · {TIER_TXT[r["tier"]]} {TIER[r["tier"]]}</span><a href="/resorts/{r["slug"]}/"><b class="serif">{E(r["name"])}</b></a><span class="muted">{r["score"]}/100 · value {r["s"]["value"]}/10 · {E(r["atoll"])}</span><p>{E(r["highlight"])}.</p><a class="btn btn-primary sm" href="{aff(r, "home-value")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>''' for r in picks)
    mchips = " ".join(f'<a class="mchip" href="{murl(i)}">{MONTHS[i][0]} · {MONTHS[i][2].lower()}</a>' for i in sorted(VALUE_MONTHS))
    return f'''<section style="background:#fff"><div class="wrap fade"><p class="kicker">Value radar</p><h2 class="h2">Best value right now — no fake “deals”</h2><p class="sub">We don't run flash sales or invent discounts. These are the resorts that give the most for the money in each price band on our scores — live prices are on Booking.com.</p><div class="vgrid">{cards}</div>
<div class="vfoot"><div><b>💸 Cheapest months to go:</b> {mchips}</div><div><b>🧾 Compare totals, not teaser rates:</b> taxes add roughly a third — <a href="/blog/maldives-on-a-budget/#cost">try the true-cost calculator</a>.</div></div>{avail(None, "home-dates", "Know your dates? Search every Maldives resort", "avwide")}</div></section>'''

def _sl_price(r):
    import prices as _P
    p = _P.get(r["slug"])
    return (f"From {', '.join(_P.usd(p[k]) + ' (' + _P.stay(k) + ')' for k, _ in _P.SEASONS if k in p)} a night on Booking.com, captured {_P.CAPTURED} (2 adults, 3 nights; snapshot, not a quote)") if p else ""
def shortlist_page():
    data = {r["slug"]: dict(n=r["name"], s=r["score"], a=r["atoll"], t=TIER[r["tier"]], ph=photo(r, 0) or "", u=aff(r, "shortlist"), g=(bkd(r) or {}).get("score"), h=r["highlight"], m=r["mins"], tr=r["transfer"], bm=best_months(r), lt=1 if late_ok(r)[0] else 0, hr=(r["d"].get("house_reef") or "")[:220], kc=(r["d"].get("kids_club") or ("Adults-only" if r["adults"] else ""))[:160], pr=_sl_price(r)) for r in RESORTS}
    js = '''<script>(()=>{const D=__D__;const $=s=>document.querySelector(s);let f=[];try{f=JSON.parse(localStorage.getItem('ms_fav')||'[]')}catch(e){}
const p=new URLSearchParams(location.search).get('s');const shared=p?p.split(',').filter(k=>D[k]):null;
const save=()=>{try{localStorage.setItem('ms_fav',JSON.stringify(f))}catch(e){}document.querySelectorAll('[data-slc]').forEach(x=>x.textContent=f.length||'')};
function draw(){const ks=(shared||f).filter(k=>D[k]);const g=$('#slgrid'),e=$('#slempty'),t=$('#sltools');$('#slh').textContent=shared?'A shared shortlist ('+ks.length+')':'Your shortlist ('+ks.length+')';
e.hidden=!!ks.length;t.hidden=!ks.length;$('#slimp').hidden=!shared;
g.innerHTML=ks.map((k,i)=>{const r=D[k];return `<div class="slc"><a class="sli" href="/resorts/${k}/" tabindex="-1" aria-hidden="true">${r.ph?`<img src="${r.ph}" alt="" loading="lazy" referrerpolicy="no-referrer" width="500" height="334">`:''}</a><div class="slb"><span class="kicker">${r.a} Atoll · ${r.t}</span><a href="/resorts/${k}/"><b class="serif">${r.n}</b></a><span class="muted">MaldivesScore ${r.s}/100${r.g?' · guests '+r.g.toFixed(1):''} · ${r.tr} ${r.m} min</span><p>${r.h}</p><div class="btnrow"><a class="btn btn-primary sm" href="${r.u}" rel="nofollow sponsored noopener" target="_blank">Check prices</a>${shared?'':`<button type="button" class="btn btn-ghost sm" data-rm="${k}">Remove</button>`}</div></div></div>`}).join('');
const top=ks.slice().sort((a,b)=>D[b].s-D[a].s);$('#slcmp').href='/compare/?r='+top.slice(0,3).join(',');$('#slcmp').textContent=ks.length>3?'Compare my top 3':'Compare them side by side';
g.querySelectorAll('[data-rm]').forEach(b=>b.onclick=()=>{f=f.filter(x=>x!==b.dataset.rm);save();draw()})}
$('#slshare').onclick=async()=>{const T=window.__trip&&window.__trip();const u=location.origin+'/shortlist/?s='+(shared||f).join(',')+(T?`&ci=${T.ci}&co=${T.co}&ad=${T.ad}&ch=${T.ch}`:'');try{if(navigator.share)await navigator.share({title:'My Maldives shortlist',url:u});else{await navigator.clipboard.writeText(u);$('#slshare').textContent='Link copied ✓'}}catch(e){}};
$('#slprint').onclick=()=>print();
$('#sltrip').onclick=()=>{document.querySelector('main').appendChild(document.querySelector('.tplanwrap'));const ks=(shared||f).filter(k=>D[k]);const T=window.__trip&&window.__trip();const e=s=>String(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));const n=T?Math.round((new Date(T.co)-new Date(T.ci))/864e5):0;
const g=T?(+T.ad)+(+T.ch):2;$('#tplan').innerHTML=`<h2 class="tph">My Maldives trip plan</h2><p>${T?`<b>${T.ci} → ${T.co}</b> · ${n} nights · ${T.ad} adult${T.ad==1?'':'s'}${+T.ch?' · '+T.ch+' child'+(T.ch==1?'':'ren'):''}`:'No dates set yet — add them on maldivesscore.pages.dev/shortlist/'} · ${ks.length} resort${ks.length==1?'':'s'} on the shortlist · printed ${new Date().toISOString().slice(0,10)}</p>
<h2>Shortlist at a glance</h2><table><thead><tr><th>Resort</th><th>Score</th><th>Atoll</th><th>Transfer</th><th>Late arrival</th><th>Price band</th></tr></thead><tbody>${ks.map(k=>{const r=D[k];return `<tr><td>${e(r.n)}</td><td>${r.s}/100${r.g?' · guests '+r.g.toFixed(1):''}</td><td>${e(r.a)}</td><td>${e(r.tr)} ~${r.m} min</td><td>${r.lt?'Yes (speedboat)':'No — daylight transfer'}</td><td>${e(r.t)}</td></tr>`}).join('')}</tbody></table>
<h2>Resort by resort</h2>${ks.map(k=>{const r=D[k];return `<div class="tpr"><b>${e(r.n)}</b> — ${e(r.h)}<ul><li><b>Best months:</b> ${e(r.bm)}</li>${r.hr?`<li><b>House reef:</b> ${e(r.hr)}</li>`:''}${r.kc?`<li><b>Kids:</b> ${e(r.kc)}</li>`:''}${r.pr?`<li><b>Price snapshot:</b> ${e(r.pr)}</li>`:''}<li>Review: maldivesscore.pages.dev/resorts/${k}/</li></ul></div>`}).join('')}
<h2>Before you book</h2><ul><li>Resort prices are often shown before tax: most add a 10% service charge, then 17% T-GST, plus a green tax of US$12 per guest (2+) per night${T?` — about US$${12*g*n} for this trip`:''}.</li><li>Seaplanes fly in daylight only: if you land late, choose a speedboat resort or plan a night near Malé.</li><li>Check the final price, meal plan and transfer cost on the booking page before you pay.</li></ul><p style="font-size:11px;color:#555">MaldivesScore scores are independent editorial ratings. Facts from official resort sources; prices are dated Booking.com snapshots.</p>`;
document.body.classList.add('tpmode');print();setTimeout(()=>document.body.classList.remove('tpmode'),500)};
addEventListener('afterprint',()=>document.body.classList.remove('tpmode'));$('#slclear').onclick=()=>{if(confirm('Remove every resort from your shortlist?')){f=[];save();draw()}};
$('#slimp').onclick=()=>{f=[...new Set([...f,...shared])];save();location.href='/shortlist/'};
draw()})();</script>'''.replace("__D__", json.dumps(data, separators=(",", ":")))
    top = "".join(mini(r, "shortlist-empty") for r in RESORTS[:6])
    return head("Your Maldives shortlist | MaldivesScore", "The Maldives resorts you saved — compare them, share the list and check live prices for your dates.", "/shortlist/", robots="noindex,follow") + f'''
<section class="dhero{phx(3)}"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Shortlist</div><h1 style="font-size:clamp(34px,5vw,56px);margin:10px 0">♥ <span id="slh">Your shortlist</span></h1><p style="opacity:.88;max-width:680px;font-size:18px">Tap ♥ on any resort to save it here. Your list stays on this device — the share link carries the list and your dates to any phone or laptop. Compare it, print a trip plan, or check prices for your dates.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="sltools" id="sltools" hidden><a class="btn btn-primary" id="slcmp" href="/compare/">Compare</a><button type="button" class="btn btn-ghost" id="slshare">🔗 Share this list</button><button type="button" class="btn btn-ghost" id="sltrip">🧳 Print my trip plan</button><button type="button" class="btn btn-ghost" id="slprint">🖨️ Print list</button><button type="button" class="btn btn-ghost" id="slimp" hidden>♥ Save these to my shortlist</button><button type="button" class="btn btn-ghost" id="slclear">Clear</button></div>
{avail(None, "shortlist-dates", "Set your dates once — every Check prices button uses them")}
{rpick("fav", "♥ Add a resort to this shortlist", "rpf")}
<div class="slgrid" id="slgrid"></div><div class="tplanwrap"><div class="tplan" id="tplan" aria-hidden="true"></div></div>
<div class="panel slempty" id="slempty" hidden><h2>Nothing saved yet</h2><p>Tap the ♥ on any resort card or resort page. Not sure where to start? Take the <a href="/#quiz" data-quiz>4-question quiz</a> or start with our top 6:</p><div class="minis">{top}</div></div>
</div></section>{js}''' + foot()

def next_step(where):
    t3 = RESORTS[:3]
    return f'''<div class="nextstep"><h2>Your next step</h2><p class="muted">Put the method to work: start from the ranking, let the quiz pick for you, or check dates at our top 3.</p><div class="minis">{"".join(mini(r, where) for r in t3)}</div><p class="btnrow" style="margin-top:14px"><a class="btn btn-primary" href="/#resorts">See all {len(RESORTS)} resorts</a><a class="btn btn-ghost" href="/#quiz" data-quiz>✨ Take the quiz</a><a class="btn btn-ghost" href="/compare/?r={",".join(r["slug"] for r in t3)}">Compare the top 3</a></p></div>'''

MONEY = f'''<h2 id="money">How we make money</h2><p>MaldivesScore is free to use. When you click a <b>Check prices</b> button you go to Booking.com through our affiliate partner (CJ). If you book, Booking.com pays us a commission — <b>you pay exactly the same price</b>. That money keeps the site running.</p><ul><li>No resort can pay to be ranked, reviewed or moved up — there are no paid placements anywhere on the site.</li><li>Every resort gets the same button whether or not it earns us anything; resorts not listed on Booking.com keep their place and get a search link instead.</li><li>We never show fake discounts, countdown timers or “only 1 left” pressure. Prices are always the live ones on Booking.com.</li><li>Dates you enter in a “Check availability” box are stored only in your browser and passed to Booking.com so it can show prices for your stay.</li></ul>'''

def cheap_months():
    "when-to-go hub: months ranked for value, each with its best-value pick and a dated CTA"
    order = sorted(range(12), key=lambda i: (-mrate(i)["Value"], -moverall(i)))
    rows = ""; used = set()
    for k, i in enumerate(order):
        cand = sorted([x for x, _ in mbest(i, 8)], key=lambda x: (-x["s"]["value"], -x["score"]))
        pick = next((x for x in cand if x["slug"] not in used and x["s"]["value"] >= 7), cand[0]); used.add(pick["slug"])
        ci, co = month_dates(i)
        rows += dated(f'<tr><td>{k+1}</td><th scope="row"><a href="{murl(i)}">{MONTHS[i][0]}</a></th><td>{E(MONTHS[i][2])}</td><td>{dots(mrate(i)["Value"])}</td><td>{round(CLIM[i][3])}</td><td><a href="/resorts/{pick["slug"]}/">{E(pick["name"])}</a> <small class="muted">value {pick["s"]["value"]}/10</small></td><td><a class="btn btn-ghost sm" href="{aff(pick, "when-cheap-" + MSLUG[i])}" rel="nofollow sponsored noopener" target="_blank">{ci.strftime("%-d %b")} →</a></td></tr>', ci, co)
    return f'''<h2 class="h2" style="margin-top:36px" id="cheapest">The cheapest months, ranked</h2><p class="sub">Months sorted by our value rating (price level), then overall month score. Each comes with the best-value resort among that month's top 8 — the button opens Booking.com with a 7-night stay in that month already filled in.</p><div class="tscroll"><table class="cmptable cheapm"><caption class="sr">Maldives months ranked by value</caption><thead><tr><th scope="col">#</th><th scope="col">Month</th><th scope="col">Prices</th><th scope="col">Value</th><th scope="col">Rain days</th><th scope="col">Best-value pick that month</th><th scope="col">Check a week</th></tr></thead><tbody>{rows}</tbody></table></div>{DISC}'''
