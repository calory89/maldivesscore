"""Batch 32 (1-dec-2026): what each resort's own Booking.com listing says (transfer prices, child, meal-plan and
house rules), paraphrased in booking_terms.json with amounts and dates exactly as listed (captured 30 Nov 2026).
Panels for the getting-there, kids, restaurants and facilities sub-pages + Expert KB lines."""
import json, os, html
E = lambda s: html.escape(str(s if s is not None else ""), quote=True)
_D = os.path.dirname(os.path.abspath(__file__))
T = {k: v for k, v in json.load(open(os.path.join(_D, "booking_terms.json"))).items() if not k.startswith("_")}
CAP = "30 Nov 2026"


def _usd(x): return "included" if x == 0 else (f"US${x:,.0f}" if x is not None else "—")


def _note(r):
    return (f'<p class="muted" style="font-size:13px">Source: the property\'s own fine print on its Booking.com listing, captured {CAP}, '
            f'paraphrased by us; amounts and dates as listed. Rules change — confirm with {E(r["name"])} before you book.</p>')


def _ul(xs): return '<ul class="ticks">' + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul>"


def transfer_panel(r, B=None):
    t = T.get(r["slug"]) or {}
    tr, notes = t.get("transfers") or [], t.get("transfer_notes") or []
    if not tr and not notes: return ""
    n = E(r["name"])
    rows = "".join(f'<tr><th scope="row">{E(x.get("mode") or "Transfer").capitalize()}</th><td>{(str(x["minutes"]) + " min") if x.get("minutes") else "—"}</td>'
                   f'<td>{_usd(x.get("adult_usd"))}</td><td>{_usd(x.get("child_usd"))}{(" (ages " + E(x["child_ages"]) + ")") if x.get("child_ages") and x.get("child_usd") is not None else ""}</td>'
                   f'<td>{E(x.get("basis") or "—")}</td><td>{E(x.get("valid") or "—")}</td></tr>' for x in tr)
    priced = [x for x in tr if x.get("adult_usd")]
    lead = ""
    if priced:
        lo = min(priced, key=lambda x: x["adult_usd"])
        lead = (f'<p>The cheapest adult transfer {n} lists is the <b>{E(lo.get("mode"))}</b> at <b>{_usd(lo["adult_usd"])}</b> '
                f'{E(lo.get("basis") or "")}{(" (" + E(lo["valid"]) + ")") if lo.get("valid") else ""}. Transfers are usually charged on top of the room rate, '
                f'plus the Maldives taxes, so add them to any price you compare.</p>')
    tbl = (f'<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Transfer</th><th scope="col">Time</th><th scope="col">Adult</th>'
           f'<th scope="col">Child</th><th scope="col">Basis</th><th scope="col">Valid</th></tr></thead><tbody>{rows}</tbody></table></div>') if tr else ""
    return (f'<div class="panel" id="transfer-cost"><h2>💵 Transfer prices and rules for {n}</h2>{lead}{tbl}'
            + (f'<h3>Transfer rules on the listing</h3>{_ul(notes)}' if notes else "") + _note(r) + '</div>')


def kids_panel(r, B=None):
    t = T.get(r["slug"]) or {}
    k = t.get("kids_notes") or []
    if not k: return ""
    return f'<div class="panel" id="child-rules"><h2>👶 Child rules on {E(r["name"])}\'s listing</h2>{_ul(k)}{_note(r)}</div>'


def meal_panel(r, B=None):
    m = (T.get(r["slug"]) or {}).get("meal_notes") or []
    if not m: return ""
    return f'<div class="panel" id="meal-rules"><h2>🍽️ Meal plans and festive dinners: what the listing says</h2>{_ul(m)}{_note(r)}</div>'


def rules_panel(r, B=None):
    o = (T.get(r["slug"]) or {}).get("other_notes") or []
    if not o: return ""
    return f'<div class="panel" id="house-rules"><h2>📋 Booking conditions and house rules for {E(r["name"])}</h2>{_ul(o)}{_note(r)}</div>'


