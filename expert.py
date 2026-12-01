# Maldives Expert — free AI guide that answers only from MaldivesScore's own verified data.
# Build step: writes dist/expert/kb.json (the knowledge base the /api/ask function and the
# browser fallback both use) and the /expert/ page. The answering happens in functions/api/ask.js
# (Cloudflare Pages Function + Workers AI); if AI is unavailable the browser answers from kb.json.
import factpages as FP
import json, re
import hotelpages as HP

SUGGEST = [
    "Which resorts are wheelchair accessible?",
    "Plan a family trip in August under $800 a night",
    "Best resort for a honeymoon under 1 hour from Malé?",
    "Which resorts have the best house reef for snorkelling?",
    "Where can I see manta rays, and when?",
    "How much does it rain in the Maldives in July?",
    "Maldives or Seychelles for a honeymoon?",
    "Cheapest guesthouse on Maafushi?",
    "Which surf break suits a beginner?",
    "Best family resort with a kids' club and a short transfer?",
    "Is November a good month to go?",
    "Soneva Jani or Gili Lankanfushi?",
    "How big are the villas at JOALI Maldives?",
    "Do I need a visa for the Maldives?",
    "What did Soneva Fushi cost in August?",
    "What is a thila?",
    "I land at 17:00 — can I still take a seaplane?",
    "Mejor resort todo incluido para ir con niños",
    "All-inclusive resorts with overwater villas",
    "Can I print my shortlist as a trip plan?",
]


def _txt(s):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", str(s or ""))).strip()


