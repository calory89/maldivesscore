import os, json, hashlib, html, shutil, datetime
from data import RESORTS, LABELS, WEIGHTS
from posts import POSTS

OUT = "dist"
SITE = "https://maldivesscore.com"
YEAR = 2026
E = html.escape
BOOK = "https://www.booking.com/searchresults.html?ss={}"  # TODO: add affiliate id
BY = {r["slug"]: r for r in RESORTS}
TIER = {3: "$$$", 4: "$$$$", 5: "$$$$$"}
TIER_TXT = {3: "Mid-range", 4: "Luxury", 5: "Ultra-luxury"}

def h(s): return int(hashlib.md5(s.encode()).hexdigest(), 16)

def art(seed, overwater=True, tall=170):
    n = h(seed)
    hues = [(195, 175), (205, 180), (190, 160), (210, 185), (185, 170)]
    a, b = hues[n % len(hues)]
    sun = 15 + n % 70
    isl = 30 + (n >> 3) % 40
    palms = ""
    for k in range(2 + n % 3):
        x = isl + k * 7 - 5
        palms += f'<path d="M{x} 118 q2 -18 -1 -30" stroke="#1d4d3a" stroke-width="1.6" fill="none"/><path d="M{x-1} 88 q-9 -2 -13 5 M{x-1} 88 q8 -5 13 1 M{x-1} 88 q-4 -8 -11 -7 M{x-1} 88 q5 -8 12 -5" stroke="#2f7d55" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    villas = ""
    if overwater:
        start = isl + 18
        for k in range(4 + n % 4):
            x = start + k * 9
            villas += f'<g><rect x="{x}" y="108" width="6.5" height="5" fill="#f3e3c3"/><path d="M{x-1.2} 108 l4.4 -4 l4.4 4z" fill="#8a5a3c"/><line x1="{x+1}" y1="113" x2="{x+1}" y2="121" stroke="#6b4a33" stroke-width=".7"/><line x1="{x+5.5}" y1="113" x2="{x+5.5}" y2="121" stroke="#6b4a33" stroke-width=".7"/></g>'
        villas += f'<line x1="{isl+10}" y1="118" x2="{start+ (4+n%4)*9}" y2="118" stroke="#8a6a4d" stroke-width="1"/>'
    return f'''<svg viewBox="0 0 200 132" preserveAspectRatio="xMidYMax slice" style="width:100%;height:100%;display:block" aria-hidden="true"><defs><linearGradient id="s{n%9999}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="hsl({a},70%,74%)"/><stop offset=".55" stop-color="hsl({a-10},80%,88%)"/><stop offset="1" stop-color="#fff5e4"/></linearGradient><linearGradient id="w{n%9999}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="hsl({b},75%,52%)"/><stop offset="1" stop-color="hsl({b+15},85%,28%)"/></linearGradient><radialGradient id="l{n%9999}"><stop offset="0" stop-color="#7ff0e0"/><stop offset="1" stop-color="#7ff0e0" stop-opacity="0"/></radialGradient></defs><rect width="200" height="120" fill="url(#s{n%9999})"/><circle cx="{sun*2}" cy="38" r="11" fill="#fff6d6" opacity=".9"/><rect y="112" width="200" height="120" fill="url(#w{n%9999})"/><ellipse cx="{isl}" cy="122" rx="42" ry="14" fill="url(#l{n%9999})"/><ellipse cx="{isl}" cy="118" rx="22" ry="4.5" fill="#f6e7c4"/>{palms}{villas}<path d="M0 126 q25 -3 50 0 t50 0 t50 0 t50 0" stroke="#ffffff" stroke-opacity=".35" fill="none"/></svg>'''

def ring(score, size=62, stroke=6, color="#17c3b2", track="rgba(255,255,255,.35)"):
    r = (size - stroke) / 2; c = 2 * 3.14159 * r; off = c * (1 - score / 100)
    return f'<svg viewBox="0 0 {size} {size}"><circle cx="{size/2}" cy="{size/2}" r="{r}" stroke="{track}" stroke-width="{stroke}" fill="rgba(6,42,61,.55)"/><circle cx="{size/2}" cy="{size/2}" r="{r}" stroke="{color}" stroke-width="{stroke}" fill="none" stroke-linecap="round" stroke-dasharray="{c:.1f}" stroke-dashoffset="{off:.1f}" transform="rotate(-90 {size/2} {size/2})"/></svg>'

