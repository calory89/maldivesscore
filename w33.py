"""Batch 33 (1-dec-2026): official spa/gym/yoga facts (wellness.json), calculated sunrise/sunset per resort,
local islands near each resort (local_islands_geo.json). Pure helpers used by batch33.py and expert.py."""
import json, math, os, datetime as _dt
from html import escape as E

_D = os.path.dirname(os.path.abspath(__file__))
WL = {k: v for k, v in json.load(open(os.path.join(_D, "wellness.json"))).items() if not k.startswith("_")}
LI = json.load(open(os.path.join(_D, "local_islands_geo.json")))["islands"]
DATES = [("20 Mar", (2027, 3, 20)), ("21 Jun", (2027, 6, 21)), ("23 Sep", (2027, 9, 23)), ("21 Dec", (2027, 12, 21))]
TZ = 5  # Maldives Time, UTC+5, no daylight saving


def _host(u):
    return u.split("//")[-1].split("/")[0].replace("www.", "")


def _srcs(L):
    return '<p class="fsrcs">Sources: ' + " · ".join(f'<a class="fsrc" href="{E(u)}" rel="nofollow noopener" target="_blank">{E(_host(u))}</a>' for u in L) + "</p>" if L else ""


# ---------- sun (NOAA solar calculator equations) ----------
def sun(lat, lng, y, m, d):
    "returns (sunrise, sunset, day_length_min, sunset_azimuth_deg) in local Maldives time (minutes after midnight)"
    n = _dt.date(y, m, d).timetuple().tm_yday
    g = 2 * math.pi / 365 * (n - 1)
    eq = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
           - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    la = math.radians(lat)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(dec)) - math.tan(la) * math.tan(dec)))
    noon = 720 - 4 * lng - eq + TZ * 60
    az = math.degrees(math.acos(math.sin(dec) / math.cos(la)))  # sunrise azimuth from north; sunset = 360 - az
    return noon - 4 * ha, noon + 4 * ha, 8 * ha, 360 - az


def _hm(x):
    x = int(round(x)); return f"{x // 60:02d}:{x % 60:02d}"


