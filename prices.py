"""Dated Booking.com price snapshots (ROADMAP 21, 22). Values come only from prices.json,
which is filled from the Booking.com connector. Never invent or extrapolate a price."""
import json, os, html
from datetime import date

E = lambda s: html.escape(str(s), quote=True)
_P = json.load(open(os.path.join(os.path.dirname(__file__), "prices.json"))) if os.path.exists(os.path.join(os.path.dirname(__file__), "prices.json")) else {}
META = _P.get("_meta", {})
SEASONS = [("peak", "Peak (February)"), ("shoulder", "Shoulder (May)"), ("low", "Low / monsoon (August)")]


def _d(s):
    y, m, d = map(int, s.split("-")); return date(y, m, d).strftime("%-d %b %Y")


def stay(k):
    s = (META.get("stays") or {}).get(k)
    return f"{_d(s[0])} – {_d(s[1])}" if s else ""


CAPTURED = _d(META["captured"]) if META.get("captured") else ""


def get(slug):
    p = _P.get(slug) or {}
    return {k: p.get(k) for k, _ in SEASONS if isinstance(p.get(k), (int, float))}


def lowest(slug):
    p = get(slug); return min(p.values()) if p else None


def usd(x): return f"${x:,.0f}"


def basis():
    return (f"Cheapest room Booking.com returned for 2 adults, 3 nights, in USD, captured {CAPTURED}. "
            "A snapshot, not a quote — rates move daily and by villa.")


def table(r, aff):
    """per-resort price snapshot panel"""
    p = get(r["slug"])
    if not p: return ""
    n = E(r["name"])
    rows = "".join(f'<tr><th scope="row">{lab}</th><td data-l="Stay">{stay(k)}</td><td data-l="From / night">{usd(p[k]) if k in p else "No availability"}</td></tr>' for k, lab in SEASONS)
    cheap = min(p, key=p.get); dear = max(p, key=p.get)
    txt = ""
    if len(p) >= 2 and p[dear] > p[cheap]:
        pct = round(100 * (p[dear] - p[cheap]) / p[dear])
        txt = f'<p>On these dates the {dict(SEASONS)[cheap].split(" (")[0].lower()} stay was <b>{pct}% cheaper</b> per night than the {dict(SEASONS)[dear].split(" (")[0].lower()} stay.</p>'
    return (f'<div class="panel" id="prices"><h2>💲 What {n} cost on Booking.com (dated snapshot)</h2>'
            f'<table class="cmptable stack"><thead><tr><th scope="col">Season</th><th scope="col">Stay dates</th><th scope="col">From / night</th></tr></thead><tbody>{rows}</tbody></table>'
            f'{txt}<p class="muted fsrc">{E(basis())}</p>'
            f'<a class="btn btn-primary" href="{aff(r, "prices-snapshot")}" rel="nofollow sponsored noopener" target="_blank">Check today&#39;s price for your dates</a></div>')


def compare(rs, aff_unused=None):
    """price comparison table for a list of resorts (alternatives, vs, atoll pages)"""
    rows = [(r, get(r["slug"])) for r in rs]
    rows = [x for x in rows if x[1]]
    if len(rows) < 2: return ""
    body = "".join(f'<tr><th scope="row"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a></th>'
                   + "".join(f'<td data-l="{lab.split(" (")[0]}">{usd(p[k]) if k in p else "—"}</td>' for k, lab in SEASONS)
                   + f'<td data-l="Score">{r["score"]}</td></tr>' for r, p in rows)
    return ('<div class="tscroll"><table class="cmptable stack"><thead><tr><th scope="col">Resort</th>'
            + "".join(f'<th scope="col">{lab.split(" (")[0]}</th>' for _, lab in SEASONS)
            + f'<th scope="col">Score</th></tr></thead><tbody>{body}</tbody></table></div><p class="muted fsrc">From-price per night on Booking.com for 2 adults, 3 nights: {stay("peak")}, {stay("shoulder")}, {stay("low")}. Captured {CAPTURED}; rates change daily. Taxes, meals and transfers: <a href="/blog/maldives-trip-cost/">what a Maldives trip costs</a>.</p>')


def kb(r):
    p = get(r["slug"])
    if not p: return None
    return (f"{r['name']} price snapshot", f"/resorts/{r['slug']}/best-time/",
            "What it cost (how much, price per night): Booking.com from-price per night, 2 adults, 3 nights, captured " + CAPTURED + ": "
            + "; ".join(f"{lab} stay {stay(k)}: {usd(p[k])}" for k, lab in SEASONS if k in p))


def csv_rows(resorts):
    out = ["slug,name,peak_usd_per_night,shoulder_usd_per_night,low_usd_per_night,captured"]
    for r in resorts:
        p = get(r["slug"])
        if p: out.append(",".join([r["slug"], '"' + r["name"].replace('"', "'") + '"'] + [str(p.get(k, "")) for k, _ in SEASONS] + [META.get("captured", "")]))
    return "\n".join(out) + "\n"