def bars(r, big=False):
    out = ""
    for k in WEIGHTS:
        v = r["s"][k]
        out += f'<div class="bar"><span>{LABELS[k]}<b style="color:var(--ink)">{v}/10</b></span><i><b style="width:{v*10}%"></b></i></div>'
    return f'<div class="bars{" big" if big else ""}">{out}</div>'

def head(title, desc, path, extra=""):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#062a3d"><link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='46' fill='%23062a3d'/><circle cx='50' cy='50' r='34' fill='none' stroke='%2317c3b2' stroke-width='10' stroke-dasharray='170 214' transform='rotate(-90 50 50)'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;1,9..144,500&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">{extra}</head><body>
<header class="nav"><div class="wrap"><a class="logo" href="/"><span class="dot"><i>92</i></span><span>Maldives<b>Score</b></span></a>
<nav><a href="/#resorts">Rankings</a><a href="/best/">Best for…</a><a href="/compare/">Compare</a><a href="/blog/">Guides</a><a href="/methodology/">How we score</a></nav>
<a class="btn btn-primary" href="/#quiz" data-quiz>Find my resort</a><button class="burger" aria-label="Menu">☰</button></div></header>'''

def foot():
    return f'''<footer><div class="wrap"><div class="cols"><div><a class="logo" href="/" style="color:#fff;opacity:1"><span class="dot"><i style="background:var(--navy);color:#fff">92</i></span><span>Maldives<b>Score</b></span></a><p style="max-width:340px;opacity:.75">The independent, data-driven ranking of Maldives resorts. One score. No fluff. Pick the right island in minutes.</p>
<form class="news"><input type="email" required placeholder="Get the monthly Maldives deals list" aria-label="Email"><button class="btn btn-lagoon">Join</button></form></div>
<div><h4>Rankings</h4><a href="/#resorts">All resorts</a><a href="/best/honeymoon/">Honeymoon</a><a href="/best/families/">Families</a><a href="/best/snorkelling/">Snorkelling</a><a href="/best/gym-wellness/">Gym & wellness</a></div>
<div><h4>Plan</h4><a href="/blog/best-time-to-visit-maldives/">Best time to go</a><a href="/blog/seaplane-vs-speedboat/">Seaplane vs speedboat</a><a href="/blog/maldives-on-a-budget/">Maldives on a budget</a><a href="/compare/">Compare resorts</a></div>
<div><h4>MaldivesScore</h4><a href="/methodology/">How we score</a><a href="/about/">About</a><a href="/blog/">Guides</a></div></div>
<div class="legal">© {YEAR} MaldivesScore. Scores are independent editorial ratings. We may earn a commission when you book through our links — it never affects a score.</div></div></footer>
<div class="tray" id="tray"><span class="names"></span><a class="btn btn-lagoon" id="cmpGo" href="/compare/">Compare →</a><button class="btn btn-ghost" id="cmpClear" style="padding:9px 12px">✕</button></div>
<div class="modal" id="quiz"><div class="dialog"><button class="x" aria-label="Close">×</button><div class="qbody"></div></div></div>
<script src="/assets/app.js" defer></script></body></html>'''

def card(r):
    search = " ".join([r["name"], r["atoll"], r["highlight"], " ".join(r["tags"]), r["best"]]).lower()
    d = " ".join(f'data-{k}="{v}"' for k, v in r["s"].items())
    return f'''<article class="card" data-score="{r['score']}" data-mins="{r['mins']}" data-tier="{r['tier']}" data-transfer="{E(r['transfer'])}" data-tags="{' '.join(r['tags'])}" data-adults="{1 if r['adults'] else 0}" {d} data-search="{E(search)}">
