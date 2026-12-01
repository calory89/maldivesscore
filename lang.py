# ===== Batch 31 (1-dec-2026): generic translated-edition engine (ROADMAP 92 German, 93 Italian, 83 hreflang).
# Same page set as the Spanish edition (es.py): home with the full ranking, all 63 resort pages (top 20 since Batch 31, all 63 since Batch 32), a guides hub and
# three key guides. Facts come from the same data files as the English site; only wording comes from a language pack
# (lang_de.py, lang_it.py). Villa and restaurant names stay as the resorts publish them.
# finish_hreflang() runs once after every edition is built and writes the full en/es/de/it/x-default cluster into
# every member page (English pages included), plus the visible language switcher on English pages.
import json, re, os, html

E = lambda s: html.escape(str(s), quote=True)
ALL = {}   # en path -> {code: path}  (filled by es.py PAIRS + every pack)
FLAG = {"es": ("🇪🇸", "Leer en español"), "de": ("🇩🇪", "Auf Deutsch lesen"), "it": ("🇮🇹", "Leggi in italiano")}


class Ed:
    def __init__(self, L):
        self.L = L; self.U = L.U; self.c = L.CODE
        self.TXT = json.load(open(f"{self.c}_resorts.json"))
        self.URLS = []; self.GUIDES = []

    # ---- helpers
    def has(self, r): return r["slug"] in self.TXT
    def rurl(self, r): return f"/{self.c}/resorts/{r['slug']}/" if self.has(r) else f"/resorts/{r['slug']}/"
    def hl(self, r): return "" if self.has(r) else ' hreflang="en"'
    def gurl(self, k): return f"/{self.c}/{self.L.GDIR}/{self.L.G[k][0]}/"
    def months(self, B, r): return ", ".join(self.L.MES[i] for i in B.rmonths(r))
    def link(self, r): return f'<a href="{self.rurl(r)}"{self.hl(r)}>{E(r["name"])}</a>'

    def head(self, B, title, desc, path, en_path, extra="", og=None):
        U = self.U; c = self.c
        if en_path: ALL.setdefault(en_path, {})[c] = path
        h = B.head(title, desc, path, extra + "<!--HREFLANG-->" + f'<meta property="og:locale" content="{self.L.LOCALE}">', og=og)
        h = h.replace('<html lang="en"', f'<html lang="{c}"', 1).replace(">Skip to content<", f">{U['skip']}<", 1)
        nav = (f'<nav id="mainnav" aria-label="{U["menu_main"]}"><a href="/{c}/#ranking">{U["nav_rank"]}</a><a href="{self.gurl("time")}">{U["nav_time"]}</a>'
               f'<a href="{self.gurl("tax")}">{U["nav_tax"]}</a><a href="/{c}/{self.L.GDIR}/">{U["nav_guides"]}</a><a href="/expert/" lang="en">Expert (EN)</a>'
               f'<a href="{en_path or "/"}" hreflang="en" lang="en">English</a></nav>')
        h = re.sub(r'<nav id="mainnav">.*?</nav>', nav, h, count=1, flags=re.S)
        h = h.replace('<a class="logo" href="/">', f'<a class="logo" href="/{c}/">', 1)
        h = re.sub(r'<a class="btn btn-primary" href="/#quiz" data-quiz>Find my resort</a><a class="mquiz"[^>]*>.*?</a>', f'<a class="btn btn-primary" href="/{c}/#ranking">{U["see_rank"]}</a>', h, count=1, flags=re.S)
        h = h.replace('aria-label="Search MaldivesScore (Ctrl+K)" title="Search — press / or Ctrl+K"', f'aria-label="{U["search_label"]}" title="{U["search_title"]}"', 1).replace("<span>Search</span>", f"<span>{U['search']}</span>", 1)
        h = h.replace('aria-label="Your shortlist"', f'aria-label="{U["shortlist"]}"', 1).replace('aria-label="Menu"', f'aria-label="{U["menu"]}"', 1)
        return h

    def foot(self, B):
        U = self.U; c = self.c; f = B.foot()
        tail = f[f.index("</footer>") + len("</footer>"):]
        bnav = (f'<nav class="bnav" aria-label="{U["quick"]}"><a href="/{c}/#ranking"><span aria-hidden="true">🏆</span>{U["nav_rank"]}</a><a href="/{c}/{self.L.GDIR}/"><span aria-hidden="true">📚</span>{U["nav_guides"]}</a>'
                f'<a href="/shortlist/"><span aria-hidden="true">♥</span>{U["fav"]} <i data-slc></i></a><a href="{self.gurl("tax")}"><span aria-hidden="true">💲</span>{U["prices"]}</a></nav>')
        langs = " · ".join(f'<a href="/{k}/" hreflang="{k}" lang="{k}">{FLAG[k][0]} {n}</a>' for k, n in (("es", "Español"), ("de", "Deutsch"), ("it", "Italiano")) if k != c)
        return bnav + f'''</main><footer><div class="wrap"><div class="cols"><div><a class="logo" href="/{c}/" style="color:#fff;opacity:1"><span class="dot"><i style="background:var(--navy);color:#fff">92</i></span><span>Maldives<b>Score</b></span></a><p style="max-width:340px;opacity:.75">{U["about"]}</p><p class="follow">{langs}</p></div>
<div><h2 class="fh">{U["f_here"]}</h2><a href="/{c}/">{U["home"]}</a><a href="/{c}/#ranking">{U["rank_all"]}</a><a href="/{c}/{self.L.GDIR}/">{U["all_guides"]}</a><a href="{self.gurl("time")}">{U["g_time"]}</a><a href="{self.gurl("visa")}">{U["g_visa"]}</a><a href="{self.gurl("tax")}">{U["g_tax"]}</a></div>
<div><h2 class="fh">{U["f_en"]}</h2><a href="/" hreflang="en">English homepage</a><a href="/best/" hreflang="en">Best for… rankings</a><a href="/atolls/" hreflang="en">Atolls</a><a href="/when-to-go/" hreflang="en">Month by month</a><a href="/expert/" hreflang="en">Maldives Expert (AI)</a></div>
<div><h2 class="fh">MaldivesScore</h2><a href="/methodology/" hreflang="en">{U["f_method"]}</a><a href="/editorial-standards/" hreflang="en">{U["f_std"]}</a><a href="/corrections/" hreflang="en">{U["f_corr"]}</a><a href="/methodology/#money" hreflang="en">{U["f_money"]}</a></div></div>
<p class="ftrust" aria-label="{U["promises_l"]}">{"".join(f"<span>✓ {p}</span>" for p in U["promises"])}</p>
<div class="legal">© {B.YEAR} MaldivesScore. {U["legal"]}</div></div></footer>''' + tail

    def write(self, B, path, content):
        content = B.a11y(content); g = vars(B)
        if "THEME_INIT" in g: content = content.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + g["THEME_INIT"], 1).replace('<button class="burger"', g["THEME_BTN"].replace("Switch to dark mode", self.U["dark"]) + '<button class="burger"', 1)
        p = os.path.join(B.OUT, path.strip("/"), "index.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(content); self.URLS.append(path)

    def faq_html(self, faqs): return f'<div class="panel" id="faq"><h2>{self.U["faq"]}</h2>' + "".join(f'<details class="faq"><summary>{E(q)}</summary><p>{a}</p></details>' for q, a in faqs) + '</div>'
    def faq_ld(self, faqs): return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": self.c, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}
    def ld(self, xs): return "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in xs)

    def bars(self, r):
        LAB = self.L.LAB; of = self.U["of"]
        return '<div class="bars">' + "".join(f'<div class="bar"><span>{LAB[k]}<b style="color:var(--ink)">{r["s"][k]}/10</b></span><i role="meter" aria-valuemin="0" aria-valuemax="10" aria-valuenow="{r["s"][k]}" aria-label="{LAB[k]}: {r["s"][k]} {of} 10"><b style="width:{r["s"][k]*10}%"></b></i></div>' for k in LAB) + '</div>'

    def fdate(self, d): return self.L.fdate(int(d[8:]), int(d[5:7]) - 1, d[:4])

    def price_panel(self, B, r):
        U = self.U; P = json.load(open("prices.json")); p = P.get(r["slug"]); meta = P["_meta"]
        if not p: return ""
        st = meta["stays"]; f = lambda d: self.L.fdate(int(d[8:]), int(d[5:7]) - 1, d[:4], short=True)
        rows = "".join(f'<tr><th scope="row">{lab}</th><td>{f(st[k][0])} – {f(st[k][1])}</td><td>{self.L.usd(p[k]) if p.get(k) else U["no_avail"]}</td></tr>' for k, lab in (("peak", U["peak"]), ("shoulder", U["shoulder"]), ("low", U["low"])))
        return (f'<div class="panel" id="price"><h2>💲 {U["price_h"]}</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">{U["season"]}</th><th scope="col">{U["dates"]}</th><th scope="col">{U["from_n"]}</th></tr></thead><tbody>{rows}</tbody></table></div>'
                f'<p class="muted fsrc">{U["price_note"].format(date=self.fdate(meta["captured"]), tax=self.gurl("tax"))}</p>'
                f'<p><a class="btn btn-primary" href="{B.aff(r, self.c + "-resort-price")}" rel="sponsored nofollow">{U["price_btn"]}</a></p></div>')

    # ---- resort page
    def resort_page(self, B, r):
        L, U = self.L, self.U; t = self.TXT[r["slug"]]; d = r["d"]; n = len(B.RESORTS); s = r["slug"]; c = self.c
        trf = L.TRF.get(r["transfer"], r["transfer"].lower()); LAB = L.LAB
        bk = B.BK.get(s) or {}; photos = bk.get("photos") or []
        gal = (f'<div class="panel" id="photos"><h2>📷 {U["photos"]}</h2><div class="esgal">' + "".join(f'<img src="{E(u)}" alt="{E(r["name"])}, {U["maldives"]} — {U["photo_n"].format(i=i+1)}" width="500" height="334" loading="{"eager" if i == 0 else "lazy"}"{" fetchpriority=\"high\"" if i == 0 else ""} decoding="async" referrerpolicy="no-referrer">' for i, u in enumerate(photos[:5])) + f'</div><p class="muted fsrc">{U["photo_cr"]}</p></div>') if photos else ""
        rest = d.get("restaurants") or []
        rest_rows = "".join(f'<tr><th scope="row">{E(x["name"])}</th><td>{E((t["rest"][i] if i < len(t["rest"]) else "") or x.get("style", ""))}</td></tr>' for i, x in enumerate(rest))
        strong = sorted(LAB, key=lambda k: -r["s"][k])[:3]; weak = min(LAB, key=lambda k: r["s"][k])
        bkscore = L.num(bk["score"]) if bk.get("score") else None
        late = U["late_sea"] if r["transfer"] == "Seaplane" else (U["late_boat"] if r["transfer"] in ("Speedboat", "Yacht") else U["late_flight"])
        rv = [x for x in sorted(B.RESORTS, key=lambda x: x["rank"]) if x is not r and self.has(x)]
        rv = sorted(rv, key=lambda x: -(len(set(x["tags"]) & set(r["tags"])) * 10 + x["score"] / 10 + (5 if x["atoll"] == r["atoll"] else 0)))[:3]
        bm = L.BESTM.get(r["atoll"], L.BESTM_DEF); nm = E(r["name"])
        faqs = [(U["q_worth"].format(n=r["name"]), U["a_worth"].format(n=nm, sc=r["score"], rk=r["rank"], tot=n, strong=", ".join(LAB[k].lower() for k in strong), why=E(t["why"]))),
                (U["q_get"].format(n=r["name"]), U["a_get"].format(trf=trf, m=r["mins"], late=late)),
                (U["q_when"].format(n=r["name"]), U["a_when"].format(at=L.at(r["atoll"]), bm=bm, mo=self.months(B, r)))]
        if t.get("kids"): faqs.append((U["q_kids"].format(n=r["name"]), E(t["kids"]) + "."))
        if t.get("reef"): faqs.append((U["q_reef"].format(n=r["name"]), E(t["reef"]) + " " + U["reef_note"].format(v=r["s"]["reef"])))
        if rest: faqs.append((U["q_rest"].format(n=r["name"]), U["a_rest"].format(k=len(rest), names=", ".join(E(x["name"]) for x in rest))))
        if r["atoll"] == "Baa": faqs.append((U["q_manta"].format(n=r["name"]), U["a_manta"]))
        faqs.append((U["q_tax"], U["a_tax"].format(tax=self.gurl("tax"))))
        if rv: faqs.append((U["q_alt"].format(n=r["name"]), U["a_alt"].format(u=self.rurl(rv[0]), n=E(rv[0]["name"]), sc=rv[0]["score"], at=L.at(rv[0]["atoll"]))))
        srcs = d.get("sources") or []
        ld = [{"@context": "https://schema.org", "@type": "Hotel", "name": r["name"], "inLanguage": c, "address": {"@type": "PostalAddress", "addressRegion": f"{r['atoll']} Atoll", "addressCountry": "MV"}, "url": f"{B.SITE}/{c}/resorts/{s}/", **({"image": photos[:3]} if photos else {}), **({"numberOfRooms": d["villa_count"]} if d.get("villa_count") else {}),
               "review": {"@type": "Review", "inLanguage": c, "author": {"@type": "Organization", "name": "MaldivesScore"}, "reviewRating": {"@type": "Rating", "ratingValue": r["score"], "bestRating": 100, "worstRating": 0}, "reviewBody": t["why"]}},
              B.crumbs_ld([(U["home"], f"/{c}/"), ("Resorts", f"/{c}/#ranking"), (r["name"], f"/{c}/resorts/{s}/")]), self.faq_ld(faqs)]
        title = U["r_title"].format(n=r["name"], y=B.YEAR, sc=r["score"])
        desc = U["r_desc"].format(n=r["name"], at=L.at(r["atoll"]), sc=r["score"], trf=trf)
        pre = f'<link rel="preload" as="image" href="{E(photos[0])}" fetchpriority="high">' if photos else ""
        villas = (U["villas_n"].format(n=nm, k=d["villa_count"]) + " " if d.get("villa_count") else "") + U["villas_cat"]
        body = f'''<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/{c}/">{U["home"]}</a> / <a href="/{c}/#ranking">Resorts</a> / {nm}</div>
<span class="pill">{U["rank_pill"].format(rk=r["rank"], tot=n)} · {L.at(r["atoll"])} · {L.TIER[r["tier"]]}</span><h1 style="font-size:clamp(32px,5vw,56px);margin:14px 0 10px">{nm}: {U["r_h1"]}</h1>
<p style="font-size:19px;opacity:.88;max-width:700px;margin:0">{E(t["why"])}</p>
<p class="btnrow" style="margin-top:18px"><a class="btn btn-primary" href="{B.aff(r, c + "-resort-hero")}" rel="sponsored nofollow">{U["hero_btn"]}</a> <a class="btn btn-ghost" href="/resorts/{s}/" hreflang="en" lang="en">Full review in English</a></p></div></section>
<section><div class="wrap"><div class="esgrid">
<div class="panel" id="summary"><h2>{U["summary"]}</h2><dl class="esfacts"><dt>{U["score"]}</dt><dd><b>{r["score"]}/100</b> ({U["rank_of"].format(rk=r["rank"], tot=n)})</dd><dt>{U["location"]}</dt><dd>{L.at(r["atoll"])}</dd><dt>{U["transfer"]}</dt><dd>{U["trf_line"].format(trf=trf[:1].upper() + trf[1:], m=r["mins"])}</dd>{f"<dt>Villas</dt><dd>{d['villa_count']}</dd>" if d.get("villa_count") else ""}{f"<dt>{U['bk_score']}</dt><dd>{bkscore}/10" + (f" ({U['reviews'].format(k=L.int_(bk['reviews']))})" if bk.get("reviews") else "") + "</dd>" if bkscore else ""}<dt>{U["highlight"]}</dt><dd>{E(t["hl"])}</dd><dt>{U["best_m"]}</dt><dd>{self.months(B, r)}</dd></dl></div>
<div class="panel" id="why"><h2>{U["why_h"].format(sc=r["score"])}</h2><p>{E(t["why"])}</p><p><b>{U["shines"]}</b> {", ".join(LAB[k] for k in strong)}. <b>{U["weakest"]}</b> {LAB[weak]} ({r["s"][weak]}/10).</p><p><b>✅ {U["ideal"]}</b> {E(t["best"])}.<br><b>⛔ {U["skip_if"]}</b> {E(t["notfor"])}.</p></div>
<div class="panel" id="scores"><h2>{U["by_cat"]}</h2>{self.bars(r)}<p class="muted fsrc">{U["bars_note"].format(tot=n)}</p></div>
{gal}
<div class="panel" id="villas"><h2>🏝️ Villas</h2><p>{villas}</p><ul class="ticks">{"".join(f'<li lang="en">{E(v)}</li>' for v in d.get("villas") or [])}</ul></div>
{(f'<div class="panel" id="dining"><h2>🍽️ {U["rest_h"]} ({len(rest)})</h2><p>{E(t["dining"])}</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">{U["name"]}</th><th scope="col">{U["style"]}</th></tr></thead><tbody>{rest_rows}</tbody></table></div></div>') if rest else ""}
<div class="panel" id="spa"><h2>💆 {U["spa_h"]}</h2><p>{E(t["spa"] or t["gym"])}</p><p>{E(t["gym"])} {U["fit_note"].format(v=r["s"]["fitness"])}</p></div>
<div class="panel" id="kids"><h2>🧒 {U["kids_h"]}</h2><p>{E(t["kids"]) + "." if t.get("kids") else U["no_kids"]} {U["fam_note"].format(v=r["s"]["family"])}</p></div>
<div class="panel" id="reef"><h2>🐠 {U["reef_h"]}</h2><p>{E(t["reef"]) if t.get("reef") else U["no_reef"]} {U["reef_note2"].format(v=r["s"]["reef"])}</p></div>
<div class="panel" id="transfer"><h2>🛬 {U["get_h"]}</h2><p>{U["get_p"].format(trf=trf, m=r["mins"])} {late}</p></div>
<div class="panel" id="when"><h2>📅 {U["when_h"]}</h2><p>{U["when_p"].format(at=L.at(r["atoll"])[:1].upper() + L.at(r["atoll"])[1:], bm=bm, n=nm, mo=self.months(B, r), u=self.gurl("time"))}</p></div>
<div class="panel" id="pros"><h2>{U["pc_h"]}</h2><div class="procon"><div><h3>👍 {U["pros"]}</h3><ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in t["pros"])}</ul></div><div><h3>👎 {U["cons"]}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in t["cons"])}</ul></div></div></div>
{self.price_panel(B, r)}
{self.faq_html(faqs)}
{(f'<div class="panel" id="alternatives"><h2>{U["alt_h"]}</h2><ul>' + "".join(f'<li><a href="{self.rurl(x)}">{E(x["name"])}</a> — {x["score"]}/100, {L.at(x["atoll"])}: {E(self.TXT[x["slug"]]["hl"])}</li>' for x in rv) + "</ul></div>") if rv else ""}
<div class="panel" id="more"><h2>{U["more_h"]}</h2><p>{U["more_p"].format(s=s)}</p>{(f'<p class="muted fsrc">{U["sources"]} ' + " · ".join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(B.dom(u))}</a>' for u in srcs) + "</p>") if srcs else ""}<p class="muted">{U["updated"].format(y=B.YEAR)}</p></div>
</div></div></section>'''
        return self.head(B, title, desc, f"/{c}/resorts/{s}/", f"/resorts/{s}/", self.ld(ld) + pre, og=photos[0] if photos else None) + body + self.foot(B)

    # ---- home
    def home(self, B):
        L, U = self.L, self.U; c = self.c
        rs = sorted(B.RESORTS, key=lambda r: r["rank"]); n = len(rs)
        top3 = [r for r in rs if self.has(r)][:3]
        cards = "".join(f'<a class="escard" href="{self.rurl(r)}">{B.img(r, 0, "ph", eager=(i == 0))}<span class="esc"><b>{E(r["name"])}</b><span>{r["score"]}/100 · {L.at(r["atoll"])}</span><span>{E(self.TXT[r["slug"]]["hl"])}</span></span></a>' for i, r in enumerate(top3))
        rows = "".join(f'<tr><td>{r["rank"]}</td><th scope="row">{self.link(r)}{"" if self.has(r) else " <small class=\"muted\">(EN)</small>"}</th><td>{r["score"]}</td><td>{L.ATOLL.get(r["atoll"], r["atoll"])}</td><td>{L.TRF.get(r["transfer"])}, {r["mins"]} min</td></tr>' for r in rs)
        def pick(key, k=4): return sorted(rs, key=lambda r: (-r["s"][key], r["rank"]))[:k]
        lists = [(U["l_honey"], "/best/honeymoon/", sorted([r for r in rs if set(r["tags"]) & {"romance", "adults-only", "overwater"}], key=lambda r: r["rank"])[:4]),
                 (U["l_fam"], "/best/families/", pick("family")), (U["l_reef"], "/best/snorkelling/", pick("reef")),
                 (U["l_nosea"], "/best/no-seaplane/", [r for r in rs if r["transfer"] in ("Speedboat", "Yacht")][:4]),
                 (U["l_fit"], "/best/gym-wellness/", pick("fitness")), (U["l_val"], "/best/value/", pick("value"))]
        lhtml = "".join(f'<div class="panel"><h3>{lab}</h3><ol>' + "".join(f'<li>{self.link(r)} <span class="muted">{r["score"]}/100</span></li>' for r in lst) + f'</ol><p><a href="{u}" hreflang="en">{U["full_rank_en"]}</a></p></div>' for lab, u, lst in lists)
        faqs = L.home_faqs(self, B, rs)
        ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "MaldivesScore", "url": f"{B.SITE}/{c}/", "inLanguage": c},
              {"@context": "https://schema.org", "@type": "ItemList", "name": U["list_name"], "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": B.SITE + self.rurl(r), "name": r["name"]} for i, r in enumerate(rs[:20])]}, self.faq_ld(faqs)]
        body = f'''<section class="dhero"><div class="wrap"><span class="pill">{L.FLAG} {U["h_pill"].format(n=n)}</span><h1 style="font-size:clamp(32px,5vw,58px);margin:14px 0 10px">{U["h_h1"]}</h1>
<p style="font-size:19px;opacity:.88;max-width:720px;margin:0">{U["h_lead"].format(n=n)}</p>
<p class="btnrow" style="margin-top:18px"><a class="btn btn-primary" href="#ranking">{U["see_rank"]}</a> <a class="btn btn-ghost" href="/{c}/{L.GDIR}/">{U["h_guides_btn"]}</a></p></div></section>
<section><div class="wrap">
<h2 class="h2">{U["h_top3"]}</h2><div class="escards">{cards}</div>
<h2 class="h2" style="margin-top:40px">{U["h_bytrip"]}</h2><div class="eslists">{lhtml}</div>
<h2 class="h2" id="ranking" style="margin-top:40px">{U["h_full"].format(n=n)}</h2><p class="sub">{U["h_full_sub"]}</p>
<div class="tblwrap"><table class="tbl esrank"><thead><tr><th scope="col">{U["col_n"]}</th><th scope="col">Resort</th><th scope="col">{U["col_sc"]}</th><th scope="col">Atoll</th><th scope="col">{U["transfer"]}</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2 class="h2" style="margin-top:40px">{U["h_plan"]}</h2><div class="eslists">{self.guide_cards()}</div>
<div class="panel"><h2>{U["h_how"]}</h2><p>{U["h_how_p"]}</p></div>
{self.faq_html(faqs)}
</div></section>'''
        return self.head(B, U["h_title"].format(y=B.YEAR), U["h_desc"].format(n=n), f"/{c}/", "/", self.ld(ld)) + body + self.foot(B)

    # ---- guides
    def guide_cards(self): return "".join(f'<div class="panel"><h3><a href="/{self.c}/{self.L.GDIR}/{s}/">{E(t)}</a></h3><p>{E(d)}</p></div>' for s, t, d, _ in self.GUIDES)

    def guide_page(self, B, slug, en, title, h1, desc, body, faqs, srcs):
        U = self.U; c = self.c; gd = self.L.GDIR
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "inLanguage": c, "datePublished": "2026-12-01", "dateModified": B.TODAY, "author": {"@type": "Organization", "name": "MaldivesScore"}, "publisher": {"@type": "Organization", "name": "MaldivesScore"}, "mainEntityOfPage": f"{B.SITE}/{c}/{gd}/{slug}/"},
              B.crumbs_ld([(U["home"], f"/{c}/"), (U["nav_guides"], f"/{c}/{gd}/"), (h1, f"/{c}/{gd}/{slug}/")]), self.faq_ld(faqs)]
        src = f'<p class="muted fsrc">{U["g_src"]} ' + " · ".join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(l)}</a>' for l, u in srcs) + f'. {U["g_src_tail"]}</p>'
        others = "".join(f'<li><a href="/{c}/{gd}/{s}/">{E(t)}</a></li>' for s, t, _, _ in self.GUIDES if s != slug)
        page = f'''<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/{c}/">{U["home"]}</a> / <a href="/{c}/{gd}/">{U["nav_guides"]}</a> / {E(h1)}</div><h1 style="font-size:clamp(30px,4.6vw,52px);margin:10px 0">{E(h1)}</h1><p style="font-size:18px;opacity:.88;max-width:720px;margin:0">{E(desc)}</p><p class="muted" style="opacity:.8">{U["updated"].format(y=B.YEAR)} · <a href="/blog/{en}/" hreflang="en" lang="en" style="color:inherit">Read in English</a></p></div></section>
<section><div class="wrap esart"><article class="panel">{body}{src}</article>{self.faq_html(faqs)}<div class="panel"><h2>{U["keep"]}</h2><ul>{others}<li><a href="/{c}/#ranking">{U["list_name"]}</a></li></ul></div></div></section>'''
        return self.head(B, title, desc, f"/{c}/{gd}/{slug}/", f"/blog/{en}/", self.ld(ld)) + page + self.foot(B)

    def late_list(self, B):
        rs = sorted([r for r in B.RESORTS if r["transfer"] in ("Speedboat", "Yacht")], key=lambda r: (r["mins"], -r["score"]))[:8]
        return "<ul>" + "".join(f'<li>{self.link(r)} — {self.L.TRF[r["transfer"]]}, {self.U["about_min"].format(m=r["mins"])} ({r["score"]}/100)</li>' for r in rs) + "</ul>"

    def cheap_rows(self, B):
        P = json.load(open("prices.json"))
        low = sorted([(min(v for v in p.values() if v), s) for s, p in P.items() if s != "_meta" and any(p.values()) and s in B.BY], key=lambda x: x[0])[:8]
        return "".join(f'<tr><th scope="row">{self.link(B.BY[s])}</th><td>{self.L.ATOLL.get(B.BY[s]["atoll"], B.BY[s]["atoll"])}</td><td>{self.L.usd(v)}</td><td>{B.BY[s]["score"]}</td></tr>' for v, s in low), P["_meta"]["captured"]

    def month_rows(self, B):
        L = self.L; rows = ""
        for i, m in enumerate(B.MONTHS):
            best = [r for r, _ in B.mbest(i, 3)]
            rows += f'<tr><th scope="row"><a href="{B.murl(i)}" hreflang="en">{L.MES[i][:1].upper() + L.MES[i][1:]}</a></th><td>{L.SEASON.get(m[1], m[1])}</td><td>{L.DEMAND.get(m[2], m[2])}</td><td>{L.MNOTE[i]}</td><td>' + ", ".join(self.link(r) for r in best) + '</td></tr>'
        return rows

    def build(self, B):
        L, U = self.L, self.U; c = self.c; gd = L.GDIR
        self.URLS.clear(); self.GUIDES.clear()
        for k, title, h1, desc, _ in L.GSPEC: self.GUIDES.append((L.G[k][0], h1, desc, k))
        self.write(B, f"/{c}/", self.home(B))
        for r in B.RESORTS:
            if self.has(r): self.write(B, f"/{c}/resorts/{r['slug']}/", self.resort_page(B, r))
        for k, title, h1, desc, fn in L.GSPEC:
            body, faqs, srcs = fn(self, B)
            self.write(B, f"/{c}/{gd}/{L.G[k][0]}/", self.guide_page(B, L.G[k][0], L.G[k][1], title, h1, desc, body, faqs, srcs))
        hub = (f'<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/{c}/">{U["home"]}</a> / {U["nav_guides"]}</div><h1 style="font-size:clamp(30px,4.6vw,52px);margin:10px 0">{U["hub_h1"]}</h1><p style="font-size:18px;opacity:.88;max-width:720px;margin:0">{U["hub_lead"]}</p></div></section>'
               f'<section><div class="wrap"><div class="eslists">{self.guide_cards()}</div><div class="panel"><h2>{U["hub_more_h"]}</h2><p>{U["hub_more_p"]}</p></div></div></section>')
        self.write(B, f"/{c}/{gd}/", self.head(B, U["hub_title"], U["hub_desc"], f"/{c}/{gd}/", "/blog/") + hub + self.foot(B))
        return list(self.URLS)


