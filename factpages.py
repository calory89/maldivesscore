"""Batch 20 (ROADMAP 11-18, 27-28): official-source fact blocks for resort sub-pages.
facts.json holds per-resort facts researched from resort websites / operator press sites, one src URL per
object. Prices are stripped by rule. This module only renders what is there; missing facts are simply absent.
"""
import json, os, re, html
from urllib.parse import urlparse

F = json.load(open("facts.json")) if os.path.exists("facts.json") else {}
F.pop("_meta", None)
CHECKED = "30 November 2026"
E = lambda s: html.escape(str(s), quote=True)
SKIPK = re.compile(r"^(src.*|name|description)$")


import datetime as _dt
def _hdate(iso): d = _dt.date.fromisoformat(iso); return f"{d.day} {d.strftime('%B %Y')}"
_OBJDATE = {}  # Batch 26 (ROADMAP 97): per-resort "last verified" date on every fact block
for _s, _f in F.items():
    _d = _hdate(_f["checked"]) if isinstance(_f.get("checked"), str) else CHECKED
    for _v0 in _f.values():
        _OBJDATE[id(_v0)] = _d
        if isinstance(_v0, list):
            for _y in _v0: _OBJDATE[id(_y)] = _d


def checked(slug):
    f = F.get(slug) or {}
    return _hdate(f["checked"]) if isinstance(f.get("checked"), str) else CHECKED


def get(slug): return F.get(slug) or {}


def _v(x):
    if x is True: return "Yes"
    if x is False: return "No"
    if isinstance(x, list): return ", ".join(_v(y) for y in x)
    return str(x)


def _lab(k): return {"m2": "m²", "padi": "PADI"}.get(k, k.replace("_m2", " (m²)").replace("_", " ").capitalize())


def srcs(*objs):
    out = []
    for o in objs:
        if isinstance(o, dict):
            for k, v in o.items():
                if k.startswith("src") and isinstance(v, str) and v not in out: out.append(v)
        elif isinstance(o, list):
            for y in o:
                for u in srcs(y):
                    if u not in out: out.append(u)
    return out


def srcline(*objs):
    u = srcs(*objs)
    if not u: return ""
    dt = next((_OBJDATE[id(o)] for o in objs if id(o) in _OBJDATE), CHECKED)
    return '<p class="muted fsrc">Official sources (last verified ' + dt + '): ' + " · ".join(f'<a href="{E(x)}" rel="nofollow noopener" target="_blank">{E(urlparse(x).netloc.replace("www.", "") + (urlparse(x).path.rstrip("/")[-38:] or "/"))}</a>' for x in u[:8]) + "</p>"


def kv(o):
    if not isinstance(o, dict): return ""
    rows = [(k, v) for k, v in o.items() if not SKIPK.match(k) and v not in (None, "", [])]
    if not rows: return ""
    return '<dl class="kv">' + "".join(f"<dt>{E(_lab(k))}</dt><dd>{E(_v(v))}</dd>" for k, v in rows) + "</dl>"




