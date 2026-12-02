"""Per-resort sub-pages (30-nov-2026, Carlos: "cada hotel tiene que tener dentro muchísimas páginas").
Every resort gets 13 deep pages on top of its main review. All facts come from details.json (verified by the
batches), booking_details.json (Booking.com connector: coordinates, check-in/out, child & pet policies, facilities)
and our own scores. Nothing is invented: when a fact is missing, the page says so.
Usage from build.py: import hotelpages; hotelpages.build_all(sys.modules[__name__])
"""
import html, json, math, re, os
import factpages as FP
import prices as PR

BD = json.load(open("booking_details.json")) if os.path.exists("booking_details.json") else {}
TV = json.load(open("trivago.json")) if os.path.exists("trivago.json") else {}
MLE = (4.1918, 73.5291)  # Velana International Airport

MIN_WORDS = 600  # sub-page indexing threshold (ROADMAP, 30-nov audit)
STATS = []
EXTRA = []  # 2-dec: extra sub-page builders fn(r, shell) -> url (videos.py)
HOOKS = {}  # Batch 29: sub-page slug -> [fn(r, B) -> html] appended to the page body
PAGES = [  # slug, tab label, emoji
    ("villas", "Villas", "🏝️"), ("restaurants", "Restaurants", "🍽️"), ("spa-gym", "Spa & gym", "💆"),
    ("kids", "Kids & families", "👨‍👩‍👧"), ("snorkelling-diving", "Reef & diving", "🐠"),
    ("getting-there", "Getting there", "🛩️"), ("best-time", "Best time", "🗓️"), ("photos", "Photos", "📷"),
    ("facilities", "Facilities & policies", "✅"), ("reviews", "Scores & reviews", "⭐"),
    ("location", "Location & map", "📍"), ("alternatives", "Alternatives", "🔁"), ("faq", "FAQ", "❓"),
]
FAC_GROUPS = [
    ("Wellness & fitness", r"spa|massage|sauna|steam|hammam|fitness|yoga|gym|aerobic|personal trainer|hot tub|jacuzzi|body |facial|beauty|manicure|pedicure|hair|wax|make-up|light therapy|foot bath|wellness"),
    ("Food & drink", r"restaurant|bar\b|room service|breakfast|wine|snack|coffee|barbecue|bbq|meal|buffet|minibar|special diet|packed lunch|fruits|grocery|minimarket|happy hour|cooking class"),
    ("Water & activities", r"diving|snorkel|windsurf|canoe|fishing|water sport|pool|beach|tennis|badminton|billiard|table tennis|darts|karaoke|cycling|bike|golf|water park|water slide|sun lounger|umbrella|horse|walking tour|movie|live music|entertainment|games room|board games|nightclub|dj|bingo|mini golf|sport"),
    ("Kids", r"kid|child|baby|babysit|stroller|playground|play area|family rooms"),
    ("Services", r"airport|shuttle|front desk|concierge|laundry|dry cleaning|ironing|luggage|currency|tour desk|business|meeting|fax|express check|private check|safety deposit|wifi|internet|daily housekeeping|trouser|lockers|barber|chapel|invoice|atm"),
    ("Accessibility", r"wheelchair|disabled|grab rail|lower bathroom|raised toilet|emergency cord|accessible"),
    ("Safety & security", r"security|cctv|smoke alarm|fire extinguisher|key card|key access|first aid|health care"),
]
SKIP = re.compile(r"coronavirus|disinfect|physical distancing|sanitiz|sanitis|face mask|thermometer|safety protocols|sealed after cleaning|screens or physical|shared stationery|process in place to check health|delivered food is securely|cleaning services|takeaway containers|professional cleaning|cashless|contactless|non-smoking|smoking area|air conditioning|allergy-free|soundproof|heating|terrace|garden|outdoor furniture|picnic|fireplace", re.I)


def km(a, b):
    R = 6371; la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    d = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(d))


def coords(r):
    b = BD.get(r["slug"]) or {}
    c = ((b.get("location") or {}).get("coordinates")) or {}
    if c.get("latitude"): return (c["latitude"], c["longitude"])
    t = TV.get(r["slug"])
    return (t["lat"], t["lng"]) if t and t.get("lat") else None


def fac_groups(r):
    fs = [f for f in ((BD.get(r["slug"]) or {}).get("facilities") or []) if not SKIP.search(f)]
    seen, out = set(), []
    for name, rx in FAC_GROUPS:
        items = [f for f in fs if f not in seen and re.search(rx, f, re.I)]
        seen |= set(items)
        if items: out.append((name, items))
    rest = [f for f in fs if f not in seen]
    if rest: out.append(("Other", rest))
    return out


def has_fac(r, rx):
    return any(re.search(rx, f, re.I) for f in ((BD.get(r["slug"]) or {}).get("facilities") or []))


def policies(r):
    b = BD.get(r["slug"]) or {}
    t = b.get("checkin_checkout_times") or {}
    p = b.get("policies") or {}
    ci = (t.get("checkin_from") or "")[:5] or None
    co = (t.get("checkout_to") or "")[:5] or None
    pets = ((p.get("pets") or {}).get("allowed"))
    beds = []
    for x in p.get("cots_and_extra_beds") or []:
        a = x.get("age") or {}
        kind = {"cot": "Cot", "extra_bed": "Extra bed", "existing_bed": "Using existing beds"}.get(x.get("type"), (x.get("type") or "").replace("_", " ").capitalize())
        cost = "free" if not x.get("price") else ("charged per night" if x.get("mode") == "per_night" else "charged")
        beds.append(f"{kind}: ages {a.get('from', 0)}–{a.get('to', '?')}, {cost}")
    return dict(ci=ci, co=co, pets=pets, age=p.get("minimum_checkin_age"), minage=p.get("minimum_guest_age"), beds=beds)


# Batch 24 (ROADMAP 52 + 42): resort-specific diver-safety and marine-season panel on every reef & diving page.
# Hyperbaric sites as listed by the Ministry of Tourism (safety.json); coordinates are approximate island centres,
# so distances are rounded straight-line figures, labelled as such.
_LI = json.load(open("local_islands_geo.json"))["islands"] if os.path.exists("local_islands_geo.json") else {}
LOCAL_ISLANDS = [(n, (v["lat"], v["lng"]), v) for n, v in _LI.items()]  # Batch 33: local islands with guest houses (Booking listing coordinates)
CHAMBERS = [("Bandos Maldives (North Malé)", (4.271, 73.492)), ("ADK Hospital, Malé", (4.175, 73.509)),
            ("Kuramathi Maldives (Rasdhoo)", (4.259, 72.984)), ("Kuredu Island Resort (Lhaviyani)", (5.544, 73.462)),
            ("Kandima Maldives (Dhaalu)", (2.996, 72.936))]