def finish_hreflang(B, es_pairs):
    "Write the complete hreflang cluster into every member page and a visible switcher on English pages."
    for en, es in es_pairs.items(): ALL.setdefault(en, {})["es"] = es
    rx = re.compile(r'<link rel="alternate" hreflang="[a-zA-Z-]+" href="[^"]*">')
    def fp(p): return os.path.join(B.OUT, p.strip("/"), "index.html")
    for en, tr in ALL.items():
        cl = {"en": en, **tr}
        links = "".join(f'<link rel="alternate" hreflang="{k}" href="{B.SITE}{p}">' for k, p in cl.items()) + f'<link rel="alternate" hreflang="x-default" href="{B.SITE}{en}">'
        for k, p in cl.items():
            f = fp(p)
            if not os.path.exists(f): continue
            h = open(f).read()
            h = rx.sub("", h)
            h = h.replace("<!--HREFLANG-->", links, 1) if "<!--HREFLANG-->" in h else h.replace("</head>", links + "</head>", 1)
            if k == "en":
                sw = '<p class="langsw">' + " · ".join(f'<a href="{tr[x]}" hreflang="{x}" lang="{x}">{FLAG[x][0]} {FLAG[x][1]}</a>' for x in ("es", "de", "it") if x in tr) + '</p>'
                h = re.sub(r'<p class="langsw">.*?</p>', "", h, count=1, flags=re.S)
                h = h.replace('<main id="main" tabindex="-1">', '<main id="main" tabindex="-1">' + sw, 1)
            open(f, "w").write(h)