<a class="art" href="/resorts/{r['slug']}/" aria-label="{E(r['name'])}">{art(r['slug'], 'overwater' in r['tags'] or r['s']['villas']>=9)}<span class="rank">#{r['rank']}</span><span class="hl">★ {E(r['highlight'])}</span><span class="ring">{ring(r['score'])}<span class="val">{r['score']}</span></span></a>
<label class="cmp"><input type="checkbox" value="{r['slug']}"> Compare</label>
<div class="body"><h3><a href="/resorts/{r['slug']}/">{E(r['name'])}</a></h3>
<div class="meta"><span>📍 {r['atoll']} Atoll</span><span>{'🛩️' if 'Seaplane' in r['transfer'] else '✈️' if 'flight' in r['transfer'] else '🚤'} {r['transfer']} · ~{r['mins']} min</span><span>{TIER[r['tier']]}</span>{'<span>🔞 Adults-only</span>' if r['adults'] else ''}</div>
<p class="why">{E(r['why'])}</p>{bars(r)}
<div class="facts"><div><em>🏋️</em><span>{E(r['gym'])}</span></div><div><em>🍽️</em><span>{E(r['dining'])}</span></div><div><em>👍</em><span><b>Best for:</b> {E(r['best'])}</span></div></div>
<div class="actions"><a class="btn btn-ghost" href="/resorts/{r['slug']}/">Full review</a><a class="btn btn-primary" href="{BOOK.format(r['name'].replace(' ','+'))}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div></article>'''

def write(path, content):
    p = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content)

CHIPS = [("overwater","🏝️ Overwater villas"),("adults","💑 Couples"),("family","👨‍👩‍👧 Families"),("reef","🐠 Top house reef"),("dining","🍽️ Best food"),("fitness","🏋️ Gym & wellness"),("allinc","🍹 All-inclusive"),("noseaplane","🚤 No seaplane"),("surf","🏄 Surf"),("value","💸 Best value"),("lux","💎 Ultra-luxury")]