def build(B):
    R = B.RESORTS
    docs = []
    for r in R:
        d = r["d"]
        bk = B.BK.get(r["slug"]) or {}
        pol = HP.policies(r); c = HP.coords(r)
        tv = B.TVP.get(r["slug"]) or {}
        docs.append(dict(
            k="r", slug=r["slug"], n=r["name"], u=f"/resorts/{r['slug']}/", a=B.aff(r, "expert"),
            p=B.photo(r, 0) or tv.get("photo") or "",
            sc=r["score"], rk=r["rank"], at=r["atoll"], tier=B.TIER_TXT[r["tier"]], pr=B.TIER[r["tier"]],
            tr=r["transfer"], m=r["mins"], ad=r["adults"], tags=r["tags"], s=r["s"],
            why=r["why"], best=r["best"], nf=r["notfor"], gym=r["gym"], din=r["dining"], hl=r["highlight"],
            vil=d.get("villas") or [], vc=d.get("villa_count"), rest=[f'{x["name"]} ({x.get("style","")})' for x in d.get("restaurants") or []],
            kc=d.get("kids_club"), reef=d.get("house_reef"), spa=d.get("spa_gym"), pros=d.get("pros") or [], cons=d.get("cons") or [],
            gs=bk.get("score") or tv.get("score"), gr=bk.get("reviews") or tv.get("reviews"),
            bm=B.best_months(r), ci=pol["ci"], co=pol["co"], kids=pol["beds"], age=pol["age"],
            km=round(HP.km(c, (4.1918, 73.5291))) if c else None, of=" | ".join([f"{t}: {x}" for t, u, x in FP.kb_chunks(r)] + ([__import__("reviewthemes").kb(r["slug"])] if __import__("reviewthemes").kb(r["slug"]) else []) + [f'What is new: {x["date"] or "undated"} {x["title"]} - {x["text"]}' for x in __import__("reviewthemes").WN.get(r["slug"], [])] + __import__("guides29").kb_resort(r["slug"]) + __import__("terms32").kb(r["slug"]) + __import__("w33").kb(r["slug"]) + __import__("w33").kb_sun(HP.coords(r))), px=(__import__("prices").kb(r) or (None, None, None))[2], ai=(B.AI_PLANS.get(r["slug"]) or {}).get("plan"),
        ))
    guides = [dict(k="g", n=p["title"], u=f"/blog/{p['slug']}/", d=p["desc"],
                   t=p["takeaways"] if isinstance(p.get("takeaways"), list) else []) for p in B.POSTS]
    bests = [dict(k="b", n=f"Best Maldives resorts: {b['title']}", u=f"/best/{b['slug']}/", d=b["desc"],
                  top=[x["name"] for x in sorted(R, key=b["key"], reverse=True)[:5]]) for b in B.BESTS]
    months = [dict(k="m", n=m[0], u=B.murl(i), wx=m[1], season=m[2], d=m[3], life=B.MLIFE[i], crowd=B.CROWDS[i]) for i, m in enumerate(B.MONTHS)]
    atolls = [dict(k="a", n=f"{a} Atoll", u=f"/atolls/{B.aslug(a)}/", rs=[x["name"] for x in sorted(R, key=lambda x: -x["score"]) if x["atoll"] == a]) for a in B.ATOLLS]
    import guides23 as _G23  # Batch 23: airport facts + glossary terms are searchable by the Expert
    for g in guides:
        if g["u"] == "/blog/maldives-airport-guide/": g["t"] = g["t"] + [i["fact"] for i in _G23.AP]
    guides += [dict(k="g", n=f"Maldives glossary: {x['term']}" + (f" ({x['alt']})" if x.get("alt") else ""), u="/blog/maldives-glossary/", d=x["def"], t=[]) for x in _G23.G]
    import guides24 as _G24  # Batch 24: marine calendar, liveaboard, fishing, sandbank, health & etiquette facts
    _gmap = {"/blog/maldives-marine-life-calendar/": _G24.O["marine"], "/blog/maldives-liveaboard-guide/": _G24.O["liveaboard"],
             "/blog/maldives-fishing-guide/": _G24.O["fishing"], "/blog/maldives-sandbank-picnic-trips/": _G24.O["sandbank"],
             "/blog/maldives-health-safety/": _G24.S["health"], "/blog/maldives-etiquette-ramadan/": _G24.S["etiquette"] + [dict(fact=f"{h['name']} 2027: {h['date']} ({h.get('note','')})") for h in _G24.S["holidays_2027"]]}
    for g in guides:
        if g["u"] in _gmap: g["t"] = g["t"] + [i["fact"] for i in _gmap[g["u"]]]
    import guides25 as _G25  # Batch 25: climate normals, reef & climate, all atolls, destination comparison
    _g25 = _G25.kb_map()
    for g in guides:
        if g["u"] in _g25: g["t"] = g["t"] + _g25[g["u"]]
    import guides26 as _G26  # Batch 26: local islands, guesthouse price snapshots, surf breaks
    _g26 = _G26.kb_map()
    for g in guides:
        if g["u"] in _g26: g["t"] = g["t"] + _g26[g["u"]]
    import guides29 as _G29  # Batch 29: accessibility transport facts
    for g in guides:
        if g["u"] in _G29.kb_map(): g["t"] = g["t"] + _G29.kb_map()[g["u"]]
    guides.append(dict(k="g", n="MaldivesScore tools: shortlist, trip plan, compare, dark mode, offline", u="/shortlist/", d="How to save resorts, share a shortlist with your dates, print a trip plan, compare up to four resorts and use the site offline.", t=[  # Batch 27
        "Tap the heart on any resort to save it to your shortlist at /shortlist/; the list stays on your device.",
        "The shortlist share link carries the resorts and your trip dates (check-in, check-out, adults, children), so it opens the same plan on another phone or laptop.",
        "On the shortlist, 'Print my trip plan' prints one page with your dates, each resort's score, transfer, late-arrival rule, best months, house reef, kids' club, dated Booking.com price snapshot and the Maldives taxes (10% service charge, 17% T-GST, US$12 green tax per guest per night).",
        "The compare tool at /compare/ puts up to four resorts side by side, with official villa sizes, villa categories, private-pool categories, restaurant counts and a verdict.",
        "Dark mode follows your phone or computer setting; switch it with the moon/sun button in the header.",
        "Pages you have opened keep working offline (for example on the seaplane); live prices need a connection.",
        "Site search (press / or Ctrl+K) also finds every resort sub-page and answers from our FAQs."]))
    guides.append(dict(k="g", n="Resort finder map and trip planner", u="/map/", d="Map of every resort we score with filters that combine, and a trip planner that turns month, nights, who is travelling and budget into a ranked shortlist.", t=[  # Batch 28
        f"The resort finder at /map/ shows all {len(R)} resorts we score on a map of the atolls; filters combine: budget per night (dated Booking.com snapshots for February, May and August 2027), transfer type (speedboat, seaplane, domestic flight + boat, yacht), maximum transfer time, adults only, kids' club, top house reef (8/10 or more), all-inclusive option, overwater villas and Booking.com guest score 9+.",
        "On /map/ the address bar keeps your filters, so a filtered map can be shared; choosing a travel month re-ranks resorts for that month and uses the nearest price-snapshot season.",
        "The trip planner at /expert/#plan takes month, nights, who is travelling (couple, family, solo, friends), a nightly budget, a priority and a no-seaplane option, and returns the 5 best-fitting resorts with the month reason and a room-only estimate (snapshot price x nights, before transfers and taxes).",
        "Every resort's Location page (/resorts/<resort>/location/) has a local map with the nearest resorts we score, the distance to Velana airport and the nearest hyperbaric site on the Ministry of Tourism list."]))
    import terms32 as _T32  # Batch 32: transfer prices from each resort's Booking.com listing
    _sr = _T32.seaplane_range()
    guides.append(dict(k="g", n="Maldives resort transfer prices (seaplane, speedboat, domestic flight)", u="/data/transfer-prices/", d="Transfer fares each resort lists on its Booking.com listing (captured 30 Nov 2026), with child fares and validity dates.", t=([f"Shared seaplane round trip per adult, across {_sr[2]} listed fares: US${_sr[0]:,.0f} to US${_sr[1]:,.0f}, usually on top of the room rate."] if _sr else []) + _T32.kb_guide()))
    import es as _ES, re as _re  # Batch 30: Spanish guides + Spanish edition doc, so Spanish questions can link /es/ pages
    for k, title, h1, desc, fn in _ES.GSPEC:
        _b, _f, _s = fn(B)
        guides.append(dict(k="g", n=h1 + " (español)", u=f"/es/guias/{_ES.G[k][0]}/", d=desc, t=[q + " " + _re.sub(r"<[^>]+>", "", a) for q, a in _f]))
    guides.append(dict(k="g", n="MaldivesScore en español: ranking y fichas de resorts", u="/es/", d="Edición en español: ranking completo de resorts de Maldivas, fichas traducidas de los 63 resorts y guías prácticas.", t=[
        f"Ficha en español de {r['name']}: /es/resorts/{r['slug']}/ ({r['score']}/100, nº {r['rank']})" for r in sorted(R, key=lambda x: x["rank"]) if r["slug"] in _ES.ES_TXT]))
    for d_ in docs:
        if d_["slug"] in _ES.ES_TXT: d_["es"] = f"/es/resorts/{d_['slug']}/"
    import lang as _LG, lang_de as _DE, lang_it as _IT  # Batch 31: German and Italian guides + edition docs
    for _pk, _nm in ((_DE, "Deutsch"), (_IT, "italiano")):
        _ed = _LG.Ed(_pk)
        for k, title, h1, desc, fn in _pk.GSPEC:
            _b, _f, _s = fn(_ed, B)
            guides.append(dict(k="g", n=f"{h1} ({_nm})", u=_ed.gurl(k), d=desc, t=[q + " " + _re.sub(r"<[^>]+>", "", a) for q, a in _f]))
        guides.append(dict(k="g", n=f"MaldivesScore {_nm}: " + _pk.U["list_name"], u=f"/{_pk.CODE}/", d=_pk.U["h_desc"].format(n=len(R)), t=[
            f"{r['name']}: /{_pk.CODE}/resorts/{r['slug']}/ ({r['score']}/100, #{r['rank']})" for r in sorted(R, key=lambda x: x["rank"]) if r["slug"] in _ed.TXT]))
        for d_ in docs:
            if d_["slug"] in _ed.TXT: d_[_pk.CODE] = f"/{_pk.CODE}/resorts/{d_['slug']}/"
    kb = dict(v=B.TODAY, resorts=docs, guides=guides + bests, months=months, atolls=atolls)
    import os
    os.makedirs(f"{B.OUT}/expert", exist_ok=True)
    open(f"{B.OUT}/expert/kb.json", "w").write(json.dumps(kb, separators=(",", ":"), ensure_ascii=False))

    E = B.E
    chips = "".join(f'<button type="button" class="xchip">{E(q)}</button>' for q in SUGGEST)
    top = sorted(R, key=lambda x: -x["score"])[:6]
    faq = [
        ("Is the Maldives Expert free?", "Yes. It is free and needs no sign-up."),
        ("Where do its answers come from?", f"Only from MaldivesScore's own data: our editorial scores and reviews of {len(R)} resorts, facts from official resort sources, Booking.com listing data (guest scores, check-in times, policies), our month-by-month planner and our guides. If something is not in our data, it says so instead of guessing."),
        ("Does it know live prices?", "No. Prices change by the day, so it never invents them. Every resort it suggests has a Check prices button that opens live prices and availability."),
        ("Can I ask in Spanish or another language?", "Yes. Ask in your language and it answers in the same language."),
        ("Is it paid to recommend resorts?", "No. It ranks with the same editorial scores as the rest of the site. We may earn a commission if you book through our links, which never changes a score."),
    ]
    ld = [B.crumbs_ld([("Home", "/"), ("Maldives Expert", "/expert/")]),
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "WebApplication", "name": "Maldives Expert", "url": f"{B.SITE}/expert/", "applicationCategory": "TravelApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": "Free AI guide to the Maldives that answers from MaldivesScore's verified resort data."}]
    html = B.head("Maldives Expert: Ask Anything About the Maldives (Free AI Guide)",
                  f"Ask our free Maldives Expert anything: which resort, which atoll, which month, mantas, house reefs, transfers. Answers come only from our verified data on {len(R)} resorts.",
                  "/expert/", "".join(B.ldtag(x) for x in ld)) + f'''
<section class="dhero xhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Maldives Expert</div>
<h1 style="font-size:clamp(32px,5vw,56px);margin:10px 0 8px">Ask the Maldives Expert</h1>
<p style="opacity:.9;max-width:680px;margin:0">Free, no sign-up. Tell it who is travelling, when and what you love — it answers from our verified data on {len(R)} resorts, 12 months and {len(guides)} guides, and never invents prices.</p></div></section>
<div class="wrap xpage"><div class="xchat panel" id="xchat" data-expert="page">
<div class="xlog" id="xlog" aria-live="polite"><div class="xmsg xbot"><p>Hi! I know every resort we rank, every atoll and every month. Ask me anything — for example:</p><div class="xchips">{chips}</div></div></div>
<form class="xform" id="xform" autocomplete="off"><label class="sr" for="xq">Your question</label><textarea id="xq" rows="2" maxlength="500" placeholder="E.g. honeymoon in March, overwater villa, great snorkelling, under $1,000 a night"></textarea><button class="btn btn-primary" type="submit">Ask</button></form>
<p class="muted xnote">Answers come only from MaldivesScore data and can still be wrong — check key details on the resort&#39;s page. Don&#39;t share personal information.</p></div>
<div class="panel"><h2>What the Expert knows</h2><ul class="ticks"><li>Scores, villas, restaurants, gyms, kids&#39; clubs and house reefs for {len(R)} resorts</li><li>Transfer type and time from Malé for every resort</li><li>Month-by-month weather, crowds and marine life (mantas, whale sharks)</li><li>Booking.com guest scores, check-in times and child policies</li><li>Our {len(guides)} guides and {len(bests)} best-for rankings</li></ul>
<p>Top-ranked right now: {", ".join(f'<a href="/resorts/{x["slug"]}/">{E(x["name"])}</a>' for x in top)}. See <a href="/#resorts">all rankings</a> or <a href="/methodology/">how we score</a>.</p></div>
<div class="panel faq"><h2>Questions about the Expert</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)}</div></div>''' + B.foot()
    B.write("/expert/index.html", html)
    return ["/expert/"]


