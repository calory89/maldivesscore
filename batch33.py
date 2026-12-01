# ===== Batch 33 (1-dec-2026): house-reef detail for 27 more resorts (44 total), official spa/gym/yoga facts for the top 32,
# sunrise/sunset + 8-nearest-resorts on every location page, local islands on every map, wellness/reef/local-island data on every page type.
import hotelpages as _HP33, w33 as W33, guides29 as _G33


def _near33(r):
    c = _HP33.coords(r)
    if not c: return []
    return sorted(((x, _HP33.km(c, _HP33.coords(x))) for x in RESORTS if x is not r and _HP33.coords(x)), key=lambda t: t[1])


_HP33.HOOKS.setdefault("location", []).append(lambda r, B: W33.near_table(r, _near33(r), B))
_HP33.HOOKS.setdefault("location", []).append(lambda r, B: W33.sun_panel(r, _HP33.coords(r)))
_HP33.HOOKS.setdefault("spa-gym", []).append(W33.wellness_panel)
_HP33.HOOKS.setdefault("spa-gym", []).append(lambda r, B: W33.wellness_more(r, _near33(r)))
_HP33.HOOKS.setdefault("best-time", []).append(lambda r, B: (lambda c: f'<p>Daylight at {E(r["name"])}: sunrise around {W33._hm(W33.sun_rows(c)[0][1])} and sunset around {W33._hm(W33.sun_rows(c)[0][2])} in March, barely changing through the year. <a href="/resorts/{r["slug"]}/location/#sun">Sun times by season</a>.</p>' if c else "")(_HP33.coords(r)))

_b33_resort0 = b29_resort


def b29_resort(r, page):
    page = _b33_resort0(r, page)
    w = W33.wellness_brief(r["slug"]); h = _G33.HR.get(r["slug"])
    if not (w or h): return page
    box = '<div class="panel" id="official-brief"><h2>From the resort itself</h2><ul class="ticks">'
    if h: box += f'<li><b>House reef:</b> {E(h.get("entry") or h.get("depth") or h.get("conditions") or h.get("guided") or ("marine life named: " + ", ".join(h.get("life") or [])))} <a href="/resorts/{r["slug"]}/snorkelling-diving/#reef-detail">Reef detail</a></li>'
    if w: box += f'<li><b>Spa &amp; gym:</b> {E(w)} <a href="/resorts/{r["slug"]}/spa-gym/#wellness-official">Spa, gym &amp; yoga</a></li>'
    box += '</ul><p class="muted" style="font-size:13px">Paraphrased from the resort\'s official website; sources on each sub-page.</p></div>'
    return page.replace('<div class="panel" id="villas">', box + '<div class="panel" id="villas">', 1)


_best_page33 = best_page


def best_page(b):
    page = _best_page33(b)
    slug = b.get("slug") if isinstance(b, dict) else ""
    rs = best_list(b)[:10]
    if slug in ("gym-wellness", "spa", "wellness", "couples", "honeymoon"):
        L = [x for x in rs if W33.WL.get(x["slug"])]
        if L:
            tr = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/spa-gym/">{E(x["name"])}</a></th><td>{E(W33.WL[x["slug"]].get("spa") or "")}</td><td>{"Yes" if W33.overwater_spa(x["slug"]) else "—"}</td></tr>' for x in L)
            page = page.replace('</main>', f'<div class="wrap"><div class="panel" id="spa-facts"><h2>The spas in this list, in the resorts\' own words</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Spa (official)</th><th scope="col">Overwater treatments</th></tr></thead><tbody>{tr}</tbody></table></div><p class="muted">Official resort pages, checked 1 Dec 2026.</p></div></div></main>', 1)
    if slug in ("snorkelling", "diving", "house-reef", "families"):
        L = [x for x in rs if _G33.HR.get(x["slug"])]
        if L:
            tr = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/snorkelling-diving/#reef-detail">{E(x["name"])}</a></th><td>{E(_G33.HR[x["slug"]].get("entry") or _G33.HR[x["slug"]].get("conditions") or "—")}</td><td>{E(", ".join((_G33.HR[x["slug"]].get("life") or [])[:5]) or "—")}</td></tr>' for x in L)
            page = page.replace('</main>', f'<div class="wrap"><div class="panel" id="reef-facts"><h2>House reef access, in the resorts\' own words</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">How you get in</th><th scope="col">Marine life the resort names</th></tr></thead><tbody>{tr}</tbody></table></div></div></div></main>', 1)
    return page


_atoll_page33 = atoll_page