ATOLL_SEA = {"Baa": "Baa is home to Hanifaru Bay, a protected area where hundreds of mantas gather to feed in the south-west monsoon (about May–November); scuba diving is banned there and snorkelling is only allowed with certified guides, with a cap of 80 snorkellers at a time.",
             "South Ari": "South Ari's Marine Protected Area has whale sharks all year, with the highest numbers from August to November according to the Maldives Whale Shark Research Programme; the code of conduct is no touching and at least 3 m from the body.",
             "Raa": "In Raa, mantas are on the west side (e.g. Sola Corner) in the north-east season, December–April, and on the east side (e.g. Kottefaru, Vandhoo) in the south-west season, May–November.",
             "North Malé": "In North Malé, Lankan Manta Point is a dive site from May to November, and Rasfari North is used by snorkellers from December to April.",
             "North Ari": "Rasdhoo, at the top of Ari, is known for early-morning scalloped hammerhead sightings, best January–April (possible, not guaranteed); the channel is an advanced, strong-current dive."}


def resort_map(r, c, B, RESORTS):
    "Batch 28 (ROADMAP 25): local map around the resort: resorts we score, the airport and hyperbaric sites, drawn from coordinates"
    E = B.E
    others = sorted(((x, km(c, coords(x))) for x in RESORTS if x is not r and coords(x)), key=lambda t: t[1])
    R = max(12.0, min(60.0, (others[3][1] if len(others) > 3 else 30) * 1.15))
    W, H = 600, 420
    dla = (R * 0.7) / 111.0; dlo = R / (111.0 * math.cos(math.radians(c[0])))
    def xy(p): return ((p[1] - (c[1] - dlo)) / (2 * dlo) * W, ((c[0] + dla) - p[0]) / (2 * dla) * H)
    def inside(p): x, y = xy(p); return 8 <= x <= W - 8 and 8 <= y <= H - 8
    g = ""
    for k in (0.25, 0.5, 0.75): g += f'<circle class="rmring" cx="{W/2}" cy="{H/2}" r="{W/2*k:.0f}"/>'
    g += f'<text class="rmscale" x="{W/2 + W/2*0.5 + 4:.0f}" y="{H/2 - 4}">{R*0.5:.0f} km</text>'
    shown = []
    for x, d in others:
        p = coords(x)
        if not inside(p): continue
        px, py = xy(p); shown.append((x, d))
        g += f'<a href="/resorts/{x["slug"]}/location/" class="rmo"><circle cx="{px:.1f}" cy="{py:.1f}" r="9"/><text x="{px + (13 if px < W * 0.58 else -13):.1f}" y="{py + 6:.1f}" text-anchor="{"start" if px < W * 0.58 else "end"}">{E(x["name"][:24])}</text><title>{E(x["name"])}: {d:.0f} km, {x["score"]}/100</title></a>'
    for n, p in CHAMBERS:
        if inside(p):
            px, py = xy(p); g += f'<g class="rmch"><path d="M{px - 6:.1f} {py:.1f}h12M{px:.1f} {py - 6:.1f}v12"/><text x="{px + (9 if px < W * 0.58 else -9):.1f}" y="{py + 18:.1f}" text-anchor="{"start" if px < W * 0.58 else "end"}">Hyperbaric: {E(n.split(" (")[0])}</text></g>'
    for n, p, _v in LOCAL_ISLANDS:
        if inside(p):
            px, py = xy(p); g += f'<g class="rmli"><polygon points="{px:.1f},{py - 7:.1f} {px + 7:.1f},{py:.1f} {px:.1f},{py + 7:.1f} {px - 7:.1f},{py:.1f}"/><text x="{px + (10 if px < W * 0.58 else -10):.1f}" y="{py - 8:.1f}" text-anchor="{"start" if px < W * 0.58 else "end"}">Local island: {E(n)}</text></g>'
    da = km(c, MLE)
    if inside(MLE):
        px, py = xy(MLE); g += f'<g class="rmap"><rect x="{px - 6:.1f}" y="{py - 6:.1f}" width="12" height="12" rx="2"/><text x="{px + (10 if px < W * 0.58 else -10):.1f}" y="{py + 5:.1f}" text-anchor="{"start" if px < W * 0.58 else "end"}">Velana airport (MLE)</text></g>'
    else:
        ang = math.atan2(-(MLE[0] - c[0]) / dla, (MLE[1] - c[1]) / dlo)
        ex, ey = W / 2 + math.cos(ang) * (W / 2 - 60), H / 2 + math.sin(ang) * (H / 2 - 30)
        g += f'<text class="rmapt" x="{ex:.0f}" y="{ey:.0f}" text-anchor="middle">→ Malé airport {da:.0f} km</text>'
    g += f'<g class="rmme"><circle cx="{W/2}" cy="{H/2}" r="10"/><text x="{W/2}" y="{H/2 + 32}" text-anchor="middle">{E(r["name"])}</text></g>'
    svg = f'<figure class="rmap"><svg viewBox="0 0 {W} {H}" role="group" aria-label="Local map around {E(r["name"])}: nearby resorts, local islands, airport and hyperbaric sites"><rect width="{W}" height="{H}" rx="16" class="rmsea"/>{g}</svg><figcaption>Straight-line distances from listing coordinates; rings every {R*0.25:.0f} km. Tap a resort to see its own map.</figcaption></figure>'
    ch = sorted((km(c, p), n) for n, p in CHAMBERS)[0]
    near_txt = ", ".join(f"{x['name']} ({d:.0f} km, {x['score']}/100)" for x, d in others[:4])
    txt = (f'<p>{E(r["name"])} sits about <b>{da:.0f} km</b> in a straight line from Velana International Airport in {E(r["atoll"])} Atoll'
           f'{", which is why the transfer is by " + E(r["transfer"].lower()) + " (about " + str(r["mins"]) + " minutes)" if r.get("transfer") else ""}. '
           f'The closest resorts we score are {E(near_txt)}. '
           f'{len(shown)} of them fall inside this map, which covers roughly {2*R:.0f} × {1.4*R:.0f} km of ocean and reef. '
           f'The nearest hyperbaric treatment site on the Ministry of Tourism list is {E(ch[1])}, about {max(5, int(round(ch[0] / 5.0)) * 5)} km away.</p>')
    li = sorted((km(c, p), n, v) for n, p, v in LOCAL_ISLANDS)
    if li and li[0][0] <= 60:
        close = [t for t in li if t[0] <= 60][:3]
        txt += (f'<p><b>Local islands nearby.</b> The closest inhabited local island with a cluster of guest houses we track is '
                f'<a href="{close[0][2]["guide"]}">{E(close[0][1])}</a> ({E(close[0][2]["atoll"])}), about {close[0][0]:.0f} km away'
                + (", then " + ", ".join(f"{E(n)} ({d:.0f} km)" for d, n, v in close[1:]) if len(close) > 1 else "")
                + '. Local islands follow Maldivian law (no alcohol, modest dress away from the designated bikini beach), and many resorts sell half-day visits; ask yours. Positions are approximate (centre of the island\'s Booking.com guest-house listings).</p>')
    return f'<div class="panel" id="localmap"><h2>Map: what is around {E(r["name"])}</h2>{txt}{svg}<p class="muted">Compare them all on the <a href="/map/?a={B.aslug(r["atoll"])}">resort finder map</a>.</p></div>'


FX28 = json.load(open("facts.json")) if os.path.exists("facts.json") else {}