CSS = r"""
/* Maldives Expert (30-nov) */
.xhero{padding-bottom:28px}
.xpage{display:grid;gap:18px;margin:22px auto 40px}
.xchat{display:flex;flex-direction:column;gap:12px;min-height:420px}
.xlog{display:flex;flex-direction:column;gap:12px;max-height:min(62vh,640px);overflow:auto;padding:4px 2px}
.xmsg{max-width:92%;padding:12px 14px;border-radius:16px;line-height:1.5}
.xmsg p{margin:0 0 8px}.xmsg p:last-child{margin:0}.xmsg ul{margin:6px 0;padding-left:20px}
.xbot{background:#eef8f7;color:#0b2a36;align-self:flex-start;border-top-left-radius:4px}
.xme{background:var(--navy,#062a3d);color:#fff;align-self:flex-end;border-top-right-radius:4px}
.xbot a{color:#0a7d72;font-weight:600}
.xchips{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.xchip{border:1px solid #b9e3df;background:#fff;color:#0b2a36;border-radius:999px;padding:7px 12px;font:inherit;font-size:14px;cursor:pointer}
.xchip:hover,.xchip:focus-visible{background:#17c3b2;color:#fff;border-color:#17c3b2}
.xform{display:flex;gap:8px;align-items:flex-end}
.xform textarea{flex:1;resize:none;border:1px solid #cfdde2;border-radius:14px;padding:12px 14px;font:inherit;font-size:16px;min-height:52px}
.xform textarea:focus{outline:2px solid #17c3b2;border-color:#17c3b2}
.xnote{font-size:12.5px;margin:0}
.xcards{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px;margin-top:10px}
.xcard{background:#fff;border:1px solid #dbe8ec;border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
.xcard img{width:100%;height:110px;object-fit:cover;display:block;background:#cfe9ec}
.xcard div{padding:9px 10px;display:flex;flex-direction:column;gap:6px;flex:1}
.xcard b{font-size:14.5px;line-height:1.25}.xcard small{color:#4b6470}
.xcard .btn{padding:7px 10px;font-size:13px;text-align:center;margin-top:auto}
.xtyping{display:inline-flex;gap:4px}.xtyping i{width:7px;height:7px;border-radius:50%;background:#17c3b2;animation:xb 1s infinite}
.xtyping i:nth-child(2){animation-delay:.15s}.xtyping i:nth-child(3){animation-delay:.3s}
@keyframes xb{0%,80%,100%{opacity:.25}40%{opacity:1}}
.xfab{position:fixed;right:16px;bottom:84px;z-index:60;display:flex;align-items:center;gap:8px;border:0;border-radius:999px;padding:12px 16px;background:linear-gradient(135deg,#17c3b2,#0a7d72);color:#fff;font:600 15px Inter,system-ui,sans-serif;box-shadow:0 10px 28px rgba(6,42,61,.3);cursor:pointer}
.xfab span{white-space:nowrap}
.xpanel{position:fixed;right:16px;bottom:84px;z-index:61;width:min(420px,calc(100vw - 24px));height:min(640px,calc(100vh - 110px));background:#fff;border-radius:20px;box-shadow:0 24px 60px rgba(6,42,61,.35);display:none;flex-direction:column;overflow:hidden}
.xpanel.open{display:flex}
.xpanel header{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;background:var(--navy,#062a3d);color:#fff}
.xpanel header b{font-size:16px}.xpanel header a{color:#9ff0e7;font-size:13px}
.xpanel header button{background:none;border:0;color:#fff;font-size:24px;cursor:pointer;line-height:1}
.xpanel .xchat{padding:12px;min-height:0;flex:1;box-shadow:none;border:0;margin:0}
.xpanel .xlog{max-height:none;flex:1}
@media (max-width:640px){.xfab span{display:none}.xfab{padding:14px;bottom:80px}.xpanel{right:6px;left:6px;width:auto;bottom:72px;height:calc(100vh - 90px)}}
@media print{.xfab,.xpanel{display:none!important}}
"""
