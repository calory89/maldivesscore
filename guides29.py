"""Batch 29 (1-dec-2026): house-reef detail (ROADMAP 15), official video embeds (30), accessibility per resort
+ accessible-resorts guide (27), month-by-month table on best-time sub-pages (sub-page depth).
Facts: housereef.json (official resort pages/PDFs), videos.json (official resort/group YouTube channels, verified via
oEmbed author_name), access.json (official resort/brand pages, Manta Air, TMA, Velana airport), booking_details.json
(Booking.com connector facility lists). Nothing is inferred: when a source says nothing, the page says so.
"""
import html, json, os, re

E = lambda s: html.escape(str(s), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
HR = {k: v for k, v in json.load(open(os.path.join(_D, "housereef.json"))).items() if not k.startswith("_")}
VID = {k: v for k, v in json.load(open(os.path.join(_D, "videos.json"))).items() if not k.startswith("_")}
_AC = json.load(open(os.path.join(_D, "access.json")))
AC = _AC["resorts"]; TRANSPORT = _AC["transport"]
BD = json.load(open(os.path.join(_D, "booking_details.json")))
FX = json.load(open(os.path.join(_D, "facts.json")))
ACC_RX = re.compile(r"wheelchair|disabled|grab rail|lower bathroom|raised toilet|emergency cord|accessib", re.I)
CHECKED = "1 December 2026"


def _host(u): return u.split("/")[2].replace("www.", "")


def _srcs(urls, lead="Sources"):
    seen, out = set(), []
    for u in urls:
        if u and u.startswith("http") and u not in seen:
            seen.add(u); out.append(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>')
    return f'<p class="srcs">{lead} (checked {CHECKED}): ' + " · ".join(out) + ".</p>" if out else ""


def bk_access(slug):
    return [f for f in (BD.get(slug) or {}).get("facilities") or [] if ACC_RX.search(f)]


def acc_villas(slug):
    return [v["name"] for v in (FX.get(slug) or {}).get("villas") or [] if v.get("accessible")]


# ---------- house reef ----------
REEF_ROWS = [("entry", "How you get in"), ("dropoff", "Drop-off"), ("depth", "Depth"), ("trail", "Snorkel trail / route"),
             ("conditions", "Currents & tides"), ("guided", "Guided snorkels")]


def reef_panel(r, pid="reef-detail"):
    h = HR.get(r["slug"])
    if not h: return ""
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{E(h[k])}</td></tr>' for k, lab in REEF_ROWS if h.get(k))
    if h.get("life"): rows += f'<tr><th scope="row">What the resort says you may see</th><td>{E(", ".join(h["life"]))}</td></tr>'
    return (f'<div class="panel" id="{pid}"><h2>House reef in detail: {E(r["name"])}</h2>'
            f'<p>What {E(r["name"])} itself publishes about snorkelling its reef — entry, drop-off, conditions and guided options. '
            f'Our house-reef score for it is <b>{r["s"]["reef"]}/10</b>. Where a row is missing, the resort does not state it.</p>'
            f'<div class="tblwrap"><table class="tbl"><tbody>{rows}</tbody></table></div>{_srcs(h.get("src") or [])}</div>')


# ---------- official video ----------
def video_panel(r):
    v = VID.get(r["slug"])
    if not v: return ""
    return (f'<div class="panel" id="video"><h2>Official video: {E(r["name"])}</h2>'
            f'<p>Published by <b>{E(v["channel"])}</b> on YouTube. We embed it (we do not copy or host it); it only loads, '
            f'with YouTube\'s privacy-enhanced mode, when you press play.</p>'
            f'<button type="button" class="ytlite" data-yt="{E(v["id"])}" aria-label="Play video: {E(v["title"])}">'
            f'<span class="ytplay" aria-hidden="true">▶</span><span class="yttitle">{E(v["title"])}</span><span class="ytch">{E(v["channel"])} · YouTube</span></button>'
            f'<p class="muted" style="font-size:13px">Video © {E(v["channel"])}. Marketing footage from the resort: useful for layout and atmosphere, not a review.</p></div>')


# ---------- accessibility ----------
def _transport_html():
    by = {}
    for t in TRANSPORT: by.setdefault(t["who"], []).append(t)
    out = ""
    for who, L in by.items():
        out += f'<h3>{E(who)}</h3><ul class="ticks">' + "".join(f'<li>{E(t["fact"])} <a class="fsrc" href="{E(t["src"])}" rel="nofollow noopener" target="_blank">{E(_host(t["src"]))}</a></li>' for t in L) + "</ul>"
    return out


def access_panel(r, B=None, pid="access"):
    s = r["slug"]; n = E(r["name"])
    bk = bk_access(s); off = AC.get(s) or {}; av = acc_villas(s)
    body = f'<div class="panel" id="{pid}"><h2>Accessibility at {n}</h2>'
    if off.get("facts"):
        body += f'<h3>What {n} officially says</h3><ul class="ticks">' + "".join(f"<li>{E(x)}</li>" for x in off["facts"]) + "</ul>" + _srcs(off.get("src") or [])
    if av:
        body += f'<p>Villa categories the official fact sheet marks as accessible: <b>{E(", ".join(av))}</b>.</p>'
    if bk:
        body += f'<h3>Listed on Booking.com</h3><p>The Booking.com listing for {n} names {len(bk)} accessibility feature{"s" if len(bk) != 1 else ""}: <b>{E(", ".join(bk))}</b>.</p>'
    elif s in BD:
        body += f'<p>The Booking.com listing for {n} names <b>no accessibility features</b>. That does not prove there are none — ask the resort before booking.</p>'
    if not off.get("facts") and not bk and s not in BD:
        body += f'<p>We found no official accessibility statement for {n} and it has no Booking.com facility list we can read. Ask the resort directly.</p>'
    tr = r["transfer"]
    body += (f'<p>Getting there is by <b>{E(tr.lower())}</b> ({r["mins"]} min). '
             + ("Tell the seaplane operator about mobility needs when you book (see the operator rules below). " if "Seaplane" in tr else "")
             + ("A domestic flight is followed by a boat; both legs need notice. " if "flight" in tr.lower() else "")
             + f'Read our <a href="/blog/maldives-accessible-resorts/">accessible Maldives resorts guide</a> for every resort side by side.</p>')
    body += ('<!--nc--><details><summary>Airport and seaplane assistance (official)</summary>' + _transport_html() + '</details><!--/nc--></div>')
    return body


def access_level(s):
    "0 none listed, 1 some features, 2 official statement / several features"
    bk = bk_access(s)
    if AC.get(s, {}).get("facts") and len(bk) >= 1 or len(bk) >= 3: return 2
    return 1 if (bk or AC.get(s)) else 0


# ---------- best-time: month by month ----------
def month_table(r, B):
    rows = ""
    for i, m in enumerate(B.MONTHS):
        fit, why = B.mfit(r, i)
        rank = 1 + sum(1 for x in B.RESORTS if B.mfit(x, i)[0] > fit)
        rows += f'<tr><th scope="row"><a href="{B.murl(i)}">{m[0]}</a></th><td>{fit:.1f}</td><td>#{rank} of {len(B.RESORTS)}</td><td>{E(why or "no month-specific bonus")}</td></tr>'
    import prices as _PR
    px = _PR.get(r["slug"]); SM = {1: "peak", 4: "shoulder", 7: "low"}
    best = sorted(range(12), key=lambda i: -B.mfit(r, i)[0])[:3]
    if px:
        pn = {k: round(v / 3) for k, v in px.items()}
        rows = rows.replace("</td></tr>", "</td><td>—</td></tr>")
        for i, k in SM.items():
            if k in pn: rows = rows.replace(f'{B.MONTHS[i][0]}</a></th>', f'{B.MONTHS[i][0]}</a></th>', 1)
        cells = rows.split("</tr>")
        for i, k in SM.items():
            if k in pn: cells[i] = cells[i][: cells[i].rfind("<td>—</td>")] + f"<td>US${pn[k]:,}/night</td>"
        rows = "</tr>".join(cells)
        lo, hi = min(pn, key=pn.get), max(pn, key=pn.get)
        lab = {"peak": "February", "shoulder": "May", "low": "August"}
        ptxt = (f'<p>Price snapshots for {E(r["name"])} (cheapest stay on Booking.com for 2 adults, 3 nights, captured {_PR.CAPTURED}): '
                + ", ".join(f'{lab[k]} 2027 <b>US${pn[k]:,}</b> a night' for k in ("peak", "shoulder", "low") if k in pn)
                + (f'. {lab[lo]} was the cheapest of the three, {round(100 * (1 - pn[lo] / pn[hi]))}% below {lab[hi]}' if lo != hi else "")
                + f'; its month fit was {B.mfit(r, [i for i, k in SM.items() if k == lo][0])[0]:.1f} in {lab[lo]} against {B.mfit(r, [i for i, k in SM.items() if k == hi][0])[0]:.1f} in {lab[hi]}. Prices change daily — these are dated snapshots, not quotes.</p>')
        head_px = '<th scope="col">Price snapshot</th>'
    else:
        ptxt = ""; head_px = ""
    ctxt = ""
    c = __import__("hotelpages").coords(r)
    if c:
        CL = json.load(open(os.path.join(_D, "climate.json")))["months"][:3]
        ST = {"43555": (4.1918, 73.5291), "43599": (-0.6933, 73.1556), "43533": (6.7442, 73.1705)}
        km = __import__("hotelpages").km
        st = min(CL, key=lambda x: km(c, ST[x["wmo_id"]]))
        V = st["values"]; mn = list(V)
        dry = min(mn, key=lambda k: V[k]["rain_mm"]); wet = max(mn, key=lambda k: V[k]["rain_mm"])
        ctxt = (f'<p>The nearest official climate station to {E(r["name"])} is <b>{E(st["station"])}</b>, about {round(km(c, ST[st["wmo_id"]]))} km away '
                f'(WMO 1991–2020 normals). There, the driest month is {dry} ({V[dry]["rain_mm"]:.0f} mm of rain) and the wettest {wet} ({V[wet]["rain_mm"]:.0f} mm); '
                f'in this resort\'s three strongest months it averages ' + ", ".join(f'{B.MONTHS[i][0][:3]} {V[B.MONTHS[i][0][:3]]["rain_mm"]:.0f} mm' for i in best if B.MONTHS[i][0][:3] in V)
                + f'. Full tables in the <a href="/blog/maldives-weather-by-month/">weather guide</a>.</p>')
    return (f'<div class="panel" id="month-table"><h2>{E(r["name"])} month by month</h2>'
            f'<p>Our month-fit score for {E(r["name"])} starts from its overall score ({r["score"]}/100) and adds what changes with the calendar for this resort: '
            f'manta, whale-shark and surf seasons in {E(r["atoll"])} Atoll, school holidays if it has a kids\' club, low-season value and how short the transfer is in the wet months. '
            f'Its three strongest months are <b>{", ".join(B.MONTHS[i][0] for i in best)}</b>. The rank column shows where it places among all {len(B.RESORTS)} resorts we score in that month.</p>'
            f'<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Month</th><th scope="col">Fit</th><th scope="col">Rank that month</th><th scope="col">Why</th>{head_px}</tr></thead><tbody>{rows}</tbody></table></div>{ptxt}{ctxt}</div>')


# ---------- the guide ----------
def _guide(R):
    rs = sorted(R, key=lambda r: (-access_level(r["slug"]), -len(bk_access(r["slug"])), r["rank"]))
    lvl = {2: "Several features / official statement", 1: "Some features listed", 0: "None listed"}
    rows = ""
    for r in rs:
        s = r["slug"]; bk = bk_access(s)
        rows += (f'<tr><th scope="row"><a href="/resorts/{s}/facilities/#access">{E(r["name"])}</a></th><td>{lvl[access_level(s)]}</td>'
                 f'<td>{E(", ".join(bk)) if bk else ("—" if s in BD else "no Booking.com list")}</td><td>{"yes" if AC.get(s, {}).get("facts") else "—"}</td><td>{E(r["transfer"])}</td></tr>')
    n2 = sum(1 for r in R if access_level(r["slug"]) == 2); n0 = sum(1 for r in R if access_level(r["slug"]) == 0)
    off = "".join(f'<h3><a href="/resorts/{s}/facilities/#access">{E(next(x["name"] for x in R if x["slug"] == s))}</a></h3><ul class="ticks">' + "".join(f"<li>{E(f)}</li>" for f in v["facts"]) + "</ul>" + _srcs(v.get("src") or [])
                  for s, v in sorted(AC.items(), key=lambda kv: next((x["rank"] for x in R if x["slug"] == kv[0]), 99)) if any(x["slug"] == s for x in R))
    return f'''
<p>Most Maldives resorts are flat, sandy islands — which helps — but every trip also involves boats, seaplanes or jetties, and resorts publish very little about accessibility. We read what each of the {len(R)} resorts we score says on its own pages and what its Booking.com listing names, and put it in one table. <b>{n2}</b> resorts list several accessibility features or publish an official statement; <b>{n0}</b> list none at all. A missing feature is not proof it is absent: always confirm with the resort in writing before you book.</p>
<h2>Every resort: accessibility features listed</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Level</th><th scope="col">Booking.com lists</th><th scope="col">Official statement</th><th scope="col">Transfer</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="srcs">Booking.com facility lists via the Booking.com connector (checked {CHECKED}); official statements below with their links.</p>
<h2>What resorts officially say</h2>
<p>Only a few resorts publish concrete accessibility information. Amilla Maldives is the most detailed (it holds Inclucare certification). Some brand pages state the opposite of what you might hope — for example a Marriott property page saying no accessible rooms can be booked online — and we show those statements as written.</p>
{off}
<h2>Airport and seaplane assistance</h2>
<p>Velana International Airport and the seaplane operators publish their own rules. The key one: tell the airline and the transfer operator about any mobility needs when you book, not at the airport.</p>
{_transport_html()}
<h2>Questions to ask a resort before booking</h2>
<ul class="ticks"><li>Is there a villa category with step-free access from the path, and how wide are the doors?</li><li>Is the shower walk-in, with a seat and grab rails? Is the toilet raised?</li><li>Are paths hard-packed sand, boardwalk or paving, and are buggies available on request at all hours?</li><li>How far is an overwater villa from the island along the jetty, and is the jetty level?</li><li>How do guests board the seaplane or speedboat, and can staff assist with a wheelchair?</li><li>Do restaurants, spa and pool have ramps or a pool hoist, and how much notice do they need?</li></ul>
<p>Shortlist the resorts with the most listed features, then compare transfers in the <a href="/map/">resort finder</a> (filter by speedboat to avoid seaplane boarding) and ask the <a href="/expert/">Maldives Expert</a> which ones suit your trip.</p>'''


POSTS = [dict(slug="maldives-accessible-resorts", cat="Planning", date="2026-12-01",
              title="Accessible Maldives resorts: wheelchair access, adapted villas and transfers, resort by resort",
              desc="Which Maldives resorts list wheelchair access, grab rails and accessible villas — every resort we score from official pages and Booking.com, plus airport and seaplane assistance rules.",
              body=_guide,
              faq=[("Are Maldives resorts wheelchair accessible?", "Some are: resort islands are mostly flat, but only a minority list accessibility features. Amilla Maldives publishes the most detail, including Inclucare certification and easy-access villas."),
                   ("Can a wheelchair user take a seaplane in the Maldives?", "Manta Air says special assistance must be requested and confirmed at booking and that wheelchairs are carried free; passengers who cannot travel independently generally need a companion."),
                   ("Does Velana airport offer wheelchair assistance?", "Yes. Velana International Airport says a free wheelchair service with an attendant is available on request through your airline or at the PRM desks at terminal entrances."),
                   ("Which transfer is easiest with reduced mobility?", "Resorts reached by speedboat from the airport avoid seaplane boarding; ask each operator how they help guests board.")],
              takeaways=["Every resort we score, with the accessibility features its Booking.com listing names and any official statement.",
                         "Amilla Maldives publishes the most detail; several brand pages say accessible rooms cannot be booked online.",
                         "Velana airport offers a free wheelchair service; Manta Air needs assistance requested at booking."])]


def kb_resort(slug):
    out = []
    h = HR.get(slug)
    if h: out.append("House reef detail (official): " + "; ".join(f"{lab}: {h[k]}" for k, lab in REEF_ROWS if h.get(k)) + (f"; marine life named: {', '.join(h['life'])}" if h.get("life") else ""))
    bk = bk_access(slug)
    if bk: out.append("Accessibility features listed on Booking.com: " + ", ".join(bk))
    elif slug in BD: out.append("Accessibility: the Booking.com listing names no accessibility features (ask the resort)")
    if AC.get(slug, {}).get("facts"): out.append("Accessibility (official): " + " ".join(AC[slug]["facts"]))
    if VID.get(slug): out.append(f'Official video on YouTube: "{VID[slug]["title"]}" by {VID[slug]["channel"]}, embedded on the resort page')
    return out


def kb_map():
    return {"/blog/maldives-accessible-resorts/": [f'{t["who"]}: {t["fact"]}' for t in TRANSPORT]}


def tip_form(r):
    "ROADMAP 100: moderated 'I stayed here' tips; hidden until /api/tip reports the store is enabled"
    return (f'<!--nc--><div class="panel tipbox" id="stayed" hidden data-slug="{E(r["slug"])}"><h2>Stayed at {E(r["name"])}? Share one tip</h2>'
            '<p>One practical tip for future guests — the best villa row, a dish, the reef entry, a transfer detail. We read every tip before publishing; no links, no names of staff.</p>'
            '<form class="tipform"><label>Your tip<textarea name="tip" rows="4" minlength="40" maxlength="1200" required></textarea></label>'
            '<label>When did you stay? (month and year)<input name="when" maxlength="20" placeholder="e.g. March 2026"></label>'
            '<label>First name (optional)<input name="name" maxlength="40" autocomplete="given-name"></label>'
            '<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>'
            '<button class="btn btn-primary" type="submit">Send tip for review</button> <span class="tipmsg" role="status"></span></form></div><!--/nc-->')