# ---------- villas ----------
def villas(r):
    f = get(r["slug"]); vs = f.get("villas") or []
    if not vs: return ""
    n = E(r["name"])
    sizes = [v["size_m2"] for v in vs if isinstance(v.get("size_m2"), (int, float))]
    pools = sum(1 for v in vs if v.get("private_pool") is True)
    rows = "".join(
        f'<tr><th scope="row">{E(v["name"])}{" ×" + str(v["count"]) if v.get("count") else ""}</th><td data-l="Size (m²)">{E(v.get("size_m2", "—"))}</td>'
        f'<td data-l="Private pool">{"Yes" if v.get("private_pool") is True else "No" if v.get("private_pool") is False else "—"}{" (" + str(v["pool_m2"]) + " m²)" if v.get("pool_m2") else ""}</td>'
        f'<td data-l="Bedrooms">{E(v.get("bedrooms", "—"))}</td><td data-l="Setting">{E((v.get("setting") or "—").capitalize())}</td><td data-l="Sleeps">{E(v.get("max_occupancy") or v.get("occupancy_note") or "—")}</td></tr>' for v in vs)
    notes = sorted({v.get("size_note") for v in vs if v.get("size_note")})
    desc = "".join(f'<li><b>{E(v["name"])}</b> — {E(v["description"])}{" " + E(v["pool_note"]) + "." if v.get("pool_note") else ""}</li>' for v in vs if v.get("description"))
    t = f.get("totals") or {}
    big = max(vs, key=lambda v: v.get("size_m2") or 0); small = min(vs, key=lambda v: v.get("size_m2") or 1e9)
    intro = (f'<p>{n} publishes <b>{len(vs)} villa categories</b>'
             + (f' (<b>{t["villas"]} villas</b> in total)' if isinstance(t.get("villas"), int) else "")
             + (f', from <b>{small["size_m2"]} m²</b> ({E(small["name"])}) to <b>{big["size_m2"]} m²</b> ({E(big["name"])})' if sizes else "")
             + f'. <b>{pools}</b> of them come with a private pool. Below is every category with the size, pool, bedrooms, setting and occupancy exactly as the resort states them.</p>')
    return (f'<div class="panel" id="villa-facts"><h2>Every villa at {n}: size, pool &amp; occupancy</h2>{intro}'
            f'<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Villa</th><th scope="col">m²</th><th scope="col">Private pool</th><th scope="col">Bedrooms</th><th scope="col">Setting</th><th scope="col">Sleeps</th></tr></thead><tbody>{rows}</tbody></table></div>'
            + (f'<p class="muted">Size basis: {E("; ".join(notes[:3]))}.</p>' if notes else "")
            + f'<h3>What each villa is like</h3><ul class="ticks">{desc}</ul>' + srcline(vs, t, f.get("villas_note")) + "</div>"
            + _villa_verdict(r, vs))


def _villa_verdict(r, vs):
    n = E(r["name"])
    pool = [v for v in vs if v.get("private_pool") is True and (v.get("bedrooms") in (1, "1"))]
    sized = [v for v in pool if isinstance(v.get("size_m2"), (int, float))]
    if not sized: return ""
    entry = min(sized, key=lambda v: v["size_m2"])
    water = [v for v in sized if (v.get("setting") or "") in ("overwater", "lagoon")]
    beach = [v for v in sized if (v.get("setting") or "") in ("beach", "island")]
    fam = [v for v in vs if isinstance(v.get("bedrooms"), int) and v["bedrooms"] >= 2]
    li = [f'<li><b>Entry point with a pool:</b> {E(entry["name"])} ({entry["size_m2"]} m²) — the smallest one-bedroom with its own pool, usually the lowest rate.</li>']
    if water: w = min(water, key=lambda v: v["size_m2"]); li.append(f'<li><b>Cheapest way to sleep over the water:</b> {E(w["name"])} ({w["size_m2"]} m²).</li>')
    if beach: b = max(beach, key=lambda v: v["size_m2"]); li.append(f'<li><b>Most space on the beach (one bedroom):</b> {E(b["name"])} ({b["size_m2"]} m²).</li>')
    if fam: fm = min(fam, key=lambda v: v.get("size_m2") or 1e9); li.append(f'<li><b>Smallest multi-bedroom option for families or friends:</b> {E(fm["name"])} ({fm["bedrooms"]} bedrooms{", " + str(fm["size_m2"]) + " m²" if fm.get("size_m2") else ""}).</li>')
    return (f'<div class="panel" id="best-room"><h2>Which villa to book at {n}</h2><p>Our reading of the official villa list (sizes as published; rates vary by date, so compare live prices before you choose):</p><ul class="ticks">{"".join(li)}</ul></div>')