def atoll_page(a):
    page = _atoll_page33(a)
    rs = sorted([x for x in RESORTS if x["atoll"] == a], key=lambda x: x["rank"])
    cs = [_HP33.coords(x) for x in rs if _HP33.coords(x)]
    out = ""
    if cs:
        c = (sum(p[0] for p in cs) / len(cs), sum(p[1] for p in cs) / len(cs))
        li = W33.local_islands(c, _HP33.km, 45)
        if li:
            out += '<div class="panel" id="local-islands"><h2>Local islands near these resorts</h2><p>Inhabited islands with guest houses, measured from the middle of this atoll\'s resorts: ' + ", ".join(f'<a href="{v["guide"]}">{E(n)}</a> ({E(v["atoll"])}, ~{d:.0f} km)' for d, n, v in li) + '. Many resorts sell half-day visits.</p></div>'
    hr = [x for x in rs if _G33.HR.get(x["slug"])]; wl = [x for x in rs if W33.WL.get(x["slug"])]
    if hr or wl:
        out += (f'<div class="panel" id="official-coverage"><h2>Official detail we hold for {E(a)} resorts</h2><ul class="ticks">'
                + (f'<li>House-reef detail from the resort: ' + ", ".join(f'<a href="/resorts/{x["slug"]}/snorkelling-diving/#reef-detail">{E(x["name"])}</a>' for x in hr) + '</li>' if hr else "")
                + (f'<li>Spa, gym and yoga facts from the resort: ' + ", ".join(f'<a href="/resorts/{x["slug"]}/spa-gym/#wellness-official">{E(x["name"])}</a>' for x in wl) + '</li>' if wl else "")
                + '</ul></div>')
    return page.replace('</main>', f'<div class="wrap">{out}</div></main>', 1) if out else page


_vs_page33 = vs_page


def vs_page(a, b):
    page = _vs_page33(a, b)
    rows = ""
    for lab, f in (("House reef entry (official)", lambda x: (_G33.HR.get(x["slug"]) or {}).get("entry") or (_G33.HR.get(x["slug"]) or {}).get("conditions")),
                   ("Spa (official)", lambda x: (W33.WL.get(x["slug"]) or {}).get("spa")),
                   ("Gym (official)", lambda x: (W33.WL.get(x["slug"]) or {}).get("gym"))):
        va, vb = f(a), f(b)
        if va or vb: rows += f'<tr><th scope="row">{lab}</th><td>{E(va or "Not published")}</td><td>{E(vb or "Not published")}</td></tr>'
    if not rows: return page
    return page.replace('</main>', f'<div class="wrap"><div class="panel" id="own-words-vs"><h2>In their own words: reef, spa and gym</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col"></th><th scope="col">{E(a["name"])}</th><th scope="col">{E(b["name"])}</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted">Paraphrased from each resort\'s official website.</p></div></div></main>', 1)


_month_page33 = month_page


def month_page(i):
    page = _month_page33(i)
    y, m = 2027, i + 1
    a, b, dl, az = W33.sun(4.1918, 73.5291, y, m, 15)
    box = (f'<div class="panel" id="daylight"><h2>Daylight in the Maldives this month</h2><p>On the 15th, at Malé: sunrise <b>{W33._hm(a)}</b>, sunset <b>{W33._hm(b)}</b>, '
           f'{int(dl // 60)} h {int(round(dl % 60)):02d} min of daylight (calculated, Maldives Time UTC+5). Seaplanes only fly in daylight, so late international arrivals may need a night in Malé or a speedboat resort. '
           f'Each resort\'s own times are on its location page.</p></div>')
    return page.replace('</main>', f'<div class="wrap">{box}</div></main>', 1)


_home_faq33 = home_faq


def home_faq():
    return _home_faq33() + [("Which resorts have an overwater spa?", "Among the resorts whose spa facts we have checked on their official websites, overwater treatment rooms are published by " + ", ".join(x["name"] for x in sorted(RESORTS, key=lambda x: x["rank"]) if W33.overwater_spa(x["slug"]))[:900] + '. Details on each resort\'s spa &amp; gym page.')]


_blog_post33 = blog_post


def blog_post(p):
    page = _blog_post33(p)
    if p["slug"] == "maldives-wellness-yoga-retreats":
        L = [x for x in sorted(RESORTS, key=lambda x: x["rank"]) if W33.WL.get(x["slug"], {}).get("yoga")]
        if L:
            tr = "".join(f'<tr><th scope="row"><a href="/resorts/{x["slug"]}/spa-gym/">{E(x["name"])}</a></th><td>{E(W33.WL[x["slug"]]["yoga"])}</td></tr>' for x in L)
            page = page.replace('</main>', f'<div class="wrap"><div class="panel" id="yoga-official"><h2>Yoga at {len(L)} resorts, from their official pages</h2><div class="tblwrap"><table class="tbl"><tbody>{tr}</tbody></table></div></div></div></main>', 1)
    if p["slug"] in ("maldives-local-islands-island-by-island", "maldives-local-islands-guesthouses"):
        tr = ""
        for n, v in W33.LI.items():
            c = (v["lat"], v["lng"])
            near = sorted(((x, _HP33.km(c, _HP33.coords(x))) for x in RESORTS if _HP33.coords(x)), key=lambda t: t[1])[:3]
            tr += f'<tr><th scope="row">{E(n)}</th><td>{E(v["atoll"])}</td><td>' + ", ".join(f'<a href="/resorts/{x["slug"]}/">{E(x["name"])}</a> ({d:.0f} km)' for x, d in near) + '</td></tr>'
        page = page.replace('</main>', f'<div class="wrap"><div class="panel" id="island-resorts"><h2>The resorts closest to each local island</h2><p>Straight-line distances from the centre of each island\'s Booking.com guest-house listings to the resorts we score: handy for a split stay.</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Island</th><th scope="col">Atoll</th><th scope="col">Nearest scored resorts</th></tr></thead><tbody>{tr}</tbody></table></div></div></div></main>', 1)
    return page
