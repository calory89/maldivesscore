# ===== Batch 29 (1-dec-2026): house-reef detail (ROADMAP 15), official video embeds (30), accessibility per resort +
# guide (27), month-by-month table on best-time sub-pages, performance pass (81: one high-priority image per page,
# preconnect), small improvements on every page type. exec'd inside build.py after batch28.py.
import guides29 as G29
import hotelpages as _HP29

_HP29.HOOKS.setdefault("snorkelling-diving", []).append(lambda r, B: G29.reef_panel(r, "reef-detail"))
_HP29.HOOKS.setdefault("facilities", []).append(lambda r, B: G29.access_panel(r, B, "access"))
_HP29.HOOKS.setdefault("photos", []).append(lambda r, B: G29.video_panel(r))
_HP29.HOOKS.setdefault("best-time", []).append(lambda r, B: G29.month_table(r, B))
_HP29.HOOKS.setdefault("getting-there", []).append(lambda r, B: G29.access_panel(r, B, "access-transfer") if (G29.AC.get(r["slug"]) or G29.bk_access(r["slug"])) else "")


def b29_resort(r, page):
    v = G29.video_panel(r)
    if v: page = page.replace('<div class="panel" id="villas">', v + '<div class="panel" id="villas">', 1)
    rp = G29.reef_panel(r, "reef-official")
    if rp: page = page.replace('<div class="panel" id="families">', rp + '<div class="panel" id="families">', 1)
    page = page.replace('<div class="panel" id="location">', G29.access_panel(r, None, "access") + '<div class="panel" id="location">', 1)
    return page


_home_faq0 = home_faq


def home_faq():
    seen, out = {}, []
    for q, a in _home_faq0() + [("Which Maldives resorts are wheelchair accessible?", f'Only a minority publish details. Amilla Maldives is the most complete (Inclucare-certified, easy-access villas, beach wheelchairs); we list what every resort\'s official pages and Booking.com listing name in our <a href="/blog/maldives-accessible-resorts/">accessible resorts guide</a>, with Velana airport and seaplane assistance rules.')]:
        seen[q] = a  # keep the newest answer when a question appears twice (fixed duplicate "local island" question)
    return list(seen.items())


def _vs29(a, b):
    rows = ""
    for lab, f in (("House-reef detail published", lambda x: "yes" if x["slug"] in G29.HR else "—"),
                   ("Accessibility features on Booking.com", lambda x: str(len(G29.bk_access(x["slug"]))) if x["slug"] in G29.BD else "no list"),
                   ("Official accessibility statement", lambda x: "yes" if G29.AC.get(x["slug"], {}).get("facts") else "—"),
                   ("Official video", lambda x: f'<a href="/resorts/{x["slug"]}/#video">watch</a>' if x["slug"] in G29.VID else "—")):
        rows += f'<tr><th scope="row">{lab}</th><td>{f(a)}</td><td>{f(b)}</td></tr>'
    return (f'<div class="panel" id="vs-access"><h2>Reef detail, accessibility and video</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">What</th>'
            f'<th scope="col">{E(a["name"])}</th><th scope="col">{E(b["name"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="muted" style="font-size:13px">From official resort pages and Booking.com listings, checked {G29.CHECKED}. See the <a href="/blog/maldives-accessible-resorts/">accessible resorts guide</a>.</p></div>')


def _atoll29(a):
    rs = sorted([r for r in RESORTS if r["atoll"] == a], key=lambda r: r["rank"])
    hr = [r for r in rs if r["slug"] in G29.HR]
    li = "".join(f'<li><a href="/resorts/{r["slug"]}/snorkelling-diving/#reef-detail">{E(r["name"])}</a>: ' + E("; ".join(G29.HR[r["slug"]].get(k) for k in ("entry", "dropoff", "conditions") if G29.HR[r["slug"]].get(k))[:220] or "guided and self-guided options described") + '</li>' for r in hr)
    acc = sorted(rs, key=lambda r: -len(G29.bk_access(r["slug"])))[:3]
    acc = [r for r in acc if G29.bk_access(r["slug"])]
    return (f'<div class="panel" id="atoll-reef-access"><h2>House reefs and accessibility in {E(a)} Atoll</h2>'
            + (f'<p>Resorts here that publish house-reef details:</p><ul class="ticks">{li}</ul>' if hr else f'<p>No resort we score in {E(a)} Atoll publishes concrete house-reef details (entry points, drop-off, currents) yet; see each resort\'s reef page for what it does say.</p>')
            + (f'<p>Most accessibility features listed on Booking.com: ' + ", ".join(f'<a href="/resorts/{r["slug"]}/facilities/#access">{E(r["name"])}</a> ({len(G29.bk_access(r["slug"]))})' for r in acc) + '. Full table: <a href="/blog/maldives-accessible-resorts/">accessible resorts guide</a>.</p>' if acc else f'<p>No resort here lists accessibility features on Booking.com; see the <a href="/blog/maldives-accessible-resorts/">accessible resorts guide</a>.</p>')
            + '</div>')