# ---------- restaurants & meal plans ----------
def restaurants(r):
    f = get(r["slug"]); rs = f.get("restaurants") or []; mp = f.get("meal_plans")
    out = ""
    if rs:
        rows = "".join(f'<tr><th scope="row">{E(x["name"])}{" (" + E(x["status"]) + ")" if x.get("status") else ""}</th><td data-l="Cuisine">{E(x.get("cuisine", "—"))}</td><td data-l="Meals / hours">{E(_v(x.get("hours") or x.get("meals") or "—"))}</td><td data-l="Setting">{E(x.get("setting", "—"))}</td><td data-l="Dress code">{E(x.get("dress_code") or ("Adults only" if x.get("adults_only") else "—"))}</td></tr>' for x in rs)
        desc = "".join(f'<li><b>{E(x["name"])}</b> — {E(x["description"])}{" " + E(x["adults_note"]) if x.get("adults_note") else ""}</li>' for x in rs if x.get("description"))
        out += (f'<div class="panel" id="dining-facts"><h2>All {len(rs)} venues at {E(r["name"])}, from the official dining pages</h2>'
                f'<p>Cuisine, meals or opening hours, setting and dress code as the resort publishes them. Hours change by season — check on arrival.</p>'
                f'<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Venue</th><th scope="col">Cuisine</th><th scope="col">Meals / hours</th><th scope="col">Setting</th><th scope="col">Dress code</th></tr></thead><tbody>{rows}</tbody></table></div>'
                f'<h3>What each venue is</h3><ul class="ticks">{desc}</ul>' + (f'<p class="muted">{E(f["restaurants_note"].get("text", ""))}</p>' if isinstance(f.get("restaurants_note"), dict) else "") + srcline(rs) + "</div>")
    if mp:
        out += f'<div class="panel" id="meal-plans"><h2>Meal plans at {E(r["name"])}</h2>{kv(mp)}<p>Read <a href="/blog/all-inclusive-maldives-resorts-guide/">how Maldives meal plans compare</a> before choosing half board, full board or all-inclusive.</p>{srcline(mp)}</div>'
    return out


def transfer(r):
    f = get(r["slug"]); t = f.get("transfer")
    if not t: return ""
    return f'<div class="panel" id="transfer-facts"><h2>Official transfer details</h2>{kv(t)}{srcline(t)}</div>'


def reef(r):
    f = get(r["slug"]); out = ""
    if f.get("house_reef"): out += f'<div class="panel" id="reef-facts"><h2>House reef: what the resort says</h2>{kv(f["house_reef"]) or ""}<p>{E(f["house_reef"].get("description", ""))}</p>{srcline(f["house_reef"])}</div>'
    if f.get("dive_centre"):
        d = dict(f["dive_centre"]); sites = d.pop("nearby_sites", None)
        sl = ""
        if isinstance(sites, list) and sites:
            sl = '<h3>Dive sites the centre lists</h3><ul class="ticks">' + "".join(f"<li>{E(_v(s) if not isinstance(s, dict) else ' — '.join(_v(v) for k, v in s.items() if not k.startswith('src')))}</li>" for s in sites) + "</ul>"
        elif sites: sl = f"<p>{E(_v(sites))}</p>"
        out += f'<div class="panel" id="dive-facts"><h2>Dive centre</h2>{kv(d)}{sl}{srcline(f["dive_centre"])}</div>'
    if f.get("surf"): out += f'<div class="panel"><h2>Surfing</h2>{kv(f["surf"])}{srcline(f["surf"])}</div>'
    return out


def kids(r):
    k = get(r["slug"]).get("kids_club")
    if not k: return ""
    return f'<div class="panel" id="kids-facts"><h2>{E(k.get("name", "Kids club"))}: ages, hours &amp; cost</h2>{kv(k)}<p class="muted">As stated by the resort; babysitting rates and teen programmes change, so confirm when you book.</p>{srcline(k)}</div>'


def spa(r):
    s = get(r["slug"]).get("spa_gym")
    if not s: return ""
    return f'<div class="panel" id="spa-facts"><h2>Spa, gym &amp; sports: official facts</h2>{kv(s)}{srcline(s)}</div>'


def sustain(r):
    f = get(r["slug"]); su = f.get("sustainability") or []; t = f.get("totals")
    out = ""
    if t: out += f'<div class="panel" id="key-facts"><h2>Key facts</h2>{kv(t)}{srcline(t)}</div>'
    if su: out += f'<div class="panel" id="sustainability"><h2>Sustainability &amp; marine programmes</h2><ul class="ticks">' + "".join(f"<li>{E(x.get('programme', ''))}</li>" for x in su) + f"</ul>{srcline(su)}</div>"
    return out


