# ===== Batch 34 (1-dec-2026): final audit batch. Data sections (official facts we already hold, with sources)
# for the six shortest guides, so every evergreen guide passes 1,200 words with resort-specific facts, not padding.
import json as _j34
_F34 = {k: v for k, v in _j34.load(open("facts.json")).items() if not k.startswith("_")}
_W34 = {k: v for k, v in _j34.load(open("wellness.json")).items() if not k.startswith("_")}
_R34 = {r["slug"]: r for r in RESORTS}


def _a34(s):
    r = _R34.get(s)
    return f'<a href="/resorts/{s}/">{E(r["name"])}</a>' if r else E(s)


def _cut34(t, n):
    t = t or ""
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def _ranked34(slugs):
    return sorted([s for s in slugs if s in _R34], key=lambda s: -int(_R34[s]["score"]))


def _srcnote34(n, what):
    return (f'<p class="muted" style="font-size:13px">Data: {what} for {n} resorts, taken from each resort\'s official website or fact sheet '
            f'(checked {_j34.load(open("facts.json"))["_meta"]["checked"]}); the source link for every row is on that resort\'s sub-page. Scores are our editorial scores.</p>')


def _meal34(R):
    rows = [(s, _F34[s]["meal_plans"]) for s in _ranked34(_F34) if _F34[s].get("meal_plans") and _F34[s]["meal_plans"].get("offered")]
    if not rows: return ""
    def has(m, *w): return any(any(x in o.lower() for x in w) for o in m["offered"])
    ai = [s for s, m in rows if has(m, "all-inclusive", "all inclusive", "unlimited", "inclusive")]
    fb = [s for s, m in rows if has(m, "full board")]
    hb = [s for s, m in rows if has(m, "half board")]
    out = (f'<h2 id="meal-plans-by-resort">Meal plans offered at {len(rows)} resorts we score</h2>'
           f'<p>We read the official dining or offers pages of {len(rows)} of the 63 resorts we score. {len(hb)} name a half-board plan, {len(fb)} a full-board plan and '
           f'{len(ai)} an all-inclusive-style plan (some under their own brand name, such as an "Unlimited" or "Premium All-Inclusive" package). '
           'The names are the resorts\' own: two plans called "all-inclusive" can cover very different things, so always read what the plan excludes '
           '(premium drinks, the signature restaurant, motorised water sports and excursions are the usual exceptions).</p>'
           '<div class="tscroll"><table class="tbl"><thead><tr><th>Resort</th><th>Score</th><th>Plans the resort offers</th></tr></thead><tbody>')
    for s, m in rows:
        out += f'<tr><td>{_a34(s)}</td><td>{_R34[s]["score"]}</td><td>{E(", ".join(m["offered"]))}</td></tr>'
    out += '</tbody></table></div>'
    notes = [(s, m["notes"]) for s, m in rows if m.get("notes")][:8]
    if notes:
        out += '<h3>What the top resorts say their plans include</h3><ul>' + "".join(f'<li><b>{_a34(s)}:</b> {E(n)}</li>' for s, n in notes) + '</ul>'
    return out + _srcnote34(len(rows), "meal plans")


def _rest34(R):
    rows = [(s, _F34[s]["restaurants"]) for s in _ranked34(_F34) if _F34[s].get("restaurants")]
    if not rows: return ""
    special = []
    for s, L in rows:
        for x in L:
            st = (x.get("setting") or "").lower()
            if any(w in st for w in ("underwater", "undersea", "overwater", "treetop", "sandbank", "beach")):
                special.append((s, x))
    total = sum(len(L) for _, L in rows)
    out = (f'<h2 id="venue-count">Every restaurant at {len(rows)} resorts, by number of venues</h2>'
           f'<p>The official dining pages of {len(rows)} resorts list {total} restaurants and bars between them. More venues is not automatically better: '
           'on a 7-night stay, four or five distinct restaurants are enough for most couples, while families on a meal plan should check which ones the plan covers. '
           'The table counts the venues each resort lists and names its cuisines.</p>'
           '<div class="tscroll"><table class="tbl"><thead><tr><th>Resort</th><th>Venues listed</th><th>Cuisines</th></tr></thead><tbody>')
    for s, L in sorted(rows, key=lambda t: (-len(t[1]), -int(_R34[t[0]]["score"])))[:30]:
        cz = sorted({(x.get("cuisine") or "").split("(")[0].strip() for x in L if x.get("cuisine")})
        out += f'<tr><td>{_a34(s)}</td><td>{len(L)}</td><td>{E(_cut34(", ".join(c for c in cz if c), 160))}</td></tr>'
    out += '</tbody></table></div>'
    if special:
        out += ('<h3>Restaurants with an unusual setting</h3><p>Overwater, underwater, treetop or on the sand, as each resort describes it:</p><ul>'
                + "".join(f'<li><b>{E(x["name"])}</b> at {_a34(s)} — {E(x.get("setting") or "")}{(", " + E(x["cuisine"])) if x.get("cuisine") else ""}.</li>' for s, x in special[:16]) + '</ul>')
    return out + _srcnote34(len(rows), "restaurant names, cuisines and settings")


