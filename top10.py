# Top 10 lists by facility (2-dec, Carlos: "secciones de mejor gym top 10, mejores pistas de tenis top 10,
# mejor diving top 10, mejores restaurantes top 10, etc."). Eligibility comes only from verifiable data:
# Booking.com facility lists (booking_details.json), official resort pages (wellness.json, details.json)
# and our editorial sub-scores. Nothing is invented: a resort only qualifies if the facility is listed.
import re
import hotelpages as HP

def W(B, r): return B.WELL.get(r["slug"], {}) if hasattr(B, "WELL") else {}

LISTS = [
    dict(slug="gym", emoji="🏋️", title="Best gyms in the Maldives", short="Gym",
         desc="The 10 Maldives resorts with the best gyms: equipment, trainers and classes, from official resort information.",
         need=r"Fitness centre|Fitness$", key=lambda B, r: r["s"]["fitness"] * 3 + r["s"]["service"] + (3 if W(B, r).get("gym") else 0) + (1 if HP.has_fac(r, "Fitness classes") else 0) + r["score"] / 50,
         why=lambda B, r: W(B, r).get("gym") or r["gym"],
         crit="We rank by our fitness sub-score, the gym details each resort publishes, and whether fitness classes are on offer."),
    dict(slug="tennis", emoji="🎾", title="Best Maldives resorts with tennis courts", short="Tennis",
         desc="The 10 best Maldives resorts with a tennis court on the island, checked against Booking.com facility lists and resort pages.",
         need=r"^Tennis court", key=lambda B, r: r["score"] / 10 + r["s"]["fitness"] * 2 + (3 if re.search("tennis|padel", (W(B, r).get("sports") or ""), re.I) else 0) + (1 if HP.has_fac(r, "Tennis equipment") else 0),
         why=lambda B, r: (W(B, r).get("sports") if re.search("tennis|padel", (W(B, r).get("sports") or ""), re.I) else "Tennis court on the island" + (", equipment available" if HP.has_fac(r, "Tennis equipment") else "") + " (Booking.com facility list)."),
         crit="Only resorts whose Booking.com listing includes a tennis court qualify. Then we rank by overall score and fitness sub-score, with a bonus when the resort publishes its tennis or padel offer."),
    dict(slug="diving", emoji="🤿", title="Best diving resorts in the Maldives", short="Diving",
         desc="The 10 best Maldives resorts for diving: house reefs, dive centres and access to manta and whale shark sites.",
         need=r"^Diving$", key=lambda B, r: r["s"]["reef"] * 3 + (6 if set(r["tags"]) & {"diving", "marine", "manta", "whale-shark"} else 0) + (4 if r["atoll"] in ("Baa", "South Ari") else 0) + r["score"] / 20,
         why=lambda B, r: r["d"].get("house_reef") or r["highlight"],
         crit="On-site diving (Booking.com facility list) is required. We rank by reef sub-score, marine-life tags and atoll (Baa for mantas, South Ari for whale sharks)."),
    dict(slug="restaurants", emoji="🍽️", title="Best Maldives resorts for restaurants", short="Restaurants",
         desc="The 10 Maldives resorts with the best restaurants: number of venues, signature dining and chef-led concepts.",
         need=r"^Restaurant", key=lambda B, r: r["s"]["dining"] * 3 + min(len(r["d"].get("restaurants") or []), 12) / 2 + r["s"]["service"],
         why=lambda B, r: (f'{len(r["d"]["restaurants"])} venues incl. ' + ", ".join(x["name"] for x in r["d"]["restaurants"][:4]) + ".") if r["d"].get("restaurants") else r["dining"],
         crit="We rank by our dining sub-score and the number of distinct restaurants and bars each resort lists on its official site."),
    dict(slug="spa", emoji="💆", title="Best spas in the Maldives", short="Spa",
         desc="The 10 best resort spas in the Maldives: overwater pavilions, signature therapies and wellness programmes.",
         need=r"Spa & wellness|Spa facilities", key=lambda B, r: r["s"]["fitness"] * 2 + r["s"]["service"] * 2 + len(W(B, r).get("spa_features") or []) + (3 if W(B, r).get("programmes") else 0),
         why=lambda B, r: W(B, r).get("spa") or r["gym"],
         crit="We rank by wellness and service sub-scores, the spa facilities each resort publishes and whether it runs wellness programmes."),
    dict(slug="yoga", emoji="🧘", title="Best Maldives resorts for yoga", short="Yoga",
         desc="The 10 best Maldives resorts for yoga: daily classes, pavilions over the lagoon and retreats.",
         need=r"Yoga classes", key=lambda B, r: r["s"]["fitness"] * 3 + (4 if W(B, r).get("yoga") else 0) + (2 if W(B, r).get("programmes") else 0) + r["score"] / 50,
         why=lambda B, r: W(B, r).get("yoga") or "Yoga classes on offer (Booking.com facility list).",
         crit="Yoga classes must be listed by the resort on Booking.com. We rank by fitness sub-score and the yoga programme the resort publishes."),
    dict(slug="kids-clubs", emoji="🧒", title="Best kids' clubs in the Maldives", short="Kids' clubs",
         desc="The 10 best Maldives resorts with a kids' club: ages, hours and family facilities.",
         need=r"Kids' club", key=lambda B, r: r["s"]["family"] * 3 + r["s"]["service"] + r["s"]["value"] + (2 if HP.has_fac(r, "Kids' pool") else 0),
         why=lambda B, r: (r["d"].get("kids_club") + ".") if r["d"].get("kids_club") else "Kids' club on site (Booking.com facility list).",
         crit="A kids' club must be listed. Adults-only resorts are excluded. We rank by family, service and value sub-scores, plus a kids' pool."),
    dict(slug="snorkelling", emoji="🐠", title="Best house reefs for snorkelling", short="Snorkelling",
         desc="The 10 Maldives resorts with the best house reefs you can snorkel straight from the beach.",
         need=r"Snorkelling", key=lambda B, r: r["s"]["reef"] * 3 + r["s"]["value"],
         why=lambda B, r: r["d"].get("house_reef") or r["highlight"],
         crit="We rank by our reef sub-score (house-reef quality and access) with value as a tie-breaker."),
    dict(slug="water-sports", emoji="🏄", title="Best Maldives resorts for water sports", short="Water sports",
         desc="The 10 best Maldives resorts for water sports: windsurfing, canoeing, kayaks and more on site.",
         need=r"Water sport facilities", key=lambda B, r: sum(2 for x in ("Windsurfing", "Canoeing") if HP.has_fac(r, x)) + (3 if "surf" in r["tags"] else 0) + r["s"]["reef"] + r["score"] / 20,
         why=lambda B, r: "On site: " + ", ".join(x for x in ("Diving", "Snorkelling", "Windsurfing", "Canoeing") if HP.has_fac(r, x)) + " (Booking.com facility list)." + (" Surf breaks nearby." if "surf" in r["tags"] else ""),
         crit="Water sport facilities must be listed on Booking.com. We count windsurfing and canoeing on site, add surf access and the reef sub-score."),
    dict(slug="pools", emoji="🏊", title="Best pools in the Maldives", short="Pools",
         desc="The 10 Maldives resorts with the best pools: infinity pools, pool bars and private villa pools.",
         need=r"pool", key=lambda B, r: sum(2 for x in ("Infinity pool", "Pool bar", "Pool with view", "Kids' pool") if HP.has_fac(r, x)) + r["s"]["villas"] * 2 + r["score"] / 20,
         why=lambda B, r: "Pools: " + ", ".join(x.lower() for x in ("Infinity pool", "Pool bar", "Pool with view", "Kids' pool", "Plunge pool") if HP.has_fac(r, x)) + " (Booking.com facility list).",
         crit="We count the pool types each resort lists on Booking.com (infinity, pool bar, sea view, kids' pool) and add the villa sub-score, since many villas have private pools."),
]