def home():
    top = RESORTS[:3]
    medals=["🥇","🥈","🥉"]
    pod = "".join(f'''<a class="pod" href="/resorts/{r['slug']}/"><div class="pa">{art(r['slug'])}<span class="ring">{ring(r['score'])}<span class="val">{r['score']}</span></span></div><div class="pb"><span class="medal">{medals[i]} #{r['rank']} in the Maldives</span><h3>{E(r['name'])}</h3><p>★ {E(r['highlight'])} · {r['atoll']} Atoll</p></div></a>''' for i,r in enumerate(top))
    allc = "".join(card(r) for r in RESORTS)
    chips = "".join(f'<span class="chip" data-f="{k}">{t}</span>' for k, t in CHIPS)
    how = "".join(f'<div><b>{int(w*100)}%</b><br>{LABELS[k]}</div>' for k, w in WEIGHTS.items())
    posts = "".join(post_card(p) for p in POSTS[:3])
    ld = {"@context":"https://schema.org","@type":"ItemList","name":f"Best Maldives resorts {YEAR}","itemListElement":[{"@type":"ListItem","position":r["rank"],"url":f"{SITE}/resorts/{r['slug']}/","name":r["name"]} for r in RESORTS]}
    return head(f"Best Maldives Resorts {YEAR} — Ranked & Scored | MaldivesScore", f"Every top Maldives resort scored out of 100 on villas, house reef, dining, gym, service, value and families. Find your perfect island in 60 seconds.", "/", f'<script type="application/ld+json">{json.dumps(ld)}</script>') + f'''
<section class="hero"><div class="wrap hgrid"><div><span class="pill">🏆 Updated {datetime.date.today().strftime('%B %Y')} · {len(RESORTS)} resorts scored</span>
<h1>The Maldives, <em>scored.</em><br>Find your island in 60 seconds.</h1>
<p class="lead">Independent scores out of 100 for the best resorts in the Maldives — villas, house reef, food, gym, service, value and families. No sponsored rankings. Ever.</p>
<form class="searchbar" id="heroSearch"><input class="q" placeholder="Search a resort, atoll or vibe — e.g. ‘Baa’, ‘surf’, ‘undersea’" aria-label="Search"><button class="btn btn-primary">Search</button></form>
<div class="ctas"><a class="btn btn-lagoon" href="#quiz" data-quiz>✨ Take the 4-question quiz</a><a class="btn btn-ghost" href="#resorts">See the full ranking</a></div>
<div class="stats"><div><b>{len(RESORTS)}</b>resorts scored</div><div><b>7</b>criteria per resort</div><div><b>0</b>paid placements</div></div></div>
<div class="hcard" aria-hidden="true"><div class="hart">{art('hero-maldives', True)}</div><div class="hrow"><div><small>This week's #1</small><b class="serif">{E(RESORTS[0]['name'])}</b><span>★ {E(RESORTS[0]['highlight'])}</span></div><span class="ring" style="position:relative;top:0;right:0">{ring(RESORTS[0]['score'],62,6,'#17c3b2','#e9efef').replace('rgba(6,42,61,.55)','#fff')}<span class="val" style="color:var(--navy)">{RESORTS[0]['score']}</span></span></div>{bars(RESORTS[0])}</div></div>
<svg class="wave" viewBox="0 0 1440 90" preserveAspectRatio="none"><path d="M0 40 C 240 90 480 0 720 40 S 1200 80 1440 30 V90 H0z" fill="#f7f2ea"/></svg></section>
<div class="wrap"><div class="podium">{pod}</div></div>
<section id="resorts"><div class="wrap"><p class="kicker">The ranking</p><h2 class="h2">All {len(RESORTS)} resorts, scored</h2><p class="sub">Filter by what matters to you. Tick “Compare” on up to three to see them side by side.</p>
<div class="filters">{chips}</div>
<div class="toolbar"><span class="count" id="count">{len(RESORTS)} resorts</span><input class="q" placeholder="Search…" style="border:1px solid var(--line);border-radius:12px;padding:9px 12px;font-size:14px" aria-label="Search"><label>Sort <select id="sort"><option value="score">Overall score</option><option value="villas">Villas</option><option value="reef">House reef</option><option value="dining">Dining</option><option value="fitness">Gym & wellness</option><option value="family">Families</option><option value="value">Value</option><option value="mins">Shortest transfer</option><option value="price">Price (low → high)</option></select></label></div>
<div class="grid" id="grid">{allc}</div><div class="empty" id="empty" style="display:none">No resort matches all those filters. Try removing one. 🌴</div></div></section>
<section style="background:#fff"><div class="wrap fade"><p class="kicker">How we score</p><h2 class="h2">One number you can trust</h2><p class="sub">Every resort gets seven sub-scores from 0–10. The overall MaldivesScore is a weighted average. Same method for every island — read the <a href="/methodology/">full methodology</a>.</p><div class="how">{how}</div></div></section>
<section><div class="wrap fade"><p class="kicker">Best for…</p><h2 class="h2">Shortcuts to your perfect trip</h2><div class="posts">{"".join(f'<a class="post" href="/best/{b["slug"]}/"><div class="ph">{art(b["slug"])}</div><div class="t"><h3>{b["emoji"]} {b["title"]}</h3><p>{b["desc"]}</p></div></a>' for b in BESTS)}</div></div></section>
<section style="background:#fff"><div class="wrap fade"><p class="kicker">Guides</p><h2 class="h2">Plan it like an insider</h2><div class="posts">{posts}</div><p style="margin-top:24px"><a class="btn btn-ghost" href="/blog/">All guides →</a></p></div></section>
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
]

def best_page(b):
    lst = sorted(RESORTS, key=lambda r: -b["key"](r))[:8]
    cards = "".join(card(r) for r in lst)
    return head(f"Best Maldives Resorts for {b['title']} ({YEAR}) | MaldivesScore", f"The {len(lst)} best Maldives resorts for {b['title'].lower()}, ranked with our independent scores. {b['desc']}", f"/best/{b['slug']}/") + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/best/">Best for</a> / {b['title']}</div><h1 style="font-size:clamp(34px,5vw,56px);margin:0">{b['emoji']} Best Maldives resorts for {b['title'].lower()}</h1><p class="lead" style="opacity:.85;max-width:640px">{b['desc']} Ranked by the criteria that matter most for this kind of trip.</p></div></section>
<section style="padding-top:40px"><div class="wrap"><div class="grid">{cards}</div></div></section>''' + foot()

def best_index():
    items = "".join(f'<a class="post" href="/best/{b["slug"]}/"><div class="ph">{art(b["slug"])}</div><div class="t"><h3>{b["emoji"]} {b["title"]}</h3><p>{b["desc"]}</p></div></a>' for b in BESTS)
    return head(f"Best Maldives Resorts by Trip Type ({YEAR}) | MaldivesScore", "Honeymoon, families, snorkelling, gym, food, value, all-inclusive and more.", "/best/") + f'<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">Best Maldives resorts for…</h1></div></section><section style="padding-top:40px"><div class="wrap"><div class="posts">{items}</div></div></section>' + foot()