def faq(r):
    """extra FAQ pairs from official facts"""
    f = get(r["slug"]); q = []; n = r["name"]
    vs = f.get("villas") or []
    sz = [v for v in vs if isinstance(v.get("size_m2"), (int, float))]
    if sz:
        a, b = min(sz, key=lambda v: v["size_m2"]), max(sz, key=lambda v: v["size_m2"])
        q.append((f"How big are the villas at {n}?", f"From {a['size_m2']} m² ({a['name']}) to {b['size_m2']} m² ({b['name']}), as published by the resort."))
        q.append((f"How many villas at {n} have a private pool?", f"{sum(1 for v in vs if v.get('private_pool') is True)} of {len(vs)} categories."))
    if f.get("meal_plans"): q.append((f"Which meal plans does {n} offer?", _v(f["meal_plans"].get("offered") or f["meal_plans"].get("plans") or f["meal_plans"].get("included") or "See the restaurants page.")))
    k = f.get("kids_club") or {}
    if k.get("ages"): q.append((f"What ages is the kids' club at {n} for?", f"{k.get('name', 'The kids club')}: {_v(k['ages'])}" + (f"; hours {_v(k['hours'])}" if k.get("hours") else "") + (" — free of charge." if k.get("free") is True else ".")))
    d = f.get("dive_centre") or {}
    if d.get("operator"): q.append((f"Who runs the dive centre at {n}?", _v(d["operator"]) + (f" ({_v(d.get('affiliation') or d.get('certification'))})" if d.get("affiliation") or d.get("certification") else "") + "."))
    t = f.get("transfer") or {}
    if t.get("notes"): q.append((f"Are there transfer restrictions for {n}?", _v(t["notes"])))
    rs = f.get("restaurants") or []
    if rs:
        cu = sorted({x["cuisine"] for x in rs if x.get("cuisine")})
        q.append((f"What cuisines can you eat at {n}?", f"{len(rs)} venues on the official dining pages, covering: " + ", ".join(cu) + "."))
        ow = [x["name"] for x in rs if re.search("overwater|over water|over-water|floating|underwater", (x.get("setting") or "") + " " + (x.get("description") or ""), re.I)]
        if ow: q.append((f"Is there an overwater restaurant at {n}?", "Yes: " + ", ".join(ow) + "."))
        dc = sorted({x["dress_code"] for x in rs if x.get("dress_code")})
        if dc: q.append((f"Is there a dress code at {n}?", "The resort lists: " + ", ".join(dc) + "."))
    fam = [v for v in vs if isinstance(v.get("bedrooms"), int) and v["bedrooms"] >= 2]
    if fam: q.append((f"Does {n} have villas with two or more bedrooms?", f"Yes, {len(fam)} categories: " + ", ".join(f"{v['name']} ({v['bedrooms']} bedrooms)" for v in fam[:6]) + "."))
    wv = [v["name"] for v in vs if v.get("setting") in ("overwater", "lagoon")]
    if wv: q.append((f"Which villas at {n} are over the water?", ", ".join(wv) + "."))
    s = f.get("spa_gym") or {}
    if s.get("spa") or s.get("spa_name"): q.append((f"What is the spa at {n} called?", _v(s.get("spa") or s.get("spa_name")) + "."))
    sp = [k for k in ("tennis", "padel", "golf") if s.get(k)]
    if sp: q.append((f"Can you play {' or '.join(sp)} at {n}?", "; ".join(f"{k.capitalize()}: {_v(s[k])}" for k in sp) + "."))
    su = f.get("sustainability") or []
    if su: q.append((f"What does {n} do for sustainability?", "; ".join(x.get("programme", "") for x in su[:4]) + "."))
    return q