def _well34(R):
    rows = [(s, _W34[s]) for s in _ranked34(_W34)]
    if not rows: return ""
    ow = [s for s, w in rows if any("overwater" in f.lower() for f in (w.get("spa_features") or [])) or "overwater" in (w.get("spa") or "").lower()]
    yo = [s for s, w in rows if w.get("yoga")]
    g24 = [s for s, w in rows if "24" in (w.get("gym") or "")]
    out = (f'<h2 id="wellness-facts">Spa, gym and yoga at {len(rows)} top resorts, in their own words</h2>'
           f'<p>Of the {len(rows)} highest-scored resorts we checked against their official spa and fitness pages, {len(ow)} describe overwater treatment rooms or pavilions, '
           f'{len(yo)} publish a yoga offer and {len(g24)} state that the gym is open around the clock. Use the table to shortlist; every resort\'s full spa, gym and yoga detail is on its spa &amp; gym page.</p>'
           '<div class="tscroll"><table class="tbl"><thead><tr><th>Resort</th><th>Score</th><th>Overwater spa</th><th>Yoga</th><th>Gym</th></tr></thead><tbody>')
    for s, w in rows:
        out += (f'<tr><td>{_a34(s)}</td><td>{_R34[s]["score"]}</td><td>{"Yes" if s in ow else "—"}</td><td>{"Yes" if s in yo else "—"}</td>'
                f'<td>{E(_cut34(w.get("gym") or "—", 120))}</td></tr>')
    out += '</tbody></table></div>'
    prog = [(s, w["programmes"]) for s, w in rows if w.get("programmes")][:8]
    if prog:
        out += '<h3>Wellness programmes the resorts publish</h3><ul>' + "".join(f'<li><b>{_a34(s)}:</b> {E(p)} <a href="/resorts/{s}/spa-gym/">Spa &amp; gym</a></li>' for s, p in prog) + '</ul>'
    return out + _srcnote34(len(rows), "spa, gym and yoga facts")


def _adults34(R):
    ad = [r for r in RESORTS if r.get("adults")]
    nokids = _ranked34([s for s, f in _F34.items() if not f.get("kids_club")])
    pools = []
    for s in _ranked34(_F34):
        V = _F34[s].get("villas") or []
        if V and all(v.get("private_pool") for v in V): pools.append(s)
    out = (f'<h2 id="couples-data">Couples check: what the official facts say</h2>'
           f'<p>Only {len(ad)} of the 63 resorts we score are adults-only: ' + ", ".join(f'{_a34(r["slug"])} ({r["score"]}/100, {E(r["atoll"])} Atoll)' for r in ad) + '. '
           'Everywhere else, children are welcome, so a quiet stay depends on villa choice and on how far your villa is from the pool and the kids\' club. '
           'Two facts from the resorts\' own pages help: whether every villa has a private pool (you never need the main pool), and whether a kids\' club is listed at all.</p>')
    if pools:
        out += (f'<h3>Every villa category has a private pool ({len(pools)} resorts)</h3><p>' + ", ".join(f'{_a34(s)} ({_R34[s]["score"]})' for s in pools) + '.</p>')
    if nokids:
        out += (f'<h3>No kids\' club listed on the official site ({len(nokids)} resorts)</h3><p>' + ", ".join(f'{_a34(s)} ({_R34[s]["score"]})' for s in nokids[:20]) +
                '. No club does not mean no children: check the resort\'s age policy before you book.</p>')
    ow = []
    for s in _ranked34(_F34):
        for v in (_F34[s].get("villas") or []):
            if "overwater" in (v.get("setting") or "").lower() and v.get("private_pool") and isinstance(v.get("size_m2"), (int, float)) and (v.get("bedrooms") or 1) == 1:
                ow.append((s, v))
    ow.sort(key=lambda t: -t[1]["size_m2"])
    seen, top = set(), []
    for s, v in ow:
        if s in seen: continue
        seen.add(s); top.append((s, v))
    if top:
        out += (f'<h3>The roomiest one-bedroom overwater pool villas</h3><p>For two people, a one-bedroom overwater villa with its own pool is the classic couples booking. '
                f'Of the one-bedroom overwater pool villas whose size the resorts publish ({len(ow)} villa types at {len(top)} resorts), these are the largest per resort. '
                'Check the note on each villas page: some sizes include the deck and pool, some are interior only.</p><ul>'
                + "".join(f'<li>{_a34(s)}: <b>{E(v["name"])}</b>, {v["size_m2"]} m²{(" (" + E(v["size_note"]) + ")") if v.get("size_note") and len(v["size_note"]) < 60 else ""}</li>' for s, v in top[:10]) + '</ul>')
    return out + _srcnote34(len(_F34), "villa and kids'-club facts")


