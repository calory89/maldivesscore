# ===== Batch 27: site-wide UX layer — breadcrumbs + "next best page" everywhere (ROADMAP 75), dark mode (74),
# FAQ schema only for visible questions (85), offline/PWA (80), deep search index of resort sub-pages and FAQ answers (77).
# exec'd inside build.py after trust.py: it wraps write() so every page passes through post().
import html as _html
_write0 = write
THEME_INIT = "<script>(function(){try{var t=localStorage.getItem('ms_theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t}catch(e){}})()</script>"
THEME_BTN = '<button type="button" class="thbtn" data-theme-toggle aria-label="Switch to dark mode" title="Dark / light mode"><span aria-hidden="true">🌙</span></button>'
FAQ_STRIPPED = []

def _vskey(a, b):
    x, y = sorted([a["slug"], b["slug"]])
    k = f"{x}-vs-{y}"
    return k if k in vs_pairs() else None

def _crumbs_from(content, path):
    m = re.search(r'"@type": "BreadcrumbList", "itemListElement": (\[.*?\])\}', content)
    if m:
        try: return [(x["name"], x["item"].replace(SITE, "")) for x in json.loads(m.group(1))]
        except Exception: pass
    segs = [s for s in path.strip("/").split("/") if s]
    out, acc = [("Home", "/")], "/"
    for s in segs:
        acc += s + "/"
        out.append((s.replace("-", " ").capitalize(), acc))
    return out

def _nbp_links(path):
    "the 3 most useful next pages for a URL (every link points at a page we build)"
    seg = [s for s in path.strip("/").split("/") if s]
    top = RESORTS[0]
    L = []
    if len(seg) >= 2 and seg[0] == "resorts" and seg[1] in BY:
        r = BY[seg[1]]; import hotelpages as _HP
        subs = [s for s, _, _ in _HP.PAGES]; lab = {s: (l, e) for s, l, e in _HP.PAGES}
        if len(seg) == 2:
            L.append((f"{lab['villas'][1]} {r['name']}: every villa type", f"/resorts/{r['slug']}/villas/", "Sizes, pools and who each villa suits"))
        else:
            cur = seg[2]; nx = subs[(subs.index(cur) + 1) % len(subs)] if cur in subs else "villas"
            L.append((f"{lab[nx][1]} {r['name']}: {lab[nx][0].lower()}", f"/resorts/{r['slug']}/{nx}/", "Next page of this resort guide"))
        rv = rival(r); k = _vskey(r, rv)
        L.append((f"⚖️ {r['name']} vs {rv['name']}", f"/vs/{k}/" if k else f"/compare/?r={r['slug']},{rv['slug']}", "Its closest rival, criterion by criterion"))
        L.append((f"📍 Every resort in {r['atoll']} Atoll", f"/atolls/{aslug(r['atoll'])}/", "Ranked, with transfer times and marine life"))
    elif len(seg) == 2 and seg[0] == "best" and seg[1] in BESTS_BY:
        lst = best_list(BESTS_BY[seg[1]])
        L += [(f"🏆 #1: {lst[0]['name']}", f"/resorts/{lst[0]['slug']}/", f"{lst[0]['score']}/100 — the full review"),
              ("⚖️ Compare the top 3 side by side", "/compare/?r=" + ",".join(x["slug"] for x in lst[:3]), "Winner on every line"),
              ("🗓️ When to go, month by month", "/when-to-go/", "Weather, prices and marine life")]
    elif len(seg) == 2 and seg[0] == "atolls":
        a = next((x for x in ATOLLS if aslug(x) == seg[1]), None)
        if a:
            al = alist(a)
            L.append((f"🏆 Best in {a}: {al[0]['name']}", f"/resorts/{al[0]['slug']}/", f"{al[0]['score']}/100"))
            if len(al) >= 2: L.append((f"⚖️ Compare {a}'s top {min(3, len(al))}", "/compare/?r=" + ",".join(x["slug"] for x in al[:3]), "Side by side with a verdict"))
            L.append(("📍 All atolls on one map", "/atolls/", "Transfer times and character of each atoll"))
    elif len(seg) == 2 and seg[0] == "when-to-go" and seg[1] in MSLUG:
        i = MSLUG.index(seg[1]); b0 = mbest(i, 1)[0][0]; j = (i + 1) % 12
        L += [(f"🏆 Best resort in {MONTHS[i][0]}: {b0['name']}", f"/resorts/{b0['slug']}/", f"{b0['score']}/100"),
              (f"🗓️ Next: the Maldives in {MONTHS[j][0]}", murl(j), MONTHS[j][1]),
              ("💲 Price seasonality, month by month", "/data/price-seasonality/", "Real Booking.com snapshots")]
    elif len(seg) == 2 and seg[0] == "blog":
        p = next((x for x in POSTS if x["slug"] == seg[1]), None)
        if p:
            pr = post_resorts(p); k = POSTS.index(p); nxt = POSTS[(k + 1) % len(POSTS)]
            r0 = pr[0] if pr else top
            L += [(f"🏝️ {r0['name']}", f"/resorts/{r0['slug']}/", f"{r0['score']}/100 — the resort this guide rates highest" if pr else f"{r0['score']}/100 — #1 in our ranking"),
                  (f"📖 Next guide: {nxt['title']}", f"/blog/{nxt['slug']}/", nxt["cat"]),
                  ("🏝️ Ask the Maldives Expert", "/expert/", "Free answers from our verified facts")]
    elif len(seg) == 2 and seg[0] == "vs" and seg[1] in vs_pairs():
        a, b = vs_pairs()[seg[1]]; w = a if a["score"] >= b["score"] else b
        third = next((x for x in nearest3(a) if x is not b), None)
        L.append((f"🏆 {w['name']} — full review", f"/resorts/{w['slug']}/", f"{w['score']}/100"))
        if third: L.append((f"⚖️ Add {third['name']} to the comparison", f"/compare/?r={a['slug']},{b['slug']},{third['slug']}", "Three-way, with a verdict"))
        L.append(("⚖️ All head-to-heads", "/vs/", f"{len(vs_pairs())} match-ups"))
    if not L:
        L = [("🏆 The full ranking", "/#resorts", f"All {len(RESORTS)} resorts, filter in one tap"),
             ("✨ 60-second quiz", "/#quiz", "Four questions, your best matches"),
             ("🏝️ Ask the Maldives Expert", "/expert/", "Free answers from our verified facts")]
    return L[:3]