def _bearing(a):
    return ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][int(((a % 360) + 22.5) // 45) % 8]


def sun_rows(c):
    return [(lab, *sun(c[0], c[1], *ymd)) for lab, ymd in DATES]


def sun_panel(r, c):
    if not c: return ""
    rows = sun_rows(c)
    tr = "".join(f'<tr><th scope="row">{lab}</th><td>{_hm(a)}</td><td>{_hm(b)}</td><td>{int(dl // 60)} h {int(round(dl % 60)):02d} min</td><td>{az:.0f}° ({_bearing(az)})</td></tr>' for lab, a, b, dl, az in rows)
    lo = min(x[3] for x in rows); hi = max(x[3] for x in rows)
    n = E(r["name"])
    return (f'<div class="panel" id="sun"><h2>☀️ Sunrise, sunset and daylight at {n}</h2>'
            f'<p>Calculated for {n}\'s listing coordinates ({c[0]:.3f}° N, {c[1]:.3f}° E) in Maldives Time (UTC+5, no daylight saving). '
            f'This close to the equator the day barely changes: between {int(lo // 60)} h {int(round(lo % 60)):02d} min and {int(hi // 60)} h {int(round(hi % 60)):02d} min of daylight all year, '
            f'and the sunset point swings from about {rows[1][4]:.0f}° ({_bearing(rows[1][4])}) in late June to about {rows[3][4]:.0f}° ({_bearing(rows[3][4])}) in late December. Pick a west-facing villa or beach for sunsets and an east-facing one for sunrises; '
            f'the azimuth column tells you which way to look.</p>'
            f'<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Date (2027)</th><th scope="col">Sunrise</th><th scope="col">Sunset</th><th scope="col">Daylight</th><th scope="col">Sunset direction</th></tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p class="muted" style="font-size:13px">NOAA solar-position equations; times can differ by a minute or two from published tables. Seaplanes fly in daylight only, so sunset is also the cut-off for same-day seaplane transfers.</p></div>')


def kb_sun(c):
    if not c: return []
    rows = sun_rows(c)
    return ["Sunrise/sunset (calculated, Maldives Time UTC+5): " + "; ".join(f"{lab}: sunrise {_hm(a)}, sunset {_hm(b)}" for lab, a, b, dl, az in rows)]


# ---------- nearest resorts table ----------
def near_table(r, others, B):
    if not others: return ""
    tr = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/location/">{E(x["name"])}</a></th><td>{d:.0f} km</td><td>{E(x["atoll"])}</td><td>{E(x.get("transfer") or "")}{(" · ~" + str(x["mins"]) + " min") if x.get("mins") else ""}</td><td>{x["score"]}/100</td></tr>' for x, d in others[:8])
    return (f'<div class="panel" id="neighbours"><h2>The 8 resorts nearest to {E(r["name"])}</h2>'
            f'<p>Straight-line distance between listing coordinates, with each resort\'s own transfer from Malé and our score. Useful for a two-resort split stay or to compare like-for-like neighbours.</p>'
            f'<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Distance</th><th scope="col">Atoll</th><th scope="col">Transfer from Malé</th><th scope="col">Score</th></tr></thead><tbody>{tr}</tbody></table></div></div>')


# ---------- wellness ----------
ROWS = [("spa", "Spa"), ("gym", "Gym"), ("yoga", "Yoga & movement"), ("sports", "Sports & courts"), ("programmes", "Programmes")]


def wellness_panel(r, B=None):
    w = WL.get(r["slug"])
    if not w: return ""
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{E(w[k])}</td></tr>' for k, lab in ROWS if w.get(k))
    if w.get("spa_features"): rows += f'<tr><th scope="row">Facilities named</th><td>{E(", ".join(w["spa_features"]))}</td></tr>'
    return (f'<div class="panel" id="wellness-official"><h2>Spa, gym and yoga at {E(r["name"])}: what the resort publishes</h2>'
            f'<p>Paraphrased from {E(r["name"])}\'s own website and fact sheets, checked {"2 Dec 2026" if w.get("checked") == "2026-12-02" else "1 Dec 2026"}. Opening hours and programmes change; confirm before you book a treatment.</p>'
            f'<div class="tblwrap"><table class="tbl"><tbody>{rows}</tbody></table></div>{_srcs(w.get("src") or [])}</div>')


def wellness_brief(slug):
    w = WL.get(slug)
    return (w.get("spa") or w.get("gym")) if w else ""


def overwater_spa(slug):
    w = WL.get(slug) or {}
    t = " ".join([w.get("spa") or ""] + (w.get("spa_features") or [])).lower()
    return "overwater" in t or "over the water" in t or "above the" in t or "over the ocean" in t


def kb(slug):
    w = WL.get(slug)
    if not w: return []
    return ["Spa, gym and yoga (official): " + " ".join(w[k] for k, _ in ROWS if w.get(k)) + (f" Facilities: {', '.join(w['spa_features'])}." if w.get("spa_features") else "")]


def local_islands(c, km, maxkm=60):
    if not c: return []
    return [(km(c, (v["lat"], v["lng"])), n, v) for n, v in sorted(LI.items(), key=lambda t: km(c, (t[1]["lat"], t[1]["lng"]))) if km(c, (v["lat"], v["lng"])) <= maxkm]


def wellness_more(r, near):
    "Batch 33: resort-specific wellness Q&A (from wellness.json only) + the nearest resorts whose spa facts we hold"
    w = WL.get(r["slug"])
    if not w: return ""
    n = E(r["name"]); qa = []
    qa.append((f"Does {n} have an overwater spa?", "Yes. " + E(w["spa"]) if overwater_spa(r["slug"]) else "Its official pages do not describe overwater treatment rooms. " + E(w.get("spa") or "")))
    g = w.get("gym") or ""
    if g: qa.append((f"Is the gym at {n} open 24 hours?", ("Yes, the resort says so. " if "24" in g else "The resort does not say it is open around the clock. ") + E(g)))
    if w.get("yoga"): qa.append((f"Can you do yoga at {n}?", E(w["yoga"])))
    if w.get("programmes"): qa.append((f"Does {n} run wellness programmes?", E(w["programmes"])))
    out = '<div class="panel" id="wellness-qa"><h2>Quick answers</h2>' + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in qa) + "</div>"
    L = [(x, d) for x, d in near if WL.get(x["slug"], {}).get("spa")][:3]
    if L:
        out += (f'<div class="panel" id="spas-nearby"><h2>Spas at the nearest resorts we have checked</h2><ul class="ticks">'
                + "".join(f'<li><a href="/resorts/{x["slug"]}/spa-gym/">{E(x["name"])}</a> ({d:.0f} km): {E(WL[x["slug"]]["spa"])}</li>' for x, d in L) + "</ul></div>")
    return out
