"""Batch 24 guides (ROADMAP 42 marine-life calendar, 43 sandbanks, 44 fishing, 46 liveaboards,
47 wellness & yoga, 52 health & safety, 53 etiquette & Ramadan).
Facts: ocean_facts.json (visitmaldives.com, Maldives laws on mvlaw.gov.mv / FAOLEX, EPA protected-areas list,
Ministry of Tourism yearbook, Manta Trust, Olive Ridley Project, MWSRP, CMS, IWC, NOAA, PADI, MSC),
safety.json (Maldives Police, Ministry of Tourism, gov.uk, smartraveller.gov.au, travel.gc.ca, travelhealthpro,
MACL, timeanddate for moon-dependent holiday dates), facts.json (official resort pages). Checked 30 Nov 2026.
"""
import html, json, os

E = lambda s: html.escape(str(s), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
F = {k: v for k, v in json.load(open(os.path.join(_D, "facts.json"))).items() if not k.startswith("_")}
O = json.load(open(os.path.join(_D, "ocean_facts.json")))
S = json.load(open(os.path.join(_D, "safety.json")))
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MFULL = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]


def _host(u): return u.split("/")[2].replace("www.", "")


def _li(items, topic=None):
    return "".join(f'<li>{E(i["fact"])} <a class="fsrc" href="{E(i["src"])}" rel="nofollow noopener" target="_blank">{E(_host(i["src"]))}</a></li>'
                   for i in items if topic is None or i["topic"] == topic)