def detail(r):
    sim = sorted([x for x in RESORTS if x is not r], key=lambda x: -(len(set(x["tags"]) & set(r["tags"]))*10 + x["score"]/10))[:3]
    strong = sorted(WEIGHTS, key=lambda k: -r["s"][k])[:3]
    weak = min(WEIGHTS, key=lambda k: r["s"][k])
    faqs = [
      (f"Is {r['name']} worth it?", f"{r['name']} scores {r['score']}/100 on MaldivesScore, ranking #{r['rank']} of {len(RESORTS)}. It is strongest on {', '.join(LABELS[k].lower() for k in strong)}. {r['why']}"),
      (f"How do you get to {r['name']}?", f"From Velana International Airport (Malé) the transfer is by {r['transfer'].lower()}, roughly {r['mins']} minutes. Seaplanes only fly in daylight, so check your flight arrival time."),
      (f"Does {r['name']} have a good gym?", f"{r['gym']} Our gym & wellness score: {r['s']['fitness']}/10."),
      (f"Is {r['name']} good for families?", f"Family score: {r['s']['family']}/10. Best for: {r['best']}. Not ideal for: {r['notfor']}."),
    ]
    ld = [{"@context":"https://schema.org","@type":"Hotel","name":r["name"],"address":{"@type":"PostalAddress","addressRegion":f"{r['atoll']} Atoll","addressCountry":"MV"},"priceRange":TIER[r["tier"]]},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]
    return head(f"{r['name']} Review {YEAR}: Score {r['score']}/100 | MaldivesScore", f"{r['name']} ({r['atoll']} Atoll) scored {r['score']}/100. Villas, house reef, dining, gym, service, value and family scores — plus who it's best for.", f"/resorts/{r['slug']}/", f'<script type="application/ld+json">{json.dumps(ld)}</script>') + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/#resorts">Resorts</a> / {E(r['name'])}</div>
<span class="pill">#{r['rank']} of {len(RESORTS)} · {r['atoll']} Atoll · {TIER_TXT[r['tier']]}</span><h1 style="font-size:clamp(34px,5vw,60px);margin:14px 0 10px">{E(r['name'])}</h1><p style="font-size:19px;opacity:.88;max-width:700px;margin:0">{E(r['why'])}</p></div></section>
<div class="wrap"><div class="dgrid"><div>
<div class="panel" style="padding:0;overflow:hidden"><div style="height:280px">{art(r['slug'], True, 280)}</div></div>
<div class="panel"><h2>Why it scores {r['score']}</h2><p>{E(r['why'])}</p><p><b>Where it shines:</b> {', '.join(LABELS[k] for k in strong)}. <b>Weakest area:</b> {LABELS[weak]} ({r['s'][weak]}/10).</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px"><div style="background:#ecfaf7;border-radius:14px;padding:16px"><b>👍 Perfect for</b><br>{E(r['best'])}</div><div style="background:#fff1ef;border-radius:14px;padding:16px"><b>👎 Skip if</b><br>{E(r['notfor'])}</div></div></div>
<div class="panel"><h2>🏋️ Gym & wellness</h2><p>{E(r['gym'])}</p><h2 style="margin-top:22px">🍽️ Restaurants & dining</h2><p>{E(r['dining'])}</p><h2 style="margin-top:22px">🛩️ Getting there</h2><p>{r['transfer']} from Velana International Airport, about {r['mins']} minutes. {"Seaplanes fly in daylight only — if you land after dark, plan a night in Malé or Hulhumalé." if "Seaplane" in r['transfer'] else "No seaplane needed, so late arrivals are usually fine — confirm with the resort." if "Speedboat" in r['transfer'] else "Includes a domestic flight — allow buffer time on arrival day."}</p></div>
<div class="panel faq"><h2>FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in faqs)}</div>
</div><aside><div class="sticky"><div class="panel"><div class="bigscore"><span class="ring">{ring(r['score'],110,10,'#17c3b2','#e9efef').replace('rgba(6,42,61,.55)','#fff')}<span class="val">{r['score']}</span></span><div><b style="font-size:18px">MaldivesScore</b><br><span style="color:var(--muted)">Rank #{r['rank']} of {len(RESORTS)}</span></div></div><div style="margin-top:18px">{bars(r, True)}</div>
<dl class="kv" style="margin-top:18px"><dt>Atoll</dt><dd>{r['atoll']}</dd><dt>Transfer</dt><dd>{r['transfer']} · ~{r['mins']} min</dd><dt>Price</dt><dd>{TIER[r['tier']]} · {TIER_TXT[r['tier']]}</dd><dt>Adults-only</dt><dd>{'Yes' if r['adults'] else 'No'}</dd></dl>
<a class="btn btn-primary" style="width:100%;justify-content:center;margin-top:20px" href="{BOOK.format(r['name'].replace(' ','+'))}" rel="nofollow sponsored noopener" target="_blank">Check prices & availability</a>
<a class="btn btn-ghost" style="width:100%;justify-content:center;margin-top:10px" href="/compare/?r={r['slug']},{sim[0]['slug']},{sim[1]['slug']}">Compare with similar</a></div></div></aside></div>
<section style="padding-top:20px"><h2 class="h2">Similar resorts</h2><div class="grid">{"".join(card(x) for x in sim)}</div></section></div>''' + foot()

def compare():
    data = {r["slug"]: dict(n=r["name"], s=r["score"], r=r["rank"], a=r["atoll"], t=r["transfer"], m=r["mins"], p=TIER[r["tier"]], sub=r["s"], g=r["gym"], d=r["dining"], b=r["best"], no=r["notfor"], h=r["highlight"]) for r in RESORTS}
    opts = "".join(f'<option value="{r["slug"]}">{E(r["name"])}</option>' for r in sorted(RESORTS, key=lambda x: x["name"]))
    js = f'''<script>const D={json.dumps(data)},L={json.dumps(LABELS)};