def _nbp(path):
    return '<section class="nbp" aria-labelledby="nbph"><div class="wrap"><h2 id="nbph">Next best page</h2><div class="nbpg">' + "".join(
        f'<a href="{E(u)}"{" data-quiz" if u == "/#quiz" else ""}><b>{E(t)}</b><small>{E(w)}</small><span aria-hidden="true">→</span></a>' for t, u, w in _nbp_links(path)) + '</div></div></section>'

def _faq_visible(content, path):
    "Batch 27 (ROADMAP 85): FAQPage schema may only list questions that are visible on the page"
    body = content.split("<body", 1)[-1]
    vis = _html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.sub(r"<script\b.*?</script>", " ", body, flags=re.S))))
    def fix(m):
        try: obj = json.loads(m.group(1))
        except Exception: return m.group(0)
        objs = obj if isinstance(obj, list) else [obj]; out = []
        for o in objs:
            if isinstance(o, dict) and o.get("@type") == "FAQPage":
                keep = [q for q in o.get("mainEntity", []) if re.sub(r"\s+", " ", _html.unescape(q.get("name", ""))).strip() in vis]
                if len(keep) < len(o.get("mainEntity", [])): FAQ_STRIPPED.append((path, len(o["mainEntity"]) - len(keep)))
                if not keep: continue
                o = {**o, "mainEntity": keep}
            out.append(o)
        if not out: return ""
        return f'<script type="application/ld+json">{json.dumps(out if isinstance(obj, list) else out[0])}</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, content, flags=re.S)

def post(path, content):
    if "<html" not in content[:200]: return content
    content = content.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + THEME_INIT, 1)
    content = content.replace('<button class="burger"', THEME_BTN + '<button class="burger"', 1)
    content = _faq_visible(content, path)
    is404 = path.startswith("404")
    if not is404 and path != "/" and 'class="crumbs"' not in content:
        cr = _crumbs_from(content, path)
        if len(cr) >= 2:
            vis = " / ".join([f'<a href="{E(u)}">{E(n)}</a>' for n, u in cr[:-1]] + [E(cr[-1][0])])
            content, n = re.subn(r'(<section class="dhero[^"]*"[^>]*><div class="wrap">)', r'\1<div class="crumbs">' + vis.replace("\\", "\\\\") + '</div>', content, count=1)
            if "BreadcrumbList" not in content:
                content = content.replace("</head>", ldtag(crumbs_ld(cr)) + "</head>", 1)
    if not is404 and 'class="nbp"' not in content and '<nav class="bnav"' in content and "/offline/" not in path:
        content = content.replace('<nav class="bnav"', _nbp(path) + '<nav class="bnav"', 1)
    return content