def _src(items, extra="Rules and seasons change — check with your resort or operator before you go."):
    seen, out = set(), []
    for i in items:
        u = i["src"] if isinstance(i, dict) else i
        if not u or u in seen: continue
        seen.add(u); out.append(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>')
    return f'<p class="srcs">Sources (checked 30 November 2026): ' + " · ".join(out) + f". {extra}</p>"


def _a(r, sub=""): return f'<a href="/resorts/{r["slug"]}/{sub}">{E(r["name"])}</a>'


def _tag(R, *ts): return sorted({r["slug"]: r for r in R if any(t in r["tags"] for t in ts)}.values(), key=lambda r: -r["score"])


def _rl(xs, f=lambda r: ""): return "".join(f'<li>{_a(r)} — {E(r["atoll"])}, score {r["score"]}{f(r)}</li>' for r in xs)


# ---------- 42 marine-life calendar ----------
MM = O["marine_months"]
ROWS = [("mantas", "Reef mantas"), ("giant_mantas", "Oceanic mantas"), ("whalesharks", "Whale sharks"), ("turtle_nesting", "Turtle nesting"),
        ("hammerheads", "Hammerheads"), ("blue_whales", "Blue whales"), ("coral_spawning", "Coral spawning")]


def _marine(R):
    th = "".join(f"<th>{m}</th>" for m in MON)
    rows = []
    for k, t in ROWS:
        d = MM.get(k) or {}
        if not d: continue
        cells = "".join(f'<td title="{E(d.get(m, ""))}">{"●" if d.get(m) else "·"}</td>' for m in MON)
        rows.append(f"<tr><th scope=row>{E(t)}</th>{cells}</tr>")
    notes = []
    for k, t in ROWS:
        d = MM.get(k) or {}
        vals = [(m, d[m]) for m in MON if d.get(m)]
        if not vals: continue
        grp, last = [], None
        for m, v in vals:
            if grp and grp[-1][1] == v: grp[-1][0].append(m)
            else: grp.append(([m], v))
        txt = "; ".join(f'{ms[0]}{"–" + ms[-1] if len(ms) > 1 else ""}: {v}' for ms, v in grp)
        notes.append(f"<li><b>{E(t)}</b> — {E(txt)}</li>")
    manta = _tag(R, "manta", "marine")
    ws = _tag(R, "whale-shark")
    months = " · ".join(f'<a href="/when-to-go/{MFULL[i]}/">{m}</a>' for i, m in enumerate(MON))
    return f"""<p>When you go decides what you see. Mantas follow the monsoon plankton from one side of the atolls to the other, whale sharks stay in South Ari all year, turtles nest on remote beaches and, on some nights, the shoreline glows blue. This calendar is built only from the tourism board, the Maldives' marine-research and conservation groups (Manta Trust, Olive Ridley Project, the Maldives Whale Shark Research Programme), intergovernmental reports and peer-reviewed papers — every line is linked to its source. Where sources disagree we say so.</p>
<h2 id="calendar">The calendar at a glance</h2><div class="tblwrap"><table class="tbl mcal"><caption>● = season reported by the sources below (hover for detail) · = not reported</caption><thead><tr><th></th>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<ul class="ticks">{"".join(notes)}</ul><p>Weather and sea for each month: {months}.</p>
<h2 id="mantas">Manta rays: west side in winter, east side in summer, Hanifaru Bay</h2><ul class="ticks">{_li(O["marine"], "mantas")}</ul>
<p class="muted">Hanifaru season: the tourism board gives May–November on one page and May–December on another, the CMS factsheet roughly May–December and PADI June–November. We use May–November and treat December as uncertain.</p>
{f'<p>Resorts we tag for mantas and marine life:</p><ul>{_rl(manta)}</ul>' if manta else ''}
<h2 id="whale-sharks">Whale sharks: South Ari, all year</h2><ul class="ticks">{_li(O["marine"], "whalesharks")}</ul>
{f'<p>Resorts closest to the South Ari whale-shark area:</p><ul>{_rl(ws)}</ul>' if ws else ''}<p>More: <a href="/blog/manta-rays-whale-sharks-maldives/">mantas &amp; whale sharks guide</a> · <a href="/atolls/south-ari/">South Ari atoll</a> · <a href="/atolls/baa/">Baa atoll</a>.</p>
<h2 id="turtles">Turtles</h2><ul class="ticks">{_li(O["marine"], "turtles")}</ul>
<p class="muted">Green-turtle nesting: the Olive Ridley Project's recent study records nesting in 16 atolls with a June–August peak; the 2024 IOSEA national report says nine atolls. Both are linked above.</p>
<h2 id="sharks">Reef sharks, nurse sharks and hammerheads</h2><ul class="ticks">{_li(O["marine"], "sharks")}</ul>
<h2 id="dolphins">Dolphins and whales</h2><ul class="ticks">{_li(O["marine"], "dolphins")}{_li(O["marine"], "other")}</ul>
<h2 id="bioluminescence">Bioluminescence: the glowing beaches</h2><ul class="ticks">{_li(O["marine"], "bioluminescence")}</ul>
<h2 id="coral">Coral spawning</h2><ul class="ticks">{_li(O["marine"], "coral")}</ul>
<p>Where to see it from your villa: the <a href="/data/house-reef-ranking/">house-reef ranking</a> and the <a href="/blog/scuba-diving-maldives-guide/">diving guide</a>. Ask the <a href="/expert/?q={E('When is the best month to see mantas?')}">Maldives Expert</a> for a resort that matches your month.</p>
""" + _src(O["marine"] + [{"src": u} for d in MM.values() if isinstance(d, dict) for u in (d.get("src") or [])], "Wildlife is wild: seasons are tendencies, not guarantees.")


# ---------- 46 liveaboards ----------
def _liveaboard(R):
    dive = _tag(R, "diving")[:8]
    return f"""<p>A liveaboard — in the Maldives called a <i>safari vessel</i> — is a boat you sleep on for a week or more, moving between atolls to dive the channels and thilas that resort dive centres can't reach in a day. It is a regulated category of tourist accommodation, and the same national diving rules apply on board as at any resort. Everything below is from Maldivian law, the Ministry of Tourism's statistics and the tourism board.</p>
<h2 id="rules">What a safari vessel is, legally</h2><ul class="ticks">{_li(O["liveaboard"][:5])}</ul>
<h2 id="diving">Diving rules on board</h2><ul class="ticks">{_li(O["liveaboard"][5:13])}</ul>
<p class="muted">The 2003 recreational diving regulation recommends a dive computer but does not require one; the 30 m limit and the bans on decompression and solo diving apply on safari boats "without exception".</p>
<h2 id="routes">Routes, seasons and life on board</h2><ul class="ticks">{_li(O["liveaboard"][13:])}</ul>
<h2 id="resort-or-boat">Liveaboard or dive resort?</h2><p>A boat gives more dives and more remote sites per day; a resort gives a house reef, a bigger room and non-divers something to do. If you'd rather sleep on land, these are the best-scoring dive resorts we rate:</p><ul>{_rl(dive)}</ul>
<p>More: <a href="/blog/scuba-diving-maldives-guide/">Maldives diving guide</a> · <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a> · <a href="/blog/maldives-health-safety/">health &amp; safety (chambers, insurance)</a>.</p>
""" + _src(O["liveaboard"])


# ---------- 44 fishing ----------
def _fishing(R):
    return f"""<p>Fishing is the Maldives' oldest trade and, after tourism, its biggest industry. Most resorts offer sunset line fishing and many run big-game trips — but some species are fully protected, and the national rules apply to visitors too. This guide uses the Fisheries Act, the tourism board and international fisheries bodies; we found no official catch-and-release rule for tourists, so we don't claim one.</p>
<h2 id="tradition">Pole-and-line: how Maldivians fish</h2><ul class="ticks">{_li(O["fishing"][:6])}</ul>
<h2 id="trips">Sunset, night and big-game fishing</h2><ul class="ticks">{_li(O["fishing"][6:13])}</ul>
<h2 id="protected">What you must not catch</h2><ul class="ticks">{_li(O["fishing"], "sharks")}{_li(O["fishing"], "turtles")}{_li(O["fishing"], "whalesharks")}{_li(O["fishing"], "mantas")}{_li([i for i in O["fishing"][13:] if i["topic"] == "other"])}</ul>
<p>Ask your resort whether its trips keep the catch for the kitchen or release it — policies differ and are rarely published. Fish on the menu: our <a href="/blog/maldives-meal-plans-explained/">meal-plan guide</a>.</p>
<p>More: <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a> · <a href="/blog/maldives-sandbank-picnic-trips/">sandbank trips</a>.</p>
""" + _src(O["fishing"])


# ---------- 43 sandbanks ----------
def _sandbank(R):
    sb = _tag(R, "sandbank", "beaches", "barefoot")[:8]
    return f"""<p>The most photographed Maldives moment is a strip of white sand with nothing on it but you. Sandbanks (<i>finolhu</i> in Dhivehi) shift with the seasons, many sit inside protected areas, and picnic islands have their own rules. What follows is from the Environmental Protection Agency's protected-areas list, Maldivian law and coastal research.</p>
<h2 id="what">What a sandbank is — and why it moves</h2><ul class="ticks">{_li(O["sandbank"][:5])}</ul>
<h2 id="rules">Protected areas and picnic-island rules</h2><ul class="ticks">{_li(O["sandbank"][5:])}</ul>
<h2 id="tips">Practical tips</h2><ul class="ticks"><li>There's no shade on a sandbank: bring reef-safe sunscreen, water and a hat — see our <a href="/blog/maldives-packing-list/">packing list</a>.</li><li>Take everything back with you; turtles nest on remote sand.</li><li>Check tides and currents with the boat crew before swimming off a sandbank.</li></ul>
{f'<h2 id="resorts">Resorts known for beaches and sandbank trips</h2><ul>{_rl(sb)}</ul>' if sb else ''}
<p>Glossary: <a href="/blog/maldives-glossary/#t-finolhu">finolhu</a>, <a href="/blog/maldives-glossary/">giri, faru, thila</a>.</p>
""" + _src(O["sandbank"])


# ---------- 47 wellness & yoga ----------
def _wellness(R):
    rmap = {r["slug"]: r for r in R}
    rows = []
    for s, f in sorted(F.items(), key=lambda kv: -(rmap.get(kv[0], {}).get("score") or 0)):
        r = rmap.get(s); sg = f.get("spa_gym") or {}
        if not r or not (sg.get("spa_name") or sg.get("yoga")): continue
        fac = "; ".join((sg.get("facilities") or [])[:3])
        rows.append(f'<tr><td>{_a(r, "spa-gym/")}<br><small>{E(r["atoll"])} · score {r["score"]}</small></td><td>{E(sg.get("spa_name") or "not stated")}</td><td>{E(sg.get("yoga") or "not stated")}</td><td>{E(fac)}</td><td><a class="fsrc" href="{E(sg.get("src", ""))}" rel="nofollow noopener" target="_blank">source</a></td></tr>')
    well = _tag(R, "wellness", "fitness")
    return f"""<p>Many Maldives resorts sell themselves as wellness retreats; fewer publish what that means. Here is what {len(rows)} resorts actually offer — spa name, yoga and the main facilities — taken from each resort's own official pages and linked to them. We don't repeat spa awards or treatment prices.</p>
<h2 id="picks">Our wellness picks</h2><p>Resorts we tag for wellness or fitness, by score:</p><ul>{_rl(well)}</ul>
<h2 id="table">Spa and yoga, resort by resort (official facts)</h2><div class="tblwrap"><table class="tbl"><thead><tr><th>Resort</th><th>Spa</th><th>Yoga &amp; movement</th><th>Facilities</th><th></th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="choose">How to choose a wellness resort</h2><ul class="ticks"><li>Want daily classes included? Look for "complimentary" yoga in the table — many resorts charge for private sessions.</li><li>Overwater spas are quiet and beautiful; jungle spas are often more private.</li><li>Pair a wellness stay with a short transfer so you don't lose a day: <a href="/data/transfer-times/">transfer-time table</a>.</li><li>Gyms and sports: every resort's <i>spa &amp; gym</i> page has the official gym, tennis and padel details.</li></ul>
<p>Ranking: <a href="/best/gym-wellness/">best Maldives resorts for gym &amp; wellness</a>. Travelling alone? <a href="/blog/maldives-for-solo-travellers/">solo travellers guide</a>.</p>
""" + _src([(F[s].get("spa_gym") or {}).get("src", "") for s in F], "Programmes change seasonally — check the resort's current schedule.")


# ---------- 52 health & safety ----------
def _health(R):
    return f"""<p>The Maldives is a safe destination, but it is also a country of tiny islands far from big hospitals — which matters if you dive, if you need medicines, or if something goes wrong on a remote atoll. Everything here is from the Maldives Police, the Ministry of Tourism, the airport operator, and the UK, Australian and Canadian governments' travel advice.</p>
<h2 id="emergency">Emergency numbers</h2><ul class="ticks">{_li(S["health"], "emergency")}</ul>
<p class="muted">The Maldives Police list one national number, 911. Older foreign advice still gives 119 (police), 102 (ambulance) and 118 (fire); we couldn't confirm these still work, so dial 911 — and at a resort, call reception first.</p>
<h2 id="hospitals">Hospitals and getting care</h2><ul class="ticks">{_li(S["health"], "hospital")}</ul>
<h2 id="chambers">Recompression (hyperbaric) chambers for divers</h2><ul class="ticks">{_li(S["health"], "chamber")}</ul>
<p class="muted">The UK government says there are three chambers; the Ministry of Tourism's list names five sites (Kuredu, Bandos, ADK Hospital, Kuramathi and Kandima) without labelling each as a chamber.</p>
<h2 id="insurance">Travel insurance</h2><ul class="ticks">{_li(S["health"], "insurance")}</ul>
<h2 id="medicines">Medicines you can and can't bring</h2><ul class="ticks">{_li(S["health"], "medicine")}</ul>
<h2 id="disease">Vaccines, dengue and mosquitoes</h2><ul class="ticks">{_li(S["health"], "vaccine")}{_li(S["health"], "disease")}</ul>
<h2 id="sun-sea">Sun, currents and water</h2><ul class="ticks">{_li(S["health"], "sun")}{_li(S["health"], "ocean")}{_li(S["health"], "water")}</ul>
<p>Snorkel the house reef with a buddy and ask about currents first — the <a href="/data/house-reef-ranking/">house-reef ranking</a> notes the reefs with drop-offs. What to pack: <a href="/blog/maldives-packing-list/">packing list</a>. Entry rules: <a href="/blog/maldives-visa-entry-requirements/">visa &amp; entry</a>.</p>
""" + _src(S["health"], "This is general information, not medical advice — check your government's latest travel advice and see a travel-health clinic before you go.")


# ---------- 53 etiquette & Ramadan ----------
def _etiquette(R):
    hol = "".join(f'<tr><td>{E(h["name"])}</td><td>{E(h["date"])}</td><td>{E(h.get("note", ""))}</td><td><a class="fsrc" href="{E(h["src"])}" rel="nofollow noopener" target="_blank">{E(_host(h["src"]))}</a></td></tr>' for h in S["holidays_2027"])
    return f"""<p>The Maldives is a 100% Muslim nation with its own rules, but resorts are run as separate islands where most of them are relaxed. Where it matters is when you visit a local island, a Malé mosque or travel during Ramadan. These are the official rules and the governments' advice, each linked.</p>
<h2 id="dress">Dress code: resort vs local island</h2><ul class="ticks">{_li(S["etiquette"], "dress")}</ul>
<h2 id="alcohol">Alcohol</h2><ul class="ticks">{_li(S["etiquette"], "alcohol")}</ul><p>Full rules: <a href="/blog/maldives-visa-entry-requirements/#alcohol">alcohol in the Maldives</a>.</p>
<h2 id="religion">Religion, customs and what not to bring</h2><ul class="ticks">{_li(S["etiquette"], "religion")}{_li(S["etiquette"], "customs")}</ul>
<h2 id="behaviour">Behaviour and photos</h2><ul class="ticks">{_li(S["etiquette"], "photo")}{_li(S["etiquette"], "other")}</ul>
<h2 id="ramadan">Travelling during Ramadan</h2><ul class="ticks">{_li(S["etiquette"], "ramadan")}</ul>
<p class="muted">Ramadan 2027 is expected to begin around 7–8 February (the UK and Canadian governments say around 7 February; timeanddate gives 8 February, tentative). All Islamic dates depend on the moon sighting.</p>
<h2 id="holidays">Public holidays in 2027</h2><div class="tblwrap"><table class="tbl"><thead><tr><th>Holiday</th><th>Date</th><th>Note</th><th>Source</th></tr></thead><tbody>{hol}</tbody></table></div>
<ul class="ticks">{_li(S["etiquette"], "holidays")}</ul>
<p>Visiting a local island? <a href="/blog/maldives-local-islands-guesthouses/">local islands &amp; guesthouses</a>. Words you'll hear: <a href="/blog/maldives-glossary/#g-culture">glossary</a>.</p>
""" + _src(S["etiquette"] + S["holidays_2027"], "Islamic holiday dates are confirmed only after the moon sighting.")


def _faq(items, n=3):
    return [(q, a) for q, a in items][:n]


POSTS = [
    dict(slug="maldives-marine-life-calendar", cat="Ocean", date="2026-11-30",
         title="Maldives marine-life calendar: mantas, whale sharks, turtles, dolphins and bioluminescence by month",
         desc="When and where to see manta rays (Hanifaru Bay), whale sharks (South Ari), turtles, hammerheads, dolphins, coral spawning and glowing beaches — month by month, from research sources.",
         body=_marine,
         faq=[("When is manta season in the Maldives?", "All year, but they move: west sides of the atolls in the north-east monsoon (December–April) and east sides in the south-west monsoon (May–November), when Hanifaru Bay in Baa hosts mass feeding."),
              ("Where can you see whale sharks in the Maldives?", "In South Ari Atoll, where juvenile whale sharks are seen year-round, according to the tourism board and the Maldives Whale Shark Research Programme."),
              ("Can you dive at Hanifaru Bay?", "No. Hanifaru is a protected area: scuba diving is banned and snorkelling is regulated."),
              ("When can you see bioluminescence in the Maldives?", "There is no fixed season: blooms of glowing plankton cannot be predicted or guaranteed and depend on water temperature, tides and nutrients.")]),
    dict(slug="maldives-liveaboard-guide", cat="Ocean", date="2026-11-30",
         title="Maldives liveaboard guide: safari boats, diving rules, routes and seasons",
         desc="Maldives liveaboards (safari vessels) explained from official sources: how they're regulated, the national diving rules (30 m, no deco, no solo), routes, seasons, and liveaboard vs dive resort.",
         body=_liveaboard,
         faq=[("Are liveaboards regulated in the Maldives?", "Yes. Safari vessels are one of four tourist-accommodation categories under the Tourism Act and must be registered with the Ministry of Tourism."),
              ("What is the maximum dive depth in the Maldives?", "30 metres for recreational diving, under the Maldives recreational diving regulation; decompression and solo diving are banned."),
              ("Is a dive computer mandatory in the Maldives?", "The regulation highly recommends one but does not make it mandatory.")]),
    dict(slug="maldives-fishing-guide", cat="Ocean", date="2026-11-30",
         title="Fishing in the Maldives: pole-and-line, sunset fishing, big game and protected species",
         desc="Maldives fishing explained: traditional pole-and-line tuna fishing, sunset and big-game trips, and the species you must never catch (sharks, turtles, whale sharks, rays) — from official sources.",
         body=_fishing,
         faq=[("Can tourists go fishing in the Maldives?", "Yes, resorts run sunset line fishing and big-game trips; protected species such as sharks and turtles must not be caught."),
              ("Are sharks protected in the Maldives?", "Yes. Shark fishing has been banned nationwide since 2010."),
              ("How do Maldivians catch tuna?", "Mostly by pole and line, one fish at a time, which keeps bycatch very low; the skipjack fishery was MSC-certified in 2012.")]),
    dict(slug="maldives-sandbank-picnic-trips", cat="Ocean", date="2026-11-30",
         title="Maldives sandbank and picnic island trips: what to know, rules and protected areas",
         desc="Sandbanks (finolhu) and picnic islands in the Maldives: why sandbanks move, protected areas, picnic-island rules and practical tips — from the EPA list, Maldivian law and coastal research.",
         body=_sandbank,
         faq=[("What is a sandbank in the Maldives?", "A bare strip of sand on the reef with little or no vegetation, called a finolhu in Dhivehi; its shape shifts with the monsoon."),
              ("Are sandbank trips allowed everywhere?", "No. Many reefs and islands are protected areas on the Environmental Protection Agency's list; go with your resort or a licensed operator."),
              ("What should I bring to a sandbank?", "Reef-safe sunscreen, water and a hat — there is no shade — and take everything back with you.")]),
    dict(slug="maldives-wellness-yoga-retreats", cat="Planning", date="2026-11-30",
         title="Maldives wellness and yoga retreats: spa, yoga and gym at each resort (official facts)",
         desc="What Maldives resorts really offer for wellness: spa names, yoga classes and facilities at each resort, from official pages, plus our wellness picks and how to choose.",
         body=_wellness,
         faq=[("Which Maldives resorts are best for wellness?", "See our wellness picks and the gym & wellness ranking; the table lists each resort's spa and yoga from its official pages."),
              ("Is yoga free at Maldives resorts?", "Some resorts include daily group classes; private sessions are usually charged. The table shows what each resort says."),
              ("Do Maldives resorts have gyms?", "Almost all the resorts we cover have a gym; details are on each resort's spa & gym page.")]),
    dict(slug="maldives-health-safety", cat="Planning", date="2026-11-30",
         title="Maldives health and safety: 911, hospitals, hyperbaric chambers, insurance, medicines",
         desc="Health and safety in the Maldives from official sources: the 911 emergency number, Malé hospitals, recompression chambers for divers, travel insurance, medicines you can't bring, dengue, sun and currents.",
         body=_health,
         faq=[("What is the emergency number in the Maldives?", "911, the national number for police, ambulance, fire and rescue and the coast guard; at a resort, call reception first."),
              ("Are there hyperbaric chambers in the Maldives?", "Yes. The Ministry of Tourism lists sites at Kuredu, Bandos, ADK Hospital, Kuramathi and Kandima; the UK government says there are three chambers."),
              ("Can I bring my prescription medicines to the Maldives?", "Bring them in original packaging with a prescription; some medicines are controlled and need prior permission."),
              ("Is tap water safe in the Maldives?", "The US State Department advises drinking only boiled or bottled water, including for ice; resorts provide bottled or treated water.")]),
    dict(slug="maldives-etiquette-ramadan", cat="Planning", date="2026-11-30",
         title="Maldives etiquette, dress code and Ramadan 2027: local rules and public holidays",
         desc="Local customs in the Maldives from official sources: dress on local islands, bikini beaches, alcohol, what not to bring, photos, travelling during Ramadan 2027 and the 2027 public holidays.",
         body=_etiquette,
         faq=[("Can I wear a bikini in the Maldives?", "Yes at resorts and on designated tourist beaches of local islands; elsewhere on local islands dress modestly."),
              ("When is Ramadan 2027 in the Maldives?", "Expected to begin around 7–8 February 2027 and end with Eid al-Fitr around 10 March, depending on the moon sighting."),
              ("Is it a problem to visit the Maldives during Ramadan?", "Not at resorts, which run as normal; on local islands, avoid eating, drinking or smoking in public during daylight.")]),
]

for _p in POSTS:
    _p["takeaways"] = [a for q, a in _p["faq"]]