def kb_chunks(r):
    """plain-text facts for the Maldives Expert (kb.json)"""
    f = get(r["slug"]); n = r["name"]; url = f"/resorts/{r['slug']}/"; out = []
    if f.get("villas"):
        out.append((f"{n} villas: sizes, pools and occupancy", url + "villas/", "; ".join(f"{v['name']}: {v.get('size_m2', '?')} m², {'private pool' if v.get('private_pool') else 'no private pool' if v.get('private_pool') is False else 'pool not stated'}, {v.get('bedrooms', '?')} bedroom(s), {v.get('setting', '')}, sleeps {v.get('max_occupancy') or v.get('occupancy_note') or 'not stated'}" for v in f["villas"])))
    if f.get("restaurants"):
        out.append((f"{n} restaurants with cuisine and hours", url + "restaurants/", "; ".join(f"{x['name']}: {x.get('cuisine', '')}, {_v(x.get('hours') or x.get('meals') or '')}, {x.get('setting', '')}" + (f", dress code {x['dress_code']}" if x.get("dress_code") else "") for x in f["restaurants"])))
    for key, lab, sub in [("meal_plans", "meal plans", "restaurants/"), ("transfer", "transfer", "getting-there/"), ("house_reef", "house reef", "snorkelling-diving/"), ("dive_centre", "dive centre", "snorkelling-diving/"), ("kids_club", "kids club", "kids/"), ("spa_gym", "spa and gym", "spa-gym/"), ("totals", "key facts", "facilities/")]:
        o = f.get(key)
        if isinstance(o, dict): out.append((f"{n} {lab}", url + sub, "; ".join(f"{_lab(k)}: {_v(v)}" for k, v in o.items() if not k.startswith("src"))))
    pri = {"kids club": 0, "transfer": 1, "meal plans": 2, "dive centre": 3, "house reef": 4, "spa and gym": 5}
    out.sort(key=lambda t: next((v for k, v in pri.items() if t[0].endswith(k)), 9))
    if f.get("sustainability"): out.append((f"{n} sustainability", url + "facilities/", "; ".join(x.get("programme", "") for x in f["sustainability"])))
    return out


CSS = '''
.fsrc{font-size:12.5px;overflow-wrap:anywhere}.tscroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.tscroll .cmptable{min-width:620px}
'''


def glance(r):
    """resort main page: official facts at a glance, linking to the sub-pages"""
    f = get(r["slug"])
    if not f: return ""
    base = f"/resorts/{r['slug']}/"; li = []
    vs = [v for v in f.get("villas") or [] if isinstance(v.get("size_m2"), (int, float))]
    if vs:
        a, b = min(vs, key=lambda v: v["size_m2"]), max(vs, key=lambda v: v["size_m2"])
        li.append(f'<li><a href="{base}villas/"><b>Villas:</b></a> {len(f["villas"])} categories, {a["size_m2"]}–{b["size_m2"]} m², {sum(1 for v in f["villas"] if v.get("private_pool") is True)} with a private pool.</li>')
    if f.get("restaurants"): li.append(f'<li><a href="{base}restaurants/"><b>Dining:</b></a> {len(f["restaurants"])} venues with cuisine and hours.</li>')
    k = f.get("kids_club") or {}
    if k.get("name"): li.append(f'<li><a href="{base}kids/"><b>Kids:</b></a> {E(k["name"])}' + (f', ages {E(_v(k["ages"]))}' if k.get("ages") else "") + (" (free)" if k.get("free") is True else "") + ".</li>")
    d = f.get("dive_centre") or {}
    if d.get("operator"): li.append(f'<li><a href="{base}snorkelling-diving/"><b>Diving:</b></a> {E(_v(d["operator"]))}.</li>')
    t = f.get("transfer") or {}
    if t.get("notes"): li.append(f'<li><a href="{base}getting-there/"><b>Transfer rules:</b></a> {E(_v(t["notes"]))}</li>')
    if f.get("sustainability"): li.append(f'<li><a href="{base}facilities/"><b>Sustainability:</b></a> {len(f["sustainability"])} programmes listed by the resort.</li>')
    if not li: return ""
    import guides25 as _G25; _x = _G25.atoll_rec(r["atoll"])  # Batch 25
    if _x: li.append(f'<li><a href="{base}location/#aoff"><b>Atoll:</b></a> {E(r["atoll"])} — officially {E(_x["name"])} ({E(_x.get("code_letter") or "")}), the code on addresses and transfer tickets.</li>')
    li.append(f'<li><a href="{base}getting-there/#timeline"><b>Arrival:</b></a> step by step from Velana airport to the jetty ({E(r["transfer"].lower())}, ~{r["mins"]} min).</li>')
    return f'<div class="panel" id="official"><h2>📋 Official facts at a glance</h2><ul class="ticks">{"".join(li)}</ul><p class="muted fsrc">From the resort&#39;s own website, last verified {checked(r["slug"])}. Each line links to the page with the full detail and sources.</p></div>'