def alt_compare(r, x, B):
    "Batch 28: one resort-specific paragraph — when to pick x instead of r, from scores and official facts only"
    E = B.E; L = B.LABELS
    up = sorted(((x["s"][k] - r["s"][k], k) for k in B.WEIGHTS if x["s"][k] > r["s"][k]), reverse=True)
    dn = sorted(((r["s"][k] - x["s"][k], k) for k in B.WEIGHTS if r["s"][k] > x["s"][k]), reverse=True)
    t = [f'<b><a href="/resorts/{x["slug"]}/">{E(x["name"])}</a></b> ({x["score"]}/100, {E(x["atoll"])} Atoll, {B.TIER_TXT[x["tier"]].lower()}).']
    if up: t.append("It scores higher on " + ", ".join(f"{L[k].lower()} ({x['s'][k]} vs {r['s'][k]})" for _, k in up[:3]) + ".")
    if dn: t.append(f"{E(r['name'])} keeps the edge on " + ", ".join(f"{L[k].lower()} ({r['s'][k]} vs {x['s'][k]})" for _, k in dn[:3]) + ".")
    if x["transfer"] != r["transfer"] or abs(x["mins"] - r["mins"]) >= 15:
        t.append(f"Transfer: {E(x['transfer'].lower())} of about {x['mins']} min, against {E(r['transfer'].lower())} of about {r['mins']} min.")
    fa, fb = FX28.get(x["slug"]) or {}, FX28.get(r["slug"]) or {}
    va, vb = (fa.get("totals") or {}).get("villas"), (fb.get("totals") or {}).get("villas")
    if isinstance(va, int) and isinstance(vb, int) and va != vb: t.append(f"Size: {va} villas against {vb}, per the resorts' official pages.")
    ra, rb = len(fa.get("restaurants") or []), len(fb.get("restaurants") or [])
    if ra and rb and ra != rb: t.append(f"Dining: {ra} official restaurants and bars against {rb}.")
    if bool(x["adults"]) != bool(r["adults"]): t.append("It is adults-only." if x["adults"] else f"It welcomes children, unlike {E(r['name'])}.")
    ka, kb = (fa.get("kids_club") or {}).get("name") if isinstance(fa.get("kids_club"), dict) else None, (fb.get("kids_club") or {}).get("name") if isinstance(fb.get("kids_club"), dict) else None
    if ka and not kb and not r["adults"]: t.append(f"It has an official kids' club ({E(ka)}).")
    ga, gb = B.bkd(x), B.bkd(r)
    if ga and gb and abs(ga["score"] - gb["score"]) >= 0.2: t.append(f"Booking.com guests rate it {ga['score']:.1f}/10 against {gb['score']:.1f}.")
    return "<li>" + " ".join(t) + "</li>"


def diver_safety(r, c):
    near = ""
    if c:
        d = sorted((km(c, xy), n) for n, xy in CHAMBERS)[:2]
        near = "<li>Nearest hyperbaric treatment sites on the Ministry of Tourism list: " + " and ".join(f"{n} (about {max(5, int(round(k / 5.0)) * 5)} km in a straight line)" for k, n in d) + ". Ask the dive centre how they would get you there.</li>"
    sea = ATOLL_SEA.get(r["atoll"], "")
    return (f'<div class="panel"><h2>Diving safely from {html.escape(r["name"])}</h2><ul class="ticks">{near}'
            '<li>Maldives recreational diving rules: maximum 30 m, no decompression dives, no solo diving, a 3-minute safety stop at 5 m, and no diving within 12 hours of a flight.</li>'
            '<li>Shark fishing is banned nationwide (since 2010) and all rays are protected (since 2014).</li>'
            + (f'<li>{html.escape(sea)}</li>' if sea else '') +
            '</ul><p class="muted">From the Ministry of Tourism, the 2003 diving regulation and research sources — see our <a href="/blog/maldives-health-safety/#chambers">health &amp; safety guide</a> and <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a>. Distances are approximate.</p></div>')


