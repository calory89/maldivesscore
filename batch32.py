# ===== Batch 32 (1-dec-2026): German + Italian editions to all 63 resorts, Booking.com listing terms (transfer prices,
# child/meal/house rules) on four sub-page types + /data/transfer-prices/, house-reef detail for 7 more resorts.
import hotelpages as _HP32, terms32 as T32

_HP32.HOOKS.setdefault("getting-there", []).append(T32.transfer_panel)
_HP32.HOOKS.setdefault("kids", []).append(T32.kids_panel)
_HP32.HOOKS.setdefault("restaurants", []).append(T32.meal_panel)
_HP32.HOOKS.setdefault("facilities", []).append(T32.rules_panel)
_HP32.HOOKS.setdefault("getting-there", []).append(lambda r, B: '<p>Compare every resort\'s listed fares in our open <a href="/data/transfer-prices/">transfer-price table</a>.</p>' if T32.T.get(r["slug"], {}).get("transfers") else "")
_HP32.HOOKS.setdefault("best-time", []).append(T32.festive_panel)
_HP32.HOOKS.setdefault("best-time", []).append(T32.sea_panel)

_b32_resort0 = b29_resort


def b29_resort(r, page):
    page = _b32_resort0(r, page)
    x = T32.cheapest(r["slug"])
    if not x: return page
    box = (f'<div class="panel" id="transfer-fare"><h2>💵 Transfer cost</h2><p>{E(r["name"])} lists its cheapest adult transfer as the <b>{E(x.get("mode"))}</b> at '
           f'<b>{T32._usd(x["adult_usd"])}</b> {E(x.get("basis") or "")}{(" (" + E(x["valid"]) + ")") if x.get("valid") else ""}, usually on top of the room rate. '
           f'Child fares and rules: <a href="/resorts/{r["slug"]}/getting-there/#transfer-cost">getting there</a>. <span class="muted">Booking.com listing, captured {T32.CAP}.</span></p></div>')
    return page.replace('<div class="panel" id="villas">', box + '<div class="panel" id="villas">', 1)


_best_page32 = best_page


def best_page(b):
    rs = best_list(b)[:10]
    return _best_page32(b).replace('</main>', '<div class="wrap">' + T32.list_panel(rs, f"Transfer cost for this top 10") + '</div></main>', 1)


_atoll_page32 = atoll_page


def atoll_page(a):
    rs = sorted([x for x in RESORTS if x["atoll"] == a], key=lambda x: x["rank"])
    if not any(T32.cheapest(x["slug"]) for x in rs): return _atoll_page32(a)
    return _atoll_page32(a).replace('</main>', '<div class="wrap">' + T32.list_panel(rs, f"Transfer prices to {a} Atoll resorts") + '</div></main>', 1)


_vs_page32 = vs_page


def vs_page(a, b):
    return _vs_page32(a, b).replace('</main>', '<div class="wrap">' + T32.list_panel([a, b], "Transfer cost, side by side") + '</div></main>', 1)


_month_page32 = month_page


def month_page(i):
    page = _month_page32(i)
    if i != 11: return page
    fs = [r for r in sorted(RESORTS, key=lambda x: x["rank"]) if T32.festive_panel(r)]
    if not fs: return page
    lis = "".join(f'<li><a href="/resorts/{r["slug"]}/best-time/#festive">{E(r["name"])}</a></li>' for r in fs)
    return page.replace('</main>', f'<div class="wrap"><div class="panel" id="festive"><h2>🎄 Resorts that list Christmas or New Year gala rules</h2><p>{len(fs)} resorts we score publish festive-season rules (compulsory gala dinners, supplements or minimum stays) on their Booking.com listing. Check them before you book late December:</p><ul class="ticks">{lis}</ul></div></div></main>', 1)


_home_faq32 = home_faq


def home_faq():
    sr = T32.seaplane_range()
    if not sr: return _home_faq32()
    return _home_faq32() + [("How much does a seaplane transfer cost in the Maldives?", f'On the resorts\' own Booking.com listings (captured {T32.CAP}), a shared seaplane round trip costs from US${sr[0]:,.0f} to US${sr[1]:,.0f} per adult across {sr[2]} listed fares, usually on top of the room rate. Every fare, with child prices and validity dates, is in our open <a href="/data/transfer-prices/">transfer-price table</a>.')]


_blog_post32 = blog_post


def blog_post(p):
    page = _blog_post32(p)
    if p["slug"] not in ("seaplane-vs-speedboat", "maldives-trip-cost", "maldives-seaplane-guide"): return page
    sr = T32.seaplane_range()
    if not sr: return page
    box = (f'<div class="panel" id="transfer-fares"><h2>What resorts actually charge for transfers</h2><p>Across the {sr[2]} shared-seaplane round-trip fares the resorts we score publish on their Booking.com listings (captured {T32.CAP}), '
           f'the adult price runs from <b>US${sr[0]:,.0f}</b> to <b>US${sr[1]:,.0f}</b>. Speedboat resorts are usually cheaper to reach. Every fare, with child prices and validity, is in the open <a href="/data/transfer-prices/">transfer-price table</a>.</p></div>')
    return page.replace('</main>', f'<div class="wrap">{box}</div></main>', 1)
