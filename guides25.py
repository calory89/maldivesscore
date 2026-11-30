"""Batch 25 guides (ROADMAP 41 weather by month, 49 Maldives vs other islands, 50 climate change & reef health,
54 all 20 atolls). Facts: climate.json (WMO 1991-2020 normals via NOAA NCEI, WMO WWIS, NOAA Coral Reef Watch,
Visit Maldives, EPA/MoFA monsoon notes, IPCC, NOAA, IUCN, UNESCO, World Bank, MMRI, UNFCCC NDCs),
atolls.json (Maldives Bureau of Statistics census 2022 tables, Ministry of Tourism data via MBS, atollsofmaldives.gov.mv,
Visit Maldives, UNESCO), compare.json (tourism boards, immigration and revenue authorities). Checked 30 Nov 2026.
"""
import html, json, os

E = lambda s: html.escape(str(s), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(_D, "climate.json")))
A = json.load(open(os.path.join(_D, "atolls.json")))
X = json.load(open(os.path.join(_D, "compare.json")))
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MFULL = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
NORMALS = [d for d in C["months"] if d.get("period") == "1991-2020"]
SST = next((d for d in C["months"] if "Coral Reef Watch" in d.get("station", "")), None)
# site atoll label -> administrative atoll name in atolls.json
ADMIN = {"North Malé": "Kaafu", "South Malé": "Kaafu", "North Ari": "Alif Alif", "Rasdhoo": "Alif Alif", "South Ari": "Alif Dhaalu",
         "Gaafu Alifu": "Gaafu Alif"}


def admin_of(site_atoll): return ADMIN.get(site_atoll, site_atoll)


def atoll_rec(site_atoll):
    n = admin_of(site_atoll)
    return next((a for a in A["atolls"] if a["name"] == n), None)


def _host(u): return u.split("/")[2].replace("www.", "")


def _fs(u): return f' <a class="fsrc" href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>'


