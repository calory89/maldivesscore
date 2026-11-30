"""Batch 23 guides (ROADMAP 36 airport, 40 solo travellers, 55 glossary).
Facts: travel.json["airport"] (velana.macl.aero, immigration.gov.mv, presidency.gov.mv, visitmaldives.com,
transmaldivian.com, maldivian.aero), glossary.json (visitmaldives.com, gov.mv, MIRA, MMA, CBD national report,
FAO, gov.uk, PADI), facts.json (official resort pages) and data.py (our editorial tags). Checked 30 Nov 2026.
"""
import html, json, os

E = lambda s: html.escape(str(s), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
F = {k: v for k, v in json.load(open(os.path.join(_D, "facts.json"))).items() if not k.startswith("_")}
T = json.load(open(os.path.join(_D, "travel.json")))
AP = T["airport"]["items"]
G = json.load(open(os.path.join(_D, "glossary.json")))["terms"]


def _src(items):
    seen, out = set(), []
    for t, u in items:
        if not u or u in seen: continue
        seen.add(u); out.append(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a>')
    return '<p class="srcs">Sources (checked 30 November 2026): ' + " · ".join(out) + ". Airport services and rules change — check before you travel.</p>"


def _host(u):
    return u.split("/")[2].replace("www.", "")


def _a(r, sub=""): return f'<a href="/resorts/{r["slug"]}/{sub}">{E(r["name"])}</a>'


def _ap(topic):
    return "".join(f'<li>{E(i["fact"])} <a class="fsrc" href="{E(i["src"])}" rel="nofollow noopener" target="_blank">{E(_host(i["src"]))}</a></li>' for i in AP if i["topic"] == topic)


# ---------- 36 Malé & Velana airport ----------
def _airport(R):
    near = sorted([r for r in R if "speedboat" in r["transfer"].lower()], key=lambda r: (r["mins"], -r["score"]))[:10]
    near_li = "".join(f'<li>{_a(r, "getting-there/")} — {E(r["transfer"])}, about {r["mins"]} min, score {r["score"]}</li>' for r in near)
    return f"""<p>Almost every Maldives holiday starts and ends at Velana International Airport, on Hulhulé island next to the capital, Malé. The airport has changed a lot since 2025 — a new international terminal, a renovated domestic terminal and a dedicated seaplane terminal — so older advice online is often wrong. Everything below comes from the airport operator (Maldives Airports Company, MACL), Maldives Immigration, the President's Office and the tourism board, each line linked to its source.</p>
<h2 id="terminals">The terminals: T1, T2 and the Noovilu seaplane terminal</h2><ul class="ticks">{_ap("terminals")}</ul>
<p class="muted">The new terminal's annual capacity is given as 7.5 million passengers by the airport and tourism board and 7 million by the President's Office; we don't repeat either as fact.</p>
<h2 id="arrival">Arriving: visa, IMUGA declaration and immigration</h2><ol>{_ap("arrival")}</ol>
<p>Full entry rules (passport validity, health, what you can't bring): <a href="/blog/maldives-visa-entry-requirements/">Maldives visa &amp; entry requirements</a>.</p>
<h2 id="customs">Customs: alcohol and banned items</h2><ul class="ticks">{_ap("customs")}</ul>
<h2 id="transfer">From the airport to your resort</h2><ul class="ticks">{_ap("transport")}</ul>
<p>Seaplane check-in, the 20 + 5 kg luggage limit and the daylight rule are in our <a href="/blog/maldives-seaplane-guide/">seaplane guide</a>. Short on time? The closest speedboat resorts we score:</p><ul>{near_li}</ul>
<p>All {len(R)} resorts by transfer time: <a href="/data/transfer-times/">transfer-time table</a> · <a href="/blog/maldives-resorts-near-male-airport/">resorts near Malé airport</a>.</p>
<h2 id="late">Landing late? The 15:30 seaplane cut-off</h2><ul class="ticks">{_ap("late-arrival")}</ul>{_ap("hotels") and '<ul class="ticks">' + _ap("hotels") + '</ul>'}
<p>Speedboat resorts near the airport can usually collect you at any hour — check the resort's own transfer rules on its getting-there page before you book a late flight.</p>
<h2 id="lounges">Lounges</h2><ul class="ticks">{_ap("lounges")}</ul>
<p class="muted">The airport's current lounge page lists Vilu, Koveli and Maamahi; an older MACL page also lists Leeli and Neeri. Ask your resort which lounge your transfer includes.</p>
<h2 id="facilities">Facilities: SIM cards, money, medical, luggage</h2><ul class="ticks">{_ap("facilities")}</ul>
<p class="muted">We found no current official page on ATMs or currency exchange inside the new T1, so we don't list them. Resorts settle bills by card.</p>
<h2 id="departure">Flying home: check-in, liquids, transit</h2><ul class="ticks">{_ap("departure")}{_ap("transit")}</ul>
<p>Leave a buffer between your seaplane or speedboat and your international flight: transfers can be delayed by weather (see the <a href="/blog/maldives-seaplane-guide/#weather">seaplane delay rules</a>).</p>
""" + _src([(_host(i["src"]), i["src"]) for i in AP])


# ---------- 40 solo travellers ----------
def _solo(R):
    def tag(t): return [r for r in R if t in r["tags"]]
    social = sorted(tag("social") + tag("young"), key=lambda r: -r["score"])
    social = list({r["slug"]: r for r in social}.values())
    well = sorted(tag("wellness"), key=lambda r: -r["score"])[:8]
    dive = sorted(tag("diving") + tag("house-reef"), key=lambda r: -r["score"])
    dive = list({r["slug"]: r for r in dive}.values())[:10]
    surf = sorted(tag("surf"), key=lambda r: -r["score"])
    short = sorted([r for r in R if r["mins"] <= 30], key=lambda r: -r["score"])[:8]
    value = sorted([r for r in R if r["tier"] <= 3 or "value" in r["tags"]], key=lambda r: -r["score"])[:8]
    adults = [r for r in R if r["adults"]]
    yoga = [(r, F[r["slug"]]["spa_gym"]) for r in R if r["slug"] in F and (F[r["slug"]].get("spa_gym") or {}).get("yoga")][:10]
    li = lambda xs, f=lambda r: "": "".join(f'<li>{_a(r)} — {E(r["atoll"])}, score {r["score"]}{f(r)}</li>' for r in xs)
    yoga_li = "".join(f'<li>{_a(r, "spa-gym/")}: {E(s["yoga"])} <a class="fsrc" href="{E(s.get("src", ""))}" rel="nofollow noopener" target="_blank">source</a></li>' for r, s in yoga)
    return f"""<p>The Maldives is sold as a honeymoon destination, and most resorts price rooms for two. That doesn't make it a bad place to travel alone — the diving, surfing and yoga are as good solo as in a couple, and a small island makes it easy to meet people at the dive centre or the bar. What you have to plan around is cost (you usually pay the full double-room rate), and choosing a resort with enough going on. This guide uses our scores and the resorts' own official pages; we don't quote single supplements because resorts rarely publish them.</p>
<h2 id="cost">The cost question: rooms are priced for two</h2>
<p>Resort rates on Booking.com and most direct sites are per room, not per person, so a solo traveller usually pays the same room rate as a couple — the saving is only on meal plans charged per person, and on the per-guest green tax. Three ways to keep it sensible: travel in May–October, when our <a href="/data/price-seasonality/">dated price snapshot</a> shows rates well below February; pick a <a href="/best/value/">value resort</a>; or stay on a <a href="/blog/maldives-local-islands-guesthouses/">local island guesthouse</a> and day-trip.</p>
<p>The tax maths is the same for everyone: <a href="/blog/maldives-taxes-and-fees-explained/">10% service + 17% T-GST + green tax</a>.</p>
<h2 id="social">Resorts with a social feel</h2><p>Resorts we tag as sociable or with a younger crowd — bars, events and communal activities make meeting people easier:</p><ul>{li(social)}</ul>
<h2 id="dive">Diving and snorkelling solo</h2><p>Dive centres pair solo divers with a buddy or guide, which makes diving the easiest way to have company every day. The best-scoring resorts for diving and house reefs:</p><ul>{li(dive)}</ul><p>More: <a href="/blog/scuba-diving-maldives-guide/">diving guide</a> · <a href="/data/house-reef-ranking/">house reef ranking</a>.</p>
{f'<h2 id="surf">Surf trips</h2><p>Surf resorts run boat trips to the breaks, so you surf with the same group every day:</p><ul>{li(surf)}</ul>' if surf else ''}
<h2 id="wellness">Wellness and yoga retreats</h2><ul>{li(well)}</ul>{f'<p>What the resorts themselves say about yoga (official pages):</p><ul class="ticks">{yoga_li}</ul>' if yoga_li else ''}
<h2 id="short">Short trip? Pick a short transfer</h2><p>Solo trips are often shorter. These top-scoring resorts are 30 minutes or less from the airport:</p><ul>{li(short, lambda r: f", {E(r['transfer'])} ~{r['mins']} min")}</ul>
<h2 id="value">Best value</h2><ul>{li(value)}</ul>
{f'<h2 id="adults">Adults-only</h2><p>No children, and usually a quieter, more social bar:</p><ul>{li(adults)}</ul>' if adults else ''}
<h2 id="safety">Safety and practicalities</h2><ul class="ticks"><li>Resorts are private islands with staff around the clock; on local islands dress modestly and follow local customs (bikinis on designated tourist beaches only).</li><li>Never snorkel channels or the outer reef alone; ask the dive centre about currents first.</li><li>Fill in the free IMUGA traveller declaration within 96 hours before arrival — see our <a href="/blog/maldives-airport-guide/">airport guide</a>.</li><li>Women travelling alone: the resort setting is the simplest option; for local islands, book guesthouses with good recent reviews.</li></ul>
<p>Not sure where to start? Ask the <a href="/expert/?q={E('Best Maldives resort for a solo traveller who dives')}">Maldives Expert</a> or take the 60-second quiz.</p>
""" + _src([(f"{r['name']} spa & yoga", s.get("src", "")) for r, s in yoga] + [("Booking.com price snapshot", "/data/price-seasonality/")])


# ---------- 55 glossary ----------
CAT = [("geography", "Islands, atolls and lagoons"), ("reef", "Reefs and dive sites"), ("travel", "Travel and transfers"), ("money", "Money and taxes"), ("culture", "Language and culture")]


def _glossary(R):
    out = ['<p>Maldivian place names and dive briefings are full of Dhivehi words — <i>thila</i>, <i>kandu</i>, <i>giri</i>, <i>finolhu</i> — and travel bookings add their own jargon: T-GST, green tax, IMUGA. Here is every term you are likely to meet, in plain English, each one checked against an authoritative source (the tourism board, government sites, the Maldives\' national biodiversity report, the FAO, the UK government\'s place-name factfile or PADI).</p>']
    out.append('<p class="chips">' + " ".join(f'<a class="chip" href="#g-{c}">{E(t)}</a>' for c, t in CAT) + '</p>')
    for c, t in CAT:
        terms = sorted([g for g in G if g["category"] == c], key=lambda g: g["term"].lower())
        if not terms: continue
        out.append(f'<h2 id="g-{c}">{E(t)}</h2><dl class="gloss">')
        for g in terms:
            alt = f' <span class="muted">({E(g["alt"])})</span>' if g.get("alt") else ""
            tid = "t-" + "".join(ch if ch.isalnum() else "-" for ch in g["term"].lower()).strip("-")[:40]
            out.append(f'<dt id="{E(tid)}">{E(g["term"])}{alt}</dt><dd>{E(g["def"])} <a class="fsrc" href="{E(g["src"])}" rel="nofollow noopener" target="_blank">{E(_host(g["src"]))}</a></dd>')
        out.append('</dl>')
    out.append('<p>See these words in use: <a href="/blog/scuba-diving-maldives-guide/">diving guide</a> (thilas and kandus), <a href="/atolls/">atoll guides</a>, <a href="/blog/maldives-taxes-and-fees-explained/">taxes and fees</a>, <a href="/blog/maldives-local-islands-guesthouses/">local islands</a>.</p>')
    return "".join(out) + _src([(_host(g["src"]), g["src"]) for g in G])


POSTS = [
    dict(slug="maldives-airport-guide", cat="Planning", date="2026-11-30",
         title="Malé Velana airport guide: new terminal, IMUGA, lounges, transfers and late arrivals",
         desc="Velana International Airport explained from official sources: T1, T2 and the Noovilu seaplane terminal, IMUGA, customs, lounges, SIM cards, ferry to Malé and the 15:30 seaplane cut-off.",
         body=_airport,
         faq=[("Which terminal does my seaplane leave from?", "Seaplanes use the Noovilu Seaplane Terminal on the airport island; you check in after immigration and are taken there by bus or resort vehicle."),
              ("Do I need to fill in a form before flying to the Maldives?", "Yes. Every traveller, children included, must submit a free Traveller Declaration on the official IMUGA portal within 96 hours before arrival."),
              ("Can I bring duty-free alcohol into the Maldives?", "No. Alcohol bought on board or in duty-free en route is confiscated on arrival; resorts serve alcohol."),
              ("How do I get from the airport to Malé?", "By the airport ferry (about every 15 minutes, 05:30 to midnight) or by bus or taxi across the Sinamalé Bridge."),
              ("What if I land after the last seaplane?", "Trans Maldivian Airways flies only in daylight and asks guests to land by 15:30; later arrivals stay a night in Malé or Hulhumalé, or choose a speedboat resort.")]),
    dict(slug="maldives-for-solo-travellers", cat="Planning", date="2026-11-30",
         title="Maldives for solo travellers: social resorts, diving, surf, yoga and keeping the cost down",
         desc="Travelling to the Maldives alone: which resorts feel social, the best solo diving, surf and yoga resorts, short transfers, value picks and why rooms are priced for two.",
         body=_solo,
         faq=[("Is the Maldives good for solo travellers?", "Yes, if you plan around cost and choose a resort with diving, surfing, yoga or a social bar; small islands make it easy to meet people."),
              ("Do solo travellers pay less at Maldives resorts?", "Usually not much: room rates are per room, so you pay the double rate; you save only on per-person meal plans and the per-guest green tax."),
              ("What is the cheapest way to see the Maldives alone?", "Travel May–October and stay in a local-island guesthouse or a value resort; our dated price snapshot shows the seasonal difference.")]),
    dict(slug="maldives-glossary", cat="Planning", date="2026-11-30",
         title="Maldives glossary: thila, kandu, giri, faru, atoll names, T-GST and more explained",
         desc="Every Maldives word you'll meet — Dhivehi reef and island terms (thila, kandu, giri, finolhu), atoll names, transfers, taxes and culture — each checked against an official source.",
         body=_glossary,
         faq=[("What is a thila in the Maldives?", "A coral pinnacle rising from the atoll floor that stays submerged, its top usually 12–14 m down — a classic dive site (PADI)."),
              ("What is a kandu?", "A channel through the atoll rim between the ocean and the inner atoll, with strong currents that make drift dives (PADI)."),
              ("What does 'fushi' or 'dhoo' mean in island names?", "Both are Dhivehi words for island, which is why so many island and resort names end in them."),
              ("What is a finolhu?", "A natural sandbank: a bare, unvegetated island of sand.")]),
]

for _p in POSTS:
    _p["takeaways"] = [a for q, a in _p["faq"]]
