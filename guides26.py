"""Batch 26 guides (ROADMAP 37 local islands island by island, 38 budget Maldives with guesthouse numbers,
45 surf by break). Facts: islands_surf.json (Visit Maldives, VMC destination guide 2025, Maldives Bureau of
Statistics census 2022, resort/surf-camp pages describing their own breaks), guesthouses.json (Booking.com
connector snapshot, captured 1 Dec 2026), prices.json (Booking.com resort snapshot, 30 Nov 2026). Checked 1 Dec 2026.
"""
import html, json, os, statistics
from urllib.parse import quote as _q

E = lambda s: html.escape(str(s), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
IS = json.load(open(os.path.join(_D, "islands_surf.json")))
GH = json.load(open(os.path.join(_D, "guesthouses.json")))
PX = json.load(open(os.path.join(_D, "prices.json")))
CJ = "https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-{}&url={}"
ISLANDS = ["Maafushi", "Gulhi", "Guraidhoo", "Huraa", "Himmafushi", "Thulusdhoo", "Dhiffushi", "Fulidhoo", "Rasdhoo", "Ukulhas",
           "Thoddoo", "Mathiveri", "Dhigurah", "Dhangethi", "Fenfushi", "Hangnaameedhoo"]
SHARED = ("rules",)  # identical across islands: shown once at the top


def _host(u): return u.split("/")[2].replace("www.", "")


def _fs(u): return f' <a class="fsrc" href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>'


def _src(urls, extra=""):
    seen, out = set(), []
    for u in urls:
        if not u or u in seen or not u.startswith("http"): continue
        seen.add(u); out.append(f'<a href="{E(u)}" rel="sponsored nofollow noopener" target="_blank">Booking.com</a>' if "kqzyfj.com" in u else f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>')
    return '<p class="srcs">Sources (checked 1 December 2026): ' + " · ".join(out) + (f". {extra}" if extra else ".") + "</p>"


def _gaff(g, where):
    return CJ.format(where, _q(g["url"], safe=""))


def _usd(v): return f"US${v:,.0f}"


def _isl_facts(name):
    return [x for x in IS["local_islands"] if x["island"] == name]


def _pop(name):
    x = next((x for x in _isl_facts(name) if x["topic"] == "population"), None)
    if not x: return "—"
    import re
    m = re.search(r"P3\): ([\d,]+)", x["fact"])
    return m.group(1) if m else "—"


def _atoll(name):
    x = next((x for x in _isl_facts(name) if x["topic"] == "atoll"), None)
    return x["fact"].split(" — ")[0] if x else "—"


def gh_table(isl, where):
    L = sorted(GH["islands"].get(isl, []), key=lambda g: g["total"])
    if not L: return ""
    m = GH["_meta"]
    rows = "".join(f'<tr><th scope="row">{E(g["name"])}</th><td>{_usd(g["total"])}</td><td>{_usd(g["total"]/3)}</td><td>{g["score"]} ({g["reviews"]:,})</td><td><a href="{E(_gaff(g, where))}" rel="sponsored nofollow noopener" target="_blank">Check prices</a></td></tr>' for g in L)
    med = statistics.median(g["total"] for g in L)
    return f'<div class="tblwrap"><table class="tbl"><caption>{E(isl)}: {len(L)} guesthouses with 20+ Booking.com reviews, cheapest first — {E(m["stay"])}, {E(m["guests"])}, captured {E(m["captured"])}. Median stay: {_usd(med)}. Snapshot, not a quote.</caption><thead><tr><th scope="col">Guesthouse</th><th scope="col">3 nights</th><th scope="col">≈ per night</th><th scope="col">Booking score (reviews)</th><th scope="col"></th></tr></thead><tbody>{rows}</tbody></table></div>'


# ---------- 37 local islands, island by island ----------
def _islands(R):
    shared = []
    seen = set()
    for x in IS["local_islands"]:
        if x["topic"] in SHARED and x["fact"] not in seen:
            seen.add(x["fact"]); shared.append(x)
    gen = [x for x in IS["general"] if x["topic"] in ("ferries", "bikini beaches", "alcohol", "booking", "shop hours")]
    secs, allsrc, toc = [], [], []
    ov = []
    for isl in ISLANDS:
        fx = [x for x in _isl_facts(isl) if x["topic"] not in SHARED + ("population", "atoll")]
        allsrc += [x["src"] for x in _isl_facts(isl)]
        lis = "".join(f'<li><b>{E(x["topic"].capitalize())}:</b> {E(x["fact"])}{_fs(x["src"])}' + (f' <span class="muted">Note: {E(x["conflict"])}</span>' if x.get("conflict") else "") + "</li>" for x in fx)
        gsum = ""
        if GH["islands"].get(isl):
            ts = sorted(g["total"] for g in GH["islands"][isl])
            gsum = f'<p>Guesthouse prices in our February 2027 snapshot: from <b>{_usd(ts[0])}</b> for 3 nights (median {_usd(statistics.median(ts))}), 2 adults. Full table in the <a href="/blog/maldives-budget-guesthouses-cheapest-resorts/#{isl.lower()}">budget guide</a>.</p>'
        aid = isl.lower()
        toc.append(f'<a href="#{aid}">{E(isl)}</a>')
        ov.append(f'<tr><th scope="row"><a href="#{aid}">{E(isl)}</a></th><td>{E(_atoll(isl))}</td><td>{E(_pop(isl))}</td><td>{"✓" if GH["islands"].get(isl) else "—"}</td></tr>')
        secs.append(f'<h3 id="{aid}">{E(isl)}</h3><p class="muted">{E(_atoll(isl))} · resident population {E(_pop(isl))} (census 2022)</p><ul class="ticks">{lis}</ul>{gsum}')
    shared_li = "".join(f'<li>{E(x["fact"])}{_fs(x["src"])}' + (f' <span class="muted">Note: {E(x["conflict"])}</span>' if x.get("conflict") else "") + "</li>" for x in shared + gen)
    allsrc += [x["src"] for x in shared + gen]
    local_r = sorted([r for r in R if r["tier"] <= 4], key=lambda r: -r["score"])[:5]
    return f"""<p>Most Maldives guides talk about “local islands” as if they were one place. They are not: Maafushi has over 50 guesthouses and a busy bikini beach, Fulidhoo has about 400 residents, Thulusdhoo sits on two famous surf breaks and Dhigurah faces the whale-shark marine protected area. This guide goes island by island through the sixteen inhabited islands travellers ask about most, using only official sources — Visit Maldives (the national tourism board), its 2025 destination guide and the 2022 census — and links every fact. Where an official source is silent we leave the gap rather than fill it from blogs.</p>
<h2 id="overview">The sixteen islands at a glance</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Island</th><th scope="col">Atoll (census code)</th><th scope="col">Residents (2022)</th><th scope="col">Price snapshot</th></tr></thead><tbody>{"".join(ov)}</tbody></table></div>
<p class="muted">Populations: final census 2022 table P3 from the Maldives Bureau of Statistics (residents, Maldivian and foreign). Price snapshot: dated Booking.com guesthouse prices in our <a href="/blog/maldives-budget-guesthouses-cheapest-resorts/">budget guide</a>.</p>
<h2 id="rules">Rules that apply on every local island</h2><ul class="ticks">{shared_li}</ul>
<p>Ferry times and fares change and the public ferry operator&#39;s timetable could not be read when we checked, so we quote none; your guesthouse will usually book the transfer. Day trips from resorts and the etiquette in detail: <a href="/blog/maldives-local-islands-guesthouses/">local islands and guesthouses</a> · <a href="/blog/maldives-etiquette-ramadan/">etiquette, dress code and Ramadan</a>.</p>
<h2 id="islands">Island by island</h2><p class="toc-inline">{" · ".join(toc)}</p>{"".join(secs)}
<h2 id="resort-instead">Prefer a resort after all?</h2><p>Guesthouse stays and resort stays combine well: a few nights on a local island, then a resort. Our highest-scoring resorts below five-star level: {", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in local_r)}. Compare budgets in <a href="/blog/maldives-trip-cost/">what a Maldives trip costs</a>.</p>
{_src(allsrc, "Transfer times quoted from guesthouse listings in the Visit Maldives guide are the operators' own claims.")}"""


# ---------- 38 budget: guesthouses + cheapest resorts ----------
def _budget(R):
    m = GH["_meta"]
    by = {r["slug"]: r for r in R}
    res = [(by[k], v) for k, v in PX.items() if not k.startswith("_") and k in by and v.get("low")]
    cheap = sorted(res, key=lambda t: t[1]["low"])[:10]
    cheap_pk = sorted([t for t in res if t[1].get("peak")], key=lambda t: t[1]["peak"])[:10]
    allg = [g for L in GH["islands"].values() for g in L]
    gmed = statistics.median(g["total"] for g in allg)
    rmed_pk = statistics.median(v["peak"] for _, v in res if v.get("peak"))
    isl_rows = "".join(f'<tr><th scope="row"><a href="#{k.lower()}">{E(k)}</a></th><td>{len(L)}</td><td>{_usd(min(g["total"] for g in L))}</td><td>{_usd(statistics.median(g["total"] for g in L))}</td><td>{max(g["score"] for g in L)}</td></tr>' for k, L in GH["islands"].items())
    tabs = "".join(f'<h3 id="{k.lower()}">{E(k)}</h3>{gh_table(k, "budget-gh-" + k.lower())}' for k in GH["islands"])
    def rrow(r, v, key):
        return f'<tr><th scope="row"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a></th><td>{E(r["atoll"])}</td><td>{_usd(v[key])}</td><td>{r["score"]}</td><td>{E(r["transfer"])}</td></tr>'
    st = PX["_meta"]["stays"]
    return f"""<p>“Cheap Maldives” searches end in two very different places: guesthouses on inhabited local islands, and the least expensive resorts. This guide gives real numbers for both, captured on the same basis — 2 adults, one room, 3 nights in February 2027 (peak season) — with the Booking.com connector, and dated. They are snapshots, not quotes: prices move daily, and resort prices also change with the meal plan, the villa and the transfer. We never invent a price.</p>
<h2 id="numbers">The headline numbers</h2><ul class="ticks"><li><b>Guesthouses:</b> median {_usd(gmed)} for 3 nights across {len(allg)} well-reviewed guesthouses on six islands ({E(m["stay"])}).</li>
<li><b>Resorts:</b> median {_usd(rmed_pk)} for 3 nights across the {len(res)} resorts we rank that are on Booking.com ({E(st["peak"][0])} to {E(st["peak"][1])}, captured {E(PX["_meta"]["captured"])}).</li>
<li><b>Cheapest resort in our snapshot</b> in August 2027: <a href="/resorts/{cheap[0][0]["slug"]}/">{E(cheap[0][0]["name"])}</a> at {_usd(cheap[0][1]["low"])} for 3 nights.</li></ul>
<p class="muted">Both are room prices only. Transfers are extra for most resorts (seaplanes are the big cost) and for guesthouses usually a shared speedboat or public ferry. Taxes: the 17% tourism GST and the green tax apply in the Maldives, with green-tax rates that differ by property type — see <a href="/blog/maldives-taxes-and-fees-explained/">taxes and fees explained</a> and check whether a price includes them.</p>
<h2 id="islands">Guesthouse prices by island</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Island</th><th scope="col">Guesthouses (20+ reviews)</th><th scope="col">Cheapest 3 nights</th><th scope="col">Median 3 nights</th><th scope="col">Best Booking score</th></tr></thead><tbody>{isl_rows}</tbody></table></div>
<p>Maafushi and Thulusdhoo, both a short speedboat ride from the airport, are the cheapest in this snapshot; Dhigurah, in South Ari next to the whale-shark marine protected area, is the most expensive — you pay for the location. What each island is like, with official facts: <a href="/blog/maldives-local-islands-island-by-island/">local islands, island by island</a>.</p>{tabs}
<h2 id="resorts">The cheapest resorts we rank</h2><p>Resort prices fall sharply outside the peak. Cheapest in our August 2027 snapshot ({E(st["low"][0])} to {E(st["low"][1])}):</p>
<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">3 nights, Aug 2027</th><th scope="col">Our score</th><th scope="col">Transfer</th></tr></thead><tbody>{"".join(rrow(r, v, "low") for r, v in cheap)}</tbody></table></div>
<p>And in the February 2027 peak:</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">3 nights, Feb 2027</th><th scope="col">Our score</th><th scope="col">Transfer</th></tr></thead><tbody>{"".join(rrow(r, v, "peak") for r, v in cheap_pk)}</tbody></table></div>
<p class="muted">Every resort&#39;s three-season price is in the open <a href="/data/price-seasonality/">price-seasonality dataset</a>. A speedboat resort near the airport often beats a cheaper room that needs a seaplane: see <a href="/blog/maldives-resorts-near-male-airport/">resorts near Malé airport</a>.</p>
<h2 id="tips">How to keep the cost down — honestly</h2><ol><li><b>Travel outside February–April.</b> In our snapshot most resorts cost noticeably less in May and August; see the <a href="/blog/maldives-weather-by-month/">weather by month</a> to judge the trade-off.</li>
<li><b>Choose a speedboat transfer.</b> Seaplane transfers are a large extra; resorts within speedboat range of Malé avoid them.</li>
<li><b>Split the stay.</b> Three nights on a local island and three in a resort costs far less than six resort nights and shows you both sides of the country.</li>
<li><b>Check what the meal plan really includes</b> — resort food and drink add up fast: <a href="/blog/maldives-meal-plans-explained/">meal plans explained</a>.</li>
<li><b>Remember local-island rules:</b> no alcohol for sale, modest dress away from the bikini beach.</li></ol>
<p>Our broader take on value: <a href="/blog/maldives-on-a-budget/">the Maldives on a sensible budget</a> and the <a href="/best/value/">best-value ranking</a>.</p>
{_src(["https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-source&url=https%3A%2F%2Fwww.booking.com%2F", "https://visitmaldives.com/en/experience/pick-a-direction-in-maldives-and-lets-go"], "Prices: Booking.com connector snapshots — " + m["captured"] + " (guesthouses) and " + PX["_meta"]["captured"] + " (resorts). Guesthouse links go to Booking.com via our affiliate partner; it does not change the price.")}"""


# ---------- 45 surf by break ----------
def _sid(b):
    import re
    return re.sub("[^a-z0-9]+", "-", b.lower()).strip("-")


def _breaks():
    out = {}
    for x in IS["surf"]:
        out.setdefault((x["atoll"], x["break"]), []).append(x)
    return out


def _surf(R):
    B = _breaks()
    order = ["North Malé (Kaafu)", "South Malé (Kaafu)", "Central Maldives", "Thaa", "Laamu", "South Maldives (VM grouping)", "Huvadhoo (Gaafu Alifu/Gaafu Dhaalu)"]
    atolls = sorted({a for a, _ in B}, key=lambda a: order.index(a) if a in order else 99)
    names = {r["name"].split(" Resort")[0].split(" Maldives")[0]: r for r in R}
    def link(t):
        t = E(t)
        for n, r in names.items():
            if len(n) > 6 and E(n) in t:
                t = t.replace(E(n), f'<a href="/resorts/{r["slug"]}/">{E(n)}</a>', 1)
        return t
    secs, rows, allsrc = [], [], []
    for a in atolls:
        items = []
        for (aa, b), xs in sorted(B.items()):
            if aa != a: continue
            d = next((x["fact"] for x in xs if x["topic"] == "direction"), "")
            side = "Left" if "left" in d.lower() and "right" not in d.lower() else ("Right" if "right" in d.lower() and "left" not in d.lower() else ("Both" if d else "—"))
            lvl = "Advanced" if "advanced" in d.lower() or "experienced" in d.lower() else ("Beginner" if "beginner" in d.lower() or "novice" in d.lower() else ("Intermediate" if "intermediate" in d.lower() else "—"))
            acc = next((x["fact"] for x in xs if x["topic"] in ("nearest resort", "exclusive access", "nearest island")), "")
            rows.append(f'<tr><th scope="row"><a href="#b-{_sid(b)}">{E(b)}</a></th><td>{E(a)}</td><td>{side}</td><td>{lvl}</td></tr>')
            allsrc += [x["src"] for x in xs]
            lis = "".join(f'<li><b>{E(x["topic"].capitalize())}:</b> {link(x["fact"])}{_fs(x["src"])}' + (f' <span class="muted">Conflict: {E(x["conflict"])}</span>' if x.get("conflict") else "") + "</li>" for x in xs)
            items.append(f'<h4 id="b-{_sid(b)}">{E(b)}</h4><ul class="ticks">{lis}</ul>')
        secs.append(f'<h3>{E(a)}</h3>{"".join(items)}')
    gen = [x for x in IS["general"] if x["topic"].startswith("surf")]
    allsrc += [x["src"] for x in gen]
    gli = "".join(f'<li><b>{E(x["topic"].capitalize())}:</b> {E(x["fact"])}{_fs(x["src"])}' + (f' <span class="muted">Conflict: {E(x["conflict"])}</span>' if x.get("conflict") else "") + "</li>" for x in gen)
    surf_r = sorted([r for r in R if "surf" in r["tags"]], key=lambda r: -r["score"])
    return f"""<p>The Maldives has dozens of named surf breaks, but most pages list the same five with no detail. This guide goes break by break — direction, who it suits, the nearest island or resort and any access rule — using Visit Maldives (the national tourism board) and the resorts and surf camps describing their own breaks. Where sources disagree (for example on the best months), both versions are shown. Breaks we could not confirm from an official source, such as Tombstones and Kates, are left out on purpose.</p>
<h2 id="season">Season, etiquette and boards</h2><ul class="ticks">{gli}</ul>
<p><b>Boat trip, resort or local island?</b> Resorts with their own break (for example Holiday Inn Kandooma&#39;s right, Cinnamon Dhonveli&#39;s Pasta Point or Six Senses Laamu&#39;s Yin Yang) are the easiest and least crowded option. Guesthouses on Thulusdhoo and Himmafushi sit next to Cokes, Chickens, Sultans, Honky&#39;s and Jailbreaks at a fraction of the price. Surf charters reach the outer breaks of the central and southern atolls — see the <a href="/blog/maldives-liveaboard-guide/">liveaboard guide</a> for the vessel rules.</p>
<h2 id="table">Every break at a glance</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Break</th><th scope="col">Area</th><th scope="col">Direction</th><th scope="col">Level</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p class="muted">Direction and level are taken from the official descriptions below; “—” means the source does not say.</p>
<h2 id="breaks">Break by break</h2>{"".join(secs)}
<h2 id="resorts">Surf resorts we rank</h2><p>{", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a> ({r["score"]})' for r in surf_r) or "None yet."} — full ranking: <a href="/best/surf/">best Maldives resorts for surf</a>. The overview, with seasons and swell: <a href="/blog/surfing-maldives-guide/">surfing in the Maldives</a>. Budget surf base: <a href="/blog/maldives-local-islands-island-by-island/#thulusdhoo">Thulusdhoo</a> and <a href="/blog/maldives-local-islands-island-by-island/#himmafushi">Himmafushi</a>.</p>
{_src(allsrc, "Resort and surf-camp descriptions of their own breaks are their claims; exclusivity rules can change.")}"""


POSTS = [
    dict(slug="maldives-local-islands-island-by-island", cat="Local islands", date="2026-12-01",
         title="Maldives local islands, island by island: Maafushi, Thulusdhoo, Dhigurah, Ukulhas, Fulidhoo and 11 more",
         desc="Sixteen Maldives local islands compared from official sources: atoll, census 2022 population, what each is known for, bikini beaches, getting there and dated guesthouse prices.",
         body=_islands,
         faq=[("Which local island in the Maldives is best for first-timers?", "Maafushi is the main guesthouse hub (over 50 guesthouses per Visit Maldives) with a bikini beach and many excursions; quieter options include Ukulhas, Thoddoo and Fulidhoo."),
              ("Which local island is best for whale sharks?", "Dhigurah, Dhangethi and Fenfushi face the South Ari Marine Protected Area, where whale sharks are seen year-round."),
              ("Which local islands are best for surfing?", "Thulusdhoo and Himmafushi in North Malé sit next to breaks such as Cokes, Chickens, Sultans and Jailbreaks."),
              ("Can you drink alcohol on Maldives local islands?", "Alcohol is not sold on inhabited local islands and cannot be brought in; it is available at resorts and on liveaboards.")]),
    dict(slug="maldives-budget-guesthouses-cheapest-resorts", cat="Value", date="2026-12-01",
         title="Maldives on a budget: real guesthouse prices on 6 islands and the cheapest resorts (dated snapshot)",
         desc="Real, dated Booking.com prices for well-reviewed guesthouses on Maafushi, Thulusdhoo, Dhigurah, Ukulhas, Fulidhoo and Thoddoo, plus the cheapest resorts we rank in peak and low season.",
         body=_budget,
         faq=[("How much is a guesthouse in the Maldives?", "In our February 2027 snapshot the median well-reviewed guesthouse cost a few hundred US dollars for 3 nights for 2 adults; Maafushi and Thulusdhoo were cheapest, Dhigurah most expensive."),
              ("What is the cheapest island to stay on in the Maldives?", "In our snapshot, Maafushi had the cheapest well-reviewed guesthouse and Thulusdhoo the lowest median price."),
              ("What is the cheapest resort in the Maldives?", "The cheapest resort we rank in our August 2027 snapshot is named in the table; prices change daily, so treat it as a dated snapshot."),
              ("Are transfers included in guesthouse prices?", "Usually not: transfers are booked separately, often through the guesthouse, by shared speedboat or public ferry.")]),
    dict(slug="maldives-surf-breaks-by-break", cat="Surf", date="2026-12-01",
         title="Maldives surf breaks, break by break: Chickens, Cokes, Pasta Point, Jailbreaks, Yin Yang and more",
         desc="35 Maldives surf breaks from official sources: left or right, level, nearest island or resort, exclusive access and the surf season, with conflicting sources shown.",
         body=_surf,
         faq=[("When is surf season in the Maldives?", "Visit Maldives gives mid-February to November, with the best conditions March–May and September–November; some resorts give different best months for their own break."),
              ("What is the best surf break for beginners in the Maldives?", "Visit Maldives names Ninjas in North Malé as its top beginner pick; Sultans is easy when the swell is small, and Antiques in Huvadhoo is beginner-friendly."),
              ("Who can surf Pasta Point?", "Cinnamon Dhonveli Maldives says it has exclusive access to Pasta Point and limits the number of surfers there."),
              ("Can I take my surfboard on a domestic flight in the Maldives?", "Ayada Maldives notes boards over 7 ft are not allowed on domestic flights and surfboards cost extra; check with the airline.")]),
]
TAKE = {
    "maldives-local-islands-island-by-island": ["16 inhabited islands compared: atoll, census 2022 residents, what each is known for, all linked to official sources.", "Rules everywhere: no alcohol for sale, modest dress, bikinis only on designated bikini beaches.", "Dated guesthouse prices for six islands, from the Booking.com connector."],
    "maldives-budget-guesthouses-cheapest-resorts": ["Guesthouse and resort prices captured the same way: 2 adults, 3 nights, February 2027, dated.", "Maafushi and Thulusdhoo were the cheapest guesthouse islands; Dhigurah the dearest.", "The 10 cheapest resorts we rank, in peak and low season — transfers and taxes explained, never invented."],
    "maldives-surf-breaks-by-break": ["35 named breaks: direction, level, nearest island or resort, from Visit Maldives and the breaks' own resorts.", "Season per Visit Maldives: mid-February to November; resort sources disagree on the best months — both shown.", "Resort break, local-island guesthouse or boat trip: how to choose."],
}
for _p in POSTS:
    _p["takeaways"] = TAKE.get(_p["slug"])


def kb_map():
    gh = []
    for k, L in GH["islands"].items():
        for g in L:
            gh.append(f'{g["name"]} ({k}) guesthouse: {_usd(g["total"])} for 3 nights, 2 adults, {GH["_meta"]["stay"]}, captured {GH["_meta"]["captured"]} (Booking.com snapshot, not a quote); Booking score {g["score"]} from {g["reviews"]} reviews')
    return {"/blog/maldives-local-islands-island-by-island/": [f'{x["island"]}: {x["fact"]}' for x in IS["local_islands"]] + [x["fact"] for x in IS["general"] if not x["topic"].startswith("surf")],
            "/blog/maldives-budget-guesthouses-cheapest-resorts/": gh,
            "/blog/maldives-surf-breaks-by-break/": [f'{x["break"]} ({x["atoll"]}): {x["fact"]}' for x in IS["surf"]] + [x["fact"] for x in IS["general"] if x["topic"].startswith("surf")]}


ATOLL_ISLANDS = {"North Malé": ["Huraa", "Himmafushi", "Thulusdhoo", "Dhiffushi"], "South Malé": ["Maafushi", "Gulhi", "Guraidhoo"],
                 "North Ari": ["Ukulhas", "Thoddoo", "Mathiveri", "Rasdhoo"], "Rasdhoo": ["Rasdhoo", "Ukulhas", "Thoddoo", "Mathiveri"],
                 "South Ari": ["Dhigurah", "Dhangethi", "Fenfushi", "Hangnaameedhoo"]}
ATOLL_SURF = {"North Malé": "North Malé (Kaafu)", "South Malé": "South Malé (Kaafu)", "Laamu": "Laamu", "Thaa": "Thaa", "Gaafu Alifu": "Huvadhoo (Gaafu Alifu/Gaafu Dhaalu)"}


def atoll_panel(a):
    """Batch 26: local islands (with guesthouse prices) and named surf breaks for an atoll page."""
    isl = ATOLL_ISLANDS.get(a, [])
    sv = ATOLL_SURF.get(a)
    br = sorted({x["break"] for x in IS["surf"] if x["atoll"] == sv}) if sv else []
    if not isl and not br: return ""
    li = []
    for i in isl:
        g = GH["islands"].get(i)
        p = f' — guesthouses from {_usd(min(x["total"] for x in g))} for 3 nights (Feb 2027 snapshot)' if g else ""
        li.append(f'<li><a href="/blog/maldives-local-islands-island-by-island/#{i.lower()}">{E(i)}</a> · {E(_pop(i))} residents{p}</li>')
    bt = (f'<p><b>Named surf breaks here:</b> ' + ", ".join(f'<a href="/blog/maldives-surf-breaks-by-break/#b-{_sid(b)}">{E(b)}</a>' for b in br) + ".</p>") if br else ""
    return (f'<div class="panel" id="alocal"><h2>🏘️ Local islands and surf in {E(a)}</h2>' + (f'<p>Inhabited islands near the resorts, for a day trip or a cheaper guesthouse night:</p><ul class="ticks">{"".join(li)}</ul>' if li else "") + bt
            + '<p class="muted">Populations: census 2022. Prices: Booking.com snapshot captured 1 Dec 2026, 2 adults. Rules on local islands (no alcohol, modest dress): <a href="/blog/maldives-local-islands-island-by-island/#rules">read first</a>.</p></div>')


def month_panel(i):
    """Batch 26: guesthouse snapshot (February) and surf-season note per month, from the official season text."""
    parts = []
    if i == 1:
        allg = [g for L in GH["islands"].values() for g in L]
        parts.append(f'Guesthouses on six local islands cost a median {_usd(statistics.median(g["total"] for g in allg))} for 3 nights in our February 2027 snapshot (2 adults) — <a href="/blog/maldives-budget-guesthouses-cheapest-resorts/">prices by island</a>.')
    if 2 <= i <= 10:
        best = i in (2, 3, 4, 8, 9, 10)
        parts.append(f'Surf: inside the season Visit Maldives gives (mid-February to November){"; one of its best-conditions months (March–May, September–November)" if best else ""} — <a href="/blog/maldives-surf-breaks-by-break/">every break, by break</a>.')
    elif i == 1:
        parts.append('Surf: Visit Maldives dates the season from mid-February — <a href="/blog/maldives-surf-breaks-by-break/">breaks and seasons</a>.')
    else:
        parts.append('Surf: outside the season Visit Maldives gives (mid-February to November); southern-atoll camps such as Ayada call mid-November to mid-February their low season with smaller, beginner-friendly waves — <a href="/blog/maldives-surf-breaks-by-break/#season">details</a>.')
    return '<div class="wrap"><div class="panel" style="margin:0 0 28px" id="mlocal"><h2>🏄 Surf and local islands this month</h2><p>' + " ".join(parts) + ' Local-island rules and the 16 islands compared: <a href="/blog/maldives-local-islands-island-by-island/">island by island</a>.</p></div></div>'