def _month29(i):
    top = [r for r, _ in mbest(i, 12) if r["slug"] in G29.VID][:4]
    if not top: return ""
    return (f'<div class="panel" id="month-video"><h2>Watch before you book: {MONTHS[i][0]}\'s top resorts</h2><p>Official resort films for resorts that rank high in {MONTHS[i][0]}: '
            + ", ".join(f'<a href="/resorts/{r["slug"]}/#video">{E(r["name"])}</a>' for r in top) + '. Each loads only when you press play.</p></div>')


def _best29(b):
    top = [r for r in best_list(b)[:10] if r["slug"] in G29.VID][:5]
    hr = [r for r in best_list(b)[:10] if r["slug"] in G29.HR][:5]
    if not top and not hr: return ""
    return ('<div class="panel" id="best-extra"><h2>Go deeper on the top picks</h2>'
            + (('<p>🎬 Official videos: ' + ", ".join(f'<a href="/resorts/{r["slug"]}/#video">{E(r["name"])}</a>' for r in top) + '.</p>') if top else "")
            + (('<p>🐠 House-reef details from the resort: ' + ", ".join(f'<a href="/resorts/{r["slug"]}/snorkelling-diving/#reef-detail">{E(r["name"])}</a>' for r in hr) + '.</p>') if hr else "")
            + '<p>♿ Travelling with reduced mobility? See the <a href="/blog/maldives-accessible-resorts/">accessible resorts guide</a>.</p></div>')


_HI = re.compile(r'(<img\b[^>]*?) loading="eager" fetchpriority="high"')


def _perf29(content):
    "ROADMAP 81: exactly one high-priority image per page (the LCP); other eager images become lazy; preconnect to the photo CDN"
    n = [0]
    def rep(m):
        n[0] += 1
        return m.group(0) if n[0] == 1 else m.group(1) + ' loading="lazy"'
    content = _HI.sub(rep, content)
    if "bstatic.com" in content and 'rel="preconnect" href="https://q-xx.bstatic.com"' not in content:
        content = content.replace("<head>", '<head><link rel="preconnect" href="https://q-xx.bstatic.com" crossorigin>', 1) if "<head>" in content else content
    return content


_write29 = write


def write(path, content):
    if "<html" in content[:400]:
        p = path if path.endswith("/") else path.replace("index.html", "")
        mv = re.match(r"^/vs/([^/]+)/$", p)
        ma = re.match(r"^/atolls/([^/]+)/$", p)
        mb = re.match(r"^/best/([^/]+)/$", p)
        mm = re.match(r"^/when-to-go/([a-z]+)/$", p)
        if mv and mv.group(1) in vs_pairs():
            a, b = vs_pairs()[mv.group(1)]
            content = content.replace('<div class="panel vsq">', _vs29(a, b) + '<div class="panel vsq">', 1)
        elif ma:
            at = next((a for a in ATOLLS if aslug(a) == ma.group(1)), None)
            if at: content = content.replace('<div class="panel" id="facts">', _atoll29(at) + '<div class="panel" id="facts">', 1)
        elif mb and mb.group(1) in BESTS_BY:
            content = content.replace('</main><footer>', _best29(BESTS_BY[mb.group(1)]) + '</main><footer>', 1) if '</main><footer>' in content else content
        elif mm and mm.group(1) in MSLUG:
            content = content.replace('</main><footer>', _month29(MSLUG.index(mm.group(1))) + '</main><footer>', 1) if '</main><footer>' in content else content
        content = _perf29(content)
    _write29(path, content)
_HP29.HOOKS.setdefault("reviews", []).append(lambda r, B: G29.tip_form(r))