def kb(slug):
    t = T.get(slug)
    if not t: return []
    out = []
    if t.get("transfers"):
        out.append(f"Transfer prices on the resort's Booking.com listing (captured {CAP}): " + "; ".join(
            f'{x.get("mode")}{(" " + str(x["minutes"]) + " min") if x.get("minutes") else ""}: adult {_usd(x.get("adult_usd"))}, child {_usd(x.get("child_usd"))}{(" ages " + x["child_ages"]) if x.get("child_ages") else ""}, {x.get("basis") or ""} {x.get("valid") or ""}'.strip() for x in t["transfers"] if x.get("adult_usd") is not None or x.get("child_usd") is not None) or "no price listed")
    for key, lab in (("transfer_notes", "Transfer rules"), ("kids_notes", "Child rules"), ("meal_notes", "Meal-plan rules"), ("other_notes", "Booking conditions")):
        if t.get(key): out.append(f"{lab} (Booking.com listing, {CAP}): " + " ".join(t[key]))
    return out


def kb_guide():
    "cheapest listed shared transfer per resort, for the transfers guide doc"
    out = []
    for s, t in T.items():
        p = [x for x in t.get("transfers") or [] if x.get("adult_usd")]
        if p:
            lo = min(p, key=lambda x: x["adult_usd"])
            out.append(f'{s}: cheapest listed adult transfer {lo.get("mode")} {_usd(lo["adult_usd"])} {lo.get("basis") or ""} {lo.get("valid") or ""}'.strip())
    return out


import re as _re
FEST = _re.compile(r"gala|christmas|new year|festive|eve\b", _re.I)


def festive_panel(r, B=None):
    t = T.get(r["slug"]) or {}
    f = [x for x in (t.get("meal_notes") or []) + (t.get("other_notes") or []) if FEST.search(x)]
    if not f: return ""
    return (f'<div class="panel" id="festive"><h2>🎄 Christmas and New Year at {E(r["name"])}</h2>'
            f'<p>Late December is the most expensive fortnight of the Maldives year, and many resorts add compulsory gala dinners. '
            f'This is what {E(r["name"])} lists for the festive season:</p>{_ul(f)}{_note(r)}</div>')


def sea_panel(r, B=None):
    import hotelpages as HP
    s = HP.ATOLL_SEA.get(r["atoll"])
    if not s: return ""
    return (f'<div class="panel" id="atoll-seasons"><h2>🐋 Marine seasons around {E(r["name"])} ({E(r["atoll"])} Atoll)</h2><p>{E(s)}</p>'
            f'<p>Plan your dates around these seasons if seeing them matters more than the weather; see the <a href="/blog/maldives-marine-life-calendar/">marine-life calendar</a>.</p></div>')


def cheapest(slug):
    p = [x for x in (T.get(slug) or {}).get("transfers") or [] if x.get("adult_usd")]
    return min(p, key=lambda x: x["adult_usd"]) if p else None


def fare(slug):
    x = cheapest(slug)
    return f'{_usd(x["adult_usd"])} <span class="muted">({E(x.get("mode"))}, {E(x.get("basis") or "")})</span>' if x else '<span class="muted">not listed</span>'


def seaplane_range():
    v = [x["adult_usd"] for t in T.values() for x in t.get("transfers") or [] if x.get("adult_usd") and "shared seaplane" in (x.get("mode") or "") and "round" in (x.get("basis") or "")]
    return (min(v), max(v), len(v)) if v else None


def list_panel(rs, title):
    rows = "".join(f'<tr><th scope="row"><a href="/resorts/{r["slug"]}/getting-there/">{E(r["name"])}</a></th><td>{E(r["transfer"])}, ~{r["mins"]} min</td><td>{fare(r["slug"])}</td></tr>' for r in rs)
    return (f'<div class="panel" id="transfer-prices"><h2>{E(title)}</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Transfer</th><th scope="col">Cheapest listed adult fare</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="muted" style="font-size:13px">Fares from each resort\'s own Booking.com listing, captured {CAP}; usually charged on top of the room rate. All fares: <a href="/data/transfer-prices/">transfer-price table</a>.</p></div>')
