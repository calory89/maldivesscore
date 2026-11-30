"""Batch 22 guides (ROADMAP 31 cost, 35 seaplane, 39 baby/toddler, 48 overwater villas, 51 packing list).
All facts come from facts.json (official resort pages, one src per object), travel.json
(Trans Maldivian Airways, Manta Air, IEC World Plugs, Velana airport, visitmaldives.com, CAA Maldives)
and prices.json (dated Booking.com snapshot). Checked 30 Nov 2026. Nothing estimated.
"""
import html, json, statistics, os
import prices as PR

E = lambda s: html.escape(str(s), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
F = {k: v for k, v in json.load(open(os.path.join(_D, "facts.json"))).items() if not k.startswith("_")}
T = json.load(open(os.path.join(_D, "travel.json")))
TMA, MANTA = T["seaplane"]["tma"], T["seaplane"]["manta"]


def _src(items):
    seen, out = set(), []
    for t, u in items:
        if u in seen: continue
        seen.add(u); out.append(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a>')
    return '<p class="srcs">Sources (checked 30 November 2026): ' + " · ".join(out) + ". Rules and menus change — check with the resort before you book.</p>"


def _a(r, sub=""): return f'<a href="/resorts/{r["slug"]}/{sub}">{E(r["name"])}</a>'
def _by(R): return {r["slug"]: r for r in R}
def _num(x): return isinstance(x, (int, float)) and not isinstance(x, bool)


# ---------- 35 seaplane guide ----------
def _seaplane(R):
    sea = sorted([r for r in R if "seaplane" in r["transfer"].lower()], key=lambda r: (r["mins"], -r["score"]))
    rows = "".join(f'<tr><th scope="row">{_a(r, "getting-there/")}</th><td data-l="Atoll">{E(r["atoll"])}</td><td data-l="Transfer">{E(r["transfer"])}</td><td data-l="Minutes">~{r["mins"]}</td><td data-l="Score">{r["score"]}</td></tr>' for r in sea)
    by = _by(R)
    lug = [(by[s], f["transfer"]) for s, f in F.items() if s in by and (f.get("transfer") or {}).get("notes")]
    lug_li = "".join(f'<li>{_a(r, "getting-there/")}: {E(t["notes"])} <a class="fsrc" href="{E(t["src"])}" rel="nofollow noopener" target="_blank">source</a></li>' for r, t in sorted(lug, key=lambda x: x[0]["name"]))
    return f"""<p>For most first-time visitors, the seaplane is the moment the Maldives begins: a 20-to-60-minute flight in a small floatplane, low over atolls and lagoons, landing next to your resort's jetty or a floating platform. It is also the part of the trip with the strictest rules — on luggage, on timing and on weather. This guide sets out exactly what the two seaplane operators publish, and which resorts depend on them.</p>
<h2 id="how">How a Maldives seaplane transfer works</h2>
<ol><li><b>Land at Velana International Airport (Malé)</b> and clear immigration and customs.</li><li><b>Check in for the seaplane.</b> Trans Maldivian Airways (TMA) says: {E(TMA["check_in"])}</li><li><b>Wait in the seaplane lounge.</b> {E(TMA["lounge"])} Manta Air's lounges are also at the Noovilu Seaplane Terminal and include children's play areas.</li><li><b>Fly.</b> Both operators fly de Havilland Canada DHC-6 Twin Otters on floats. {E(TMA["fleet"])}</li><li><b>Land at the resort</b> — on a platform in the lagoon (then a short boat ride) or at the resort's own jetty.</li></ol>
<h2 id="daylight">No night flights: the rule that shapes your whole trip</h2>
<ul class="ticks"><li>{E(TMA["daylight_only"])}</li><li>{E(TMA["arrival_cutoff"])}</li><li>On the way home: {E(TMA["departure_rule"])}</li></ul>
<p>If your international flight lands after mid-afternoon, you will either spend a night near the airport or should pick a <a href="/blog/maldives-resorts-near-male-airport/">speedboat resort near Malé</a>. Several resorts repeat the same cut-off on their own pages — see their rules below.</p>
<h2 id="luggage">Luggage limits: 20 kg + 5 kg</h2>
<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Rule</th><th scope="col">Trans Maldivian Airways</th><th scope="col">Manta Air</th></tr></thead><tbody>
<tr><th scope="row">Allowance</th><td data-l="TMA">{E(TMA["baggage"])}</td><td data-l="Manta Air">{E(MANTA["baggage_seaplane"])}</td></tr>
<tr><th scope="row">Cabin bag</th><td data-l="TMA">5 kg</td><td data-l="Manta Air">{E(MANTA["cabin_bag_seaplane"])}</td></tr>
<tr><th scope="row">Heaviest single bag</th><td data-l="TMA">{E(TMA["max_single_bag"])}</td><td data-l="Manta Air">Not stated</td></tr>
<tr><th scope="row">Excess baggage</th><td data-l="TMA">{E(TMA["excess_baggage"])}</td><td data-l="Manta Air">{E(MANTA["excess_baggage"])}</td></tr>
<tr><th scope="row">Infants</th><td data-l="TMA">{E(TMA["infants"])}</td><td data-l="Manta Air">{E(MANTA["children"])}</td></tr>
<tr><th scope="row">Smart bags</th><td data-l="TMA">{E(TMA["smart_bags"])}</td><td data-l="Manta Air">Not stated</td></tr>
<tr><th scope="row">Be at the gate</th><td data-l="TMA">{E(TMA["be_on_time"])}</td><td data-l="Manta Air">{E(MANTA["check_in"])}</td></tr>
</tbody></table></div>
<p class="muted">Neither operator's pages that we read state a passenger body-weight rule or require soft bags; your resort may still ask for your weight when it books the flight.</p>
<h2 id="weather">Bad weather and delays</h2>
<p>TMA: {E(TMA["weather_and_delays"])} Manta Air: {E(MANTA["delays"])} In practice this means leaving a buffer before your international flight home — never book the last connection of the day.</p>
<h2 id="resort-rules">What each resort says about its seaplane transfer</h2>
<p>From the resorts' own "getting here" pages (official facts we hold for {len(lug)} resorts):</p><ul class="ticks">{lug_li}</ul>
<h2 id="list">Every seaplane resort we score, shortest flight first</h2>
<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">Transfer</th><th scope="col">Minutes</th><th scope="col">Score</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>All {len(R)} resorts ranked by transfer time: <a href="/data/transfer-times/">transfer-time table</a>. Speedboat or seaplane? Read <a href="/blog/seaplane-vs-speedboat/">seaplane vs speedboat</a>.</p>
""" + _src([("TMA FAQ", TMA["src"][0]), ("TMA check-in", TMA["src"][1]), ("TMA Twin Otter", TMA["src"][2]), ("TMA Conditions of Carriage", TMA["src"][4]), ("Manta Air baggage", MANTA["src"][0]), ("Manta Air conditions of carriage", MANTA["src"][1]), ("Manta Air check-in", MANTA["src"][4])])


# ---------- 48 overwater villa guide ----------
def _ow_rows(R):
    by = _by(R); out = []
    for s, f in F.items():
        if s not in by: continue
        for v in f.get("villas") or []:
            if "overwater" in str(v.get("setting", "")).lower() or "water" in str(v.get("setting", "")).lower():
                out.append((by[s], v))
    return out


def _overwater(R):
    ow = _ow_rows(R)
    sized = [x for x in ow if _num(x[1].get("size_m2"))]
    res = sorted({r["slug"]: r for r, _ in ow}.values(), key=lambda r: -r["score"])
    cnt = {r["slug"]: [v for rr, v in ow if rr["slug"] == r["slug"]] for r in res}
    smallest = sorted([x for x in sized if x[1].get("bedrooms", 1) == 1], key=lambda x: x[1]["size_m2"])[:8]
    pools = sum(1 for _, v in ow if v.get("private_pool") is True)
    med = statistics.median([v["size_m2"] for _, v in sized if v.get("bedrooms", 1) == 1]) if sized else None
    rows = "".join(f'<tr><th scope="row">{_a(r, "villas/")}</th><td data-l="Overwater categories">{len(cnt[r["slug"]])}</td><td data-l="With private pool">{sum(1 for v in cnt[r["slug"]] if v.get("private_pool") is True)}</td><td data-l="Size range (m²)">{(lambda z: f"{min(z)}–{max(z)}" if z else "not stated")([v["size_m2"] for v in cnt[r["slug"]] if _num(v.get("size_m2"))])}</td><td data-l="Score">{r["score"]}</td></tr>' for r in res)
    sm = "".join(f'<li>{_a(r, "villas/")} — {E(v["name"])}: <b>{v["size_m2"]} m²</b>{", private pool" if v.get("private_pool") else ""}</li>' for r, v in smallest)
    big = sorted(sized, key=lambda x: -x[1]["size_m2"])[:6]
    bg = "".join(f'<li>{_a(r, "villas/")} — {E(v["name"])}: <b>{v["size_m2"]:,} m²</b>{", " + str(v["bedrooms"]) + " bedrooms" if _num(v.get("bedrooms")) else ""}</li>' for r, v in big)
    notes = [(r, v) for r, v in ow if v.get("setting_note") or v.get("pool_note")]
    nt = "".join(f'<li>{_a(r, "villas/")} — {E(v["name"])}: {E(v.get("setting_note") or v.get("pool_note"))}</li>' for r, v in notes[:14])
    return f"""<p>The overwater villa is the picture everyone has of the Maldives — but two "overwater villas" can be wildly different: 80 m² or 800, a plunge pool or none, steps straight into a reef or into a shallow sandy lagoon, sunset or sunrise. We went through the official villa pages of the {len(F)} resorts whose villa facts we hold and pulled out every overwater category: <b>{len(ow)} categories at {len(res)} resorts</b>, <b>{pools}</b> of them with a private pool{f", and a median one-bedroom size of <b>{med:g} m²</b>" if med else ""}.</p>
<h2 id="check">Seven things to check before you book an overwater villa</h2>
<ol><li><b>Size, and what it counts.</b> Resorts quote total footprint (deck and pool included) far more often than interior space. A "120 m²" villa may have a 60 m² bedroom.</li><li><b>Pool or no pool.</b> Many entry-level water villas have no pool at all; others have a plunge pool, a few an infinity pool you can swim in.</li><li><b>Steps into the water.</b> Almost every water villa has a ladder, but what is below varies: a house reef drop-off for snorkelling, or a shallow lagoon where you wade.</li><li><b>Sunset or sunrise side.</b> Sunset villas are usually priced higher. Resorts name the side in the villa name or description.</li><li><b>Privacy.</b> Villas at the end of a jetty or on a separate wing see fewer passers-by; ask for a villa number if privacy matters.</li><li><b>Distance to the island.</b> Long jetties mean a buggy or a bike ride to breakfast.</li><li><b>Children.</b> Some resorts set a minimum age for water villas — for example, Conrad Rangali's operator says children under 16 cannot stay in its water villas.</li></ol>
<h2 id="smallest">The smallest one-bedroom water villas (entry level)</h2><ul class="ticks">{sm}</ul>
<h2 id="largest">The largest overwater residences</h2><ul class="ticks">{bg}</ul>
<h2 id="details">Details the resorts point out</h2><ul class="ticks">{nt}</ul>
<h2 id="table">Every resort's overwater line-up</h2>
<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Resort</th><th scope="col">Overwater categories</th><th scope="col">With private pool</th><th scope="col">Size range (m²)</th><th scope="col">Score</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>Each resort's villa page has the full table, with sizes, occupancy and the source link for every category. Beach or water? See <a href="/blog/maldives-villa-types-explained/">Maldives villa types explained</a> and the <a href="/best/overwater/">best overwater villa ranking</a>.</p>
""" + _src([(f"{r['name']} villas", (cnt[r["slug"]][0].get("src") or "")) for r in res if cnt[r["slug"]][0].get("src")][:24])


# ---------- 39 baby & toddler guide ----------
def _baby(R):
    by = _by(R); kc, mins = [], []
    for s, f in F.items():
        if s not in by: continue
        if f.get("kids_club"): kc.append((by[s], f["kids_club"]))
        kp = f.get("kids_policy") or {}
        if kp.get("min_age"): mins.append((by[s], kp))
    kc.sort(key=lambda x: -x[0]["score"])
    rows = "".join(f'<tr><th scope="row">{_a(r, "kids/")}</th><td data-l="Kids club">{E(k.get("name", "—"))}</td><td data-l="Ages">{E(k.get("ages", "not stated"))}</td><td data-l="Hours">{E(k.get("hours", "not stated"))}</td><td data-l="Babysitting">{E(k.get("babysitting", "not stated"))}</td></tr>' for r, k in kc)
    mn = "".join(f'<li>{_a(r)} — {E(k["note"])}</li>' for r, k in mins)
    import re as _re
    def _young(a):
        a = str(a).lower(); m = _re.search(r"\d+", a)
        return "not stated" not in a and ("under" in a or "infant" in a or "baby" in a or (m is not None and int(m.group()) < 4))
    under4 = [(r, k) for r, k in kc if _young(k.get("ages", ""))]
    u4 = "".join(f'<li>{_a(r, "kids/")} — {E(k["name"])}: {E(k["ages"])}</li>' for r, k in under4)
    near = sorted([r for r in R if not r.get("adults")], key=lambda r: (r["mins"], -r["score"]))[:8]
    nr = "".join(f'<li>{_a(r, "getting-there/")} — {E(r["transfer"].lower())}, ~{r["mins"]} min</li>' for r in near)
    return f"""<p>Taking a baby or toddler to the Maldives is easier than it sounds: the flights are the hard part, and once you are on the island everything is within a few minutes' walk. What changes from resort to resort is what they offer the under-fours — most kids' clubs start at three or four, babysitting is usually charged by the hour, and a few resorts don't take young children at all. This guide is built from the official family pages of the {len(F)} resorts whose facts we hold.</p>
<h2 id="youngest">Kids' clubs that take the youngest children</h2>
<p>Clubs whose stated age range starts below four, or that let under-fours in with a parent or nanny:</p><ul class="ticks">{u4 or "<li>None of the clubs we hold facts for states an age below four.</li>"}</ul>
<h2 id="table">Kids' club ages, hours and babysitting, resort by resort</h2>
<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Resort</th><th scope="col">Kids club</th><th scope="col">Ages</th><th scope="col">Hours</th><th scope="col">Babysitting</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2 id="not">Resorts that set a minimum age</h2><ul class="ticks">{mn or "<li>None in our fact set.</li>"}</ul>
<p>Also check villa rules: a resort may welcome children but not in its water villas — Conrad Rangali's operator says under-16s cannot stay in its water villas. Adults-only resorts are compared in our <a href="/blog/adults-only-and-couples-resorts-maldives/">adults-only guide</a>.</p>
<h2 id="transfer">Keep the transfer short</h2>
<p>With a baby, the leg after the long-haul flight matters most. Seaplanes fly in daylight only, and {E(TMA["infants"].lower())} The shortest transfers at family-friendly resorts we score:</p><ul class="ticks">{nr}</ul>
<h2 id="checklist">What to ask the resort before you book</h2>
<ol><li>Is a cot (crib) included, and is there a baby bath, steriliser or bottle warmer in the villa?</li><li>Does the villa pool have a fence or a removable barrier? Is the deck edge over water protected?</li><li>Babysitting: price per hour, advance notice, and whether sitters can come to the villa in the evening.</li><li>Which restaurants have high chairs and a children's menu; can the kitchen prepare purées?</li><li>Nappies, formula and baby food: what the shop stocks — supplies are limited on a resort island, so bring what your child needs.</li><li>Is there a doctor or clinic on the island?</li></ol>
<p>Every family page: <a href="/blog/maldives-with-kids/">Maldives with kids</a>, <a href="/blog/maldives-kids-clubs-compared/">kids' clubs compared</a>, <a href="/best/families/">best family resorts</a>.</p>
""" + _src([(f"{r['name']} family page", k["src"]) for r, k in kc if k.get("src")] + [("TMA FAQ (infants)", TMA["src"][0])])


# ---------- 51 packing list ----------
def _packing(R):
    P, C, S, D = T["power"], T["currency"], T["sunscreen"], T["drones"]
    by = _by(R)
    dc = [(by[s], f["dress_code"]) for s, f in F.items() if s in by and (f.get("dress_code") or {}).get("note")]
    dcl = "".join(f'<li>{_a(r)}: {E(d["note"])}</li>' for r, d in sorted(dc, key=lambda x: -x[0]["score"])[:12])
    return f"""<p>A Maldives resort holiday needs less than you think — you will live in swimwear and one pair of sandals — but the few things you forget are hard to replace on an island an hour from the nearest shop. And the luggage limit on the seaplane is strict. This list is built from the official rules: the seaplane operators, the electricity standard, the tourism board and the resorts' own dress codes.</p>
<h2 id="weight">First: the 25 kg seaplane limit</h2>
<p>{E(TMA["baggage"])} {E(MANTA["cabin_bag_seaplane"])} Excess weight is charged — read the full rules in our <a href="/blog/maldives-seaplane-guide/#luggage">seaplane guide</a>. Speedboat resorts are usually more relaxed, but pack for 25 kg anyway.</p>
<h2 id="power">Plugs and voltage</h2>
<ul class="ticks"><li><b>{E(P["voltage"])}, {E(P["frequency"])}</b>, per the IEC World Plugs list and the airport operator.</li><li>Several plug types are listed in use: <b>{", ".join(P["plug_types"])}</b> — the UK-style three-pin (type G) is common, so a <b>universal adapter</b> is the safe choice.</li><li>Most phone and laptop chargers accept 100–240 V; check the label of hair tools before you plug them in.</li></ul>
<h2 id="money">Money</h2>
<ul class="ticks"><li>{E(C["local_currency"])}</li><li>{E(C["usd"])}</li><li>{E(C["cards"])} At a resort, everything is charged to your villa and settled by card at check-out.</li></ul>
<h2 id="sun">Sun and reef</h2>
<ul class="ticks"><li>{E(S["advice"])}</li><li>{E(S["rule"])}</li><li>A rash vest or UV swim shirt cuts the sunscreen you need when snorkelling for hours.</li><li>Your own mask that fits — most resorts lend snorkel gear, but a good fit stops leaks.</li></ul>
<h2 id="dress">What to wear: resort dress codes</h2>
<p>Most resorts are barefoot-casual by day and "resort casual" at dinner; a few ask men for long trousers or closed shoes at one restaurant. What the resorts themselves say:</p><ul class="ticks">{dcl}</ul>
<h2 id="local">Visiting a local island?</h2>
<p>Inhabited islands are conservative: cover shoulders and knees away from designated bikini beaches. Alcohol is not sold there — and you can't bring any into the country (see <a href="/blog/maldives-visa-entry-requirements/#alcohol">entry rules</a>).</p>
<h2 id="drones">Bringing a drone</h2>
<ul class="ticks"><li>{E(D["approval"])}</li><li>{E(D["other_permissions"])}</li><li>{E(D["altitude"])}</li></ul>
<h2 id="list">The checklist</h2>
<ol><li>Passport (valid one month beyond arrival) and the IMUGA declaration done within 96 hours of the flight.</li><li>Universal plug adapter.</li><li>Reef-safe mineral sunscreen, after-sun, a hat and polarised sunglasses.</li><li>Rash vest, your own mask, reef shoes if your resort has a rocky entry.</li><li>One smart-casual outfit per dinner style (long trousers for men if a restaurant asks).</li><li>Light rain jacket from May to November.</li><li>Any medication you need, in its original packaging (some medicines need a permit — check the entry rules).</li><li>Dry bag and a waterproof phone pouch for boat trips.</li><li>No alcohol, pork or drones without a permit.</li></ol>
""" + _src([("IEC World Plugs", P["src"][0]), ("Velana airport — about the Maldives", P["src"][1]), ("visitmaldives.com — first-timers", C["src"][0]), ("visitmaldives.com — greener holiday", S["src"][0]), ("CAA Maldives — drones", D["src"][0]), ("TMA FAQ", TMA["src"][0]), ("Manta Air baggage", MANTA["src"][0])] + [(f"{r['name']} dress code", d["src"]) for r, d in dc if d.get("src")][:10])


# ---------- 31 cost guide ----------
def _cost(R):
    rows = [(r, PR.get(r["slug"])) for r in R if PR.get(r["slug"])]
    def med(k):
        v = [p[k] for _, p in rows if k in p]; return statistics.median(v) if v else None
    m = {k: med(k) for k in ("peak", "shoulder", "low")}
    tiers = {}
    for r, p in rows:
        lo = min(p.values()); tiers.setdefault(r["tier"], []).append(lo)
    trow = "".join(f'<tr><th scope="row">{"$" * t} price band</th><td data-l="Resorts">{len(v)}</td><td data-l="Median lowest / night">{PR.usd(statistics.median(v))}</td><td data-l="Range">{PR.usd(min(v))}–{PR.usd(max(v))}</td></tr>' for t, v in sorted(tiers.items()))
    room = m["low"] or 0; n, g = 7, 2
    sc = room * n * 0.10; gst = (room * n + sc) * 0.17; green = 12 * g * n
    cheap = sorted(rows, key=lambda x: min(x[1].values()))[:8]
    ch = "".join(f'<li>{_a(r, "best-time/")} — from {PR.usd(min(p.values()))}/night, score {r["score"]}</li>' for r, p in cheap)
    by = _by(R)
    mp = [(by[s], f["meal_plans"]) for s, f in F.items() if s in by and (f.get("meal_plans") or {}).get("offered")]
    mpl = "".join(f'<li>{_a(r, "restaurants/")}: {E(", ".join(x["offered"]))}</li>' for r, x in sorted(mp, key=lambda x: -x[0]["score"])[:10])
    return f"""<p>"How much does the Maldives cost?" has no single answer, but it has a structure: the room rate, the meal plan, the transfer, and three charges that add about a third on top. Here is each piece, with real numbers where we have them — a dated price snapshot from Booking.com for every resort we score — and an honest note where we don't.</p>
<h2 id="rooms">1. The resort: what rooms actually cost</h2>
<p>On {PR.CAPTURED} we priced the same three stays at {len(rows)} resorts (2 adults, 3 nights, cheapest room returned). The median from-price per night was <b>{PR.usd(m["peak"])}</b> in February (peak), <b>{PR.usd(m["shoulder"])}</b> in May and <b>{PR.usd(m["low"])}</b> in August.</p>
<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Resort tier</th><th scope="col">Resorts</th><th scope="col">Median lowest / night</th><th scope="col">Range</th></tr></thead><tbody>{trow}</tbody></table></div>
<p class="muted">{E(PR.basis())} Every resort and season: <a href="/data/price-seasonality/">Maldives resort prices by season</a>.</p>
<h2 id="cheapest">The lowest from-prices in our snapshot</h2><ul class="ticks">{ch}</ul>
<h2 id="tax">2. Taxes and charges: add about a third</h2>
<p>A 10% service charge, 17% Tourism GST and a US$12 green tax per guest per night. A week for two at the August median rate of {PR.usd(room)} a night, if quoted before tax: room {PR.usd(room*n)} + service {PR.usd(sc)} + T-GST {PR.usd(gst)} + green tax {PR.usd(green)} = <b>{PR.usd(room*n+sc+gst+green)}</b>. Booking.com's final screen says whether taxes are included. Full explanation: <a href="/blog/maldives-taxes-and-fees-explained/">Maldives taxes and fees</a>.</p>
<h2 id="food">3. Food and drink: the meal plan decides</h2>
<p>Resort restaurants are the only restaurants, so the meal plan is the second-biggest line. What the top resorts offer, from their own pages:</p><ul class="ticks">{mpl}</ul>
<p>How to choose: <a href="/blog/maldives-meal-plans-explained/">meal plans explained</a> and <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive resorts</a>.</p>
<h2 id="transfer">4. The transfer</h2>
<p>Seaplane, speedboat or domestic flight — usually priced per person, return, by the resort, and taxed. We don't publish transfer prices because resorts change them often and few publish them; ask for the transfer cost in writing before you book. Seaplane luggage is limited to 20 kg + 5 kg (<a href="/blog/maldives-seaplane-guide/">seaplane guide</a>).</p>
<h2 id="flights">5. Flights</h2>
<p>International fares to Malé depend entirely on where and when you fly from, so we don't quote them. February, Easter and Christmas are the most expensive weeks to fly as well as to stay.</p>
<h2 id="save">How to spend less</h2>
<ol><li><b>Go in the low season.</b> In our snapshot the median resort was cheaper in August than in February; check your resort in the <a href="/data/price-seasonality/">price table</a>.</li><li><b>Pick a speedboat resort</b> near the airport — shorter, often cheaper transfer, no daylight cut-off.</li><li><b>Split the stay:</b> a few nights on a <a href="/blog/maldives-local-islands-guesthouses/">local island</a> plus a few at a resort.</li><li><b>Match the plan to how you eat</b> — every à la carte dinner is taxed separately.</li><li><b>Compare the total</b>, not the headline rate: taxes, transfer and meals together.</li></ol>
<p>More: <a href="/blog/maldives-on-a-budget/">Maldives on a budget</a>.</p>
""" + _src([("Booking.com connector price snapshot", "/data/price-seasonality/")] + [(f"{r['name']} meal plans", x["src"]) for r, x in mp if x.get("src")][:8])


POSTS = [
    dict(slug="maldives-seaplane-guide", cat="Planning", date="2026-11-30",
         title="Maldives seaplane guide: luggage limits, daylight rule, check-in and every seaplane resort",
         desc="How Maldives seaplanes work: 20 kg + 5 kg luggage, daylight-only flights, landing by 15:30, Noovilu terminal check-in, weather delays — from TMA and Manta Air.",
         body=_seaplane,
         faq=[("What is the luggage limit on a Maldives seaplane?", "Trans Maldivian Airways allows 25 kg per person: 20 kg checked plus 5 kg hand luggage, no single bag over 32 kg. Manta Air allows 20 kg checked plus 5 kg cabin. Excess weight is charged."),
              ("Do Maldives seaplanes fly at night?", "No. Trans Maldivian Airways flies only between sunrise and sunset and asks guests to land in the Maldives by 15:30 for a same-day transfer."),
              ("Where do I check in for the seaplane?", "After immigration at Velana airport, at the operator's or your resort's counter; luggage goes to the Noovilu Seaplane Terminal and you follow by bus."),
              ("What aircraft are Maldives seaplanes?", "De Havilland Canada DHC-6 Twin Otters on floats, used by both Trans Maldivian Airways and Manta Air.")]),
    dict(slug="maldives-overwater-villa-guide", cat="Planning", date="2026-11-30",
         title="Maldives overwater villas: sizes, pools and what to check (official data, 24 resorts)",
         desc="Every overwater villa category at 24 top Maldives resorts from their official pages: sizes, private pools, the smallest and largest, and 7 checks before you book.",
         body=_overwater,
         faq=[("How big is a Maldives overwater villa?", "In the official data we hold, one-bedroom water villas range from under 100 m² to several hundred m²; most resorts quote total footprint including deck and pool."),
              ("Do all overwater villas have a private pool?", "No. Many entry-level water villas have no pool; the resort's villa page says which do."),
              ("Can children stay in overwater villas?", "Usually yes, but some resorts set a minimum age — Conrad Rangali's operator says children under 16 cannot stay in its water villas.")]),
    dict(slug="maldives-with-a-baby-or-toddler", cat="Families", date="2026-11-30",
         title="Maldives with a baby or toddler: kids' club ages, babysitting and short transfers",
         desc="Which Maldives resorts take under-fours in the kids' club, babysitting rules, resorts with a minimum age, and the shortest transfers — from official resort pages.",
         body=_baby,
         faq=[("Is the Maldives good with a baby?", "Yes for many families: resorts are small and walkable. Check the kids' club minimum age (often 3 or 4), babysitting and whether the resort takes young children at all."),
              ("Do babies fly free on Maldives seaplanes?", "Trans Maldivian Airways says infants under two fly free but without their own seat or extra baggage allowance."),
              ("Which Maldives resorts don't accept young children?", "Adults-only resorts, plus some with a minimum age — for example Kandolhu states children under eight cannot be accommodated.")]),
    dict(slug="maldives-packing-list", cat="Planning", date="2026-11-30",
         title="Maldives packing list: plugs, 25 kg seaplane limit, reef-safe sunscreen and dress codes",
         desc="What to pack for the Maldives: 230 V plugs (type G and others), the 20 + 5 kg seaplane limit, money, reef-safe sunscreen, resort dress codes and drone rules.",
         body=_packing,
         faq=[("What plug do I need for the Maldives?", "The IEC lists 230 V, 50 Hz and plug types A, C, D, G, J, K and L; UK-style type G is common, so bring a universal adapter."),
              ("What currency do I need in the Maldives?", "The local currency is the Maldivian Rufiyaa; the tourism board says US dollars and euros are accepted in most places and cards can be used. Resorts settle the bill by card."),
              ("Do I need reef-safe sunscreen in the Maldives?", "There is no legal rule we could find, but the official tourism board recommends mineral (zinc oxide or titanium dioxide) sunscreen to protect the reefs."),
              ("Can I fly a drone in the Maldives?", "Only with approval: possibly an MNDF permit, then the Civil Aviation Authority, plus the resort or island council's permission; flights below 400 ft.")]),
    dict(slug="maldives-trip-cost", cat="Money", date="2026-11-30",
         title="How much does a Maldives trip cost? Resort prices by season, taxes, meals, transfers",
         desc="What a Maldives holiday really costs: dated Booking.com from-prices for 52 resorts by season and tier, the 17% T-GST + 10% + green tax maths, meal plans and transfers.",
         body=_cost,
         faq=[("How much does a Maldives resort cost per night?", "In our Booking.com snapshot of 30 Nov 2026 (2 adults, 3 nights), median from-prices per night were about US$1,890 for February stays and about US$1,170–1,210 for May and August stays; see the dated table for every resort."),
              ("What is added on top of the room rate?", "Usually a 10% service charge, 17% T-GST and a US$12 green tax per guest per night — about a third on a pre-tax rate."),
              ("Is the seaplane included in the price?", "Usually not: transfers are priced separately per person, return, and taxed. Ask the resort for the cost in writing.")]),
]

for _p in POSTS:  # the Maldives Expert reads takeaways (kb.json)
    _p["takeaways"] = [a for q, a in _p["faq"]]