def vs_rows(a, b):
    fa, fb = get(a["slug"]), get(b["slug"])
    if not (fa and fb): return ""
    def sz(f):
        v = [x["size_m2"] for x in f.get("villas") or [] if isinstance(x.get("size_m2"), (int, float))]
        return f"{min(v)}–{max(v)} m²" if v else "—"
    def pools(f): return str(sum(1 for x in f.get("villas") or [] if x.get("private_pool") is True)) if f.get("villas") else "—"
    def kc(f): k = f.get("kids_club") or {}; return (k.get("name", "") + (f" ({_v(k['ages'])})" if k.get("ages") else "")) or "—"
    def dv(f): return _v((f.get("dive_centre") or {}).get("operator") or "—")
    def at(r):  # Batch 25: administrative atoll (census 2022)
        import guides25 as _G25; x = _G25.atoll_rec(r["atoll"])
        return f'{r["atoll"]}' + (f' — {x["name"]} ({x.get("code_letter")}), capital {x.get("capital")}' if x else "")
    rows = [("Atoll (official name)", at(a), at(b)), ("Villa categories", str(len(fa.get("villas") or [])) or "—", str(len(fb.get("villas") or [])) or "—"), ("Villa sizes", sz(fa), sz(fb)), ("Categories with a private pool", pools(fa), pools(fb)),
            ("Restaurants & bars", str(len(fa.get("restaurants") or [])), str(len(fb.get("restaurants") or []))), ("Kids club", kc(fa), kc(fb)), ("Dive centre", dv(fa), dv(fb)), ("Transfer", f'{a["transfer"]}, ~{a["mins"]} min', f'{b["transfer"]}, ~{b["mins"]} min')]
    return (f'<div class="panel" id="official-vs"><h2>Official facts side by side</h2><div class="tscroll"><table class="cmptable"><thead><tr><th scope="col">Fact</th><th scope="col">{E(a["name"])}</th><th scope="col">{E(b["name"])}</th></tr></thead><tbody>'
            + "".join(f'<tr><th scope="row">{E(x)}</th><td>{E(y)}</td><td>{E(z)}</td></tr>' for x, y, z in rows) + f'</tbody></table></div><p class="muted fsrc">From each resort&#39;s website, checked {CHECKED}. Details: <a href="/resorts/{a["slug"]}/villas/">{E(a["name"])} villas</a> · <a href="/resorts/{b["slug"]}/villas/">{E(b["name"])} villas</a> · <a href="/blog/maldives-airport-guide/">arriving at Velana airport</a>.</p></div>')

# ---------- couples / honeymoon (Batch 21, ROADMAP 19) ----------
import re as _re
_WATER = _re.compile(r"overwater|over the (lagoon|water|sea)|above the (lagoon|sea)|floating|underwater|undersea|lagoon", _re.I)
_SAND = _re.compile(r"beach|sand|by the sea|seaside", _re.I)


def couples(r):
    """derived only from the official facts: villas with pools, venues by the water, adults-only rules, spa"""
    f = get(r["slug"]); vs = f.get("villas") or []; rs = f.get("restaurants") or []
    if not vs and not rs: return ""
    n = E(r["name"]); li = []
    one = [v for v in vs if v.get("private_pool") is True and v.get("bedrooms") in (1, "1", None) and isinstance(v.get("size_m2"), (int, float))]
    ow = [v for v in one if (v.get("setting") or "").startswith(("overwater", "lagoon"))]
    bc = [v for v in one if (v.get("setting") or "") in ("beach", "island")]
    if ow:
        b = max(ow, key=lambda v: v["size_m2"]); li.append(f'<li><b>Overwater with your own pool:</b> {len(ow)} one-bedroom categor{"y" if len(ow)==1 else "ies"}; the largest is {E(b["name"])} ({b["size_m2"]} m²).</li>')
    if bc:
        b = max(bc, key=lambda v: v["size_m2"]); li.append(f'<li><b>Beach villa with a pool:</b> {E(b["name"])} ({b["size_m2"]} m²) gives the most room on the sand for two.</li>')
    wv = [x for x in rs if _WATER.search((x.get("setting") or "") + " " + (x.get("description") or ""))]
    sv = [x for x in rs if x not in wv and _SAND.search(x.get("setting") or "")]
    if wv: li.append(f'<li><b>Dinner over the water:</b> {", ".join(E(x["name"]) for x in wv[:4])}.</li>')
    if sv: li.append(f'<li><b>Toes-in-the-sand dining:</b> {", ".join(E(x["name"]) for x in sv[:4])}.</li>')
    ad = [x for x in rs if x.get("adults_only") or "adult" in (x.get("dress_code") or "").lower()]
    if ad: li.append(f'<li><b>Adults-only venues:</b> {", ".join(E(x["name"]) for x in ad)}.</li>')
    inv = [x for x in rs if _re.search(r"in[- ]villa|private dining|destination dining", (x.get("setting") or "") + " " + x.get("name", "") + " " + (x.get("description") or ""), _re.I)]
    if inv: li.append(f'<li><b>Private and in-villa dining:</b> {", ".join(E(x["name"]) for x in inv[:3])}.</li>')
    sp = f.get("spa_gym") or {}
    if sp.get("spa"): li.append(f'<li><b>Spa:</b> {E(_v(sp["spa"]))}.</li>')
    if r.get("adults"): li.append("<li><b>Adults-only island:</b> no children staying.</li>")
    else:
        k = f.get("kids_club") or {}
        if k.get("name"): li.append(f'<li><b>Families stay too:</b> the kids&#39; club ({E(k["name"])}) keeps children busy; ask for a villa away from the family zone if quiet matters.</li>')
    if len(li) < 2: return ""
    return (f'<div class="panel" id="couples"><h2>💑 {n} for couples and honeymooners</h2><p>What the official villa and dining lists offer two people:</p><ul class="ticks">{"".join(li)}</ul>'
            f'<p class="muted">Honeymoon perks and set-up dinners change by offer — ask the resort when you book. Compare in our <a href="/blog/maldives-honeymoon-guide/">honeymoon guide</a> and <a href="/best/honeymoon/">best honeymoon resorts</a>.</p></div>')