def build_all(B):
    E = B.E; RESORTS = B.RESORTS
    nearest_cache = {}

    def near(r, n=6):
        if r["slug"] in nearest_cache: return nearest_cache[r["slug"]][:n]
        c = coords(r)
        lst = sorted(((x, km(c, coords(x))) for x in RESORTS if x is not r and c and coords(x)), key=lambda t: t[1]) if c else []
        nearest_cache[r["slug"]] = lst
        return lst[:n]

    def hero_img(r):
        h = B.img(r, 0, "shero", eager=True)
        if h: return h
        t = TV.get(r["slug"])
        if t: return f'<img class="shero" src="{t["photo"]}" alt="{E(r["name"])}, Maldives — photo via trivago" width="400" height="267" loading="eager" decoding="async" referrerpolicy="no-referrer">'
        return f'<span class="shero">{B.art(r["slug"], True, 200)}</span>'

    def credit(r):
        if B.photo(r, 0): return "Photo: Booking.com"
        if TV.get(r["slug"]): return "Photo: trivago"
        return "Illustration"

    def tabs(r, cur):
        base = f"/resorts/{r['slug']}/"
        t = [f'<a href="{base}"{" aria-current=page" if cur is None else ""}>Overview</a>'] + [f'<a href="{base}{s}/"{" aria-current=page" if cur == s else ""}>{e} {l}</a>' for s, l, e in PAGES]
        return f'<nav class="rtabs" aria-label="{E(r["name"])} pages">{"".join(t)}</nav>'

    def cta(r, where, txt="Check prices & availability"):
        return f'<a class="btn btn-primary" href="{B.aff(r, where)}" rel="nofollow sponsored noopener" target="_blank">{txt}</a>'

    def shell(r, s, title, desc, h1, body, faq=None, extra_ld=None):
        path = f"/resorts/{r['slug']}/{s}/"
        body = body + "".join(h(r, B) for h in HOOKS.get(s, []))
        lab = dict((a, b) for a, b, _ in PAGES)[s]
        ld = [B.crumbs_ld([("Home", "/"), ("Resorts", "/#resorts"), (r["name"], f"/resorts/{r['slug']}/"), (lab, path)])]
        if faq: ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faq]})
        if extra_ld: ld += extra_ld
        og = B.photo(r, 0) or (TV.get(r["slug"]) or {}).get("photo")
        faqh = ('<div class="panel faq" id="faq"><h2>Questions about this</h2>' + "".join(f"<details><summary>{E(q)}</summary><p>{a}</p></details>" for q, a in faq) + '</div>') if faq else ""
        sticky = f'<div class="mbar"><div><b>{E(r["name"])}</b><span>Score {r["score"]}/100 · {B.TIER[r["tier"]]}</span></div><a class="btn btn-primary" href="{B.aff(r, "sub-" + s + "-bar")}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div>'
        words = len(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.sub(r"<!--nc-->.*?<!--/nc-->", " ", body + faqh, flags=re.S))).split())  # shared (non resort-specific) blocks don't count
        thin = words < MIN_WORDS  # 30-nov audit: thin template pages stay out of the index until they earn it
        STATS.append((path, words))
        html = B.head(title, desc, path, "".join(B.ldtag(x) for x in ld), og=og, robots="noindex,follow" if thin else "index,follow,max-image-preview:large,max-snippet:-1") + f'''
<section class="dhero shero-wrap"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / <a href="/resorts/{r['slug']}/">{E(r['name'])}</a> / {E(lab)}</div>
<div class="shgrid"><div><span class="pill">#{r['rank']} of {len(RESORTS)} · {E(r['atoll'])} Atoll · {r['score']}/100</span><h1 style="font-size:clamp(30px,4.6vw,52px);margin:12px 0 10px">{h1}</h1><p style="opacity:.88;max-width:640px;margin:0 0 16px">{E(desc)}</p>{cta(r, "sub-" + s + "-hero")} <a class="btn btn-ghost" href="/resorts/{r['slug']}/">Full review</a></div>
<figure class="shfig">{hero_img(r)}<figcaption>{credit(r)}</figcaption></figure></div></div></section>
<div class="wrap">{tabs(r, s)}<div class="sbody">{body}{faqh}
<div class="panel scta"><h2>Ready to compare dates?</h2><p>See live prices and every villa for {E(r['name'])}. We may earn a commission — it never changes a score.</p>{cta(r, "sub-" + s + "-end")}</div>
<p class="muted" style="font-size:13px">Last checked {B.TODAY}. Facts from official resort sources and Booking.com listing data; scores are MaldivesScore editorial ratings. Spotted an error? <a href="/corrections/">Tell us</a>.</p></div></div>{sticky}''' + B.foot()
        B.write(path, html)
        return None if thin else path

    urls = []
    for r in RESORTS:
        d = r["d"]; n = E(r["name"]); pol = policies(r); c = coords(r); nb = near(r)
        ul = lambda xs: '<ul class="ticks">' + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul>"

        # 1 villas
        vs = d.get("villas") or []; wv = B.water_villas(r)
        body = (f'<div class="panel"><h2>Every villa category at {n}</h2>'
                + (f'<p><b>{d["villa_count"]} villas</b> in total across {len(vs)} categories.</p>' if d.get("villa_count") else f'<p>{len(vs)} villa categories, by their official names:</p>' if vs else '<p>We could not confirm the villa list from official sources yet.</p>')
                + ('<table class="cmptable"><thead><tr><th scope="col">#</th><th scope="col">Villa category</th><th scope="col">Setting</th></tr></thead><tbody>' + "".join(f'<tr><td>{i+1}</td><th scope="row">{E(v)}</th><td>{"Overwater / lagoon" if v in wv else "Beach or island"}</td></tr>' for i, v in enumerate(vs)) + '</tbody></table>' if vs else "")
                + f'<p class="muted">Villas score: <b>{r["s"]["villas"]}/10</b> (size, privacy, pools and design).</p></div>' + FP.villas(r)
                + f'<div class="panel"><h2>Overwater or beach?</h2><p>{n} has <b>{len(wv)}</b> overwater or lagoon categor{"y" if len(wv)==1 else "ies"} and <b>{len(vs)-len(wv)}</b> on the beach or island.'
                + (" Overwater villas give you the lagoon from your deck; beach villas usually give more space and easy shade." if vs else "") + f' Read <a href="/blog/maldives-villa-types-explained/">villa types explained</a>, the <a href="/blog/maldives-overwater-villa-guide/">overwater villa guide</a> and <a href="/best/overwater/">the best overwater villas</a>.</p></div>'
                + f'<div class="panel"><h2>How it compares on villas</h2>{B.rank_table(sorted([r] + [x for x, _ in nb[:4]], key=lambda x: -x["s"]["villas"]), "villas", where="sub-villas-table")}</div>')
        faq = [(f"How many villa types does {r['name']} have?", f"{len(vs)} categories on the official list." if vs else "We could not confirm it yet."),
               (f"Does {r['name']} have overwater villas?", f"Yes — {', '.join(wv)}." if wv else "Not on the official list we checked.")]
        urls.append(shell(r, "villas", f"{r['name']} Villas: Every Room Type Compared ({B.YEAR})", f"All {len(vs) or ''} villa categories at {r['name']}, overwater vs beach, and how its villas score against nearby resorts.".replace("All  ", "All "), f"{n}: villas &amp; room types", body, faq))

        # 2 restaurants
        rs = d.get("restaurants") or []
        ai = B.AI_PLANS.get(r["slug"])
        body = (f'<div class="panel"><h2>Restaurants & bars at {n}</h2><p>{E(r["dining"])}</p>'
                + ('<table class="cmptable"><thead><tr><th scope="col">Venue</th><th scope="col">Cuisine / style</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row">{E(x["name"])}</th><td>{E(x.get("style") or "")}</td></tr>' for x in rs) + '</tbody></table>' if rs else '<p>We could not confirm the venue list from official sources yet.</p>')
                + f'<p class="muted">Dining score: <b>{r["s"]["dining"]}/10</b>. {len(rs)} venues confirmed.</p></div>' + FP.restaurants(r) + FP.couples(r)
                + (f'<div class="panel"><h2>🍹 All-inclusive plan</h2><p><b>{E(ai["plan"])}</b></p>{ul(ai["inc"])}<p><a href="{ai["src"]}" rel="nofollow noopener" target="_blank">Resort source</a> · <a href="/blog/all-inclusive-maldives-resorts-guide/">How plans compare</a></p></div>' if ai else "")
                + (f'<div class="panel"><h2>🌊 Undersea dining</h2><p>{n} is one of the resorts in our <a href="/blog/underwater-maldives-undersea-restaurants-spas/">undersea restaurants &amp; spas guide</a>.</p></div>' if r["slug"] in B.UNDER else "")
                + f'<div class="panel"><h2>Food compared with nearby resorts</h2>{B.rank_table(sorted([r] + [x for x, _ in nb[:4]], key=lambda x: -x["s"]["dining"]), "dining", where="sub-dining-table")}<p><a href="/best/food/">Best Maldives resorts for food lovers →</a></p></div>')
        faq = [(f"How many restaurants does {r['name']} have?", f"{len(rs)} confirmed restaurants and bars: " + ", ".join(x["name"] for x in rs) + "." if rs else "Not confirmed yet."),
               (f"Is {r['name']} all-inclusive?", f"It offers {ai['plan']}." if ai else ("All-inclusive is one of its main plans." if "all-inclusive" in r["tags"] else "Not as its main concept; meal plans vary by booking — check the rate you choose."))]
        urls.append(shell(r, "restaurants", f"{r['name']} Restaurants & Bars: Full List ({B.YEAR})", f"Every restaurant and bar at {r['name']} with cuisine, all-inclusive details and how its food compares nearby.", f"{n}: restaurants &amp; bars", body, faq))

        # 3 spa-gym
        wel = [f for g, items in fac_groups(r) if g == "Wellness & fitness" for f in items]
        body = (f'<div class="panel"><h2>Spa, gym & wellness</h2><p>{E(d.get("spa_gym") or "")} {E(r["gym"])}</p><p class="muted">Gym & wellness score: <b>{r["s"]["fitness"]}/10</b>.</p></div>' + FP.spa(r)
                + (f'<div class="panel"><h2>Wellness facilities listed</h2><div class="vtags">{"".join(f"<span>{E(x)}</span>" for x in wel)}</div><p class="muted">From the resort&#39;s Booking.com listing.</p></div>' if wel else "")
                + f'<div class="panel"><h2>Gym & wellness compared</h2>{B.rank_table(sorted([r] + [x for x, _ in nb[:4]], key=lambda x: -x["s"]["fitness"]), "fitness", where="sub-gym-table")}<p><a href="/best/gym-wellness/">Best Maldives resorts for gym &amp; wellness →</a> · <a href="/blog/maldives-wellness-yoga-retreats/">Spa &amp; yoga at every resort (official facts)</a></p></div>')
        faq = [(f"Does {r['name']} have a gym?", "Yes — " + E(r["gym"]) if has_fac(r, "fitness") or "gym" in r["gym"].lower() else E(r["gym"])),
               (f"Does {r['name']} offer yoga?", "Yes, yoga classes are listed." if has_fac(r, "yoga") else "Yoga is not on the listing we checked — ask the resort."),
               (f"Is there a sauna or steam room at {r['name']}?", "Yes: " + ", ".join(x for x in wel if re.search("sauna|steam|hammam", x, re.I)) + "." if any(re.search("sauna|steam|hammam", x, re.I) for x in wel) else "Not on the listing we checked.")]
        urls.append(shell(r, "spa-gym", f"{r['name']} Spa, Gym & Yoga ({B.YEAR})", f"The spa, gym, yoga and wellness facilities at {r['name']}, with our fitness score and nearby alternatives.", f"{n}: spa, gym &amp; wellness", body, faq))

        # 4 kids
        kc = d.get("kids_club"); kidf = [f for g, items in fac_groups(r) if g == "Kids" for f in items]
        body = (f'<div class="panel"><h2>Families at {n}</h2><p><b>Kids&#39; club:</b> {E(kc) if kc else ("Adults-only resort." if r["adults"] else "Not confirmed from official sources.")}</p><p><b>Family score:</b> {r["s"]["family"]}/10. <b>Best for:</b> {E(r["best"])}. <b>Skip if:</b> {E(r["notfor"])}.</p></div>' + FP.kids(r)
                + (f'<div class="panel"><h2>Child policies & beds</h2>{ul(pol["beds"])}<p class="muted">Minimum check-in age: {pol["age"] or "not stated"}. From the Booking.com listing — prices for extra beds vary by villa and season.</p></div>' if pol["beds"] else "")
                + (f'<div class="panel"><h2>Kids&#39; facilities listed</h2><div class="vtags">{"".join(f"<span>{E(x)}</span>" for x in kidf)}</div></div>' if kidf else "")
                + f'<div class="panel"><h2>Family score compared</h2>{B.rank_table(sorted([r] + [x for x, _ in nb[:4]], key=lambda x: -x["s"]["family"]), "family", where="sub-kids-table")}<p><a href="/best/families/">Best family resorts</a> · <a href="/blog/maldives-with-a-baby-or-toddler/">With a baby or toddler</a> · <a href="/blog/maldives-with-kids/">Maldives with kids guide</a></p></div>')
        if c:  # Batch 42: family neighbours — kids' clubs and family scores at the five nearest resorts
            _nb = near(r, 5)
            _kc = lambda x: (x["d"].get("kids_club") or ("Adults only" if x["adults"] else "—"))
            _rows = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/kids/">{E(x["name"])}</a></th><td>{dk:.0f} km</td><td>{x["s"]["family"]}/10</td><td>{E(_kc(x)[:110])}</td></tr>' for x, dk in _nb)
            _bf = max(_nb, key=lambda t: (t[0]["s"]["family"], -t[1])) if _nb else None
            body += (f'<div class="panel" id="family-neighbours"><h2>Family options near {n}</h2><p>{n} scores <b>{r["s"]["family"]}/10</b> for families in our method. '
                     + (f'The best-rated family resort among its five nearest neighbours is {E(_bf[0]["name"])} ({_bf[0]["s"]["family"]}/10, about {_bf[1]:.0f} km away)' + ('.' if _bf[0]["s"]["family"] > r["s"]["family"] else f', so {n} matches or beats everything close by.') if _bf else '')
                     + '</p><div class="tblwrap"><table class="cmptable"><thead><tr><th scope="col">Nearby resort</th><th scope="col">Distance</th><th scope="col">Family score</th><th scope="col">Kids&#39; club</th></tr></thead><tbody>' + _rows + '</tbody></table></div></div>')
        body += FP.family_plan(r)  # Batch 43
        faq = [(f"Is {r['name']} good for families?", f"Family score {r['s']['family']}/10. " + (E(kc) if kc else "")), (f"Is {r['name']} adults-only?", "Yes." if r["adults"] else "No, children are welcome.")]
        urls.append(shell(r, "kids", f"{r['name']} with Kids: Kids' Club, Beds & Family Score ({B.YEAR})", f"Kids' club, child bed policies, family facilities and our family score for {r['name']}.", f"{n} with kids", body, faq))

        # 5 reef & diving
        hr = d.get("house_reef")
        body = (f'<div class="panel"><h2>House reef</h2><p>{E(hr) if hr else "We could not confirm house-reef details from official sources — ask the resort about snorkelling trips."}</p>{B.resort_water(r)}<p class="muted">Reef & snorkel score: <b>{r["s"]["reef"]}/10</b>.</p></div>' + FP.reef(r)
                + f'<div class="panel"><h2>Dive sites in {E(r["atoll"])} Atoll</h2>{B.dive_sites_table([r["atoll"]], "Named dive sites in " + E(r["atoll"]))}</div>'
                + f'<div class="panel"><h2>Water conditions by month</h2>{B.month_strip(r)}</div>'
                + f'<div class="panel"><h2>Reefs compared nearby</h2>{B.rank_table(sorted([r] + [x for x, _ in nb[:4]], key=lambda x: -x["s"]["reef"]), "reef", where="sub-reef-table")}<p><a href="/best/snorkelling/">Best for snorkelling</a> · <a href="/best/diving/">Best for diving</a> · <a href="/blog/scuba-diving-maldives-guide/">Diving guide</a> · <a href="/blog/maldives-marine-life-calendar/">Marine-life calendar</a> · <a href="/blog/maldives-liveaboard-guide/">Liveaboards</a></p></div>'
                + diver_safety(r, c))
        faq = [(f"Does {r['name']} have a house reef?", E(hr) if hr else "Not confirmed."), (f"Can you dive at {r['name']}?", "Yes, diving is on the facilities list." if has_fac(r, "diving") else "Diving is not on the listing we checked.")]
        if c:  # Batch 28: reef neighbours — resort-specific comparison from our reef scores, distances and official dive-centre facts
            _nb = near(r, 5)
            def _dc(x):
                dc = (FX28.get(x["slug"]) or {}).get("dive_centre") or {}
                return (dc.get("operator") or "") + (f" ({dc['affiliation']})" if dc.get("affiliation") else "") if isinstance(dc, dict) else ""
            _rows = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/snorkelling-diving/">{E(x["name"])}</a></th><td>{dk:.0f} km</td><td>{x["s"]["reef"]}/10</td><td>{E(_dc(x)) or "—"}</td></tr>' for x, dk in _nb)
            _best = max(_nb, key=lambda t: (t[0]["s"]["reef"], -t[1])) if _nb else None
            _me = _dc(r)
            body += (f'<div class="panel" id="reef-neighbours"><h2>How {n}&#39;s reef compares with its neighbours</h2><p>{n} scores <b>{r["s"]["reef"]}/10</b> for its house reef in our method'
                     + (f', and its official dive centre is {E(_me)}' if _me else '') + '. '
                     + (f'Among the five nearest resorts we score, the best-rated reef is at {E(_best[0]["name"])} ({_best[0]["s"]["reef"]}/10, about {_best[1]:.0f} km away)' + ('' if _best[0]["s"]["reef"] > r["s"]["reef"] else f', so {n} matches or beats everything close by') + '. ' if _best else '')
                     + f'Distances are straight lines between listing coordinates; dive centres are named from each resort&#39;s official pages where we have them.</p>'
                     + f'<div class="tblwrap"><table class="cmptable"><thead><tr><th scope="col">Nearby resort</th><th scope="col">Distance</th><th scope="col">Reef score</th><th scope="col">Official dive centre</th></tr></thead><tbody>{_rows}</tbody></table></div></div>')
        urls.append(shell(r, "snorkelling-diving", f"{r['name']} House Reef, Snorkelling & Diving ({B.YEAR})", f"House reef, snorkelling, nearby dive sites and the best months for marine life at {r['name']}.", f"{n}: reef, snorkelling &amp; diving", body, faq))

        # 6 getting there
        ok, why = B.late_ok(r); dist = km(c, MLE) if c else None
        body = (f'<div class="panel"><h2>From Malé to {n}</h2><dl class="kv"><dt>Transfer</dt><dd>{E(r["transfer"])}</dd><dt>Time</dt><dd>~{r["mins"]} min</dd>'
                + (f'<dt>Straight-line distance</dt><dd>{dist:.0f} km from Velana International Airport</dd>' if dist else "")
                + f'<dt>Late arrivals</dt><dd>{"Usually fine" if ok else "Plan ahead"}</dd></dl><p>{E(B.transfer_txt(r))}</p>' + ('' if 'daylight' in B.transfer_txt(r) else f'<p>{E(why)}</p>')
                + (ul(r["extra"]) if r.get("extra") else "") + '</div>' + FP.timeline(r) + FP.transfer(r)
                + f'<div class="panel"><h2>Seaplane or speedboat?</h2><p>Read our <a href="/blog/seaplane-vs-speedboat/">seaplane vs speedboat guide</a>, the <a href="/blog/maldives-seaplane-guide/">seaplane rules (luggage, daylight, check-in)</a>, the <a href="/blog/maldives-airport-guide/">Velana airport guide</a>, the <a href="/blog/maldives-packing-list/">packing list</a> and the <a href="/best/no-seaplane/">best resorts with no seaplane</a>.</p></div>')
        if c:  # Batch 42: transfer neighbours — the five nearest resorts we score, with their official transfer type and time
            _nb = near(r, 5)
            _rows = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/getting-there/">{E(x["name"])}</a></th><td>{dk:.0f} km</td><td>{E(x["transfer"])}</td><td>~{x["mins"]} min</td></tr>' for x, dk in _nb)
            _fast = min(_nb, key=lambda t: t[0]["mins"]) if _nb else None
            _same = sum(1 for x, _ in _nb if x["transfer"] == r["transfer"])
            body += (f'<div class="panel" id="transfer-neighbours"><h2>Transfers at the resorts closest to {n}</h2><p>{n} is reached by {E(r["transfer"].lower())} in about {r["mins"]} minutes. '
                     + (f'{_same} of its five nearest neighbours use the same kind of transfer. ' if _nb else '')
                     + (f'The quickest of them is {E(_fast[0]["name"])} (~{_fast[0]["mins"]} min by {E(_fast[0]["transfer"].lower())}, about {_fast[1]:.0f} km away)' + (f', so if a short arrival matters more than this resort&#39;s strengths, compare the two.' if _fast[0]["mins"] < r["mins"] else f', and {n} is as quick or quicker.') if _fast else '')
                     + '</p><div class="tblwrap"><table class="cmptable"><thead><tr><th scope="col">Nearby resort</th><th scope="col">Distance</th><th scope="col">Transfer</th><th scope="col">Time</th></tr></thead><tbody>' + _rows + '</tbody></table></div><p class="muted">Distances are straight lines between listing coordinates; transfer times are as published by each resort and vary with weather and seaplane routing.</p></div>')
        faq = [(f"How long is the transfer to {r['name']}?", f"About {r['mins']} minutes by {r['transfer'].lower()}."), (f"Can I arrive at night at {r['name']}?", E(why))]
        urls.append(shell(r, "getting-there", f"How to Get to {r['name']}: Transfer Time & Tips", f"Transfer type, time and distance from Malé airport to {r['name']}, plus late-arrival rules.", f"Getting to {n}", body, faq))

        # 7 best time
        body = (f'<div class="panel"><h2>Best months for {n}</h2>{B.month_strip(r)}<p>{E(B.best_months(r))}</p><p>Its best months on our month rankings: {B.rmonths_html(r)}.</p></div>'
                + '<div class="panel"><h2>Month by month</h2><table class="cmptable"><thead><tr><th scope="col">Month</th><th scope="col">Season</th><th scope="col">Prices</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row"><a href="{B.murl(i)}">{m[0]}</a></th><td>{E(m[1])}</td><td>{E(m[2])}</td></tr>' for i, m in enumerate(B.MONTHS)) + '</tbody></table></div>' + PR.table(r, B.aff))
        urls.append(shell(r, "best-time", f"Best Time to Visit {r['name']}: Month by Month", f"Weather, prices and marine life month by month for a stay at {r['name']} in {r['atoll']} Atoll.", f"Best time to visit {n}", body, [(f"When is the best time to visit {r['name']}?", E(B.best_months(r)))]))

        # 8 photos
        ph = (B.BK.get(r["slug"]) or {}).get("photos") or []
        if ph:
            g = "".join(f'<figure><img src="{p}" alt="{n}, Maldives — photo {i+1} of {len(ph)} (Booking.com)" width="500" height="334" loading="{"eager" if i < 2 else "lazy"}" decoding="async" referrerpolicy="no-referrer" {B.lba(r, i, "sub-photos-lightbox")}><figcaption>Photo {i+1} · Booking.com</figcaption></figure>' for i, p in enumerate(ph))
            body = f'<div class="panel"><h2>{len(ph)} photos of {n}</h2><div class="pgrid lbset">{g}</div><p class="muted">Tap a photo to enlarge. More photos and every villa on Booking.com: {cta(r, "sub-photos-more", "See all photos & prices")}</p></div>'
        elif TV.get(r["slug"]):
            body = f'<div class="panel"><h2>Photo of {n}</h2><div class="pgrid"><figure><img src="{TV[r["slug"]]["photo"]}" alt="{n}, Maldives — photo via trivago" width="400" height="267" loading="eager" decoding="async" referrerpolicy="no-referrer"><figcaption>Photo · trivago</figcaption></figure></div><p class="muted">{n} is not listed on Booking.com, so we only have this one licensed photo. {cta(r, "sub-photos-more", "Search availability")}</p></div>'
        else:
            body = f'<div class="panel"><h2>Photos</h2><p>We have no licensed photo of {n} yet — we never borrow photos from elsewhere.</p>{cta(r, "sub-photos-more", "Search availability")}</div>'
        _ild = [{"@context": "https://schema.org", "@type": "ImageObject", "contentUrl": u, "url": u, "creditText": "Booking.com", "copyrightNotice": "Photo supplied via Booking.com (affiliate content)", "caption": f"{r['name']}, Maldives — photo {i+1} of {len(ph)}"} for i, u in enumerate(ph)]  # Batch 25: ROADMAP 86
        urls.append(shell(r, "photos", f"{r['name']} Photos: Villas, Beach & Restaurants", f"Real photos of {r['name']} in the Maldives — villas, beach, pools and restaurants.", f"{n}: photos", body, None, _ild or None))

        # 9 facilities & policies
        groups = fac_groups(r)
        fh = "".join(f'<div class="panel"><h2>{E(gname)}</h2><div class="vtags">{"".join(f"<span>{E(x)}</span>" for x in items)}</div></div>' for gname, items in groups)
        prow = [("Check-in from", pol["ci"]), ("Check-out by", pol["co"]), ("Minimum check-in age", pol["age"]), ("Pets", {"no": "Not allowed", "yes": "Allowed", "upon_request": "On request"}.get(pol["pets"], pol["pets"]) if pol["pets"] else None)]
        ptab = '<dl class="kv">' + "".join(f"<dt>{a}</dt><dd>{E(str(b))}</dd>" for a, b in prow if b) + '</dl>'
        body = (FP.glance(r) + FP.sustain(r) + f'<div class="panel"><h2>Key policies</h2>{ptab if any(b for _, b in prow) else "<p>Policies not available from Booking.com for this resort — check with the resort.</p>"}'
                + (ul(pol["beds"]) if pol["beds"] else "") + '</div>' + (fh or '<div class="panel"><p>No facilities list available for this resort yet.</p></div>')
                + '<p class="muted">Facilities and policies from the resort&#39;s Booking.com listing; they can change — confirm before booking.</p>')
        nf = sum(len(i) for _, i in groups)
        faq = [(f"What time is check-in at {r['name']}?", f"From {pol['ci']}." if pol["ci"] else "Not stated."), (f"What time is check-out at {r['name']}?", f"By {pol['co']}." if pol["co"] else "Not stated."), (f"Are pets allowed at {r['name']}?", "No." if pol["pets"] == "no" else "Check with the resort.")]
        urls.append(shell(r, "facilities", f"{r['name']} Facilities, Check-in Time & Policies", f"{nf} facilities at {r['name']} grouped by type, plus check-in, check-out, child and pet policies.", f"{n}: facilities &amp; policies", body, faq))

        # 10 reviews
        body = (f'<div class="panel"><h2>MaldivesScore: {r["score"]}/100</h2>{B.bars(r, True)}<p>Rank <b>#{r["rank"]}</b> of {len(RESORTS)}. <a href="/methodology/">How we score</a>.</p></div>'
                + B.guest_panel(r).replace(' id="guests"', "") + __import__("reviewthemes").panel(r, B.bkd(r))
                + (f'<div class="panel"><h2>trivago guest rating</h2><p><b>{TV[r["slug"]]["score"]}/10</b> from {TV[r["slug"]]["reviews"]:,} reviews aggregated by trivago.</p></div>' if TV.get(r["slug"]) and not B.bkd(r) else "")
                + f'<div class="panel"><h2>Pros & cons</h2><div class="pc"><div><h3>👍 Pros</h3>{ul(d.get("pros") or [r["best"]])}</div><div><h3>👎 Cons</h3>{ul(d.get("cons") or [r["notfor"]])}</div></div></div>')
        urls.append(shell(r, "reviews", f"{r['name']} Review Scores: Our Rating vs Guest Reviews", f"Our {r['score']}/100 score broken down, guest review scores and the pros and cons of {r['name']}.", f"{n}: scores &amp; reviews", body))

        # 11 location
        if c:
            bb = f"{c[1]-0.06:.4f}%2C{c[0]-0.04:.4f}%2C{c[1]+0.06:.4f}%2C{c[0]+0.04:.4f}"
            mapf = f'<iframe class="osm" title="Map of {n}" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox={bb}&amp;layer=mapnik&amp;marker={c[0]:.5f}%2C{c[1]:.5f}"></iframe><p class="muted"><a href="https://www.openstreetmap.org/?mlat={c[0]:.5f}&amp;mlon={c[1]:.5f}#map=12/{c[0]:.4f}/{c[1]:.4f}" rel="nofollow noopener" target="_blank">Open larger map</a> · GPS {c[0]:.4f}, {c[1]:.4f}</p>'
            nrows = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/">{E(x["name"])}</a></th><td>{dk:.0f} km</td><td>{x["score"]}/100</td><td>{E(x["atoll"])}</td></tr>' for x, dk in nb)
            body = (f'<div class="panel"><h2>Where {n} is</h2>{mapf}{B.loc_extra(r)}</div>' + resort_map(r, c, B, RESORTS)
                    + f'<div class="panel"><h2>Nearest resorts we score</h2><div class="tblwrap"><table class="cmptable"><thead><tr><th scope="col">Resort</th><th scope="col">Distance</th><th scope="col">Score</th><th scope="col">Atoll</th></tr></thead><tbody>{nrows}</tbody></table></div></div>')
        else:
            body = f'<div class="panel"><h2>Where {n} is</h2>{B.loc_extra(r)}</div>'
        import guides25 as _G25  # Batch 25: administrative atoll facts; shared text, excluded from the word count
        body += "<!--nc-->" + _G25.atoll_panel(r["atoll"]) + "<!--/nc-->"
        geo = [{"@context": "https://schema.org", "@type": "Hotel", "name": r["name"], "url": f"{B.SITE}/resorts/{r['slug']}/", "geo": {"@type": "GeoCoordinates", "latitude": c[0], "longitude": c[1]} if c else None, "address": {"@type": "PostalAddress", "addressRegion": f"{r['atoll']} Atoll", "addressCountry": "MV"}}]
        urls.append(shell(r, "location", f"Where is {r['name']}? Map, Atoll & Nearby Resorts", f"Map and GPS location of {r['name']} in {r['atoll']} Atoll, distance from Malé and the nearest resorts.", f"Where is {n}?", body, None, geo))

        # 12 alternatives
        riv = B.rivals3(r) if hasattr(B, "rivals3") else ""
        same = [x for x in B.alist(r["atoll"]) if x is not r][:6]
        tier = sorted([x for x in RESORTS if x is not r and x["tier"] == r["tier"]], key=lambda x: -x["score"])[:6]
        vsl = [(k, a, b) for k, (a, b) in B.vs_pairs().items() if r in (a, b)]
        body = (f'<div class="panel"><h2>Closest rivals</h2>{riv if isinstance(riv, str) else ""}{B.rival_panel(r).replace(" id=\"rival\"", "")}</div>'
                + (f'<div class="panel"><h2>Other {E(r["atoll"])} resorts</h2><div class="minis">{"".join(B.mini(x, "sub-alt-atoll") for x in same)}</div></div>' if same else "")
                + f'<div class="panel"><h2>Same price level ({B.TIER_TXT[r["tier"]]})</h2><div class="minis">{"".join(B.mini(x, "sub-alt-tier") for x in tier)}</div></div>'
                + (f'<div class="panel"><h2>Head-to-head comparisons</h2><ul class="ticks">{"".join(f"<li><a href=/vs/{k}/>{E(a["name"])} vs {E(b["name"])}</a></li>" for k, a, b in vsl)}</ul></div>' if vsl else ""))
        _alts, _s2 = [], {r["slug"]}
        for x in B.nearest3(r) + same[:2] + tier[:2]:
            if x["slug"] not in _s2: _s2.add(x["slug"]); _alts.append(x)
        body += f'<div class="panel" id="pick-instead"><h2>When to pick an alternative instead of {n}</h2><p>Each line compares {n} ({r["score"]}/100) with one alternative, using our sub-scores out of 10 and the resorts&#39; official facts.</p><ul class="ticks">{"".join(alt_compare(r, x, B) for x in _alts[:6])}</ul></div>'
        _seen = set(); pc = PR.compare([x for x in [r] + tier + same if not (x['slug'] in _seen or _seen.add(x['slug']))][:9])
        if pc: body += f'<div class="panel" id="price-compare"><h2>{n} vs similar resorts: dated Booking.com prices</h2><p>The same three stays priced on the same day, so the rows are directly comparable.</p>{pc}</div>'
        urls.append(shell(r, "alternatives", f"Alternatives to {r['name']}: Similar Maldives Resorts", f"Resorts similar to {r['name']} — closest rivals, same atoll, same price level and head-to-head comparisons.", f"Alternatives to {n}", body))

        # 13 FAQ (the big one)
        rsn = d.get("restaurants") or []
        big = [
            (f"Is {r['name']} worth it?", f"It scores {r['score']}/100 on MaldivesScore (#{r['rank']} of {len(RESORTS)}). {E(r['why'])}"),
            (f"Where is {r['name']}?", f"In {E(r['atoll'])} Atoll, Maldives" + (f", about {km(c, MLE):.0f} km from Malé airport." if c else ".")),
            (f"How do I get to {r['name']}?", E(B.transfer_txt(r))),
            (f"How long is the transfer?", f"About {r['mins']} minutes by {r['transfer'].lower()}."),
            (f"Can I arrive late at night?", E(B.late_ok(r)[1])),
            (f"What time is check-in and check-out?", (f"Check-in from {pol['ci']}" if pol["ci"] else "Check-in not stated") + (f", check-out by {pol['co']}." if pol["co"] else ".")),
            (f"How many villa types are there?", f"{len(vs)}: {', '.join(vs)}." if vs else "Not confirmed yet."),
            (f"Does it have overwater villas?", f"Yes: {', '.join(wv)}." if wv else "Not on the official list we checked."),
            (f"How many restaurants are there?", f"{len(rsn)}: {', '.join(x['name'] for x in rsn)}." if rsn else "Not confirmed yet."),
            (f"Is there a kids' club?", E(kc) if kc else ("No — it is adults-only." if r["adults"] else "Not confirmed.")),
            (f"Is it adults-only?", "Yes." if r["adults"] else "No."),
            (f"Is there a house reef?", E(hr) if hr else "Not confirmed."),
            (f"Is there a gym?", E(r["gym"])),
            (f"Is there a spa?", E(d.get("spa_gym") or ("Yes, a spa is listed." if has_fac(r, "spa") else "Not confirmed."))),
            (f"When is the best time to go?", E(B.best_months(r))),
            (f"How expensive is it?", f"{B.TIER_TXT[r['tier']]} ({B.TIER[r['tier']]}). Our value score: {r['s']['value']}/10. Prices change daily — check live rates."),
            (f"What do guests say?", E(B.bkline_txt(r)) if B.bkd(r) else (f"{TV[r['slug']]['score']}/10 from {TV[r['slug']]['reviews']:,} reviews on trivago." if TV.get(r["slug"]) else "No independent guest score available.")),
            (f"Are pets allowed?", "No." if pol["pets"] == "no" else "Check with the resort."),
            (f"What is the minimum check-in age?", f"{pol['age']}." if pol["age"] else "Not stated."),
            (f"Who is it best for?", E(r["best"])),
            (f"Who should skip it?", E(r["notfor"])),
            *FP.faq(r),
            (f"What are the closest alternatives?", ", ".join(f'<a href="/resorts/{x["slug"]}/">{E(x["name"])}</a>' for x in B.nearest3(r)) + "."),
        ]
        body = f'<div class="panel"><h2>{len(big)} answers about {n}</h2><p class="muted">Short, factual answers. Each one links to the page with the detail.</p><div class="tocs">' + " · ".join(f'<a href="/resorts/{r["slug"]}/{s}/">{e} {l}</a>' for s, l, e in PAGES if s != "faq") + '</div></div>'
        urls.append(shell(r, "faq", f"{r['name']} FAQ: {len(big)} Questions Answered ({B.YEAR})", f"Everything people ask about {r['name']}: transfer, check-in, villas, restaurants, kids' club, house reef, gym, best months and price.", f"{n}: frequently asked questions", body, big))
        for fn in EXTRA: urls.append(fn(r, shell))
    return [u for u in urls if u]