const sels=[...document.querySelectorAll('.pick')];const p=new URLSearchParams(location.search);const init=(p.get('r')||'soneva-jani,joali-maldives,gili-lankanfushi').split(',');
sels.forEach((s,i)=>{{s.value=init[i]||'';s.onchange=draw}});
function draw(){{const ks=sels.map(s=>s.value).filter(k=>D[k]);history.replaceState(null,'','?r='+ks.join(','));const R=ks.map(k=>D[k]);
const best=f=>Math.max(...R.map(f));const row=(lab,f,num)=>`<tr><th>${{lab}}</th>${{R.map(r=>`<td class="${{num&&R.length>1&&f(r)===best(f)?'win':''}}">${{num?f(r)+(num===2?'/10':''):f(r)}}</td>`).join('')}}</tr>`;
let h=`<tr><th></th>${{R.map(r=>`<td><b class="serif" style="font-size:20px">${{r.n}}</b><br><a href="/resorts/${{ks[R.indexOf(r)]}}/">Full review →</a></td>`).join('')}}</tr>`+row('MaldivesScore',r=>r.s,1)+row('Rank',r=>'#'+r.r)+row('Highlight',r=>'★ '+r.h);
for(const k in L)h+=row(L[k],r=>r.sub[k],2);
h+=row('Atoll',r=>r.a)+row('Transfer',r=>r.t+' · ~'+r.m+' min')+row('Price',r=>r.p)+row('Gym',r=>r.g)+row('Dining',r=>r.d)+row('Best for',r=>r.b)+row('Skip if',r=>r.no);
document.getElementById('ct').innerHTML=h}}draw();</script>'''
    return head(f"Compare Maldives Resorts Side by Side | MaldivesScore", "Compare up to three Maldives resorts on score, villas, reef, dining, gym, service, value, family and transfer.", "/compare/") + f'''