def _transfer34(R):
    rows = [(s, _F34[s]["transfer"]) for s in _ranked34(_F34) if _F34[s].get("transfer") and _F34[s]["transfer"].get("types")]
    if not rows: return ""
    def mode(t): return " / ".join(t["types"])
    sea = [s for s, t in rows if any("seaplane" in x.lower() for x in t["types"])]
    boat = [s for s, t in rows if any("speedboat" in x.lower() and "domestic" not in x.lower() for x in t["types"])]
    dom = [s for s, t in rows if any("domestic" in x.lower() for x in t["types"])]
    out = (f'<h2 id="transfer-by-resort">How {len(rows)} resorts are reached, from their own pages</h2>'
           f'<p>{len(sea)} of these resorts offer a seaplane, {len(boat)} a direct speedboat and {len(dom)} a domestic flight plus a boat. Several offer more than one option; '
           'the time shown is the shortest one the resort publishes. If the only option is a seaplane, remember it flies in daylight only, so a late international arrival means a night in Malé or at the airport.</p>'
           '<div class="tscroll"><table class="tbl"><thead><tr><th>Resort</th><th>Ways to arrive</th><th>Shortest time</th></tr></thead><tbody>')
    for s, t in sorted(rows, key=lambda x: (x[1].get("duration_min") or 999)):
        d = t.get("duration_min")
        out += f'<tr><td>{_a34(s)}</td><td>{E(mode(t))}</td><td>{(str(d) + " min") if d else "—"}</td></tr>'
    out += '</tbody></table></div>'
    notes = [(s, t["notes"]) for s, t in rows if t.get("notes") and "daylight" in t["notes"].lower() or (t.get("notes") and "sunset" in t["notes"].lower())][:6]
    if notes:
        out += '<h3>Transfer rules in the resorts\' own words</h3><ul>' + "".join(f'<li><b>{_a34(s)}:</b> {E(n)}</li>' for s, n in notes) + '</ul>'
    return out + _srcnote34(len(rows), "transfer modes and times")


def _choose34(R):
    keys = [("villas", "Villas"), ("reef", "House reef"), ("dining", "Dining"), ("fitness", "Fitness & wellness"), ("service", "Service"), ("value", "Value"), ("family", "Families")]
    out = ('<h2 id="leaders-by-criterion">The checklist, run on all 63 resorts</h2>'
           '<p>Our sub-scores turn the checklist into a shortlist. For each criterion, these are the three resorts that score highest on it (ties broken by overall score). '
           'Use it in reverse too: if a criterion matters little to you, a resort that leads on it may be costing you money you will not use.</p>'
           '<div class="tscroll"><table class="tbl"><thead><tr><th>Criterion</th><th>Top three</th></tr></thead><tbody>')
    for k, lab in keys:
        top = sorted(RESORTS, key=lambda r: (-r["s"].get(k, 0), -int(r["score"])))[:3]
        out += f'<tr><td>{lab}</td><td>' + ", ".join(f'{_a34(r["slug"])} ({r["s"].get(k)}/10)' for r in top) + '</td></tr>'
    out += '</tbody></table></div>'
    sizes = []
    for s in _ranked34(_F34):
        V = [v for v in (_F34[s].get("villas") or []) if isinstance(v.get("size_m2"), (int, float))]
        if V: sizes.append((s, min(V, key=lambda v: v["size_m2"])))
    if sizes:
        sizes.sort(key=lambda t: -t[1]["size_m2"])
        out += (f'<h3>Entry-level villa size, from the official villa pages</h3><p>The cheapest villa is the one most people book, so compare it, not the headline suite. '
                f'Across {len(sizes)} resorts that publish sizes, the smallest villa category ranges from {sizes[-1][1]["size_m2"]} m² to {sizes[0][1]["size_m2"]} m². '
                'Sizes are as published and some include terraces and pools, others do not (see the note on each resort\'s villas page). The ten most generous entry villas:</p><ul>'
                + "".join(f'<li>{_a34(s)}: <b>{E(v["name"])}</b>, {v["size_m2"]} m²{", private pool" if v.get("private_pool") else ""}</li>' for s, v in sizes[:10]) + '</ul>')
    try:
        HR = {k: v for k, v in _j34.load(open("housereef.json")).items() if not k.startswith("_") and v.get("entry")}
    except Exception:
        HR = {}
    hr = _ranked34(HR)
    if hr:
        out += (f'<h3>Point 2 in practice: how you get onto the house reef</h3><p>"Good house reef" means little until you know how you get in. '
                f'{len(hr)} of the resorts we score describe their reef entry on their own website. The ten highest-scored, in their words:</p><ul>'
                + "".join(f'<li>{_a34(s)}: {E(_cut34(HR[s]["entry"], 220))} <a href="/resorts/{s}/snorkelling-diving/">Reef detail</a></li>' for s in hr[:10]) + '</ul>')
    return out + _srcnote34(len(sizes), "villa sizes and house-reef entry")


