# ===== Batch 31 (1-dec-2026): German + Italian editions (lang.py), Spanish edition to all 63 resorts, opt-in price
# alerts (ROADMAP 72, switched on by Carlos), language links on every page type. exec'd inside build.py after batch29.py.
import hotelpages as _HP31

LANG_LINKS = {"time": {"es": ("/es/guias/mejor-epoca-para-viajar-a-maldivas/", "🇪🇸 Mejor época, mes a mes"), "de": ("/de/ratgeber/beste-reisezeit-malediven/", "🇩🇪 Beste Reisezeit, Monat für Monat"), "it": ("/it/guide/periodo-migliore-maldive/", "🇮🇹 Periodo migliore, mese per mese")},
              "tax": {"es": ("/es/guias/impuestos-tasas-maldivas/", "🇪🇸 Impuestos y tasas"), "de": ("/de/ratgeber/malediven-steuern-gebuehren/", "🇩🇪 Steuern & Gebühren"), "it": ("/it/guide/tasse-maldive-resort/", "🇮🇹 Tasse e imposte")},
              "home": {"es": ("/es/", "🇪🇸 Ranking en español"), "de": ("/de/", "🇩🇪 Ranking auf Deutsch"), "it": ("/it/", "🇮🇹 Classifica in italiano")}}


def lang_panel(key, title="Read this in your language"):
    L = LANG_LINKS[key]
    return f'<div class="panel langpanel" id="languages"><h2>{title}</h2><p>' + " · ".join(f'<a href="{u}" hreflang="{k}" lang="{k}">{t}</a>' for k, (u, t) in L.items()) + '</p></div>'


def alert_box(r, where):
    "ROADMAP 72: double opt-in price alert, hidden until /api/alert reports it is switched on"
    return (f'<!--nc--><div class="panel alertbox" id="price-alert" hidden data-slug="{E(r["slug"])}" data-name="{E(r["name"])}" data-where="{where}"><h2>🔔 Price alert for {E(r["name"])}</h2>'
            '<p>Get one email if our price snapshot for this resort drops below your nightly budget. Double opt-in, one-click unsubscribe, no newsletter.</p>'
            '<form class="tipform"><label>Your email<input type="email" name="email" maxlength="120" autocomplete="email" required></label>'
            '<label>Alert me below (US$ per night, before taxes)<input type="number" name="max" min="50" max="50000" step="10" inputmode="numeric" required></label>'
            '<label class="chk"><input type="checkbox" name="consent" required> Email me about this resort\'s price only. I can unsubscribe at any time.</label>'
            '<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>'
            '<button class="btn btn-primary" type="submit">Create alert</button> <span class="tipmsg" role="status"></span></form></div><!--/nc-->')


_HP31.HOOKS.setdefault("best-time", []).append(lambda r, B: alert_box(r, "best-time"))
_b29_resort0 = b29_resort


def b29_resort(r, page):
    page = _b29_resort0(r, page)
    return page.replace('<div class="panel" id="villas">', alert_box(r, "resort") + '<div class="panel" id="villas">', 1)


_month_page0 = month_page


def month_page(i):
    return _month_page0(i).replace('</main>', '<div class="wrap">' + lang_panel("time", "This month in Spanish, German or Italian") + '</div></main>', 1)


_home_faq31 = home_faq


def home_faq():
    return _home_faq31() + [("Is MaldivesScore available in other languages?", 'Yes. The full ranking of all 63 resorts and the key guides (best time, visa and IMUGA, taxes) are published in <a href="/es/" hreflang="es">Spanish</a>, <a href="/de/" hreflang="de">German</a> and <a href="/it/" hreflang="it">Italian</a>; every resort has a Spanish page and the top 20 have German and Italian pages, with the same official facts and sources as the English site. The Maldives Expert answers in the language you write in.')]


_best_page0 = best_page


def best_page(b):
    return _best_page0(b).replace('</main>', '<div class="wrap">' + lang_panel("home", "The full ranking in Spanish, German or Italian") + '</div></main>', 1)


_atoll_page0 = atoll_page


def atoll_page(a):
    return _atoll_page0(a).replace('</main>', '<div class="wrap">' + lang_panel("time", "When to go, in Spanish, German or Italian") + '</div></main>', 1)


_vs_page0 = vs_page


def vs_page(a, b):
    import json as _j
    tr = {c: _j.load(open(f"{c}_resorts.json")) for c in ("es", "de", "it")}
    links = []
    for x in (a, b):
        ls = [f'<a href="/{c}/resorts/{x["slug"]}/" hreflang="{c}" lang="{c}">{c.upper()}</a>' for c in ("es", "de", "it") if x["slug"] in tr[c]]
        if ls: links.append(f'<li>{E(x["name"])}: ' + " · ".join(ls) + '</li>')
    p = f'<div class="wrap"><div class="panel langpanel" id="languages"><h2>Both reviews in other languages</h2><ul>{"".join(links)}</ul></div></div>' if links else ""
    return _vs_page0(a, b).replace('</main>', p + '</main>', 1)