def timeline(r):
    """Roadmap 24: landing -> transfer -> arrival, built from the transfer type and the airport/TMA rules (travel.json)."""
    t = r["transfer"].lower(); m = r["mins"]
    steps = [("🛬", "Land at Velana (Malé)", "Immigration on the ground floor of T1. Your free IMUGA traveller declaration must be filed within 96 hours before arrival."),
             ("🧳", "Customs & meet the resort", "Collect bags, clear customs (no alcohol allowed in) and look for your resort's representative or counter.")]
    if "seaplane" in t:
        steps += [("🚌", "To the Noovilu seaplane terminal", "Check in for the seaplane; bags travel separately and you go by bus or resort vehicle to the seaplane terminal and its lounges."),
                  ("🛩️", f"Seaplane, about {m} min", "Twin Otter floatplane, daylight only — land at Velana by 15:30 to fly the same day. Luggage limit 20 kg + 5 kg.")]
    elif "domestic" in t or "flight" in t:
        steps += [("✈️", "Domestic flight", "Check in at the domestic terminal (T2): Maldivian's check-in opens 2 hours and closes 1 hour before departure."),
                  ("🚤", f"Boat to the island", f"Speedboat from the domestic airport to the resort jetty; the whole transfer takes about {m} min.")]
    else:
        steps += [("🚤", f"Speedboat, about {m} min", "Boats leave from the airport jetty; timings can change with marine weather.")]
    steps.append(("🏝️", f"Arrive at {r['name']}", "The resort team meets you at the jetty."))
    li = "".join(f'<li><span class="tl-i" aria-hidden="true">{i}</span><div><b>{E(h)}</b><p>{E(p)}</p></div></li>' for i, h, p in steps)
    return (f'<div class="panel" id="timeline"><h2>Your arrival, step by step</h2><ol class="tline">{li}</ol>'
            '<p class="muted">From the airport operator, Maldives Immigration and Trans Maldivian Airways rules; see the <a href="/blog/maldives-airport-guide/">Velana airport guide</a> and <a href="/blog/maldives-seaplane-guide/">seaplane guide</a>.</p></div>')