<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0 0 10px">Compare resorts</h1><p style="opacity:.85">Pick up to three. The winner on each line is highlighted.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:20px">{"".join(f'<select class="pick" style="padding:12px;border-radius:12px;border:1px solid var(--line);font-size:15px"><option value="">— choose —</option>{opts}</select>' for _ in range(3))}</div>
<div style="overflow-x:auto"><table class="cmptable" id="ct"></table></div></div></section>{js}''' + foot()

def post_card(p):
    return f'<a class="post" href="/blog/{p["slug"]}/"><div class="ph">{art(p["slug"])}</div><div class="t"><span class="kicker">{p["cat"]}</span><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></div></a>'

def blog_index():
    return head(f"Maldives Travel Guides | MaldivesScore", "Practical, honest Maldives planning guides.", "/blog/") + f'<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">Maldives guides</h1><p style="opacity:.85">Straight answers to the questions everyone asks before booking.</p></div></section><section style="padding-top:40px"><div class="wrap"><div class="posts">{"".join(post_card(p) for p in POSTS)}</div></div></section>' + foot()

def blog_post(p):
    body = p["body"](RESORTS)
    ld = {"@context":"https://schema.org","@type":"Article","headline":p["title"],"description":p["desc"],"author":{"@type":"Organization","name":"MaldivesScore"}}
    more = "".join(post_card(x) for x in POSTS if x is not p)[:9000]
    return head(f"{p['title']} | MaldivesScore", p["desc"], f"/blog/{p['slug']}/", f'<script type="application/ld+json">{json.dumps(ld)}</script>') + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/blog/">Guides</a></div><span class="pill">{p['cat']}</span><h1 style="font-size:clamp(32px,5vw,54px);margin:14px 0 0;max-width:860px">{E(p['title'])}</h1></div></section>
<section style="padding-top:40px"><div class="wrap"><article class="article">{body}<p style="margin-top:40px"><a class="btn btn-primary" href="/#quiz" data-quiz>✨ Find my resort in 60 seconds</a></p></article>
<h2 class="h2" style="margin-top:60px">More guides</h2><div class="posts">{"".join(post_card(x) for x in POSTS if x is not p)}</div></div></section>''' + foot()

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
<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">How we score</h1><p style="opacity:.85;max-width:640px">One transparent method, applied to every resort.</p></div></section>
<section style="padding-top:40px"><div class="wrap"><article class="article"><p>Every resort gets seven sub-scores from 0 to 10. The MaldivesScore is the weighted average, multiplied by 10 to give a score out of 100.</p><ol>{rows}</ol>
<h2>What we never do</h2><ul><li>Sell placements or scores. Resorts cannot pay to rank higher.</li><li>Hide weaknesses. Every review shows the weakest area and who should skip it.</li></ul>
<h2>Updates</h2><p>Scores are reviewed regularly as resorts renovate, change management or open new concepts. Spotted something out of date? Tell us — we fix it fast.</p></article></div></section>''' + foot()

def about():
    return head("About MaldivesScore", "Why we built the Maldives' independent resort ranking.", "/about/") + '''<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px);margin:0">About MaldivesScore</h1></div></section><section style="padding-top:40px"><div class="wrap"><article class="article"><p>There are well over a hundred resort islands in the Maldives and every one of them looks perfect on Instagram. Choosing the wrong one is an expensive mistake.</p><p>MaldivesScore exists to fix that: one clear score per resort, the same method for everyone, and honest notes on who each island is — and isn't — for.</p><p>We are independent. We may earn a commission when you book through our links, but it never changes a score.</p></article></div></section>''' + foot()

def notfound():
    return head("Lost at sea | MaldivesScore", "Page not found", "/404.html") + '<section class="dhero"><div class="wrap" style="text-align:center"><h1 style="font-size:60px;margin:0">404 🏝️</h1><p>This island doesn\'t exist (yet).</p><a class="btn btn-lagoon" href="/">Back to the rankings</a></div></section>' + foot()

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree("assets", os.path.join(OUT, "assets"))
    write("/", home())
    for r in RESORTS: write(f"/resorts/{r['slug']}/", detail(r))
    for b in BESTS: write(f"/best/{b['slug']}/", best_page(b))
    write("/best/", best_index())
    write("/compare/", compare())
    write("/blog/", blog_index())
    for p in POSTS: write(f"/blog/{p['slug']}/", blog_post(p))
    write("/methodology/", methodology())
    write("/about/", about())
    write("404.html", notfound())
    urls = ["/", "/best/", "/compare/", "/blog/", "/methodology/", "/about/"] + [f"/resorts/{r['slug']}/" for r in RESORTS] + [f"/best/{b['slug']}/" for b in BESTS] + [f"/blog/{p['slug']}/" for p in POSTS]
    open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>")
    open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    open(f"{OUT}/_headers", "w").write("/assets/*\n  Cache-Control: public, max-age=86400\n")
    print("pages:", len(urls) + 1)

if __name__ == "__main__":
    build()
