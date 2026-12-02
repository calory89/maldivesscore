import os, re, json, hashlib, html, shutil, datetime
from data import RESORTS, LABELS, WEIGHTS
from posts import POSTS
from pillar import AI_PLANS, TAX_FAQ, SRC as PSRC

OUT = "dist"
SITE = "https://maldivesscore.com"  # custom domain since 2-dec-2026 (pages.dev and www 301 to here via functions/_middleware.js)
YEAR = 2026
E = html.escape
from urllib.parse import quote as _q
# Booking.com via CJ (same setup as Happy Low Cost / Top3Hotels): PID 101900239, Booking.com hotels AID 17288959
CJ = "https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-{}&url={}"
BK = json.load(open("booking.json"))  # slug -> Booking hotel page, photos (Booking affiliate content), guest score
def aff(r, where="card"):
    b = BK.get(r["slug"])
    u = b["url"] if b else "https://www.booking.com/searchresults.html?ss=" + _q(r["name"] + ", Maldives")
    return CJ.format(where, _q(u, safe=""))
def photo(r, i=0):
    b = BK.get(r["slug"]); p = b and b["photos"]
    return p[i] if p and len(p) > i else None
TVP = json.load(open("trivago.json")) if os.path.exists("trivago.json") else {}  # 30-nov: licensed fallback photo for resorts not on Booking.com
def img(r, i=0, cls="ph", eager=False):
    p = photo(r, i)
    if not p and i == 0 and r["slug"] in TVP:
        lz = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
        return f'<img class="{cls}" src="{TVP[r["slug"]]["photo"]}" alt="{E(r["name"])}, Maldives — photo via trivago" width="400" height="267" {lz} decoding="async" referrerpolicy="no-referrer">'
    lz = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="{p}" alt="{E(r["name"])}, Maldives — photo via Booking.com" width="500" height="334" {lz} decoding="async" referrerpolicy="no-referrer">' if p else ""
SMALL = 20  # fewer Booking.com reviews than this = flagged as a small sample
def bkd(r):
    b = BK.get(r["slug"]); return b if b and b.get("score") else None
def bkb(r):
    b = bkd(r)
    if not b: return ""
    sm = b["reviews"] < SMALL
    return f'<span class="bkb{" few" if sm else ""}" title="Booking.com guest score from {b["reviews"]} reviews{" — small sample" if sm else ""}">Guests {b["score"]:.1f}<small>/10{" · " + str(b["reviews"]) + " rev." if sm else ""}</small></span>'
def bkline_txt(r):
    b = bkd(r)
    if not b: return ""
    return f'{b["score"]:.1f}/10 from {b["reviews"]} Booking.com reviews' + (" (small sample)" if b["reviews"] < SMALL else "")
def lba(r, i, where="lightbox"):
    """data attributes that let the shared lightbox show a caption + CJ Check prices + review link"""
    n = len((BK.get(r["slug"]) or {}).get("photos") or [])
    return f'data-lb="{E(r["name"])}" data-aff="{aff(r, where)}" data-rev="/resorts/{r["slug"]}/"'
def phbtn(r):
    n = len((BK.get(r["slug"]) or {}).get("photos") or [])
    return f'<button type="button" class="phbtn" data-ph="{r["slug"]}" aria-label="View {n} photos of {E(r["name"])}">📷 {n}</button>' if n else ""
BKAVG = round(sum(b["score"] for b in BK.values() if b.get("score")) / max(1, sum(1 for b in BK.values() if b.get("score"))), 2)
PRECONNECT = '<link rel="preconnect" href="https://q-xx.bstatic.com" crossorigin><link rel="dns-prefetch" href="https://q-xx.bstatic.com">'
BY = {r["slug"]: r for r in RESORTS}
TODAY = datetime.date.today().isoformat()
def Q(s): return _q(s)
V = hashlib.md5((open("assets/style.css").read()+open("assets/app.js").read()+open("assets/expert.js").read()+open("functions/_lib/retrieve.js").read()).encode()).hexdigest()[:8]
def aslug(a): return a.lower().replace("é","e").replace(" ","-")
ATOLLS = sorted({r["atoll"] for r in RESORTS})
def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}
def ldtag(obj): return f'<script type="application/ld+json">{json.dumps(obj)}</script>'

TIER = {3: "$$$", 4: "$$$$", 5: "$$$$$"}
TIER_WORDS = {3: "value affordable cheap budget mid-range", 4: "luxury", 5: "ultra-luxury ultra luxury splurge"}
TIER_TXT = {3: "Mid-range", 4: "Luxury", 5: "Ultra-luxury"}

# ===== verified resort details (details.json: villa types, restaurants, kids' club, house reef, spa, pros/cons, sources) =====
DT = json.load(open("details.json"))
for _r in RESORTS: _r["d"] = DT.get(_r["slug"], {})
def nrest(r): return len(r["d"].get("restaurants") or [])
def has_kids(r):
    k = (r["d"].get("kids_club") or "").lower()
    return bool(k) and not k.startswith("no ")
WATER_RX = re.compile(r"\b(over)?water\b|lagoon", re.I)
def has_water(r): return "overwater" in r["tags"] or any(WATER_RX.search(v) for v in r["d"].get("villas") or [])
def water_villas(r): return [v for v in r["d"].get("villas") or [] if WATER_RX.search(v)]
def rival(r):
    """Closest rival: nearest sub-score profile within one price tier."""
    pool = [x for x in RESORTS if x is not r and abs(x["tier"] - r["tier"]) <= 1]
    return min(pool, key=lambda x: sum((x["s"][k]-r["s"][k])**2 for k in WEIGHTS) + abs(x["score"]-r["score"])/4 - len(set(x["tags"]) & set(r["tags"]))*0.6)
def dom(u):
    return re.sub(r"^www\.", "", re.sub(r"^https?://", "", u).split("/")[0])
def mini(r, where="mini"):
    ph = img(r, 0, "mph") or f'<span class="mph">{art(r["slug"])}</span>'
    return f'<div class="mini"><a href="/resorts/{r["slug"]}/" tabindex="-1" aria-hidden="true">{ph}</a><div><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a><span>{r["score"]}/100 · {r["atoll"]} · {TIER[r["tier"]]}</span><a class="btn btn-primary sm" href="{aff(r, where)}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>'

def h(s): return int(hashlib.md5(s.encode()).hexdigest(), 16)

# ===== Batch 9: newly added resorts =====
LATEST = max((r["added"] for r in RESORTS if r.get("added")), default=None)
NEWR = [r for r in RESORTS if r.get("added") and r["added"] == LATEST]  # Batch 15: "New" = the latest batch only
EARLIER = [r for r in RESORTS if r.get("added") and r["added"] != LATEST]
def is_new(r): return bool(r.get("added")) and r["added"] == LATEST
def added_txt(r): return datetime.datetime.strptime(r["added"], "%Y-%m-%d").strftime("%B %Y") if r.get("added") else ""
def newgrid(lst=None, where="new", n=None):
    lst = sorted(lst if lst is not None else NEWR, key=lambda r: -r["score"])[:n]
    return '<div class="minis">' + "".join(mini(r, where).replace('<div class="mini">', '<div class="mini"><span class="newb sm" aria-label="New review">New</span>', 1) for r in lst) + '</div>'
def late_ok(r):
    if "Seaplane" in r["transfer"]: return (False, "Seaplanes fly in daylight only — if you land late in the afternoon or after dark, you will usually need a night in Malé or Hulhumalé first.")
    if "flight" in r["transfer"]: return (False, "Domestic flights run on a schedule — check the last connection before you book your international flight.")
    return (True, "Speedboat transfers can run after dark, so late international arrivals usually go straight to the island — confirm with the resort.")

def art(seed, overwater=True, tall=170):
    n = h(seed)
    hues = [(195, 175), (205, 180), (190, 160), (210, 185), (185, 170)]
    a, b = hues[n % len(hues)]
    sun = 15 + n % 70
    isl = 30 + (n >> 3) % 40
    xs_ = [isl + k * 7 - 5 for k in range(2 + n % 3)]
    palms = (f'<path d="{"".join(f"M{x} 118q2-18-1-30" for x in xs_)}" stroke="#1d4d3a" stroke-width="1.6" fill="none"/>'
             f'<path d="{"".join(f"M{x-1} 88q-9-2-13 5M{x-1} 88q8-5 13 1M{x-1} 88q-4-8-11-7M{x-1} 88q5-8 12-5" for x in xs_)}" stroke="#2f7d55" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    villas = ""
    if overwater:  # Batch 12: one path per layer instead of one <g> per villa (much smaller HTML)
        start = isl + 18; xs = [start + k * 9 for k in range(4 + n % 4)]
        villas = (f'<path d="{"".join(f"M{x} 108h6.5v5h-6.5z" for x in xs)}" fill="#f3e3c3"/><path d="{"".join(f"M{x-1.2:g} 108l4.4-4 4.4 4z" for x in xs)}" fill="#8a5a3c"/>'
                  f'<path d="{"".join(f"M{x+1} 113v8M{x+5.5:g} 113v8" for x in xs)}" stroke="#6b4a33" stroke-width=".7"/>')
        villas += f'<path d="M{isl+10} 118H{start+ (4+n%4)*9}" stroke="#8a6a4d"/>'
    return f'''<svg viewBox="0 0 200 132" preserveAspectRatio="xMidYMax slice" style="width:100%;height:100%;display:block" aria-hidden="true"><defs><linearGradient id="s{n%9999}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="hsl({a},70%,74%)"/><stop offset=".55" stop-color="hsl({a-10},80%,88%)"/><stop offset="1" stop-color="#fff5e4"/></linearGradient><linearGradient id="w{n%9999}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="hsl({b},75%,52%)"/><stop offset="1" stop-color="hsl({b+15},85%,28%)"/></linearGradient><radialGradient id="l{n%9999}"><stop offset="0" stop-color="#7ff0e0"/><stop offset="1" stop-color="#7ff0e0" stop-opacity="0"/></radialGradient></defs><rect width="200" height="120" fill="url(#s{n%9999})"/><circle cx="{sun*2}" cy="38" r="11" fill="#fff6d6" opacity=".9"/><rect y="112" width="200" height="120" fill="url(#w{n%9999})"/><ellipse cx="{isl}" cy="122" rx="42" ry="14" fill="url(#l{n%9999})"/><ellipse cx="{isl}" cy="118" rx="22" ry="4.5" fill="#f6e7c4"/>{palms}{villas}<path d="M0 126 q25 -3 50 0 t50 0 t50 0 t50 0" stroke="#ffffff" stroke-opacity=".35" fill="none"/></svg>'''

def ring(score, size=62, stroke=6, color="#17c3b2", track="rgba(255,255,255,.35)"):
    r = (size - stroke) / 2; c = 2 * 3.14159 * r; off = c * (1 - score / 100)
    return f'<svg viewBox="0 0 {size} {size}" role="img" aria-label="Score {score} out of 100"><circle cx="{size/2}" cy="{size/2}" r="{r}" stroke="{track}" stroke-width="{stroke}" fill="rgba(6,42,61,.55)"/><circle cx="{size/2}" cy="{size/2}" r="{r}" stroke="{color}" stroke-width="{stroke}" fill="none" stroke-linecap="round" stroke-dasharray="{c:.1f}" stroke-dashoffset="{off:.1f}" transform="rotate(-90 {size/2} {size/2})"/></svg>'

def bars(r, big=False):
    out = ""
    for k in WEIGHTS:
        v = r["s"][k]
        out += f'<div class="bar"><span>{LABELS[k]}<b style="color:var(--ink)">{v}/10</b></span><i role="meter" aria-valuemin="0" aria-valuemax="10" aria-valuenow="{v}" aria-label="{LABELS[k]}: {v} out of 10"><b style="width:{v*10}%"></b></i></div>'
    return f'<div class="bars{" big" if big else ""}">{out}</div>'

def radar(series, size=300):
    """series: list of (scores dict, colour). Returns an SVG radar chart of the 7 criteria."""
    import math
    keys = list(WEIGHTS); n = len(keys); cx = cy = size/2; R = size/2 - 58
    pt = lambda i, v: (cx + R*v/10*math.sin(2*math.pi*i/n), cy - R*v/10*math.cos(2*math.pi*i/n))
    grid = "".join(f'<polygon points="{" ".join("%.1f,%.1f" % pt(i, lv) for i in range(n))}" fill="none" stroke="#e6ded1"/>' for lv in (2.5, 5, 7.5, 10))
    axes = "".join(f'<line x1="{cx}" y1="{cy}" x2="{pt(i,10)[0]:.1f}" y2="{pt(i,10)[1]:.1f}" stroke="#e6ded1"/>' for i in range(n))
    labs = ""
    for i, k in enumerate(keys):
        x, y = pt(i, 12.6)
        labs += f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-size="11.5" fill="#5d707b" font-weight="600">{LABELS[k]}</text>'
    polys = "".join(f'<polygon points="{" ".join("%.1f,%.1f" % pt(i, sc[k]) for i, k in enumerate(keys))}" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>' for sc, col in series)
    desc = "; ".join(f"{LABELS[k]} {series[0][0][k]}/10" for k in keys)
    return f'<svg class="radar" viewBox="0 0 {size} {size}" role="img" aria-label="Score profile: {desc}">{grid}{axes}{polys}{labs}</svg>'

BEST_MONTHS = {
 "Baa": "Dec–Apr for the driest weather; roughly Jun–Nov for Hanifaru Bay manta season",
 "South Ari": "Dec–Apr for calm seas; whale sharks can be seen year-round",
 "Laamu": "Dec–Apr for dry weather; surf season roughly Mar–Oct",
 "Thaa": "Dec–Apr for dry weather; surf season roughly Mar–Oct",
 "North Malé": "Dec–Apr dry season; surf breaks work best roughly Mar–Oct",
}
def best_months(r): return BEST_MONTHS.get(r["atoll"], "Dec–Apr dry season; late Apr and Nov for value") + " · our top months for it: " + ", ".join(MONTHS[i][0][:3] for i in rmonths(r))

FONTS = "https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;1,9..144,500&family=Inter:wght@400;500;600;700;800&display=swap"
SPEC = json.dumps({"prerender": [{"where": {"and": [{"href_matches": "/*"}, {"not": {"href_matches": "/compare/*"}}, {"not": {"href_matches": "/shortlist/*"}}, {"not": {"selector_matches": "[rel~=nofollow]"}}]}, "eagerness": "moderate"}]})
# 30-nov: measurement on every page (Carlos's rule: GA4 + Clarity on all his sites). Same setup as his other sites:
# GA4 "Otras webs" property G-H5TGZJ1KNG (split by hostname) + shared Clarity project wqn50nb6kp tagged site=maldivesscore.
# Consent: analytics denied by default in EEA/UK/CH, granted elsewhere; ads always denied.
GA4 = "G-H5TGZJ1KNG"; CLARITY = "wqn50nb6kp"
GSC_META = "F_0FVPD5phBLG9qR4EIfPodZHx3POddOCm2kXUwkrmc"   # Google Search Console (Carlos's Google account), URL-prefix property https://maldivesscore.pages.dev/ — do not remove
GSC_FILE = "google96c3e59d29b71a66.html"
BING_META = "05B8339A86426AD018D8A40369B078EF"  # Bing Webmaster verification token (msvalidate.01)
INDEXNOW_KEY = "7f3c9a1e5b2d4c8f9a6e0b1d2c3f4a5e"
ANALYTICS = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
    "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']});"
    "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});"
    f"gtag('js',new Date());gtag('config','{GA4}',{{site:'maldivesscore'}});"
    "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"kqzyfj.com\"]');if(!a)return;var s=(a.href.match(/sid=([^&]+)/)||[])[1]||'';gtag('event','booking_click',{placement:s});window.clarity&&clarity('event','booking_click');},true);</script>"
    # Batch 29 (ROADMAP 81 + 90): GA4 and Clarity load after the page has loaded and gone idle (queued calls are kept),
    # and Core Web Vitals (LCP, CLS, INP) are sent to GA4 as a "web_vitals" event when the page is hidden.
    f'<script>window.clarity=window.clarity||function(){{(clarity.q=clarity.q||[]).push(arguments)}};clarity("set","site","maldivesscore");'
    f'(function(){{function L(){{[["https://www.googletagmanager.com/gtag/js?id={GA4}"],["https://www.clarity.ms/tag/{CLARITY}"]].forEach(function(u){{var t=document.createElement("script");t.async=1;t.src=u[0];document.head.appendChild(t)}})}}'
    'var D=0;function G(){if(D)return;D=1;["pointerdown","keydown","scroll","touchstart"].forEach(function(t){removeEventListener(t,G,{passive:true})});L()}'  # Batch 33: analytics wait for the first interaction (or 7 s after load) so they never block first paint/interaction
    'function I(){["pointerdown","keydown","scroll","touchstart"].forEach(function(t){addEventListener(t,G,{passive:true,once:true})});setTimeout(G,7000)}document.readyState==="complete"?I():addEventListener("load",I);'
    'var v={lcp:0,cls:0,inp:0},sent=0;try{new PerformanceObserver(function(l){var e=l.getEntries();if(e.length)v.lcp=e[e.length-1].startTime}).observe({type:"largest-contentful-paint",buffered:true});'
    'new PerformanceObserver(function(l){l.getEntries().forEach(function(e){if(!e.hadRecentInput)v.cls+=e.value})}).observe({type:"layout-shift",buffered:true});'
    'new PerformanceObserver(function(l){l.getEntries().forEach(function(e){if(e.interactionId&&e.duration>v.inp)v.inp=e.duration})}).observe({type:"event",buffered:true,durationThreshold:40})}catch(e){}'
    'addEventListener("visibilitychange",function(){if(document.visibilityState!=="hidden"||sent)return;sent=1;gtag("event","web_vitals",{lcp_ms:Math.round(v.lcp),cls:Math.round(v.cls*1000)/1000,inp_ms:Math.round(v.inp),page_type:(location.pathname.split("/")[1]||"home"),transport_type:"beacon"})})})();</script>')
def verif():
    return (f'<meta name="google-site-verification" content="{GSC_META}">' if GSC_META else "") + (f'<meta name="msvalidate.01" content="{BING_META}">' if BING_META else "")
def head(title, desc, path, extra="", og=None, robots="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"):
    ogi = og or f"{SITE}/assets/og.png"
    ogwh = '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if not og else '<meta property="og:image:width" content="500"><meta property="og:image:height" content="334"><meta property="og:image:alt" content="Photo via Booking.com">'
    return f'''<!doctype html><html lang="en" data-idx="{IDXH}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{ogi}">{ogwh}<meta name="twitter:image" content="{ogi}"><meta property="og:site_name" content="MaldivesScore"><link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/assets/icon-180.png"><link rel="alternate" type="application/rss+xml" title="MaldivesScore guides" href="/blog/feed.xml">
<meta name="robots" content="{robots}">{verif()}{ANALYTICS}
<meta name="theme-color" content="#062a3d"><link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='46' fill='%23062a3d'/><circle cx='50' cy='50' r='34' fill='none' stroke='%2317c3b2' stroke-width='10' stroke-dasharray='170 214' transform='rotate(-90 50 50)'/></svg>">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/inter-latin-400-normal.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/assets/fonts/fraunces-latin-700-normal.woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={V}">{PRECONNECT}{extra}<script type="speculationrules">{SPEC}</script></head><body><a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap"><a class="logo" href="/"><span class="dot"><i>92</i></span><span>Maldives<b>Score</b></span></a>
<nav id="mainnav"><a href="/#resorts">Rankings</a><a href="/best/">Best for…</a><a href="/top10/">Top 10</a><a href="/atolls/">Atolls</a><a href="/compare/">Compare</a><a href="/when-to-go/">When to go</a><a href="/blog/">Guides</a><a href="/expert/">Expert</a><a href="/methodology/">How we score</a></nav>
<a class="nsrch" href="/search/" data-search aria-label="Search MaldivesScore (Ctrl+K)" title="Search — press / or Ctrl+K"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span>Search</span></a><a class="navsl" href="/shortlist/" aria-label="Your shortlist">♥<span data-slc></span></a><a class="btn btn-primary" href="/#quiz" data-quiz>Find my resort</a><a class="mquiz" href="/#quiz" data-quiz aria-label="Find my resort quiz">✨<span> Quiz</span></a><button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mainnav">☰</button></div></header><main id="main" tabindex="-1">'''

BNAV = '<nav class="bnav" aria-label="Quick links"><a href="/search/" data-search><span aria-hidden="true">🔍</span>Search</a><a href="/expert/"><span aria-hidden="true">🏝️</span>Expert</a><a href="/shortlist/"><span aria-hidden="true">♥</span>Shortlist <i data-slc></i></a><a href="/data/price-seasonality/"><span aria-hidden="true">💲</span>Prices</a></nav>'  # Batch 26: ROADMAP 73
def foot():
    return BNAV + f'''</main><footer><div class="wrap"><div class="cols"><div><a class="logo" href="/" style="color:#fff;opacity:1"><span class="dot"><i style="background:var(--navy);color:#fff">92</i></span><span>Maldives<b>Score</b></span></a><p style="max-width:340px;opacity:.75">The independent, data-driven ranking of Maldives resorts. One score. No fluff. Pick the right island in minutes.</p>
<p class="follow"><a href="/blog/feed.xml">📰 RSS feed of new guides</a><a href="/updates/">🛠 Public update log</a><a href="/updates/feed.xml">🔔 Updates feed</a><a href="/accessibility/">♿ Accessibility</a><a href="/es/" hreflang="es" lang="es">🇪🇸 En español</a><a href="/de/" hreflang="de" lang="de">🇩🇪 Auf Deutsch</a><a href="/it/" hreflang="it" lang="it">🇮🇹 In italiano</a></p></div>
<div><h2 class="fh">Rankings</h2><a href="/#resorts">All resorts</a><a href="/best/honeymoon/">Honeymoon</a><a href="/best/families/">Families</a><a href="/best/snorkelling/">Snorkelling</a><a href="/best/diving/">Diving & marine life</a><a href="/best/overwater/">Overwater villas</a><a href="/best/value/">Best value</a><a href="/best/">All rankings →</a></div>
<div><h2 class="fh">Plan</h2><a href="/expert/">🏝️ Ask the Maldives Expert (free)</a><a href="/when-to-go/">Month-by-month planner</a><a href="/map/">🗺️ Resort finder map</a><a href="/atolls/">Atoll map</a><a href="/vs/">Resort vs resort</a><a href="/blog/seaplane-vs-speedboat/">Seaplane vs speedboat</a><a href="/blog/maldives-on-a-budget/">Maldives on a budget</a><a href="/compare/">Compare resorts</a><a href="/data/">📊 Open data (CSV)</a><a href="/videos/">🎬 Resort videos</a><a href="/creators/">📹 Top Maldives creators</a></div>
<div><h2 class="fh">MaldivesScore</h2><a href="/methodology/">How we score</a><a href="/about/">About us</a><a href="/editorial-standards/">Editorial standards</a><a href="/corrections/">Corrections</a><a href="/updates/">What&#39;s new</a><a href="/methodology/#money">How we make money</a><a href="/accessibility/">Accessibility</a><a href="/press/">Press &amp; data</a><a href="/for-resorts/">For resorts</a></div></div>
<p class="ftrust" aria-label="Our promises"><span>✓ Same method for every resort</span><span>✓ No paid placements</span><span>✓ Facts traced to official sources</span><span>✓ Corrections logged in public</span></p>
<p class="fpop"><b>Popular searches:</b> {" ".join(f'<a href="/search/?q={_q(p)}">{E(p)}</a>' for p in POPULAR[:8])}</p><p class="fmonths"><b>The Maldives by month:</b> {" ".join(f'<a href="/when-to-go/{m[0].lower()}/">{m[0][:3]}</a>' for m in MONTHS)}</p>
<div class="legal">© {YEAR} MaldivesScore. Scores are independent editorial ratings. We may earn a commission when you book through our links — it never affects a score.</div></div></footer>
<div class="tray" id="tray" role="region" aria-label="Resorts selected for comparison"><span class="names" aria-live="polite"></span><a class="btn btn-lagoon" id="cmpGo" href="/compare/">Compare →</a><button class="btn btn-ghost" id="cmpClear" style="padding:9px 12px" aria-label="Clear the comparison">✕</button></div>
<button class="totop" id="totop" aria-label="Back to top">↑</button>
<div class="modal srm" id="srm"><div class="dialog sdlg" role="dialog" aria-modal="true" aria-label="Search MaldivesScore" tabindex="-1"><form class="sform" role="search" action="/search/" autocomplete="off"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><input id="gsq" name="q" type="search" placeholder="Resorts, atolls, restaurants, guides, months…" aria-label="Search resorts, atolls, restaurants and guides" role="combobox" aria-expanded="true" aria-controls="gsr" aria-autocomplete="list"><button type="button" class="sx" aria-label="Close search">Esc</button></form><div class="gsr" id="gsr" role="listbox" aria-label="Search results"></div><p class="shint"><kbd>↑</kbd><kbd>↓</kbd> move · <kbd>Enter</kbd> open · <kbd>Esc</kbd> close · works with typos and accents</p></div></div>
<div class="modal" id="quiz"><div class="dialog" role="dialog" aria-modal="true" aria-label="Find my resort quiz" tabindex="-1"><button class="x" aria-label="Close">×</button><div class="qbody"></div></div></div>
<script src="/assets/app.js?v={V}" defer></script><script type="module" src="/assets/expert.js?v={V}"></script></body></html>'''

# ---------- Batch 20: open-data hooks on atoll, month and guide pages ----------
def atoll_data(a):
    rs = sorted([r for r in RESORTS if r["atoll"] == a], key=lambda r: (-r["s"]["reef"], r["mins"]))
    if not rs: return ""
    import guides25 as _G25  # Batch 25: administrative atoll facts (census 2022)
    _off = _G25.atoll_panel(a) + __import__("guides26").atoll_panel(a)  # Batch 26: local islands + surf breaks
    rows = "".join(f'<tr><th scope="row"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a></th><td>{E(r["transfer"])}, ~{r["mins"]} min</td><td>{r["s"]["reef"]}/10</td></tr>' for r in rs)
    return f'<div class="panel" id="adata"><h2>📊 {E(a)} resorts: transfer and house reef</h2><table class="cmptable"><thead><tr><th scope="col">Resort</th><th scope="col">From Malé</th><th scope="col">Reef score</th></tr></thead><tbody>{rows}</tbody></table><p class="muted">All {len(RESORTS)} resorts: <a href="/data/transfer-times/">transfer-time table</a> · <a href="/data/house-reef-ranking/">house reef ranking</a> (free CSV).</p></div>' + _off
def _vsprice(a, b):  # Batch 21: same-day Booking.com price snapshot for both resorts
    import prices as _PR
    t = _PR.compare([a, b])
    return f'<div class="panel" id="vs-prices"><h2>💲 Price snapshot: {E(a["name"])} vs {E(b["name"])}</h2><p>Both resorts priced on the same day for the same stays.</p>{t}</div>' if t else ""
def atoll_prices(a):  # Batch 21
    import prices as _PR
    t = _PR.compare(sorted([r for r in RESORTS if r["atoll"] == a], key=lambda r: _PR.lowest(r["slug"]) or 1e9))
    return f'<div class="panel" id="aprices"><h2>💲 What {E(a)} Atoll resorts cost: dated snapshot</h2>{t}<p class="muted">All resorts: <a href="/data/price-seasonality/">prices by season</a> (free CSV) · <a href="/blog/maldives-trip-cost/">what a whole trip costs</a>.</p></div>' if t else ""
def month_data(i):
    m = MONTHS[i][0]
    import prices as _PR
    _k = {1: "peak", 4: "shoulder", 7: "low"}.get(i)
    if _k:  # Batch 21: this month has a dated Booking.com snapshot
        _c = sorted([(_PR.get(r["slug"]).get(_k), r) for r in RESORTS if _PR.get(r["slug"]).get(_k)], key=lambda t: t[0])
        _top = sorted([(p, r) for p, r in _c], key=lambda t: -t[1]["score"])[:8]
        if _c:
            _li = "".join(f'<li><a href="/resorts/{r["slug"]}/best-time/">{E(r["name"])}</a> — from {_PR.usd(p)} a night (score {r["score"]})</li>' for p, r in sorted(_top, key=lambda t: t[0]))
            _mid = _c[len(_c)//2][0]
            _snap = f'<div class="wrap"><div class="panel" style="margin:0 0 28px" id="mprices"><h2>💲 What a {E(m)} stay cost: dated snapshot</h2><p>On {_PR.CAPTURED} we priced a {_PR.stay(_k)} stay (2 adults, 3 nights) at {len(_c)} resorts on Booking.com. The median from-price was <b>{_PR.usd(_mid)}</b> a night. The eight highest-scoring resorts with a price:</p><ul class="ticks">{_li}</ul><p class="muted">A snapshot, not a quote. Every resort and season: <a href="/data/price-seasonality/">prices by season</a>.</p></div></div>'
        else: _snap = ""
    else: _snap = ""
    import guides25 as _G25  # Batch 25: WMO climate normals + sea temperature for this month
    return _G25.month_panel(i) + _snap + __import__("guides26").month_panel(i) + _month_data0(i, m)
def _month_data0(i, m):
    return f'<div class="wrap"><div class="panel" style="margin:0 0 28px"><h2>Plan {E(m)} with our data</h2><p>Seaplanes fly in daylight only, so check your landing time against the <a href="/data/transfer-times/">transfer-time table</a>; for snorkelling, start with the <a href="/data/house-reef-ranking/">house reef ranking</a>; read the <a href="/blog/maldives-seaplane-guide/">seaplane rules</a>, the <a href="/blog/maldives-airport-guide/">Velana airport guide</a> and the <a href="/blog/maldives-packing-list/">packing list</a>. Travelling alone? See <a href="/blog/maldives-for-solo-travellers/">the Maldives for solo travellers</a>. What you will see underwater: the <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a>; local customs and Ramadan dates: <a href="/blog/maldives-etiquette-ramadan/">etiquette guide</a>. Or ask the <a href="/expert/?q={_q("Is " + m + " a good month to go?")}">Maldives Expert about {E(m)}</a>.</p></div></div>'
GUIDE_DATA = {"best-time-to-visit-maldives": "price-seasonality", "maldives-on-a-budget": "price-seasonality", "maldives-meal-plans-explained": "price-seasonality", "seaplane-vs-speedboat": "transfer-times", "maldives-resorts-near-male-airport": "transfer-times", "best-house-reefs-maldives": "house-reef-ranking", "scuba-diving-maldives-guide": "house-reef-ranking", "how-to-choose-a-maldives-resort": "transfer-times", "maldives-villa-types-explained": None, "maldives-overwater-villa-guide": None, "maldives-seaplane-guide": "transfer-times", "maldives-trip-cost": "price-seasonality", "maldives-with-a-baby-or-toddler": "transfer-times"}
DEEPER = {  # Batch 26: older overview guides point to the new deep guides
    "maldives-local-islands-guesthouses": [("maldives-local-islands-island-by-island", "16 local islands, island by island"), ("maldives-budget-guesthouses-cheapest-resorts", "real guesthouse prices on 6 islands")],
    "surfing-maldives-guide": [("maldives-surf-breaks-by-break", "35 surf breaks, break by break")],
    "maldives-on-a-budget": [("maldives-budget-guesthouses-cheapest-resorts", "dated guesthouse and cheapest-resort prices")],
    "maldives-trip-cost": [("maldives-budget-guesthouses-cheapest-resorts", "guesthouse prices vs the cheapest resorts")],
    "maldives-for-solo-travellers": [("maldives-local-islands-island-by-island", "local islands, island by island")],
    "manta-rays-whale-sharks-maldives": [("maldives-local-islands-island-by-island", "Dhigurah, Dhangethi and Fenfushi: the whale-shark islands")],
}
def deeper(p):
    L = DEEPER.get(p["slug"])
    if not L: return ""
    return '<div class="wrap"><div class="panel" style="margin:0 0 28px"><h2>🔎 Go deeper</h2><ul class="ticks">' + "".join(f'<li><a href="/blog/{s}/">{E(t)} →</a></li>' for s, t in L) + '</ul></div></div>'
def guide_data(p):
    if p["slug"] not in GUIDE_DATA: return deeper(p)
    k = GUIDE_DATA[p["slug"]]
    if k is None:
        import factpages as _FP
        ls = [r for r in RESORTS if _FP.get(r["slug"]).get("villas")]
        return '<div class="wrap"><div class="panel" style="margin:0 0 28px"><h2>Villa sizes from official sources</h2><p>Every villa category with its size, pool and occupancy: ' + " · ".join(f'<a href="/resorts/{r["slug"]}/villas/">{E(r["name"])}</a>' for r in ls) + '.</p></div></div>'
    lab = {"transfer-times": "Maldives resort transfer-time table", "house-reef-ranking": "Maldives house reef ranking", "price-seasonality": "Maldives resort prices by season"}[k]
    return f'<div class="wrap"><div class="panel" style="margin:0 0 28px"><h2>📊 Open data: {lab}</h2><p>All {len(RESORTS)} resorts in one table, free to download and cite (CSV, CC BY 4.0): <a href="/data/{k}/">{lab} →</a></p></div></div>' + deeper(p)
import underwater as UWG
UNDER = {r["slug"] for r, _ in UWG.undersea_restaurants(RESORTS)} | {"huvafen-fushi", "kudadoo-private-island"}  # Batch 15
# ===== Batch 16: the ocean series — diving, snorkelling, surf, local islands, mantas & whale sharks =====
import ocean as OC
OCEAN_SLUGS = ["scuba-diving-maldives-guide", "best-house-reefs-maldives", "surfing-maldives-guide", "manta-rays-whale-sharks-maldives", "maldives-local-islands-guesthouses", "underwater-maldives-undersea-restaurants-spas"]
OCEAN_EMO = {"scuba-diving-maldives-guide": "🤿", "best-house-reefs-maldives": "🐠", "surfing-maldives-guide": "🏄", "manta-rays-whale-sharks-maldives": "🐋", "maldives-local-islands-guesthouses": "🏘️", "underwater-maldives-undersea-restaurants-spas": "🌊"}
OCEAN_SHORT = {"scuba-diving-maldives-guide": "Diving", "best-house-reefs-maldives": "Snorkelling & house reefs", "surfing-maldives-guide": "Surf", "manta-rays-whale-sharks-maldives": "Mantas & whale sharks", "maldives-local-islands-guesthouses": "Local islands", "underwater-maldives-undersea-restaurants-spas": "Undersea dining & spas"}
def ocean_posts(): return [p for s in OCEAN_SLUGS for p in POSTS if p["slug"] == s]
def ocean_series(cur=None, where="ocean"):
    """Numbered series navigation shown on every ocean guide, the blog index and the best/atoll pages."""
    items = "".join(f'<a class="oc{" on" if p is cur else ""}" href="/blog/{p["slug"]}/"{" aria-current=\"page\"" if p is cur else ""}><span class="ocn">{i+1}</span><span class="oce" aria-hidden="true">{OCEAN_EMO[p["slug"]]}</span><b>{E(OCEAN_SHORT[p["slug"]])}</b><small>{rtime(p)} min read</small></a>' for i, p in enumerate(ocean_posts()))
    nxt = ""
    if cur in ocean_posts():
        k = ocean_posts().index(cur); n = ocean_posts()[(k + 1) % len(ocean_posts())]
        nxt = f'<p class="ocnext">Part {k+1} of {len(ocean_posts())} · Next: <a href="/blog/{n["slug"]}/">{OCEAN_EMO[n["slug"]]} {E(n["title"])} →</a></p>'
    return f'<div class="ocean" data-where="{where}"><b>🌊 The MaldivesScore ocean series</b><p class="sub" style="margin:4px 0 12px">Six guides to the water: diving, snorkelling, surf, mantas and whale sharks, local islands and undersea dining.</p><div class="ocs">{items}</div>{nxt}</div>'
def dive_sites_table(atolls=None, cap="Named dive sites"):
    rows = [x for x in OC.DIVE if atolls is None or x[1] in atolls]
    if not rows: return ""
    one = atolls is not None and len(atolls) == 1
    return OC._tbl(cap, ["Site"] + ([] if one else ["Atoll"]) + ["Type", "Known for"], [[E(n)] + ([] if one else [f'<a href="/atolls/{aslug(a)}/">{E(a)}</a>']) + [E(t), E(k)] for n, a, t, k in rows])
def breaks_table(atolls=None, cap="Named surf breaks"):
    one = atolls is not None and len(atolls) == 1
    rows = [[E(n)] + ([] if one else [f'<a href="/atolls/{aslug(a)}/">{E(a)}</a>' if a in ATOLLS else E(a)]) + [E(d), E(lv), E(acc)] for a, lst in OC.BREAKS.items() if atolls is None or a in atolls for n, d, lv, acc in lst]
    return OC._tbl(cap, ["Break"] + ([] if one else ["Atoll"]) + ["Direction", "Level", "Access"], rows) if rows else ""
def surf_programmes():
    rows = [[f'<a href="/resorts/{sl}/">{E(BY[sl]["name"])}</a>', E(BY[sl]["atoll"]), E(", ".join(s["breaks"])), E(s["provider"]), E(s["level"])] for sl, s in OC.SURF.items() if sl in BY]
    return OC._tbl("Surf programmes at the resorts we score", ["Resort", "Atoll", "Breaks", "Run by", "Level"], rows)
def best_ocean(sl):
    """Extra panels for the surf, diving and snorkelling rankings."""
    if sl == "surf":
        return (f'<div class="panel" id="breaks"><h2>🏄 Every surf programme, side by side</h2><p class="muted" style="margin-top:-6px">Which breaks each resort reaches, who runs the surf school and who it suits — from each resort\'s own surf page.</p>{surf_programmes()}'
                f'<h3 style="margin-top:22px">The named breaks near these resorts</h3><p class="muted">Direction and level as listed by Visit Maldives and the resorts. Some breaks are reserved for one resort\'s guests (Pasta Point, Kandooma Right); Sultans is open to everybody.</p>{breaks_table()}'
                + OC.srcs(["vm_surf", "fs_surf", "ss_surf", "como_surf", "an_surf", "kv_surf", "nm_list", "sm_list"]) + '<p style="margin:0"><a class="btn btn-ghost sm" href="/blog/surfing-maldives-guide/">🏄 Read the full surf guide →</a></p></div>')
    if sl == "diving":
        ats = sorted({r["atoll"] for r in best_list(BESTS_BY["diving"])[:10]})
        return (f'<div class="panel" id="sites"><h2>🤿 Named dive sites near the top 10</h2><p class="muted" style="margin-top:-6px">Verified sites in the atolls of the resorts on this list ({", ".join(E(a) for a in ats)}). Your resort\'s dive centre decides which ones it visits.</p>{dive_sites_table(set(ats))}'
                f'<div class="ocrule"><b>⏱ Flying after diving:</b> DAN recommends at least 12 hours after one no-decompression dive and 18 hours after multi-day diving — and in the Maldives the clock runs to your <i>seaplane</i>, not just your international flight.</div>'
                + OC.srcs(["padi", "ssi", "dan", "hanifaru"]) + '<p style="margin:0"><a class="btn btn-ghost sm" href="/blog/scuba-diving-maldives-guide/">🤿 Read the full diving guide →</a> <a class="btn btn-ghost sm" href="/blog/manta-rays-whale-sharks-maldives/">🐋 Mantas & whale sharks →</a></p></div>')
    if sl == "snorkelling":
        return ('<div class="panel"><h2>🐠 Before you book a snorkelling trip</h2><ul class="ticks"><li><b>Distance to the drop-off:</b> the best reefs start 10–50 m from the beach.</li><li><b>Entry points:</b> ladders or jetties let you get in without touching coral.</li><li><b>Season:</b> December–April is usually calmest and clearest; May–November is manta season.</li><li><b>Big animals on snorkel:</b> Hanifaru Bay (Baa) is snorkel-only, and South Ari whale sharks are usually met at the surface.</li></ul>'
                '<p style="margin:0"><a class="btn btn-ghost sm" href="/blog/best-house-reefs-maldives/">🐠 Snorkelling & house reef guide →</a> <a class="btn btn-ghost sm" href="/blog/manta-rays-whale-sharks-maldives/">🐋 Mantas & whale sharks →</a></p></div>')
    return ""
def resort_water(r):
    """Resort page: what's in the water beyond the house reef — atoll dive sites, wildlife season, surf programme."""
    out = []
    sites = [x for x in OC.DIVE if x[1] == r["atoll"]]
    if sites: out.append(f'<li><b>Dive sites in {E(r["atoll"])} Atoll:</b> ' + "; ".join(f'{E(n)} ({E(k[0].lower() + k[1:])})' for n, a, t, k in sites[:3]) + '.</li>')
    if r["atoll"] == "Baa": out.append('<li><b>Mantas:</b> Hanifaru Bay, a snorkel-only Marine Protected Area, is the star of the manta season (roughly May–November).</li>')
    if r["atoll"] == "South Ari": out.append('<li><b>Whale sharks:</b> South Ari\'s outer reef is known for whale-shark encounters year-round, usually on snorkel.</li>')
    if r["atoll"] == "North Malé": out.append('<li><b>Mantas:</b> Manta Point, a cleaning station, is active roughly May–October.</li>')
    s = OC.SURF.get(r["slug"])
    if s: out.append(f'<li><b>🏄 Surf:</b> {E(s["provider"])} · breaks: {E(", ".join(s["breaks"]))}. {E(s["access"])}. {E(s["level"])}.' + (f' {E(s["extra"])}' if s["extra"] else "") + '</li>')
    elif r["atoll"] in OC.BREAKS: out.append(f'<li><b>🏄 Surf nearby:</b> {E(r["atoll"])} has named breaks ({E(", ".join(n for n, *_ in OC.BREAKS[r["atoll"]][:4]))}), but we have not confirmed a surf programme at this resort — ask before you book.</li>')
    if not out: return ""
    links = '<a href="/blog/scuba-diving-maldives-guide/">diving guide</a> · <a href="/blog/manta-rays-whale-sharks-maldives/">mantas & whale sharks</a>' + (' · <a href="/blog/surfing-maldives-guide/">surf guide</a>' if s or r["atoll"] in OC.BREAKS else "")
    return f'<div class="ocwater"><h3>🌊 Beyond the house reef</h3><ul class="ticks">{"".join(out)}</ul><p class="muted" style="margin:0">Sightings are never guaranteed. More: {links}.</p></div>'
LOCAL_BASES = {"South Malé": "Maafushi (the first and busiest guesthouse island) and Gulhi", "North Malé": "Thulusdhoo, next to the Cokes surf break", "South Ari": "Dhigurah, the classic base for whale-shark trips", "North Ari": "Ukulhas, with a house reef reachable from the beach", "Baa": "Dharavandhoo, the gateway to Hanifaru Bay in manta season"}
def atoll_ocean(a):
    """Atoll page: surf breaks and named dive sites as tables."""
    parts = []
    if a in LOCAL_BASES: parts.append(f'<div class="atollbox"><b>🏘️ On a budget? Local-island base in {E(a)}</b><p style="margin:6px 0 0">{E(LOCAL_BASES[a])}. Guesthouses on inhabited islands are cheaper, but alcohol is not sold there and swimwear is for the bikini beach — see our <a href="/blog/maldives-local-islands-guesthouses/">local islands guide</a>.</p></div>')
    if a in OC.BREAKS:
        res = [BY[sl] for sl in OC.SURF if sl in BY and BY[sl]["atoll"] == a]
        parts.append(f'<div class="panel" id="surf"><h2>🏄 Surf in {E(a)} Atoll</h2><p class="muted" style="margin-top:-6px">Swell season is roughly March/April–October, peaking June–September.' + (" Resorts here with a surf programme: " + ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in res) + "." if res else "") + f'</p>{breaks_table({a}, "Surf breaks in " + a + " Atoll")}' + OC.srcs(OC.BREAK_SRC.get(a, ["vm_surf"])) + '<p style="margin:0"><a class="btn btn-ghost sm" href="/blog/surfing-maldives-guide/">🏄 Full surf guide →</a></p></div>')
    if any(x[1] == a for x in OC.DIVE):
        parts.append(f'<div class="panel" id="divesites"><h2>🤿 Named dive sites in {E(a)} Atoll</h2>{dive_sites_table({a}, "Dive sites in " + a + " Atoll")}<p style="margin:0"><a class="btn btn-ghost sm" href="/blog/scuba-diving-maldives-guide/">🤿 Diving guide →</a> <a class="btn btn-ghost sm" href="/blog/manta-rays-whale-sharks-maldives/">🐋 Mantas & whale sharks →</a></p></div>')
    return "".join(parts)
WLAB = ["🤿 Diving", "🐠 Snorkelling", "🏄 Surf", "🐋 Mantas", "🦈 Whale sharks"]
def month_water(i):
    """Month page: in the water this month (rule-of-thumb ratings shared with the when-to-go calendar)."""
    w = OC.WATER[i]
    cells = "".join(f'<div><span>{l}</span>{dots(v)}</div>' for l, v in zip(WLAB, w))
    surfr = [BY[sl] for sl in OC.SURF if sl in BY]
    pick = (", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in surfr[:3]) if w[2] >= 4 else ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in sorted(RESORTS, key=lambda r: (-r["s"]["reef"], -r["score"]))[:3]))
    return (f'<div class="panel" id="water"><h2>🌊 In the water in {MONTHS[i][0]}</h2><p class="muted" style="margin-top:-6px">{E(OC.WATER_NOTE[i])}. Rule-of-thumb ratings out of 5; sightings are never guaranteed.</p><div class="wgrid">{cells}</div>'
            f'<p style="margin:14px 0 0"><b>{"Surf picks" if w[2] >= 4 else "Reef picks"} for {MONTHS[i][0]}:</b> {pick}.</p><p class="mchips" style="margin:12px 0 0"><a class="mchip" href="/blog/scuba-diving-maldives-guide/">🤿 Diving guide</a> <a class="mchip" href="/blog/best-house-reefs-maldives/">🐠 Snorkelling</a> <a class="mchip" href="/blog/surfing-maldives-guide/">🏄 Surf</a> <a class="mchip" href="/blog/manta-rays-whale-sharks-maldives/">🐋 Mantas & whale sharks</a> <a class="mchip" href="/when-to-go/#water">🗓️ Water calendar</a></p></div>')
def water_calendar():
    head_ = "".join(f'<th scope="col"><a href="{murl(i)}">{MONTHS[i][0][:3]}</a></th>' for i in range(12))
    rows = "".join(f'<tr><th scope="row">{l}</th>' + "".join(f'<td class="w{OC.WATER[i][k]}"><span class="sr">{OC.WATER[i][k]} of 5</span><i aria-hidden="true">{"●" * OC.WATER[i][k]}</i></td>' for i in range(12)) + '</tr>' for k, l in enumerate(WLAB))
    return (f'<h2 class="h2" style="margin-top:40px" id="water">The water calendar</h2><p class="sub">Diving, snorkelling, surf, mantas and whale sharks, month by month — rule-of-thumb ratings out of 5 from the same seasons used across the site.</p>'
            f'<div class="tscroll" tabindex="0" role="region" aria-label="Water calendar"><table class="cmptable wcal"><caption class="sr">Maldives water calendar: ratings out of 5 for diving, snorkelling, surf, mantas and whale sharks by month</caption><thead><tr><th scope="col">Activity</th>{head_}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="muted" style="font-size:14px">Diving and snorkelling: calm and visibility. Surf: for experienced surfers (learners can surf small waves year-round). Mantas: Baa and North Malé. Whale sharks: South Ari, year-round. Read the <a href="/blog/scuba-diving-maldives-guide/">diving</a>, <a href="/blog/surfing-maldives-guide/">surf</a> and <a href="/blog/manta-rays-whale-sharks-maldives/">mantas & whale sharks</a> guides.</p>')
def wild(r): return r["atoll"] in ("Baa", "South Ari") or bool(set(r["tags"]) & {"manta", "whale-shark"})
def card(r):
    dd = r["d"]
    search = " ".join([r["name"], r.get("formerly") or "", "undersea underwater glass" if r["slug"] in UNDER else "", ("surf " + " ".join(OC.SURF[r["slug"]]["breaks"])) if r["slug"] in OC.SURF else "", "new" if is_new(r) else "", r["atoll"], r["highlight"], " ".join(r["tags"]), r["best"], " ".join(x["name"] for x in dd.get("restaurants") or []), " ".join(dd.get("villas") or []), dd.get("kids_club") or ""]).lower()
    d = " ".join(f'data-{k}="{v}"' for k, v in r["s"].items())
    return f'''<article class="card" data-slug="{r['slug']}" data-atoll="{E(r['atoll'])}" data-score="{r['score']}" data-mins="{r['mins']}" data-tier="{r['tier']}" data-transfer="{E(r['transfer'])}" data-tags="{' '.join(r['tags'])}" data-adults="{1 if r['adults'] else 0}" data-kids="{1 if has_kids(r) else 0}" data-new="{1 if is_new(r) else 0}" data-under="{1 if r["slug"] in UNDER else 0}" data-wild="{1 if wild(r) else 0}" data-name="{E(r['name'])}" data-bk="{BK.get(r['slug'],{}).get('score') or 0}" {d} data-search="{E(search)}">
<a class="art" href="/resorts/{r['slug']}/">{img(r) or art(r['slug'], 'overwater' in r['tags'] or r['s']['villas']>=9)}<span class="rank">#{r['rank']}</span>{'<span class="newb" aria-label="Newly reviewed">New</span>' if is_new(r) else ''}<span class="hl">★ {E(r['highlight'])}</span><span class="ring">{ring(r['score'])}<span class="val" aria-hidden="true">{r['score']}</span></span><span class="yours" hidden></span>{bkb(r)}</a>{phbtn(r)}
<label class="cmp"><input type="checkbox" value="{r['slug']}"> Compare</label><button class="fav" data-fav="{r['slug']}" aria-pressed="false" aria-label="Save {E(r['name'])} to favourites" title="Save">♥</button>
<div class="body"><h3><a href="/resorts/{r['slug']}/">{E(r['name'])}</a></h3>{f'<p class="formerly">Formerly {E(r["formerly"])}</p>' if r.get("formerly") else ''}
<div class="meta"><span>📍 <a href="/atolls/{aslug(r['atoll'])}/">{r['atoll']} Atoll</a></span><span>{'🛩️' if 'Seaplane' in r['transfer'] else '✈️' if 'flight' in r['transfer'] else '🚤'} {r['transfer']} · ~{r['mins']} min</span><span>{TIER[r['tier']]}</span>{'<span>🔞 Adults-only</span>' if r['adults'] else ''}{f'<span>🍽️ {nrest(r)} restaurants & bars</span>' if nrest(r) >= 3 else ''}{'<span>🧒 Kids&#39; club</span>' if has_kids(r) else ''}</div>
<p class="why">{E(r['why'])}</p>{bars(r)}
<div class="facts"><div><em>🏋️</em><span>{E(r['gym'])}</span></div><div><em>🍽️</em><span>{E(r['dining'])}</span></div><div><em>👍</em><span><b>Best for:</b> {E(r['best'])}</span></div></div>
<div class="actions"><a class="btn btn-ghost" href="/resorts/{r['slug']}/">Full review</a><a class="btn btn-primary" href="{aff(r,'card')}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div></article>'''

SVG_RX = re.compile(r'<svg\b[^>]*>.*?</svg>', re.S)
THEAD_RX = re.compile(r'<thead>.*?</thead>', re.S)
def _svg_fix(m):
    t = m.group(0)
    head_ = t[:t.index(">") + 1]
    if 'role="img"' in head_ and re.search(r'<a\b|tabindex="0"', t): t = t.replace('role="img"', 'role="group"', 1)
    return t
def _thead_fix(m):
    t = m.group(0)
    t = re.sub(r'<td role="columnheader"', '<th scope="col"', t)
    t = re.sub(r'<td(\b[^>]*)>', lambda x: f'<th scope="col"{x.group(1)}>', t)
    t = t.replace("</td>", "</th>")
    t = re.sub(r'<th(\b[^>]*)></th>', lambda x: f'<th{x.group(1)}><span class="sr">Item</span></th>', t)
    return t
def a11y(content):
    "Batch 14: sitewide accessibility fixes applied to every page as it is written"
    content = SVG_RX.sub(_svg_fix, content)
    seen, k = set(), [0]
    def _uniq(m):  # the same illustration twice on a page used to repeat its gradient ids
        t = m.group(0); ids = re.findall(r'\sid="([^"]+)"', t)
        dup = [x for x in ids if x in seen]; seen.update(ids)
        if dup:
            k[0] += 1
            for x in dup: t = t.replace(f'id="{x}"', f'id="{x}-{k[0]}"').replace(f'url(#{x})', f'url(#{x}-{k[0]})')
        return t
    content = SVG_RX.sub(_uniq, content)
    content = THEAD_RX.sub(_thead_fix, content)
    content = re.sub(r'<th(\b[^>]*)></th>', lambda x: f'<th{x.group(1)}><span class="sr">Item</span></th>', content)
    content = re.sub(r'(<td\b[^>]*class="(?:[^"]* )?win(?: [^"]*)?"[^>]*>)', r'\1<span class="sr">Better: </span>', content)
    nt = content.count('<div style="overflow-x:auto"><table'); k2 = iter(range(1, nt + 1))
    content = re.sub(r'<div style="overflow-x:auto"><table', lambda m: f'<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Scrollable table{(" " + str(next(k2)) + " of " + str(nt)) if nt > 1 else ""}"><table', content)
    return content
def write(path, content):
    if path.endswith(".html") or path.endswith("/") or "." not in path.rsplit("/", 1)[-1]: content = a11y(content)
    p = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content)

CHIPS = [("overwater","🏝️ Overwater villas"),("adults","💑 Couples"),("family","👨‍👩‍👧 Families"),("reef","🐠 Top house reef"),("dining","🍽️ Best food"),("fitness","🏋️ Gym & wellness"),("allinc","🍹 All-inclusive"),("noseaplane","🚤 No seaplane"),("surf","🏄 Surf"),("value","💸 Best value"),("lux","💎 Ultra-luxury"),("kids","🧒 Kids' club"),("under","🌊 Undersea dining/spa"),("wild","🐋 Mantas & whale sharks"),("new","🆕 New reviews"),("saved","♥ Saved")]

def home_faq():
    top = RESORTS[0]; fam = max(RESORTS, key=lambda r: (r["s"]["family"], r["score"])); val = max(RESORTS, key=lambda r: (r["s"]["value"], r["score"]))
    return [
     ("What is the best resort in the Maldives?", f'On our scores it is <a href="/resorts/{top["slug"]}/">{E(top["name"])}</a> ({top["score"]}/100). But "best" depends on your trip — use the filters or the sliders above to rank by what matters to you.'),
     ("Which Maldives resort is best for families?", f'Our highest family score goes to <a href="/resorts/{fam["slug"]}/">{E(fam["name"])}</a>. See the full <a href="/best/families/">family ranking</a> and our <a href="/blog/maldives-with-kids/">Maldives with kids guide</a>.'),
     ("What is the best-value luxury resort in the Maldives?", f'For value we rate <a href="/resorts/{val["slug"]}/">{E(val["name"])}</a> highly. Browse the <a href="/best/value/">best-value ranking</a>.'),
     ("Which Maldives resort is best for diving and marine life?", f'Our <a href="/best/diving/">diving & marine life ranking</a> weighs house reefs, dive focus and atolls known for mantas (Baa) and whale sharks (South Ari). Right now the #1 is <a href="/resorts/{best_top(BESTS_BY["diving"])["slug"]}/">{E(best_top(BESTS_BY["diving"])["name"])}</a>.'),
     ("When is surf season in the Maldives?", 'Roughly March/April to October, peaking June to September; learners can surf small waves year-round. Five resorts we score run surf programmes: ' + ", ".join(f'<a href="/resorts/{sl}/">{E(BY[sl]["name"])}</a>' for sl in OC.SURF if sl in BY) + '. See the <a href="/blog/surfing-maldives-guide/">surf guide</a>.'),
     ("Where can you swim with mantas and whale sharks?", 'Mantas: Baa Atoll (Hanifaru Bay, snorkel-only) and North Malé\'s Manta Point, roughly May–November. Whale sharks: South Ari, year-round. Read <a href="/blog/manta-rays-whale-sharks-maldives/">mantas & whale sharks</a>.'),
     ("Can I stay on a local island instead of a resort?", 'Yes — guesthouses on inhabited islands have been allowed since 2009 and are much cheaper, but alcohol is not sold there and swimwear is only for the designated bikini beach. See our <a href="/blog/maldives-local-islands-guesthouses/">local islands guide</a>.'),
     ("Which Maldives resorts have an underwater restaurant?", "Of the resorts we score: " + ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a> ({E(x["name"])})' for r, x in UWG.undersea_restaurants(RESORTS)) + '. Huvafen Fushi also has an underwater spa treatment room. Our <a href="/blog/underwater-maldives-undersea-restaurants-spas/">underwater Maldives guide</a> compares them.'),
     ("Which resort has the best overwater villas?", f'See the <a href="/best/overwater/">overwater villas ranking</a> — only resorts with verified water-villa categories qualify. The current #1 is <a href="/resorts/{best_top(BESTS_BY["overwater"])["slug"]}/">{E(best_top(BESTS_BY["overwater"])["name"])}</a>.'),
     ("Which Maldives resorts are closest to the airport?", "On our list the shortest transfers are " + ", ".join(f'<a href="/resorts/{x["slug"]}/">{E(x["name"])}</a> (~{x["mins"]} min by {x["transfer"].lower()})' for x in sorted([x for x in RESORTS if not any(t in x["transfer"] for t in ["Seaplane","flight"])], key=lambda x: (x["mins"], -x["score"]))[:4]) + '. See all of them in our <a href="/blog/maldives-resorts-near-male-airport/">resorts near Malé airport guide</a>.'),
     ("Seaplane or speedboat?", 'Speedboat resorts near Malé are quicker and work for late arrivals; seaplanes reach the outer atolls but only fly in daylight. Read <a href="/blog/seaplane-vs-speedboat/">seaplane vs speedboat</a> and the <a href="/blog/maldives-seaplane-guide/">seaplane rules</a> (20 kg + 5 kg luggage, land by 15:30).'),
     ("What do I need to know about Malé airport?", 'Velana International Airport has a new international terminal (T1, opened July 2025), a domestic terminal (T2) and the Noovilu seaplane terminal. File the free IMUGA traveller declaration within 96 hours before arrival, and don\'t bring alcohol. Our <a href="/blog/maldives-airport-guide/">airport guide</a> covers lounges, SIM cards, the ferry to Malé and late arrivals.'),
     ("When can I see mantas and whale sharks?", 'Mantas are seen all year but move with the monsoon: west sides of the atolls December–April, east sides May–November, when Hanifaru Bay in Baa hosts mass feeding (snorkelling only). Whale sharks stay in South Ari all year, most numerous August–November. See the <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a>.'),
     ("When is the best time to visit the Maldives?", 'December to April is the dry season; May to November is wetter but cheaper, with manta season in Baa. See the <a href="/when-to-go/">month-by-month planner</a> and the official <a href="/blog/maldives-weather-by-month/">temperature, rain and sea-temperature normals by month</a>.'),
     ("Maldives or Seychelles, Mauritius, Bora Bora or Bali?", 'The Maldives is the pick for one-island resorts, overwater villas and reefs; the Seychelles and Mauritius suit island-hopping and road trips, Bora Bora is the long-haul overwater classic and Bali is about culture and food. Islands, entry rules, taxes and seasons side by side: <a href="/blog/maldives-vs-seychelles-mauritius-bora-bora-bali/">Maldives vs the rest</a>.'),
     ("Can I stay on a local island instead of a resort?", 'Yes. Guesthouses on inhabited islands such as Maafushi, Thulusdhoo, Ukulhas and Dhigurah cost far less than resorts, but alcohol is not sold and modest dress is expected away from the bikini beach. Sixteen islands compared, with dated prices: <a href="/blog/maldives-local-islands-island-by-island/">local islands, island by island</a> and <a href="/blog/maldives-budget-guesthouses-cheapest-resorts/">guesthouse prices</a>.'),
     ("Are the Maldives reefs still healthy?", 'Reefs bleached in 1998, 2016 and 2024; damage in 2024 varied a lot by atoll and reefs have recovered before. Read our sourced <a href="/blog/maldives-climate-change-reef-health/">climate change and reef health guide</a>.'),
     ("Which Maldives resorts do guests rate highest?", f'See our <a href="/best/guest-favourites/">guest favourites ranking</a>: Booking.com guest scores for the resorts we cover, with at least 30 reviews each. Right now the top one is <a href="/resorts/{best_lists()["guest-favourites"][0]["slug"]}/">{E(best_lists()["guest-favourites"][0]["name"])}</a> ({bkline_txt(best_lists()["guest-favourites"][0])}).'),
     ("Why is your score different from the Booking.com score?", 'Booking.com guest scores show how happy past guests were. The MaldivesScore compares resorts on seven fixed criteria — villas, house reef, dining, gym, service, value and families. We show both, side by side, and explain the gap on our <a href="/methodology/#guest-vs-ours">methodology page</a>.'),
     ("How much does a Maldives resort cost?", 'Prices change daily, so we group resorts into three price bands ($$$, $$$$, $$$$$) and publish a dated Booking.com snapshot of what every resort cost for a February, May and August stay: see <a href="/data/price-seasonality/">resort prices by season</a> and <a href="/blog/maldives-trip-cost/">what a whole trip costs</a>. If a price is shown before tax, add a 10% service charge, 17% T-GST and a green tax of US$12 per guest per night: together roughly a third. Try the <a href="/blog/maldives-on-a-budget/#cost">true-cost calculator</a> and the <a href="/best/value/">best-value ranking</a>.'),
     ("Are MaldivesScore rankings sponsored?", 'No. Resorts cannot pay for a placement or a score. We may earn a commission on bookings, which never affects scores — see <a href="/methodology/">how we score</a>.'),
    ]

INTENTS = [("honeymoon","adults","💑 Honeymoon"),("families","family","👨‍👩‍👧 Families"),("snorkelling","reef","🐠 Snorkelling"),("value","value","💸 Value"),("no-seaplane","noseaplane","🚤 No seaplane"),("all-inclusive","allinc","🍹 All-inclusive")]
def phx(n):
    """photo hero for index-type pages: the n-th resort that has Booking.com photos"""
    r = [x for x in RESORTS if photo(x, 0)][n]
    return f' phero" style="--bg:url(\'{photo(r, 0)}\')" data-credit="Photo: {E(r["name"])} · Booking.com'
def hpre(r):
    p = photo(r, 0) if r else None
    return f'<link rel="preload" as="image" href="{p}" fetchpriority="high">' if p else ""
def phero(r, who=""):
    p = photo(r, 0) if r else None
    return (f' phero" style="--bg:url(\'{p}\')', f'<span class="phc">Photo: {E(r["name"])} · Booking.com</span>') if p else ('"', "")
HOWRANK = {
 "honeymoon": [("Villas", "×2"), ("Service", "×2"), ("Dining", "×1"), ("Romance or adults-only", "required, else penalty")],
 "families": [("Families", "×3"), ("Service", "×1"), ("Value", "×1")],
 "snorkelling": [("Reef & snorkel", "×3"), ("Value", "×1")],
 "gym-wellness": [("Gym & wellness", "×3"), ("Service", "×1")],
 "food": [("Dining", "×3"), ("Service", "×1")],
 "value": [("Value", "×3"), ("Overall score", "tie-breaker")],
 "all-inclusive": [("All-inclusive plan", "required"), ("Overall score", "ranks the rest")],
 "no-seaplane": [("Speedboat transfer", "required"), ("Overall score", "×1"), ("Transfer time", "shorter wins")],
 "surf": [("Surf break access", "required"), ("Overall score", "ranks the rest")],
 "overwater": [("Water villas", "required (verified villa list)"), ("Villas", "×2"), ("Service", "×1"), ("Signature overwater concept", "small bonus")],
 "diving": [("Reef & snorkel", "×3"), ("Dive / marine-life focus", "bonus"), ("Baa or South Ari (mantas, whale sharks)", "bonus"), ("Overall score", "tie-breaker")],
 "ultra-luxury": [("$$$$$ price level", "required"), ("Villas", "×1"), ("Service", "×1"), ("Dining", "×1"), ("Overall score", "tie-breaker")],
 "guest-favourites": [("Booking.com guest score", "ranks the list"), ("30+ reviews", "required"), ("More reviews", "tie-breaker"), ("MaldivesScore", "shown, not used")],
}
REQ = {"all-inclusive": lambda r: "all-inclusive" in r["tags"], "no-seaplane": lambda r: not any(x in r["transfer"] for x in ["Seaplane","flight"]), "surf": lambda r: "surf" in r["tags"], "overwater": has_water, "ultra-luxury": lambda r: r["tier"] == 5, "guest-favourites": lambda r: bool(bkd(r)) and BK[r["slug"]]["reviews"] >= 30}
def best_list(b):
    q = REQ.get(b["slug"], lambda r: True)
    return sorted([r for r in RESORTS if q(r)], key=lambda r: -b["key"](r))
def best_top(b): return best_list(b)[0]
def best_card(b):
    t = best_top(b)
    return f'<a class="post" href="/best/{b["slug"]}/"><div class="ph">{img(t, 0, "pimg") or art(b["slug"])}</div><div class="t"><h3>{b["emoji"]} {b["title"]}</h3><p>{b["desc"]}</p><p class="toppick">#1: <b>{E(t["name"])}</b> · {t["score"]}</p></div></a>'
def search_index():
    out = [dict(t=r["name"], u=f"/resorts/{r['slug']}/", k="New review" if is_new(r) else "Resort", m=f"{r['atoll']} Atoll · {r['score']}/100" + (f" · formerly {r['formerly']}" if r.get("formerly") else ""), p=photo(r, 0) or "", a=aff(r, "search"), x=f"{r['transfer']} ~{r['mins']} min · {TIER[r['tier']]}" + (" · adults only" if r["adults"] else "") + (f" · guests {bkd(r)['score']}" if bkd(r) else ""), r=r["slug"], s=" ".join([r["transfer"], TIER_WORDS[r["tier"]], "adults only adult couples" if r["adults"] else "", "kids club children family" if has_kids(r) else "", "overwater water villa" if has_water(r) else "", "all inclusive" if "all-inclusive" in r["tags"] else "", r["name"], r.get("formerly") or "", "undersea underwater glass" if r["slug"] in UNDER else "", ("surf surfing " + " ".join(OC.SURF[r["slug"]]["breaks"])) if r["slug"] in OC.SURF else "", "new review added " + added_txt(r) if is_new(r) else "", (r["d"].get("kids_club") or ""), r["atoll"], r["highlight"], " ".join(r["tags"]), " ".join(x["name"] for x in r["d"].get("restaurants") or []), " ".join(r["d"].get("villas") or [])]).lower()) for r in RESORTS]
    for r in RESORTS:  # Batch 17: restaurants and kids' clubs are searchable and open the right section of the review
        for x in r["d"].get("restaurants") or []:
            out.append(dict(t=x["name"], u=f"/resorts/{r['slug']}/#dining", k="Restaurant", m=f"{x.get('style') or 'Restaurant'} · at {r['name']}", p="", s=f"{x['name']} {x.get('style') or ''} restaurant bar dining {r['name']} {r['atoll']}".lower()))
        if r["d"].get("kids_club"):
            out.append(dict(t=r["d"]["kids_club"].split(";")[0][:60], u=f"/resorts/{r['slug']}/#families", k="Kids' club", m=f"at {r['name']} · family score {r['s']['family']}/10", p="", s=f"{r['d']['kids_club']} kids club children family {r['name']}".lower()))
    out += [dict(t=f"{a} Atoll", u=f"/atolls/{aslug(a)}/", k="Atoll", m=f"{sum(1 for r in RESORTS if r['atoll']==a)} resorts · {ATOLL_FACTS[a][1]}", p=photo(alist(a)[0], 0) or "", s=" ".join([a, "atoll", ATOLL_INFO.get(a,(0,0,""))[2], *ATOLL_FACTS[a], REGION[a], " ".join(sorted(atags(a))), " ".join(n for n, *_ in OC.BREAKS.get(a, [])), " ".join(x[0] for x in OC.DIVE if x[1] == a), "dive diving" if any(x[1] == a for x in OC.DIVE) else ""]).lower()) for a in ATOLLS]
    out += [dict(t=n, u=f"/atolls/{aslug(a)}/#divesites", k="Dive site", m=f"{a} Atoll · {k}", p="", s=f"{n} {a} dive site diving {t} {k}".lower()) for n, a, t, k in OC.DIVE if a in ATOLLS]
    out += [dict(t=f"{n} (surf break)", u=f"/atolls/{aslug(a)}/#surf" if a in ATOLLS else "/blog/surfing-maldives-guide/", k="Surf break", m=f"{a} · {d} · {lv}", p="", s=f"{n} {a} surf break surfing wave {d} {lv} {acc}".lower()) for a, lst in OC.BREAKS.items() for n, d, lv, acc in lst]
    out += [dict(t=f"Best for {b['title'].lower()}", u=f"/best/{b['slug']}/", k="Ranking", m=b["desc"], p="", s=(b["title"] + " best " + b["desc"]).lower()) for b in BESTS]
    out += [dict(t=p["title"], u=f"/blog/{p['slug']}/", k="Guide", m=p["cat"], p="", s=(p["title"] + " " + p["desc"] + " " + p["cat"]).lower()) for p in POSTS]
    for p in POSTS:
        for t in re.findall(r"<h2>(.*?)</h2>", p["body"](RESORTS)):
            tt = re.sub(r"^\d+\.\s*", "", re.sub("<[^>]+>", "", t))
            out.append(dict(t=tt, u=f"/blog/{p['slug']}/#{gid(t)}", k="Guide section", m=p["title"], p="", s=(tt + " " + p["title"]).lower()))
        for q, _ in p.get("faq") or []:
            out.append(dict(t=q, u=f"/blog/{p['slug']}/#faq", k="Guide FAQ", m=p["title"], p="", s=(q + " " + p["title"]).lower()))
    out += [dict(t=f"{a['name']} vs {b['name']}", u=f"/vs/{k}/", k="Head-to-head", m=f"{a['score']} vs {b['score']} · {closeness(abs(a['score']-b['score']))[0]}", p="", s=f"{a['name']} vs {b['name']} versus compare {a.get('formerly') or ''} {b.get('formerly') or ''}".lower()) for k, (a, b) in vs_pairs().items()]
    out += [dict(t=f"The Maldives in {MONTHS[i][0]}", u=murl(i), k="Month", m=f"{MONTHS[i][1]} · {CLIM[i][0]:.0f}°C · {CLIM[i][2]:.0f} mm rain · prices {MONTHS[i][2].lower()} · {moverall(i)}/100", p=photo(mbest(i,1)[0][0], 0) or "", s=f"{MONTHS[i][0]} {MONTHS[i][0][:3]} maldives weather rain temperature month {MONTHS[i][1]} {MONTHS[i][2]} {MLIFE[i]} holidays".lower()) for i in range(12)]
    out += [dict(t="When to go: month by month", u="/when-to-go/", k="Planner", m="Weather, prices, marine life", p="", s="when to go month weather season monsoon rain prices manta whale shark"), dict(t="Your shortlist", u="/shortlist/", k="Tool", m="Saved resorts, share and check prices", p="", s="shortlist saved favourites hearts my list share"), dict(t="True-cost calculator: taxes & green tax", u="/blog/maldives-on-a-budget/#cost", k="Tool", m="Service charge, 17% T-GST, US$12 green tax", p="", s="calculator cost price taxes tax tgst gst green tax service charge total budget how much"), dict(t="Compare resorts side by side", u="/compare/", k="Tool", m="Up to four resorts", p="", s="compare side by side vs")]
    out += [dict(t="Accessibility statement", u="/accessibility/", k="Site", m="WCAG 2.2 AA target, how we test, known limits", p="", s="accessibility a11y screen reader keyboard wcag contrast"),
            dict(t="How we score", u="/methodology/", k="Site", m="Weights, sources and the public update log", p="", s="methodology how we score weights update log corrections changes"),
            dict(t="Every resort's sub-scores", u="/methodology/#allscores", k="Site", m="All resorts × 7 sub-scores, searchable", p="", s="all scores table sub-scores subscores villas reef dining gym service value family every resort")]
    for x in out:  # Batch 17: dedupe keywords (smaller index, faster matching)
        x["s"] = " ".join(dict.fromkeys(re.sub(r"[^\w\s&'+-]", " ", x["s"]).split()))
    return out

def home():
    global HOME_FAQ
    HOME_FAQ = home_faq()
    wsl = "".join(f'<label><span>{LABELS[k]} <output>{round(w*50)}</output></span><input type="range" min="0" max="10" value="{round(w*50)}" data-w="{k}" aria-label="Weight for {LABELS[k]}"></label>' for k, w in WEIGHTS.items())
    top = RESORTS[:3]
    medals=["🥇","🥈","🥉"]
    strip = "".join(f'''<div class="t3"><a class="t3i" href="/resorts/{r['slug']}/" tabindex="-1" aria-hidden="true">{img(r, 0, "ph", eager=True) or art(r['slug'])}</a><div class="t3b"><span class="medal">{medals[i]} #{r['rank']}</span><a href="/resorts/{r['slug']}/"><b>{E(r['name'])}</b></a><span>{r['score']}/100 · {r['atoll']}</span><a class="btn btn-primary sm" href="{aff(r,'hero-top3')}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>''' for i,r in enumerate(top))
    allc = "".join(card(r) for r in RESORTS)
    chips = "".join(f'<button type="button" class="chip" data-f="{k}" aria-pressed="false">{t} <span class="cn"></span></button>' for k, t in CHIPS)
    intents = "".join(f'<a class="ichip" href="/?f={f}#resorts" data-intent="{f}">{t}</a>' for _, f, t in INTENTS)
    atopts = "".join(f'<option value="{E(a)}">{E(a)}</option>' for a in ATOLLS)
    how = "".join(f'<div><b>{int(w*100)}%</b><br>{LABELS[k]}</div>' for k, w in WEIGHTS.items())
    posts = "".join(post_card(p) for p in POSTS[:3])
    mi = datetime.date.today().month - 1
    mp = month_picks()[mi]
    gf = best_lists()["guest-favourites"][:6]
    gfav = "".join(f'<a class="gfc" href="/resorts/{r["slug"]}/"><div class="gfi">{img(r, 1, "ph") or img(r, 0, "ph")}<span class="gfs"><b>{bkd(r)["score"]:.1f}</b> guests</span></div><div class="gft"><b>{E(r["name"])}</b><span>{bkd(r)["reviews"]:,} Booking.com reviews · MaldivesScore {r["score"]}</span></div></a>' for r in gf if bkd(r))
    guest_mod = f'<section><div class="wrap fade"><p class="kicker">Guest favourites</p><h2 class="h2">What guests rate highest</h2><p class="sub">The top Booking.com guest scores among the resorts we cover (30+ reviews only) — shown next to our own score, never mixed into it. <a href="/best/guest-favourites/">Full guest ranking →</a></p><div class="gfav">{gfav}</div><p class="srcs">Guest scores and photos: Booking.com.</p></div></section>'
    month_mod = f'''<section style="background:#fff"><div class="wrap fade"><p class="kicker">Travelling soon?</p><h2 class="h2">Going in {MONTHS[mi][0]}? Where to stay</h2><p class="sub">{E(MONTHS[mi][3])} Season: <b>{MONTHS[mi][1]}</b> · prices: <b>{MONTHS[mi][2]}</b>. <a href="{murl(mi)}">The full {MONTHS[mi][0]} guide: weather, holidays and the 8 best resorts →</a> · <a href="/when-to-go/">all 12 months</a></p><div class="minis">{"".join(f'<div class="mini"><a href="/resorts/{x["s"]}/" tabindex="-1" aria-hidden="true">{f'<img class="mph" src="{x["ph"]}" alt="" width="92" height="76" loading="lazy" referrerpolicy="no-referrer">' if x["ph"] else ""}</a><div><small class="why">{E(x["why"])}</small><a href="/resorts/{x["s"]}/"><b>{E(x["n"])}</b></a><span>MaldivesScore {x["sc"]}/100</span><a class="btn btn-primary sm" href="{x["u"].replace("maldivesscore-month","maldivesscore-home-month")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>' for x in mp)}</div><p class="kicker" style="margin-top:18px">Plan by month — our month score out of 100</p>{mstrip_nav(mi)}</div></section>'''
    new_mod = f'<section style="background:#fff"><div class="wrap fade"><p class="kicker">Just added</p><h2 class="h2">{len(NEWR)} new resort reviews</h2><p class="sub">Added {added_txt(NEWR[0])}: every one with verified villa types, restaurants by name, kids&#39; club, house reef and transfer facts — and scored on the same seven criteria as the rest.</p>{newgrid(where="home-new")}<p style="margin-top:14px"><a class="btn btn-ghost" href="/?q=new#resorts">Show them in the ranking →</a></p></div></section>' if NEWR else ""
    atl = "".join(f'<a class="achip" href="/atolls/{aslug(a)}/"><b>{E(a)}</b><span>{sum(1 for r in RESORTS if r["atoll"]==a)} resorts · top {max(r["score"] for r in RESORTS if r["atoll"]==a)}</span></a>' for a in ATOLLS)
    atoll_mod = f'''<section><div class="wrap fade"><p class="kicker">Atolls</p><h2 class="h2">Where in the Maldives?</h2><p class="sub">Your atoll decides the transfer, the marine life and the budget. Tap one to see every resort we score there.</p><div class="agrid sm">{atoll_map()}<div>{amap_info("baa")}<div class="achips" style="margin-top:16px">{atl}</div><p style="margin-top:16px"><a class="btn btn-ghost" href="/atolls/">Atoll guide →</a> <a class="btn btn-ghost" href="/blog/maldives-atolls-explained/">The atolls explained</a></p></div></div></div></section>'''
    ld = {"@context":"https://schema.org","@type":"ItemList","name":f"Best Maldives resorts {YEAR}","itemListElement":[{"@type":"ListItem","position":r["rank"],"url":f"{SITE}/resorts/{r['slug']}/","name":r["name"]} for r in RESORTS]}
    fld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub("<[^>]+>","",a)}} for q,a in HOME_FAQ]}
    site_ld = {"@context":"https://schema.org","@type":"WebSite","name":"MaldivesScore","url":SITE+"/","potentialAction":{"@type":"SearchAction","target":SITE+"/search/?q={search_term_string}","query-input":"required name=search_term_string"}}
    pre = f'<link rel="preload" as="image" href="{photo(RESORTS[0],0)}" fetchpriority="high">' if photo(RESORTS[0],0) else ""
    return head(f"Best Maldives Resorts {YEAR} — Ranked & Scored | MaldivesScore", f"Every top Maldives resort scored out of 100 on villas, house reef, dining, gym, service, value and families. Find your perfect island in 60 seconds.", "/", ldtag([ld, fld, site_ld]) + ldtag({"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "MaldivesScore", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/assets/icon-512.png", "width": 512, "height": 512}, "description": "Independent, data-driven ranking of Maldives resorts.", "publishingPrinciples": SITE + "/editorial-standards/", "correctionsPolicy": SITE + "/corrections/"}) + pre) + f'''
<section class="hero"><div class="wrap hgrid"><div><span class="pill">🏆 Updated {datetime.date.today().strftime('%B %Y')} · {len(RESORTS)} resorts scored · 0 paid placements</span>
<h1>The Maldives, <em>scored.</em> Find your island in 60 seconds.</h1>
<p class="lead">Independent scores out of 100 for {len(RESORTS)} top Maldives resorts — villas, house reef, food, gym, service, value and families. No sponsored rankings. Ever.</p>
<form class="searchbar" id="heroSearch" role="search" autocomplete="off"><div class="sbox"><input class="q" id="heroQ" placeholder="Search a resort, atoll or vibe — e.g. ‘Baa’, ‘surf’, ‘undersea’" aria-label="Search resorts, atolls and guides" role="combobox" aria-expanded="false" aria-controls="sugg" aria-autocomplete="list"><ul class="sugg" id="sugg" role="listbox" hidden></ul></div><button class="btn btn-primary">Search</button></form>
<div class="intents" aria-label="Popular shortcuts">{intents}</div>
<div class="ctas"><a class="btn btn-lagoon" href="#quiz" data-quiz>✨ Take the 4-question quiz</a><a class="btn btn-ghost" href="#resorts">See the full ranking</a></div></div>
<div class="hcard" aria-hidden="true"><div class="hart">{img(RESORTS[0], 0, "ph", eager=True) or art('hero-maldives', True)}</div><div class="hrow"><div><small>This week's #1</small><b class="serif">{E(RESORTS[0]['name'])}</b><span>★ {E(RESORTS[0]['highlight'])}</span></div><span class="ring" style="position:relative;top:0;right:0">{ring(RESORTS[0]['score'],62,6,'#17c3b2','#e9efef').replace('rgba(6,42,61,.55)','#fff')}<span class="val" style="color:var(--navy)">{RESORTS[0]['score']}</span></span></div>{bars(RESORTS[0])}</div></div>
<div class="wrap"><div class="top3" aria-label="Top 3 resorts right now"><p class="t3h">🏆 Top 3 right now</p>{strip}</div></div>
<svg class="wave" viewBox="0 0 1440 90" preserveAspectRatio="none"><path d="M0 40 C 240 90 480 0 720 40 S 1200 80 1440 30 V90 H0z" fill="#f7f2ea"/></svg></section>
<section id="resorts"><div class="wrap"><p class="kicker">The ranking</p><h2 class="h2">All {len(RESORTS)} resorts, scored</h2><p class="sub">Filter by what matters to you — results update instantly. Tick “Compare” on up to three to see them side by side.</p>
<div class="filters">{chips}</div>
<div class="toolbar" id="toolbar"><span class="count" id="count" aria-live="polite">{len(RESORTS)} resorts</span><input class="q" placeholder="Search…" aria-label="Search the ranking"><button type="button" class="btn btn-ghost fbtn" id="fbtn" aria-expanded="false" aria-controls="tsel">⚙️ Filters & sort <span id="fbn"></span></button>
<div class="tsel" id="tsel"><div class="tselh"><b>Filters & sort</b><button type="button" class="x" id="tselx" aria-label="Close filters">×</button></div><label>Atoll <select id="fAtoll"><option value="">All</option>{atopts}</select></label><label>Price <select id="fTier"><option value="">Any</option><option value="3">$$$ Mid-range</option><option value="4">$$$$ Luxury</option><option value="5">$$$$$ Ultra-luxury</option></select></label><label>Transfer <select id="fMins"><option value="">Any</option><option value="20">≤ 20 min</option><option value="30">≤ 30 min</option><option value="45">≤ 45 min</option></select></label><label>Sort <select id="sort"><option value="score">Overall score</option><option value="custom">Your weights</option><option value="villas">Villas</option><option value="reef">House reef</option><option value="dining">Dining</option><option value="fitness">Gym & wellness</option><option value="family">Families</option><option value="value">Value</option><option value="bk">Booking.com guest score</option><option value="mins">Shortest transfer</option><option value="price">Price (low → high)</option></select></label><button type="button" class="btn btn-primary tselgo" id="tselgo">Show results</button></div>
<div class="vtog" role="group" aria-label="View"><button type="button" data-view="grid" aria-pressed="true" title="Card view">▦</button><button type="button" data-view="list" aria-pressed="false" title="Compact list view">☰</button></div><button type="button" class="btn btn-ghost clearf" id="clearF" hidden>Clear filters ✕</button></div>
<div class="apills" id="apills" aria-live="polite"></div>
<details class="wpanel" id="wpanel"><summary>⚖️ <b>Rank by what matters to you</b> <span>— set your own weights and the ranking re-sorts instantly</span></summary><div class="wgrid">{wsl}</div><p class="wnote">Cards now show <b>your score</b> alongside the MaldivesScore. <button type="button" class="btn btn-ghost clearf" id="wreset">Reset weights</button></p></details>
<div class="recent" id="recent" hidden></div><div class="qbanner" id="qbanner" hidden></div><div class="grid" id="grid">{allc}</div><p class="more" id="morew" hidden><button type="button" class="btn btn-ghost" id="more">Show all {len(RESORTS)} resorts ↓</button></p><div class="empty" id="empty" style="display:none"><p>No resort matches all those filters. 🌴</p><div id="esugg"></div></div></div></section>
{new_mod}
<section><div class="wrap fade"><p class="kicker">Can't decide?</p><h2 class="h2">Settle it head to head</h2><p class="sub">The closest match-ups on our scores — each page gives a bottom line, score-by-score bars and a “pick this if” verdict. Or pick any three in the <a href="/compare/">compare tool</a>.</p><div class="vspop">{"".join(vs_tile(k, a, b, "home-vs") for k, (a, b) in vs_close(6))}</div><p style="margin-top:14px"><a class="btn btn-ghost" href="/vs/">All {len(vs_pairs())} head-to-heads →</a></p></div></section>
{month_mod}
{value_module()}
{guest_mod}
<section><div class="wrap fade"><p class="kicker">Plan it properly</p><h2 class="h2">The planning series</h2><p class="sub">Four long-form guides that answer the big questions — honeymoon, kids, budget and all-inclusive — with every tax, trade-off and resort pick explained.</p>{pillar_cards("home")}<h2 class="h2" style="margin-top:44px">Into the water</h2><p class="sub">Diving, snorkelling, surf, mantas and whale sharks, local islands and undersea dining — the ocean series.</p>{ocean_series(where="home")}</div></section>
<section><div class="wrap fade"><p class="kicker">Best for…</p><h2 class="h2">Shortcuts to your perfect trip</h2><div class="posts">{"".join(best_card(b) for b in BESTS)}</div></div></section>
{atoll_mod}
<section style="background:#fff"><div class="wrap fade"><p class="kicker">How we score</p><h2 class="h2">One number you can trust</h2><p class="sub">Every resort gets seven sub-scores from 0–10. The overall MaldivesScore is a weighted average. Same method for every island — read the <a href="/methodology/">full methodology</a>.</p><div class="how">{how}</div><ul class="trust"><li>✓ Resorts can't pay for a place or a score</li><li>✓ Facts checked against official sources — {sum(nrest(r) for r in RESORTS)} restaurants listed by name</li><li>✓ Guest scores from Booking.com shown separately from ours</li><li>✓ Updated {datetime.date.today().strftime('%B %Y')}</li></ul></div></section>
<section><div class="wrap fade"><p class="kicker">FAQ</p><h2 class="h2">Quick answers</h2><div class="panel faq">{"".join(f"<details><summary>{E(q)}</summary><p>{a}</p></details>" for q,a in HOME_FAQ)}</div></div></section>
<section style="background:#fff"><div class="wrap fade"><p class="kicker">Guides</p><h2 class="h2">Plan it like an insider</h2><div class="posts">{posts}</div><p style="margin-top:24px"><a class="btn btn-ghost" href="/blog/">All {len(POSTS)} guides →</a></p></div></section>
<section class="newsband"><div class="wrap"><div><h2 class="serif">Follow every score change</h2><p>New resorts, re-scored islands and new guides land in our RSS feed and the public update log — no email needed, no spam, nothing to unsubscribe from.</p></div><div class="followb"><a class="btn btn-lagoon" href="/blog/feed.xml">📰 Follow the RSS feed</a><a class="btn btn-ghost" href="/methodology/#updates">🛠 See the update log</a></div></div></section>
''' + foot()

BESTS = [
 dict(slug="honeymoon", emoji="💑", title="Honeymoon", desc="Overwater romance, privacy and sunsets.", key=lambda r: r["s"]["villas"]*2+r["s"]["service"]*2+r["s"]["dining"]-(0 if ("romance" in r["tags"] or r["adults"]) else 6)),
 dict(slug="families", emoji="👨‍👩‍👧", title="Families", desc="Kids' clubs, space and easy logistics.", key=lambda r: r["s"]["family"]*3+r["s"]["service"]+r["s"]["value"]),
 dict(slug="snorkelling", emoji="🐠", title="Snorkelling & house reefs", desc="Step off the beach into the reef.", key=lambda r: r["s"]["reef"]*3+r["s"]["value"]),
 dict(slug="gym-wellness", emoji="🏋️", title="Gym & wellness", desc="Train, recover and reset.", key=lambda r: r["s"]["fitness"]*3+r["s"]["service"]),
 dict(slug="food", emoji="🍽️", title="Food lovers", desc="Undersea restaurants and world-class chefs.", key=lambda r: r["s"]["dining"]*3+r["s"]["service"]),
 dict(slug="value", emoji="💸", title="Best value", desc="Maximum Maldives for your money.", key=lambda r: r["s"]["value"]*3+r["score"]/10),
 dict(slug="all-inclusive", emoji="🍹", title="All-inclusive", desc="Everything included, no bill shock.", key=lambda r: (20 if "all-inclusive" in r["tags"] else 0)+r["score"]/10),
 dict(slug="no-seaplane", emoji="🚤", title="Short transfer (no seaplane)", desc="On your sunlounger within the hour.", key=lambda r: (20 if not any(x in r["transfer"] for x in ["Seaplane","flight"]) else 0)+r["score"]/10-r["mins"]/20),
 dict(slug="surf", emoji="🏄", title="Surf", desc="Breaks on your doorstep.", key=lambda r: (20 if "surf" in r["tags"] else 0)+r["score"]/10),
 dict(slug="overwater", emoji="🏝️", title="Overwater villas", desc="The best water villas, slides, pools and lagoon decks.", key=lambda r: (20 if has_water(r) else 0)+r["s"]["villas"]*2+r["s"]["service"]+(1 if "overwater" in r["tags"] else 0)),
 dict(slug="diving", emoji="🤿", title="Diving & marine life", desc="Mantas, whale sharks, reefs and dive-site access.", key=lambda r: r["s"]["reef"]*3+(6 if set(r["tags"]) & {"diving","marine","manta","whale-shark"} else 0)+(4 if r["atoll"] in ("Baa","South Ari") else 0)+r["score"]/20),
 dict(slug="ultra-luxury", emoji="💎", title="Ultra-luxury", desc="Once-in-a-lifetime splurges where nothing is compromised.", key=lambda r: (20 if r["tier"] == 5 else 0)+r["s"]["villas"]+r["s"]["service"]+r["s"]["dining"]+r["score"]/20),
 dict(slug="guest-favourites", emoji="⭐", title="Guest favourites", desc="The highest Booking.com guest scores (30+ reviews).", key=lambda r: (BK[r["slug"]]["score"]*10 + min(BK[r["slug"]]["reviews"], 2000)/2000) if bkd(r) and BK[r["slug"]]["reviews"] >= 30 else -100 + r["score"]/100),
]

BESTS_BY = {b["slug"]: b for b in BESTS}
FOCUS = {"overwater":"villas","diving":"reef","ultra-luxury":"service","honeymoon":"villas","families":"family","snorkelling":"reef","gym-wellness":"fitness","food":"dining","value":"value"}
def reason(b, r):
    d = r["d"]; sl = b["slug"]
    if sl == "families" and d.get("kids_club"): return d["kids_club"] + "."
    if sl == "snorkelling" and d.get("house_reef"): return d["house_reef"]
    if sl == "food" and d.get("restaurants"): return f"{nrest(r)} venues incl. " + ", ".join(x["name"] for x in d["restaurants"][:3]) + "."
    if sl == "gym-wellness" and d.get("spa_gym"): return d["spa_gym"]
    if sl == "honeymoon" and d.get("villas"): return "Villas: " + ", ".join(d["villas"][:3]) + "."
    if sl == "overwater" and water_villas(r): return "Water villas: " + ", ".join(water_villas(r)[:3]) + "."
    if sl == "diving" and d.get("house_reef"): return d["house_reef"]
    if sl == "ultra-luxury": return r["highlight"] + ". " + (f"{nrest(r)} restaurants & bars. " if nrest(r) else "") + "Best for: " + r["best"] + "."
    if sl == "guest-favourites" and bkd(r): return f"Booking.com {bkd(r)['score']:.1f}/10 from {bkd(r)['reviews']} reviews · MaldivesScore {r['score']}/100 · {r['highlight']}."
    if sl in ("no-seaplane", "surf"): return f"{r['transfer']} ~{r['mins']} min · {r['highlight']}."
    return r["highlight"] + ". " + r["best"] + "."
def rank_table(lst, crit=None, where="table", why=None):
    sb = lambda lab, k, cls="": f'<td class="{cls}" role="columnheader" aria-sort="none"><button type="button" class="srt" data-sk="{k}">{lab}</button></td>'
    head_ = '<tr><th class="rk" aria-sort="none"><button type="button" class="srt" data-sk="rank">#</button></th><td role="columnheader"><b>Resort</b></td>' + sb("Score", "sc") + sb("Guests", "g", "gcol") + (sb(LABELS[crit], "c") if crit else "") + sb("Transfer", "m", "tr") + sb("Price", "t") + "<td></td></tr>"
    rows = "".join(f'<tr data-rank="{i+1}" data-sc="{r["score"]}" data-g="{bkd(r)["score"] if bkd(r) else 0}" data-c="{r["s"][crit] if crit else 0}" data-m="{r["mins"]}" data-t="{r["tier"]}" data-k="{1 if has_kids(r) else 0}" data-sp="{1 if "Seaplane" in r["transfer"] else 0}" data-slug="{r["slug"]}"><th class="rk">{i+1}</th><td><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a>' + (f'<div class="rsn">{E(why(r))}</div>' if why else "") + f'</td><td>{r["score"]}</td><td class="gcol">{(format(bkd(r)["score"], ".1f") + ("<small>*</small>" if bkd(r)["reviews"] < SMALL else "")) if bkd(r) else "—"}</td>' + (f'<td>{r["s"][crit]}/10</td>' if crit else "") + f'<td class="tr">{r["transfer"]} ~{r["mins"]}m</td><td>{TIER[r["tier"]]}</td><td><a class="btn btn-primary sm" href="{aff(r, where)}" rel="nofollow sponsored noopener" target="_blank">Prices</a></td></tr>' for i, r in enumerate(lst))
    fn = '<p class="tnote">Guests = Booking.com guest score out of 10' + (f' (* fewer than {SMALL} reviews)' if any(bkd(r) and bkd(r)["reviews"] < SMALL for r in lst) else "") + '; Score = MaldivesScore out of 100.</p>'
    cap = f'<caption class="sr">{len(lst)} resorts ranked{(" by " + LABELS[crit]) if crit else ""}; use the column buttons to sort</caption>'
    return f'<div style="overflow-x:auto"><table class="cmptable rankt">{cap}<thead>{head_}</thead><tbody>{rows}</tbody></table></div>{fn}'

# ===== best-for editorial content (Batch 7) =====
CRIT = {
 "honeymoon": ["Privacy first: villas spaced well apart, ideally with a private pool and no overlooking decks.", "A dinner line-up you will not tire of in a week — at least one special-occasion restaurant.", "Sunset-facing villas and quiet beaches matter more than kids' clubs and water parks.", "Service that remembers you by day two, without hovering."],
 "families": ["A real kids' club with clear age ranges, long opening hours and a policy for under-4s.", "Beach or pool villas with space — or multi-bedroom residences — rather than open overwater decks.", "A transfer short enough for small children, ideally without an overnight stop in Malé.", "A meal plan that makes all-day snacking and kids' menus painless."],
 "snorkelling": ["A house reef you can reach straight from the beach or a jetty, not only by boat.", "Clear reef access points and lagoon conditions that suit your confidence level.", "A marine-biology or snorkel-guide programme to show you what to look for.", "Atoll matters: some areas add seasonal mantas or whale sharks on excursions."],
 "gym-wellness": ["A properly equipped gym, not just a treadmill room — free weights and space to train.", "Classes or personal training (yoga, Pilates, functional) included or bookable.", "A spa with a programme, not only massages: retreats, recovery or holistic therapies.", "Healthy menus that make it easy to eat well all week."],
 "food": ["Range: several genuinely different restaurants so a week never feels repetitive.", "At least one destination restaurant — undersea, chef-led or fine dining.", "Quality at breakfast and the casual venues, where you eat most often.", "Flexibility to dine around, and a meal plan that does not trap you in one buffet."],
 "value": ["Price level and score together: the best experience per dollar, not simply the cheapest.", "Transfer cost: speedboat resorts near Malé save money on seaplane fares.", "A meal-plan option (half board, full board or all-inclusive) that caps your daily spend.", "A house reef or free activities, so the best moments do not need paid excursions."],
 "all-inclusive": ["What 'all-inclusive' actually covers: premium drinks, minibar, excursions and spa credits vary.", "Enough restaurants included in the plan to rotate through a week.", "Whether the transfer is included or extra.", "Activities in the plan — snorkel trips, sunset cruises, water sports."],
 "no-seaplane": ["A speedboat transfer short enough to be on the beach within the hour.", "Night transfers possible, so a late international arrival does not mean a hotel night in Malé.", "Lower transfer cost than a seaplane in most cases.", "Still a great island: we rank by overall score after the transfer test."],
 "surf": ["Breaks you can reach from the island or by short boat ride, ideally with a dedicated surf guide.", "Season fit: Maldivian surf is best roughly March to October.", "A school or coaching for beginners and boat access for experienced surfers.", "Something for non-surfers too — reef, spa or food — if you travel with a partner."],
 "overwater": ["A water villa category that is a signature, not an afterthought: decks, pools, lagoon steps.", "Sunset or sunrise orientation and the distance between neighbouring villas.", "Lagoon depth and access — ladders straight into snorkelling water are a big plus.", "For families: check whether the resort sets a minimum age for water villas."],
 "diving": ["A house reef you can explore on your own between boat dives.", "A dive centre with regular trips to named sites (mantas, thilas, channels).", "Atoll choice: Baa for the Hanifaru Bay manta season, South Ari for year-round whale sharks.", "Marine-biology programmes, night snorkels and reef conservation projects."],
 "ultra-luxury": ["Space: villas and residences big enough to live in, most with private pools.", "Service ratios that feel personal — butlers or hosts who anticipate rather than react.", "Destination dining and a spa that would be worth the trip on their own.", "Seamless arrival: private lounges, seaplane or yacht options, no queues."],
 "guest-favourites": ["Only resorts with at least 30 Booking.com reviews qualify, so a few perfect stays cannot top the list.", "We show Booking.com's own score unchanged; our editorial score sits next to it.", "Guest scores reward consistency and service — they say less about reef quality or villa design.", "Read it together with a trip-type ranking: crowd favourite + right fit is the sweet spot."],
}
TFAQ = {
 "honeymoon": [("Is an overwater villa worth it for a honeymoon?", "For most couples, yes — it is the image most people picture. Beach villas with pools can be more private and better value, so compare both categories at your chosen resort."), ("How long should a Maldives honeymoon be?", "Five to seven nights is the sweet spot: long enough to recover from the flight and the transfer, short enough to keep the budget in check. Many couples split a longer trip between two resorts.")],
 "families": [("Are overwater villas safe for children?", "They can be, but open decks and ladders into deep water need constant supervision, and some resorts set minimum ages for water villas. Beach villas, pool villas or residences are usually easier with young children — ask the resort about its policy before booking."), ("What age is a kids' club for?", "It varies by resort. Many clubs take children from about 3 or 4, and some require a parent or nanny for younger ones. Check the age range and opening hours on each resort page.")],
 "snorkelling": [("Do I need to be a strong swimmer to snorkel a house reef?", "Not necessarily — a mask, fins and a life vest help, and many resorts offer guided snorkels. But reef drop-offs can have currents, so always snorkel with someone and ask about conditions at the dive centre."), ("Which atoll is best for snorkelling?", "Every atoll has good reefs. Baa is known for mantas in season and South Ari for whale sharks on boat trips; the deciding factor for daily snorkelling is the resort's own house reef.")],
 "gym-wellness": [("Can I keep training on a Maldives holiday?", "Yes. The resorts at the top of this list have properly equipped gyms plus classes or personal training, so you can keep your routine."), ("Are spa treatments included?", "Usually not, unless your package says so. Some all-inclusive plans and packages include spa credits — check what yours covers.")],
 "food": [("Can you dine at another resort?", "Some resorts sell dinner reservations to guests of nearby islands, especially for well-known restaurants, but transfers cost extra and access varies. Ask before you plan around it."), ("Is half board or full board better for food lovers?", "If the resort has several à la carte restaurants, half board plus a few special dinners often gives more choice. Check which venues each meal plan covers.")],
 "value": [("When is the Maldives cheapest?", "Usually May to October, outside school holidays, with September often the quietest month. Late April and November are good shoulder months."), ("Is all-inclusive better value?", "Often, if you drink and snack during the day — resort prices for drinks and extras add up fast. Compare the plan's price difference with what you would really spend.")],
 "all-inclusive": [("Does all-inclusive cover everything?", "Rarely. Premium wines, some restaurants, spa treatments and excursions can be extra. Read the plan's inclusions before you book."), ("Which all-inclusive resort is best for families?", "Check the families column of the table and the kids' club line on each resort page — several resorts on this list combine all-inclusive plans with dedicated kids' clubs.")],
 "no-seaplane": [("Why avoid a seaplane?", "Seaplanes fly in daylight only, so late arrivals can mean a night in Malé. Speedboats run after dark, cost less and take less time from resorts near the airport."), ("Are speedboat resorts less beautiful?", "No — many of the highest-scoring resorts in North and South Malé are a short speedboat ride away. You trade remoteness for convenience.")],
 "surf": [("When is surf season in the Maldives?", "Roughly March to October, during the southwest monsoon, when swells reach the reef passes. Conditions vary year to year."), ("Can beginners surf in the Maldives?", "Many breaks are over shallow reef, so beginners should go with a surf school or guide who picks the right spot and tide.")],
 "overwater": [("What is the difference between a water villa and an overwater villa?", "Usually nothing: resorts use 'water villa', 'overwater villa' or 'lagoon villa' for villas built on stilts over the lagoon. Compare size, pool and orientation instead of the name."), ("Sunrise or sunset water villa?", "Sunset villas are more popular and often cost more; sunrise villas can be cooler in the afternoon. It is a matter of taste.")],
 "diving": [("When is the best time to dive with mantas?", "In Baa Atoll, the Hanifaru Bay manta season runs roughly June to November. Manta Point in North Malé is also known for mantas. Sightings are never guaranteed."), ("Where can you see whale sharks?", "South Ari Atoll is known for whale sharks, which can be seen year-round on excursions from resorts in the area.")],
 "ultra-luxury": [("What makes a resort 'ultra-luxury'?", "On MaldivesScore it means our top price level ($$$$$). Within that group, we rank by villas, service and dining — the things that justify the price."), ("Is a private island worth it?", "For groups, milestone celebrations or full privacy, it can be. For most couples, a top resort villa delivers the same feeling for far less.")],
 "guest-favourites": [("Why does the guest ranking differ from yours?", "Guests score their own stay, often weighted towards service and value. Our score also weighs reef, villas, dining, fitness and families the same way for every resort."), ("Are Booking.com scores reliable?", "They are verified-stay reviews, but small samples swing easily — which is why this list only includes resorts with at least 30 reviews.")],
}
TMONTH = {
 "honeymoon": ("February to April is usually the driest; November and late April are good value with improving weather.", [1, 2, 10]),
 "families": ("School holidays are busiest and most expensive (Christmas, Easter, July–August). Late April and November balance weather and price.", [3, 6, 10]),
 "snorkelling": ("January to April usually brings the calmest seas and best visibility.", [0, 1, 2]),
 "gym-wellness": ("Any month works — wellness programmes run year-round. Low season (May–October) often means better spa availability.", [4, 8, 10]),
 "food": ("Year-round. Festive weeks bring special menus but peak prices.", [10, 11, 1]),
 "value": ("May to October, outside school holidays — September is often the quietest month.", [4, 8, 10]),
 "all-inclusive": ("Low season (May–October) is when all-inclusive plans give the most for the money.", [5, 8, 10]),
 "no-seaplane": ("Any month — and speedboat transfers make short breaks easy.", [0, 4, 10]),
 "surf": ("Roughly March to October, when southwest-monsoon swells reach the reef passes.", [2, 5, 7]),
 "overwater": ("December to April for the calmest lagoons and the best sunsets from the deck.", [0, 1, 2]),
 "diving": ("January to April for the best visibility; roughly June to November for the Hanifaru Bay mantas in Baa.", [1, 6, 8]),
 "ultra-luxury": ("Peak season (December–April) for the weather; book Christmas and New Year months ahead.", [11, 1, 2]),
 "guest-favourites": ("Shoulder months — late April and November — combine good weather with lower prices.", [3, 10, 1]),
}

BEST_PILLAR = {"surf": "surfing-maldives-guide", "diving": "scuba-diving-maldives-guide", "honeymoon": "maldives-honeymoon-guide", "families": "maldives-with-kids", "value": "maldives-on-a-budget", "all-inclusive": "all-inclusive-maldives-resorts-guide", "overwater": "maldives-villa-types-explained", "no-seaplane": "maldives-resorts-near-male-airport", "snorkelling": "best-house-reefs-maldives", "food": "best-restaurants-maldives-resorts", "gym-wellness": "best-maldives-resorts-gym-wellness"}
def pillar_callout(sl, bottom=False):
    g = next((p for p in POSTS if p["slug"] == BEST_PILLAR.get(sl)), None)
    if not g: return ""
    if bottom: return f'<div class="atollbox"><b>📘 Before you book: read the full guide</b><p style="margin:6px 0 0"><a href="/blog/{g["slug"]}/">{E(g["title"])}</a> — {E(g["desc"])}</p></div>'
    return f'<a class="pcall" href="/blog/{g["slug"]}/"><span>📘 {"Pillar guide" if g.get("pillar") else "Guide"} · {rtime(g)} min read</span><b>{E(g["title"])}</b><em>Read it →</em></a>'
def best_page(b):
    sl = b["slug"]; full = best_list(b)
    lst = full[:10]; hon = full[10:15]
    t = b['title'].lower()
    cards = "".join(card(r) for r in lst)
    faq = [(f"What is the best Maldives resort for {t}?", f"On our scores, {lst[0]['name']} ({lst[0]['score']}/100) is the top pick for {t}" + (f", followed by {lst[1]['name']} and {lst[2]['name']}." if len(lst) > 2 else ".")),
           (f"How is this {t} ranking made?", ("We rank resorts with at least 30 Booking.com reviews by their Booking.com guest score; more reviews break ties. Our own MaldivesScore is shown for context but not used. No resort can pay to be included.") if sl == "guest-favourites" else "We re-weight our seven editorial sub-scores (villas, house reef, dining, gym & wellness, service, value, families) towards what matters most for this kind of trip" + (" and only include resorts that meet the list's requirement" if sl in REQ else "") + ". No resort can pay to be included.")]
    cheap = min(lst, key=lambda r: (r["tier"], -r["score"])); quick = min(lst, key=lambda r: r["mins"])
    ad = [r["name"] for r in lst if r["adults"]]; kc = [r["name"] for r in lst if has_kids(r)]
    gs = [r for r in lst if bkd(r)]
    faq += [(f"What is the most affordable pick on this {t} list?", f"{cheap['name']} has the lowest price level on the list ({TIER[cheap['tier']]}, {TIER_TXT[cheap['tier']].lower()}) and scores {cheap['score']}/100. Live prices vary by date — check availability before you decide."),
            (f"Which resort on this list has the shortest transfer?", f"{quick['name']}: {quick['transfer'].lower()}, about {quick['mins']} minutes from Velana International Airport."),
            (f"Are any of these resorts adults-only?", (", ".join(ad) + " " + ("is" if len(ad) == 1 else "are") + " adults-only.") if ad else "None of the resorts on this list is adults-only."),
            (f"Which of these resorts have a kids' club?", (", ".join(kc) + ".") if kc else "None of the resorts on this list has a confirmed kids' club.")]
    if gs:
        g0 = max(gs, key=lambda r: (bkd(r)["reviews"] >= SMALL, bkd(r)["score"]))
        faq.append(("What do guests say?", f"Among these resorts, {g0['name']} has the highest Booking.com guest score with a meaningful sample: {bkline_txt(g0)}. Guest scores are shown separately from our editorial MaldivesScore."))
    faq += TFAQ.get(sl, [])
    mt, mi = TMONTH.get(sl, ("December to April is the dry season.", [0, 1, 2]))
    if not any(q.lower().startswith("when ") for q, _ in TFAQ.get(sl, [])): faq.append((f"When is the best time to go for {t}?", mt))
    faq.append(list_cost_faq(lst[:10], f"the top 10 resorts for {t}"))
    ld = [crumbs_ld([("Home","/"),("Best for","/best/"),(b['title'],f"/best/{sl}/")]),
          {"@context":"https://schema.org","@type":"ItemList","name":f"Best Maldives resorts for {t}","numberOfItems":len(lst),"itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/resorts/{r['slug']}/","name":r["name"]} for i,r in enumerate(lst)]},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
    r2 = f' Runners-up: <a href="/resorts/{lst[1]["slug"]}/">{E(lst[1]["name"])}</a>' + (f' and <a href="/resorts/{lst[2]["slug"]}/">{E(lst[2]["name"])}</a>' if len(lst) > 2 else "") + "." if len(lst) > 1 else ""
    quick_ = f'<div class="panel" style="margin-bottom:28px"><p style="margin:0"><b>Quick answer:</b> {"the highest-rated by Booking.com guests (" + bkline_txt(lst[0]) + ") is" if sl=="guest-favourites" else "for " + E(t) + ", our top pick is"} <a href="/resorts/{lst[0]["slug"]}/">{E(lst[0]["name"])}</a> ({lst[0]["score"]}/100) — {E(lst[0]["why"][0].lower()+lst[0]["why"][1:])}{r2}</p></div>'
    # trust strip
    trust = f'<div class="tstrip"><span>🗓️ Updated {datetime.date.today().strftime("%B %Y")}</span><span>🔎 {len(full)} of {len(RESORTS)} resorts qualify</span><span>🚫 0 paid placements</span><span>📐 <a href="/methodology/#lists">How rankings work</a></span></div>'
    # podium
    medals = ["🥇", "🥈", "🥉"]
    pod = "".join(f'<div class="pod p{i+1}"><a class="podi" href="/resorts/{r["slug"]}/" tabindex="-1" aria-hidden="true">{img(r, 0, "ph", eager=(i==0)) or art(r["slug"])}</a><div class="podb"><span class="medal">{medals[i]} #{i+1} for {E(t)}</span><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a><span class="podm">{r["score"]}/100 · {E(r["atoll"])} · {TIER[r["tier"]]}{(" · guests " + format(bkd(r)["score"], ".1f")) if bkd(r) else ""}</span><p>{E(reason(b, r))}</p><a class="btn btn-primary sm" href="{aff(r, "best-podium")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>' for i, r in enumerate(lst[:3]))
    podium = f'<div class="podium" aria-label="Top 3 for {E(t)}">{pod}</div>'
    cmp3 = f'<p class="bcta"><a class="btn btn-ghost" href="/compare/?r={",".join(r["slug"] for r in lst[:3])}">⚖️ Compare the top {min(3, len(lst))} side by side</a> <a class="btn btn-ghost" href="#ranktable">Jump to the full table ↓</a></p>'
    # criteria
    crit = "".join(f"<li>{E(x)}</li>" for x in CRIT.get(sl, []))
    crit_p = f'<div class="panel"><h2>What makes a great {E(t)} resort?</h2><p class="muted" style="margin-top:-6px">Before you look at any ranking, these are the things that decide whether a resort really works for this trip — and what we look for when we score.</p><ul class="ticks">{crit}</ul></div>' if crit else ""
    hr = HOWRANK.get(sl, [])
    hrt = (f"This list is ranked by <b>Booking.com guest scores</b>, not by our editorial score — resorts need at least 30 reviews to qualify, so a handful of glowing stays cannot top the list. It is the crowd's view; the rest of the site is ours." if sl == "guest-favourites" else f"We re-weight our seven editorial sub-scores towards what matters for {E(t)}. The same scores power every ranking — only the emphasis changes." + (f" Only resorts that meet the requirement qualify: <b>{len(full)} of {len(RESORTS)}</b> do." if sl in REQ else "") + " Resorts cannot pay to be included.")
    how_p = f'<div class="panel"><h2>How we rank this list</h2><p class="muted" style="margin:6px 0 0">{hrt}</p><div class="howrank">' + "".join(f"<div><b>{E(w)}</b>{E(k)}</div>" for k, w in hr) + f'</div><p class="muted" style="margin:12px 0 0">Want different priorities? <a href="/#wpanel">Set your own weights on the full ranking</a>.</p></div>'
    intro = f'<div class="bgrid2">{crit_p}{how_p}</div>'
    # sub-score chart for top 5
    fk = FOCUS.get(sl)
    chart = ""
    if fk:
        rows_ = "".join(f'<div class="sbr"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a><i><b style="width:{r["s"][fk]*10}%"></b></i><span>{r["s"][fk]}/10</span><i class="ov"><b style="width:{r["score"]}%"></b></i><span>{r["score"]}</span></div>' for r in lst[:6])
        chart = f'<div class="panel"><h2>📊 The key score, compared</h2><p class="muted" style="margin-top:-6px">{LABELS[fk]} (teal, out of 10) next to the overall MaldivesScore (navy, out of 100) for the top {min(6, len(lst))}.</p><div class="sbars"><div class="sbr sbh"><span></span><span>{LABELS[fk]}</span><span></span><span>Overall</span><span></span></div>{rows_}</div></div>'
    # filters
    tiers = sorted({r["tier"] for r in lst})
    fbtns = '<button type="button" class="chip on" data-bf="" aria-pressed="true">All</button>' + "".join(f'<button type="button" class="chip" data-bf="t{x}" aria-pressed="false">{TIER[x]}</button>' for x in tiers)
    if any(r["mins"] <= 30 for r in lst) and not all(r["mins"] <= 30 for r in lst): fbtns += '<button type="button" class="chip" data-bf="q" aria-pressed="false">⏱ ≤ 30 min transfer</button>'
    if kc and len(kc) < len(lst): fbtns += '<button type="button" class="chip" data-bf="k" aria-pressed="false">🧒 Kids&#39; club</button>'
    if any("Seaplane" not in r["transfer"] for r in lst) and any("Seaplane" in r["transfer"] for r in lst): fbtns += '<button type="button" class="chip" data-bf="s" aria-pressed="false">🚤 No seaplane</button>'
    filt = f'<div class="bfilt" role="group" aria-label="Filter this ranking">{fbtns}<span class="bfc" id="bfc" aria-live="polite">{len(lst)} resorts</span></div>'
    table = f'<h2 class="h2" id="ranktable">The top {len(lst)} compared</h2><p class="sub">Why each one makes the list — verified facts, not marketing copy. Tap a column header to sort; use the buttons to filter the table and the reviews below.</p>' + filt + rank_table(lst, fk, "best-table", lambda r: reason(b, r)) + '<h2 class="h2" style="margin-top:44px">The full reviews</h2>'
    # honourable mentions
    hon_html = ""
    if hon:
        hon_html = '<div class="panel"><h2>Honourable mentions</h2><p class="muted" style="margin-top:-6px">Just outside the top 10 — worth a look if the leaders are full or over budget.</p><ol class="honl" start="11">' + "".join(f'<li><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a> <span>{r["score"]}/100 · {E(r["atoll"])} · {TIER[r["tier"]]}</span><small>{E(reason(b, r))}</small></li>' for r in hon) + '</ol></div>'
    # months + map
    mlinks = " ".join(f'<a class="mchip" href="{murl(i)}">{MONTHS[i][0]} · {moverall(i)}/100 · {CLIM[i][2]:.0f} mm</a>' for i in mi)
    ats = sorted({r["atoll"] for r in lst})
    where = f'<div class="bgrid2"><div class="panel"><h2>🗓️ Best time to go</h2><p>{E(mt)}</p><p class="mchips">{mlinks}</p><p class="muted" style="margin:0">See weather, prices and marine life for every month in the <a href="/when-to-go/">month-by-month planner</a>.</p></div><div class="panel"><h2>📍 Where they are</h2><div class="agrid sm one">{atoll_map(set(ats))}</div><p class="muted" style="margin:8px 0 0">The top {len(lst)} are spread across {len(ats)} atoll{"s" if len(ats)!=1 else ""}: ' + ", ".join(f'<a href="/atolls/{aslug(a)}/">{E(a)}</a> ({sum(1 for r in lst if r["atoll"]==a)})' for a in ats) + '.</p>' + (lambda ba: f'<p class="atollbox" style="margin:12px 0 0">📍 <b>Best atoll for {E(t)}:</b> <a href="/atolls/{aslug(ba)}/">{E(ba)}</a> — {sum(1 for r in lst if r["atoll"]==ba)} of the top {len(lst)}, led by {E(next(r for r in lst if r["atoll"]==ba)["name"])}.</p>')(max(ats, key=lambda a: (sum(1 for r in lst if r["atoll"]==a), -min(lst.index(r) for r in lst if r["atoll"]==a)))) + '</div></div>'
    faq_html = f'<div class="panel faq" style="margin-top:30px"><h2>FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in faq)}</div>'
    budget = ""
    for tr in (3, 4, 5):
        pool = [r for r in full if r["tier"] == tr]
        if pool: budget += f'<div><span class="kicker">{TIER[tr]} · {TIER_TXT[tr]}</span>{mini(pool[0], "best-budget")}</div>'
    budget = f'<div class="panel bbud"><h2>Best {E(t)} pick at every budget</h2><p class="muted" style="margin-top:-6px">The top resort for this trip type in each price level — useful if the #1 is out of reach.</p><div class="bbg">{budget}</div></div>' if budget.count("kicker") > 1 else ""
    guides = {"surf":"surfing-maldives-guide","diving":"manta-rays-whale-sharks-maldives","honeymoon":"maldives-honeymoon-guide","families":"maldives-with-kids","snorkelling":"best-house-reefs-maldives","gym-wellness":"best-maldives-resorts-gym-wellness","food":"best-restaurants-maldives-resorts","value":"maldives-on-a-budget","all-inclusive":"maldives-meal-plans-explained","no-seaplane":"maldives-airport-guide","overwater":"maldives-overwater-villa-guide","ultra-luxury":"maldives-villa-types-explained","guest-favourites":"how-to-choose-a-maldives-resort"}
    gp = next((p for p in POSTS if p["slug"] == guides.get(sl)), None)
    rel = [x for x in BESTS if x is not b]
    others = '<h2 class="h2" style="margin-top:50px">Other rankings</h2><div class="bmore">' + "".join(f'<a href="/best/{x["slug"]}/"><span>{x["emoji"]}</span><b>{E(x["title"])}</b><small>#1 {E(best_top(x)["name"])}</small></a>' for x in rel) + '</div>'
    if gp: others = f'<a class="readnext" href="/blog/{gp["slug"]}/"><span class="kicker">📖 Read next</span><b>{E(gp["title"])}</b><small>{E(gp["desc"])}</small></a>' + others
    _g2 = {"snorkelling": "maldives-climate-change-reef-health", "diving": "maldives-climate-change-reef-health", "overwater": "maldives-vs-seychelles-mauritius-bora-bora-bali", "honeymoon": "maldives-vs-seychelles-mauritius-bora-bora-bali", "surf": "maldives-surf-breaks-by-break", "value": "maldives-budget-guesthouses-cheapest-resorts", "families": "maldives-weather-by-month", "no-seaplane": "all-maldives-atolls"}.get(sl)  # Batch 25
    gp2 = next((p for p in POSTS if p["slug"] == _g2), None)
    if gp2: others = f'<a class="readnext" href="/blog/{gp2["slug"]}/"><span class="kicker">📖 Also useful</span><b>{E(gp2["title"])}</b><small>{E(gp2["desc"])}</small></a>' + others
    nw = [(full.index(r) + 1, r) for r in full if is_new(r) and full.index(r) < 15]
    newin = (f'<div class="panel newin"><h2>✨ New in this ranking</h2><p class="muted" style="margin-top:-6px">Resorts we reviewed in {added_txt(nw[0][1])} that made this list:</p><ul class="ticks">' + "".join(f'<li><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a> enters at <b>#{p}</b> ({r["score"]}/100) — {E(r["highlight"])}</li>' for p, r in nw) + '</ul></div>') if nw else ""
    dec = vs_decider(lst[0], lst[1], "best-decider", f"#1 vs #2 for {E(t)}: the decider") if len(lst) > 1 and vs_has(lst[0], lst[1]) else ""
    mbar = f'<div class="mbar" id="mbar"><div><b>#1 for {E(t)}: {E(lst[0]["name"])}</b><span>MaldivesScore {lst[0]["score"]}/100 · {TIER[lst[0]["tier"]]}</span></div><button type="button" class="tripchip" data-tripchip>📅 Add dates</button><a class="btn btn-primary" href="{aff(lst[0], "best-mbar")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div>'
    return head(f"Best Maldives Resorts for {b['title']} ({YEAR}) | MaldivesScore", f"The {len(lst)} best Maldives resorts for {t}, ranked with our independent scores. {b['desc']}", f"/best/{sl}/", ldtag(ld) + hpre(lst[0]), og=photo(lst[0],0)) + f'''
<section class="dhero{phero(lst[0])[0]}"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/best/">Best for</a> / {b['title']}</div><h1 style="font-size:clamp(34px,5vw,56px);margin:0">{b['emoji']} Best Maldives resorts for {t}</h1><p class="lead" style="opacity:.85;max-width:640px">{b['desc']} {"Guest scores shown exactly as Booking.com publishes them, next to our own score." if sl=="guest-favourites" else "Ranked by the criteria that matter most for this kind of trip."}</p></div>{phero(lst[0])[1]}</section>
<section style="padding-top:40px"><div class="wrap">{trust}{pillar_callout(sl)}{quick_}{podium}{cmp3}{dec}{newin}{intro}{chart}{table}{best_ocean(sl)}{band_strip(lst[:10], "best-band-" + sl, "in this top 10")}{avail(lst[:2], "best-avail-" + sl, "Check dates at the top 2 for " + t)}<div class="grid" id="bgrid">{cards}</div>{hon_html}{budget}{where}{pillar_callout(sl, True)}{faq_html}{others}</div></section>{mbar}''' + foot()

def best_index():
    def bi(b):
        l3 = best_list(b)[:3]
        return f'<a class="post" data-s="{E(" ".join([b["title"], b["desc"], CRIT[b["slug"]][0] if b["slug"] in CRIT else ""] + [r["name"] + " " + (r.get("formerly") or "") for r in best_list(b)]))}" href="/best/{b["slug"]}/"><div class="ph">{img(l3[0], 0, "pimg") or art(b["slug"])}</div><div class="t"><h2 class="h3">{b["emoji"]} {b["title"]}</h2><p>{b["desc"]}</p>{(f'<span class="newb inl">+{sum(1 for r in best_list(b)[:15] if is_new(r))} new</span>') if any(is_new(r) for r in best_list(b)[:15]) else ''}<ol class="top3l">' + "".join(f"<li>{E(r['name'])} <b>{r['score']}</b></li>" for r in l3) + '</ol></div></a>'
    items = "".join(bi(b) for b in BESTS)
    rows = "".join(f'<tr><th><a href="/best/{b["slug"]}/">{b["emoji"]} {E(b["title"])}</a></th><td>{E(CRIT[b["slug"]][0]) if b["slug"] in CRIT else ""}</td><td><a href="/resorts/{best_top(b)["slug"]}/">{E(best_top(b)["name"])}</a></td><td>{len(best_list(b))}</td></tr>' for b in BESTS)
    chooser = f'<div class="panel" style="margin-top:36px"><h2>Which ranking is for you?</h2><p class="muted" style="margin-top:-6px">Each list uses the same independent scores with a different emphasis. Start with the one that matches your trip, then compare the top three.</p><div style="overflow-x:auto"><table class="cmptable chooser"><thead><tr><th>Ranking</th><td><b>What matters most</b></td><td><b>#1 right now</b></td><td><b>Resorts that qualify</b></td></tr></thead><tbody>{rows}</tbody></table></div></div>'
    ld = {"@context":"https://schema.org","@type":"ItemList","name":"Best Maldives resorts by trip type","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/best/{b['slug']}/","name":f"Best for {b['title'].lower()}"} for i,b in enumerate(BESTS)]}
    return head(f"Best Maldives Resorts by Trip Type ({YEAR}) | MaldivesScore", f"{len(BESTS)} independent rankings: honeymoon, families, snorkelling, diving, overwater villas, gym, food, value, all-inclusive, ultra-luxury and more.", "/best/", ldtag([ld, crumbs_ld([("Home","/"),("Best for","/best/")])])) + f'<section class="dhero{phx(3)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">Best Maldives resorts for…</h1><p style="opacity:.85;max-width:640px">{len(BESTS)} rankings built from the same independent scores, each weighted for a different kind of trip. The top three of each are below.</p></div></section><section style="padding-top:40px"><div class="wrap"><div class="ifilt"><input id="bq" type="search" placeholder="Filter rankings — a trip type or a resort, e.g. ‘kids’, ‘Soneva’" aria-label="Filter rankings by trip type or resort"><span class="bfc" id="bqn" aria-live="polite">{len(BESTS)} rankings</span></div><div class="posts" id="bposts">{items}</div><p class="muted" id="bq0" hidden>No ranking matches. <a href="/search/">Search the whole site →</a></p>{chooser}<script>(()=>{{const q=document.getElementById("bq"),n=document.getElementById("bqn"),z=document.getElementById("bq0"),P=[...document.querySelectorAll("#bposts .post")];q.addEventListener("input",()=>{{const t=q.value.trim();let v=0;P.forEach(p=>{{const ok=!t||(window.MS?MS.qmatch(p._n||(p._n=MS.norm(p.dataset.s)),t):p.dataset.s.toLowerCase().includes(t.toLowerCase()));p.style.display=ok?"":"none";v+=ok}});n.textContent=v+" ranking"+(v===1?"":"s")+(t?" include “"+t+"”":"");z.hidden=!!v}})}})()</script><div class="panel" style="margin-top:30px"><h2>🌊 Planning around the water?</h2><p class="muted" style="margin-top:-6px">Three rankings for the ocean, each with a guide that explains seasons, sites and rules.</p><div class="bmore">{''.join(f'<a href="/best/{x}/"><span>{BESTS_BY[x]["emoji"]}</span><b>{E(BESTS_BY[x]["title"])}</b><small>#1 {E(best_top(BESTS_BY[x])["name"])}</small></a>' for x in ('snorkelling', 'diving', 'surf'))}</div>{ocean_series(where="best-index")}</div></div></section>' + foot()

def gallery(r):
    b = BK.get(r["slug"])
    if not b and r["slug"] in TVP:
        t = TVP[r["slug"]]
        return (f'<div class="panel gal-wrap" style="padding:0;overflow:hidden"><img src="{t["photo"]}" alt="{E(r["name"])}, Maldives — photo via trivago" width="400" height="267" loading="eager" fetchpriority="high" decoding="async" referrerpolicy="no-referrer" style="width:100%;height:360px;object-fit:cover;display:block">'
                f'<span class="credit">Photo: trivago</span><a class="bkscore" href="{aff(r, "score")}" rel="nofollow sponsored noopener" target="_blank"><b>{t["score"]:.1f}</b><span>trivago guest rating<br>{t["reviews"]:,} reviews</span></a></div>')
    if not b:
        return (f'<div class="panel gal-wrap nobk" style="padding:0;overflow:hidden"><div style="height:280px">{art(r["slug"], True, 280)}</div>'
                f'<div class="nobkn"><b>Illustration, not a photo.</b> {E(r["name"])} is not listed on Booking.com, so we have no licensed photos to show — we never borrow photos from elsewhere. '
                f'<a href="{aff(r, "nophoto")}" rel="nofollow sponsored noopener" target="_blank">Search availability →</a></div></div>')
    ph = b["photos"]
    imgs = "".join(f'<img src="{p}" alt="{E(r["name"])}, Maldives — photo {i+1} of {len(ph)} (Booking.com)" width="500" height="334" loading="{"eager" if i==0 else "lazy"}"{' fetchpriority="high"' if i==0 else ''} decoding="async" referrerpolicy="no-referrer" {lba(r, i, "gallery-lightbox")}>' for i,p in enumerate(ph))
    sm = b.get("score") and b["reviews"] < SMALL
    gs = f'<a class="bkscore" href="{aff(r,"score")}" rel="nofollow sponsored noopener" target="_blank"><b>{b["score"]:.1f}</b><span>Booking.com guest score<br>{b["reviews"]} reviews{" · small sample" if sm else ""}</span></a>' if b.get("score") else ""
    return f'<div class="panel gal-wrap" style="padding:0;overflow:hidden"><div class="gal lbset">{imgs}</div>{gs}<span class="credit">Photos: Booking.com</span><span class="gcount" aria-hidden="true">1 / {len(ph)} · swipe</span><button type="button" class="gall" aria-haspopup="dialog">▦ All {len(ph)} photos</button></div>'

def transfer_txt(r):
    return f"{r['transfer']} from Velana International Airport, about {r['mins']} minutes. " + ("Seaplanes fly in daylight only — if you land after dark, plan a night in Malé or Hulhumalé." if "Seaplane" in r['transfer'] else "No seaplane needed, so late arrivals are usually fine — confirm with the resort." if "flight" not in r['transfer'] else "Includes a domestic flight — allow buffer time on arrival day.")

def glance(r):
    d = r["d"]; vc = d.get("villa_count")
    kc = (d.get("kids_club") or "").lower()
    cells = [(f"{vc}" if vc else f"{len(d.get('villas') or [])}", "villas" if vc else "villa categories"),
             (f"{nrest(r)}" if nrest(r) else "—", "restaurants & bars"),
             ("Yes" if has_kids(r) else "No" if kc.startswith("no ") or r["adults"] else "—", "kids' club"),
             (f"~{r['mins']} min", r["transfer"].lower())]
    ok, why = late_ok(r)
    return '<div class="astats glance">' + "".join(f"<div><b>{E(a)}</b>{E(b)}</div>" for a, b in cells) + f'</div><p class="late {"ok" if ok else "no"}"><b>{"🌙 Late arrival OK" if ok else "☀️ Daylight arrival needed"}</b> — {E(why)}</p>'

def secnav(r):
    items = [("overview", "Overview"), ("fit", "Right for you?"), ("guests", "Guest score"), ("proscons", "Pros & cons"), ("villas", "Villas"), ("dining", "Dining"), ("reef", "House reef"), ("families", "Families"), ("wellness", "Spa & gym"), ("location", "Location"), ("rival", "vs rival"), ("faq", "FAQ"), ("howbuilt", "How it's scored")]
    return '<nav class="secnav" aria-label="On this page">' + "".join(f'<a href="#{a}">{b}</a>' for a, b in items) + '</nav>'

def rdetails(r):
    d = r["d"]; out = []
    pros, cons = d.get("pros") or [], d.get("cons") or []
    pl = "".join(f"<li>{E(x)}</li>" for x in pros)
    cl = "".join(f"<li>{E(x)}</li>" for x in cons) or f"<li>{E(r['notfor'])}</li>"
    out.append(f'<div class="panel" id="proscons"><h2>Pros & cons</h2><div class="pc"><div><h3>👍 Pros</h3><ul class="ticks">{pl}</ul></div><div><h3>👎 Cons</h3><ul class="ticks no">{cl}</ul></div></div></div>')
    vs = d.get("villas") or []
    vc = d.get("villa_count")
    vt = "".join(f"<span>{E(v)}</span>" for v in vs) or "<span>Details coming soon</span>"
    total = f"<b>{vc} villas</b> in total. " if vc else ""
    out.append(f'<div class="panel" id="villas"><h2>🏝️ Villa types</h2><p>{total}Main categories, by their official names:</p><div class="vtags">{vt}</div><p class="muted">Our villas score: <b>{r["s"]["villas"]}/10</b> — size, privacy, pools and design. <a href="{aff(r, "villas")}" rel="nofollow sponsored noopener" target="_blank">See every villa with live prices →</a></p></div>')
    rs = d.get("restaurants") or []
    rows = "".join(f'<tr><th>{E(x["name"])}</th><td>{E(x.get("style") or "")}</td></tr>' for x in rs)
    tbl = f'<table class="cmptable rtable"><thead><tr><th scope="col">Venue</th><th scope="col">Style</th></tr></thead><tbody>{rows}</tbody></table>' if rs else ""
    out.append(f'<div class="panel" id="dining"><h2>🍽️ Restaurants & bars</h2><p>{E(r["dining"])}</p>{tbl}<p class="muted">Dining score: <b>{r["s"]["dining"]}/10</b>. Venues change — check with the resort before planning a special dinner. See also: <a href="/best/food/">best resorts for food lovers</a>.</p></div>')
    hr = d.get("house_reef")
    hrt = E(hr) if hr else "We could not confirm house-reef details from official sources — ask the resort about snorkelling trips and where the nearest reef is."
    out.append(f'<div class="panel" id="reef"><h2>🐠 House reef & snorkelling</h2><p>{hrt}</p>{resort_water(r)}<p class="muted">Reef & snorkel score: <b>{r["s"]["reef"]}/10</b>. Compare: <a href="/best/snorkelling/">best resorts for snorkelling</a> · <a href="/blog/best-house-reefs-maldives/">house reef guide</a>.</p></div>')
    kc = d.get("kids_club")
    fam = f"{E(kc)}." if kc else ("Adults-only resort." if r["adults"] else "We could not confirm a kids' club from official sources.")
    out.append(f'<div class="panel" id="families"><h2>👨‍👩‍👧 Families & kids</h2><p><b>Kids&#39; club:</b> {fam}</p><p class="muted">Family score: <b>{r["s"]["family"]}/10</b>. Not ideal for: {E(r["notfor"])}. See <a href="/best/families/">best family resorts</a> and <a href="/blog/maldives-kids-clubs-compared/">every kids&#39; club compared</a>.</p></div>')
    sg = d.get("spa_gym")
    sgt = (E(sg) + " ") if sg else ""
    out.append(f'<div class="panel" id="wellness"><h2>💆 Spa, gym & wellness</h2><p>{sgt}{E(r["gym"])}</p><p class="muted">Gym & wellness score: <b>{r["s"]["fitness"]}/10</b>. See <a href="/best/gym-wellness/">best resorts for gym & wellness</a>.</p><h2 style="margin-top:22px">🛩️ Getting there</h2><p>{E(transfer_txt(r))}</p></div>')
    return "".join(out)

def wins_txt(a, b, wa, wb):
    "Batch 18: honest wording when one side (or neither) wins a criterion — no more 'wins on no single criterion' twice"
    if not wa and not wb: return f"{E(a['name'])} and {E(b['name'])} have identical sub-scores on all seven criteria, so the choice comes down to location, transfer and style"
    if not wb: return f"{E(a['name'])} is ahead on {', '.join(wa)} and behind on nothing"
    if not wa: return f"{E(b['name'])} is ahead on {', '.join(wb)} and behind on nothing"
    return f"{E(a['name'])} wins on {', '.join(wa)}; {E(b['name'])} wins on {', '.join(wb)}"
def rival_panel(r):
    x = rival(r)
    rows = "".join(f'<tr><th>{LABELS[k]}</th><td class="{"win" if r["s"][k] > x["s"][k] else ""}">{r["s"][k]}/10</td><td class="{"win" if x["s"][k] > r["s"][k] else ""}">{x["s"][k]}/10</td></tr>' for k in WEIGHTS)
    wa = [LABELS[k].lower() for k in WEIGHTS if r["s"][k] > x["s"][k]]
    wb = [LABELS[k].lower() for k in WEIGHTS if x["s"][k] > r["s"][k]]
    j = lambda l: ", ".join(l) if l else "no single criterion"
    yk = lambda z: "Yes" if has_kids(z) else "No / unconfirmed"
    extra = f'<tr><th>Restaurants & bars</th><td>{nrest(r) or "—"}</td><td>{nrest(x) or "—"}</td></tr><tr><th>Kids&#39; club</th><td>{yk(r)}</td><td>{yk(x)}</td></tr><tr><th>Transfer</th><td>{r["transfer"]} ~{r["mins"]} min</td><td>{x["transfer"]} ~{x["mins"]} min</td></tr>'
    pick = ("Pick " + E(r["name"])) if r["score"] >= x["score"] else ("On points " + E(x["name"]) + " edges it, but pick " + E(r["name"]))
    sw = "win" if r["score"] >= x["score"] else ""
    sx = "win" if x["score"] > r["score"] else ""
    return (f'<div class="panel" id="rival"><h2>⚔️ {E(r["name"])} vs its closest rival</h2>'
            f'<p>The resort most similar to {E(r["name"])} on our seven criteria and price level is <a href="/resorts/{x["slug"]}/"><b>{E(x["name"])}</b></a> ({x["score"]}/100).</p>'
            f'<div class="rivhead">{mini(r, "rival")}{mini(x, "rival")}</div>'
            f'<div style="overflow-x:auto"><table class="cmptable"><thead><tr><th></th><td><b>{E(r["name"])}</b></td><td><b>{E(x["name"])}</b></td></tr></thead><tbody>'
            f'<tr><th>MaldivesScore</th><td class="{sw}">{r["score"]}/100</td><td class="{sx}">{x["score"]}/100</td></tr>{rows}{extra}</tbody></table></div>'
            f'<p style="margin-top:14px"><b>Verdict:</b> {wins_txt(r, x, wa, wb)}. {pick} if you are after: {E(r["best"].lower())}.</p>'
            f'<p class="btnrow"><a class="btn btn-ghost" href="/vs/{vs_slug(r, x)}/">Full head-to-head →</a><a class="btn btn-ghost" href="/compare/?r={r["slug"]},{x["slug"]}">Open in compare tool</a></p>{rpick("vs", "⚖️ Compare " + E(r["name"]) + " with any other resort", "rpr", r["slug"])}</div>')

def nearest3(r): return sorted([x for x in RESORTS if x is not r], key=lambda x: sum(abs(x["s"][k]-r["s"][k]) for k in WEIGHTS) + abs(x["tier"]-r["tier"])*3)[:3]
def rivals3(r):
    "the three resorts most similar to r on sub-scores and price, with where r wins and loses against each"
    near = nearest3(r)
    def wl(x):
        w = [LABELS[k] for k in WEIGHTS if r["s"][k] > x["s"][k]]; l = [LABELS[k] for k in WEIGHTS if x["s"][k] > r["s"][k]]
        if not w and not l: return "Identical sub-scores", "Identical sub-scores"
        return (", ".join(w) or "Nothing"), (", ".join(l) or "Nothing")
    rows = "".join(f'<tr><th><a href="/resorts/{x["slug"]}/">{E(x["name"])}</a><small>{E(x["atoll"])} · {TIER[x["tier"]]} · {x["transfer"]} ~{x["mins"]} min</small></th><td class="{"win" if x["score"] > r["score"] else ""}">{x["score"]}</td><td>{E(wl(x)[0])}</td><td>{E(wl(x)[1])}</td><td><a class="btn btn-ghost sm" href="/vs/{vs_slug(r, x)}/">Head-to-head</a> <a class="btn btn-primary sm" href="{aff(x, "rivals3")}" rel="nofollow sponsored noopener" target="_blank">Prices</a></td></tr>' for x in near)
    return (f'<div class="panel" id="rivals"><h2>🥊 Why it wins (and loses) vs its 3 closest rivals</h2><p class="muted" style="margin-top:-6px">The three resorts whose sub-scores and price level are closest to {E(r["name"])} ({r["score"]}/100).</p>'
            f'<div style="overflow-x:auto"><table class="cmptable riv3"><thead><tr><th>Rival</th><td><b>Score</b></td><td><b>This resort wins on</b></td><td><b>Rival wins on</b></td><td></td></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="btnrow"><a class="btn btn-ghost" href="/compare/?r={r["slug"]},{near[0]["slug"]},{near[1]["slug"]}">Compare all three side by side</a></p></div>')

def best_lists():
    if not hasattr(best_lists, "c"): best_lists.c = {b["slug"]: best_list(b)[:10] for b in BESTS}
    return best_lists.c
def ranked_in(r):
    out = []
    for b in BESTS:
        l = best_lists()[b["slug"]]
        if r in l: out.append(f'<a class="rin" href="/best/{b["slug"]}/"><b>#{l.index(r)+1}</b> {b["emoji"]} {E(b["title"])}</a>')
    return out
def podium_badges(r):
    out = []
    for b in BESTS:
        l = best_lists()[b["slug"]]
        if r in l[:3]: out.append((l.index(r), f'<a class="rbadge" href="/best/{b["slug"]}/">{["🥇","🥈","🥉"][l.index(r)]} #{l.index(r)+1} for {E(b["title"].lower())}</a>'))
    uw = f'<a class="rbadge" href="/blog/underwater-maldives-undersea-restaurants-spas/">🌊 {"Underwater spa room" if r["slug"] == "huvafen-fushi" else "Undersea dining"}</a>' if r["slug"] in UNDER else ""
    return "".join(x for _, x in sorted(out, key=lambda t: t[0])[:4]) + uw
GUIDE_LISTS = {"Families": ["families","all-inclusive","value"], "Romance": ["honeymoon","overwater","ultra-luxury"], "Snorkelling": ["snorkelling","diving","overwater"], "Wellness": ["gym-wellness","ultra-luxury","honeymoon"], "Value": ["value","all-inclusive","no-seaplane"], "Food": ["food","ultra-luxury","honeymoon"], "Money": ["all-inclusive","value","families"], "Planning": ["honeymoon","families","no-seaplane"]}
def rel_lists(cat):
    bs = [next(b for b in BESTS if b["slug"] == s_) for s_ in GUIDE_LISTS.get(cat, ["honeymoon","families","snorkelling"])]
    return '<div class="panel rellists"><h2>Rankings for this trip</h2><div class="bmore">' + "".join(f'<a href="/best/{x["slug"]}/"><span>{x["emoji"]}</span><b>Best for {E(x["title"].lower())}</b><small>#1 {E(best_top(x)["name"])} · {len(best_lists()[x["slug"]])} ranked</small></a>' for x in bs) + '</div></div>'
MANTA = {5, 6, 7, 8, 9, 10}
def month_strip(r):
    surf = "surf" in r["tags"]
    cells = ""
    for i, m in enumerate(MONTHS):
        cls = "dry" if m[1].startswith("Dry") else "wet" if m[1].startswith("Wet") else "tr"
        ic = ""
        if r["atoll"] == "Baa" and i in MANTA: ic += "🐋"
        if r["atoll"] == "South Ari": ic += "🦈"
        if surf and 2 <= i <= 9: ic += "🏄"
        if m[2] in ("Low", "Shoulder", "Low–shoulder"): ic += "💸"
        cells += f'<a class="ms {cls}" href="{murl(i)}" title="{m[0]}: {E(m[1])}, prices {E(m[2])}"><b>{m[0][:3]}</b><span>{ic or "&nbsp;"}</span></a>'
    leg = '<p class="mleg"><i class="dry"></i>Dry <i class="tr"></i>Transition <i class="wet"></i>Wet · 💸 lower prices' + (' · 🐋 Hanifaru manta season (roughly Jun–Nov)' if r["atoll"] == "Baa" else "") + (' · 🦈 whale sharks possible year-round' if r["atoll"] == "South Ari" else "") + (' · 🏄 surf season (roughly Mar–Oct)' if surf else "") + '</p>'
    return f'<div class="mstrip">{cells}</div>{leg}'
def fit_chips(r):
    s = r["s"]; late = not any(x in r["transfer"] for x in ["Seaplane", "flight"])
    rows = [("Couples & honeymoons", r["adults"] or "romance" in r["tags"] or s["villas"] >= 9),
            ("Families with kids", has_kids(r) and s["family"] >= 8),
            ("Snorkellers", s["reef"] >= 8),
            ("Food lovers", s["dining"] >= 9),
            ("Fitness fans", s["fitness"] >= 9),
            ("Late-night arrivals", late),
            ("Value seekers", s["value"] >= 7)]
    if "surf" in r["tags"]: rows.append(("Surfers", True))
    return '<div class="fit">' + "".join(f'<span class="{"y" if ok else "n"}">{"✓" if ok else "–"} {E(t)}</span>' for t, ok in rows) + '</div>'
def fit_panel(r):
    ri = ranked_in(r)
    rin = (f'<h3>Where it ranks</h3><div class="rins">{"".join(ri)}</div>') if ri else '<p class="muted">Not in the top 8 of any of our trip-type rankings — it shines for a narrower kind of traveller (see “Perfect for” above).</p>'
    return (f'<div class="panel" id="fit"><h2>🎯 Is it right for you?</h2><p class="muted" style="margin-top:-6px">Quick fit, based on our sub-scores and verified facts (✓ = a strength, – = look elsewhere if this is your priority).</p>{fit_chips(r)}{rin}'
            f'<h3>Best months to go</h3>{month_strip(r)}<p class="atollbox" style="margin:12px 0 0">🗓️ <b>Its best months on our month-by-month rankings:</b> {rmonths_html(r)}. Each month page ranks every resort for that month.</p></div>')
def guest_panel(r):
    b = bkd(r)
    if not b:
        return f'<div class="panel" id="guests"><h2>⭐ Guest score</h2><p>{E(r["name"])} is not listed on Booking.com, so we cannot show an independent guest score or licensed photos. Our MaldivesScore ({r["score"]}/100) is unaffected — it is an editorial rating on fixed criteria.</p></div>'
    scored = sorted([x for x in RESORTS if bkd(x)], key=lambda x: -bkd(x)["score"])
    pos = 1 + sum(1 for x in scored if bkd(x)["score"] > b["score"])
    diff = b["score"] - BKAVG
    sm = b["reviews"] < SMALL
    w = 100 * (b["score"] - 7) / 3
    return (f'<div class="panel" id="guests"><h2>⭐ Guest score in context</h2><div class="gsc"><div class="gsb"><b>{b["score"]:.1f}</b><span>/10 on Booking.com</span></div><div style="flex:1;min-width:220px">'
            f'<div class="gbar" role="img" aria-label="Guest score {b["score"]:.1f} on a 7 to 10 scale, average {BKAVG:.1f}"><i style="width:{max(2,min(100,w)):.0f}%"></i><u style="left:{100*(BKAVG-7)/3:.0f}%" title="Average {BKAVG:.1f}"></u></div><div class="gax"><span>7.0</span><span>avg {BKAVG:.1f}</span><span>10</span></div>'
            f'<p style="margin:10px 0 0">From <b>{b["reviews"]} verified Booking.com reviews</b> — <b>{"+" if diff >= 0 else ""}{diff:.1f}</b> vs the {BKAVG:.1f} average of the {len(scored)} resorts we track there (#{pos} of {len(scored)}). Our editorial rank: <b>#{r["rank"]}</b> of {len(RESORTS)}.</p>'
            + (f'<p class="warn">⚠️ Small sample: with fewer than {SMALL} reviews, one stay can move this number a lot. Lean on our sub-scores and the facts on this page.</p>' if sm else "")
            + f'<p class="muted" style="margin:8px 0 0">Guest scores measure how happy past guests were; the MaldivesScore compares resorts on fixed criteria. <a href="/methodology/#guest-vs-ours">How the two compare →</a> · <a href="/best/guest-favourites/">Guest favourites ranking</a></p></div></div></div>')

def sources_panel(r):
    src = r["d"].get("sources") or []
    if not src: return ""
    unc = r["d"].get("unconfirmed") or []
    unc_html = ('<div class="panel unc" id="unconfirmed"><h2>🔍 What we could not fully confirm</h2><p class="sub">Where sources disagree or stay silent we say so here instead of guessing — see our <a href="/methodology/#corrections">corrections policy</a>.</p><ul class="ticks">' + "".join(f"<li>{E(x)}</li>" for x in unc) + '</ul></div>') if unc else ""
    return unc_html + '<p class="srcs">Facts on this page checked against: ' + " · ".join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(dom(u))}</a>' for u in src) + '. Scores are MaldivesScore editorial ratings.</p>'


def achips_html(atolls=None):
    return '<div class="bmore">' + "".join(f'<a href="/atolls/{aslug(a)}/"><span>📍</span><b>{E(a)}</b><small>{len(alist(a))} resort{"s" if len(alist(a))!=1 else ""} · #1 {E(alist(a)[0]["name"])}</small></a>' for a in (atolls or ATOLLS)) + '</div>'
def loc_extra(r):
    a = r["atoll"]; l = alist(a); pos = l.index(r) + 1; fa = ATOLL_FACTS[a]
    oth = [x for x in l if x is not r]
    return (f'<p><b>{E(r["name"])}</b> is in <a href="/atolls/{aslug(a)}/">{E(a)} Atoll</a>. {E(ATOLL_INFO[a][2])}</p><div class="apos"><span>#{pos} of {len(l)} in {E(a)}</span><span>{RNAME[REGION[a]]} atolls</span><span>Atoll avg {astat(a)["avg"]}/100</span></div>'
            f'<p>{E(transfer_txt(r))}</p><p class="muted" style="font-size:14px">Administrative atoll: <b>{E(fa[0])}</b> · traditional name: {E(fa[1])} · capital {E(fa[2])}. Nearest airport for guests: {E(fa[3])}.</p>'
            + (f'<p class="muted">Compare {E(a)} with nearby <a href="/atolls/{aslug(neighbours(a)[0])}/">{E(neighbours(a)[0])}</a> and <a href="/atolls/{aslug(neighbours(a)[1])}/">{E(neighbours(a)[1])}</a>, or see <a href="/atolls/">the atoll map</a>.</p>'))
def loc_minis(r):
    oth = [x for x in alist(r["atoll"]) if x is not r][:4]
    if not oth: return f'<p class="muted" style="margin:14px 0 0">{E(r["name"])} is the only {E(r["atoll"])} Atoll resort we score so far.</p>'
    return f'<h3 style="margin:20px 0 10px">Other {E(r["atoll"])} resorts we score</h3><div class="minis">' + "".join(mini(x, "resort-atoll") for x in oth) + '</div>'

TRIPS = [("honeymoon", "💑 Honeymoon", "maldives-honeymoon-guide"), ("families", "👨‍👩‍👧 Families", "maldives-with-kids"), ("value", "💸 Budget & value", "maldives-on-a-budget"), ("all-inclusive", "🍹 All-inclusive", "all-inclusive-maldives-resorts-guide")]
def trip_rank(r, b):
    lst = best_list(BESTS_BY[b])
    return (lst.index(r) + 1, len(lst)) if r in lst else (None, len(lst))
def trip_verdict(n, t):
    if not n: return ("Not a match", "no")
    if n <= 3: return ("Top 3 pick", "top")
    if n <= max(8, t // 4): return ("Strong choice", "good")
    return ("Can work", "ok")
def trip_panel(r):
    cells = ""
    for b, lab, g in TRIPS:
        n, t = trip_rank(r, b)
        v, c = trip_verdict(n, t)
        cells += f'<div class="trip {c}"><span>{lab}</span><b>{v}</b><small>{f"#{n} of {t} in our ranking" if n else "Not in this ranking"}</small><a href="/best/{b}/">Ranking</a> · <a href="/blog/{g}/">Guide</a></div>'
    ai = AI_PLANS.get(r["slug"])
    aip = (f'<p class="aiplan">🍹 <b>All-inclusive plan:</b> {E(ai["plan"])} — ' + "; ".join(E(x) for x in ai["inc"][:3]) + f'. <a href="{ai["src"]}" rel="nofollow noopener" target="_blank">Resort source</a> · <a href="/blog/all-inclusive-maldives-resorts-guide/">How plans compare</a></p>') if ai else ""
    return f'<div class="panel" id="trip"><h2>🧭 Is it right for your trip?</h2><p class="muted" style="margin-top:-6px">Where {E(r["name"])} lands in our four trip-type rankings, with the pillar guide for each.</p><div class="trips">{cells}</div>{aip}</div>'
def detail(r):
    sim = sorted([x for x in RESORTS if x is not r], key=lambda x: -(len(set(x["tags"]) & set(r["tags"]))*10 + x["score"]/10))[:3]
    strong = sorted(WEIGHTS, key=lambda k: -r["s"][k])[:3]
    weak = min(WEIGHTS, key=lambda k: r["s"][k])
    faqs = [
      (f"Is {r['name']} worth it?", f"{r['name']} scores {r['score']}/100 on MaldivesScore, ranking #{r['rank']} of {len(RESORTS)}. It is strongest on {', '.join(LABELS[k].lower() for k in strong)}. {r['why']}"),
      (f"How do you get to {r['name']}?", f"From Velana International Airport (Malé) the transfer is by {r['transfer'].lower()}, roughly {r['mins']} minutes. " + late_ok(r)[1]),
      (f"Does {r['name']} have a good gym?", f"{r['gym']} Our gym & wellness score: {r['s']['fitness']}/10."),
      (f"Is {r['name']} good for families?", f"Family score: {r['s']['family']}/10. Best for: {r['best']}. Not ideal for: {r['notfor']}."),
    ]
    dd = r["d"]
    if r.get("formerly"): faqs.insert(1, (f"Is {r['name']} the same as {r['formerly']}?", f"Yes — {r['name']} was previously known as {r['formerly']}. Older reviews and booking sites may still use the old name."))
    if dd.get("villas"): faqs.append((f"What villa types does {r['name']} have?", ("It has " + str(dd["villa_count"]) + " villas. " if dd.get("villa_count") else "") + "Main categories: " + ", ".join(dd["villas"]) + "."))
    if dd.get("restaurants"): faqs.append((f"How many restaurants does {r['name']} have?", f"We list {nrest(r)} restaurants and bars: " + ", ".join(x["name"] for x in dd["restaurants"]) + "."))
    if dd.get("kids_club"): faqs.append((f"Does {r['name']} have a kids' club?", dd["kids_club"] + "."))
    if dd.get("house_reef"): faqs.append((f"Does {r['name']} have a house reef?", dd["house_reef"]))
    if r["slug"] in OC.SURF:
        sf = OC.SURF[r["slug"]]; faqs.append((f"Can you surf at {r['name']}?", f"Yes. Surf is run by {sf['provider']}; breaks: {', '.join(sf['breaks'])}. {sf['access']}. {sf['level']}."))
    if r["atoll"] == "Baa": faqs.append((f"Can you see manta rays from {r['name']}?", "It is in Baa Atoll, home to Hanifaru Bay — a snorkel-only Marine Protected Area famous for manta feeding aggregations, roughly May to November. Visits are guided and capped; ask the resort to book."))
    elif r["atoll"] == "South Ari": faqs.append((f"Can you swim with whale sharks from {r['name']}?", "It is in South Ari Atoll, whose outer reef is known for whale-shark encounters year-round, usually on snorkel trips. Sightings are never guaranteed; ask the resort about excursions."))
    if r["slug"] in AI_PLANS: faqs.append((f"Is {r['name']} all-inclusive?", f"Yes — its plan is called {AI_PLANS[r['slug']]['plan']}. It includes " + "; ".join(AI_PLANS[r['slug']]['inc']) + ". Check the current terms with the resort before booking."))
    faqs.append((f"When is the best time to visit {r['name']}?", f"{best_months(r).split(' · ')[0]}. On our month-by-month rankings it does best in " + ", ".join(f"{MONTHS[i][0]} (#{mrank(i)[r['slug']]} of {len(RESORTS)})" for i in rmonths(r)) + "."))
    faqs.append(cost_faq(r))
    rv_ = rival(r); faqs.append((f"What is the closest alternative to {r['name']}?", f"On our scores, the most similar resort is {rv_['name']} ({rv_['score']}/100, {rv_['atoll']} Atoll)."))
    ld = [{"@context":"https://schema.org","@type":"Hotel","name":r["name"],**({"alternateName":r["formerly"]} if r.get("formerly") else {}),"address":{"@type":"PostalAddress","addressRegion":f"{r['atoll']} Atoll","addressCountry":"MV"},"priceRange":TIER[r["tier"]],"url":f"{SITE}/resorts/{r['slug']}/",**({"numberOfRooms":dd["villa_count"]} if dd.get("villa_count") else {}),**({"image":[{"@type":"ImageObject","contentUrl":u,"url":u,"creditText":"Booking.com","copyrightNotice":"Photo supplied via Booking.com (affiliate content)","caption":f"{r['name']}, Maldives — photo {i+1}"} for i,u in enumerate(BK[r["slug"]]["photos"][:5])]} if BK.get(r["slug"]) else {}),"amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n,v in [("Kids' club",has_kids(r)),("Restaurant",nrest(r)>0),("Spa",bool(dd.get("spa_gym"))),("House reef",bool(dd.get("house_reef")))] if v],"review":{"@type":"Review","author":{"@type":"Organization","name":"MaldivesScore"},"reviewRating":{"@type":"Rating","ratingValue":r["score"],"bestRating":100,"worstRating":0},"reviewBody":r["why"]}},
          crumbs_ld([("Home","/"),("Resorts","/#resorts"),(f"{r['atoll']} Atoll",f"/atolls/{aslug(r['atoll'])}/"),(r["name"],f"/resorts/{r['slug']}/")]),
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]
    avg = {k: sum(x["s"][k] for x in RESORTS)/len(RESORTS) for k in WEIGHTS}
    avg_rows = "".join(f'<tr><th>{LABELS[k]}</th><td>{r["s"][k]}/10</td><td>{avg[k]:.1f}</td><td class="{"up" if r["s"][k]>=avg[k] else "down"}">{"+" if r["s"][k]>=avg[k] else ""}{r["s"][k]-avg[k]:.1f}</td></tr>' for k in WEIGHTS)
    avg_panel = f'<div class="panel"><h2>📊 vs the Maldives average</h2><p style="color:var(--muted);margin-top:-6px">How {E(r["name"])} compares with the average of all {len(RESORTS)} resorts we score.</p><table class="avgt"><thead><tr><th></th><th>This resort</th><th>Average</th><th>Diff.</th></tr></thead><tbody>{avg_rows}</tbody></table></div>'
    extra_panel = (f'<div class="panel"><h2>✅ Good to know</h2><ul class="ticks">' + "".join(f"<li>{E(x)}</li>" for x in r["extra"]) + '</ul></div>') if r.get("extra") else ""
    allvs = vs_for(r)
    vs_links = (f'<h2 class="h2" style="margin-top:44px" id="h2h">Every head-to-head for {E(r["name"])} ({len(allvs)})</h2><p class="sub">Each one with a bottom line, score-by-score bars and a “pick this if” verdict.</p><div class="vspop">' + "".join(vs_tile(k, x, y) for k, (x, y) in allvs[:12]) + '</div>' + (f'<p><a href="/vs/?q={_q(r["name"])}#all">All {len(allvs)} match-ups for {E(r["name"])} →</a></p>' if len(allvs) > 12 else "")) if allvs else ""
    bkline = (" · Booking.com " + format(BK[r["slug"]]["score"], ".1f") + (f" ({BK[r['slug']]['reviews']} rev.)" if BK[r["slug"]]["reviews"] < SMALL else "")) if BK.get(r["slug"], {}).get("score") else ""
    i = r["rank"] - 1
    prv = RESORTS[i-1] if i > 0 else None; nxt = RESORTS[i+1] if i+1 < len(RESORTS) else None
    prevnext = (f'<a href="/resorts/{prv["slug"]}/">← #{prv["rank"]} {E(prv["name"])}</a>' if prv else '<span></span>') + (f'<a href="/resorts/{nxt["slug"]}/">#{nxt["rank"]} {E(nxt["name"])} →</a>' if nxt else '<span></span>')
    return head(f"{r['name']} Review {YEAR}: Villas, Food, Reef & Transfer ({r['score']}/100)", f"{r['name']} ({r['atoll']} Atoll) scored {r['score']}/100. Villas, house reef, dining, gym, service, value and family scores — plus who it's best for.", f"/resorts/{r['slug']}/", f'<script type="application/ld+json">{json.dumps(ld)}</script>' + (f'<link rel="preload" as="image" href="{photo(r,0)}" fetchpriority="high">' if photo(r,0) else ""), og=photo(r,0)) + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/atolls/{aslug(r['atoll'])}/">{r['atoll']} Atoll</a> / {E(r['name'])}</div>
<span class="pill">#{r['rank']} of {len(RESORTS)} · {r['atoll']} Atoll · {TIER_TXT[r['tier']]}</span>{f' <span class="pill newpill">✨ New review · {added_txt(r)}</span>' if is_new(r) else ''}<h1 style="font-size:clamp(34px,5vw,60px);margin:14px 0 10px">{E(r['name'])}</h1>{f'<p class="formerly fh">Formerly {E(r["formerly"])}</p>' if r.get("formerly") else ''}<p style="font-size:19px;opacity:.88;max-width:700px;margin:0">{E(r['why'])}</p>{('<div class="rbadges">' + podium_badges(r) + '</div>') if podium_badges(r) else ''}<div class="dtools"><a class="btn btn-primary hcta" href="{aff(r,'hero')}" rel="nofollow sponsored noopener" target="_blank">Check prices{(' · guests ' + format(BK[r['slug']]['score'],'.1f')) if BK.get(r['slug'],{}).get('score') else ''}</a><button class="btn btn-ghost" data-addcmp="{r['slug']}">⚖️ Compare</button><button class="btn btn-lagoon" data-share="{E(r['name'])} scores {r['score']}/100 on MaldivesScore">↗ Share</button><button class="btn btn-ghost favbig" data-fav="{r['slug']}" aria-pressed="false">♥ Save</button></div><p class="updt">✔️ Facts checked {datetime.date.today().strftime('%B %Y')} against {len(r["d"].get("sources") or []) or "the resort's"} official source{"s" if len(r["d"].get("sources") or []) != 1 else ""} · scores reviewed {datetime.date.today().strftime('%B %Y')} · <a href="/methodology/">how we score</a></p></div></section>
<div class="wrap"><div class="dgrid"><div>
{gallery(r)}{secnav(r)}{glance(r)}
<div class="panel radarp" id="overview"><div><h2>Score profile</h2><p style="color:var(--muted)">The shape of {E(r['name'])} across our seven criteria (teal), against the average of all {len(RESORTS)} resorts (grey). A bigger, rounder shape means an all-rounder; spikes show specialities.</p></div>{radar([({k: round(sum(x["s"][k] for x in RESORTS)/len(RESORTS),1) for k in WEIGHTS}, "#9aa9b1"), (r["s"], "#17c3b2")]).replace('aria-label="Score profile: ', 'aria-label="Score profile of ' + E(r['name']) + ' vs average: ')}</div>
<div class="panel"><h2>Why it scores {r['score']}</h2><p>{E(r['why'])}</p><p><b>Where it shines:</b> {', '.join(LABELS[k] for k in strong)}. <b>Weakest area:</b> {LABELS[weak]} ({r['s'][weak]}/10).</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px"><div style="background:#ecfaf7;border-radius:14px;padding:16px"><b>👍 Perfect for</b><br>{E(r['best'])}</div><div style="background:#fff1ef;border-radius:14px;padding:16px"><b>👎 Skip if</b><br>{E(r['notfor'])}</div></div></div>
{avail(r, "avail-main", "Check availability at " + r["name"], "avmob")}{fit_panel(r)}{trip_panel(r)}{guest_panel(r)}{price_panel(r)}{tcalc(r, "calc")}{rdetails(r)}<div class="panel" id="location"><h2>📍 Where it is</h2><div class="agrid sm">{atoll_map(r['atoll'])}<div><p><b>{E(r['name'])}</b> is in <a href="/atolls/{aslug(r['atoll'])}/">{E(r['atoll'])} Atoll</a>. {E(ATOLL_INFO.get(r['atoll'],(0,0,""))[2])}</p><p>{E(transfer_txt(r))}</p>{loc_extra(r)}</div></div>{loc_minis(r)}</div>{rival_panel(r)}{rivals3(r)}
{extra_panel}{avg_panel}<div class="panel faq" id="faq"><h2>FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in faqs)}</div>{sources_panel(r)}
</div><aside><div class="sticky"><div class="panel"><div class="bigscore"><span class="ring">{ring(r['score'],110,10,'#17c3b2','#e9efef').replace('rgba(6,42,61,.55)','#fff')}<span class="val" aria-hidden="true">{r['score']}</span></span><div><b style="font-size:18px">MaldivesScore</b><br><span style="color:var(--muted)">Rank #{r['rank']} of {len(RESORTS)}</span></div></div><div style="margin-top:18px">{bars(r, True)}</div>
<dl class="kv" style="margin-top:18px"><dt>Atoll</dt><dd>{r['atoll']}</dd><dt>Transfer</dt><dd>{r['transfer']} · ~{r['mins']} min</dd><dt>Price</dt><dd>{TIER[r['tier']]} · {TIER_TXT[r['tier']]}</dd><dt>Adults-only</dt><dd>{'Yes' if r['adults'] else 'No'}</dd><dt>Best months</dt><dd><a href="/when-to-go/">{best_months(r)}</a></dd></dl><p class="checked">✓ Facts last checked {datetime.date.today().strftime('%B %Y')}{(' · first scored ' + added_txt(r)) if r.get('added') else ''} · Scores are editorial</p>
{avail(r, "detail", "Check availability", "avside")}
<a class="btn btn-ghost" style="width:100%;justify-content:center;margin-top:10px" href="/compare/?r={r['slug']},{sim[0]['slug']},{sim[1]['slug']}">Compare with similar</a></div></div></aside></div>
<section style="padding-top:20px"><h2 class="h2">Similar resorts</h2><div class="grid">{"".join(card(x) for x in sim)}</div>{vs_links}
<nav class="prevnext" aria-label="Ranking navigation">{prevnext}</nav></section></div>
<span hidden id="rv" data-slug="{r['slug']}" data-name="{E(r['name'])}" data-score="{r['score']}"></span><div class="mbar" id="mbar"><div><b>{E(r['name'])}</b><span>MaldivesScore {r['score']}/100{bkline} · {TIER[r['tier']]}</span></div><button type="button" class="tripchip" data-tripchip>📅 Add dates</button><a class="btn btn-primary" href="{aff(r,'mbar')}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div>''' + foot()

def _cmp_facts(r):  # Batch 27 (ROADMAP 69): official facts.json numbers in the compare tool
    if not hasattr(_cmp_facts, "j"): _cmp_facts.j = json.load(open("facts.json"))
    f = _cmp_facts.j.get(r["slug"])
    v = (f or {}).get("villas") or []
    sz = [x["size_m2"] for x in v if isinstance(x.get("size_m2"), (int, float))]
    pools = [x for x in v if x.get("private_pool") in (True, False)]
    big = max(v, key=lambda x: x.get("size_m2") or 0) if v else None
    return dict(fc=len(v) or 0, fz=(f"{min(sz)}–{max(sz)} m²" if len(sz) > 1 and min(sz) != max(sz) else f"{sz[0]} m²" if sz else ""), fzmax=max(sz) if sz else 0,
                fp=(sum(1 for x in pools if x["private_pool"]) if pools else None), fo=(big or {}).get("max_occupancy") or "", fv=len((f or {}).get("restaurants") or []) or 0,
                sg=r["d"].get("spa_gym") or "")
def compare():
    data = {r["slug"]: dict(n=r["name"], s=r["score"], r=r["rank"], a=r["atoll"], t=r["transfer"], m=r["mins"], p=TIER[r["tier"]], ti=r["tier"], sub=r["s"], g=r["gym"], d=r["dining"], b=r["best"], no=r["notfor"], h=r["highlight"], ph=photo(r,0) or "", ar="" if photo(r,0) else art(r["slug"]), u=aff(r,"compare"), vt=", ".join(r["d"].get("villas") or []) or "—", rs=", ".join(x["name"] for x in r["d"].get("restaurants") or []) or "—", kc=r["d"].get("kids_club") or ("Adults-only" if r["adults"] else "Not confirmed"), hr=r["d"].get("house_reef") or "Not confirmed", sf=((OC.SURF[r["slug"]]["provider"] + " · " + ", ".join(OC.SURF[r["slug"]]["breaks"][:3])) if r["slug"] in OC.SURF else ""), ml=("Mantas — Hanifaru Bay (roughly May–Nov)" if r["atoll"] == "Baa" else "Whale sharks — year-round" if r["atoll"] == "South Ari" else "Mantas — Manta Point (roughly May–Oct)" if r["atoll"] == "North Malé" else ""), gs=(bkd(r) or {}).get("score") or 0, gn=(bkd(r) or {}).get("reviews") or 0,
                          ad=1 if r["adults"] else 0, ow=1 if has_water(r) else 0, vc=r["d"].get("villa_count") or 0, nr=nrest(r), lt=1 if late_ok(r)[0] else 0, bm=best_months(r), cu=aff(r, "compare-bar"), near=[x["slug"] for x in nearest3(r)], **_cmp_facts(r)) for r in RESORTS}
    vsk = sorted(vs_pairs().keys())
    opts = "".join(f'<option value="{r["slug"]}">{E(r["name"])} ({r["score"]})</option>' for r in sorted(RESORTS, key=lambda x: x["name"]))
    pairs = sorted(vs_pairs().items(), key=lambda kv: -(kv[1][0]["score"] + kv[1][1]["score"]))[:8]
    vspop = "".join(vs_tile(k, a, b) for k, (a, b) in pairs)
    js = '''<script>const D=__D__,L=__L__,VS=new Set(__VS__),SM=__SM__;
const sels=[...document.querySelectorAll('.pick')];const p=new URLSearchParams(location.search);const init=(p.get('r')||'soneva-jani,joali-maldives,gili-lankanfushi').split(',');
sels.forEach((s,i)=>{s.value=init[i]||'';s.onchange=draw});const K=Object.keys(L),C=['#17c3b2','#ff6b5a','#f4b942','#7a5cff'];
const vslug=(a,b)=>[a,b].sort().join('-vs-');
function draw(){const ks=sels.map(s=>s.value).filter(k=>D[k]);history.replaceState(null,'','?r='+ks.join(','));const R=ks.map(k=>({...D[k],k}));
const best=f=>Math.max(...R.map(f));
const row=(lab,f,num,cmp)=>{const vals=R.map(r=>String(f(r)));const same=R.length>1&&vals.every(v=>v===vals[0]);const key=cmp||f;return `<tr class="${same?'same':''}"><th class="rh" scope="row">${lab}</th>${R.map(r=>`<td class="${num&&R.length>1&&!same&&key(r)===best(key)?'win':''}">${num&&R.length>1&&!same&&key(r)===best(key)?'<span class="sr">Best: </span>':''}${num?f(r)+(num===2?'/10':''):f(r)}</td>`).join('')}</tr>`};
let h=`<caption class="sr">Side-by-side comparison of ${R.map(r=>r.n).join(', ')}</caption><thead><tr><th class="rh" scope="col"><span class="sr">Criterion</span></th>${R.map(r=>`<th scope="col"><div class="chd">${r.ph?`<img class="cph" src="${r.ph}" alt="${r.n}" loading="lazy" referrerpolicy="no-referrer">`:r.ar}<b class="serif" style="font-size:20px">${r.n}</b><span class="chs">${r.s}/100 · #${r.r} · ${r.a}</span><a href="/resorts/${r.k}/">Full review →</a><a class="btn btn-primary sm" href="${r.u}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></th>`).join('')}</tr></thead><tbody>`+row('MaldivesScore',r=>r.s,1)+row('Booking.com guests',r=>r.gs?`<b>${r.gs.toFixed(1)}</b>/10 · ${r.gn} reviews${r.gn<SM?' <small class="few">small sample</small>':''}`:'Not on Booking.com',1,r=>r.gs)+row('Rank',r=>'#'+r.r)+row('Highlight',r=>'★ '+r.h);
for(const k in L)h+=row(L[k],r=>r.sub[k],2);
h+=row('Atoll',r=>`<a href="/atolls/${r.a.toLowerCase().replace('é','e').replace(/ /g,'-')}/">${r.a}</a>`)+row('Transfer',r=>r.t+' · ~'+r.m+' min',1,r=>-r.m)+row('Late arrival OK',r=>r.lt?'Yes — speedboat':'No — daylight transfer',1,r=>r.lt)+row('Price',r=>r.p,1,r=>-r.ti)+row('Adults-only',r=>r.ad?'Yes':'No')+row('Overwater villas',r=>r.ow?'Yes':'No')+row('Number of villas',r=>r.vc||'Not stated')+row('Restaurants & bars',r=>r.nr?r.nr+' — '+r.rs:'—',1,r=>r.nr)+row('Villa categories (official)',r=>r.fc||'Not published',1,r=>r.fc||0)+row('Villa sizes (official)',r=>r.fz||'Not published',1,r=>r.fzmax||0)+row('Categories with a private pool',r=>r.fp===null?'Not published':r.fp+(r.fc?' of '+r.fc:''),1,r=>r.fp||0)+row('Largest villa sleeps',r=>r.fo||'Not published')+row('Restaurants & bars (official list)',r=>r.fv||'Not published',1,r=>r.fv||0)+row('Spa & gym',r=>r.sg||'Not confirmed')+row('Gym',r=>r.g)+row('Dining',r=>r.d)+row('Villa types',r=>r.vt)+row("Kids' club",r=>r.kc)+row('House reef',r=>r.hr)+row('Surf programme',r=>r.sf||'None confirmed',1,r=>r.sf?1:0)+row('Big marine life nearby',r=>r.ml||'—')+row('Best months',r=>r.bm)+row('Best for',r=>r.b)+row('Skip if',r=>r.no)+'</tbody>';
const t=document.getElementById('ct');t.innerHTML=h;t.classList.toggle('diffonly',document.getElementById('cdiff').checked);
const vd=document.getElementById('cverdict');if(R.length>1){const top=R.reduce((a,b)=>b.s>a.s?b:a);const wins=r=>K.filter(k=>R.every(o=>o===r||r.sub[k]>o.sub[k])).map(k=>L[k].toLowerCase());
const spread=K.map(k=>[k,Math.max(...R.map(r=>r.sub[k]))-Math.min(...R.map(r=>r.sub[k]))]).sort((a,b)=>b[1]-a[1])[0];
const tie=R.filter(r=>r.s===top.s).length>1;
vd.hidden=false;vd.innerHTML=`<h2>Verdict</h2><p>${tie?`<b>${R.filter(r=>r.s===top.s).map(r=>r.n).join('</b> and <b>')}</b> share the highest MaldivesScore (${top.s}/100) — your trip decides.`:`<b>${top.n}</b> has the highest MaldivesScore (${top.s}/100).`}${spread[1]>0?` The biggest difference is <b>${L[spread[0]].toLowerCase()}</b> (${R.map(r=>r.n+' '+r.sub[spread[0]]).join(' · ')}).`:''}</p><div class="vspicks" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">${R.map(r=>{const w=wins(r);return `<div class="panel" style="margin:0"><span class="kicker">Pick this if…</span><h3 style="margin:4px 0 6px">${r.n}</h3><p style="margin:0 0 8px">${w.length?'Outright winner on '+w.join(', ')+'.':'No outright wins — a solid all-rounder in this group.'}${r.lt&&!R.every(o=>o.lt)?' Easiest for late arrivals.':''}</p><p class="muted" style="margin:0 0 10px"><b>Best for:</b> ${r.b}</p><a class="btn btn-primary sm" href="${r.u}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div>`}).join('')}</div>`;
const links=[];for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const s=vslug(R[i].k,R[j].k);if(VS.has(s))links.push(`<a class="chip" href="/vs/${s}/">⚖️ ${R[i].n} vs ${R[j].n}</a>`)}
if(links.length)vd.innerHTML+=`<h3 style="margin:18px 0 8px">Full head-to-head pages</h3><div class="cvs">${links.join('')}</div>`}else vd.hidden=true;
const sg=document.getElementById('csugg');if(R.length&&R.length<4){const have=new Set(ks);const opts=[];R.forEach(r=>r.near.forEach(n=>{if(!have.has(n)&&!opts.includes(n))opts.push(n)}));sg.hidden=false;sg.innerHTML=`<b>Add a close rival:</b>`+opts.slice(0,4).map(n=>`<button type="button" class="chip" data-add="${n}">+ ${D[n].n} (${D[n].s})</button>`).join('');sg.querySelectorAll('[data-add]').forEach(b=>b.onclick=()=>{const e=sels.find(s=>!D[s.value]);if(e){e.value=b.dataset.add;draw()}})}else sg.hidden=true;
drawRadar(R);const cb=document.getElementById('cbar');if(cb){cb.hidden=!R.length;cb.innerHTML=R.map((r,j)=>`<div class="cbi" style="--dot:${C[j]}"><i style="background:${C[j]}"></i><b>${r.n}</b><a class="btn ${j?'btn-ghost':'btn-primary'} sm" href="${r.cu}" rel="nofollow sponsored noopener" target="_blank">Prices</a></div>`).join('')}}
function drawRadar(R){const S=320,cx=S/2,cy=S/2,Rr=S/2-62,n=K.length;const pt=(i,v)=>[cx+Rr*v/10*Math.sin(2*Math.PI*i/n),cy-Rr*v/10*Math.cos(2*Math.PI*i/n)];
let g='';[2.5,5,7.5,10].forEach(l=>g+=`<polygon points="${K.map((_,i)=>pt(i,l).map(x=>x.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="#e6ded1"/>`);
K.forEach((k,i)=>{const p=pt(i,10),q=pt(i,12.8);g+=`<line x1="${cx}" y1="${cy}" x2="${p[0].toFixed(1)}" y2="${p[1].toFixed(1)}" stroke="#e6ded1"/><text x="${q[0].toFixed(1)}" y="${(q[1]+4).toFixed(1)}" text-anchor="middle" font-size="11.5" fill="#5d707b" font-weight="600">${L[k]}</text>`});
R.forEach((r,j)=>g+=`<polygon points="${K.map((k,i)=>pt(i,r.sub[k]).map(x=>x.toFixed(1)).join(',')).join(' ')}" fill="${C[j]}" fill-opacity=".18" stroke="${C[j]}" stroke-width="2.2"/>`);
document.getElementById('cradar').innerHTML=R.length?`<svg class="radar" viewBox="0 0 ${S} ${S}" role="img" aria-label="Radar chart comparing ${R.map(r=>r.n).join(', ')}">${g}</svg><div class="legend">${R.map((r,j)=>`<span><i style="background:${C[j]}"></i>${r.n} · ${r.s}</span>`).join('')}</div>`:''}
document.getElementById('cdiff').onchange=e=>document.getElementById('ct').classList.toggle('diffonly',e.target.checked);
document.getElementById('cclear').onclick=()=>{sels.forEach(s=>s.value='');draw()};
document.getElementById('cshare').onclick=async()=>{try{await navigator.clipboard.writeText(location.href);document.getElementById('cshare').textContent='Link copied ✓'}catch(e){prompt('Copy this link',location.href)}};
draw();</script>'''.replace("__D__", json.dumps(data)).replace("__L__", json.dumps(LABELS)).replace("__VS__", json.dumps(vsk)).replace("__SM__", str(SMALL))
    sel = "".join(f'<select class="pick" aria-label="Resort {i+1} to compare" style="padding:12px;border-radius:12px;border:1px solid var(--line);font-size:15px"><option value="">— choose resort {i+1} —</option>{opts}</select>' for i in range(4))
    pre = f'<div class="panel" style="margin-top:30px"><h2>Quick start: compare the top 3 of a ranking</h2><div class="cpre">{"".join(f"""<a class="chip" href="/compare/?r={",".join(r["slug"] for r in best_list(b)[:3])}">{b["emoji"]} {E(b["title"])}</a>""" for b in BESTS)}</div><h3 style="margin:18px 0 10px">…or our newest reviews against their closest rivals</h3><div class="cpre">{"".join(f"""<a class="chip" href="/compare/?r={r["slug"]},{rival(r)["slug"]}">✨ {E(r["name"])} vs {E(rival(r)["name"])}</a>""" for r in sorted(NEWR, key=lambda r: -r["score"]))}</div><h3 style="margin:18px 0 10px">…or the top resorts in one atoll</h3><div class="cpre">{"".join(f"""<a class="chip" href="/compare/?r={",".join(r["slug"] for r in alist(a)[:3])}">📍 {E(a)} ({min(3, len(alist(a)))})</a>""" for a in ATOLLS if len(alist(a)) >= 2)}</div></div>'
    return head("Compare Maldives Resorts Side by Side | MaldivesScore", "Compare up to four Maldives resorts on score, villas, reef, dining, gym, service, value, family, transfer, price and late-arrival access — with a verdict.", "/compare/", ldtag(crumbs_ld([("Home","/"),("Compare","/compare/")]))) + f'''
<section class="dhero{phx(1)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0 0 10px">Compare resorts</h1><p style="opacity:.85">Pick up to four. The winner on each line is highlighted, and you get a verdict at the bottom.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="cpresets" role="group" aria-label="Quick comparisons"><b>Quick start:</b> {cpresets()}</div>{rpick("cmp", "🔍 Add a resort by typing its name", "rpc")}<div class="pickrow" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin-bottom:20px">{sel}</div><div class="cmpsugg" id="csugg" hidden aria-live="polite"></div>
<div class="crow"><div class="cradar" id="cradar"></div><div><p class="sub" style="margin-top:0">The radar shows each resort's shape across our seven criteria — the bigger the area, the stronger the all-rounder.</p><p class="btnrow" style="margin:0"><button type="button" class="btn btn-ghost" id="cshare">🔗 Copy link to this comparison</button><button type="button" class="btn btn-ghost" id="cclear">✕ Clear all</button></p></div></div>
<div class="cmptools"><label><input type="checkbox" id="cdiff"> Show only the differences</label><span class="muted" style="font-size:13.5px">On phones, swipe the table sideways — the row names stay put.</span></div>
<div class="tscroll"><table class="cmptable ctool" id="ct"></table></div><div class="panel" id="cverdict" style="margin-top:24px" hidden aria-live="polite"></div>
{pre}
<h2 class="h2" style="margin-top:50px">Popular head-to-heads</h2><p class="sub">The match-ups travellers ask about most — each with a full verdict page. <button type="button" class="btn btn-ghost sm" id="cfav" hidden>♥ Compare my saved resorts</button></p><div class="vspop">{vspop}</div><p><a href="/vs/">All {len(vs_pairs())} resort vs resort pages →</a></p></div></section><div class="cbar" id="cbar" hidden></div>{js}<script>(()=>{{let f=[];try{{f=JSON.parse(localStorage.getItem('ms_fav')||'[]')}}catch(e){{}}const b=document.getElementById('cfav');if(f.length>=2){{b.hidden=false;b.onclick=()=>{{location.search='?r='+f.slice(0,4).join(',')}}}}}})()</script>''' + foot()

_PR = {}
def post_resorts(p):
    if p["slug"] not in _PR:
        sl = []
        for m in re.findall(r'/resorts/([a-z0-9-]+)/', p["body"](RESORTS)):
            if m in BY and m not in sl: sl.append(m)
        _PR[p["slug"]] = [BY[m] for m in sl]
    return _PR[p["slug"]]
_PCOVER = {}
def post_cover(p):
    if not _PCOVER:
        used = set()
        for q in POSTS:
            rs = [r for r in post_resorts(q) if photo(r, 0)]
            pick = next((r for r in rs if r["slug"] not in used), rs[0] if rs else None)
            if pick: used.add(pick["slug"])
            _PCOVER[q["slug"]] = pick
    return _PCOVER.get(p["slug"])
def rtime(p): return max(2, round(len(re.sub("<[^>]+>", " ", p["body"](RESORTS)).split()) / 220))
NEWEST_POST = max(p.get("date", "") for p in POSTS)
def post_card(p):
    c = post_cover(p)
    ph = img(c, 0, "pimg") if c else art(p["slug"])
    return f'<a class="post" href="/blog/{p["slug"]}/"><div class="ph">{ph}</div><div class="t"><span class="kicker">{p["cat"]} · {rtime(p)} min read</span>{'<span class="newb inl">New</span>' if p.get("date") == NEWEST_POST else ''}<h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></div></a>'

def blog_index():
    cats = sorted({p["cat"] for p in POSTS})
    chips = '<div class="filters" role="group" aria-label="Filter guides"><button type="button" class="chip on" data-cat="" aria-pressed="true">All guides</button>' + "".join(f'<button type="button" class="chip" data-cat="{E(c)}" aria-pressed="false">{E(c)}</button>' for c in cats) + '</div>'
    js = "<script>(()=>{let cat='',q='';const ps=[...document.querySelectorAll('.posts .post')],n=document.getElementById('gcount');const go=()=>{let v=0;ps.forEach(p=>{const ok=(!cat||p.dataset.c===cat)&&(!q||(window.MS?MS.qmatch(p._n||(p._n=MS.norm(p.textContent)),q):p.textContent.toLowerCase().includes(q)));p.style.display=ok?'':'none';v+=ok});n.textContent=v+' guide'+(v===1?'':'s');const gi=document.getElementById('gin');if(!gi||!window.MS)return;if(q.length<2){gi.hidden=true;return}MS.load().then(()=>{const L=MS.search(q,300).filter(x=>x.k==='Guide section'||x.k==='Guide FAQ').slice(0,8);gi.hidden=!L.length;gi.innerHTML='<h3>Inside the guides <small>'+L.length+' section'+(L.length===1?'':'s')+' mention “'+MS.esc(q)+'”</small></h3><ul class=\\'sugg sres\\'>'+L.map((x,i)=>MS.li(x,i,'gi',q,false)).join('')+'</ul>';gi.querySelectorAll('a').forEach(a=>a.removeAttribute('tabindex'))})};document.querySelectorAll('[data-cat]').forEach(b=>b.onclick=()=>{document.querySelectorAll('[data-cat]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});cat=b.dataset.cat;go()});document.getElementById('gq').oninput=e=>{q=e.target.value.toLowerCase().trim();go()};go()})()</script>"
    cards = "".join(post_card(p).replace('<a class="post"', f'<a class="post" data-c="{E(p["cat"])}"', 1) for p in POSTS)
    fp = max([p for p in POSTS if not p.get("pillar")] or POSTS, key=lambda p: len(re.sub("<[^>]+>", " ", p["body"](RESORTS)).split()))
    fc = post_cover(fp)
    feat = f'<a class="feat" href="/blog/{fp["slug"]}/"><div class="fph">{img(fc, 1, "pimg") or img(fc, 0, "pimg") if fc else art(fp["slug"])}</div><div class="ft"><span class="kicker">⭐ Start here · {fp["cat"]} · {rtime(fp)} min read</span><h2 class="serif">{E(fp["title"])}</h2><p>{E(fp["desc"])}</p><span class="btn btn-primary">Read the guide →</span></div></a>' 
    return head(f"Maldives Travel Guides ({YEAR}) | MaldivesScore", f"{len(POSTS)} practical, honest Maldives planning guides: when to go, transfers, budgets, meal plans, honeymoons, kids, house reefs and more.", "/blog/") + f'<section class="dhero{phx(4)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">Maldives guides</h1><p style="opacity:.85">Straight answers to the questions everyone asks before booking. <a href="/blog/feed.xml" style="color:var(--lagoon2)">RSS</a></p></div></section><section style="padding-top:40px"><div class="wrap">{feat}{avail(None, "blog-dates", "Know your dates? Search every Maldives resort", "avwide")}<h2 class="h2" style="margin-top:10px">📘 The planning series</h2><p class="sub">Our four pillar guides: the long answers, with tables, FAQs and resort shortlists.</p>{pillar_cards("blog-pillars")}<h2 class="h2" style="margin-top:44px">🌊 The ocean series</h2><p class="sub">Diving, snorkelling, surf, mantas and whale sharks, local islands and undersea dining — six guides built from verified sources.</p>{ocean_series(where="blog")}<h2 class="h2" style="margin-top:44px">🗓️ Plan by month</h2><p class="sub">Twelve month guides: weather in numbers, holidays and the 8 best resorts for each month. The number is our month score.</p>{mstrip_nav()}<h2 class="h2" style="margin-top:44px">All guides</h2><div class="gsearch"><input id="gq" type="search" placeholder="Search guides — e.g. ‘kids’, ‘budget’, ‘seaplane’" aria-label="Search guides"><span id="gcount" aria-live="polite"></span></div>{chips}<div class="gin" id="gin" aria-live="polite" hidden></div><div class="posts">{cards}</div>{('<h2 class="h2" style="margin-top:56px">New resort reviews</h2><p class="sub">The latest resorts we have scored, with verified villa, dining, kids&#39; club and house-reef facts.</p>' + newgrid(where="blog-new")) if NEWR else ''}<h2 class="h2" style="margin-top:56px">Ready to choose? Start with a ranking</h2><p class="sub">Every guide feeds into these {len(BESTS)} independent rankings — each with a comparison table, FAQ and the best pick at every budget.</p><div class="bmore">{"".join(f'<a href="/best/{x["slug"]}/"><span>{x["emoji"]}</span><b>{E(x["title"])}</b><small>#1 {E(best_top(x)["name"])}</small></a>' for x in BESTS)}</div><h2 class="h2" style="margin-top:56px">Torn between two resorts?</h2><p class="sub">The closest calls on our scores, settled criterion by criterion.</p><div class="vspop">{"".join(vs_tile(k, a, b, "blog-vs") for k, (a, b) in vs_close(4))}</div><p><a href="/vs/">All {len(vs_pairs())} head-to-heads →</a></p><h2 class="h2" style="margin-top:56px">Explore by atoll</h2><p class="sub">Where you stay decides the transfer, the marine life and the budget. Every atoll page ranks all the resorts we score there.</p>{achips_html()}<p><a class="btn btn-ghost" href="/atolls/">Open the interactive atoll map →</a></p></div></section>{js}' + foot()

def guide_atolls(p, body):
    ats = [a for a in ATOLLS if re.search(r"\b" + re.escape(a) + r"\b", re.sub("<[^>]+>", " ", body))]
    for r in post_resorts(p):
        if r["atoll"] not in ats: ats.append(r["atoll"])
    if not ats: return ""
    ats = sorted(ats, key=lambda a: -len(alist(a)))[:8]
    return '<div class="atollbox"><b>📍 Atolls in this guide</b><p style="margin:6px 0 10px">Each atoll page ranks every resort we score there, with transfers, best months and marine life.</p><p class="mchips" style="margin:0">' + " ".join(f'<a class="mchip" href="/atolls/{aslug(a)}/">{E(a)} · {len(alist(a))}</a>' for a in ats) + ' <a class="mchip" href="/atolls/">🗺️ Atoll map</a></p></div>'

def guide_vs(p):
    rs = post_resorts(p)
    ps = [(k, (x, y)) for k, (x, y) in vs_pairs().items() if x in rs and y in rs]
    ps = sorted(ps, key=lambda kv: (rs.index(kv[1][0]) + rs.index(kv[1][1])))[:6]
    if not ps: return ""
    return '<div class="atollbox"><b>⚖️ Head-to-heads for resorts in this guide</b><p style="margin:6px 0 10px">Torn between two of the resorts above? These comparisons settle it criterion by criterion.</p><p class="mchips" style="margin:0">' + " ".join(f'<a class="mchip" href="/vs/{k}/">{E(x["name"])} vs {E(y["name"])}</a>' for k, (x, y) in ps) + '</p></div>'
def gid(t): return re.sub("[^a-z0-9]+","-",re.sub("<[^>]+>","",t).lower()).strip("-")
PILLARS = [p for p in POSTS if p.get("pillar")]
def pillar_cards(where="pillars", skip=None):
    out = ""
    for p in PILLARS:
        if p is skip: continue
        c = post_cover(p)
        out += f'<a class="pcard" href="/blog/{p["slug"]}/"><div class="ph">{img(c, 0, "pimg") if c else art(p["slug"])}</div><div class="t"><span class="kicker">📘 Pillar guide · {rtime(p)} min read</span><b>{E(p["title"])}</b><small>{len(p.get("faq") or [])} FAQs · {len(post_resorts(p))} resorts linked</small></div></a>'
    return f'<div class="pcards">{out}</div>'
def gshort(p):
    rs = [r for r in post_resorts(p)][:4]
    if not rs: return ""
    return '<div class="gshort"><h2 id="shortlist">Your shortlist from this guide</h2><p class="sub">The resorts this guide recommends most, with live prices for your dates.</p><div class="gsgrid">' + "".join(f'<div class="gs"><a href="/resorts/{r["slug"]}/" tabindex="-1" aria-hidden="true">{img(r, 0, "gsph") or art(r["slug"])}</a><div class="gst"><span class="kicker">{r["score"]}/100 · {E(r["atoll"])} · {TIER[r["tier"]]}</span><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a><p>{E(r["highlight"])}.</p><a class="btn btn-primary sm" href="{aff(r, "guide-shortlist")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a> <a class="btn btn-ghost sm" href="/resorts/{r["slug"]}/">Review</a></div></div>' for r in rs) + f'</div><p><a class="btn btn-ghost sm" href="/compare/?r={",".join(r["slug"] for r in rs[:3])}">⚖️ Compare the top 3 side by side</a></p></div>'
def blog_post(p):
    body = p["body"](RESORTS)
    tl = []
    def _h2(m):  # 1-dec (Batch 34): every guide gets a contents list, also when its h2s already carry ids
        attrs, t = m.group(1) or "", m.group(2)
        im = re.search(r'id="([^"]+)"', attrs)
        i = im.group(1) if im else gid(t)
        tl.append((i, re.sub(r"^\d+\.\s*", "", re.sub("<[^>]+>", "", t)).strip()))
        return m.group(0) if im else f'<h2 id="{i}"{attrs}>{t}</h2>'
    body = re.sub(r"<h2(\s[^>]*)?>(.*?)</h2>", _h2, body, flags=re.S)
    heads = tl[:]
    faq = p.get("faq") or []
    if post_resorts(p): tl.append(("shortlist", "Your shortlist"))
    if faq: tl.append(("faq", "FAQ"))
    toc = ('<nav class="toc" aria-label="Contents"><b>In this guide</b><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in tl) + '</ol></nav>') if len(heads) >= 3 else ""
    words = len(re.sub("<[^>]+>"," ",body).split()) + sum(len((q+" "+a).split()) for q, a in faq)
    cov = post_cover(p)
    ld = {"@context":"https://schema.org","@type":"Article","headline":p["title"],"description":p["desc"],"author":{"@type":"Organization","name":"MaldivesScore","url":SITE+"/about/"},"publisher":{"@type":"Organization","name":"MaldivesScore","logo":{"@type":"ImageObject","url":SITE+"/assets/icon-512.png"}},"datePublished":p.get("date","2026-11-29"),"dateModified":TODAY,"mainEntityOfPage":f"{SITE}/blog/{p['slug']}/","wordCount":words,"articleSection":p["cat"],"inLanguage":"en"}
    if cov and photo(cov, 0): ld["image"] = photo(cov, 0)
    lds = [ld, crumbs_ld([("Home","/"),("Guides","/blog/"),(p["title"],f"/blog/{p['slug']}/")])]
    if faq: lds.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faq]})
    tk = ('<div class="takeaways"><b>🔑 Key takeaways</b><ul>' + "".join(f"<li>{E(x)}</li>" for x in p["takeaways"]) + '</ul></div>') if p.get("takeaways") else ""
    fq = ('<h2 id="faq">Frequently asked questions</h2><div class="faq">' + "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq) + '</div>') if faq else ""
    series = ('<div class="series"><b>📘 The MaldivesScore planning series</b><p class="sub" style="margin:4px 0 12px">Our four pillar guides — read them in any order.</p>' + pillar_cards(skip=p) + '</div>') if PILLARS else ""
    top = post_resorts(p)[:1]
    sbar = (f'<div class="gpbar" hidden><span>{"<b>Top pick:</b> " + E(top[0]["name"]) if top else "Not sure yet?"}</span>' + (f'<a class="btn btn-primary sm" href="{aff(top[0], "guide-bar")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a>' if top else "") + '<a class="btn btn-ghost sm" href="/#quiz" data-quiz>✨ Quiz</a></div>')
    return head(f"{p['title']} | MaldivesScore", p["desc"], f"/blog/{p['slug']}/", ldtag(lds) + hpre(cov), og=photo(cov,0) if cov else None) + f'''
<div class="rprog" aria-hidden="true"><b></b></div><section class="dhero{phero(cov)[0]}"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/blog/">Guides</a></div><span class="pill">{p['cat']}</span>{'<span class="pill pillar">📘 Pillar guide</span>' if p.get("pillar") else ''}<h1 style="font-size:clamp(32px,5vw,54px);margin:14px 0 0;max-width:860px">{E(p['title'])}</h1><p style="opacity:.88;max-width:700px;font-size:18px;margin:12px 0 0">{E(p['desc'])}</p></div>{phero(cov)[1]}</section>
<section style="padding-top:40px"><div class="wrap"><div class="gwrap{' has-side' if toc else ''}">{('<nav class="gside" aria-label="On this page">' + toc + '</nav>') if toc else ''}<article class="article"><p class="rtime">⏱ {max(2, round(words/220))} min read · {words:,} words · Updated {datetime.date.today().strftime('%B %Y')} · <a href="/methodology/#guides">How we pick resorts</a></p>{tk}{body}{ocean_series(p, "guide") if p.get("ocean") else ""}{tcalc(None) if p["slug"] in ("maldives-on-a-budget", "all-inclusive-maldives-resorts-guide") else ""}{gshort(p)}{avail(post_resorts(p)[:1], "guide-avail", "Ready to check dates?" ) if post_resorts(p) else avail(None, "guide-avail", "Ready to check dates?")}{fq}{rel_lists(p["cat"])}{guide_atolls(p, body)}{guide_vs(p)}<p style="margin-top:40px"><a class="btn btn-primary" href="/#quiz" data-quiz>✨ Find my resort in 60 seconds</a> <a class="btn btn-ghost" href="#top" onclick="scrollTo({{top:0,behavior:'smooth'}});return false">↑ Back to top</a></p></article></div>
{series}
{('<h2 class="h2" style="margin-top:50px">Every resort in this guide</h2><div class="minis">' + "".join(mini(r, "guide") for r in post_resorts(p)[:9]) + '</div>') if post_resorts(p) else ""}
<h2 class="h2" style="margin-top:60px">More guides</h2><div class="posts">{"".join(post_card(x) for x in POSTS if x is not p and not x.get("pillar"))}</div></div></section>{sbar}''' + foot()

def worked():
    r = RESORTS[0]
    rows = "".join(f"<tr><th>{LABELS[k]}</th><td>{r['s'][k]}/10</td><td>× {int(w*100)}%</td><td>{r['s'][k]*w:.2f}</td></tr>" for k, w in WEIGHTS.items())
    tot = sum(r["s"][k]*w for k, w in WEIGHTS.items())
    return f'<p>Here is exactly how <a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>, our current #1, gets its score:</p><div style="overflow-x:auto"><table class="cmptable"><thead><tr><th>Criterion</th><td><b>Sub-score</b></td><td><b>Weight</b></td><td><b>Points</b></td></tr></thead><tbody>{rows}<tr><th>Total</th><td></td><td>100%</td><td><b>{tot:.2f}</b></td></tr></tbody></table></div><p>{tot:.2f} × 10 = <b>{round(tot*10)}/100</b>, rounded to the nearest whole number. Every resort on the site is scored with exactly this formula — you can re-weight it yourself with the sliders on the <a href="/#wpanel">ranking</a>.</p>'
def dtable(cap, heads, rows, note=""):
    "Batch 14: a data-table alternative for every chart (screen readers, keyboard users, print)"
    th = "".join(f'<th scope="col">{E(h)}</th>' for h in heads)
    tr = "".join("<tr><th scope=\"row\">" + str(r[0]) + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<details class="dtab"><summary>Show the data as a table</summary><div style="overflow-x:auto"><table class="cmptable"><caption>{E(cap)}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{note}</details>'
def dist_chart():
    lo, hi = min(r["score"] for r in RESORTS), max(r["score"] for r in RESORTS)
    bins = list(range(lo - lo % 2, hi + 2, 2))
    cnt = [sum(1 for r in RESORTS if b <= r["score"] < b + 2) for b in bins]
    m = max(cnt) or 1; W = 34 * len(bins)
    bars = "".join(f'<g><rect x="{i*34+4}" y="{150-c/m*120:.0f}" width="26" height="{c/m*120:.0f}" rx="5" fill="#17c3b2"/><text x="{i*34+17}" y="{144-c/m*120:.0f}" text-anchor="middle" font-size="12" font-weight="700" fill="#062a3d">{c or ""}</text><text x="{i*34+17}" y="168" text-anchor="middle" font-size="11" fill="#5d707b">{b}</text></g>' for i, (b, c) in enumerate(zip(bins, cnt)))
    return f'<figure style="margin:0"><svg viewBox="0 0 {W} 176" style="width:100%;max-width:{max(W,420)}px;height:auto" role="img" aria-label="Histogram of MaldivesScores: {len(RESORTS)} resorts between {lo} and {hi}">{bars}</svg><figcaption class="muted" style="font-size:14px">Number of resorts per 2-point score band (from {lo} to {hi}). A tight spread is expected: we only score resorts worth considering.</figcaption>' + dtable("Resorts per MaldivesScore band", ["Score band", "Resorts"], [(f"{b}–{b+1}", c) for b, c in zip(bins, cnt)]) + '</figure>'
def scatter():
    import math
    pts = [r for r in RESORTS if bkd(r)]
    xs = [r["score"] for r in pts]; ys = [bkd(r)["score"] for r in pts]
    x0, x1 = min(xs) - 2, max(xs) + 2; y0, y1 = min(7.5, min(ys) - .2), 10.05
    W, H, P = 620, 360, 46
    X = lambda v: P + (v - x0) / (x1 - x0) * (W - P - 16); Y = lambda v: H - P - (v - y0) / (y1 - y0) * (H - P - 14)
    g = "".join(f'<line x1="{P}" x2="{W-16}" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="#eee6da"/><text x="{P-8}" y="{Y(v)+4:.0f}" text-anchor="end" font-size="11" fill="#5d707b">{v:.1f}</text>' for v in [x / 2 for x in range(int(y0 * 2), 21)])
    g += "".join(f'<text x="{X(v):.0f}" y="{H-P+18}" text-anchor="middle" font-size="11" fill="#5d707b">{v}</text>' for v in range(int(x0) + (int(x0) % 2), int(x1) + 1, 2))
    dots = ""
    for r in pts:
        b = bkd(r); rad = 4 + min(9, math.log10(b["reviews"] + 1) * 3)
        sm = b["reviews"] < SMALL
        dots += f'<a href="/resorts/{r["slug"]}/"><circle cx="{X(r["score"]):.1f}" cy="{Y(b["score"]):.1f}" r="{rad:.1f}" fill="{"#fff" if sm else "#17c3b2"}" fill-opacity="{1 if sm else .75}" stroke="{"#ff6b5a" if sm else "#0a3d56"}" stroke-width="1.5"><title>{E(r["name"])}: MaldivesScore {r["score"]}, Booking.com {b["score"]:.1f} ({b["reviews"]} reviews)</title></circle></a>'
    n = len(pts); mx = sum(xs) / n; my = sum(ys) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(xs, ys)); corr = cov / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
    word = "strong" if abs(corr) > .6 else "moderate" if abs(corr) > .3 else "weak"
    rk_o = {r["slug"]: i for i, r in enumerate(sorted(pts, key=lambda r: -r["score"]))}
    big = [r for r in pts if bkd(r)["reviews"] >= 30]
    rk_g = {r["slug"]: i for i, r in enumerate(sorted(big, key=lambda r: -bkd(r)["score"]))}
    rk_o2 = {r["slug"]: i for i, r in enumerate(sorted(big, key=lambda r: -r["score"]))}
    gl = sorted(big, key=lambda r: rk_g[r["slug"]] - rk_o2[r["slug"]])
    up = ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a> ({bkd(r)["score"]:.1f} vs our {r["score"]})' for r in gl[:3])
    dn = ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a> ({bkd(r)["score"]:.1f} vs our {r["score"]})' for r in gl[-3:][::-1])
    svg = f'<figure style="margin:0"><svg viewBox="0 0 {W} {H}" style="width:100%;height:auto;background:#fff;border-radius:16px" role="img" aria-label="Scatter chart of MaldivesScore against Booking.com guest score for {n} resorts">{g}{dots}<text x="{(W+P)/2:.0f}" y="{H-8}" text-anchor="middle" font-size="12" font-weight="700" fill="#062a3d">MaldivesScore (editorial, /100) →</text><text x="14" y="{(H-P)/2:.0f}" transform="rotate(-90 14 {(H-P)/2:.0f})" text-anchor="middle" font-size="12" font-weight="700" fill="#062a3d">Booking.com guest score (/10) →</text></svg>'
    svg += f'<figcaption class="muted" style="font-size:14px">Each dot is one of the {n} resorts we track on Booking.com; bigger dots = more reviews, hollow red dots = fewer than {SMALL} reviews. Hover or tap a dot for the resort.</figcaption>' + dtable("MaldivesScore vs Booking.com guest score", ["Resort", "MaldivesScore /100", "Guest score /10", "Reviews"], [(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>', r["score"], f'{bkd(r)["score"]:.1f}', bkd(r)["reviews"]) for r in sorted(pts, key=lambda r: -r["score"])]) + '</figure>'
    txt = f'<p>The correlation between the two is <b>{word}</b> (r = {corr:.2f}). That is expected: almost every resort we score is rated highly by its guests (average {BKAVG:.1f}/10), so guest scores separate resorts far less than our criteria do.</p><p><b>Guests like these more than we do</b> (30+ reviews): {up}. <b>We rate these higher than guests do</b>: {dn}. A gap usually means a resort is excellent at what it promises but weaker on something we weigh — or the reverse.</p>'
    return svg + txt
def update_log():
    try: md = open("IMPROVEMENTS.md").read()
    except Exception: return ""
    items = re.findall(r"^## (Batch \d+[^\n]*)\n(?:Theme: ([^\n.]*))?", md, re.M)
    if not items: return ""
    return "<ul class=\"ulog\">" + "".join(f"<li><b>{E(h)}</b>{(' — ' + E(t)) if t else ''}</li>" for h, t in items[::-1]) + "</ul>"
def lists_table():
    rows = "".join(f'<tr><th><a href="/best/{b["slug"]}/">{b["emoji"]} {E(b["title"])}</a></th><td>{"; ".join(E(k) + " " + E(w) for k, w in HOWRANK.get(b["slug"], []))}</td><td>{len(best_list(b))}</td><td><a href="/resorts/{best_top(b)["slug"]}/">{E(best_top(b)["name"])}</a></td></tr>' for b in BESTS)
    return f'<div style="overflow-x:auto"><table class="cmptable"><thead><tr><th>Ranking</th><td><b>Weighting & requirements</b></td><td><b>Qualify</b></td><td><b>#1</b></td></tr></thead><tbody>{rows}</tbody></table></div>'
def all_scores():
    "Batch 17: every resort's seven sub-scores in one searchable, sortable table — full transparency"
    sb = lambda lab, k: f'<td role="columnheader" aria-sort="none"><button type="button" class="srt" data-sk="{k}">{lab}</button></td>'
    rows = "".join(f'<tr data-rank="{i+1}" data-score="{r["score"]}" ' + " ".join(f'data-{k}="{r["s"][k]}"' for k in WEIGHTS) + f' data-s="{E(r["name"] + " " + (r.get("formerly") or "") + " " + r["atoll"])}"><th class="rk" style="text-align:left"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a><div class="rsn">{E(r["atoll"])} · {TIER[r["tier"]]}</div></th><td><b>{r["score"]}</b></td>' + "".join(f'<td>{r["s"][k]}</td>' for k in WEIGHTS) + '</tr>' for i, r in enumerate(RESORTS))
    js = '<script>(()=>{const q=document.getElementById("mq"),n=document.getElementById("mqn"),R=[...document.querySelectorAll(".mtab tbody tr")];q.addEventListener("input",()=>{const t=q.value.trim();let v=0;R.forEach(r=>{const ok=!t||(window.MS?MS.qmatch(r._n||(r._n=MS.norm(r.dataset.s)),t):r.dataset.s.toLowerCase().includes(t.toLowerCase()));r.style.display=ok?"":"none";v+=ok});n.textContent=v+" of ' + str(len(RESORTS)) + ' resorts"})})()</script>'
    return (f'<h2 id="allscores">Every resort&#39;s seven sub-scores</h2><p>Nothing is hidden: these are the exact editorial sub-scores behind every MaldivesScore, every ranking and every comparison. Filter by resort or atoll, or tap a column to sort.</p>'
            f'<div class="ifilt"><input id="mq" type="search" placeholder="Filter by resort or atoll — e.g. ‘Baa’, ‘Six Senses’" aria-label="Filter the score table by resort or atoll"><span class="bfc" id="mqn" aria-live="polite">{len(RESORTS)} of {len(RESORTS)} resorts</span></div>'
            f'<div style="overflow-x:auto;max-height:640px;overflow-y:auto" tabindex="0" role="region" aria-label="Every resort&#39;s sub-scores, scrollable"><table class="cmptable rankt mtab"><caption class="sr">{len(RESORTS)} resorts with their MaldivesScore and seven sub-scores out of 10; use the column buttons to sort</caption><thead><tr><th style="text-align:left">Resort</th>{sb("Score", "score")}' + "".join(sb(LABELS[k], k) for k in WEIGHTS) + f'</tr></thead><tbody>{rows}</tbody></table></div>{js}')

def methodology():
    rows = "".join(f"<li><b>{LABELS[k]} ({int(w*100)}%)</b> — {txt}</li>" for (k, w), txt in zip(WEIGHTS.items(), [
        "size, privacy, design, pools and how the villa feels at 7am and 7pm.",
        "how good the snorkelling is straight from the beach: coral health, drop-off distance, marine life.",
        "quality, variety and atmosphere of the restaurants, not just how many there are.",
        "gym equipment, classes, yoga, spa and wellness programmes.",
        "consistency, warmth and how problems get fixed.",
        "what you actually get for the total price, including transfers and meal plans.",
        "kids' club, family villas, safety and things to do for all ages."]))
    return head("How We Score Maldives Resorts | MaldivesScore", "Our transparent, weighted methodology behind every MaldivesScore.", "/methodology/") + f'''
<section class="dhero{phx(5)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">How we score</h1><p style="opacity:.85;max-width:640px">One transparent method, applied to every resort.</p></div></section>
<section style="padding-top:40px"><div class="wrap"><article class="article"><p>Every resort gets seven sub-scores from 0 to 10. The MaldivesScore is the weighted average, multiplied by 10 to give a score out of 100.</p><ol>{rows}</ol>
<h2>What we never do</h2><ul><li>Sell placements or scores. Resorts cannot pay to rank higher.</li><li>Hide weaknesses. Every review shows the weakest area and who should skip it.</li></ul>
<h2>What the numbers mean</h2><div style="overflow-x:auto"><table class="cmptable"><thead><tr><th>Score</th><td><b>Meaning</b></td><td><b>Resorts</b></td></tr></thead><tbody>{"".join(f"<tr><th>{lo}–{hi}</th><td>{t}</td><td>{sum(1 for r in RESORTS if lo<=r['score']<=hi)}</td></tr>" for lo,hi,t in [(85,100,"Exceptional — among the very best in the country"),(80,84,"Excellent — a great choice for the right traveller"),(75,79,"Very good — strong, with clear trade-offs"),(0,74,"Good — right for specific needs or budgets")])}</tbody></table></div>
{all_scores()}<h2 id="lists">How the {len(BESTS)} trip-type rankings work</h2><p>Every “Best for” list uses the same seven editorial sub-scores, re-weighted for that kind of trip. Some lists also have a hard requirement — a resort that fails it is left out, however high it scores elsewhere.</p>{lists_table()}<h2>A worked example</h2>{worked()}<h2>How the scores are spread</h2>{dist_chart()}<h2>Where our facts come from</h2><p>Scores are opinions; facts are not. Villa categories, restaurant names, kids' club ages, house reefs, spas and transfer times are checked against each resort's official website or factsheet, and against reputable travel press when the resort is silent. Each resort page lists the sources it was checked against. If we cannot confirm something, we say "not confirmed" instead of guessing — we never invent awards, prices or numbers.</p>
<ul class="ticks"><li>{sum(1 for r in RESORTS if r["d"].get("villas"))} of {len(RESORTS)} resorts with verified villa categories</li><li>{sum(nrest(r) for r in RESORTS)} restaurants and bars listed by name</li><li>{sum(1 for r in RESORTS if r["d"].get("kids_club"))} kids' club policies and {sum(1 for r in RESORTS if r["d"].get("house_reef"))} house reefs confirmed</li><li>{sum(1 for r in RESORTS if BK.get(r["slug"]))} resorts with real photos and guest scores from Booking.com, shown separately from our score</li></ul>
<h2 id="guest-vs-ours">Our score vs guest scores</h2><p>Guest review scores (like Booking.com's) measure how satisfied past guests were — useful, but they mix expectations, price paid and luck. The MaldivesScore compares resorts against each other on fixed criteria, so a resort that is brilliant for families but weak for snorkellers shows exactly that. Use both. Booking.com guest scores are shown exactly as Booking.com publishes them, with the review count; when there are fewer than {SMALL} reviews we flag the score as a small sample.</p>{scatter()}<p>Want the crowd's view on its own? See the <a href="/best/guest-favourites/">guest favourites ranking</a>.</p>
<h2 id="corrections">Corrections policy</h2><p>Facts change: resorts rename restaurants, add villas, rebrand or change transfer providers. When we find a difference we follow four rules:</p><ol><li><b>The resort&#39;s own current website or fact sheet wins</b> over press reviews and tour-operator pages, and newer official material wins over older.</li><li><b>Conflicts are shown, not hidden.</b> When sources disagree (a villa count, a kids&#39; club age range, a transfer time) the resort page says which figure we use and why, in a “What we could not fully confirm” box.</li><li><b>Silence is not a yes.</b> If no source confirms a kids&#39; club, a house reef or a gym, we write “not confirmed” — we never fill the gap with a guess.</li><li><b>Every correction is logged.</b> Fixes go out with the next batch and are listed in the <a href="#updates">public update log</a>. Scores are never changed because a resort, a booking site or an advertiser asks.</li></ol><h2 id="adding">How we add a new resort</h2><p>Every resort goes through the same five steps before it appears in a ranking:</p><ol><li><b>Shortlist</b> — resorts that travellers actually compare: well-known brands, strong guest reviews, or something distinctive (a surf break, an underwater art reef, a dive clinic).</li><li><b>Fact check</b> — atoll, transfer type and time, villa count and categories, restaurants by name, kids&#39; club, house reef and spa/gym, taken from the resort&#39;s own site or fact sheet first, then official tourism or brand pages. Each resort page lists its sources. If we cannot verify something we say so (for example “not stated by the resort”) rather than guess.</li><li><b>Names and rebrands</b> — when a resort changes its name or leaves a brand we use the current name and show the former one, so searches for either work (e.g. Sirru Fen Fushi, formerly Fairmont Maldives).</li><li><b>Photos and guest scores</b> — only from the resort&#39;s Booking.com listing, credited “Photos: Booking.com”. Resorts not listed there keep an illustration and a search link.</li><li><b>Scoring</b> — the same seven sub-scores and weights as every other resort, then every ranking, atoll page and comparison updates automatically.</li></ol>{('<p><b>Most recently added (' + added_txt(NEWR[0]) + '):</b> ' + ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in sorted(NEWR, key=lambda r: r["name"])) + '.</p>') if NEWR else ''}{('<p><b>Added earlier:</b> ' + ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in sorted(EARLIER, key=lambda r: r["name"])) + '.</p>') if EARLIER else ''}
<h2 id="ocean">How we source dive, snorkel and surf facts</h2><p>Our <a href="/blog/scuba-diving-maldives-guide/">ocean series</a> follows the same rules as resort facts, with three extra ones:</p><ul><li><b>Named places only from named sources.</b> Every dive site, surf break and access rule (for example, breaks reserved for one resort's guests) comes from the resort's own page, Visit Maldives, PADI, SSI, DAN, the Manta Trust/CMS Hanifaru factsheet or a regional surf list — each listed under the table that uses it.</li><li><b>Seasons are rules of thumb.</b> The water calendar and the 1–5 ratings on month pages summarise the monsoon pattern; they are not forecasts, and sightings are never guaranteed.</li><li><b>Rules can change.</b> Fees, visitor caps and access rules (Hanifaru Bay, private surf breaks) are shown with the date we checked them. Where we could not confirm something — such as named dive sites in Laamu and Thaa — we say so rather than guess.</li></ul><p>The reef & snorkel sub-score stays editorial: it rewards a reef you can reach from the beach, its condition and how easy it is to enjoy, using each resort's own description where one exists.</p>
<h2 id="atolls">How we describe atolls</h2><p>Each <a href="/atolls/">atoll page</a> mixes three kinds of information, kept clearly apart:</p><ul><li><b>Verified facts</b> — administrative and traditional atoll names, the atoll capital and the nearest airport for resort guests, checked against <a href="https://statoids.com/umv.html" rel="nofollow noopener" target="_blank">Statoids</a> and the <a href="https://en.wikipedia.org/wiki/List_of_airports_in_the_Maldives" rel="nofollow noopener" target="_blank">list of Maldives airports</a>; marine-life notes checked against PADI and SSI.</li><li><b>Numbers worked out from our data</b> — resort counts, average and top scores, fastest transfer, price range, kids' clubs and the “Is it right for you?” lists. These update automatically whenever a resort's facts or scores change.</li><li><b>Editorial guidance</b> — short descriptions and the month-by-month strip, which shows typical seasons (dry December–April, wet May–November) plus known manta, whale-shark and surf windows. Seasons vary year to year and sightings are never guaranteed.</li></ul><p>The atoll map is schematic, not to scale: it shows where each atoll sits relative to Malé, with circles sized by the number of resorts we score. We cover {len(ATOLLS)} atolls today; atolls without a scored resort are not shown.</p>
<h2 id="vs">How we decide a head-to-head</h2><p>Every <a href="/vs/">resort vs resort</a> page uses the same rules, so a result on one page means the same as on any other:</p><ul><li><b>The winner</b> is the resort with the higher MaldivesScore. Equal scores are called a tie — we do not invent a tie-breaker.</li><li><b>How close it is</b>: a gap of 0–1 points is a <b>near tie</b>, 2–4 points a <b>close call</b>, 5 or more a <b>clear winner</b>. Near ties and close calls usually come down to the kind of trip you want, so every page ends with a “pick this if” card for each side.</li><li><b>Line by line</b>: each of the seven sub-scores is compared on its own and the higher one is highlighted; equal lines are left unmarked. Transfer time (shorter wins), price level (lower wins), restaurant count and late-arrival access are highlighted the same way. Facts such as villa counts or atolls are shown, never “won”.</li><li><b>Alternatives</b>: the “neither quite right?” suggestions are picked automatically — a higher-scoring resort that shares what both have in common, and the best-value resort at the same or lower price level.</li><li><b>Which pairs get a page</b>: each resort’s most similar resorts by tags, its closest rivals on sub-scores and price, every ranking’s #1 against its #2, and the top three in each atoll. That is {len(vs_pairs())} head-to-heads today; any other combination can be built in the <a href="/compare/">compare tool</a>.</li></ul><p>Booking.com guest scores appear on every comparison for context, with their review counts, but they never decide a head-to-head.</p>
<h2 id="guides">How our guides pick resorts</h2><p>Our <a href="/blog/">guides</a> never hand-pick favourites. Every resort a guide recommends comes from the same editorial sub-scores, sorted for that guide's question, so the picks update automatically when a score changes:</p><ul><li><b>Honeymoon</b> — villas ×2 + service ×2 + dining, with a penalty for resorts that are neither romance-led nor adults-only.</li><li><b>Families</b> — family sub-score first, then overall score; tables only list kids' clubs we have confirmed by name.</li><li><b>Budget &amp; value</b> — value ×3 + overall score ÷ 10, minus 2 for each price band above mid-range.</li><li><b>All-inclusive</b> — resorts whose main offer is all-inclusive, by overall score. A plan is named only after we have checked it on the resort's own site.</li></ul><p>Taxes and charges quoted in guides (T-GST, green tax, departure tax) come from the ratified government amendments, and every guide shows its update date. Prices appear only as dated Booking.com snapshots (stay dates and capture date shown next to every figure); otherwise we use price bands and send you to live rates.</p>
<h2 id="months">How we rate months</h2><p>Each of the <a href="/when-to-go/">12 month pages</a> rates the month on five things, 1 to 5, using public averages rather than opinion wherever we can:</p><ul><li><b>Sunshine</b> — from the average number of days with 1 mm or more of rain in Malé (5 = five days or fewer; 4 = up to 9.5; 3 = up to 13.5; 2 = more).</li><li><b>Value</b> — from the typical price level: peak 1, high 2, shoulder 4, low 5.</li><li><b>Calm seas</b> — dry northeast monsoon 5, transition months 4, wet southwest monsoon 3.</li><li><b>Wildlife</b> — 3 for everyone (whale sharks in South Ari are possible all year), +1 in manta season (Baa or North Malé), +1 for dry-season visibility.</li><li><b>Quiet</b> — from typical crowd levels; the Christmas and New Year fortnight is 1.</li></ul><p>The <b>month score</b> out of 100 averages the five, with sunshine counted three times because it matters most to most travellers. Climate figures come from <a href="https://www.weather-atlas.com/en/maldives/male-climate" rel="nofollow noopener" target="_blank">Weather Atlas</a> and are cross-checked against the WMO 1981–2010 normals for Hulhulé; holidays from Office Holidays. <b>Resorts for each month</b> start from the MaldivesScore and add month bonuses: manta season in Baa (+6), surf season for surf resorts (+5), whale sharks in South Ari (+4 in the dry season, +2 otherwise), low-season value for high value scores, a kids' club in school-holiday months (+3), short speedboat transfers and strong house reefs in windy months. No resort pays to appear.</p>
<h2>Photos</h2><p>Every resort photo on MaldivesScore is a licensed Booking.com photo, credited “Photos: Booking.com”. We never copy photos from resort websites, Instagram or other sites. Resorts that are not listed on Booking.com get a clearly labelled illustration instead.</p>
{MONEY}<h2 id="updates">Updates</h2><p>Scores are reviewed regularly as resorts renovate, change management or open new concepts. Spotted something out of date? Tell us — we fix it fast. Our public update log:</p>{update_log()}{next_step("method-next")}</article></div></section>''' + foot()

def about():
    return head("About MaldivesScore", "Why we built the Maldives' independent resort ranking.", "/about/") + '''<section class="dhero' + phx(6) + '"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">About MaldivesScore</h1></div></section><section style="padding-top:40px"><div class="wrap"><article class="article"><p>There are well over a hundred resort islands in the Maldives and every one of them looks perfect on Instagram. Choosing the wrong one is an expensive mistake.</p><p>MaldivesScore exists to fix that: one clear score per resort, the same method for everyone, and honest notes on who each island is — and isn't — for.</p><p>We are independent. We may earn a commission when you book through our links, but it never changes a score.</p><h2>How the site is funded</h2><p>Every “Check prices” button goes to Booking.com through our affiliate partner. If you book, Booking.com pays us a commission and you pay the same price. There are no paid placements, no fake discounts and no “only 1 room left” pressure — read the full policy in <a href="/methodology/#money">how we make money</a>. Your saved resorts and trip dates stay in your own browser.</p><p class="btnrow"><a class="btn btn-primary" href="/#resorts">See the ranking</a><a class="btn btn-ghost" href="/shortlist/">♥ Your shortlist</a></p></article></div></section>''' + foot()

def accessibility():
    "Batch 14: accessibility statement — what we target, how we test, known limits, how to report"
    tested = ["Home", "Resort reviews", "Best-for rankings", "Atoll pages", "Compare tool", "Resort vs resort", "When-to-go planner and month pages", "Guides and guide index", "Methodology", "Shortlist"]
    body = f'''<p class="lead" style="font-size:19px">MaldivesScore should work for everyone planning a trip — with a screen reader, a keyboard, a magnifier, a slow phone connection or tired eyes. This page explains what we aim for, how we check it, and what is still imperfect.</p>
<h2>Our target</h2><p>We build to the <b>Web Content Accessibility Guidelines (WCAG) 2.2, level AA</b>. That means: text contrast of at least 4.5:1, everything usable with a keyboard alone, visible focus, no information carried by colour only, real headings and landmarks, text alternatives for photos and charts, and pages that respect your “reduce motion” setting.</p>
<h2>How we test</h2><ul class="ticks"><li><b>Automated checks every batch</b> with axe-core and Lighthouse on one page of every type: {", ".join(tested)}.</li><li><b>A build-time guard</b>: the site will not build if a photo has no text alternative, a table header is empty or an interactive chart is hidden from assistive technology.</li><li><b>Scripted keyboard and phone checks</b>: menu, quiz, filters, photo lightbox, compare tool and shortlist are exercised in headless Chrome at 1366 px and on a 390 px phone screen before every release.</li></ul>
<h2>What we have built in</h2><ul class="ticks"><li>A “Skip to content” link on every page and an “On this page” navigation on long reviews and guides.</li><li>Score bars exposed as meters (“Villas: 9 out of 10”), winners in comparison tables labelled in text, not only in colour.</li><li>Every chart — rainfall, score distribution, score vs guest score — has a “Show the data as a table” alternative.</li><li>Photo galleries and the lightbox work with Tab, Enter, the arrow keys and Escape; focus returns to where you were.</li><li>Press <kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd> on any page to search the whole site; results are a keyboard-friendly list (arrow keys, Enter, Escape) announced to screen readers, and the full results page works without a mouse.</li><li>Pages load without layout shift, photos load lazily, and links you are about to open are prepared in the background so they open almost instantly.</li><li>Print styles: resort reviews, guides and your shortlist print cleanly without menus and buttons.</li></ul>
<h2>Known limitations</h2><ul class="ticks"><li><b>Resort photos</b> come from Booking.com. Their alt text names the resort and the photo number but does not describe the scene, because we cannot verify what each photo shows.</li><li><b>The atoll map</b> is a schematic, not a geographic map. Every atoll on it is also listed as a normal link with its resort count on the <a href="/atolls/">atolls page</a>.</li><li><b>Booking.com pages</b> opened by “Check prices” are run by Booking.com, not by us, and follow their own accessibility policy.</li></ul>
<h2>Tell us if something gets in your way</h2><p>A public contact address arrives with our move to the maldivesscore.com domain; until then, problems are found through the checks above and fixed in the next batch. Accessibility fixes always jump the queue in our <a href="/methodology/#updates">public update log</a>.</p>
<p class="muted">Statement last reviewed {datetime.date.today().strftime("%B %Y")}.</p>'''
    return head("Accessibility Statement | MaldivesScore", "How MaldivesScore is built and tested to be usable by everyone: WCAG 2.2 AA target, testing, known limitations and how to report a problem.", "/accessibility/") + f'<section class="dhero{phx(7)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">Accessibility</h1><p style="opacity:.85">Usable with a keyboard, a screen reader or a slow phone — and honest about where we fall short.</p></div></section><section style="padding-top:40px"><div class="wrap"><article class="article">{body}<p style="margin-top:32px"><a class="btn btn-primary" href="/#resorts">Browse the rankings</a> <a class="btn btn-ghost" href="/methodology/">How we score</a></p></article></div></section>' + foot()

def notfound():
    return head("Lost at sea | MaldivesScore", "Page not found", "/404.html", robots="noindex") + f'''<section class="dhero{phx(10)}"><div class="wrap" style="text-align:center"><h1 style="font-size:60px;margin:0">404 🏝️</h1><p>This island doesn't exist (yet). Try a search:</p>
<form action="/search/" method="get" class="searchbar" style="margin:0 auto 18px;max-width:520px"><input class="q" name="q" placeholder="Resort, atoll, restaurant or guide…" aria-label="Search the whole site"><button class="btn btn-primary">Search</button></form><div class="nfsug" id="nfsug" aria-live="polite" hidden></div><a class="btn btn-lagoon" href="/">Back to the rankings</a> <a class="btn btn-primary" href="/expert/">🏝️ Ask the Maldives Expert</a> <a class="btn btn-ghost" href="/shortlist/" style="color:#fff">♥ Your shortlist</a></div></section>
<section style="padding-top:40px"><div class="wrap"><h2 class="h2">Top-rated right now</h2><div class="grid">{"".join(card(r) for r in RESORTS[:3])}</div><h2 class="h2" style="margin-top:44px">Or plan by month</h2>{mstrip_nav()}<h2 class="h2" style="margin-top:44px">Or dive into the ocean series</h2>{ocean_series(where="404")}<h2 class="h2" style="margin-top:44px">Or start with a planning guide</h2>{pillar_cards("404")}{('<h2 class="h2" style="margin-top:44px">Or browse our newest reviews</h2>' + newgrid(where="404-new", n=6)) if NEWR else ''}<h2 class="h2" style="margin-top:44px">Or pick an atoll</h2>{achips_html()}<h2 class="h2" style="margin-top:44px">Or settle a head-to-head</h2><div class="vspop">{"".join(vs_tile(k, a, b, "404-vs") for k, (a, b) in vs_close(4))}</div><h2 class="h2" style="margin-top:44px">Or start with a ranking</h2><div class="bmore">{"".join(f'<a href="/best/{x["slug"]}/"><span>{x["emoji"]}</span><b>{E(x["title"])}</b><small>#1 {E(best_top(x)["name"])}</small></a>' for x in BESTS)}</div></div></section>''' + foot()


def rpick(mode, label, pid, base="", ph="Type a resort name — e.g. ‘kuramathi’, ‘soneva’"):
    "Batch 17: type-to-find resort picker (typo-tolerant), used by compare, vs pages, resort pages and the shortlist"
    return f'<div class="rpick" data-rp="{mode}" id="{pid}"{f" data-base={chr(34)}{base}{chr(34)}" if base else ""}><label for="{pid}i">{label}</label><input id="{pid}i" type="text" placeholder="{ph}" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="{pid}l" aria-autocomplete="list"><ul class="sugg" id="{pid}l" role="listbox" hidden></ul><div data-rpl aria-live="polite"></div></div>'
POPULAR = ["Overwater villa", "Honeymoon", "Kids club", "All inclusive", "Baa Atoll", "Whale sharks", "Speedboat", "Undersea restaurant", "December", "Surf", "Soneva Jani", "Budget"]
def search_page():
    "Batch 17: full-site search results page (/search/?q=) — typo- and accent-tolerant, grouped, filterable by type"
    tabs = [("", "All"), ("Resort", "🏝️ Resorts"), ("Atoll", "📍 Atolls"), ("Restaurant", "🍽️ Restaurants"), ("Ranking", "🏆 Rankings"), ("Guide", "📖 Guides"), ("Month", "🗓️ Months"), ("Head-to-head", "⚖️ Head-to-heads"), ("Water", "🤿 Dive & surf"), ("Answer", "💬 Answers")]
    tb = '<div class="stabs" role="group" aria-label="Filter results by type">' + "".join(f'<button type="button" class="chip{" on" if not k else ""}" data-st="{k}" aria-pressed="{"true" if not k else "false"}">{t} <small></small></button>' for k, t in tabs) + '</div>'
    pop = "".join(f'<a class="chip" href="/search/?q={_q(p)}">{E(p)}</a>' for p in POPULAR)
    hubs = "".join(f'<a class="chip" href="{u}">{t}</a>' for u, t in [("/#resorts", "🏆 Full ranking"), ("/best/", "Best for…"), ("/atolls/", "📍 Atolls"), ("/when-to-go/", "🗓️ When to go"), ("/blog/", "📖 Guides"), ("/vs/", "⚖️ Head-to-heads")])
    n = len(search_index())
    hero = f'<section class="dhero{phx(8)}"><div class="wrap"><h1 style="font-size:clamp(30px,4.5vw,50px);margin:0 0 14px">Search MaldivesScore</h1><form class="searchbar" id="spf" role="search" action="/search/" autocomplete="off" style="max-width:720px"><input class="q" id="spq" name="q" type="search" placeholder="Try ‘kuramati’, ‘male airport’, ‘kids club baa’…" aria-label="Search resorts, atolls, restaurants and guides" aria-describedby="spn"><button class="btn btn-primary">Search</button></form><p class="spn" id="spn" style="opacity:.85;margin:12px 0 0">{n:,} things to search: {len(RESORTS)} resorts, {len(ATOLLS)} atolls, {sum(nrest(r) for r in RESORTS)} restaurants and bars, {len(BESTS)} rankings, {len(POSTS)} guides, 12 months and {len(vs_pairs())} head-to-heads.</p></div></section>'
    body = f'<section style="padding-top:30px"><div class="wrap">{tb}<div id="spr" class="spr" aria-live="polite"></div><div id="sp0" class="panel sp0"><h2>Popular searches</h2><div class="chips" style="margin:6px 0 0">{pop}</div><div id="sprec"></div><h2 style="margin-top:22px">Or start from a hub</h2><div class="chips" style="margin:6px 0 0">{hubs}</div><p class="muted" style="margin-top:16px">Search forgives typos (“kuramati”, “soneva jany”), ignores accents (“Male” finds Malé) and understands everyday words: “kids” finds kids&#39; clubs, “cheap” finds our value picks, “water villa” finds overwater villas.</p></div><noscript><p class="panel">Search needs JavaScript. Every resort is listed in the <a href="/#resorts">full ranking</a> and every atoll on the <a href="/atolls/">atolls page</a>.</p></noscript></div></section>'
    return head("Search | MaldivesScore", f"Search {len(RESORTS)} Maldives resorts, {len(ATOLLS)} atolls, restaurants, rankings, guides and month planners.", "/search/", robots="noindex,follow") + hero + body + foot()

# ===== resort vs resort =====
def vs_slug(a, b):
    a, b = sorted([a, b], key=lambda x: x["slug"])
    return f'{a["slug"]}-vs-{b["slug"]}'

VS_PUBLISHED = json.load(open("vs_published.json"))
CURATED_VS = [("six-senses-kanuhura", "le-meridien-maldives"), ("huvafen-fushi", "jumeirah-olhahali"), ("oblu-select-lobigili", "hurawalhi"), ("kandima-maldives", "siyam-world"), ("hilton-maldives-amingiri", "waldorf-astoria-ithaafushi"), ("heritance-aarah", "ozen-reserve-bolifushi"), ("westin-maldives-miriandhoo", "four-seasons-landaa-giraavaru"), ("nova-maldives", "vilamendhoo"), ("huvafen-fushi", "gili-lankanfushi"), ("hilton-maldives-amingiri", "four-seasons-kuda-huraa"), ("jumeirah-olhahali", "kuda-villingili"), ("six-senses-kanuhura", "soneva-fushi")]
VS_WHY = {  # Batch 15: why travellers weigh these two against each other (facts from each review)
 frozenset(("six-senses-kanuhura", "le-meridien-maldives")): "The two family-friendly Lhaviyani resorts we score: both are reached by seaplane in about 35–40 minutes, both have a kids' club and house reefs known for turtles — but they sit in different price bands.",
 frozenset(("huvafen-fushi", "jumeirah-olhahali")): "Two North Malé speedboat resorts where every villa has its own pool, both popular with couples. Huvafen Fushi is about 30 minutes from the airport and smaller (46 villas); Jumeirah Olhahali is about 55 minutes away and has a kids' club.",
 frozenset(("oblu-select-lobigili", "hurawalhi")): "The only two adults-only islands we score, and each has an undersea restaurant (Only BLU and 5.8). The big difference is the journey: a 15-minute speedboat versus a seaplane to Lhaviyani.",
 frozenset(("kandima-maldives", "siyam-world")): "Two big, activity-packed islands built for families and groups rather than seclusion, both in our most affordable price band and both reached by seaplane.",
 frozenset(("hilton-maldives-amingiri", "waldorf-astoria-ithaafushi")): "Two Hilton-group resorts reached by boat from Malé — about 20 minutes for Amingiri and about 40 for Ithaafushi — both with kids' clubs and big villas.",
 frozenset(("heritance-aarah", "ozen-reserve-bolifushi")): "Two resorts in our luxury price band built around all-inclusive packages: Heritance Aarah is a seaplane ride to Raa, OZEN RESERVE Bolifushi a speedboat ride in South Malé.",
 frozenset(("westin-maldives-miriandhoo", "four-seasons-landaa-giraavaru")): "Both are in Baa Atoll, the UNESCO Biosphere Reserve, within reach of Hanifaru Bay's seasonal manta gatherings — one in our luxury band, one in ultra-luxury.",
 frozenset(("nova-maldives", "vilamendhoo")): "Two South Ari resorts with house reefs, all-inclusive options and whale-shark country on the doorstep, both about 25 minutes from Malé by seaplane.",
 frozenset(("huvafen-fushi", "gili-lankanfushi")): "Two small, design-led North Malé islands about 30 minutes from the airport by boat, both loved by couples and both with notable overwater spas.",
 frozenset(("hilton-maldives-amingiri", "four-seasons-kuda-huraa")): "Two North Malé family resorts about 20–25 minutes from the airport by speedboat, so late arrivals usually go straight to the island.",
 frozenset(("jumeirah-olhahali", "kuda-villingili")): "Two North Malé speedboat resorts with kids' clubs and private-pool villas, popular with families who want to skip the seaplane.",
 frozenset(("six-senses-kanuhura", "soneva-fushi")): "Two sustainability-led, family-friendly islands reached by seaplane in 30–40 minutes, both with big beach villas and strong kids' clubs.",
}
def vs_why(a, b):
    t = VS_WHY.get(frozenset((a["slug"], b["slug"])))
    return f'<div class="panel vswhy"><h2>Why travellers compare these two</h2><p>{E(t)}</p></div>' if t else ""
def vs_pairs():
    if hasattr(vs_pairs, "c"): return vs_pairs.c
    seen = vs_pairs.c = {}
    for r in RESORTS:
        sim = sorted([x for x in RESORTS if x is not r], key=lambda x: -(len(set(x["tags"]) & set(r["tags"]))*10 + x["score"]/10))[:3]
        for x in sim + [rival(r)] + nearest3(r):
            a, b = sorted([r, x], key=lambda y: y["slug"])
            seen[vs_slug(a, b)] = (a, b)
    def add(x, y):
        if x is y: return
        a, b = sorted([x, y], key=lambda z: z["slug"]); seen[vs_slug(a, b)] = (a, b)
    for bb in BESTS:  # every ranking's #1 vs #2 gets a decider page
        l = best_list(bb)
        if len(l) > 1: add(l[0], l[1])
    for k in VS_PUBLISHED:  # Batch 15: never drop a vs page we have published — its URL stays live
        x, y = k.split("-vs-", 1)
        if x in BY and y in BY: add(BY[x], BY[y])
    for x, y in CURATED_VS:  # Batch 15: each new resort against the rival travellers actually weigh it against
        if x in BY and y in BY: add(BY[x], BY[y])
    for at in ATOLLS:  # the top three in each atoll against each other
        t3 = alist(at)[:3]
        for i in range(len(t3)):
            for j in range(i + 1, len(t3)): add(t3[i], t3[j])
    json.dump(sorted(set(VS_PUBLISHED) | set(seen)), open("vs_published.json", "w"), indent=0)
    return seen
def vs_has(a, b): return vs_slug(a, b) in vs_pairs()
def vs_tile(k, a, b, where="vs-tile", extra=""):
    if b["score"] > a["score"]: a, b = b, a
    gap = abs(a["score"] - b["score"])
    return f'<a class="vsp" href="/vs/{k}/"><div class="vsi">{img(a, 0, "ph") or art(a["slug"])}{img(b, 0, "ph") or art(b["slug"])}<i>vs</i></div><b>{E(a["name"])} vs {E(b["name"])}</b><span>{a["score"]} vs {b["score"]} · {closeness(gap)[0]}{extra}</span></a>'
def closeness(gap):
    if gap <= 1: return ("Near tie", "Too close to call on points — decide on the trip you want.")
    if gap <= 4: return ("Close call", "A close contest: the winner is ahead, but the other resort wins enough criteria to be the right pick for some trips.")
    return ("Clear winner", "A clear win on our scores — choose the other resort only if its specific strengths are what you need.")
def vs_decider(x, y, where, title):
    if x["score"] < y["score"]: x, y = y, x
    wx = [LABELS[k].lower() for k in WEIGHTS if x["s"][k] > y["s"][k]]; wy = [LABELS[k].lower() for k in WEIGHTS if y["s"][k] > x["s"][k]]
    lab = closeness(x["score"] - y["score"])[0]
    return (f'<div class="panel decider-p"><span class="vstag {lab.split()[0].lower()}">{lab}</span><h2 style="margin:8px 0 6px">{title}</h2><p class="muted" style="margin:0 0 14px">{wins_txt(x, y, wx, wy)}.</p>'
            f'<div class="decider">{mini(x, where)}<i>vs</i>{mini(y, where)}</div><p class="btnrow" style="margin:14px 0 0"><a class="btn btn-ghost" href="/vs/{vs_slug(x, y)}/">Read the full head-to-head →</a></p></div>')
def vs_close(n=6):
    return sorted(vs_pairs().items(), key=lambda kv: (abs(kv[1][0]["score"] - kv[1][1]["score"]), -(kv[1][0]["score"] + kv[1][1]["score"])))[:n]
def vs_for(r): return sorted([(k, p) for k, p in vs_pairs().items() if r in p], key=lambda kv: -(kv[1][0]["score"] + kv[1][1]["score"]))

def vs_extra(a, b):
    def v(x):
        d = x["d"]; return (f'{d["villa_count"]} villas · ' if d.get("villa_count") else "") + ", ".join(d.get("villas") or []) or "—"
    def rs(x): return ", ".join(y["name"] for y in x["d"].get("restaurants") or []) or "—"
    def kc(x): return x["d"].get("kids_club") or ("Adults-only" if x["adults"] else "Not confirmed")
    def hr(x): return x["d"].get("house_reef") or "Not confirmed"
    return "".join(f'<tr><th>{lab}</th><td>{E(f(a))}</td><td>{E(f(b))}</td></tr>' for lab, f in [("Villa types", v), ("Restaurants & bars", rs), ("Kids&#39; club", kc), ("House reef", hr)])
def vs_pros(a, b):
    if not (a["d"].get("pros") or b["d"].get("pros")): return ""
    col = lambda x: f'<div><h3>{E(x["name"])}</h3><ul class="ticks">{"".join(f"<li>{E(p)}</li>" for p in x["d"].get("pros") or [])}</ul><ul class="ticks no">{"".join(f"<li>{E(p)}</li>" for p in x["d"].get("cons") or [])}</ul></div>'
    return f'<h2>Pros and cons</h2><div class="pc vspc">{col(a)}{col(b)}</div>'

def vs_ranks(a, b):
    rows = ""
    for x in BESTS:
        l = best_lists()[x["slug"]]
        pa = l.index(a) + 1 if a in l else None; pb = l.index(b) + 1 if b in l else None
        if pa or pb:
            cl = lambda p, o: ' class="win"' if p and (not o or p < o) else ""
            rows += f'<tr><th><a href="/best/{x["slug"]}/">{x["emoji"]} {E(x["title"])}</a></th><td{cl(pa, pb)}>{"#" + str(pa) if pa else "—"}</td><td{cl(pb, pa)}>{"#" + str(pb) if pb else "—"}</td></tr>'
    if not rows: return ""
    return f'<h2>Where they rank by trip type</h2><p>Position of each resort in our top-10 trip-type rankings (— = not in the top 10). The better placing is highlighted.</p><div style="overflow-x:auto"><table class="cmptable vsr"><tr><th></th><td><b>{E(a["name"])}</b></td><td><b>{E(b["name"])}</b></td></tr>{rows}</table></div>'
def vs_quick(a, b):
    bk = {x["slug"]: x for x in BESTS}
    def w(lab, fa, fb, unit=""):
        va, vb = fa(a), fb(b)
        if va == vb: return f'<div><span>{lab}</span><b>Tie</b></div>'
        x = a if va > vb else b
        return f'<div><span>{lab}</span><b>{E(x["name"])}</b></div>'
    cells = [w("🏆 Overall", lambda r: r["score"], lambda r: r["score"]),
             w("💑 Couples", bk["honeymoon"]["key"], bk["honeymoon"]["key"]),
             w("👨‍👩‍👧 Families", bk["families"]["key"], bk["families"]["key"]),
             w("🐠 Snorkelling", lambda r: r["s"]["reef"], lambda r: r["s"]["reef"]),
             w("🍽️ Food", lambda r: r["s"]["dining"], lambda r: r["s"]["dining"]),
             w("💸 Value", lambda r: r["s"]["value"], lambda r: r["s"]["value"]),
             w("🚤 Quicker transfer", lambda r: -r["mins"], lambda r: -r["mins"])]
    return f'<div class="panel vsq"><h2 style="margin:0 0 4px">Quick verdict</h2><p class="muted" style="margin:0 0 12px">Who wins for your kind of trip, on our scores.</p><div class="vsqg">{"".join(cells)}</div></div>'

def vs_where(a, b):
    same = a["atoll"] == b["atoll"]
    if same: txt = f'Both are in <a href="/atolls/{aslug(a["atoll"])}/">{E(a["atoll"])} Atoll</a>, so the choice is about the resort, not the location. {E(ATOLL_INFO[a["atoll"]][2])}'
    else: txt = f'{E(a["name"])} is in <a href="/atolls/{aslug(a["atoll"])}/">{E(a["atoll"])} Atoll</a> ({RNAME[REGION[a["atoll"]]].lower()} atolls); {E(b["name"])} is in <a href="/atolls/{aslug(b["atoll"])}/">{E(b["atoll"])} Atoll</a> ({RNAME[REGION[b["atoll"]]].lower()} atolls).'
    d = abs(a["mins"] - b["mins"]); q = a if a["mins"] <= b["mins"] else b
    late = [x["name"] for x in (a, b) if not any(t in x["transfer"] for t in ["Seaplane", "flight"])]
    t2 = (f'{E(q["name"])} is the quicker trip by about {d} minutes. ' if d >= 5 else "Transfer times are about the same. ") + (f'Landing late? Only {E(late[0])} uses a speedboat that can run after dark.' if len(late) == 1 else "Both use speedboats, so late arrivals are fine." if len(late) == 2 else "Both rely on daylight-only seaplanes or domestic flights — plan your arrival time.")
    return f'<h2>Where they are</h2><div class="agrid sm">{atoll_map({a["atoll"], b["atoll"]})}<div><p>{txt}</p><p>{t2}</p><div class="apos"><span>{E(a["name"])}: #{alist(a["atoll"]).index(a)+1} of {len(alist(a["atoll"]))} in {E(a["atoll"])}</span><span>{E(b["name"])}: #{alist(b["atoll"]).index(b)+1} of {len(alist(b["atoll"]))} in {E(b["atoll"])}</span></div></div></div>'

def vs_bottom(a, b):
    gap = a["score"] - b["score"]; lab, txt = closeness(gap)
    wa = [LABELS[k].lower() for k in WEIGHTS if a["s"][k] > b["s"][k]]; wb = [LABELS[k].lower() for k in WEIGHTS if b["s"][k] > a["s"][k]]
    head_ = (f'<b>{E(a["name"])}</b> and <b>{E(b["name"])}</b> are level on {a["score"]}/100' if gap == 0 else f'<b>{E(a["name"])}</b> wins by {gap} point{"s" if gap != 1 else ""} ({a["score"]} vs {b["score"]})')
    nt = 7 - len(wa) - len(wb)
    cnt = f'{E(a["name"])} takes {len(wa)} of our 7 criteria, {E(b["name"])} takes {len(wb)}' + (f' and {nt} {"is" if nt == 1 else "are"} tied.' if nt else '.')
    cta = "".join(f'<a class="btn {"btn-primary" if x is a else "btn-ghost"} sm" href="{aff(x, "vs-bottomline")}" rel="nofollow sponsored noopener" target="_blank">Prices: {E(x["name"])}</a>' for x in (a, b))
    return f'<div class="panel vsbl"><span class="vstag {lab.split()[0].lower()}">{lab}</span><h2 style="margin:8px 0 6px">The bottom line</h2><p style="margin:0 0 6px">{head_}. {cnt}</p><p class="muted" style="margin:0 0 14px">{txt}</p><div class="btnrow" style="margin:0">{cta}</div></div>'

def vs_bars(a, b):
    rows = "".join(f'<div class="dvr"><span class="dva{" w" if a["s"][k] > b["s"][k] else ""}"><em>{a["s"][k]}</em><i style="width:{a["s"][k]*10}%"></i></span><b>{LABELS[k]}</b><span class="dvb{" w" if b["s"][k] > a["s"][k] else ""}"><i style="width:{b["s"][k]*10}%"></i><em>{b["s"][k]}</em></span></div>' for k in WEIGHTS)
    lab = "; ".join(f'{LABELS[k]} {a["s"][k]} vs {b["s"][k]}' for k in WEIGHTS)
    return f'<div class="panel"><h2 style="margin-top:0">Score by score</h2><p class="muted" style="margin-top:-6px">Each criterion out of 10 — the winner of each line is highlighted.</p><div class="dvh"><span>{E(a["name"])}</span><span></span><span>{E(b["name"])}</span></div><div class="dvbars" role="img" aria-label="Sub-scores, {E(a["name"])} vs {E(b["name"])}: {E(lab)}">{rows}</div></div>'

def vs_pick(a, b):
    def card_(x, y):
        wins = [LABELS[k] for k in sorted(WEIGHTS, key=lambda k: -(x["s"][k] - y["s"][k])) if x["s"][k] > y["s"][k]][:3]
        pts = [f"Stronger on {', '.join(w.lower() for w in wins)}"] if wins else []
        if x["mins"] + 5 <= y["mins"]: pts.append(f"Shorter transfer (~{x['mins']} vs ~{y['mins']} min)")
        if x["tier"] < y["tier"]: pts.append(f"Lower price level ({TIER[x['tier']]} vs {TIER[y['tier']]})")
        if late_ok(x)[0] and not late_ok(y)[0]: pts.append("Works for late arrivals (speedboat)")
        if x["adults"] and not y["adults"]: pts.append("Adults-only")
        if has_kids(x) and not has_kids(y): pts.append("Has a kids' club")
        pts += (x["d"].get("pros") or [])[:2]
        return f'<div class="vspick"><a class="vspi" href="/resorts/{x["slug"]}/" tabindex="-1" aria-hidden="true">{img(x, 1, "ph") or img(x, 0, "ph") or art(x["slug"])}</a><div class="vspb"><span class="kicker">Pick this if you want…</span><h3>{E(x["name"])}</h3><ul class="ticks">{"".join(f"<li>{E(p)}</li>" for p in pts[:5])}</ul><p class="muted" style="margin:0 0 12px"><b>Best for:</b> {E(x["best"])}</p><a class="btn btn-primary sm" href="{aff(x, "vs-pick")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a> <a class="btn btn-ghost sm" href="/resorts/{x["slug"]}/">Full review</a></div></div>'
    return f'<h2 class="h2" style="margin-top:34px">Which one is for you?</h2><div class="vspicks">{card_(a, b)}{card_(b, a)}</div>'

def vs_more_rows(a, b):
    def yn(v): return "Yes" if v else "No"
    def vc(x): return str(x["d"]["villa_count"]) if x["d"].get("villa_count") else "Not stated"
    rows = [("Atoll", lambda x: f'<a href="/atolls/{aslug(x["atoll"])}/">{E(x["atoll"])}</a>', None),
            ("Price level", lambda x: f'{TIER[x["tier"]]} · {TIER_TXT[x["tier"]]}', lambda x: -x["tier"]),
            ("Number of villas", vc, None),
            ("Overwater villas", lambda x: yn(has_water(x)), None),
            ("Restaurants &amp; bars (count)", lambda x: str(nrest(x) or "—"), lambda x: nrest(x)),
            ("Adults-only", lambda x: yn(x["adults"]), None),
            ("Late arrival OK", lambda x: "Yes — speedboat" if late_ok(x)[0] else "No — daylight transfer", lambda x: late_ok(x)[0]),
            ("Surf programme", lambda x: (E(OC.SURF[x["slug"]]["provider"]) + " · " + E(", ".join(OC.SURF[x["slug"]]["breaks"][:3]))) if x["slug"] in OC.SURF else "None confirmed", lambda x: x["slug"] in OC.SURF),
            ("Big marine life nearby", lambda x: "🐋 Mantas (Hanifaru Bay)" if x["atoll"] == "Baa" else "🦈 Whale sharks, year-round" if x["atoll"] == "South Ari" else "🐋 Manta Point (May–Oct)" if x["atoll"] == "North Malé" else "—", None),
            ("Named dive sites in the atoll", lambda x: str(sum(1 for d in OC.DIVE if d[1] == x["atoll"])) or "—", lambda x: sum(1 for d in OC.DIVE if d[1] == x["atoll"])),
            ("Best months", lambda x: E(best_months(x)), None)]
    out = ""
    for lab, f, key in rows:
        ca = cb = ""
        if key and key(a) != key(b): ca, cb = ('win', '') if key(a) > key(b) else ('', 'win')
        out += f'<tr><th scope="row">{lab}</th><td class="{ca}">{f(a)}</td><td class="{cb}">{f(b)}</td></tr>'
    return out

def vs_money(a, b):
    if a["tier"] == b["tier"]: t = f'Both sit in the same price band ({TIER[a["tier"]]}, {TIER_TXT[a["tier"]].lower()}), so the decision is about what you get, not what you pay.'
    else:
        c, d = (a, b) if a["tier"] < b["tier"] else (b, a)
        t = f'{E(c["name"])} is in a lower price band ({TIER[c["tier"]]}, {TIER_TXT[c["tier"]].lower()}) than {E(d["name"])} ({TIER[d["tier"]]}, {TIER_TXT[d["tier"]].lower()}).'
    v = a if a["s"]["value"] > b["s"]["value"] else b if b["s"]["value"] > a["s"]["value"] else None
    t += (f' On value for money — what you get for the total price, including transfer and meal plan — {E(v["name"])} scores higher ({v["s"]["value"]}/10 vs {(b if v is a else a)["s"]["value"]}/10).' if v else f' Both score {a["s"]["value"]}/10 on value for money.')
    btns = "".join(f'<a class="btn btn-ghost sm" href="{aff(x, "vs-money")}" rel="nofollow sponsored noopener" target="_blank">Live prices: {E(x["name"])}</a>' for x in (a, b))
    return f'<div class="panel"><h2 style="margin-top:0">💸 Price and value</h2><p style="margin:0 0 8px">{t}</p><p class="muted" style="margin:0">Price levels are our editorial bands, not live rates — room prices change by date, villa and meal plan, so check both for your dates before deciding.</p><p class="btnrow" style="margin:12px 0 0">{btns}</p></div>'

def vs_third(a, b):
    shared = set(a["tags"]) & set(b["tags"])
    pool = [x for x in RESORTS if x is not a and x is not b]
    up = sorted([x for x in pool if x["score"] > a["score"] and (set(x["tags"]) & shared or not shared)], key=lambda x: (-len(set(x["tags"]) & shared), -x["score"]))[:1]
    lo = min(a["tier"], b["tier"])
    val = sorted([x for x in pool if x["tier"] <= lo and x not in up], key=lambda x: (-x["s"]["value"], -len(set(x["tags"]) & shared), -x["score"]))[:1]
    items = [("Higher-scoring alternative", x) for x in up] + [("Best-value alternative", x) for x in val]
    if not items: return ""
    return '<h2>Neither quite right? Consider</h2><p class="muted">Picked from our data: resorts that share what these two have in common — one that scores higher, one that gives more for the money.</p><div class="minis vs3">' + "".join(f'<div><span class="kicker">{w}</span>{mini(x, "vs-third")}</div>' for w, x in items) + '</div>'

def vs_trust(a, b):
    src = []
    for x in (a, b):
        for u in (x["d"].get("sources") or [])[:3]: src.append(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(dom(u))}</a>')
    src = list(dict.fromkeys(src))
    return f'<p class="vstrust">🗓️ Updated {datetime.date.today().strftime("%B %Y")} · 📐 Same seven criteria for every resort — <a href="/methodology/#vs">how we decide a head-to-head</a> · 🚫 No resort can pay for a result{(" · Facts checked against " + ", ".join(src)) if src else ""}</p>'

def cpresets():
    out = ""
    for sl in ["honeymoon", "families", "value", "all-inclusive", "no-seaplane", "snorkelling"]:
        b = BESTS_BY[sl]; l = best_list(b)[:3]
        out += f'<a class="chip" href="/compare/?r={",".join(r["slug"] for r in l)}" title="{E(", ".join(r["name"] for r in l))}">{b["emoji"]} Top 3 {E(b["title"].lower())}</a>'
    for lab, l in (("🌊 Top 3 undersea dining", sorted([r for r in RESORTS if r["slug"] in UNDER], key=lambda r: -r["score"])[:3]), ("🆕 Top 3 new reviews", sorted(NEWR, key=lambda r: -r["score"])[:3]), ("💑 Adults-only islands", [r for r in RESORTS if r["adults"]][:3])):
        if len(l) >= 2: out += f'<a class="chip" href="/compare/?r={",".join(r["slug"] for r in l)}" title="{E(", ".join(r["name"] for r in l))}">{lab}</a>'
    return out
def vs_trips(a, b):
    rows = ""
    wa = wb = 0
    for sl, lab, g in TRIPS:
        na, t = trip_rank(a, sl); nb, _ = trip_rank(b, sl)
        if na and (not nb or na < nb): w = a; wa += 1
        elif nb and (not na or nb < na): w = b; wb += 1
        else: w = None
        f = lambda n: f"#{n} of {t}" if n else "Not ranked"
        rows += f'<tr><th scope="row">{lab} <a href="/blog/{g}/" class="small">guide</a></th><td class="{"win" if w is a else ""}">{f(na)}</td><td class="{"win" if w is b else ""}">{f(nb)}</td><td>{E(w["name"]) if w else ("Neither ranked" if not na and not nb else "Tie")}</td></tr>'
    return f'<div class="panel" id="trips"><h2>🧭 Better for which trip?</h2><p class="muted" style="margin-top:-6px">Where each resort places in our four trip-type rankings — the same lists our pillar guides use. {E(a["name"])} wins {wa}, {E(b["name"])} wins {wb}.</p><div class="tscroll"><table class="cmptable gtable"><thead><tr><th scope="col">Trip</th><th scope="col">{E(a["name"])}</th><th scope="col">{E(b["name"])}</th><th scope="col">Better pick</th></tr></thead><tbody>{rows}</tbody></table></div></div>'
def vs_months(a, b):
    "Batch 12: which resort is better placed in each month's ranking"
    cells = ""; wa = wb = 0
    for i in range(12):
        ra, rb = mrank(i)[a["slug"]], mrank(i)[b["slug"]]
        w = a if ra < rb else b
        wa += w is a; wb += w is b
        cells += f'<a class="vsm {"va" if w is a else "vb"}" href="{murl(i)}" title="{MONTHS[i][0]}: {E(a["name"])} #{ra}, {E(b["name"])} #{rb}"><b>{MONTHS[i][0][:3]}</b><small>{"A" if w is a else "B"}</small></a>'
    both = min(range(12), key=lambda i: (mrank(i)[a["slug"]] + mrank(i)[b["slug"]], -moverall(i)))
    return (f'<div class="panel" id="months"><h2>🗓️ Which is better in your month?</h2><p class="muted" style="margin-top:-6px">Each month we re-rank every resort for what that month brings (mantas, surf, low-season value, school holidays, calm seas). <b>A</b> = {E(a["name"])} is placed higher, <b>B</b> = {E(b["name"])}. Tap a month for its full guide.</p>'
            f'<div class="vsms">{cells}</div><p style="margin:12px 0 0">{E(a["name"])} leads in <b>{wa}</b> month{"s" if wa != 1 else ""}, {E(b["name"])} in <b>{wb}</b>. Best month for both: <a href="{murl(both)}"><b>{MONTHS[both][0]}</b></a> (#{mrank(both)[a["slug"]]} and #{mrank(both)[b["slug"]]} of {len(RESORTS)}).</p></div>')
def vs_page(a, b):
    if b["score"] > a["score"] or (b["score"] == a["score"] and b["rank"] < a["rank"]): a, b = b, a
    rows = "".join(f'<tr><th scope="row">{LABELS[k]}</th><td class="{"win" if a["s"][k]>b["s"][k] else ""}">{a["s"][k]}/10</td><td class="{"win" if b["s"][k]>a["s"][k] else ""}">{b["s"][k]}/10</td></tr>' for k in WEIGHTS)
    wa = [LABELS[k].lower() for k in WEIGHTS if a["s"][k] > b["s"][k]]
    wb = [LABELS[k].lower() for k in WEIGHTS if b["s"][k] > a["s"][k]]
    def lst(x): return ", ".join(x[:-1]) + (" and " if len(x) > 1 else "") + x[-1] if x else "nothing in particular"
    path = f"/vs/{vs_slug(a, b)}/"
    gap = a["score"] - b["score"]; lab = closeness(gap)[0]
    title = f"{a['name']} vs {b['name']} ({YEAR}): Which Is Better? | MaldivesScore"
    desc = f"{a['name']} ({a['score']}/100) vs {b['name']} ({b['score']}/100) — {lab.lower()}" + (f": {a['name']} wins by {gap}." if gap else ".") + " Villas, reef, dining, gym, service, value, families, transfer and price compared."
    faq = [(f"Which is better, {a['name']} or {b['name']}?", (f"On our scores {a['name']} edges it with {a['score']}/100 against {b['score']}/100." if gap else f"They are level on {a['score']}/100.") + (f" They have identical sub-scores on all seven criteria, so the choice comes down to location, transfer and style." if not wa and not wb else f" {a['name']} wins on {lst(wa)}; {b['name']} wins on {lst(wb)}.")),
           ("Which is easier to reach?", f"{a['name']}: {a['transfer'].lower()}, about {a['mins']} minutes. {b['name']}: {b['transfer'].lower()}, about {b['mins']} minutes.")]
    bk = {x["slug"]: x for x in BESTS}
    def who(lab_, key):
        x = a if key(a) >= key(b) else b; y = b if x is a else a
        return (f"Is {a['name']} or {b['name']} better for {lab_}?", f"For {lab_}, {x['name']} comes out ahead on our weighted scores; {y['name']} is the alternative if its other strengths matter more to you.")
    faq += [who("couples and honeymoons", bk["honeymoon"]["key"]), who("families", bk["families"]["key"]), who("snorkelling", lambda r: (r["s"]["reef"], r["score"]))]
    faq.append(("Which is cheaper?", (f"Both are in the same price band ({TIER[a['tier']]})." if a["tier"] == b["tier"] else f"{(a if a['tier'] < b['tier'] else b)['name']} is in the lower price band ({TIER[min(a['tier'], b['tier'])]} vs {TIER[max(a['tier'], b['tier'])]}).") + " Live prices depend on dates, villa and meal plan."))
    if bkd(a) and bkd(b):
        faq.append(("What do guests say about each?", f"On Booking.com, {a['name']} scores {bkline_txt(a)}; {b['name']} scores {bkline_txt(b)}. These guest scores are separate from our editorial MaldivesScore."))
    ld = [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in faq]},
          crumbs_ld([("Home","/"),("Resort vs resort","/vs/"),(f"{a['name']} vs {b['name']}",path)]),
          {"@context":"https://schema.org","@type":"ItemList","name":f"{a['name']} vs {b['name']}","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/resorts/{x['slug']}/","name":x["name"]} for i, x in enumerate((a, b))]}]
    def gcell(x): return (f'{bkd(x)["score"]:.1f}/10 · {bkd(x)["reviews"]} reviews' + (" (small sample)" if bkd(x)["reviews"] < SMALL else "")) if bkd(x) else "Not on Booking.com"
    ga, gb = (bkd(a) or {}).get("score", 0), (bkd(b) or {}).get("score", 0)
    grow = f'<tr><th scope="row">Booking.com guests</th><td class="{"win" if ga > gb else ""}">{gcell(a)}</td><td class="{"win" if gb > ga else ""}">{gcell(b)}</td></tr>'
    def strip(x):
        ph = (BK.get(x["slug"]) or {}).get("photos") or []
        if not ph: return f'<div class="vspx"><h3>{E(x["name"])}</h3><div class="nobkn" style="margin:0">Not listed on Booking.com — no licensed photos. <a href="{aff(x, "vs-photos")}" rel="nofollow sponsored noopener" target="_blank">Search availability →</a></div></div>'
        return f'<div class="vspx"><h3>{E(x["name"])}</h3><div class="vsth lbset">' + "".join(f'<img src="{p}" alt="{E(x["name"])} photo {k+1} (Booking.com)" width="500" height="334" loading="lazy" decoding="async" referrerpolicy="no-referrer" {lba(x, k, "vs-lightbox")}>' for k, p in enumerate(ph)) + '</div></div>'
    photos = f'<h2>Photos side by side</h2><p class="muted">Tap a photo to open the full-screen gallery. Photos: Booking.com.</p><div class="vsphotos">{strip(a)}{strip(b)}</div>'
    more = [(k, p) for k, p in vs_pairs().items() if (a in p or b in p) and k != vs_slug(a, b)][:8]
    morel = ('<h2>Also compared</h2><div class="vspop">' + "".join(vs_tile(k, x, y) for k, (x, y) in more) + '</div>') if more else ""
    bgimgs = "".join(f'<img src="{photo(x, 0)}" alt="" width="500" height="334" fetchpriority="high" referrerpolicy="no-referrer">' for x in (a, b) if photo(x, 0))
    vbg = f'<div class="vsbg" aria-hidden="true">{bgimgs}</div>' if bgimgs.count("<img") == 2 else ""
    sub = (f"{E(a['name'])} leads by {gap} point{'s' if gap != 1 else ''} — but the right choice depends on your trip. Here's every criterion, side by side." if gap else "Level on points — so the right choice depends entirely on your trip. Here's every criterion, side by side.")
    mbar = '<div class="mbar vsmbar" id="mbar">' + "".join(f'<div class="vsmb"><div><b>{E(x["name"])}</b><span>{x["score"]}/100 · {TIER[x["tier"]]}</span></div><a class="btn {"btn-primary" if x is a else "btn-lagoon"} sm" href="{aff(x, "vs-mbar")}" rel="nofollow sponsored noopener" target="_blank">Prices</a></div>' for x in (a, b)) + '</div>'
    cards = "".join(f'<a class="vscard" href="/resorts/{x["slug"]}/">{img(x, 0, "vph") or art(x["slug"])}<div class="vsct"><span class="ring" style="position:relative;top:0;right:0">{ring(x["score"],62,6,"#17c3b2","#e9efef").replace("rgba(6,42,61,.55)","#fff")}<span class="val" style="color:var(--navy)">{x["score"]}</span></span><div><h2 class="serif">{E(x["name"])}</h2><p>#{x["rank"]} · {x["atoll"]} Atoll · {TIER[x["tier"]]} · {x["transfer"]} ~{x["mins"]} min</p><p><b>★ {E(x["highlight"])}</b></p></div></div></a>' for x in (a, b))
    tw = lambda c: ' class="win"' if c else ""
    table = (f'<div class="tscroll" style="margin-top:24px"><table class="cmptable vstable"><caption class="sr">{E(a["name"])} vs {E(b["name"])}: every criterion side by side</caption>'
             f'<thead><tr><th scope="col"><span class="sr">Criterion</span></th><th scope="col">{E(a["name"])}</th><th scope="col">{E(b["name"])}</th></tr></thead><tbody>'
             f'<tr><th scope="row">MaldivesScore</th><td{tw(gap)}>{a["score"]}/100</td><td>{b["score"]}/100</td></tr>{rows}{grow}'
             f'<tr><th scope="row">Transfer</th><td{tw(a["mins"] < b["mins"])}>{a["transfer"]} · ~{a["mins"]} min</td><td{tw(b["mins"] < a["mins"])}>{b["transfer"]} · ~{b["mins"]} min</td></tr>{vs_more_rows(a, b)}'
             f'<tr><th scope="row">Gym</th><td>{E(a["gym"])}</td><td>{E(b["gym"])}</td></tr><tr><th scope="row">Dining</th><td>{E(a["dining"])}</td><td>{E(b["dining"])}</td></tr>{vs_extra(a, b)}'
             f'<tr><th scope="row"><span class="sr">Book</span></th><td><a class="btn btn-primary sm" href="{aff(a,"vs")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></td><td><a class="btn btn-primary sm" href="{aff(b,"vs")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></td></tr></tbody></table></div>')
    faqh = "".join(f"<details><summary>{E(q)}</summary><p>{E(t)}</p></details>" for q, t in faq)
    return head(title, desc, path, ldtag(ld), og=photo(a, 0) or photo(b, 0)) + f'''
<section class="dhero{" vshero" if vbg else ""}">{vbg}<div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/vs/">Resort vs resort</a></div><span class="pill">&#9878; {lab} · {a['score']} vs {b['score']}</span><h1 style="font-size:clamp(30px,5vw,54px);margin:12px 0 10px">{E(a['name'])} <em style="color:var(--lagoon2)">vs</em> {E(b['name'])}</h1><p style="opacity:.85;max-width:680px">{sub}</p></div></section>
<section style="padding-top:40px"><div class="wrap">{vs_bottom(a, b)}{vs_why(a, b)}{vs_quick(a, b)}<div class="vsgrid">{cards}</div>
{vs_bars(a, b)}{table}{vs_pick(a, b)}{vs_trips(a, b)}{vs_months(a, b)}
<article class="article" style="margin-top:36px"><h2>The verdict</h2><p><b>Choose {E(a['name'])}</b> if you are: {E(a['best'].lower())}. It is stronger on {lst(wa)}.</p><p><b>Choose {E(b['name'])}</b> if you are: {E(b['best'].lower())}. It is stronger on {lst(wb)}.</p><p><b>Skip {E(a['name'])}</b> if: {E(a['notfor'].lower())}. <b>Skip {E(b['name'])}</b> if: {E(b['notfor'].lower())}.</p>
{vs_money(a, b)}{avail([a, b], "vs-avail", "Check both for your dates")}{vs_pros(a, b)}{vs_ranks(a, b)}{vs_where(a, b)}{photos}{vs_third(a, b)}<p class="btnrow"><a class="btn btn-ghost" href="/compare/?r={a['slug']},{b['slug']}">Open in the compare tool</a><a class="btn btn-ghost" href="/resorts/{a['slug']}/">{E(a['name'])} review</a><a class="btn btn-ghost" href="/resorts/{b['slug']}/">{E(b['name'])} review</a></p>
<div class="panel faq" style="margin-top:24px"><h2>FAQ</h2>{faqh}</div><div class="panel vsany"><h2>🔁 Neither feels right? Swap one out</h2><p class="muted" style="margin-top:-6px">Type any resort to put it head-to-head with one of these two — you go straight to its verdict page, or to the compare tool if we have not written one yet.</p><div class="vsany2">{rpick("vs", "Compare " + E(a["name"]) + " with…", "rpa", a["slug"])}{rpick("vs", "Compare " + E(b["name"]) + " with…", "rpb", b["slug"])}</div></div>{vs_trust(a, b)}{morel}</article></div></section>{mbar}''' + foot()

def vs_index(pairs):
    srt = sorted(pairs.items(), key=lambda kv: -(kv[1][0]["score"]+kv[1][1]["score"]))
    top = "".join(vs_tile(k, a, b) for k, (a, b) in srt[:12])
    nm = [(k, (a, b)) for k, (a, b) in srt if is_new(a) or is_new(b)]
    newvs = (f'<h2 class="h2" style="margin-top:40px">✨ New match-ups ({len(nm)})</h2><p class="sub">Head-to-heads involving the resorts we added in {added_txt(NEWR[0])}.</p><div class="vspop">' + "".join(vs_tile(k, a, b) for k, (a, b) in nm[:12]) + '</div>') if nm else ""
    close = sorted(srt, key=lambda kv: (abs(kv[1][0]["score"] - kv[1][1]["score"]), -(kv[1][0]["score"] + kv[1][1]["score"])))[:8]
    closeh = '<h2 class="h2" style="margin-top:40px">🤏 The closest calls</h2><p class="sub">Match-ups separated by a point or two — where the right answer depends on your trip, not the score.</p><div class="vspop">' + "".join(vs_tile(k, a, b) for k, (a, b) in close) + '</div>'
    same = [(k, (a, b)) for k, (a, b) in srt if a["atoll"] == b["atoll"]]
    seen = set(); sameat = []
    for k, (a, b) in same:
        if a["atoll"] in seen: continue
        seen.add(a["atoll"]); sameat.append((k, (a, b)))
    sameh = (f'<h2 class="h2" style="margin-top:40px">📍 Same-atoll showdowns</h2><p class="sub">Same transfer, same reefs, same season — so these come down to the resort itself. The top match-up in each atoll.</p><div class="vspop">' + "".join(vs_tile(k, a, b, extra=f" · {E(a['atoll'])}") for k, (a, b) in sameat[:12]) + '</div>') if sameat else ""
    atopts = "".join(f'<option value="{E(a)}">{E(a)}</option>' for a in ATOLLS)
    li = "".join(f'<li data-f="{E((a.get("formerly") or "") + " " + (b.get("formerly") or ""))}" data-a="{E(a["atoll"])}|{E(b["atoll"])}" data-s="{1 if a["atoll"] == b["atoll"] else 0}" data-g="{abs(a["score"]-b["score"])}"><a href="/vs/{k}/">{E(a["name"])} vs {E(b["name"])}</a> <small>{a["score"]}–{b["score"]}</small></li>' for k, (a, b) in srt)
    filt = f'<div class="vsfilt"><div class="gsearch" style="margin:0;flex:1 1 260px"><input id="vq" type="search" placeholder="Filter by resort name…" aria-label="Filter comparisons by resort name"></div><label>Atoll <select id="va" aria-label="Filter by atoll"><option value="">All atolls</option>{atopts}</select></label><label><input type="checkbox" id="vs1"> Same atoll only</label><label><input type="checkbox" id="vcl"> Close calls (≤ 2 pts)</label><span class="bfc" id="vn" aria-live="polite">{len(srt)} match-ups</span></div>'
    js = '<script>(()=>{const q=document.getElementById("vq"),a=document.getElementById("va"),s=document.getElementById("vs1"),c=document.getElementById("vcl"),n=document.getElementById("vn"),L=[...document.querySelectorAll(".vslist li")];const go=()=>{const t=q.value.toLowerCase();let v=0;L.forEach(l=>{const ok=(!t||(window.MS?MS.qmatch(l._n||(l._n=MS.norm(l.textContent+" "+(l.dataset.f||""))),t):l.textContent.toLowerCase().includes(t)))&&(!a.value||l.dataset.a.split("|").includes(a.value))&&(!s.checked||l.dataset.s==="1")&&(!c.checked||+l.dataset.g<=2);l.style.display=ok?"":"none";v+=ok});n.textContent=v+" match-up"+(v===1?"":"s")};[q,a,s,c].forEach(e=>e.addEventListener("input",go));const p=new URLSearchParams(location.search);if(p.get("atoll")){a.value=p.get("atoll");}if(p.get("q"))q.value=p.get("q");go()})()</script>'
    body = f'<h2 class="h2" style="margin-top:0">Most-compared match-ups</h2><div class="vspop">{top}</div>{closeh}{sameh}{newvs}<h2 class="h2" style="margin-top:40px" id="all">All {len(srt)} head-to-heads</h2>{filt}<ul class="vslist">{li}</ul>{js}'
    ld = crumbs_ld([("Home", "/"), ("Resort vs resort", "/vs/")])
    return head(f"Maldives Resort vs Resort Comparisons ({YEAR}) | MaldivesScore", f"{len(srt)} head-to-head comparisons of Maldives resorts — the closest calls, same-atoll showdowns and every match-up, settled with independent scores.", "/vs/", ldtag(ld)) + f'<section class="dhero{phx(7)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">Resort vs resort</h1><p style="opacity:.85">{len(srt)} match-ups travellers ask about, settled with scores — each with a bottom line, score-by-score bars and a “pick this if” verdict. Or build your own in the <a href="/compare/">compare tool</a>.</p></div></section><section style="padding-top:40px"><div class="wrap">{body}</div></section>' + foot()

# ===== atolls =====
ATOLL_INFO = {
 "Baa": (285, 140, "A UNESCO Biosphere Reserve and home to Hanifaru Bay, famous for seasonal manta-ray gatherings. Reached by seaplane."),
 "Noonu": (260, 45, "A northern atoll of spacious, design-led resorts. Most guests arrive by seaplane; some resorts also use domestic flights to Maafaru."),
 "Raa": (190, 95, "North of Baa, quieter and newer on the resort map. Mostly seaplane transfers."),
 "Lhaviyani": (410, 110, "North-east of Malé, known for sheltered lagoons and good diving. Typically a seaplane transfer."),
 "North Malé": (390, 215, "The atoll around the airport: the shortest speedboat transfers in the country, so late arrivals are easy."),
 "South Malé": (390, 315, "Just south of the airport. Speedboat transfers, and a strong mix of luxury and value resorts."),
 "Rasdhoo": (285, 215, "A small atoll on the edge of Ari, well known among divers. Usually reached by seaplane."),
 "North Ari": (205, 265, "Excellent reefs and diving on the western side of the country. Seaplane country."),
 "South Ari": (225, 345, "Famous for whale-shark encounters along its southern reefs. Most resorts are a short seaplane hop."),
 "Dhaalu": (300, 425, "South of Ari, with a handful of large luxury resorts. Seaplane or domestic flight."),
 "Thaa": (330, 490, "Remote and uncrowded, with surf breaks. Reached by domestic flight plus boat."),
 "Gaafu Alifu": (360, 548, "The far south, one of the largest atolls in the world. Reached by domestic flight plus a short boat ride, so the islands feel remote and uncrowded."),
 "Laamu": (430, 525, "Deep south, with surf and conservation projects. Domestic flight plus a short boat ride."),
 "Shaviyani": (345, 26, "One of the northernmost resort atolls, quiet and far from the crowds. Usually a long (about 55-minute) seaplane flight."),
}

MARINE = {
 "Baa": ["Hanifaru Bay hosts one of the world's largest manta-ray aggregations, best roughly May–November; it is snorkel-only (no scuba), and whale sharks are sometimes seen.", "Dive sites include Dhigali Haa and Dharavandhoo Thila; Anga Faru is said to be a nursery for grey reef sharks."],
 "Raa": ["Sites such as Fenfushi Giri, Reethi Thila and the Labyrinth offer colourful reef fish and shark sightings.", "August to November gives the best chance of mantas and the occasional whale shark; January to May is calmest."],
 "North Ari": ["Fish Head (Mushimasmingili Thila) is a protected thila known for dozens of grey reef sharks and masses of blue-lined snapper.", "Ari Atoll is also known for the Fesdu and Halaveli wrecks and for manta and whale-shark encounters; February–April is a favourite window for divers."],
 "South Ari": ["South Ari's southern outer reef is famous for whale-shark encounters, which can happen year-round.", "Ari Atoll thilas such as Kudarah Thila and Broken Rock add reef sharks, turtles and big schools of fish."],
 "North Malé": ["Manta Point is a large manta cleaning station, with manta sightings best in the southwest monsoon (about May–October).", "Banana Reef, Kuda Haa (a 'fish soup' of fusiliers, frogfish and morays) and the MV Maldives Victory wreck are classic dives; HP Reef brings eagle rays and grey reef sharks on the drift."],
 "South Malé": ["Kandooma Thila is known for eagle rays and whitetip and grey reef sharks; Cocoa Thila for big schools of pelagic fish and green turtles.", "The Kuda Giri wreck is a beginner-friendly dive (look for frogfish). Diving peaks December to May; November brings strong currents and big pelagic encounters."],
 "Rasdhoo": ["Hammerhead Point is famous for scalloped hammerhead sharks that gather in the early morning.", "Madivaru Corner and other Rasdhoo reefs add manta rays and plenty of macro life."],
 "Gaafu Alifu": ["Huvadhu (Gaafu) channels such as Vilingilli and Nilandhoo can bring nurse, reef and sometimes hammerhead sharks.", "January to May (northeast monsoon) usually gives the best visibility and thrilling drift dives."],
 "Lhaviyani": ["Kuredu Express is a channel drift dive on the outer reef where currents bring grey reef sharks, eagle rays and big schools of fish; it is listed by PADI as one of the atoll's signature sites.", "The Shipyard, near Felivaru, is two shipwrecks close together — one sits upright with its bow above the surface — and is one of the best-known wreck dives in the Maldives (Visit Maldives).", "Resort house reefs here are known for turtles: Le Méridien's reef has green and hawksbill turtles, and Six Senses Kanuhura's lagoon reef has resident turtles and reef sharks."],
 "Laamu": ["Divers list Laamu among the atolls known for reef-shark encounters; the atoll is also known for surf.", "We have not yet verified named dive sites here — ask your resort's dive centre."],
 "Thaa": ["Divers list Thaa among the atolls where whale sharks can be encountered.", "We have not yet verified named dive sites here — ask your resort's dive centre."],
}
MARINE_SRC = '<p class="srcs">Marine-life notes checked against <a href="https://blog.padi.com/best-maldives-atolls-scuba-diving/" rel="nofollow noopener" target="_blank">PADI</a>, <a href="https://www.padi.com/dive-site/maldives/kuredu-express/" rel="nofollow noopener" target="_blank">PADI dive-site guide</a>, <a href="https://visitmaldives.com/en/places/the-shipyard" rel="nofollow noopener" target="_blank">Visit Maldives</a> and <a href="https://www.divessi.com/en/blog/11-best-dive-sites-in-the-maldives-1186" rel="nofollow noopener" target="_blank">SSI</a>. Sightings are never guaranteed.</p>'
def marine_panel(a):
    m = MARINE.get(a)
    if not m: return f'<div class="panel" id="marine"><h2>🐢 Marine life & diving</h2><p>We have not yet verified named dive sites or signature marine life for {E(a)} Atoll, so we do not list any. Ask your resort&#39;s dive centre — and see our <a href="/best/snorkelling/">best house reefs ranking</a>.</p></div>'
    return f'<div class="panel" id="marine"><h2>🐢 Marine life & diving</h2><ul class="ticks">' + "".join(f"<li>{E(x)}</li>" for x in m) + f'</ul>{MARINE_SRC}</div>'

# ===== atoll facts & helpers (Batch 8) =====
# (administrative atoll, traditional / geographic name, administrative capital, nearest airport for resort guests)
# Names + capitals: statoids.com/umv.html; airports: Wikipedia "List of airports in the Maldives" (checked Nov 2026).
ATOLL_FACTS = {
 "Baa": ("Baa", "South Maalhosmadulu", "Eydhafushi", "Dharavandhoo Airport (DRV)"),
 "Noonu": ("Noonu", "South Miladhunmadulu", "Manadhoo", "Maafaru International Airport (NMF)"),
 "Raa": ("Raa", "North Maalhosmadulu", "Ungoofaaru", "Ifuru Airport (IFU)"),
 "Lhaviyani": ("Lhaviyani", "Faadhippolhu", "Naifaru", "Madivaru Airport (LMV)"),
 "North Malé": ("Kaafu", "North Malé Atoll", "Thulusdhoo", "Velana International Airport (MLE)"),
 "South Malé": ("Kaafu", "South Malé Atoll", "Thulusdhoo", "Velana International Airport (MLE)"),
 "Rasdhoo": ("Alif Alif (Alifu Alifu)", "Rasdhoo Atoll, next to Ari", "Rasdhoo", "Velana International Airport (MLE), by seaplane"),
 "North Ari": ("Alif Alif (Alifu Alifu)", "Ari Atoll, northern part", "Rasdhoo", "Velana International Airport (MLE), by seaplane"),
 "South Ari": ("Alif Dhaal (Alifu Dhaalu)", "Ari Atoll, southern part", "Mahibadhoo", "Villa International Airport Maamigili (VAM)"),
 "Dhaalu": ("Dhaalu", "South Nilandhe", "Kudahuvadhoo", "Dhaalu Airport (DDD) on Kudahuvadhoo"),
 "Thaa": ("Thaa", "Kolhumadulu", "Veymandoo", "Thimarafushi Airport (TMF)"),
 "Laamu": ("Laamu", "Hadhdhunmathi", "Fonadhoo", "Kadhdhoo Airport (KDO)"),
 "Gaafu Alifu": ("Gaafu Alifu", "North Huvadhu", "Villingili", "Kooddoo Airport (GKK)"),
 "Shaviyani": ("Shaviyani", "North Miladhunmadulu", "Funadhoo", "Funadhoo Airport (most resort guests arrive by seaplane)"),
}
FACTS_SRC = '<p class="srcs">Official names and capitals: <a href="https://statoids.com/umv.html" rel="nofollow noopener" target="_blank">Statoids — atolls of the Maldives</a>; airports: <a href="https://en.wikipedia.org/wiki/List_of_airports_in_the_Maldives" rel="nofollow noopener" target="_blank">list of Maldives airports</a>. Checked November 2026.</p>'
REGION = {"Shaviyani": "North", "Noonu": "North", "Raa": "North", "Baa": "North", "Lhaviyani": "North", "North Malé": "Central", "South Malé": "Central", "Rasdhoo": "Central", "North Ari": "Central", "South Ari": "Central", "Dhaalu": "South", "Thaa": "South", "Laamu": "South", "Gaafu Alifu": "South"}
REGION_TXT = {"North": "Big, design-led resorts, Baa's manta season and, furthest north, quiet Shaviyani. Mostly 30–55 minute seaplane flights; a few use domestic flights.", "Central": "The atolls around the airport and Ari to the west: the shortest transfers, the widest choice and the classic dive sites.", "South": "Fewer resorts, emptier reefs and surf. Usually a domestic flight plus a boat, so plan a longer arrival day."}
RNAME = {"North": "Northern", "Central": "Central", "South": "Southern"}
SURF_M = {2, 3, 4, 5, 6, 7, 8, 9}  # roughly Mar–Oct (see when-to-go)
NMALE_MANTA = {4, 5, 6, 7, 8, 9}   # Manta Point, about May–Oct
def alist(a): return [r for r in RESORTS if r["atoll"] == a]
def atags(a):
    l = alist(a); t = set()
    for r in l:
        t.add("seaplane" if "Seaplane" in r["transfer"] else "flight" if "flight" in r["transfer"] else "speed")
        t.add(f"t{r['tier']}")
        if has_kids(r): t.add("kids")
        if r["adults"]: t.add("adults")
        if "surf" in r["tags"]: t.add("surf")
    if a == "Baa" or a == "North Malé": t.add("manta")
    if a == "South Ari": t.add("whaleshark")
    return t
def amonths(a):
    "per month: (season class, [highlights]) for an atoll"
    out = []
    for i in range(12):
        sc = "dry" if i in (11, 0, 1, 2, 3) else "tr" if i in (4, 10) else "wet"
        hl = []
        if a == "Baa" and i in MANTA: hl.append("🐋 Mantas")
        if a == "North Malé" and i in NMALE_MANTA: hl.append("🐋 Mantas")
        if a == "South Ari": hl.append("🦈 Whale sharks")
        if "surf" in atags(a) and i in SURF_M: hl.append("🏄 Surf")
        out.append((sc, hl))
    return out
def amonth_strip(a):
    cells = "".join(f'<a class="am {sc}" href="{murl(i)}" title="{MONTHS[i][0]}: {E(MONTHS[i][1])} · prices {E(MONTHS[i][2])}" aria-label="{MONTHS[i][0]}: {E(MONTHS[i][1])} season, {E(MONTHS[i][2]).lower()} prices{(", " + E(", ".join(hl))) if hl else ""}"><b>{MONTHS[i][0][:3]}</b><small>{"$$$" if MONTHS[i][2]=="Peak" else "$$" if MONTHS[i][2] in ("High","Shoulder","Low–shoulder") else "$"}</small>{"".join(f"<i>{E(h)}</i>" for h in hl)}</a>' for i, (sc, hl) in enumerate(amonths(a)))
    return f'<div class="amonths" role="group" aria-label="{E(a)} Atoll month by month">{cells}</div><p class="mleg"><i class="dry"></i>Dry <i class="tr"></i>Transition <i class="wet"></i>Wet · $ = price level · tap a month for the full planner</p>'
def neighbours(a, n=3):
    x, y, _ = ATOLL_INFO[a]
    return sorted([b for b in ATOLLS if b != a], key=lambda b: (ATOLL_INFO[b][0]-x)**2 + (ATOLL_INFO[b][1]-y)**2)[:n]
def astat(a):
    l = alist(a)
    return dict(n=len(l), avg=round(sum(r["score"] for r in l)/len(l)), top=l[0], fast=min(r["mins"] for r in l), tlo=min(r["tier"] for r in l), thi=max(r["tier"] for r in l), kids=sum(1 for r in l if has_kids(r)), types=sorted({"Seaplane" if "Seaplane" in r["transfer"] else "Flight + boat" if "flight" in r["transfer"] else "Speedboat" for r in l}))
def amap_data():
    out = {}
    for a in ATOLLS:
        s = astat(a); t = s["top"]
        out[aslug(a)] = dict(n=a, c=s["n"], avg=s["avg"], f=s["fast"], tp=" / ".join(s["types"]), p=f'{TIER[s["tlo"]]}' + (f'–{TIER[s["thi"]]}' if s["thi"] != s["tlo"] else ""), d=ATOLL_INFO[a][2], tn=t["name"], ts=t["score"], tu=f'/resorts/{t["slug"]}/', ph=photo(t, 0) or "", r=RNAME[REGION[a]])
    return out
AMAPJS = None
def amap_info(default="north-male"):
    "info card shown next to an interactive atoll map (filled by app.js on hover/focus/tap)"
    return f'<div class="amapinfo" aria-live="polite" data-def="{default}"><p class="muted" style="margin:0">Hover or tap an atoll on the map to preview it — resorts, transfer, price range and the top pick.</p></div>'

def atoll_map(active=None):
    dots = ""
    for a in ATOLLS:
        x, y, _ = ATOLL_INFO.get(a, (300, 300, ""))
        n = sum(1 for r in RESORTS if r["atoll"] == a)
        on = " on" if (a == active or (isinstance(active, (set, list, tuple)) and a in active)) else ""
        dots += f'<a class="adot{on}" href="/atolls/{aslug(a)}/" data-a="{aslug(a)}" data-tags="{" ".join(sorted(atags(a)))}" ><title>{E(a)} Atoll: {n} resort{"s" if n != 1 else ""} we score</title><circle cx="{x}" cy="{y}" r="{10+n*2.2}"/><text x="{x}" y="{y+4}" text-anchor="middle" class="n">{n}</text><text x="{x + (16+n*2.2) * (-1 if x < 330 else 1)}" y="{y+5}" text-anchor="{"end" if x < 330 else "start"}" class="l">{E(a)}</text></a>'
    return f'''<figure class="amap"><svg viewBox="0 0 600 580" role="group" aria-label="Schematic map of Maldives atolls with the number of resorts we score in each"><rect width="600" height="580" rx="24" fill="url(#sea)"/><defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a4a63"/><stop offset="1" stop-color="#062a3d"/></linearGradient></defs>
<g class="plane"><circle cx="402" cy="262" r="6" fill="#f4b942"/><text x="414" y="266" fill="#f4b942" font-size="13" font-weight="700">✈ Velana Intl (MLE)</text></g>{dots}<text x="24" y="560" fill="#9be7df" font-size="12" opacity=".8">Schematic — not to scale. Circle size = resorts we score.</text></svg></figure>'''

def atoll_ocean_table():
    """Atolls index: the water at a glance — dive sites, surf breaks, mantas, whale sharks, best reef."""
    rows = []
    for a in sorted(ATOLLS, key=lambda a: -astat(a)["avg"]):
        ds = [x[0] for x in OC.DIVE if x[1] == a]; br = [n for n, *_ in OC.BREAKS.get(a, [])]
        rf = max(alist(a), key=lambda r: (r["s"]["reef"], r["score"]))
        rows.append([f'<a href="/atolls/{aslug(a)}/">{E(a)}</a>', (f'<a href="/atolls/{aslug(a)}/#divesites">{len(ds)}</a> · ' + E(", ".join(ds[:2]))) if ds else "—", (f'<a href="/atolls/{aslug(a)}/#surf">{len(br)}</a> · ' + E(", ".join(br[:3]))) if br else "—", "✓ Hanifaru Bay" if a == "Baa" else "✓ Manta Point" if a == "North Malé" else "—", "✓ year-round" if a == "South Ari" else "—", f'<a href="/resorts/{rf["slug"]}/">{E(rf["name"])}</a> · {rf["s"]["reef"]}/10'])
    return ('<h2 class="h2" id="ocean" style="margin-top:50px">The water, atoll by atoll</h2><p class="sub">Verified dive sites and surf breaks, the manta and whale-shark hotspots, and the best house reef we score in each atoll.</p>'
            + OC._tbl("Maldives atolls compared for diving, surf and marine life", ["Atoll", "Named dive sites", "Surf breaks", "Mantas", "Whale sharks", "Best house reef"], rows)
            + ocean_series(where="atolls"))
def atolls_index():
    def ac(a):
        l = alist(a); f = min(l, key=lambda r: r["mins"])
        return f'<a class="post acard" href="/atolls/{aslug(a)}/" data-tags="{" ".join(sorted(atags(a)))}"><div class="ph">{img(l[0], 0, "pimg") or art(a)}</div><div class="t"><span class="kicker">{len(l)} resort{"s" if len(l)!=1 else ""} · fastest ~{f["mins"]} min</span><h3>{E(a)} Atoll</h3><p>{E(ATOLL_INFO.get(a,(0,0,""))[2])}</p><p class="toppick">Top: <b>{E(l[0]["name"])}</b> · {l[0]["score"]}</p></div></a>'
    regions = ""
    for rg in ("North", "Central", "South"):
        al = [a for a in ATOLLS if REGION[a] == rg]
        regions += f'<div class="aregion" id="region-{rg.lower()}"><h2 class="h2">{RNAME[rg]} atolls <small>{len(al)} atolls · {sum(len(alist(a)) for a in al)} resorts</small></h2><p class="sub">{E(REGION_TXT[rg])}</p><div class="posts">{"".join(ac(a) for a in al)}</div></div>'
    FL = [("", "All"), ("speed", "🚤 Speedboat transfer"), ("manta", "🐋 Mantas"), ("whaleshark", "🦈 Whale sharks"), ("surf", "🏄 Surf"), ("kids", "🧒 Kids' clubs"), ("adults", "💑 Adults-only option"), ("t3", "💸 $$$ resorts"), ("flight", "✈️ Remote (flight + boat)")]
    flt = '<div class="bfilt afilt" role="group" aria-label="Highlight atolls on the map">' + "".join(f'<button type="button" class="chip{" on" if not k else ""}" data-af="{k}" aria-pressed="{"true" if not k else "false"}">{E(t)}</button>' for k, t in FL) + '<span class="bfc" id="afc" aria-live="polite">' + str(len(ATOLLS)) + ' atolls</span></div>'
    rows = ""
    for a in sorted(ATOLLS, key=lambda a: -astat(a)["avg"]):
        s = astat(a); fa = ATOLL_FACTS[a]
        rows += f'<tr data-n="{s["n"]}" data-avg="{s["avg"]}" data-top="{s["top"]["score"]}" data-m="{s["fast"]}" data-t="{s["tlo"]}" data-tags="{" ".join(sorted(atags(a)))}"><th class="rk" style="text-align:left"><a href="/atolls/{aslug(a)}/"><b>{E(a)}</b></a><div class="rsn">{E(fa[1])} · {RNAME[REGION[a]]}</div></th><td>{s["n"]}</td><td>{s["avg"]}</td><td><a href="/resorts/{s["top"]["slug"]}/">{E(s["top"]["name"])}</a> ({s["top"]["score"]})</td><td class="tr">{" / ".join(s["types"])} · ~{s["fast"]}m</td><td>{TIER[s["tlo"]]}{("–" + TIER[s["thi"]]) if s["thi"] != s["tlo"] else ""}</td><td>{s["kids"]}</td></tr>'
    sb = lambda lab, k: f'<td role="columnheader" aria-sort="none"><button type="button" class="srt" data-sk="{k}">{lab}</button></td>'
    table = f'<h2 class="h2" id="compare-atolls" style="margin-top:50px">Every atoll compared</h2><p class="sub">Sorted by average MaldivesScore. Tap a column header to re-sort.</p><div style="overflow-x:auto"><table class="cmptable rankt atable"><thead><tr><th style="text-align:left">Atoll</th>{sb("Resorts","n")}{sb("Avg score","avg")}{sb("Top resort","top")}{sb("Fastest transfer","m")}{sb("Price from","t")}<td><b>Kids&#39; clubs</b></td></tr></thead><tbody>{rows}</tbody></table></div>'
    st = {a: astat(a) for a in ATOLLS}
    speed = sorted([a for a in ATOLLS if "speed" in atags(a)], key=lambda a: -st[a]["avg"])
    fam = max(ATOLLS, key=lambda a: (st[a]["kids"], st[a]["avg"]))
    val = max([a for a in ATOLLS if st[a]["n"] >= 2], key=lambda a: (sum(r["s"]["value"] for r in alist(a))/st[a]["n"], st[a]["n"]))
    surf = [a for a in ATOLLS if "surf" in atags(a)]
    lux = max(ATOLLS, key=lambda a: (sum(1 for r in alist(a) if r["tier"] == 5), st[a]["avg"]))
    remote = [a for a in ATOLLS if "flight" in atags(a)]
    al = lambda xs: ", ".join(f'<a href="/atolls/{aslug(x)}/">{E(x)}</a>' for x in xs)
    choose = [("🌙 You land late or hate long transfers", al(speed[:2]), "Speedboats run after dark; seaplanes only fly in daylight."),
              ("🐋 You want to swim with mantas", al(["Baa"]), "Hanifaru Bay, roughly May–November (snorkel only)."),
              ("🦈 You want whale sharks", al(["South Ari"]), "Encounters along the southern reef can happen year-round."),
              ("👨‍👩‍👧 You are travelling with kids", al([fam]), f"{st[fam]['kids']} of the {st[fam]['n']} resorts we score there have a confirmed kids' club."),
              ("💸 You want the best value", al([val]), "Highest average value sub-score of any atoll we cover."),
              ("💎 You want the most ultra-luxury choice", al([lux]), f"{sum(1 for r in alist(lux) if r['tier']==5)} $$$$$ resorts we score."),
              ("🏄 You surf", al(surf), "Resorts with breaks nearby; season roughly March–October."),
              ("🏝️ You want to feel far away", al(remote), "Domestic flight plus boat — fewer resorts, emptier reefs.")]
    chooser = '<div class="panel" id="chooser"><h2>Which atoll is for you?</h2><p class="muted" style="margin-top:-6px">Start from what matters most — every answer is worked out from the resorts we score.</p><div class="achoose">' + "".join(f'<div><b>{t}</b><span>→ {x}</span><small>{E(w)}</small></div>' for t, x, w in choose) + '</div></div>'
    ld = [crumbs_ld([("Home","/"),("Atolls","/atolls/")]), {"@context":"https://schema.org","@type":"ItemList","name":"Maldives atolls with resorts scored by MaldivesScore","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/atolls/{aslug(a)}/","name":f"{a} Atoll"} for i, a in enumerate(ATOLLS)]}]
    return head(f"Maldives Atolls Map: Where to Stay ({YEAR}) | MaldivesScore", "An interactive atoll map of the Maldives: every atoll compared on resorts, transfer, price and marine life, with the best resorts in each.", "/atolls/", ldtag(ld)) + f'''
<section class="dhero{phx(8)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0 0 10px">Maldives atoll map</h1><p style="opacity:.85;max-width:660px">Where you stay decides your transfer, your marine life and your budget. {len(ATOLLS)} atolls, {len(RESORTS)} resorts scored — hover or tap the map to preview each one.</p><p><a class="btn btn-lagoon" href="#chooser">Which atoll is for me? ↓</a> <a class="btn btn-ghost" href="#compare-atolls">Compare every atoll</a></p></div></section>
<section style="padding-top:40px"><div class="wrap">{flt}<div class="agrid">{atoll_map()}<div>{amap_info()}<h2 class="h2" style="margin-top:22px;font-size:26px">Quick rules</h2><ul class="ticks"><li><b>Late flight?</b> North or South Malé — speedboats run after dark.</li><li><b>Mantas?</b> Baa, home of Hanifaru Bay.</li><li><b>Whale sharks?</b> South Ari.</li><li><b>Surf & solitude?</b> Laamu or Thaa via domestic flight.</li></ul><p><a href="/blog/maldives-atolls-explained/">Read: the Maldives atolls explained →</a></p></div></div>
{chooser}<div class="panel afind"><h2>📍 Which atoll is my resort in?</h2><p class="muted" style="margin-top:-6px">Type any of the {len(RESORTS)} resorts we score (typos are fine) and jump straight to its atoll — transfer times, marine life and every rival in the same lagoon.</p>{rpick("atoll", "Resort name", "rpat")}</div>{regions}{table}{atoll_ocean_table()}</div></section>''' + foot()

def avs(a):
    ps = [(k, (x, y)) for k, (x, y) in sorted(vs_pairs().items(), key=lambda kv: -(kv[1][0]["score"] + kv[1][1]["score"])) if x["atoll"] == a and y["atoll"] == a]
    if not ps: return ""
    return f'<div class="panel" id="h2h"><h2>⚖️ Head-to-heads in {E(a)} Atoll</h2><p class="muted" style="margin-top:-6px">Same transfer, same reefs, same season — so these come down to the resort itself.</p><div class="vspop">' + "".join(vs_tile(k, x, y) for k, (x, y) in ps[:6]) + f'</div><p style="margin:12px 0 0"><a href="/vs/?atoll={_q(a)}#all">Every match-up involving {E(a)} resorts →</a></p></div>'
def atoll_trip(a, lst):
    ai = [r for r in lst if "all-inclusive" in r["tags"]]; kc = [r for r in lst if has_kids(r)]; rom = [r for r in lst if r["adults"] or "romance" in r["tags"]]
    lo = min(r["tier"] for r in lst)
    def nm(l): return ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in l[:3]) if l else "none of the resorts we score here"
    rows = [("💑", "Honeymoon", "maldives-honeymoon-guide", (f"{len(rom)} romance-led or adults-only resort{'s' if len(rom)!=1 else ''}: {nm(rom)}." if rom else "No romance-led or adults-only resort among those we score here — check villa privacy instead.")),
            ("👨‍👩‍👧", "Families", "maldives-with-kids", (f"{len(kc)} with a confirmed kids' club: {nm(kc)}." if kc else "No confirmed kids' club at the resorts we score here.")),
            ("💸", "Budget", "maldives-on-a-budget", f"Lowest price band here: {TIER[lo]} ({TIER_TXT[lo].lower()}). " + ("Speedboat transfers keep costs down." if any(not any(x in r["transfer"] for x in ["Seaplane","flight"]) for r in lst) else "Budget for a seaplane or domestic-flight transfer.")),
            ("🍹", "All-inclusive", "all-inclusive-maldives-resorts-guide", (f"{len(ai)} all-inclusive resort{'s' if len(ai)!=1 else ''}: {nm(ai)}." if ai else "None of the resorts we score here sells all-inclusive as its main offer — compare half board plus drinks."))]
    return f'<div class="panel" id="plan-guides"><h2>📘 Plan a {E(a)} Atoll trip by trip type</h2><p class="muted" style="margin-top:-6px">What {E(a)} offers for each of our four pillar guides.</p><div class="trips">' + "".join(f'<div class="trip"><span>{e} {t}</span><small style="margin:6px 0">{x}</small><a href="/blog/{g}/">Read the {t.lower()} guide →</a></div>' for e, t, g, x in rows) + '</div></div>'
def atoll_page(a):
    lst = [r for r in RESORTS if r["atoll"] == a]
    path = f"/atolls/{aslug(a)}/"
    fast = min(lst, key=lambda r: r["mins"]); avg = round(sum(r["score"] for r in lst)/len(lst))
    faq = [(f"What is the best resort in {a} Atoll?", f"On our scores, {lst[0]['name']} ({lst[0]['score']}/100)."),
           (f"When is the best time to visit {a} Atoll?", BEST_MONTHS.get(a, "December to April is the dry season; late April and November are good-value shoulder months").rstrip(".") + ". On our month ratings the best months here are " + ", ".join(MONTHS[i][0] for i in amonths_pick(a)) + "."),
           (f"How do you get to {a} Atoll?", f"Of the resorts we score here, the quickest is {fast['name']}: {fast['transfer'].lower()}, about {fast['mins']} minutes from Malé.")]
    ld = [crumbs_ld([("Home","/"),("Atolls","/atolls/"),(f"{a} Atoll",path)]), {"@context":"https://schema.org","@type":"ItemList","name":f"Best resorts in {a} Atoll","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/resorts/{r['slug']}/","name":r["name"]} for i,r in enumerate(lst)]},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in faq]}]
    stats = f'<div class="astats"><div><b>{len(lst)}</b>resorts scored</div><div><b>{avg}</b>average score</div><div><b>~{fast["mins"]} min</b>fastest transfer</div><div><b>{lst[0]["score"]}</b>top score</div></div>'
    kids = [r for r in lst if has_kids(r)]; reefs = [r for r in lst if r["d"].get("house_reef")]
    types = sorted({r["transfer"] for r in lst}); tiers = sorted({r["tier"] for r in lst})
    faq.append((f"Which {a} Atoll resorts have a kids' club?", (", ".join(r["name"] for r in kids) + ".") if kids else "None of the resorts we score here has a confirmed kids' club."))
    chp = min(lst, key=lambda r: (r["tier"], -r["score"])); rf = max(lst, key=lambda r: (r["s"]["reef"], r["score"])); adl = [r["name"] for r in lst if r["adults"]]
    faq += [(f"What is the most affordable resort we score in {a} Atoll?", f"{chp['name']} has the lowest price level here ({TIER[chp['tier']]}, {TIER_TXT[chp['tier']].lower()}) and scores {chp['score']}/100. Prices vary by date."),
            (f"Which {a} Atoll resort is best for snorkelling?", f"{rf['name']} has the highest reef & snorkel score of the resorts we score here ({rf['s']['reef']}/10)."),
            (f"Are there adults-only resorts in {a} Atoll?", (", ".join(adl) + " " + ("is" if len(adl)==1 else "are") + " adults-only.") if adl else f"None of the {a} Atoll resorts we score is adults-only.")]
    fa = ATOLL_FACTS[a]; st = astat(a); tg = atags(a)
    late = [r for r in lst if not any(x in r["transfer"] for x in ["Seaplane", "flight"])]
    faq += [(f"What is the official name of {a} Atoll?", f"{a} is in the administrative atoll of {fa[0]}; its traditional (geographic) name is {fa[1]}. The administrative capital is {fa[2]}."),
            (f"What is the nearest airport to {a} Atoll?", f"For resort guests: {fa[3]}. International flights land at Velana International Airport (MLE) near Malé, and resorts arrange the onward transfer."),
            (f"Can I arrive late at night and still reach a {a} Atoll resort?", (f"Yes, at {', '.join(r['name'] for r in late)}: the transfer is by speedboat, which can run after dark." if late else f"Usually not the same evening. The {a} Atoll resorts we score are reached by seaplane or domestic flight, which operate in daylight — plan a night near Malé if you land late."))]
    if a in OC.BREAKS: faq.append((f"Is there surf in {a} Atoll?", f"Yes. Named breaks include " + ", ".join(n for n, *_ in OC.BREAKS[a]) + ". Swell season is roughly March/April to October, peaking June to September." + ((" Resorts we score here with a surf programme: " + ", ".join(BY[sl]["name"] for sl in OC.SURF if sl in BY and BY[sl]["atoll"] == a) + ".") if any(sl in BY and BY[sl]["atoll"] == a for sl in OC.SURF) else "")))
    ds = [x for x in OC.DIVE if x[1] == a]
    if ds: faq.append((f"What are the best dive sites in {a} Atoll?", "Named sites we have verified: " + "; ".join(f"{n} ({k[0].lower() + k[1:]})" for n, _, _, k in ds) + ". Your resort's dive centre decides which it visits."))
    faq.append(list_cost_faq(lst, f"{a} Atoll resorts"))
    ld[-1] = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in faq]}
    ld.append({"@context":"https://schema.org","@type":"TouristDestination","name":f"{a} Atoll","alternateName":[fa[1]] if fa[1] != f"{a} Atoll" else [],"description":ATOLL_INFO[a][2],"url":f"{SITE}{path}","containedInPlace":{"@type":"Country","name":"Maldives"},"touristType":[x for x, k in [("Families","kids"),("Couples","adults"),("Divers","manta"),("Surfers","surf")] if k in tg] or ["Couples","Families"]})
    facts = f'<div class="panel" id="facts"><h2>📌 {E(a)} Atoll at a glance</h2><p class="muted" style="margin-top:-6px">New to Dhivehi place names? Atoll, faru, thila and kandu are explained in our <a href="/blog/maldives-glossary/">Maldives glossary</a>; what lives on its reefs, month by month, in the <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a>.</p><dl class="afacts"><div><dt>Administrative atoll</dt><dd>{E(fa[0])}</dd></div><div><dt>Traditional name</dt><dd>{E(fa[1])}</dd></div><div><dt>Atoll capital</dt><dd>{E(fa[2])}</dd></div><div><dt>Region</dt><dd><a href="/atolls/#region-{REGION[a].lower()}">{RNAME[REGION[a]]} atolls</a></dd></div><div><dt>Nearest airport for guests</dt><dd>{E(fa[3])}</dd></div><div><dt>Transfer types</dt><dd>{E(" / ".join(st["types"]))}</dd></div></dl>{FACTS_SRC}</div>'
    good, skip = [], []
    if "speed" in tg: good.append("Late arrivals and short trips — speedboats run after dark")
    else: skip.append("You land after dark and want to be on the island tonight — seaplanes and domestic flights fly in daylight only")
    if "seaplane" in tg: good.append("A seaplane arrival over the reefs")
    if "flight" in tg: good.append("Feeling far from everything — a domestic flight plus a boat"); skip.append("You want the shortest possible transfer")
    if "manta" in tg: good.append("Manta rays in season" + (" at Hanifaru Bay (roughly May–Nov)" if a == "Baa" else " at Manta Point (about May–Oct)"))
    if "whaleshark" in tg: good.append("Whale-shark encounters, possible year-round")
    if "surf" in tg: good.append("Surfers — breaks near the resorts, roughly Mar–Oct")
    if st["kids"]: good.append(f"Families — {st['kids']} resort{'s' if st['kids']!=1 else ''} with a confirmed kids' club")
    else: skip.append("You need a kids' club — none confirmed at the resorts we score here")
    if "adults" in tg: good.append("Couples — includes an adults-only resort")
    if st["tlo"] == 5: skip.append("You are on a tight budget — every resort we score here is ultra-luxury")
    elif "t3" in tg: good.append("Value hunters — at least one $$$ resort")
    if st["n"] <= 2: skip.append(f"You want lots of choice — we score only {st['n']} resort{'s' if st['n']!=1 else ''} here")
    who = f'<div class="panel" id="who"><h2>Is {E(a)} Atoll right for you?</h2><div class="pc"><div style="background:#ecfaf7"><h3>👍 Great for</h3><ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in good)}</ul></div><div style="background:#fff1ef"><h3>👎 Think twice if</h3><ul class="ticks no">{"".join(f"<li>{E(x)}</li>" for x in skip) or "<li>Nothing major — check each resort&#39;s transfer and price</li>"}</ul></div></div></div>'
    nb = neighbours(a)
    nrows = "".join(f'<tr class="{"cur" if x == a else ""}"><th><a href="/atolls/{aslug(x)}/">{E(x)}</a>{" <small>(this atoll)</small>" if x == a else ""}</th><td>{astat(x)["n"]}</td><td>{astat(x)["avg"]}</td><td>~{astat(x)["fast"]} min · {E(" / ".join(astat(x)["types"]))}</td><td>{TIER[astat(x)["tlo"]]}{("–" + TIER[astat(x)["thi"]]) if astat(x)["thi"] != astat(x)["tlo"] else ""}</td><td><a href="/resorts/{astat(x)["top"]["slug"]}/">{E(astat(x)["top"]["name"])}</a></td></tr>' for x in [a] + nb)
    nbt = f'<div class="panel" id="neighbours"><h2>🧭 {E(a)} vs the nearest atolls</h2><p class="muted" style="margin-top:-6px">Torn between neighbours? Here is how they compare on the resorts we score.</p><div style="overflow-x:auto"><table class="cmptable nbt"><thead><tr><th>Atoll</th><td><b>Resorts</b></td><td><b>Avg score</b></td><td><b>Fastest transfer</b></td><td><b>Price</b></td><td><b>Top resort</b></td></tr></thead><tbody>{nrows}</tbody></table></div></div>'
    mon = f'<div class="panel" id="months"><h2>🗓️ {E(a)} Atoll month by month</h2><p class="muted" style="margin-top:-6px">{E(BEST_MONTHS.get(a, "December–April is the dry season; late April and November are good-value shoulder months"))}.</p>{amonth_strip(a)}<p class="atollbox" style="margin:12px 0 0">🗓️ <b>Our pick of months for {E(a)}:</b> ' + ", ".join(f'<a href="{murl(i)}">{MONTHS[i][0]}</a>' + (f' ({E(", ".join(h for h in amonths(a)[i][1] if "Whale" not in h))})' if [h for h in amonths(a)[i][1] if "Whale" not in h] else f' ({moverall(i)}/100)') for i in amonths_pick(a)) + ' · best-placed resort here in those months: ' + ", ".join(dict.fromkeys(f'<a href="/resorts/{x["slug"]}/">{E(x["name"])}</a>' for i in amonths_pick(a) for x in [min(alist(a), key=lambda r: mrank(i)[r["slug"]])])) + '.</p></div>'
    gtl = (f"Speedboat resorts here ({', '.join(E(r['name']) for r in late)}) can be reached after dark. " if late else "") + ("Seaplanes fly in daylight only, so with a late international arrival you may need a night near Malé. " if "seaplane" in tg else "") + (f"Domestic flights land at {E(fa[3])}, then a boat completes the trip. " if "flight" in tg else "")
    bud = ""
    for tr in (3, 4, 5):
        pool = [r for r in lst if r["tier"] == tr]
        if pool: bud += f'<div><span class="kicker">{TIER[tr]} · {TIER_TXT[tr]}</span>{mini(pool[0], "atoll-budget")}</div>'
    bud = f'<div class="panel bbud" id="budget"><h2>Best {E(a)} pick at every budget</h2><p class="muted" style="margin-top:-6px">The highest-scoring resort here in each price level.</p><div class="bbg">{bud}</div></div>' if bud.count("kicker") > 1 else ""
    kc_ = [r for r in lst if has_kids(r)]
    fb = '<button type="button" class="chip on" data-bf="" aria-pressed="true">All</button>' + "".join(f'<button type="button" class="chip" data-bf="t{x}" aria-pressed="false">{TIER[x]}</button>' for x in tiers) if len(lst) > 2 else ""
    if fb and any(r["mins"] <= 30 for r in lst) and not all(r["mins"] <= 30 for r in lst): fb += '<button type="button" class="chip" data-bf="q" aria-pressed="false">⏱ ≤ 30 min transfer</button>'
    if fb and kc_ and len(kc_) < len(lst): fb += '<button type="button" class="chip" data-bf="k" aria-pressed="false">🧒 Kids&#39; club</button>'
    afilt = f'<div class="bfilt" role="group" aria-label="Filter {E(a)} resorts">{fb}<span class="bfc" id="bfc" aria-live="polite">{len(lst)} resorts</span></div>' if fb else ""
    anav = '<nav class="secnav anav" aria-label="On this page">' + "".join(f'<a href="#{k}">{v}</a>' for k, v in [("facts","At a glance"),("who","Right for you?"),("months","Months"),("tour","Photos"),("marine","Marine life"),("transfers","Transfers"),("ranked","Ranked"),("neighbours","Nearby atolls"),("afaq","FAQ")]) + '</nav>'
    mbar = f'<div class="mbar" id="mbar"><div><b>#1 in {E(a)}: {E(lst[0]["name"])}</b><span>MaldivesScore {lst[0]["score"]}/100 · {TIER[lst[0]["tier"]]}</span></div><a class="btn btn-primary" href="{aff(lst[0], "atoll-mbar")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div>'

    bfa = []
    for b_ in BESTS:
        if b_["slug"] == "guest-favourites": continue
        q_ = [r for r in best_list(b_) if r["atoll"] == a]
        if q_:
            pos = best_list(b_).index(q_[0]) + 1
            bfa.append(f'<a href="/best/{b_["slug"]}/" class="bfa"><span>{b_["emoji"]} {E(b_["title"])}</span><b>{E(q_[0]["name"])}</b><small>#{pos} in the Maldives-wide ranking</small></a>')
    bfa_html = f'<div class="panel"><h2>🏆 Best in {E(a)} Atoll for…</h2><p class="muted" style="margin-top:-6px">The highest-placed {E(a)} resort in each of our trip-type rankings.</p><div class="bfas">{"".join(bfa)}</div></div>' if bfa else ""
    plan = f'''<div class="panel"><h2>Planning a stay in {E(a)} Atoll</h2><div class="pc"><div style="background:#eef6fb"><h3>🗓️ Best months</h3><p style="margin:0">{E(BEST_MONTHS.get(a, "December–April is the dry season; late April and November are good-value shoulder months"))}.</p></div><div style="background:#eef6fb"><h3>🛩️ Getting there</h3><p style="margin:0">{E(" / ".join(types))} — from ~{min(r["mins"] for r in lst)} to ~{max(r["mins"] for r in lst)} minutes from Malé for the resorts we score. {gtl}</p></div><div style="background:#ecfaf7"><h3>🐠 House reefs</h3><p style="margin:0">{len(reefs)} of {len(lst)} resorts here have a house reef we could confirm{(": " + ", ".join(E(r["name"]) for r in reefs[:4])) if reefs else ""}.</p></div><div style="background:#fff7e6"><h3>👨‍👩‍👧 Kids & price</h3><p style="margin:0">{len(kids)} with a confirmed kids' club. Price levels: {" · ".join(TIER[t] for t in tiers)}.</p></div></div></div>'''
    table = '<h2 class="h2">Every resort in ' + E(a) + ' Atoll, ranked</h2>' + afilt + rank_table(lst, None, "atoll-table", lambda r: r["highlight"] + " · " + r["best"]) + '<h2 class="h2" style="margin-top:44px">Full reviews</h2>'
    faq_html = f'<div class="panel faq" id="afaq" style="margin-top:30px"><h2>FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(t)}</p></details>" for q,t in faq)}</div>'
    withp = [r for r in lst if photo(r, 0)]
    tour = ""
    if withp:
        tiles = "".join(f'<figure class="tt"><img src="{photo(r, k)}" alt="{E(r["name"])}, {E(a)} Atoll — photo via Booking.com" width="500" height="334" loading="lazy" decoding="async" referrerpolicy="no-referrer" {lba(r, k, "atoll-tour")}><figcaption>{E(r["name"])}</figcaption></figure>' for r in withp for k in range(min(2, len(BK[r["slug"]]["photos"]))))
        tour = f'<div class="panel" id="tour"><h2>📷 Photo tour of {E(a)} Atoll</h2><p class="muted" style="margin-top:-6px">{len(withp)} of {len(lst)} resorts here have licensed Booking.com photos. Tap any photo to open the gallery — each comes with a link to the full review and live prices.</p><div class="ttour lbset">{tiles}</div><span class="credit2">Photos: Booking.com</span></div>'
    mx = max(r["mins"] for r in lst)
    tbars = "".join(f'<div class="tb"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a><i><b style="width:{max(6, r["mins"]/max(mx,60)*100):.0f}%"></b></i><span>{"🛩️" if "Seaplane" in r["transfer"] else "✈️" if "flight" in r["transfer"] else "🚤"} ~{r["mins"]} min</span></div>' for r in sorted(lst, key=lambda r: r["mins"]))
    tchart = f'<div class="panel" id="transfers"><h2>🕒 Transfer times from Malé</h2><p class="muted" style="margin-top:-6px">Door-to-jetty estimates for every {E(a)} resort we score, quickest first. Seaplanes fly in daylight only.</p><div class="tbars">{tbars}</div></div>'
    return head(f"Best Resorts in {a} Atoll, Maldives ({YEAR}) | MaldivesScore", f"The {len(lst)} {a} Atoll resorts we score, ranked: transfer times, villas, house reefs, dining and who each is best for.", path, ldtag(ld) + hpre(lst[0]), og=photo(lst[0], 0)) + f'''
<section class="dhero{phero(lst[0])[0]}"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/atolls/">Atolls</a> / {E(a)}</div><h1 style="font-size:clamp(34px,5vw,56px);margin:0 0 10px">Best resorts in {E(a)} Atoll</h1><p style="opacity:.85;max-width:680px">{E(ATOLL_INFO.get(a,(0,0,""))[2])}</p><p><a class="btn btn-lagoon" href="#ranked">See all {len(lst)} resorts ranked ↓</a></p></div>{phero(lst[0])[1]}</section>
<section style="padding-top:28px"><div class="wrap">{anav}{stats}{facts}{who}{plan}{mon}{bfa_html}{atoll_trip(a, lst)}{band_strip(lst, "atoll-band-" + aslug(a), "across the " + a + " Atoll resorts we score")}{avail(lst[:2] if len(lst) > 1 else lst, "atoll-avail-" + aslug(a), "Check dates at the top " + a + " Atoll resorts")}{tour}{marine_panel(a)}{atoll_ocean(a)}{tchart}{(f'<div class="panel newin"><h2>✨ New reviews in {E(a)} Atoll</h2>' + newgrid([r for r in lst if is_new(r)], "atoll-new") + '</div>') if any(is_new(r) for r in lst) else ''}<div id="ranked"></div>{table}<div class="grid" id="bgrid">{"".join(card(r) for r in lst)}</div>{bud}{nbt}{avs(a)}{faq_html}<h2 class="h2" style="margin-top:50px">Explore the other atolls</h2><div class="agrid sm">{atoll_map(a)}<div>{amap_info(aslug(a))}<p class="sub" style="margin-top:14px">Every atoll has a different character. Compare transfer times before you fall in love with a villa — see our <a href="/blog/seaplane-vs-speedboat/">seaplane vs speedboat guide</a> and <a href="/atolls/#compare-atolls">every atoll compared</a>.</p></div></div></div></section>{mbar}''' + foot()

# ===== month planner =====
MONTHS = [
 ("January","Dry","Peak","Calm seas and excellent visibility; one of the most reliable months."),
 ("February","Dry","Peak","Typically the driest month — great for honeymoons and snorkelling."),
 ("March","Dry","High","Hot, sunny and calm; surf season starts to build in the south."),
 ("April","Dry → transition","High","Warmest water; Easter pushes prices up. Late April is a sweet spot."),
 ("May","Wet season begins","Shoulder","Monsoon changeover: more showers and wind, falling prices."),
 ("June","Wet","Low","Showers and breezier days, but some of the best value of the year; manta season in Baa gets going."),
 ("July","Wet","Low","Summer holidays add demand; Baa manta activity is often strong."),
 ("August","Wet","Low–shoulder","Mixed weather with sunny spells; good surf and mantas."),
 ("September","Wet","Low","Often the quietest month — big savings for flexible travellers."),
 ("October","Wet → transition","Shoulder","Weather starts to settle; good value before the high season."),
 ("November","Transition","Shoulder","Our value pick: improving weather before December prices."),
 ("December","Dry","Peak","Dry season returns; Christmas and New Year are the most expensive weeks."),
]

MLIFE = ["Calm seas and the best visibility of the year; whale sharks in South Ari", "Calm seas and excellent visibility; ideal for drift dives", "Good visibility; calm conditions for snorkelling", "Warm water and still-good visibility", "Hanifaru Bay manta season (Baa) begins; Manta Point in North Malé active", "Manta season at Hanifaru Bay (Baa) and Manta Point (North Malé)", "Manta season at Hanifaru Bay and Manta Point", "Manta season at Hanifaru Bay and Manta Point", "Manta season at Hanifaru Bay and Manta Point", "Manta season continues; seas start to settle", "Last of the Baa manta season; strong currents bring big pelagics in South Malé", "Calmer seas return; visibility improves"]
CROWDS = ["Busy", "Busy", "Busy", "Busy around Easter", "Quieter", "Quiet", "Moderate — summer holidays", "Moderate — summer holidays", "Quietest", "Quiet", "Moderate", "Very busy — Christmas & New Year"]
def month_picks():
    top = RESORTS[0]
    best = lambda f, key=lambda r: -r["score"]: sorted([r for r in RESORTS if f(r)], key=key)[0]
    sari = best(lambda r: r["atoll"] == "South Ari")
    short = best(lambda r: not any(x in r["transfer"] for x in ["Seaplane", "flight"]))
    baa = best(lambda r: r["atoll"] == "Baa")
    val = best(lambda r: True, lambda r: (-r["s"]["value"], -r["score"]))
    surf = best(lambda r: "surf" in r["tags"])
    out = []
    for i in range(12):
        if i in (11, 0, 1, 2, 3): ps = [("Top-rated overall", top), ("Whale sharks (year-round) in South Ari", sari), ("Short trip, no seaplane", short)]
        elif i == 4: ps = [("Shoulder-season value", val), ("Surf season builds", surf), ("Short trip, no seaplane", short)]
        elif i == 10: ps = [("Last of manta season in Baa", baa), ("Value before peak prices", val), ("Top-rated overall", top)]
        else: ps = [("Manta season in Baa", baa), ("Low-season value", val), ("Surf season", surf)]
        seen = set(); uniq = []
        for w, r in ps:
            if r["slug"] in seen:
                r = next(x for x in RESORTS if x["slug"] not in seen and x["tier"] >= 4)
                w = "Also top-rated"
            seen.add(r["slug"]); uniq.append((w, r))
        ps = uniq
        ps = [(w, r) for r, w in mbest(i, 3)]  # Batch 12: same month-adjusted picks as the month pages
        out.append([dict(why=w, n=r["name"], s=r["slug"], sc=r["score"], ph=photo(r, 0) or "", u=aff(r, "month")) for w, r in ps])
    return out

def when_page():
    rows = "".join(f'<tr id="m{i}" class="{"dry" if m[1].startswith("Dry") else "wet" if m[1].startswith("Wet") else ""}"><th scope="row"><a href="{murl(i)}">{m[0]}</a><br><small class="muted">{moverall(i)}/100</small></th><td>{m[1]}</td><td>{CLIM[i][0]:.0f}°C · {CLIM[i][2]:.0f} mm · {round(CLIM[i][3])} days</td><td>{m[2]}</td><td>{CROWDS[i]}</td><td>{m[3]}</td><td>{MLIFE[i]}</td></tr>' for i, m in enumerate(MONTHS))
    faq = [("What is the best month to visit the Maldives?","For weather, February to April is the most reliable. For value with decent weather, look at late April or November."),
           ("When is manta season?","Mantas gather in Baa Atoll's Hanifaru Bay during the southwest monsoon, roughly from June to November, with activity varying year to year."),
           ("When is the cheapest time to go?","Usually May to October, outside school holidays. September is often the quietest month."),
           ("When is surf season in the Maldives?", "Roughly March to October, during the southwest monsoon, when swell reaches the outer reefs. Our top surf pick is " + max([r for r in RESORTS if "surf" in r["tags"]], key=lambda r: r["score"])["name"] + " — see the surf ranking for the rest."),
           ("When can you see whale sharks?", "Whale sharks can be seen year-round along the southern reefs of South Ari Atoll; sightings are never guaranteed. Our top-scored South Ari resort is " + alist("South Ari")[0]["name"] + "."),
           ("I land late in the evening — which month matters?", "None: seaplanes fly in daylight all year, so a late arrival is about the transfer, not the month. Speedboat resorts near Malé, such as " + ", ".join(r["name"] for r in sorted([r for r in RESORTS if r["transfer"] == "Speedboat"], key=lambda r: (r["mins"], -r["score"]))[:3]) + ", usually work after dark.")]
    ld = [crumbs_ld([("Home","/"),("When to go","/when-to-go/")]), {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in faq]}]
    picks = lambda key, n=3: "".join(f'<li><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a> ({r["score"]})</li>' for r in sorted(RESORTS, key=key)[:n])
    return head(f"Maldives Month-by-Month Planner ({YEAR}): Weather, Prices & Marine Life | MaldivesScore", "Month-by-month Maldives planner: dry vs wet season, price levels, manta and surf seasons — and the best resorts for each.", "/when-to-go/", ldtag(ld), og=photo([x for x in RESORTS if photo(x,0)][9],0)) + f'''
<section class="dhero{phx(9)}"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0 0 10px">When to go: month by month</h1><p style="opacity:.85;max-width:660px">The Maldives has two seasons: the dry northeast monsoon (roughly December–April) and the wetter southwest monsoon (roughly May–November). Here's what each month means for weather, price and wildlife.</p></div></section>
<section style="padding-top:40px"><div class="wrap"><div class="mpick yr" role="group" aria-label="Pick a month">{"".join(f'<button type="button" aria-pressed="false" data-m="{i}" class="{"dry" if m[1].startswith("Dry") else "wet" if m[1].startswith("Wet") else "tr"}" title="{m[0]}: {E(m[1])} · prices {E(m[2])} · {E(CROWDS[i])}"><b>{m[0][:3]}</b><small>{"$$$" if m[2] in ("Peak",) else "$$" if m[2] in ("High","Shoulder","Low–shoulder") else "$"}</small></button>' for i,m in enumerate(MONTHS))}</div><p class="mleg"><i class="dry"></i>Dry <i class="tr"></i>Transition <i class="wet"></i>Wet · $ = price level (low → peak)</p><div class="mout" id="mout" aria-live="polite"></div>
{cheap_months()}<h2 class="h2" style="margin-top:36px" id="months">Pick a month: 12 full guides</h2><p class="sub">Each month has its own page with the weather in numbers, holidays, trip-by-trip verdicts and the 8 best resorts for that month. The badge is our month score out of 100.</p><div class="mcards">{"".join(f'<a class="mcard {mseason(i)}" href="{murl(i)}"><h3 class="serif">{m[0]} <span>{moverall(i)}</span></h3><small>☀️ {CLIM[i][0]:.0f}°C · 🌧️ {CLIM[i][2]:.0f} mm · 🌊 {CLIM[i][4]:.0f}°C</small><p>{E(m[3])}</p><small><b>Prices:</b> {E(m[2])} · <b>#1:</b> {E(mbest(i,1)[0][0]["name"])}</small></a>' for i, m in enumerate(MONTHS))}</div>
<h2 class="h2" style="margin-top:36px" id="finder">Which month suits you?</h2><p class="sub">Tap what matters most — we rank the months on our editorial ratings, instantly.</p><div class="mfind" role="group" aria-label="What matters most">{"".join(f'<button type="button" data-k="{k}" aria-pressed="false">{MRK[k]}</button>' for k in MRK)}<button type="button" data-k="surf" aria-pressed="false">🏄 Surf</button><button type="button" data-k="dive" aria-pressed="false">🤿 Diving</button><button type="button" data-k="manta" aria-pressed="false">🐋 Mantas</button></div><div class="mfout" id="mfout" aria-live="polite"></div>
<h2 class="h2" style="margin-top:36px">Rain and temperature through the year</h2><div class="panel">{climate_svg()}{CLIM_SRC}</div>
<div style="overflow-x:auto;margin-top:24px"><table class="cmptable mtable"><caption class="sr">Maldives month by month: season, weather, prices, crowds and marine life</caption><tr><th scope="col">Month</th><th scope="col">Season</th><th scope="col">High · rain · rain days</th><th scope="col">Price level</th><th scope="col">Crowds</th><th scope="col">What to expect</th><th scope="col">Marine life & sea</th></tr>{rows}</table></div>
<p style="color:var(--muted);font-size:14px;margin-top:10px">Weather varies year to year; treat this as a general guide, not a forecast. Marine-life seasons checked against <a href="https://blog.padi.com/best-maldives-atolls-scuba-diving/" rel="nofollow noopener" target="_blank">PADI</a> and <a href="https://www.divessi.com/en/blog/11-best-dive-sites-in-the-maldives-1186" rel="nofollow noopener" target="_blank">SSI</a>; sightings are never guaranteed.</p>
{water_calendar()}<h2 class="h2" style="margin-top:40px">Best months by trip type</h2><p class="sub">The timing that suits each kind of trip, with the #1 resort from that ranking.</p><div style="overflow-x:auto"><table class="cmptable ttype"><thead><tr><th>Trip</th><td><b>When to go</b></td><td><b>Months</b></td><td><b>#1 resort</b></td></tr></thead><tbody>{"".join(f'<tr><th><a href="/best/{b["slug"]}/">{b["emoji"]} {E(b["title"])}</a></th><td>{E(TMONTH[b["slug"]][0])}</td><td>{" ".join(f'<a class="mchip" href="{murl(i)}">{MONTHS[i][0][:3]}</a>' for i in TMONTH[b["slug"]][1])}</td><td><a href="/resorts/{best_top(b)["slug"]}/">{E(best_top(b)["name"])}</a></td></tr>' for b in BESTS if b["slug"] in TMONTH)}</tbody></table></div>
<h2 class="h2" style="margin-top:40px" id="trip-timing">Timing tips from our pillar guides</h2><p class="sub">The season advice from each long-form guide, in one place.</p><div class="trips">{"".join(f'<div class="trip"><span>{e} {t}</span><small style="margin:6px 0">{x}</small><a href="/blog/{g}/">Read the guide →</a></div>' for e, t, g, x in [("💑","Honeymoon","maldives-honeymoon-guide","December–April is the most reliable for sunshine but the priciest; late April and November give good weather for less. Manta lovers: Baa Atoll, roughly May–November."),("👨‍👩‍👧","Families","maldives-with-kids","Christmas, Easter and July–August push prices up and fill kids' clubs. Calm dry-season seas suit young snorkellers."),("💸","Budget","maldives-on-a-budget","Shoulder months — late April to May and September to mid-November — are the sweet spot for price and weather."),("🍹","All-inclusive","all-inclusive-maldives-resorts-guide","The same plan costs less outside peak season; watch for meal-plan upgrade offers in the green season.")])}</div>
<h2 class="h2" style="margin-top:40px" id="atolls">Atoll by atoll, month by month</h2><p class="sub">Season colour for every month, plus the wildlife and surf windows that make some atolls special at certain times of year. Tap an atoll for its resorts.</p><div style="overflow-x:auto"><table class="cmptable agrid12"><thead><tr><th>Atoll</th>{"".join(f"<td><b>{m[0][:3]}</b></td>" for m in MONTHS)}</tr></thead><tbody>{"".join(f'<tr><th><a href="/atolls/{aslug(a)}/">{E(a)}</a></th>' + "".join(f'<td class="{sc}" title="{E(a)} · {MONTHS[i][0]}{": " + ", ".join(hl) if hl else ""}">{" ".join(h.split()[0] for h in hl)}</td>' for i, (sc, hl) in enumerate(amonths(a))) + '</tr>' for a in sorted(ATOLLS, key=lambda a: (["North","Central","South"].index(REGION[a]), a)))}</tbody></table></div><p class="mleg"><i class="dry"></i>Dry <i class="tr"></i>Transition <i class="wet"></i>Wet · 🐋 mantas · 🦈 whale sharks · 🏄 surf</p>
<h2 class="h2" style="margin-top:40px">Plan around the wildlife and the waves</h2><div class="seas">{"".join(f'<div class="panel"><h3 style="margin-top:0">{t}</h3><p class="muted">{d}</p><div class="minis one">{"".join(mini(r, "when-season") for r in sorted(RESORTS, key=k)[:3])}</div></div>' for t, d, k in [("🐋 Mantas in Baa (roughly Jun–Nov)", "Stay close to Hanifaru Bay:", lambda r:(r["atoll"]!="Baa",-r["score"])), ("🏄 Surf season (roughly Mar–Oct)", "Resorts with breaks nearby:", lambda r:("surf" not in r["tags"],-r["score"])), ("🦈 Whale sharks (South Ari, year-round)", "South Ari resorts we score:", lambda r:(r["atoll"]!="South Ari",-r["score"]))])}</div>
<div class="panel faq" style="margin-top:30px"><h2>FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(t)}</p></details>" for q,t in faq)}</div></div></section>
<script>const MR={json.dumps([dict(n=MONTHS[i][0], u=murl(i), o=moverall(i), surf=OC.WATER[i][2], dive=OC.WATER[i][0], manta=OC.WATER[i][3], **mrate(i)) for i in range(12)])};document.querySelectorAll('.mfind button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.mfind button').forEach(x=>x.setAttribute('aria-pressed',x===b));const k=b.dataset.k;const t=MR.map((m,i)=>[m,i]).sort((a,c)=>(c[0][k]-a[0][k])||(c[0].o-a[0].o)).slice(0,3);document.getElementById('mfout').innerHTML=t.map(([m],j)=>`<a href="${{m.u}}"><small>#${{j+1}} for ${{b.textContent}}</small><b>${{m.n}}</b><small>Month score ${{m.o}}/100 · read the ${{m.n}} guide →</small></a>`).join('')}});document.querySelector('.mfind button').click();
const AM={json.dumps([[dict(n=a, u=aslug(a), h=hl) for a in ATOLLS for (sc, hl) in [amonths(a)[i]] if hl] for i in range(12)])},M={json.dumps(MONTHS)},P={json.dumps(month_picks())},ML={json.dumps(MLIFE)},CR={json.dumps(CROWDS)};const o=document.getElementById('mout');document.querySelectorAll('.mpick button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.mpick button').forEach(x=>x.setAttribute('aria-pressed',x===b));const m=M[b.dataset.m];history.replaceState(null,'','?m='+b.dataset.m);o.innerHTML=`<b class="serif" style="font-size:24px">${{m[0]}}</b> <a class="btn btn-primary sm" style="margin-left:10px" href="/when-to-go/${{m[0].toLowerCase()}}/">Full ${{m[0]}} guide →</a><span class="tag">${{m[1]}}</span><span class="tag">Prices: ${{m[2]}}</span><span class="tag">Crowds: ${{CR[b.dataset.m]}}</span><p>${{m[3]}}</p><p>🐠 <b>Marine life & sea:</b> ${{ML[b.dataset.m]}}</p>${{AM[b.dataset.m].length?`<p>📍 <b>Atolls in season:</b> ${{AM[b.dataset.m].map(a=>`<a class="mchip" href="/atolls/${{a.u}}/">${{a.n}} · ${{a.h.join(', ')}}</a>`).join(' ')}}</p>`:''}}<h2 style="margin:18px 0 10px;font-size:22px">Where to stay in ${{m[0]}}</h2><p style="margin:0 0 10px"><a class="btn btn-ghost sm" href="/compare/?r=${{P[b.dataset.m].map(x=>x.s).join(',')}}">⚖️ Compare these ${{P[b.dataset.m].length}} side by side</a></p><div class="minis">${{P[b.dataset.m].map(x=>`<div class="mini"><a href="/resorts/${{x.s}}/" tabindex="-1" aria-hidden="true">${{x.ph?`<img class="mph" src="${{x.ph}}" alt="" loading="lazy" referrerpolicy="no-referrer">`:''}}</a><div><small style="color:var(--lagoon-t);font-weight:700;font-size:12px">${{x.why}}</small><a href="/resorts/${{x.s}}/"><b>${{x.n}}</b></a><span>MaldivesScore ${{x.sc}}/100</span><a class="btn btn-primary sm" href="${{x.u}}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>`).join('')}}</div>`}});const qm=+(new URLSearchParams(location.search).get('m')??new Date().getMonth());const bb=document.querySelectorAll('.mpick button')[qm>=0&&qm<12?qm:new Date().getMonth()];bb&&bb.click();</script>''' + foot()


# ===== Batch 12: month pages =====
from months import CLIM, CLIM_SRC, HOL_SRC, EVENTS, NOTE, PACK
MSLUG = [m[0].lower() for m in MONTHS]
def murl(i): return f"/when-to-go/{MSLUG[i]}/"
def mseason(i): return "dry" if MONTHS[i][1].startswith("Dry") else "wet" if MONTHS[i][1].startswith("Wet") else "tr"
SCHOOL = {11, 2, 3, 6, 7}  # Christmas, Easter (Mar/Apr), European summer
def mrate(i):
    "editorial month ratings 1-5 (see methodology)"
    d = CLIM[i][3]
    weather = 5 if d <= 5 else 4 if d <= 9.5 else 3 if d <= 13.5 else 2
    value = {"Peak": 1, "High": 2, "Shoulder": 4, "Low–shoulder": 4, "Low": 5}[MONTHS[i][2]]
    s = MONTHS[i][1]
    sea = 5 if s == "Dry" and i != 11 else 4 if ("→" in s or s == "Transition" or i == 11) else 3
    crowd = {"Busy": 2, "Very busy — Christmas & New Year": 1, "Busy around Easter": 2, "Quieter": 4, "Quiet": 4, "Quietest": 5}.get(CROWDS[i], 3)
    wild = min(5, 3 + (i in MANTA or i in NMALE_MANTA) + (s == "Dry" and i != 11))
    return dict(Weather=weather, Value=value, Sea=sea, Wildlife=wild, Crowds=crowd)
MRK = {"Weather": "☀️ Sunshine", "Value": "💸 Value", "Sea": "🌊 Calm seas", "Wildlife": "🐋 Wildlife", "Crowds": "🧘 Quiet"}
def moverall(i):
    rt = mrate(i)  # sunshine counts three times
    return round((sum(rt.values()) + 2 * rt["Weather"]) / 7 * 20)
def dots(n): return f'<span class="mdots" role="img" aria-label="{n} out of 5">' + "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(5)) + "</span>"
def mfit(r, i):
    "month fit: our score plus month-specific bonuses; returns (fit, reason)"
    b = []
    if r["atoll"] == "Baa" and i in MANTA: b.append((6, "Hanifaru Bay manta season"))
    if r["atoll"] == "North Malé" and i in NMALE_MANTA and r["s"]["reef"] >= 8: b.append((2, "Manta Point season nearby"))
    if r["atoll"] == "South Ari": b.append((4 if mseason(i) == "dry" else 2, "Whale sharks, calm seas" if mseason(i) == "dry" else "Whale sharks year-round"))
    if "surf" in r["tags"] and i in SURF_M: b.append((5, "Surf season"))
    lv = mrate(i)["Value"]
    if lv >= 4 and r["s"]["value"] >= 7: b.append(((r["s"]["value"] - 6) * 1.5, "Low-season value"))
    if lv <= 2 and r["s"]["service"] >= 9: b.append((r["s"]["service"] - 8, "Worth peak prices"))
    if i in SCHOOL and has_kids(r): b.append((3, "Kids' club for the school holidays"))
    if mseason(i) == "wet" and r["transfer"] == "Speedboat" and r["mins"] <= 45: b.append((2, "Short speedboat, fewer weather delays"))
    if mseason(i) == "wet" and r["s"]["reef"] >= 9: b.append((1.5, "Sheltered house reef"))
    if mseason(i) == "dry" and r["s"]["reef"] >= 9: b.append((2, "Best visibility on the house reef"))
    tot = r["score"] + sum(x for x, _ in b)
    why = max(b)[1] if b else "Top-rated all year"
    return tot, why
def mbest(i, n=8):
    return [(r, w) for r, (f, w) in sorted(((r, mfit(r, i)) for r in RESORTS), key=lambda t: -t[1][0])][:n]
def climate_svg(active=None, h=190):
    W, bw = 720, 60
    mx = 250
    bars = ""
    for i, c in enumerate(CLIM):
        x = i * bw + 8; bh = c[2] / mx * (h - 60); y = h - 34 - bh
        cls = ("on " if i == active else "") + mseason(i)
        bars += f'<a href="{murl(i)}"><title>{MONTHS[i][0]}: {c[2]:.0f} mm rain, {c[0]:.0f}°C</title><rect class="cb {cls}" x="{x}" y="{y:.1f}" width="{bw-16}" height="{bh:.1f}" rx="6"/><text x="{x+(bw-16)/2}" y="{y-6:.1f}" class="cv">{c[2]:.0f}</text><text x="{x+(bw-16)/2}" y="{h-18}" class="cm">{MONTHS[i][0][:3]}</text><text x="{x+(bw-16)/2}" y="{h-4}" class="ct">{c[0]:.0f}°</text></a>'
    return f'<figure class="clim"><div class="climx"><svg viewBox="0 0 {W} {h}" role="img" aria-label="Average monthly rainfall in mm and daytime high in °C, Malé">{bars}</svg></div><figcaption>Average rainfall (mm, bars) and daytime high (°C) in Malé. Tap a month.</figcaption>' + dtable("Malé climate by month", ["Month", "Rain (mm)", "Daytime high (°C)", "Sea (°C)", "Season"], [(f'<a href="{murl(k)}">{MONTHS[k][0]}</a>', f"{c[2]:.0f}", f"{c[0]:.0f}", f"{c[4]:.0f}", E(MONTHS[k][1])) for k, c in enumerate(CLIM)]) + '</figure>'
def mstrip_nav(active=None):
    return '<nav class="mnav" aria-label="Months">' + "".join(f'<a class="{mseason(i)}{" on" if i == active else ""}" href="{murl(i)}"{" aria-current=page" if i == active else ""}><b>{m[0][:3]}</b><small>{moverall(i)}</small></a>' for i, m in enumerate(MONTHS)) + '</nav>'
TRIPM = [("💑", "Honeymoon", "honeymoon", lambda i, rt: (rt["Weather"] + rt["Sea"]) / 2 + (0.5 if rt["Value"] >= 4 and rt["Weather"] >= 3 else 0)),
         ("👨‍👩‍👧", "Families", "families", lambda i, rt: (rt["Sea"] + rt["Weather"]) / 2 - (0.5 if i in SCHOOL else 0) + (0.5 if rt["Value"] >= 4 else 0)),
         ("🐠", "Snorkelling", "snorkelling", lambda i, rt: rt["Sea"]),
         ("🤿", "Diving & mantas", "diving", lambda i, rt: max(rt["Sea"], rt["Wildlife"])),
         ("🏄", "Surf", "surf", lambda i, rt: 4.5 if i in SURF_M else 1.5),
         ("💸", "Budget", "value", lambda i, rt: rt["Value"])]
def tverd(x): return ("Great", "g") if x >= 4.25 else ("Good", "o") if x >= 3.25 else ("Fair", "f") if x >= 2.25 else ("Poor", "p")
def mtrip_reason(lbl, i, rt):
    m = MONTHS[i][0]
    return {"Honeymoon": f"{'Reliable sunshine and calm lagoons' if rt['Weather'] >= 4 else ('Showers likely, but quieter resorts' if rt['Crowds'] >= 4 else 'Some showers likely, and busy')}{', at peak prices' if rt['Value'] <= 2 else ', with lower prices' if rt['Value'] >= 4 else ''}.",
            "Families": f"{'School-holiday demand fills kids clubs and lifts prices' if i in SCHOOL else 'Outside the main school holidays'}; {'calm seas for young snorkellers' if rt['Sea'] >= 4 else 'choppier seas some days'}.",
            "Snorkelling": f"{'Calm, clear water — the best visibility of the year' if rt['Sea'] >= 5 else 'Generally good, with some windier days' if rt['Sea'] == 4 else 'Wind and swell can cloud the outer reefs; sheltered house reefs are best'}.",
            "Diving & mantas": ("Manta season in Baa (Hanifaru Bay) and at Manta Point" if (i in MANTA or i in NMALE_MANTA) else "Excellent visibility for drift dives") + "; whale sharks possible in South Ari all year.",
            "Surf": "Southwest-monsoon swells reach the reef passes — surf season." if i in SURF_M else "Out of the main surf season; small swells at best.",
            "Budget": f"Prices: {MONTHS[i][2].lower()}." + (" Among the cheapest months." if rt["Value"] == 5 else " Book early for the best rates." if rt["Value"] <= 2 else "")}[lbl]
def mfaq(i):
    m = MONTHS[i][0]; c = CLIM[i]; rt = mrate(i); top = mbest(i, 3)
    return [(f"Is {m} a good time to visit the Maldives?", f"{MONTHS[i][3]} We rate {m} {moverall(i)}/100 overall: sunshine {rt['Weather']}/5, value {rt['Value']}/5, calm seas {rt['Sea']}/5, wildlife {rt['Wildlife']}/5 and quiet {rt['Crowds']}/5."),
            (f"What is the weather like in the Maldives in {m}?", f"In Malé, {m} averages a daytime high of about {c[0]:.0f}°C, a night-time low of about {c[1]:.0f}°C and about {c[2]:.0f} mm of rain over roughly {round(c[3])} rainy days. The sea is around {c[4]:.0f}°C."),
            (f"Does it rain a lot in {m}?", ("Very little — it is one of the driest months." if c[3] <= 6.5 else "Some showers are likely, but they are usually short." if c[3] <= 12 else "It is one of the wetter months, but rain usually comes in short, heavy bursts between sunny spells.") + f" Expect about {round(c[3])} days with 1 mm or more."),
            (f"Is {m} expensive in the Maldives?", f"Prices are typically {MONTHS[i][2].lower()} in {m}; crowds: {CROWDS[i].lower()}." + (" Christmas and New Year are the most expensive weeks of the year." if i == 11 else "")),
            (f"Which Maldives resort is best in {m}?", f"For {m}, our month-adjusted pick is {top[0][0]['name']} ({top[0][1].lower()}), followed by {top[1][0]['name']} and {top[2][0]['name']}."),
            (f"Can you see manta rays in the Maldives in {m}?", "Yes — it is manta season: Hanifaru Bay in Baa Atoll (roughly June to November) and Manta Point in North Malé (roughly May to October). Sightings are never guaranteed." if (i in MANTA or i in NMALE_MANTA) else "It is outside the main manta season (roughly May/June to November). Mantas can still be seen at some sites, but whale sharks in South Ari, seen year-round, are a better bet.")]
def rainy_plan(i):
    """Batch 15: wet-month panel — indoor and underwater things to plan around showers (verified resort facts only)."""
    if CLIM[i][3] < 8: return ""
    ur = UWG.undersea_restaurants(RESORTS)
    gs = UWG.glass_spas(RESORTS)
    gym = sorted([r for r in RESORTS if r["s"]["fitness"] >= 9], key=lambda r: -r["score"])[:4]
    link = lambda r: f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>'
    return (f'<div class="panel rainy"><h2>☔ A rainy-day plan for {MONTHS[i][0]}</h2><p>{MONTHS[i][0]} averages about {round(CLIM[i][3])} days with rain, but showers in the Maldives usually come and go. Build a few weather-proof treats into your stay:</p><ul class="ticks">'
            f'<li><b>Dine under the sea:</b> ' + ", ".join(f'{link(r)} ({E(x["name"])})' for r, x in ur) + '.</li>'
            f'<li><b>Spa with a view below:</b> the underwater treatment room at {link(BY["huvafen-fushi"])}, or glass-floor rooms at ' + ", ".join(link(r) for r in gs) + '.</li>'
            f'<li><b>Train indoors:</b> our top gym &amp; wellness scores — ' + ", ".join(link(r) for r in gym) + '.</li></ul>'
            '<p class="muted" style="margin:0">More in our <a href="/blog/underwater-maldives-undersea-restaurants-spas/">underwater Maldives guide</a> and the <a href="/best/gym-wellness/">gym &amp; wellness ranking</a>.</p></div>')
def month_page(i):
    return dated(_month_page(i), *month_dates(i))
def _month_page(i):
    m, sea, price, txt = MONTHS[i]; c = CLIM[i]; rt = mrate(i); ov = moverall(i)
    prv, nxt = (i - 1) % 12, (i + 1) % 12
    best = mbest(i, 8); top = best[0][0]
    hero = [x for x, _ in best if photo(x, 0)][0]
    faq = mfaq(i)
    ld = [crumbs_ld([("Home", "/"), ("When to go", "/when-to-go/"), (m, murl(i))]), {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in faq]},
          {"@context": "https://schema.org", "@type": "Article", "headline": f"The Maldives in {m}: weather, prices and where to stay", "dateModified": TODAY, "author": {"@type": "Organization", "name": "MaldivesScore"}, "publisher": {"@type": "Organization", "name": "MaldivesScore", "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/icon-512.png"}}, "image": photo(hero, 0), "mainEntityOfPage": f"{SITE}{murl(i)}"}]
    stats = [("☀️", f"{c[0]:.0f}°C", "avg high"), ("🌙", f"{c[1]:.0f}°C", "avg low"), ("🌧️", f"{c[2]:.0f} mm", "rain"), ("☔", f"{round(c[3])}", "rain days"), ("🌊", f"{c[4]:.0f}°C", "sea")]
    hl = [(a, hh) for a in ATOLLS for (sc, hh) in [amonths(a)[i]] if hh]
    neigh = [prv, i, nxt]
    def cell(j, v): return f'<td class="{"on" if j == i else ""}">{v}</td>'
    ntable = ('<div class="tscroll"><table class="cmptable mcmp"><thead><tr><th scope="col"><span class="sr">Compare</span></th>' + "".join(f'<th scope="col" class="{"on" if j == i else ""}"><a href="{murl(j)}">{MONTHS[j][0]}</a></th>' for j in neigh) + '</tr></thead><tbody>'
              + "".join(f'<tr><th scope="row">{lab}</th>' + "".join(cell(j, f(j)) for j in neigh) + '</tr>' for lab, f in [
                  ("Overall", lambda j: f"<b>{moverall(j)}</b>/100"), ("Season", lambda j: MONTHS[j][1]), ("Price level", lambda j: MONTHS[j][2]), ("Crowds", lambda j: CROWDS[j]),
                  ("Rain", lambda j: f"{CLIM[j][2]:.0f} mm · {round(CLIM[j][3])} days"), ("High / sea", lambda j: f"{CLIM[j][0]:.0f}°C / {CLIM[j][4]:.0f}°C"), ("#1 resort that month", lambda j: f'<a href="/resorts/{mbest(j,1)[0][0]["slug"]}/">{E(mbest(j,1)[0][0]["name"])}</a>')])
              + '</tbody></table></div>')
    picks = "".join(f'<li class="mpk"><a class="mpkph" href="/resorts/{r["slug"]}/" tabindex="-1" aria-hidden="true">{img(r, 0, "mph") or f"<span class=mph>{art(r['slug'])}</span>"}</a><div><span class="mpkn">#{k+1}</span><small class="why">{E(w)}</small><a href="/resorts/{r["slug"]}/"><b>{E(r["name"])}</b></a><span class="muted">{r["score"]}/100 · <a href="/atolls/{aslug(r["atoll"])}/">{E(r["atoll"])}</a> · {TIER[r["tier"]]} · {"🛩️" if "Seaplane" in r["transfer"] else "✈️" if "flight" in r["transfer"] else "🚤"} {r["mins"]} min</span><p>{E(r["why"])}</p><a class="btn btn-primary sm" href="{aff(r, "month-" + MSLUG[i])}" rel="nofollow sponsored noopener" target="_blank">Check {m} prices</a></div></li>' for k, (r, w) in enumerate(best))
    trips = "".join((lambda v: f'<tr><th scope="row"><a href="/best/{sl}/">{e} {lbl}</a></th><td><span class="tv {v[1]}">{v[0]}</span></td><td>{E(mtrip_reason(lbl, i, rt))}</td></tr>')(tverd(f(i, rt))) for e, lbl, sl, f in TRIPM)
    alt = sorted([j for j in range(12) if j != i], key=lambda j: -moverall(j))
    better = sorted([j for j in range(12) if mrate(j)["Weather"] > rt["Weather"]], key=lambda j: (min((j - i) % 12, (i - j) % 12), -moverall(j)))[:2]
    budget_alt = max([j for j in range(12) if j != i], key=lambda j: (mrate(j)["Value"] + mrate(j)["Weather"], -abs(j - i)))
    pack = PACK[mseason(i)] + (["Respect Ramadan on local islands: no eating or drinking in public in daytime there (resort life is unaffected)"] if i in (1, 2) else []) + (["Book Christmas and New Year months ahead; many resorts set minimum stays"] if i in (10, 11) else [])
    sbar = f'<div class="gpbar" hidden><span><b>Best in {m}:</b> {E(top["name"])}</span><a class="btn btn-primary sm" href="{aff(top, "month-bar")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a><a class="btn btn-ghost sm" href="/compare/?r={",".join(r["slug"] for r, _ in best[:3])}">Compare top 3</a></div>'
    return head(f"Maldives in {m} ({YEAR+1}): Weather, Prices & Best Resorts | MaldivesScore", f"Is {m} a good time for the Maldives? {c[0]:.0f}°C, {c[2]:.0f} mm of rain, sea {c[4]:.0f}°C, {price.lower()} prices — plus the 8 best resorts for {m}, trip-by-trip verdicts and {YEAR+1} holidays.", murl(i), ldtag(ld) + hpre(hero), og=photo(hero, 0)) + f'''
<section class="dhero phero" style="--bg:url('{photo(hero, 0)}')"><div class="wrap"><p class="crumbs" style="opacity:.8;margin:0 0 10px;font-size:14px"><a href="/" style="color:#fff">Home</a> / <a href="/when-to-go/" style="color:#fff">When to go</a> / {m}</p><p class="kicker" style="color:#9ff0e5">Month {i+1} of 12 · {E(sea)}</p><h1 style="font-size:clamp(34px,5vw,56px);margin:0 0 10px">The Maldives in {m}</h1><p style="opacity:.9;max-width:680px;font-size:18px">{E(txt)}</p>
<div class="mstats">{"".join(f'<div><span>{e}</span><b>{v}</b><small>{l}</small></div>' for e, v, l in stats)}<div class="mov"><b>{ov}</b><small>/100 month score</small></div></div>
<p style="margin-top:18px"><a class="btn btn-primary" href="#where">Where to stay in {m}</a> <a class="btn btn-ghost" href="#verdicts">Is it right for my trip?</a></p></div><span class="phc">Photo: {E(hero["name"])} · Booking.com</span></section>
<section style="padding-top:28px" data-barzone><div class="wrap">{mstrip_nav(i)}
<div class="bgrid2" style="margin-top:22px"><div class="panel"><h2>{m} at a glance</h2><div class="mrate">{"".join(f'<div><span>{MRK[k]}</span>{dots(v)}</div>' for k, v in rt.items())}</div><p class="muted" style="margin:12px 0 0;font-size:14px">Editorial ratings from average rain days, price level, sea conditions, wildlife seasons and crowds — <a href="/methodology/#months">how we rate months</a>.</p></div>
<div class="panel"><h2>The short verdict</h2><p>{E(txt)} {E(NOTE.get(i, ""))}</p><p><b>Season:</b> {E(sea)} · <b>Prices:</b> {E(price)} · <b>Crowds:</b> {E(CROWDS[i])}</p>{f'<p class="muted" style="margin:0">Want better odds of sunshine? The nearest drier month is <a href="{murl(better[0])}">{MONTHS[better[0]][0]}</a> (about {round(CLIM[better[0]][3])} rain days vs {round(c[3])}).</p>' if better else f'<p class="muted" style="margin:0">This is one of the sunniest months of the year.</p>'}</div></div>
<div class="panel"><h2>Weather in {m}, in numbers</h2>{climate_svg(i)}<dl class="kv mkv"><dt>Daytime high</dt><dd>{c[0]:.1f}°C</dd><dt>Night-time low</dt><dd>{c[1]:.1f}°C</dd><dt>Rainfall</dt><dd>{c[2]:.0f} mm</dd><dt>Days with rain (≥1 mm)</dt><dd>{c[3]:.1f}</dd><dt>Sea temperature</dt><dd>{c[4]:.1f}°C</dd><dt>Wetsuit?</dt><dd>Not for warmth — a rash vest for sun</dd></dl>{CLIM_SRC}</div>
<div class="panel"><h2>🐠 Sea & marine life</h2><p>{E(MLIFE[i])}.</p>{('<p>📍 <b>Atolls with a wildlife or surf window in ' + m + ':</b></p><p class="mchips">' + " ".join(f'<a class="mchip" href="/atolls/{aslug(a)}/">{E(a)} · {E(", ".join(hh))}</a>' for a, hh in hl) + '</p>') if hl else ''}<p class="srcs">Marine-life seasons checked against <a href="https://blog.padi.com/best-maldives-atolls-scuba-diving/" rel="nofollow noopener" target="_blank">PADI</a> and <a href="https://www.divessi.com/en/blog/11-best-dive-sites-in-the-maldives-1186" rel="nofollow noopener" target="_blank">SSI</a>. Sightings are never guaranteed.</p></div>
{rainy_plan(i)}{month_water(i)}<h2 class="h2" id="where" style="margin-top:34px">The 8 best resorts for {m}</h2><p class="sub">Our MaldivesScore plus what {m} brings: mantas in Baa, surf season, whale sharks in South Ari, low-season value, kids' clubs in school holidays and short speedboat transfers in windy months. <a href="/compare/?r={",".join(r["slug"] for r, _ in best[:3])}">⚖️ Compare the top 3 →</a></p>
<p class="mdates">📅 Prices open for <b>{fmt_range(*month_dates(i))}</b> (7 nights, 2 adults) — change the dates on Booking.com.</p><ol class="mpicks">{picks}</ol>
<h2 class="h2" id="verdicts" style="margin-top:34px">Is {m} right for your trip?</h2><div class="tscroll"><table class="cmptable mtrip"><thead><tr><th scope="col">Trip</th><th scope="col">{m}</th><th scope="col">Why</th></tr></thead><tbody>{trips}</tbody></table></div>
<div class="bgrid2" style="margin-top:22px"><div class="panel"><h2>🗓️ Holidays & events in {m} {YEAR+1}</h2><ul class="mev">{"".join(f"<li><b>{E(d)}</b> {E(t)}</li>" for d, t in EVENTS[i])}</ul>{HOL_SRC}</div>
<div class="panel"><h2>🎒 Pack & plan for {m}</h2><ul>{"".join(f"<li>{E(p)}</li>" for p in pack)}</ul><p class="muted" style="margin:0">More in our <a href="/blog/best-time-to-visit-maldives/">best time to visit guide</a>{" and the <a href=/blog/maldives-on-a-budget/>budget guide</a>" if rt["Value"] >= 4 else " and the <a href=/blog/maldives-honeymoon-guide/>honeymoon guide</a>"}.</p></div></div>
<h2 class="h2" style="margin-top:34px">{m} vs the months either side</h2><p class="sub">Shifting your dates by a few weeks can change the weather, the price and the crowds.</p>{ntable}
<p class="muted" style="margin-top:10px">💡 Best balance of weather and price outside {m}: <a href="{murl(budget_alt)}"><b>{MONTHS[budget_alt][0]}</b></a> ({MONTHS[budget_alt][2].lower()} prices, about {round(CLIM[budget_alt][3])} rain days).</p>
<div class="panel faq" style="margin-top:30px"><h2>{m} FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(t)}</p></details>" for q, t in faq)}</div>
<div class="mpn"><a href="{murl(prv)}">← {MONTHS[prv][0]}</a><a href="/when-to-go/">All 12 months</a><a href="{murl(nxt)}">{MONTHS[nxt][0]} →</a></div>
</div></section>{sbar}''' + foot()

_MR = {}
def mrank(i):
    if i not in _MR: _MR[i] = {r["slug"]: k + 1 for k, (r, _) in enumerate(sorted(((r, mfit(r, i)) for r in RESORTS), key=lambda t: -t[1][0]))}
    return _MR[i]
def rmonths(r, n=3):
    return sorted(range(12), key=lambda i: (mrank(i)[r["slug"]], -moverall(i)))[:n]
def rmonths_html(r):
    ms = rmonths(r)
    return ", ".join(f'<a href="{murl(i)}">{MONTHS[i][0]}</a> (#{mrank(i)[r["slug"]]} of {len(RESORTS)}, {mfit(r, i)[1].lower()})' for i in ms)
def amonths_pick(a, n=3):
    return sorted(range(12), key=lambda i: -(moverall(i) + 5 * len([h for h in amonths(a)[i][1] if "Whale" not in h])))[:n]


exec(open("conv.py").read())
exec(open("trust.py").read())  # Batch 18: trust pages + wrappers
exec(open("batch27.py").read())  # Batch 27: crumbs + next best page everywhere, dark mode, FAQ schema guard, PWA, deep search
exec(open("batch28.py").read())
exec(open("batch29.py").read()); exec(open("batch31.py").read()); exec(open("batch32.py").read()); exec(open("batch33.py").read()); exec(open("batch34.py").read())  # Batch 29: house reef detail, official videos, accessibility, month table, perf  # Batch 28: resort finder map + combinable filters, trip planner, internal-link guard

IDXH = ""
def build():
    global IDXH
    sidx = json.dumps(search_index(), separators=(",", ":"))
    IDXH = hashlib.md5(sidx.encode()).hexdigest()[:10]
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree("assets", os.path.join(OUT, "assets"))
    shutil.copy("functions/_lib/retrieve.js", os.path.join(OUT, "assets", "retrieve.js"))
    _x = open(f"{OUT}/assets/expert.js").read().replace('"/assets/retrieve.js"', f'"/assets/retrieve.js?v={V}"'); open(f"{OUT}/assets/expert.js", "w").write(_x)  # immutable cache: version the import  # Maldives Expert: same retrieval in browser + server
    minify_assets()
    write("/", home())
    open(f"{OUT}/assets/search.json", "w").write(sidx)
    open(f"{OUT}/assets/search.{IDXH}.json", "w").write(sidx)  # Batch 17: content-hashed copy, safe under the 1-year immutable cache
    open(f"{OUT}/assets/photos.json", "w").write(json.dumps({r["slug"]: dict(n=r["name"], p=BK[r["slug"]]["photos"], a=aff(r, "card-lightbox"), s=r["score"], g=bkd(r)["score"] if bkd(r) else None, c=BK[r["slug"]].get("reviews")) for r in RESORTS if photo(r, 0)}, separators=(",", ":")))
    open(f"{OUT}/assets/atolls.json", "w").write(json.dumps(amap_data(), separators=(",", ":")))
    import hotelpages, sys
    import videos as _VID; _VID.register(sys.modules[__name__])  # 2-dec: per-resort Videos tab (must run before tabs are built)
    for r in RESORTS:
        tabs = '<nav class="rtabs" aria-label="' + E(r["name"]) + ' pages"><a href="/resorts/' + r["slug"] + '/" aria-current=page>Overview</a>' + "".join(f'<a href="/resorts/{r["slug"]}/{s_}/">{e_} {l_}</a>' for s_, l_, e_ in hotelpages.PAGES) + '</nav>'
        page = detail(r)
        page = page.replace('<div class="wrap"><div class="dgrid">', '<div class="wrap">' + tabs + '<div class="dgrid">', 1)
        import factpages as _FP; page = page.replace('<div class="panel" id="villas">', _FP.glance(r) + __import__("prices").table(r, aff) + __import__("reviewthemes").panel(r, bkd(r)) + __import__("reviewthemes").whatsnew(r) + '<div class="panel" id="villas">', 1)  # Batch 20; prices: Batch 21
        page = b29_resort(r, page)  # Batch 29: video, house-reef detail, accessibility
        write(f"/resorts/{r['slug']}/", page)
    SUBURLS = hotelpages.build_all(sys.modules[__name__])
    open("docs/subpage-words.tsv", "w").write("".join(f"{p}\t{w}\n" for p, w in sorted(hotelpages.STATS)))  # Batch 42: thin-page tracking
    for b in BESTS: write(f"/best/{b['slug']}/", best_page(b))
    write("/best/", best_index())
    write("/compare/", compare())
    write("/blog/", blog_index())
    for p in POSTS: write(f"/blog/{p['slug']}/", blog_post(p).replace('</main><footer>', guide_data(p) + '</main><footer>', 1))  # Batch 20
    pairs = vs_pairs()
    import factpages as _FP
    for k,(a,b) in pairs.items(): write(f"/vs/{k}/", vs_page(a,b).replace('<div class="panel vsq">', _FP.vs_rows(a, b) + _vsprice(a, b) + '<div class="panel vsq">', 1))  # Batch 20: official facts row
    write("/vs/", vs_index(pairs))
    write("/atolls/", atolls_index())
    for a in ATOLLS: write(f"/atolls/{aslug(a)}/", atoll_page(a).replace('<div class="panel" id="facts">', atoll_data(a) + atoll_prices(a) + '<div class="panel" id="facts">', 1))  # Batch 20
    write("/when-to-go/", when_page())
    for i in range(12): write(murl(i), month_page(i).replace('<div class="panel" id="months">', '<div class="panel" id="months">', 1).replace('</main><footer>', month_data(i) + '</main><footer>', 1))  # Batch 20
    write("/methodology/", methodology())
    write("/shortlist/", shortlist_page())
    write("/about/", about())
    write("/press/", press_page())  # Batch 25: ROADMAP 99
    write("/accessibility/", accessibility())
    write("/updates/", updates_page()); write("/corrections/", corrections_page()); write("/editorial-standards/", editorial_page())  # Batch 18
    write("404.html", notfound())
    write("/search/", search_page())
    write("/offline/", offline_page())  # Batch 27: ROADMAP 80
    write("/map/", finder_page()); open(f"{OUT}/assets/finder.json", "w").write(json.dumps(finder_data(), separators=(",", ":")))  # Batch 28: ROADMAP 70 + 67 + 59
    open(f"{OUT}/sw.js", "w").write(SW_JS.replace("__V__", V))
    import expert; XURLS = expert.build(sys.modules[__name__])  # 30-nov: Maldives Expert (free AI guide)
    import top10; XURLS += top10.build(sys.modules[__name__])  # 2-dec: Top 10 lists by facility
    XURLS += _VID.build(sys.modules[__name__])  # 2-dec: /videos/, /creators/, /for-resorts/, /partners/<slug>/
    import datapages; XURLS += datapages.build(sys.modules[__name__])  # Batch 20: open data assets
    import es as _ES; XURLS += _ES.build(sys.modules[__name__])  # Batch 30: Spanish edition /es/ + hreflang (ROADMAP 91, 83)
    import lang as _LG, lang_de, lang_it  # Batch 31: German /de/ + Italian /it/ editions (ROADMAP 92, 93) and the full hreflang cluster (83)
    for _pk in (lang_de, lang_it): XURLS += _LG.Ed(_pk).build(sys.modules[__name__])
    _LG.finish_hreflang(sys.modules[__name__], _ES.PAIRS)
    open(f"{OUT}/assets/search-deep.json", "w").write(json.dumps(deep_index(), separators=(",", ":")))  # Batch 27: ROADMAP 77
    print(f"deep search: {len(json.load(open(f'{OUT}/assets/search-deep.json')))} entries; FAQ schema questions dropped (not visible): {sum(n for _, n in FAQ_STRIPPED)} on {len(FAQ_STRIPPED)} pages")
    urls = ["/", "/best/", "/compare/", "/blog/", "/methodology/", "/about/", "/press/", "/accessibility/", "/updates/", "/corrections/", "/editorial-standards/", "/atolls/", "/vs/", "/when-to-go/", "/map/"] + [murl(i) for i in range(12)] + [f"/atolls/{aslug(a)}/" for a in ATOLLS] + [f"/vs/{k}/" for k in pairs] + [f"/resorts/{r['slug']}/" for r in RESORTS] + [f"/best/{b['slug']}/" for b in BESTS] + [f"/blog/{p['slug']}/" for p in POSTS] + XURLS + SUBURLS
    def imgs_for(u):
        ma = re.match(r"^/atolls/([^/]+)/$", u); mb = re.match(r"^/best/([^/]+)/$", u)
        grp = [r for r in RESORTS if aslug(r["atoll"]) == ma.group(1)] if ma else (best_list(BESTS_BY[mb.group(1)])[:5] if mb and mb.group(1) in BESTS_BY else [])
        if grp: return "".join(f"<image:image><image:loc>{E(photo(r, 0))}</image:loc><image:title>{E(r['name'])}, {E(r['atoll'])} Atoll, Maldives</image:title></image:image>" for r in grp if photo(r, 0))
        mm = re.match(r"^/when-to-go/([a-z]+)/$", u)
        if mm and mm.group(1) in MSLUG: return "".join(f"<image:image><image:loc>{E(photo(r, 0))}</image:loc><image:title>{E(r['name'])} — best Maldives resorts in {MONTHS[MSLUG.index(mm.group(1))][0]}</image:title></image:image>" for r, _ in mbest(MSLUG.index(mm.group(1)), 5) if photo(r, 0))
        mv = re.match(r"^/vs/([^/]+)/$", u)
        if mv and mv.group(1) in vs_pairs(): return "".join(f"<image:image><image:loc>{E(photo(r, 0))}</image:loc><image:title>{E(r['name'])}, {E(r['atoll'])} Atoll, Maldives</image:title></image:image>" for r in vs_pairs()[mv.group(1)] if photo(r, 0))
        m = re.match(r"^/resorts/([^/]+)/$", u)
        ph = (BK.get(m.group(1)) or {}).get("photos") or [] if m else []
        return "".join(f"<image:image><image:loc>{E(p)}</image:loc><image:title>{E(BY[m.group(1)]['name'])}, Maldives</image:title></image:image>" for p in ph)
    # 30-nov: sitemap index split by page type, with a real lastmod per page (content hash kept in lastmod.json)
    LM = json.load(open("lastmod.json")) if os.path.exists("lastmod.json") else {}
    changed = []
    for u in urls:
        fp = f"{OUT}{u}index.html" if u.endswith("/") else f"{OUT}{u}"
        try: t = open(fp).read()
        except FileNotFoundError: continue
        t = re.sub(r"\?v=[0-9a-f]{8}|data-idx=\"[0-9a-f]+\"|20\d\d-\d\d-\d\d|(January|February|March|April|May|June|July|August|September|October|November|December) \d{4}", "", t)
        hsh = hashlib.md5(t.encode()).hexdigest()[:12]
        if LM.get(u, {}).get("h") != hsh: LM[u] = {"h": hsh, "d": TODAY}; changed.append(u)
    json.dump(LM, open("lastmod.json", "w"), indent=0, sort_keys=True)
    def grp(u):
        for _l in ("es", "de", "it"):
            if u.startswith(f"/{_l}/"): return _l
        if u.startswith("/resorts/"): return "resorts" if u.count("/") == 3 else "resort-pages"
        for p, g in (("/blog/", "guides"), ("/best/", "rankings"), ("/atolls/", "atolls"), ("/when-to-go/", "months"), ("/vs/", "comparisons"), ("/data/", "data")):
            if u.startswith(p): return g
        return "pages"
    groups = {}
    for u in urls: groups.setdefault(grp(u), []).append(u)
    for g, us in groups.items():
        open(f"{OUT}/sitemap-{g}.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{LM.get(u, {}).get('d', TODAY)}</lastmod>{imgs_for(u)}</url>" for u in us) + "</urlset>")
    open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<sitemap><loc>{SITE}/sitemap-{g}.xml</loc><lastmod>{max(LM.get(u, {}).get('d', TODAY) for u in us)}</lastmod></sitemap>" for g, us in groups.items()) + "</sitemapindex>")
    prev = [l.strip() for l in open("indexnow-changed.txt")] if os.path.exists("indexnow-changed.txt") else []
    open("indexnow-changed.txt", "w").write("\n".join(dict.fromkeys([x for x in prev if x] + [SITE + u for u in changed])))  # cleared by indexnow.py after a successful ping
    print(f"sitemaps: {len(groups)} files, {len(urls)} urls, {len(changed)} changed since last build")
    items = "".join(f"<item><title>{E(p['title'])}</title><link>{SITE}/blog/{p['slug']}/</link><guid>{SITE}/blog/{p['slug']}/</guid><description>{E(p['desc'])}</description><pubDate>{datetime.datetime.strptime(p.get('date','2026-11-29'),'%Y-%m-%d').strftime('%a, %d %b %Y 08:00:00 +0000')}</pubDate></item>" for p in POSTS)
    open(f"{OUT}/blog/feed.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>MaldivesScore guides</title><link>{SITE}/blog/</link><description>Practical, honest Maldives planning guides.</description><language>en</language>{items}</channel></rss>')
    open(f"{OUT}/updates/feed.xml", "w").write(updates_feed())  # Batch 18
    open(f"{OUT}/manifest.webmanifest", "w").write(json.dumps({"name":"MaldivesScore","short_name":"MaldivesScore","start_url":"/","display":"standalone","background_color":"#f7f2ea","theme_color":"#062a3d","id":"/","scope":"/","description":"Independent Maldives resort rankings, guides and the free Maldives Expert — works offline for pages you have opened.","categories":["travel"],"icons":[{"src":"/assets/icon-180.png","sizes":"180x180","type":"image/png"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png"}]}))
    bots = ["Googlebot", "Googlebot-Image", "Bingbot", "DuckDuckBot", "YandexBot", "Applebot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "CCBot"]
    open(f"{OUT}/robots.txt", "w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\nDisallow: /search/?\n\nSitemap: {SITE}/sitemap.xml\n")
    open(f"{OUT}/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY)
    open(f"{OUT}/{GSC_FILE}", "w").write(f"google-site-verification: {GSC_FILE}")
    open(f"{OUT}/indexnow-urls.txt", "w").write("\n".join(SITE + u for u in urls))
    top = sorted(RESORTS, key=lambda r: r["rank"])
    open(f"{OUT}/llms.txt", "w").write(f"# MaldivesScore\n\n> Independent, data-driven ranking of {len(RESORTS)} Maldives resorts. Every resort is scored out of 100 on villas, house reef, dining, gym & wellness, service, value and families, with 13 detail pages per resort (villas, restaurants, spa & gym, kids, reef & diving, getting there, best time, photos, facilities & policies, reviews, location, alternatives, FAQ).\n\n## Key pages\n- [All resorts ranked]({SITE}/#resorts)\n- [Best resorts by trip type]({SITE}/best/)\n- [Atolls]({SITE}/atolls/)\n- [When to go, month by month]({SITE}/when-to-go/)\n- [Guides]({SITE}/blog/)\n- [How we score]({SITE}/methodology/)\n\n## Resorts\n" + "".join(f"- [{r['name']}]({SITE}/resorts/{r['slug']}/): {r['score']}/100, #{r['rank']}, {r['atoll']} Atoll — {r['why']}\n" for r in top))
    open(f"{OUT}/_headers", "w").write("/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/photos.json\n  ! Cache-Control\n  Cache-Control: public, max-age=86400\n/assets/search-deep.json\n  ! Cache-Control\n  Cache-Control: public, max-age=3600\n/manifest.webmanifest\n  Cache-Control: public, max-age=86400\n/sw.js\n  Cache-Control: no-cache\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(self), geolocation=(), interest-cohort=()\n")
    print("pages:", len(urls) + 1)
    check_links()
    check_a11y()
    check_seo(urls)

def check_seo(urls):
    "30-nov guard: unique titles & descriptions, canonical = own URL, no indexable orphans, title/description length"
    T, D, inbound, bad = {}, {}, {}, []
    for root, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(".html") or f.startswith("google"): continue
            p = os.path.join(root, f); h = open(p).read()
            path = "/" + os.path.relpath(p, OUT).replace("index.html", "").replace("\\", "/")
            if "noindex" in (re.search(r'<meta name="robots" content="([^"]+)"', h) or [None, ""])[1]: noidx = True
            else: noidx = False
            for href in set(re.findall(r'href="(/[^"#?]*)', h)):
                if href != path: inbound[href] = inbound.get(href, 0) + 1
            if noidx: continue
            t = (re.search(r"<title>(.*?)</title>", h, re.S) or [None, ""])[1]; d = (re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ""])[1]
            c = (re.search(r'<link rel="canonical" href="([^"]+)"', h) or [None, ""])[1]
            T.setdefault(t, []).append(path); D.setdefault(d, []).append(path)
            if c != SITE + path and path != "/404.html": bad.append(f"canonical {path} -> {c}")
            if len(re.findall(r'<meta name="robots"', h)) > 1: bad.append(f"two robots tags {path}")
    bad += [f"duplicate title ({len(v)}): {k[:60]} {v[:3]}" for k, v in T.items() if len(v) > 1]
    bad += [f"duplicate description ({len(v)}): {v[:3]}" for k, v in D.items() if len(v) > 1]
    bad += [f"orphan (no internal links in): {u}" for u in urls if u != "/" and not inbound.get(u)]
    for x in bad[:25]: print("SEO", x)
    if bad: raise SystemExit(f"{len(bad)} SEO problems")
    print("seo: OK (unique titles/descriptions, canonicals, no orphans)")

def minify_assets():
    "Batch 14: ship minified CSS/JS (source files stay readable)"
    c = open("assets/style.css").read()
    c = re.sub(r"/\*.*?\*/", "", c, flags=re.S)
    c = re.sub(r"\s+", " ", c)
    c = re.sub(r"\s*([{};,>])\s*", r"\1", c).replace(";}", "}")
    open(f"{OUT}/assets/style.css", "w").write(c.strip())
    j = open("assets/app.js").read()
    j = "\n".join(l.strip() for l in j.split("\n") if l.strip() and not l.strip().startswith("//"))
    open(f"{OUT}/assets/app.js", "w").write(j)
    print(f"assets: css {len(open('assets/style.css').read())//1024} → {len(c)//1024} KB, js {len(open('assets/app.js').read())//1024} → {len(j)//1024} KB")

def check_a11y():
    "Batch 14 guard: fail the build on regressions that axe flagged before"
    bad = []
    for root, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(".html") or f.startswith("google"): continue
            fp = os.path.join(root, f); t = open(fp).read()
            t2 = re.sub(r"<script\b.*?</script>", "", t, flags=re.S)
            if re.search(r"<img(?![^>]*\balt=)[^>]*>", t2): bad.append((fp, "img without alt"))
            if re.search(r"<th\b[^>]*></th>", t2): bad.append((fp, "empty table header"))
            for m in SVG_RX.finditer(t2):
                hd = m.group(0)[:m.group(0).index(">")]
                if 'role="img"' in hd and re.search(r"<a\b", m.group(0)): bad.append((fp, "role=img svg with links"))
            ids = re.findall(r'\sid="([^"]+)"', t2)
            d = {x for x in ids if ids.count(x) > 1}
            if d: bad.append((fp, "duplicate id " + ", ".join(sorted(d)[:3])))
            if not re.search(r'<html lang="(en|es|de|it)"', t2): bad.append((fp, "missing lang"))
            if t2.count("<h1") != 1: bad.append((fp, f"{t2.count('<h1')} h1 elements"))
    if bad:
        for fp, why in bad[:25]: print("A11Y", why, "in", fp)
        raise SystemExit(f"{len(bad)} accessibility problems")
    print("a11y: OK")

def check_links():
    "fail the build if any internal link points to a page that does not exist"
    bad = {}
    for root, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(".html"): continue
            for u in re.findall(r'href="(/[^"#?]*)', open(os.path.join(root, f)).read()):
                if "{" in u or "$" in u: continue
                p = OUT + u
                if not (os.path.isfile(p) or os.path.isfile(os.path.join(p, "index.html"))): bad.setdefault(u, os.path.join(root, f))
    if bad:
        for u, w in list(bad.items())[:20]: print("BROKEN LINK", u, "in", w)
        raise SystemExit(f"{len(bad)} broken internal links")
    print("links: OK")

if __name__ == "__main__":
    build()