def _src(urls, extra="Figures change — check the source before relying on a number."):
    seen, out = set(), []
    for u in urls:
        if not u or u in seen or not u.startswith("http"): continue
        seen.add(u); out.append(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>')
    return '<p class="srcs">Sources (checked 30 November 2026): ' + " · ".join(out) + f". {extra}</p>"


def _f(v, d=1):
    if v is None: return "—"
    return f"{v:.{d}f}" if isinstance(v, float) else str(v)


def _short(st): return st.split(" (")[0]


# ---------- 41 weather by month ----------
def month_panel(i):
    """Climate normals for one month (used on /when-to-go/<month>/)."""
    m = MON[i]
    rows = []
    for d in NORMALS:
        v = d["values"].get(m) or {}
        rows.append(f'<tr><th scope="row">{E(_short(d["station"]))}</th><td>{_f(v.get("max_c"))}</td><td>{_f(v.get("min_c"))}</td><td>{_f(v.get("rain_mm"))}</td><td>{_f(v.get("rain_days_ge1mm"))}</td><td>{_f(v.get("sun_hours"))}</td></tr>')
    sst = (SST or {}).get("values", {}).get(m, {}).get("sst_c")
    sst_t = f' Average sea-surface temperature around the central atolls: <b>{sst:.1f} °C</b> (NOAA Coral Reef Watch climatology, a 1985–2012 baseline — recent years run warmer).{_fs(SST["src"].split(" ")[0])}' if sst else ""
    return f'''<div class="wrap"><div class="panel" style="margin:0 0 28px" id="mclimate"><h2>🌡️ {MFULL[i].title()} climate normals (1991–2020)</h2><p>Official 30-year averages from the Maldives Meteorological Service&#39;s three main stations, published by the World Meteorological Organization — north (Hanimaadhoo), centre (Malé/Hulhulé, next to the airport) and south (Gan, Addu).{sst_t}</p>
<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Station</th><th scope="col">Max °C</th><th scope="col">Min °C</th><th scope="col">Rain mm</th><th scope="col">Rain days (≥1 mm)</th><th scope="col">Sunshine h</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p class="muted">“Rain days” counts days with at least 1 mm — often a short shower, not a washed-out day. Hanimaadhoo has no published sunshine normals. All 12 months side by side: <a href="/blog/maldives-weather-by-month/">Maldives weather by month</a>.</p></div></div>'''


def _weather(R):
    tabs = []
    for d in NORMALS:
        th = "".join(f"<th scope=col>{m}</th>" for m in MON)
        def row(k, lab, dd=1):
            if not any((d["values"].get(m) or {}).get(k) is not None for m in MON): return ""
            return f'<tr><th scope="row">{lab}</th>' + "".join(f'<td>{_f((d["values"].get(m) or {}).get(k), dd)}</td>' for m in MON) + "</tr>"
        body = row("max_c", "Max °C") + row("min_c", "Min °C") + row("rain_mm", "Rain mm", 0) + row("rain_days_ge1mm", "Rain days") + row("sun_hours", "Sunshine h", 0)
        an = d.get("annual") or {}
        tabs.append(f'<h3>{E(d["station"])}</h3><div class="tblwrap"><table class="tbl"><caption>WMO 1991–2020 normals (station {E(d.get("wmo_id",""))}). Year: {_f(an.get("rain_mm"),0)} mm rain on {_f(an.get("rain_days_ge1mm"),0)} days{", " + _f(an.get("sun_hours"),0) + " h of sun" if an.get("sun_hours") else ""}.</caption><thead><tr><th></th>{th}</tr></thead><tbody>{body}</tbody></table></div>')
    male = NORMALS[0]["values"]
    wet = max(MON, key=lambda m: male[m].get("rain_mm") or 0); dry = min(MON, key=lambda m: male[m].get("rain_mm") or 1e9)
    sunny = max(MON, key=lambda m: male[m].get("sun_hours") or 0)
    sst = SST["values"] if SST else {}
    sst_row = "".join(f"<td>{sst[m]['sst_c']:.1f}</td>" for m in MON) if sst else ""
    mons = "".join(f'<li>{E(x["fact"])}{_fs(x["src"])}</li>' for x in C["monsoon"])
    links = " · ".join(f'<a href="/when-to-go/{MFULL[i]}/">{m}</a>' for i, m in enumerate(MON))
    return f"""<p>Most “best time to visit” articles repeat the same line about a dry and a wet season. This page shows the actual numbers: the official 1991–2020 climate normals for the Maldives&#39; three main weather stations, measured by the Maldives Meteorological Service and published by the World Meteorological Organization, plus the sea temperature from NOAA&#39;s Coral Reef Watch. Nothing here is estimated or rounded by us.</p>
<h2 id="summary">The short version</h2><ul class="ticks"><li>It is warm all year: daily highs stay around 30–31 °C at Malé in every month and nights rarely drop below 25 °C.</li><li>At Malé the wettest month on average is <b>{wet}</b> ({_f(male[wet]["rain_mm"],0)} mm) and the driest is <b>{dry}</b> ({_f(male[dry]["rain_mm"],0)} mm); the sunniest is <b>{sunny}</b> ({_f(male[sunny]["sun_hours"],0)} hours).</li><li>The south (Gan) is wetter in the north-east monsoon months than Malé; the north (Hanimaadhoo) is the driest station from January to March.</li><li>The sea is 28–30 °C all year, warmest in April and May.</li></ul>
<h2 id="monsoons">The two monsoons</h2><p>The Maldivian year turns on two monsoons: <b>iruvai</b>, the north-east monsoon, and <b>hulhangu</b>, the south-west monsoon. Official sources date them slightly differently, so we show all of them:</p><ul class="ticks">{mons}</ul>
<h2 id="tables">Month-by-month normals for each station</h2>{"".join(tabs)}
<h2 id="sea">Sea temperature by month</h2><div class="tblwrap"><table class="tbl"><caption>Mean sea-surface temperature, °C — NOAA Coral Reef Watch “Maldives” virtual station (1985–2012 satellite climatology; recent years are warmer)</caption><thead><tr>{"".join(f"<th scope=col>{m}</th>" for m in MON)}</tr></thead><tbody><tr>{sst_row}</tr></tbody></table></div>
<p>Warm water is good for swimming but hard on corals: the same NOAA programme tracks bleaching heat stress. Read <a href="/blog/maldives-climate-change-reef-health/">climate change and reef health</a> for what the 2024 heatwave did to Maldivian reefs.</p>
<h2 id="reading">How to read these numbers</h2><ul class="ticks"><li><b>Rain days</b> are days with at least 1 mm of rain. In the tropics that is often a single heavy shower — a “rain day” is rarely a lost beach day.</li><li><b>Averages hide years.</b> A wet April or a dry July happens; book flexible activities for the first days.</li><li><b>Seaplanes fly in daylight and in reasonable weather</b>, so on stormy days transfers can wait — see the <a href="/blog/maldives-seaplane-guide/">seaplane guide</a>.</li><li><b>Prices follow the weather</b>: compare with the <a href="/data/price-seasonality/">dated price snapshot by season</a>.</li></ul>
<p>Each month in detail, with crowds, marine life and the best resorts: {links}. Wildlife by month: <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a>.</p>
{_src([d["src"] for d in NORMALS] + [SST["src"].split(" ")[0] if SST else ""] + [x["src"] for x in C["monsoon"]], "Older WMO normals (1981–2000) differ — for example January rainfall at Malé was 114 mm then and 87 mm in 1991–2020; we use the newer series.")}"""


# ---------- 50 climate change & reef health ----------
RC = C["reef_climate"]
GROUPS = [("elevation", "How low the islands are", ("Elevation",)),
          ("sea-level", "Sea-level rise", ("Sea-level", "Economic risk")),
          ("bleaching", "Coral bleaching: 1998, 2016 and 2024", ("1998", "2016", "2024", "Global bleaching", "Future heat")),
          ("recovery", "Recovery and monitoring", ("Recovery", "MMRI", "National reef", "Citizen")),
          ("protection", "Protected areas", ("Protected", "Baa", "Hanifaru", "South Ari")),
          ("policy", "The Maldives' climate commitments", ("NDC", "Net-zero")),
          ("tourism", "Tourism and what you can do", ("Tourism", "What tourists", "Share of world"))]


def _rc(prefixes):
    out = []
    for x in RC:
        if any(x["topic"].startswith(p) for p in prefixes):
            c = f' <span class="muted">(Sources differ: {E(x["conflict"])})</span>' if x.get("conflict") else ""
            if x.get("note"): c += f' <span class="muted">({E(x["note"])})</span>' 
            out.append(f'<li><b>{E(x["topic"])}.</b> {E(x["fact"])}{c}{_fs(x["src"])}</li>')
    return "".join(out)


def _climate(R):
    reef = sorted([r for r in R if r["s"]["reef"] >= 8], key=lambda r: -r["s"]["reef"])[:8]
    sec = "".join(f'<h2 id="{k}">{E(t)}</h2><ul class="ticks">{_rc(p)}</ul>' for k, t, p in GROUPS if _rc(p))
    rl = "".join(f'<li><a href="/resorts/{r["slug"]}/snorkelling-diving/">{E(r["name"])}</a> — {E(r["atoll"])}, house reef {r["s"]["reef"]}/10</li>' for r in reef)
    return f"""<p>The Maldives is the lowest country on Earth and its reefs are the reason most people come. Both facts make climate change the most important long-term story about the destination. This page sets out what official bodies and peer-reviewed research actually say — elevation, sea-level projections, the bleaching events of 1998, 2016 and 2024, recovery, protected areas and the country&#39;s own commitments — with every line linked to its source. Where sources disagree, we show both figures rather than pick the scarier or the kinder one.</p>
<div class="panel"><h2 style="margin-top:0">What it means for a trip</h2><ul class="ticks"><li>Reefs are living systems that bleach in marine heatwaves and can recover in the years after; their condition varies by atoll and by year. Research on the 2024 event found large losses in the central atolls and little mortality in the far south.</li><li>Before you book a snorkelling holiday, read the resort&#39;s own reef page and recent guest reports for the current state of its house reef — our <a href="/data/house-reef-ranking/">house-reef ranking</a> is an editorial score, not a live survey.</li><li>Follow reef etiquette: don&#39;t stand on or touch coral, keep your fins up and use reef-safe sun protection (see <a href="/blog/maldives-packing-list/">packing list</a>).</li></ul></div>
{sec}
<h2 id="resorts">Resorts with strong reef programmes and house reefs</h2><p>Many resorts run coral restoration or marine-biology programmes; each resort&#39;s official programmes are listed on its page. Our highest house-reef scores:</p><ul>{rl}</ul>
<p>More: <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a> · <a href="/blog/maldives-weather-by-month/">weather and sea temperature by month</a> · <a href="/blog/best-house-reefs-maldives/">best house reefs</a> · <a href="/blog/all-maldives-atolls/">all 20 atolls</a>.</p>
{_src([x["src"] for x in RC], "Research is ongoing; dated figures are the latest we found on 30 November 2026.")}"""


# ---------- 54 all 20 atolls ----------
def _atolls(R):
    by = {}
    for r in R: by.setdefault(admin_of(r["atoll"]), []).append(r)
    rows, secs = [], []
    for a in A["atolls"]:
        rs = sorted(by.get(a["name"], []), key=lambda r: -r["score"])
        sid = a["name"].lower().split(" (")[0].replace(" ", "-").replace("é", "e")
        rows.append(f'<tr><th scope="row"><a href="#{sid}">{E(a["name"])}</a></th><td>{E(a.get("code_letter") or "—")}</td><td>{E(a.get("capital") or "—")}</td><td>{E(a.get("inhabited_islands") or "—")}</td><td>{len(rs) or "—"}</td></tr>')
        hl = "".join(f"<li>{E(h)}</li>" for h in a.get("highlights") or [])
        site = sorted({r["atoll"] for r in rs})
        pages = " · ".join(f'<a href="/atolls/{s.lower().replace("é","e").replace(" ","-")}/">{E(s)} atoll page</a>' for s in site)
        rl = ", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in rs[:8])
        secs.append(f'''<h3 id="{sid}">{E(a["name"])}{f" ({E(a['code_letter'])})" if a.get("code_letter") else ""}</h3><p><b>Geographic name:</b> {E(a.get("geographic_name") or "—")}. <b>Capital:</b> {E(a.get("capital") or "—")}. <b>Inhabited islands (census 2022):</b> {E(a.get("inhabited_islands") or "—")}.</p>
{f"<ul class=ticks>{hl}</ul>" if hl else ""}{f"<p class=muted>{E(a['note'])}</p>" if a.get("note") else ""}
{f"<p><b>Resorts we rank here:</b> {rl}. {pages}</p>" if rs else "<p>We do not rank a resort in this atoll yet.</p>"}''')
    m = A["meta"]
    allsrc = [u for a in A["atolls"] for u in a.get("src") or []]
    return f"""<p>The Maldives is divided into 20 administrative atolls plus the cities, and travellers meet them under two sets of names: the administrative names and codes (Kaafu, Alif Dhaalu, “K.”, “ADh.”) used on transfer tickets, resort addresses and maps, and the older geographic names (North Malé, South Ari, Huvadhu). This guide lists all of them — not only the ones with famous resorts — with the capital and the number of inhabited islands from the 2022 census, and links every atoll where we rank a resort.</p>
<h2 id="table">All atolls at a glance</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Atoll</th><th scope="col">Code</th><th scope="col">Capital</th><th scope="col">Inhabited islands</th><th scope="col">Resorts we rank</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p class="muted">{E(m.get("inhabited_islands_source",""))} {E(m.get("code_letter_note",""))}</p>
<h2 id="names">Why one atoll has two names</h2><p>Administrative atolls do not always match natural ones. Kaafu, for example, covers both North and South Malé atolls; Alif Alif is the northern half of Ari Atoll plus Rasdhoo and Thoddoo; Huvadhu, one of the largest natural atolls in the world, is split into Gaafu Alif and Gaafu Dhaalu. Resort marketing usually uses the geographic name, while government data and addresses use the administrative one. Malé City, Addu City and Fuvahmulah City are administered as cities. Terms like atoll, thila and kandu: see the <a href="/blog/maldives-glossary/">glossary</a>.</p>
<h2 id="each">Each atoll, north to south</h2>{"".join(secs)}
<p>Choosing between atolls for a holiday? Read <a href="/blog/maldives-atolls-explained/">the atolls explained: which one is right for you</a> and use the <a href="/data/transfer-times/">transfer-time table</a>.</p>
{_src(allsrc, "Resort counts per atoll in government data are approximate (±1). Highlights come from Visit Maldives and UNESCO.")}"""


# ---------- 49 Maldives vs Seychelles, Mauritius, Bora Bora, Bali ----------
DESTS = ["Maldives", "Seychelles", "Mauritius", "Bora Bora (French Polynesia)", "Bali"]
FIELDS = [("islands", "Islands"), ("land_area_km2", "Land area"), ("main_airport", "Main airport"), ("visa", "Entry for tourists"),
          ("tourism_tax", "Tourist taxes"), ("currency", "Currency"), ("time_zone", "Time zone"), ("dry_season", "Weather seasons"), ("distinctive", "Known for")]


def _cell(d, f):
    xs = [x for x in X["facts"] if x["dest"] == d and x["field"] == f and not x["value"].startswith("(Outdated)")]
    if d == "Seychelles" and f == "islands": xs = xs[:1]
    if not xs: return '<td class="muted">not verified</td>'
    return "<td>" + "<br>".join(f'{E(x["value"])}{_fs(x["src"])}' for x in xs) + "</td>"


def _compare(R):
    rows = "".join(f'<tr><th scope="row">{E(t)}</th>' + "".join(_cell(d, f) for d in DESTS) + "</tr>" for f, t in FIELDS)
    top = sorted(R, key=lambda r: -r["score"])[:5]
    ow = sorted([r for r in R if "overwater" in r["tags"]], key=lambda r: -r["score"])[:5]
    return f"""<p>The Maldives is usually shortlisted against four other island holidays: the Seychelles and Mauritius in the Indian Ocean, Bora Bora in French Polynesia and Bali in Indonesia. Comparison articles tend to be opinion pieces; this one starts with verifiable facts — size, airports, entry rules, tourist taxes, currency, time zone and weather seasons — taken from each destination&#39;s tourism board, immigration service or revenue authority, with every cell linked. Then we give our honest view of who each destination suits.</p>
<h2 id="facts">The facts side by side</h2><div class="tblwrap"><table class="tbl cmpx"><thead><tr><th></th>{"".join(f"<th scope=col>{E(d)}</th>" for d in DESTS)}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted">“Not verified” means we found no official source we could read — we leave the cell empty rather than guess. Entry rules depend on your nationality: always check the official page linked in the table. Maldives taxes: the revenue authority (MIRA) sets a 17% tourism GST from 1 July 2025 and a US$12 per-day green tax from 1 January 2025; some tourism-board pages still show the older 16% and US$6 — see <a href="/blog/maldives-taxes-and-fees-explained/">taxes and fees explained</a>.</p>
<h2 id="verdict">Our honest view</h2>
<ul class="ticks"><li><b>Choose the Maldives</b> if the holiday is the island itself: one resort per island, a villa over or beside the lagoon, a house reef off the beach, mantas and whale sharks. Its land is tiny (298 km² across 1,192 islands, per Visit Maldives), so there is little to “tour” — you pick one resort well. Start with our <a href="/#resorts">ranking of {len(R)} resorts</a>.</li>
<li><b>Choose the Seychelles</b> for granite islands, hiking and island-hopping between Mahé, Praslin and La Digue, with a dry, breezy season around May–September by the government&#39;s description.</li>
<li><b>Choose Mauritius</b> for one large island with mountains, towns and road trips, plus a cooler winter from May to October.</li>
<li><b>Choose Bora Bora</b> for the original overwater-bungalow lagoon and Mount Otemanu, if the long flight to Tahiti suits you; dry season is May–October.</li>
<li><b>Choose Bali</b> for culture, food, temples and villas on a wider range of budgets; dry season is roughly April–October.</li></ul>
<h2 id="best-maldives">If you pick the Maldives</h2><p>Our five highest-scoring resorts: {", ".join(f'<a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>' for r in top)}. Best overwater villas: {", ".join(f'<a href="/resorts/{r["slug"]}/villas/">{E(r["name"])}</a>' for r in ow)}. Plan the details with the <a href="/blog/maldives-weather-by-month/">weather by month</a>, the <a href="/blog/maldives-visa-entry-requirements/">visa and entry guide</a> and <a href="/blog/maldives-trip-cost/">what a trip costs</a>, or ask the <a href="/expert/">Maldives Expert</a>.</p>
{_src([x["src"] for x in X["facts"]], "Visa and tax rules change; confirm with the official source for your nationality before you travel.")}"""


POSTS = [
    dict(slug="maldives-weather-by-month", cat="Planning", date="2026-11-30",
         title="Maldives weather by month: official temperature, rain, sunshine and sea temperature",
         desc="The real Maldives climate numbers: WMO 1991–2020 normals for Malé, Gan and Hanimaadhoo (temperature, rain, rain days, sunshine), sea temperature by month and the two monsoons.",
         body=_weather,
         faq=[("What is the rainiest month in the Maldives?", "At Malé the 1991–2020 normals put the most rain in the south-west monsoon months; the table shows each month for the north, centre and south stations."),
              ("Is the Maldives hot all year?", "Yes. Daily highs stay around 30–31 °C at Malé in every month and nights stay around 25–26 °C."),
              ("How warm is the sea in the Maldives?", "About 28–30 °C all year in NOAA's climatology, warmest in April and May."),
              ("What are the monsoons called in the Maldives?", "Iruvai is the north-east monsoon (roughly December–April, drier) and hulhangu the south-west monsoon (roughly May–November, wetter).")]),
    dict(slug="maldives-climate-change-reef-health", cat="Ocean", date="2026-11-30",
         title="Climate change and reef health in the Maldives: sea level, bleaching and recovery (sourced)",
         desc="An honest, sourced look at climate change in the Maldives: elevation, IPCC sea-level projections, the 1998, 2016 and 2024 coral bleaching events, recovery, protected areas and what visitors can do.",
         body=_climate,
         faq=[("How high above sea level is the Maldives?", "Its highest natural point is about 2.4 m and the average land height about 1.5 m, making it the world's lowest country."),
              ("Are the Maldives reefs dead?", "No. Reefs bleached badly in 1998, 2016 and 2024 and lost coral in many areas, but recovery after 1998 was documented and the 2024 damage varied strongly by atoll."),
              ("Will the Maldives disappear?", "IPCC projections and World Bank estimates point to significant sea-level rise this century, which threatens low islands; the government plans adaptation and its NDC sets emissions targets. No source gives a date for the islands disappearing."),
              ("What can tourists do to protect the reef?", "Never touch or stand on coral, keep fins up, don't feed fish, choose operators that follow protected-area rules and use reef-safe sun protection.")]),
    dict(slug="all-maldives-atolls", cat="Planning", date="2026-11-30",
         title="All 20 Maldives atolls: names, codes, capitals and inhabited islands (census 2022)",
         desc="Every administrative atoll of the Maldives from Haa Alif to Seenu: geographic and administrative names, codes, capitals, inhabited islands from the 2022 census, highlights and the resorts we rank in each.",
         body=_atolls,
         faq=[("How many atolls does the Maldives have?", "26 natural atolls, grouped into 20 administrative atolls plus the cities of Malé, Addu and Fuvahmulah."),
              ("Which atoll is Malé in?", "Malé sits in North Malé Atoll but is administered as Malé City, separate from Kaafu Atoll."),
              ("What do the letters on Maldives addresses mean?", "They are atoll codes, such as K. for Kaafu or ADh. for Alif Dhaalu (South Ari)."),
              ("How many islands are inhabited in the Maldives?", "The 2022 census lists 187 inhabited localities including Malé; Visit Maldives rounds this to about 200.")]),
    dict(slug="maldives-vs-seychelles-mauritius-bora-bora-bali", cat="Planning", date="2026-11-30",
         title="Maldives vs Seychelles vs Mauritius vs Bora Bora vs Bali: the facts side by side",
         desc="Maldives or Seychelles, Mauritius, Bora Bora or Bali? Islands, airports, entry rules, tourist taxes, currency, time zone and seasons from official sources, plus an honest verdict.",
         body=_compare,
         faq=[("Is the Maldives better than the Seychelles?", "It depends on the trip: the Maldives is best for one-island resorts, overwater villas and reefs; the Seychelles for granite islands, hiking and island-hopping."),
              ("Maldives or Bora Bora for overwater villas?", "Both are famous for overwater villas; the Maldives has far more resorts to choose from, while Bora Bora is reached via Tahiti and a 50-minute domestic flight."),
              ("Do the Maldives and Mauritius charge tourist taxes?", "Yes. The Maldives charges a US$12 per-day green tax and 17% tourism GST; Mauritius a €3 per-night tourist fee from 1 October 2025 (per its revenue authority)."),
              ("What time zone is the Maldives?", "GMT+5.")]),
]
TAKE = {
    "maldives-weather-by-month": ["Official WMO 1991–2020 normals for Malé, Gan and Hanimaadhoo — temperature, rain, rain days and sunshine for every month.", "Highs stay around 30–31 °C all year; the sea is 28–30 °C, warmest in April–May.", "Two monsoons: iruvai (north-east, drier) and hulhangu (south-west, wetter); official sources date them slightly differently."],
    "maldives-climate-change-reef-health": ["The Maldives' highest natural point is about 2.4 m — the lowest country on Earth.", "Reefs bleached in 1998, 2016 and 2024; the 2024 damage varied strongly from the central atolls to the far south.", "93 protected areas, the Baa Atoll UNESCO biosphere reserve and Hanifaru Bay; every figure here is linked to its source."],
    "all-maldives-atolls": ["20 administrative atolls plus Malé, Addu and Fuvahmulah cities; 187 inhabited localities in the 2022 census.", "Resort marketing uses geographic names (North Malé, South Ari); addresses and tickets use codes such as K. and ADh.", "Each atoll's capital, inhabited islands and highlights, and the resorts we rank there."],
    "maldives-vs-seychelles-mauritius-bora-bora-bali": ["Islands, airports, entry rules, tourist taxes, currency, time zone and seasons for five destinations, each from an official source.", "Maldives: one-island resorts, overwater villas and reefs; Seychelles and Mauritius: island-hopping and road trips; Bora Bora: the long-haul lagoon classic; Bali: culture and food.", "Maldives taxes per its revenue authority: 17% tourism GST and a US$12 per-day green tax."],
}
for _p in POSTS:
    _p["takeaways"] = TAKE.get(_p["slug"]) or [a for q, a in _p["faq"]]


def kb_map():
    return {"/blog/maldives-weather-by-month/": [f'{_short(d["station"])} {m}: max {d["values"][m].get("max_c")} °C, min {d["values"][m].get("min_c")} °C, rain {d["values"][m].get("rain_mm")} mm on {d["values"][m].get("rain_days_ge1mm")} days' + (f', sunshine {d["values"][m]["sun_hours"]} h' if d["values"][m].get("sun_hours") else "") + " (WMO 1991-2020 normals)" for d in NORMALS for m in MON]
            + ([f'Sea temperature {m}: {SST["values"][m]["sst_c"]:.1f} °C (NOAA Coral Reef Watch climatology)' for m in MON] if SST else []) + [x["fact"] for x in C["monsoon"]],
            "/blog/maldives-climate-change-reef-health/": [x["fact"] for x in RC],
            "/blog/all-maldives-atolls/": [f'{a["name"]} ({a.get("code_letter") or ""}): {a.get("geographic_name","")}; capital {a.get("capital")}; {a.get("inhabited_islands")} inhabited islands (census 2022). ' + " ".join(a.get("highlights") or []) for a in A["atolls"]],
            "/blog/maldives-vs-seychelles-mauritius-bora-bora-bali/": [f'{x["dest"]} — {x["field"]}: {x["value"]}' for x in X["facts"] if not x["value"].startswith("(Outdated)")]}


def atoll_panel(site_atoll):
    a = atoll_rec(site_atoll)
    if not a: return ""
    hl = "".join(f"<li>{E(h)}</li>" for h in a.get("highlights") or [])
    nm = a["name"] if a["name"] == site_atoll else f'{site_atoll} is part of the administrative atoll <b>{E(a["name"])}</b>'
    head = f'{E(site_atoll)} in official records' if a["name"] != site_atoll else f'{E(site_atoll)} in official records'
    lead = nm + "." if a["name"] != site_atoll else f'{E(site_atoll)} is an administrative atoll in its own right.'
    return f'''<div class="panel" id="aoff"><h2>🏛️ {head}</h2><p>{lead} Code <b>{E(a.get("code_letter") or "—")}</b> (used on addresses and transfer tickets) · capital <b>{E(a.get("capital") or "—")}</b> · <b>{E(a.get("inhabited_islands") or "—")}</b> inhabited islands in the 2022 census · geographic name: {E(a.get("geographic_name") or "—")}.</p>{f"<ul class=ticks>{hl}</ul>" if hl else ""}
<p class="muted">Sources: Maldives Bureau of Statistics (census 2022), Visit Maldives, UNESCO. Every atoll compared: <a href="/blog/all-maldives-atolls/">all 20 Maldives atolls</a> · reefs and climate: <a href="/blog/maldives-climate-change-reef-health/">reef health guide</a>.</p></div>'''