def family_plan(r):
    """Batch 43: kids-page planner built only from official facts already held (villas, transfer, meal plans, kids club)."""
    f = get(r["slug"]); n = E(r["name"]); out = ""
    vs = f.get("villas") or []
    def _occ(v):
        try: return int(v.get("max_occupancy"))
        except (TypeError, ValueError): return 0
    def _bd(v):
        b = v.get("bedrooms")
        return int(b) if isinstance(b, (int, float)) or (isinstance(b, str) and b.isdigit()) else 0
    adult_only = [v for v in vs if re.search(r"adults?[ -]only|adults 1[2-8]\+|18\+|16\+", (v.get("occupancy_note") or "") + " " + (v.get("description") or ""), re.I)]
    fam = [v for v in vs if v not in adult_only and (_occ(v) >= 4 or _bd(v) >= 2)]
    if fam and not r.get("adults"):
        fam.sort(key=lambda v: (_occ(v), _bd(v), v.get("size_m2") or 0))
        rows = "".join(f'<tr><th scope="row">{E(v["name"])}</th><td>{_bd(v) or "—"}</td><td>{_occ(v) or "—"}</td><td>{E(str(v.get("size_m2") or "—"))}{" m²" if v.get("size_m2") else ""}</td><td>{"Yes" if v.get("private_pool") is True else "No"}</td><td style="min-width:16em">{E((v.get("occupancy_note") or "")[:120])}</td></tr>' for v in fam[:12])
        small = min(fam, key=lambda v: (_occ(v), v.get("size_m2") or 9999)); big = max(fam, key=lambda v: (_occ(v), _bd(v)))
        txt = (f'{len(fam)} of the {len(vs)} villa categories that {n} publishes sleep four or more people or have two or more bedrooms. '
               f'The smallest family-capable option is the {E(small["name"])} (up to {_occ(small) or "?"} guests'
               + (f', {small["size_m2"]} m²' if small.get("size_m2") else "") + f'); the largest is the {E(big["name"])} (up to {_occ(big) or "?"} guests'
               + (f', {_bd(big)} bedrooms' if _bd(big) else "") + ').')
        if adult_only: txt += f' Note that {len(adult_only)} categor{"y is" if len(adult_only) == 1 else "ies are"} adults-only: ' + ", ".join(E(v["name"]) for v in adult_only[:4]) + '.'
        out += (f'<div class="panel" id="family-villas"><h2>Villas that fit a family at {n}</h2><p>{txt}</p><div class="tblwrap"><table class="cmptable"><thead><tr><th scope="col">Villa</th><th scope="col">Bedrooms</th><th scope="col">Max guests</th><th scope="col">Size</th><th scope="col">Private pool</th><th scope="col">Occupancy notes</th></tr></thead><tbody>{rows}</tbody></table></div>'
                f'<p class="muted">Occupancy as published by the resort; children usually count towards the maximum, and extra-bed rules differ by villa. <a href="/resorts/{r["slug"]}/villas/">All villa categories →</a></p>{srcline(*fam[:3])}</div>')
    t = f.get("transfer") or {}; mp = f.get("meal_plans") or {}
    bits = []
    if t.get("types"):
        bits.append(f'<li><b>Transfer:</b> {E(_v(t["types"]))}' + (f', about {t["duration_min"]} minutes' if t.get("duration_min") else "") + '. Seaplanes fly in daylight only, so a late international arrival with children can mean a night in Malé or Hulhumalé first.</li>' if "seaplane" in _v(t["types"]).lower() else f'<li><b>Transfer:</b> {E(_v(t["types"]))}' + (f', about {t["duration_min"]} minutes' if t.get("duration_min") else "") + '.</li>')
    if mp.get("offered"):
        bits.append(f'<li><b>Meal plans:</b> {E(_v(mp["offered"]))}. With children, a board plan fixes the biggest variable cost; check whether kids eat free or at a reduced rate on your dates.</li>')
    k = f.get("kids_club") or {}
    if isinstance(k, dict) and k.get("ages"): bits.append(f'<li><b>Kids&#39; club ages:</b> {E(_v(k["ages"]))}' + (f'; hours {E(_v(k["hours"]))}' if k.get("hours") else "") + '.</li>')
    if isinstance(k, dict) and k.get("babysitting") is not None: bits.append(f'<li><b>Babysitting:</b> {"offered (usually on request and charged)" if k.get("babysitting") is True else E(_v(k["babysitting"]))}.</li>')
    if isinstance(k, dict) and k.get("teen_club"): bits.append(f'<li><b>Teens:</b> {E(_v(k["teen_club"]))}.</li>')
    if bits and not r.get("adults"):
        out += f'<div class="panel" id="family-checklist"><h2>Planning {n} with children: the practical facts</h2><ul class="ticks">{"".join(bits)}</ul>{srcline(t, mp)}</div>'
    return out