TAB_CSS = '''
/* per-resort sub-pages (hotelpages.py) */
.rtabs{display:flex;gap:6px;overflow-x:auto;padding:14px 0 6px;margin-top:-26px;position:relative;z-index:3;scrollbar-width:thin}
.rtabs a{flex:none;background:#fff;border:1px solid var(--line);border-radius:999px;padding:8px 14px;font-size:14px;font-weight:600;text-decoration:none;white-space:nowrap}
.rtabs a[aria-current]{background:var(--navy);color:#fff;border-color:var(--navy)}
.shgrid{display:grid;grid-template-columns:1.3fr 1fr;gap:28px;align-items:center}
@media(max-width:820px){.shgrid{grid-template-columns:1fr}}
.shfig{margin:0;border-radius:18px;overflow:hidden;position:relative;aspect-ratio:3/2;background:#cfe9ea}
.shfig img,.shfig .shero,.shfig svg{width:100%;height:100%;object-fit:cover;display:block}
.shfig figcaption{position:absolute;right:10px;bottom:8px;font-size:11px;background:rgba(0,0,0,.5);color:#fff;padding:2px 8px;border-radius:999px}
.sbody{padding:22px 0 40px;max-width:980px}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.pgrid figure{margin:0}.pgrid img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:12px;cursor:zoom-in}.pgrid figcaption{font-size:12px;color:var(--muted)}
.osm{width:100%;height:380px;border:0;border-radius:14px}
.tocs a{white-space:nowrap}
.scta{background:linear-gradient(135deg,#062a3d,#0f6f80);color:#fff}.scta h2{color:#fff}
'''