_EXTRA34 = {"maldives-meal-plans-explained": _meal34, "best-restaurants-maldives-resorts": _rest34, "best-maldives-resorts-gym-wellness": _well34,
            "adults-only-and-couples-resorts-maldives": _adults34, "seaplane-vs-speedboat": _transfer34, "how-to-choose-a-maldives-resort": _choose34}
for _p34 in POSTS:
    if _p34["slug"] in _EXTRA34 and not _p34.get("_b34"):
        _p34["body"] = (lambda f, g: (lambda R: f(R) + g(R)))(_p34["body"], _EXTRA34[_p34["slug"]]); _p34["_b34"] = True


# Key takeaways (shown on the guide and fed to the Maldives Expert through kb.json) computed from the same official data
def _tk34():
    out = {}
    mp = [s for s in _F34 if (_F34[s].get("meal_plans") or {}).get("offered")]
    ai = [s for s in mp if any(w in o.lower() for o in _F34[s]["meal_plans"]["offered"] for w in ("inclusive", "unlimited"))]
    if mp: out["maldives-meal-plans-explained"] = f"Of the {len(mp)} resorts whose official meal-plan pages we read, {len(ai)} offer an all-inclusive-style plan; the full resort-by-resort table is in this guide."
    rs = [s for s in _F34 if _F34[s].get("restaurants")]
    if rs: out["best-restaurants-maldives-resorts"] = f"The official dining pages of {len(rs)} resorts list {sum(len(_F34[s]['restaurants']) for s in rs)} restaurants and bars; this guide counts them per resort and names the unusual settings."
    if _W34:
        ow = [s for s, w in _W34.items() if any("overwater" in f.lower() for f in (w.get("spa_features") or [])) or "overwater" in (w.get("spa") or "").lower()]
        out["best-maldives-resorts-gym-wellness"] = f"{len(ow)} of the {len(_W34)} top resorts we checked describe overwater spa treatment rooms; {sum(1 for w in _W34.values() if w.get('yoga'))} publish a yoga offer."
    tr = [s for s in _F34 if (_F34[s].get("transfer") or {}).get("types")]
    if tr: out["seaplane-vs-speedboat"] = f"{sum(1 for s in tr if any('seaplane' in x.lower() for x in _F34[s]['transfer']['types']))} of {len(tr)} resorts we checked offer a seaplane transfer; the table in this guide gives every resort's options and shortest time."
    pp = [s for s in _F34 if (_F34[s].get("villas") or []) and all(v.get("private_pool") for v in _F34[s]["villas"])]
    out["adults-only-and-couples-resorts-maldives"] = f"Only {sum(1 for r in RESORTS if r.get('adults'))} of the 63 resorts we score are adults-only, but at {len(pp)} resorts every villa category has a private pool."
    out["how-to-choose-a-maldives-resort"] = "This guide lists the three highest-scoring resorts for each criterion (villas, reef, dining, fitness, service, value, families) and the largest entry-level villas by official size."
    return out


for _p34 in POSTS:
    _t = _tk34().get(_p34["slug"])
    if _t and isinstance(_p34.get("takeaways"), list) and _t not in _p34["takeaways"]: _p34["takeaways"] = _p34["takeaways"] + [_t]
    elif _t and not _p34.get("takeaways"): _p34["takeaways"] = [_t]