def build(B):
    import json
    try: B.WELL = json.load(open("wellness.json"))
    except Exception: B.WELL = {}
    E = B.E; urls = []; B.T10POS = {}
    made = []
    for L in LISTS:
        pool = [r for r in B.RESORTS if HP.has_fac(r, L["need"]) and not (L["slug"] == "kids-clubs" and r["adults"])]
        top = sorted(pool, key=lambda r: L["key"](B, r), reverse=True)[:10]
        if len(top) < 5: continue
        made.append((L, top, len(pool)))
        for i, r in enumerate(top): B.T10POS.setdefault(r["slug"], []).append((L, i + 1))  # used by /partners/ dashboards
        path = f"/top10/{L['slug']}/"
        items = "".join(f'''<li class="t10"><div class="t10n">{i+1}</div>{B.img(r, 0, "t10i", eager=(i < 2))}<div class="t10b"><h2><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a></h2>
<p class="muted">{E(r["atoll"])} Atoll · {E(r["transfer"])} ~{r["mins"]} min · MaldivesScore {r["score"]}/100{(" · Booking.com " + format(B.bkd(r)["score"], ".1f")) if B.bkd(r) else ""}</p>
<p>{E(L["why"](B, r))}</p>
<p><a class="btn btn-primary sm" href="{B.aff(r, "top10-" + L["slug"])}" rel="nofollow sponsored noopener" target="_blank">Check prices</a> <a class="btn btn-ghost sm" href="/resorts/{r["slug"]}/">Full review</a></p></div></li>''' for i, r in enumerate(top))
        others = "".join(f'<a class="chip" href="/top10/{x["slug"]}/">{x["emoji"]} {E(x["short"])}</a>' for x in LISTS if x is not L)
        faq = [(f"Which Maldives resort is number one for {L['short'].lower()}?", f"{top[0]['name']} tops our {L['short'].lower()} list. {L['why'](B, top[0])}"),
               ("How is this top 10 made?", L["crit"] + f" {len(pool)} of the {len(B.RESORTS)} resorts we rank qualified. Facility data comes from each resort's Booking.com listing and official website; scores are MaldivesScore editorial scores."),
               ("Are these lists paid?", "No. Resorts cannot pay to be listed or ranked. We may earn a commission when you book through our links, which never changes a ranking.")]
        ld = [B.crumbs_ld([("Home", "/"), ("Top 10", "/top10/"), (L["short"], path)]),
              {"@context": "https://schema.org", "@type": "ItemList", "name": L["title"], "itemListOrder": "https://schema.org/ItemListOrderDescending", "numberOfItems": len(top),
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{B.SITE}/resorts/{r['slug']}/", "name": r["name"]} for i, r in enumerate(top)]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
        html = B.head(f"{L['title']} {B.YEAR}: Top 10 Resorts Ranked", L["desc"], path, "".join(B.ldtag(x) for x in ld)) + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/top10/">Top 10</a> / {E(L["short"])}</div>
<h1 style="font-size:clamp(30px,5vw,52px);margin:10px 0 8px">{L["emoji"]} {E(L["title"])} — top 10 for {B.YEAR}</h1>
<p style="opacity:.9;max-width:720px;margin:0">{E(L["desc"])} {len(pool)} of the {len(B.RESORTS)} resorts we rank qualify.</p></div></section>
<div class="wrap" style="margin:22px auto 40px"><div class="panel"><h2 style="margin-top:0">How we chose them</h2><p>{E(L["crit"])}</p><p class="muted">Last checked {B.TODAY}. Facilities from each resort's Booking.com listing and official website.</p></div>
<ol class="t10l">{items}</ol>
<div class="panel"><h2>Ask the Maldives Expert</h2><p>Need a resort with a great {E(L["short"].lower())} and a short transfer, or one that suits kids? <a href="/expert/?q={B.Q("Best resort for " + L["short"].lower() + " with a short transfer")}">Ask the free Maldives Expert</a>.</p></div>
<div class="panel faq"><h2>FAQ</h2>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)}</div>
<div class="panel"><h2>More top 10 lists</h2><div class="chips">{others}</div></div></div>''' + B.foot()
        B.write(path, html); urls.append(path)
    hub = "".join(f'<a class="t10c panel" href="/top10/{L["slug"]}/">{B.img(top[0], 0, "t10hi")}<div><b>{L["emoji"]} {E(L["short"])}</b><span class="muted">#1 {E(top[0]["name"])} · {n} qualify</span></div></a>' for L, top, n in made)
    ld = [B.crumbs_ld([("Home", "/"), ("Top 10", "/top10/")])]
    html = B.head(f"Maldives Top 10 Lists {B.YEAR}: Best Gyms, Tennis, Diving, Restaurants & Spas", "Top 10 Maldives resorts for gyms, tennis courts, diving, restaurants, spas, yoga, kids' clubs, snorkelling, water sports and pools — from verified facility data.", "/top10/", "".join(B.ldtag(x) for x in ld)) + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Top 10</div><h1 style="font-size:clamp(30px,5vw,52px);margin:10px 0 8px">Maldives top 10 lists</h1>
<p style="opacity:.9;max-width:720px;margin:0">The 10 best resorts for each thing you care about — gym, tennis, diving, restaurants, spa and more. Only resorts whose listing confirms the facility can qualify.</p></div></section>
<div class="wrap" style="margin:22px auto 40px"><div class="t10grid">{hub}</div></div>''' + B.foot()
    B.write("/top10/", html); urls.insert(0, "/top10/")
    return urls


CSS = r"""
/* Top 10 lists (2-dec) */
.t10l{list-style:none;padding:0;margin:18px 0;display:grid;gap:14px}
.t10{display:grid;grid-template-columns:44px 220px 1fr;gap:14px;align-items:start;background:#fff;border:1px solid #dbe8ec;border-radius:16px;padding:12px}
.t10n{font:700 28px Fraunces,serif;color:#0a7d72;text-align:center;padding-top:6px}
.t10i{width:220px;height:150px;object-fit:cover;border-radius:12px;display:block}
.t10b h2{margin:0 0 4px;font-size:20px}.t10b p{margin:4px 0}
.t10grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}
.t10c{display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit;padding:0;overflow:hidden}
.t10c div{padding:0 14px 14px;display:flex;flex-direction:column;gap:4px}.t10c b{font-size:18px}
.t10hi{width:100%;height:150px;object-fit:cover;display:block}
@media(max-width:640px){.t10{grid-template-columns:36px 1fr}.t10i{grid-column:1/-1;width:100%;height:180px;order:-1}.t10b{grid-column:1/-1}}
"""