def write(path, content):
    if path.endswith("/") or path.endswith(".html"): content = post(path, content)
    _write0(path, content)

def offline_page():
    return head("You're offline | MaldivesScore", "This page isn't saved on your device yet.", "/offline/", robots="noindex,follow") + '''<section class="dhero"><div class="wrap"><h1 style="font-size:clamp(32px,5vw,52px);margin:0">You're offline</h1><p style="opacity:.88;max-width:620px">This page isn't saved on this device yet. Pages you have already opened — resort reviews, your shortlist, guides — still work offline. Reconnect to see live prices.</p><p class="btnrow"><a class="btn btn-lagoon" href="/">Home</a> <a class="btn btn-ghost" href="/shortlist/">♥ Your shortlist</a></p></div></section>''' + foot()

SW_JS = """// MaldivesScore service worker (Batch 27, ROADMAP 80): network-first pages with an offline copy, cache-first versioned assets
const V='ms-__V__',CORE=['/','/offline/','/shortlist/','/assets/style.css?v=__V__','/assets/app.js?v=__V__','/manifest.webmanifest'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/api/'))return;
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res}).catch(()=>caches.match(r).then(m=>m||caches.match('/offline/'))));return}
  if(u.pathname.startsWith('/assets/')){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok&&!u.pathname.endsWith('.json')){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res})))}});
"""

def deep_index():
    "Batch 27 (ROADMAP 77): second, lazy search index — every resort sub-page and every visible FAQ answer, read back from the built pages"
    import hotelpages as _HP
    KWS = {"villas": "villa villas rooms suites overwater pool size", "restaurants": "restaurants dining bars food menu", "spa-gym": "spa gym fitness yoga wellness", "kids": "kids children family club babysitting",
           "snorkelling-diving": "house reef snorkel snorkelling diving dive centre", "getting-there": "transfer seaplane speedboat airport arrival", "best-time": "best time months weather season",
           "photos": "photos pictures gallery", "facilities": "facilities policies check in wifi", "reviews": "reviews guest score booking", "location": "location map nearby islands",
           "alternatives": "alternatives similar rivals cheaper", "faq": "faq questions answers"}
    out = []
    for r in RESORTS:
        for s, l, e in _HP.PAGES:
            out.append(dict(t=f"{r['name']} — {l}", u=f"/resorts/{r['slug']}/{s}/", k="Resort page", m=f"{r['atoll']} Atoll · {r['score']}/100", s=f"{r['name']} {l} {KWS.get(s, '')} {r['atoll']}".lower()))
    seen = set()
    for root, _, files in os.walk(OUT):
        if "index.html" not in files: continue
        rel = "/" + os.path.relpath(root, OUT).replace(os.sep, "/").strip(".") + "/"
        rel = rel.replace("//", "/")
        if rel.startswith(("/offline/", "/search/", "/shortlist/")): continue
        t = open(os.path.join(root, "index.html")).read()
        tm = re.search(r"<title>(.*?)</title>", t); ttl = _html.unescape(tm.group(1)).split(" | ")[0] if tm else rel
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, flags=re.S):
            try: obj = json.loads(m.group(1))
            except Exception: continue
            for o in (obj if isinstance(obj, list) else [obj]):
                if not (isinstance(o, dict) and o.get("@type") == "FAQPage"): continue
                # keep the index light: every hub/guide/resort-overview/FAQ-sub-page answer; other sub-page FAQs repeat the overview
                if rel.count("/") >= 4 and rel.startswith("/resorts/") and not rel.endswith("/faq/"): continue
                if rel.startswith("/vs/") and rel != "/vs/": continue  # head-to-heads are already in the main index
                rk = rel.split("/")[2] if rel.startswith("/resorts/") else rel
                for q in o.get("mainEntity", []):
                    qn = q.get("name", ""); a = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", (q.get("acceptedAnswer") or {}).get("text", ""))).strip()
                    key = (rk, qn)
                    if not qn or key in seen: continue
                    seen.add(key)
                    out.append(dict(t=qn, u=rel + ("#faq" if 'id="faq"' in t else ""), k="FAQ", m=ttl[:70], x=(a[:150].rsplit(" ", 1)[0] + "…") if len(a) > 150 else a))
    for x in out:
        if "s" in x: x["s"] = " ".join(dict.fromkeys(re.sub(r"[^\w\s&'+-]", " ", x["s"]).split()))
    return out
