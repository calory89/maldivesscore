# ===== Batch 18: trust — public update log, corrections page, editorial standards, about, methodology depth =====
# exec'd from build.py after conv.py, so it can use (and wrap) every helper defined there.

def _batches():
    "every '## ...' entry of IMPROVEMENTS.md as dict(n, title, date, theme, audit, bullets) — newest first"
    try: md = open("IMPROVEMENTS.md").read()
    except Exception: return []
    out = []
    for part in re.split(r"^## ", md, flags=re.M)[1:]:
        h, _, body = part.partition("\n")
        m = re.match(r"Batch (\d+)", h)
        d = re.search(r"(\d{4}-\d{2}-\d{2})", h)
        if not d:  # "## Batch 19 (30-nov, evening)" style headings
            dm = re.search(r"\b(\d{1,2})-(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w*\b(?:-(\d{4}))?", h, re.I)
            if dm:
                mo = "jan feb mar apr may jun jul aug sep oct nov dec".split().index(dm.group(2).lower()[:3]) + 1
                d = re.match(r"(.*)", f"{dm.group(3) or 2026}-{mo:02d}-{int(dm.group(1)):02d}")
        theme = re.search(r"^Theme: ([^\n]*)", body, re.M)
        th = theme.group(1) if theme else ""
        audit = ""
        if " found: " in th or "Audit" in th:
            a = re.search(r"Audit[^:]*?(?:found)?:\s*(.*)", th)
            audit = a.group(1) if a else ""
            th = re.split(r"\.\s*Audit", th)[0]
        bullets = [b.strip() for b in re.findall(r"^(?:- |\d+\. )(.+)$", body, re.M)]
        if not th:
            tm = re.search(r"roadmap items? ([\d, ]+)", h)
            th = ("Roadmap items " + tm.group(1).strip()) if tm else ""
        out.append(dict(n=int(m.group(1)) if m else None, title=h.strip(), date=d.group(1) if d else "", theme=(lambda t: t[:1].upper() + t[1:])(th.strip().rstrip(".")), audit=audit.strip(), bullets=bullets))
    return out[::-1]
BATCHES = _batches()
for _b in BATCHES:
    if not _b["theme"]: _b["theme"] = {0: "Launch: 34 resorts, seven criteria, rankings and guides", 1: "Fact fixes, new resorts and foundations", 2: "Transfer corrections, age policies and new resorts"}.get(_b["n"], "Real Booking.com photos and price links" if "photo" in _b["title"].lower() else "Improvements")
NB = sum(1 for b in BATCHES if b["n"] is not None)
NCHANGES = sum(len(b["bullets"]) for b in BATCHES)
LASTB = next((b for b in BATCHES if b["n"] is not None), None)
def nice_date(d):
    try: return datetime.datetime.strptime(d, "%Y-%m-%d").strftime("%-d %B %Y")
    except Exception: return d

CATS = [("resorts", "🏝️ Resorts", r"resort page|new resort|resorts:|villa|restaurant|kids' club|house reef|booking\.json"),
        ("rankings", "🏆 Rankings", r"best-for|ranking|podium|guest favourites"),
        ("guides", "📘 Guides", r"guide|blog|pillar|faq"),
        ("planning", "🗓️ Planning", r"month|when-to-go|planner|atoll|map|weather"),
        ("tools", "⚖️ Tools", r"compare|\bvs\b|head-to-head|search|quiz|shortlist|calculator|filter"),
        ("access", "♿ Speed & access", r"accessib|contrast|keyboard|screen reader|lighthouse|speed|lazy|cache|390 px|mobile|phone"),
        ("trust", "🧾 Trust", r"methodology|source|fact|correction|update log|trust|paid|commission|verified")]
def bcats(t):
    tl = t.lower()
    return [k for k, _, rx in CATS if re.search(rx, tl)]

# Factual corrections we have published, traced to the batch that fixed them (from IMPROVEMENTS.md)
FACT_FIXES = [
    (20, "JOALI Maldives", "joali-maldives", "Kids' club shown as “all ages”", "Muramas Kids Club is for ages 4–12 and free of charge, per JOALI's kids page (under-4s with a guardian or babysitter)"),
    (1, "Soneva Jani", "soneva-jani", "Seaplane time shown as ~70 min", "Corrected to ~40 min, per Soneva's own page; the domestic-flight alternative added"),
    (1, "Kuramathi", "kuramathi", "Transfer shown as “seaplane/speedboat 20 min”", "Now a ~20 min seaplane, with the ~90 min speedboat shown separately"),
    (1, "Kudadoo Private Island", "kudadoo-private-island", "Listed as adults-only", "No longer adults-only: flag, tags and “skip if” text corrected"),
    (2, "Gili Lankanfushi", "gili-lankanfushi", "Speedboat shown as 20 min", "Corrected to ~30 min, per the resort's official FAQ"),
    (2, "OZEN RESERVE Bolifushi", "ozen-reserve-bolifushi", "Transfer shown as 15 min", "Corrected to ~35 min"),
    (2, "Coco Bodu Hithi", "coco-bodu-hithi", "Transfer shown as 40 min", "Corrected to ~35 min, per the official fact sheet"),
    (2, "One&Only Reethi Rah", "one-and-only-reethi-rah", "Transfer described as a plain speedboat", "Now the resort's own wording: a shared yacht transfer of ~45 min"),
    (2, "Baros and Hurawalhi", "baros-maldives", "No age policies shown", "Added: Baros takes children 8+ (no kids' club); Hurawalhi is adults-only 15+"),
    (9, "Every speedboat resort", None, "The resort FAQ told speedboat guests that “seaplanes only fly in daylight”", "The daylight rule is now shown only for seaplane and domestic-flight transfers"),
    (9, "Sirru Fen Fushi", "sirru-fen-fushi", "Known only by its old Fairmont name in many sources", "Rebrand handled: current name shown, “formerly Fairmont” on cards and in search"),
    (12, "December weather", None, "The planner called December simply “dry”", "Now says Malé still averages around 230 mm of rain in December, from published climate averages"),
    (14, "Newsletter sign-up", None, "A sign-up form said “You're in” but stored no email", "Removed and replaced with honest follow links (RSS and the update log)"),
    (16, "Atoll pages", None, "“Best time to visit” appeared twice in the FAQ and its schema", "Duplicate removed"),
    (17, "Site search", None, "Returning visitors could keep a stale search index after an update", "The index is now published under a content-hashed file name"),
]

def _rlink(name, slug):
    return f'<a href="/resorts/{slug}/">{E(name)}</a>' if slug and slug in BY else E(name)

def open_questions():
    return [(r, u) for r in RESORTS for u in (r["d"].get("unconfirmed") or [])]

def all_sources():
    return [(r, u) for r in RESORTS for u in (r["d"].get("sources") or [])]

def src_kind(u):
    d = dom(u).lower()
    if any(x in d for x in ("visitmaldives", "gov.mv", "mira.gov", "tourism.gov", "statoids", "wikipedia", "noaa", "padi", "ssi", "dan.org", "mantatrust")): return "Official & reference bodies"
    if any(x in d for x in ("booking", "tripadvisor", "expedia")): return "Booking platforms"
    if any(x in d for x in ("travel", "magazine", "times", "telegraph", "cntraveler", "forbes", "news", "press", "hotelier", "hospitalitynet", "luxury", "blog", "review", "guide", "maldives.net", "corporatemaldives", "edition")) and not any(x in d for x in ("press.fourseasons",)): return "Travel press & reviews"
    return "Resorts & hotel groups (official)"

def trust_stats():
    srcs = all_sources()
    return [(str(len(RESORTS)), "resorts scored with one method"), (str(len(srcs)), "source links behind resort facts"), (str(len({dom(u) for _, u in srcs})), "different source sites"), (str(len(open_questions())), "open questions shown, not guessed"), (str(NCHANGES), "logged changes in " + str(NB) + " updates"), ("0", "paid placements")]

def stat_grid(items, cls=""):
    return f'<div class="tstats {cls}">' + "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in items) + '</div>'

def trust_cards():
    cards = [("/methodology/", "📐", "How we score", "Seven criteria, fixed weights, every sub-score public."),
             ("/editorial-standards/", "🧭", "Editorial standards", "Fact vs opinion, sourcing rules, independence."),
             ("/corrections/", "🛠️", "Corrections", f"{len(FACT_FIXES)} published fixes and {len(open_questions())} open questions."),
             ("/updates/", "🗒️", "What's new", f"{NCHANGES} changes in {NB} logged updates."),
             ("/about/", "👋", "About us", "Why MaldivesScore exists and how it is funded."),
             ("/methodology/#money", "💸", "How we make money", "Booking.com commission — never a ranking factor.")]
    return '<div class="tcards">' + "".join(f'<a class="tcard" href="{u}"><span aria-hidden="true">{i}</span><b>{t}</b><small>{d}</small></a>' for u, i, t, d in cards) + '</div>'

def thero(title, sub, n, crumbs=None):
    cr = ('<div class="crumbs"><a href="/">Home</a> / ' + " / ".join(f'<a href="{u}">{E(t)}</a>' if u else E(t) for t, u in crumbs) + '</div>') if crumbs else ""
    return f'<section class="dhero{phx(n)}"><div class="wrap">{cr}<h1 style="font-size:clamp(34px,5vw,56px);margin:0">{title}</h1><p style="opacity:.88;max-width:700px;font-size:18px">{sub}</p></div></section>'

def lastrev():
    return f'<p class="lrev">🗓️ Last reviewed {datetime.date.today().strftime("%-d %B %Y")}' + (f' · latest update: <a href="/updates/#b{LASTB["n"]}">Batch {LASTB["n"]}</a>' if LASTB else "") + '</p>'

def faq_block(faq, hid="faq"):
    return f'<h2 id="{hid}">Questions about this page</h2><div class="faq">' + "".join(f"<details><summary>{E(q)}</summary><p>{a}</p></details>" for q, a in faq) + '</div>'
def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faq]}

ORG_EXTRA = {"publishingPrinciples": SITE + "/editorial-standards/", "correctionsPolicy": SITE + "/corrections/", "ethicsPolicy": SITE + "/editorial-standards/#independence", "ownershipFundingInfo": SITE + "/methodology/#money", "actionableFeedbackPolicy": SITE + "/corrections/#report"}
def org_ld():
    return {"@context": "https://schema.org", "@type": "Organization", "name": "MaldivesScore", "url": SITE + "/", "logo": SITE + "/assets/icon-512.png", "description": "Independent, data-driven ranking of Maldives resorts: one method, seven criteria, no paid placements.", **ORG_EXTRA}

# ---------- /updates/ ----------
def updates_page():
    chips = '<button type="button" class="uchip on" data-c="">All</button>' + "".join(f'<button type="button" class="uchip" data-c="{k}">{lab}</button>' for k, lab, _ in CATS)
    blocks = []
    for i, b in enumerate(BATCHES):
        bid = f"b{b['n']}" if b["n"] is not None else "b-" + re.sub("[^a-z0-9]+", "-", b["title"].lower()).strip("-")
        lis = "".join(f'<li data-c="{" ".join(bcats(x))}">{E(x)}</li>' for x in b["bullets"])
        aud = (f'<div class="uaud"><b>What the audit found before this update:</b> {E(b["audit"])}</div>') if b["audit"] else ""
        hd = (f"Batch {b['n']}" if b["n"] is not None else re.sub(r"\s*\(.*", "", b["title"]))
        blocks.append(f'<details class="ubatch" id="{bid}"{" open" if i < 2 else ""}><summary><span class="ubn">{E(hd)}</span><span class="ubt">{E(b["theme"] or "Improvements")}</span><span class="ubd">{nice_date(b["date"])} · {len(b["bullets"])} changes</span></summary>{aud}<ul class="ulist">{lis}</ul></details>')
    js = '''<script>(()=>{const q=document.getElementById("uq"),n=document.getElementById("uqn"),B=[...document.querySelectorAll(".ubatch")],C=[...document.querySelectorAll(".uchip")];let cat="";function run(){const t=(q.value||"").trim().toLowerCase();let v=0;B.forEach(b=>{let k=0;b.querySelectorAll("li").forEach(l=>{const ok=(!cat||(" "+l.dataset.c+" ").includes(" "+cat+" "))&&(!t||(window.MS?MS.qmatch(l._n||(l._n=MS.norm(l.textContent)),t):l.textContent.toLowerCase().includes(t)));l.hidden=!ok;k+=ok});b.hidden=!k;if((t||cat)&&k)b.open=true;v+=k});n.textContent=v+" change"+(v==1?"":"s")+" shown"}q.addEventListener("input",run);C.forEach(c=>c.addEventListener("click",()=>{C.forEach(x=>{x.classList.toggle("on",x===c);x.setAttribute("aria-pressed",x===c)});cat=c.dataset.c;run()}));const h=location.hash.slice(1);if(h){const d=document.getElementById(h);if(d&&d.tagName=="DETAILS")d.open=true}})()</script>'''
    tl = "".join(f'<li><a href="#b{b["n"]}"><b>{b["n"]}</b><span>{E(b["theme"][:48] or "Improvements")}</span></a></li>' for b in BATCHES if b["n"] is not None)
    body = f'''{lastrev()}<p class="lead" style="font-size:19px">MaldivesScore improves in numbered updates. Every change we ship — new resorts, corrected facts, new guides, fixes — is listed here, newest first, with what our audit found wrong before each update. Nothing is changed quietly.</p>
{stat_grid([(str(NB), "numbered updates"), (str(NCHANGES), "logged changes"), (str(len(FACT_FIXES)), "published fact corrections"), (datetime.datetime.strptime(LASTB["date"], "%Y-%m-%d").strftime("%-d %b %Y") if LASTB else "—", "latest update")])}
<p class="btnrow"><a class="btn btn-ghost" href="/updates/feed.xml">🔔 Follow updates (RSS)</a><a class="btn btn-ghost" href="/corrections/">🛠️ Corrections log</a><a class="btn btn-ghost" href="/methodology/">📐 How we score</a></p>
<nav class="utl" aria-label="Jump to an update"><b>Jump to an update</b><ol>{tl}</ol></nav>
<div class="ifilt"><input id="uq" type="search" placeholder="Search the log — e.g. ‘Soneva’, ‘transfer’, ‘kids’" aria-label="Search every logged change"><span class="bfc" id="uqn" aria-live="polite">{NCHANGES} changes shown</span></div>
<div class="uchips" role="group" aria-label="Filter changes by area">{chips}</div>
{"".join(blocks)}{js}'''
    faq = [("How often is MaldivesScore updated?", f"In numbered updates — {NB} so far. Each one ships around 30 changes and starts with an audit of every page type."),
           ("Do scores change between updates?", "Only when a fact behind them changes (a renovation, a new kids' club, a different transfer) or when we add a resort. Every such change is listed in this log."),
           ("Can a resort pay to change its score?", 'No. There are no paid placements and no sponsored scores — see <a href="/editorial-standards/#independence">editorial standards</a>.')]
    ld = [crumbs_ld([("Home", "/"), ("What's new", "/updates/")]), faq_ld(faq), {"@context": "https://schema.org", "@type": "CollectionPage", "name": "MaldivesScore public update log", "url": SITE + "/updates/", "dateModified": TODAY, "publisher": org_ld()}]
    return head("What's New: Public Update Log | MaldivesScore", f"Every change to MaldivesScore, newest first: {NCHANGES} logged changes in {NB} updates — new resorts, fact corrections, guides and fixes.", "/updates/", ldtag(ld)) + thero("What&#39;s new", "The public log of every update — what changed, and what was wrong before.", 8, [("What's new", None)]) + f'<section style="padding-top:40px"><div class="wrap"><article class="article">{body}{faq_block(faq)}<h2>More on how we work</h2>{trust_cards()}</article></div></section>' + foot()

def updates_feed():
    items = "".join(f'<item><title>{E("Batch " + str(b["n"]) + ": " + (b["theme"] or "Improvements"))}</title><link>{SITE}/updates/#b{b["n"]}</link><guid isPermaLink="false">maldivesscore-batch-{b["n"]}</guid><pubDate>{datetime.datetime.strptime(b["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 12:00:00 +0000") if b["date"] else ""}</pubDate><description>{E("<ul>" + "".join("<li>" + E(x) + "</li>" for x in b["bullets"]) + "</ul>")}</description></item>' for b in BATCHES if b["n"] is not None)
    return f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>MaldivesScore — what changed</title><link>{SITE}/updates/</link><description>Every MaldivesScore update: new resorts, corrected facts, new guides and fixes.</description><language>en</language>{items}</channel></rss>'

# ---------- /corrections/ ----------
def corrections_page():
    oq = open_questions()
    fixes = "".join(f'<tr><th scope="row"><a href="/updates/#b{n}">Batch {n}</a></th><td>{_rlink(nm, sl)}</td><td>{E(was)}</td><td>{E(now)}</td></tr>' for n, nm, sl, was, now in sorted(FACT_FIXES, key=lambda x: -x[0]))
    grp = {}
    for r, u in oq: grp.setdefault(r["slug"], (r, []))[1].append(u)
    oqh = "".join(f'<div class="oqr"><h3><a href="/resorts/{r["slug"]}/#unconfirmed">{E(r["name"])}</a> <small>{E(r["atoll"])} Atoll · {len(us)} open</small></h3><ul class="ticks qs">' + "".join(f"<li>{E(u)}</li>" for u in us) + '</ul></div>' for r, us in grp.values())
    names = [(r, r["formerly"], "Former name") for r in RESORTS if r.get("formerly")] + [(r, r["d"]["official_name"], "Full official name") for r in RESORTS if r["d"].get("official_name")]
    nm = "".join(f'<tr><th scope="row"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a></th><td>{E(o)}</td><td>{k}</td></tr>' for r, o, k in names)
    audits = "".join(f'<li><a href="/updates/#b{b["n"]}"><b>Batch {b["n"]}</b></a> ({nice_date(b["date"])}) — {E(b["audit"][:260])}{"…" if len(b["audit"]) > 260 else ""}</li>' for b in BATCHES if b["audit"] and b["n"] is not None)
    body = f'''{lastrev()}<p class="lead" style="font-size:19px">Resorts rename restaurants, add villas, change transfer providers and rebrand. When our facts fall behind, we fix them in the open: this page lists every factual correction we have published, every fact we could not confirm, and how to tell us about a mistake.</p>
{stat_grid([(str(len(FACT_FIXES)), "published corrections"), (str(len(oq)), "open questions shown on resort pages"), (str(len(grp)), "resorts with an open question"), (str(len(names)), "names & rebrands tracked")])}
<h2 id="policy">Our corrections policy</h2><ol class="pol"><li><b>The resort&#39;s own current website or fact sheet wins</b> over press reviews and tour-operator pages, and newer official material wins over older.</li><li><b>Conflicts are shown, not hidden.</b> When sources disagree (a villa count, a kids&#39; club age range, a transfer time) the resort page says which figure we use and why, in a “What we could not fully confirm” box.</li><li><b>Silence is not a yes.</b> If no source confirms a kids&#39; club, a house reef or a gym, we write “not confirmed” — we never fill the gap with a guess.</li><li><b>Every correction is logged.</b> Fixes go out with the next update and are listed below and in the <a href="/updates/">public update log</a>, with the update that made them.</li><li><b>Corrections never come with a price.</b> We change a fact because a better source shows it is wrong — never because a resort, a booking site or an advertiser asks. Scores are editorial and are not “corrected” on request.</li></ol>
<h2 id="log">Published fact corrections</h2><p>Every correction to a resort fact or to planning advice, newest first. The “before” is what the page used to say.</p><div style="overflow-x:auto"><table class="cmptable ctab"><caption class="sr">Fact corrections with the update that made them</caption><thead><tr><th scope="col">Update</th><th scope="col">What</th><th scope="col">Before</th><th scope="col">Now</th></tr></thead><tbody>{fixes}</tbody></table></div>
<h2 id="open">Open questions: what we could not confirm</h2><p>These {len(oq)} points are shown on the resort pages themselves, inside a “What we could not fully confirm” box. They are the first things we re-check in each update — if you know the answer from the resort itself, it is the most useful correction you can send.</p><div class="oq">{oqh}</div>
<h2 id="names">Names, rebrands and official names we track</h2><p>Old names keep appearing on booking sites and in older reviews. Searching MaldivesScore by any of these names finds the right resort.</p><div style="overflow-x:auto"><table class="cmptable"><thead><tr><th scope="col">Resort</th><th scope="col">Other name</th><th scope="col">Type</th></tr></thead><tbody>{nm}</tbody></table></div>
<h2 id="site">Site problems we found and fixed</h2><p>Facts are not the only thing that can be wrong. Before every update we audit one page of every type at desktop and phone width; here is what each audit found — all of it fixed in that same update.</p><details class="dtab"><summary>Show every audit ({sum(1 for b in BATCHES if b["audit"])})</summary><ul class="ulog2">{audits}</ul></details>
<h2 id="report">Spotted a mistake?</h2><p>Thank you — corrections from travellers and resorts are the fastest way to keep this site right. The most useful report says <b>which page</b>, <b>what it says</b>, <b>what is right</b> and <b>a source</b> (ideally the resort&#39;s own website or a recent fact sheet).</p><div class="repbox"><p><b>How to reach us today:</b> a public contact address arrives with our move to the maldivesscore.com domain. Until then, every resort page is re-checked against its listed sources in each update, starting with the open questions above.</p><p class="muted" style="margin:0">We will never ask you for payment, a booking reference or personal details to process a correction.</p></div>'''
    faq = [("Will you change a score if a resort asks?", "No. Facts are corrected when a better source shows they are wrong; scores are editorial judgements and are never changed on request or for money."),
           ("What counts as a reliable source?", 'The resort&#39;s own current website or fact sheet first, then its hotel group&#39;s press pages, then official bodies and reputable travel press. See the full order in our <a href="/editorial-standards/#sources">editorial standards</a>.'),
           ("Why do you show things you could not confirm?", "Because hiding a gap looks more certain than it is. Showing the open question lets you ask the resort directly before you book.")]
    ld = [crumbs_ld([("Home", "/"), ("Corrections", "/corrections/")]), faq_ld(faq), {"@context": "https://schema.org", "@type": "WebPage", "name": "Corrections policy and log", "url": SITE + "/corrections/", "dateModified": TODAY, "publisher": org_ld()}]
    return head("Corrections Policy & Log | MaldivesScore", f"How MaldivesScore corrects mistakes, every published fact correction, the {len(oq)} facts we could not confirm, and how to report an error.", "/corrections/", ldtag(ld)) + thero("Corrections", "Every fix we have published, every fact we could not confirm — and how to tell us we got something wrong.", 9, [("Corrections", None)]) + f'<section style="padding-top:40px"><div class="wrap"><article class="article">{body}{faq_block(faq)}<h2>More on how we work</h2>{trust_cards()}</article></div></section>' + foot()

# ---------- /editorial-standards/ ----------
def editorial_page():
    srcs = all_sources()
    kinds = {}
    for r, u in srcs: kinds.setdefault(src_kind(u), set()).add(dom(u))
    kt = "".join(f'<tr><th scope="row">{E(k)}</th><td>{len(v)}</td><td>{E(", ".join(sorted(v)[:8]))}{" …" if len(v) > 8 else ""}</td></tr>' for k, v in sorted(kinds.items(), key=lambda kv: -len(kv[1])))
    rows = "".join(f'<tr data-s="{E((r["name"] + " " + r["atoll"]).lower())}"><th scope="row"><a href="/resorts/{r["slug"]}/">{E(r["name"])}</a></th><td>{len(r["d"].get("sources") or [])}</td><td>{" · ".join(f"<a href=\"{E(u)}\" rel=\"nofollow noopener\" target=\"_blank\">{E(dom(u))}</a>" for u in r["d"].get("sources") or [])}</td><td>{len(r["d"].get("unconfirmed") or []) or "—"}</td></tr>' for r in sorted(RESORTS, key=lambda x: x["name"]))
    js = '<script>(()=>{const q=document.getElementById("eq"),R=[...document.querySelectorAll(".etab tbody tr")];q.addEventListener("input",()=>{const t=q.value.trim().toLowerCase();R.forEach(r=>r.style.display=!t||r.dataset.s.includes(t)?"":"none")})})()</script>'
    body = f'''{lastrev()}<p class="lead" style="font-size:19px">MaldivesScore makes two kinds of statement, and keeps them apart: <b>facts</b> (a villa count, a transfer time, a restaurant&#39;s name), which must trace back to a source; and <b>opinions</b> (every score), which are ours and are labelled as editorial. These are the rules we follow for both.</p>
{stat_grid(trust_stats()[:4])}
<h2 id="independence">1. Independence</h2><ul class="ticks"><li>No resort, hotel group, booking site or tourism body can pay for a placement, a higher score or a better review. We do not sell sponsored posts.</li><li>We earn a commission from Booking.com when someone books through a “Check prices” button. The commission is the same whichever resort you choose, and it is <b>not an input</b> to any score or ranking — the formula is public on <a href="/methodology/">how we score</a>.</li><li>We do not accept gifts in exchange for coverage. If we ever review a stay that was paid for by someone else, the page will say so at the top.</li></ul>
<h2 id="fact-opinion">2. Fact vs opinion — how to tell on every page</h2><div style="overflow-x:auto"><table class="cmptable"><thead><tr><th scope="col">You see</th><th scope="col">What it is</th><th scope="col">Where it comes from</th></tr></thead><tbody><tr><th scope="row">MaldivesScore and the seven sub-scores</th><td>Opinion (editorial)</td><td>Our fixed weighted method, applied the same way to every resort</td></tr><tr><th scope="row">Villa types, restaurants, kids&#39; club, house reef, transfer</th><td>Fact</td><td>The resort&#39;s own site or fact sheet first; sources listed at the foot of each review</td></tr><tr><th scope="row">“What we could not fully confirm”</th><td>Open question</td><td>Where sources disagree or say nothing — shown instead of a guess</td></tr><tr><th scope="row">Booking.com guest score and photos</th><td>Third-party data</td><td>Shown exactly as Booking.com publishes it, with the review count; never edited</td></tr><tr><th scope="row">Price bands ($$$–$$$$$)</th><td>Editorial grouping</td><td>We never quote a price; live rates are on Booking.com</td></tr><tr><th scope="row">Weather, seasons, taxes</th><td>Fact (averages)</td><td>Published climate normals and the ratified tax rules, named on the page</td></tr></tbody></table></div>
<h2 id="research">3. How we research</h2><p>MaldivesScore is a desk-research publication. We do <b>not</b> claim to have stayed at every resort, and no page implies a personal visit unless it says so. Our scores weigh each resort&#39;s verified facts — villa design and size, the reef you can reach from the beach, restaurants, wellness, family set-up, transfer and price level — against the other {len(RESORTS)} resorts on the same fixed criteria. Research and page-building are done in numbered updates with the help of software tools; every resort fact still has to trace back to a source listed on its page, and anything that cannot is shown as an open question.</p>
<h2 id="sources">4. Which sources win</h2><ol class="pol"><li><b>The resort&#39;s own current website, fact sheet or FAQ.</b></li><li><b>Its hotel group&#39;s official pages and press releases</b> (for example a brand&#39;s press site or fact sheet).</li><li><b>Official and reference bodies</b> — Visit Maldives, government tax and climate data, PADI, SSI, DAN, the Manta Trust.</li><li><b>Reputable travel press</b> — used to fill gaps the resort leaves, and named when used.</li><li><b>Tour-operator listings</b> — last resort only, and always flagged in the “could not fully confirm” box.</li></ol><p>When two sources disagree we use the higher one on this list, the newer one at the same level, and we show the conflict. Full rules: <a href="/corrections/#policy">corrections policy</a>.</p>
<h2 id="library">5. Our source library</h2><p>Every resort fact on the site is backed by one or more of these {len(srcs)} links across {len({dom(u) for _, u in srcs})} sites.</p><div style="overflow-x:auto"><table class="cmptable"><thead><tr><th scope="col">Type of source</th><th scope="col">Sites</th><th scope="col">Examples</th></tr></thead><tbody>{kt}</tbody></table></div>
<details class="dtab"><summary>Show the sources for every resort ({len(RESORTS)})</summary><div class="ifilt" style="margin-top:12px"><input id="eq" type="search" placeholder="Filter by resort or atoll" aria-label="Filter the source table by resort or atoll"></div><div style="overflow-x:auto;max-height:560px;overflow-y:auto" tabindex="0" role="region" aria-label="Sources for every resort, scrollable"><table class="cmptable etab"><thead><tr><th scope="col">Resort</th><th scope="col">Sources</th><th scope="col">Checked against</th><th scope="col">Open questions</th></tr></thead><tbody>{rows}</tbody></table></div></details>{js}
<h2 id="photos">6. Photos and guest scores</h2><p>Every resort photo is a Booking.com photo, credited “Photos: Booking.com”; resorts not listed there get a clearly labelled illustration. We never copy photos from resort websites, Instagram or other sites, and we never edit a guest score. Scores from fewer than {SMALL} reviews are flagged as a small sample.</p>
<h2 id="prices">7. Prices, deals and pressure</h2><p>We never quote a nightly price, invent a discount, show a countdown or claim “only 1 room left”. Prices change daily, so we group resorts into price bands and link to live rates. Taxes and fees quoted in guides come from the ratified rules and carry their date.</p>
<h2 id="awards">8. Awards and superlatives</h2><p>We never invent awards, rankings from other publications or numbers. “#1 for families” on MaldivesScore always means #1 in <i>our</i> families ranking, and links to it.</p>
<h2 id="mistakes">9. When we get it wrong</h2><p>Every published correction is listed on the <a href="/corrections/">corrections page</a>, and every change to the site is in the <a href="/updates/">public update log</a>.</p>'''
    faq = [("Have you stayed at every resort?", "No — and we never pretend to. MaldivesScore is desk research: verified facts from official sources, compared on one fixed method. A page will say so clearly if it is based on a personal stay."),
           ("Does the Booking.com commission affect rankings?", "No. The commission is the same percentage whichever resort you book, and it is not an input to the score formula, which is published in full."),
           ("Why do some resorts have no photos?", "A handful are not listed on Booking.com (for example JOALI Maldives and Velaa). Because we only use Booking.com photos, they get an illustration instead.")]
    ld = [crumbs_ld([("Home", "/"), ("Editorial standards", "/editorial-standards/")]), faq_ld(faq), {"@context": "https://schema.org", "@type": "WebPage", "name": "Editorial standards", "url": SITE + "/editorial-standards/", "dateModified": TODAY, "publisher": org_ld()}]
    return head("Editorial Standards & Independence | MaldivesScore", "How MaldivesScore separates fact from opinion, which sources win, how we stay independent of resorts and Booking.com, and our photo and price rules.", "/editorial-standards/", ldtag(ld)) + thero("Editorial standards", "Facts that trace to a source, opinions that are labelled as ours, and nothing for sale.", 10, [("Editorial standards", None)]) + f'<section style="padding-top:40px"><div class="wrap"><article class="article">{body}{faq_block(faq)}<h2>More on how we work</h2>{trust_cards()}</article></div></section>' + foot()

# ---------- /about/ (rebuilt) ----------
def about():
    nrestos = sum(nrest(r) for r in RESORTS)
    cover = [(str(len(RESORTS)), "resorts reviewed & scored"), (str(len(ATOLLS)), "atolls with their own guide"), (str(nrestos), "restaurants & bars by name"), (str(len(BESTS)), "trip-type rankings"), (str(len(vs_pairs())), "head-to-head verdicts"), (str(len(POSTS)), "planning guides"), ("12", "month-by-month guides"), (str(sum(1 for r in RESORTS if BK.get(r["slug"]))), "resorts with Booking.com photos")]
    steps = [("Shortlist", "Resorts travellers actually compare — big names, strong guest reviews, or something distinctive."), ("Fact check", "Villas, restaurants, kids' club, house reef, spa, gym and transfer from the resort's own site first."), ("Score", "Seven sub-scores, fixed weights, compared against every other resort."), ("Publish", "With sources, open questions and a “skip if” — every review says who should not go."), ("Re-check", "Every update audits every page type and logs what changed.")]
    tl = "".join(f'<li><span>{nice_date(b["date"])}</span><a href="/updates/#b{b["n"]}"><b>Batch {b["n"]}</b></a> — {E(b["theme"] or "Improvements")}</li>' for b in BATCHES if b["n"] is not None)
    faq = [("Who is behind MaldivesScore?", "An independent editorial project focused on one destination. We are not owned by a resort, a hotel group, a tour operator or a booking site."),
           ("Is MaldivesScore free?", "Yes. You never pay us anything. If you book through a “Check prices” button, Booking.com pays us a commission and your price is the same."),
           ("How is this different from guest-review sites?", "Guest scores tell you how happy past guests were. We compare every resort on the same seven criteria, so you can see that one island is brilliant for families but weak for snorkellers — and we show Booking.com guest scores alongside ours."),
           ("Do resorts pay to be listed?", "No. Listings, scores and rankings are never for sale, and no resort sees a review before it is published.")]
    ld = [crumbs_ld([("Home", "/"), ("About", "/about/")]), faq_ld(faq), {"@context": "https://schema.org", "@type": "AboutPage", "name": "About MaldivesScore", "url": SITE + "/about/", "dateModified": TODAY, "mainEntity": org_ld()}]
    body = f'''<p class="lead" style="font-size:19px">There are well over a hundred resort islands in the Maldives and every one of them looks perfect on Instagram. Choosing the wrong one is an expensive mistake — the wrong reef, a 90-minute boat ride after a long-haul flight, a kids&#39; club that does not exist.</p><p>MaldivesScore exists to fix that: <b>one clear score per resort, the same method for everyone, and honest notes on who each island is — and isn&#39;t — for.</b></p>
<h2 id="cover">What we cover today</h2>{stat_grid(cover, "c4")}
<h2 id="how">How a resort gets on MaldivesScore</h2><ol class="steps">{"".join(f"<li><b>{t}</b><span>{E(d)}</span></li>" for t, d in steps)}</ol><p>The full detail is in <a href="/methodology/">how we score</a> and our <a href="/editorial-standards/">editorial standards</a>.</p>
<h2 id="money">Independent, and how the site is funded</h2><p>Every “Check prices” button goes to Booking.com through our affiliate partner. If you book, Booking.com pays us a commission and you pay the same price. There are no paid placements, no fake discounts and no “only 1 room left” pressure — read the full policy in <a href="/methodology/#money">how we make money</a>. Your saved resorts and trip dates stay in your own browser.</p>
<h2 id="not">What MaldivesScore is not</h2><ul class="ticks"><li><b>Not a booking site</b> — we send you to Booking.com for live prices and availability.</li><li><b>Not a guest-review site</b> — we show Booking.com guest scores, but our score is an editorial comparison.</li><li><b>Not a first-hand travel diary</b> — we are a desk-research publication and say so; facts come from listed sources.</li><li><b>Not for sale</b> — no resort can pay to rank or be reviewed.</li></ul>
<h2 id="trust">How we earn your trust</h2>{trust_cards()}
<h2 id="story">The project so far</h2><p>MaldivesScore launched in November {YEAR} and improves in numbered, public updates. Every update is in the <a href="/updates/">log</a>.</p><ol class="atl">{tl}</ol>
{faq_block(faq)}<p class="btnrow" style="margin-top:28px"><a class="btn btn-primary" href="/#resorts">See the ranking</a><a class="btn btn-ghost" href="/#quiz" data-quiz>✨ Find my resort</a><a class="btn btn-ghost" href="/shortlist/">♥ Your shortlist</a></p>'''
    return head("About MaldivesScore: Independent Maldives Resort Rankings", f"Why MaldivesScore exists, what it covers ({len(RESORTS)} resorts, {len(ATOLLS)} atolls), how resorts are researched and scored, and how the site is funded.", "/about/", ldtag(ld)) + thero("About MaldivesScore", "The independent ranking of Maldives resorts — one method, every resort, nothing for sale.", 6, [("About", None)]) + f'<section style="padding-top:40px"><div class="wrap"><article class="article">{lastrev()}{body}</article></div></section>' + foot()

# ---------- methodology: depth, contents, rubric, limits, FAQ ----------
RUBRIC = {"villas": ("Small or dated rooms, little privacy", "Comfortable, private villas with a pool in better categories", "Large, design-led villas with pools throughout and real privacy"),
          "reef": ("No house reef — snorkelling by boat trip", "A house reef reachable from the beach, in fair condition", "A healthy drop-off close to shore with big marine life"),
          "dining": ("One or two venues, buffet-led", "Several venues with distinct styles", "Destination restaurants and real variety for a long stay"),
          "fitness": ("Basic gym, little programming", "Good gym plus yoga, classes and a full spa", "A wellness destination: programmes, clinics, serious facilities"),
          "service": ("Inconsistent, slow to fix problems", "Warm and reliable", "Anticipatory, personal and consistently praised"),
          "value": ("Ultra-luxury prices that rarely justify the gap", "Fair for what you get, extras priced sensibly", "Much more than you pay for: plans, transfers or quality at a lower band"),
          "family": ("Adults-only or no children's facilities", "A kids' club and family villas", "Kids' and teens' clubs, family villas and real things to do for all ages")}
def _meth_extra():
    rub = "".join(f'<tr><th scope="row">{LABELS[k]}</th><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for k, (a, b, c) in RUBRIC.items())
    lo = min(RESORTS, key=lambda r: r["score"]); hi = RESORTS[0]
    return (f'<h2 id="rubric">What a 5, a 7 and a 9 look like</h2><p>Sub-scores are editorial, but they are anchored. This is the yardstick we hold every resort against — a resort earns a 9 only when it matches the right-hand column better than almost every other island we score.</p><div style="overflow-x:auto"><table class="cmptable rubt"><thead><tr><th scope="col">Criterion</th><th scope="col">Around 5</th><th scope="col">Around 7</th><th scope="col">9–10</th></tr></thead><tbody>{rub}</tbody></table></div>'
            f'<h2 id="moves">What moves a score — and what never does</h2><div class="mvgrid"><div class="mv up"><b>Can change a score</b><ul><li>A renovation or new villa category</li><li>A new or closed restaurant, kids&#39; club or spa</li><li>A changed transfer (seaplane → speedboat, new domestic flight)</li><li>A corrected fact (see <a href="/corrections/#log">the log</a>)</li><li>A new resort that resets what “best” means for a criterion</li></ul></div><div class="mv no"><b>Never changes a score</b><ul><li>Commission rates or booking volumes</li><li>A resort, PR agency or booking site asking</li><li>Advertising, gifts or hosted stays</li><li>A single viral review</li><li>Price changes from week to week</li></ul></div></div>'
            f'<h2 id="limits">The limits of our method</h2><ul class="ticks"><li><b>Desk research, not stays.</b> Scores compare verified facts and published guest feedback; we do not claim to have stayed at every resort.</li><li><b>Service is the hardest to judge.</b> It rests on consistent patterns in guest reviews and the resort&#39;s set-up (butlers, staff ratios), so treat a one-point service gap as close to a tie.</li><li><b>One point is not a verdict.</b> {E(hi["name"])} ({hi["score"]}) and {E(lo["name"])} ({lo["score"]}) are far apart; resorts one or two points apart are effectively level — that is why head-to-heads call 0–1 points a near tie.</li><li><b>Fixed weights are a choice.</b> Villas and service count most because they shape every hour of a stay. If your priorities differ, re-weight the ranking with the sliders on the <a href="/#wpanel">home page</a>.</li><li><b>Facts age.</b> Restaurants and kids&#39; clubs change; our <a href="/corrections/#open">open questions</a> show where we are least sure.</li></ul>')
METH_FAQ = [("Is the MaldivesScore an average of guest reviews?", "No. It is an editorial score from seven weighted sub-scores. Booking.com guest scores are shown separately, exactly as published."),
            ("Why do villas and service weigh the most?", "They shape every hour of a Maldives stay — you spend far more time in your villa and with the team than anywhere else on the island."),
            ("How often are scores reviewed?", 'In every numbered update, when a fact behind them changes or a new resort is added. Each change is listed in the <a href="/updates/">public update log</a>.'),
            ("Can I use my own weights?", 'Yes — the sliders on the <a href="/#wpanel">home ranking</a> re-rank every resort instantly with your own priorities.'),
            ("Can a resort pay for a better score?", 'No. Nothing on MaldivesScore is for sale. See our <a href="/editorial-standards/#independence">editorial standards</a>.')]
_orig_methodology = methodology
def methodology():
    h = _orig_methodology()
    used = set()
    def addid(m):
        if 'id="' in m.group(1): return m.group(0)
        i = gid(m.group(2)) or "s"
        while i in used: i += "-2"
        used.add(i); return f'<h2 id="{i}"{m.group(1)}>{m.group(2)}</h2>'
    h = re.sub(r"<h2([^>]*)>(.*?)</h2>", addid, h)
    # the long corrections section moves to /corrections/; a short summary stays
    h = re.sub(r'<h2 id="corrections">Corrections policy</h2>.*?</ol>', '<h2 id="corrections">Corrections</h2><p>Facts change. The resort&#39;s own current material wins, conflicts are shown not hidden, silence is never treated as a yes, and every fix is logged. The full policy, all ' + str(len(FACT_FIXES)) + ' published corrections and the ' + str(len(open_questions())) + ' facts we could not confirm are on the <a href="/corrections/">corrections page</a>.</p>', h, count=1, flags=re.S)
    h = h.replace('<h2 id="allscores">', _meth_extra() + '<h2 id="allscores">', 1)
    _ul = '<p>Scores are reviewed in every numbered update, as resorts renovate, change management or open new concepts. The latest updates are below; every change is in the <a href="/updates/">full public update log</a> (also as an <a href="/updates/feed.xml">RSS feed</a>).</p><ul class="ulog">' + "".join(f'<li><a href="/updates/#b{b["n"]}"><b>Batch {b["n"]}</b></a> — {E(b["theme"])}</li>' for b in [x for x in BATCHES if x["n"] is not None][:5]) + "</ul>"
    h = re.sub(r'(<h2 id="updates">Updates</h2>)<p>.*?</p><ul class="ulog">.*?</ul>', lambda m: m.group(1) + _ul, h, count=1, flags=re.S)
    faqh = faq_block(METH_FAQ, "meth-faq")
    h = h.replace('<div class="nextstep">', faqh + '<div class="nextstep">', 1)
    # hero: trust stats + last reviewed
    h = h.replace('<p style="opacity:.85;max-width:640px">One transparent method, applied to every resort.</p>', '<p style="opacity:.85;max-width:640px">One transparent method, applied to every resort.</p>' + stat_grid(trust_stats(), "onhero"), 1)
    # contents sidebar (like the guides)
    heads = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', h.split('<footer')[0])
    heads = [(i, html.unescape(re.sub("<[^>]+>", "", t))) for i, t in heads if i not in ("faq",)]
    toc = '<nav class="gside" aria-label="On this page"><nav class="toc" aria-label="Contents"><b>On this page</b><ol>' + "".join(f'<li><a href="#{i}">{E(t)}</a></li>' for i, t in heads) + '</ol></nav></nav>'
    h = h.replace('<section style="padding-top:40px"><div class="wrap"><article class="article"><p>Every resort gets', '<section style="padding-top:40px"><div class="wrap"><div class="gwrap has-side">' + toc + '<article class="article">' + lastrev() + '<p>Every resort gets', 1)
    h = h.replace('</article></div></section>', '</article></div></div></section>', 1)
    h = h.replace('</head>', ldtag([crumbs_ld([("Home", "/"), ("How we score", "/methodology/")]), faq_ld(METH_FAQ)]) + '</head>', 1)
    return h

# ---------- resort pages: score maths + "how this review was built" ----------
_orig_sources_panel = sources_panel
def sources_panel(r):
    base = _orig_sources_panel(r)
    rows = "".join(f'<tr><th scope="row">{LABELS[k]}</th><td>{r["s"][k]}/10</td><td>× {int(w*100)}%</td><td>{r["s"][k]*w:.2f}</td></tr>' for k, w in WEIGHTS.items())
    tot = sum(r["s"][k]*w for k, w in WEIGHTS.items())
    src = r["d"].get("sources") or []; unc = r["d"].get("unconfirmed") or []
    fx = [f for f in FACT_FIXES if f[2] == r["slug"]]
    bk = BK.get(r["slug"]) or {}
    facts = [f"✓ Facts checked {datetime.date.today().strftime('%B %Y')} against {len(src)} source{'s' if len(src) != 1 else ''} ({', '.join(dict.fromkeys(dom(u) for u in src))})",
             (f"🔍 {len(unc)} point{'s' if len(unc) != 1 else ''} we could not fully confirm — shown above, not guessed" if unc else "🔍 No open questions on this resort's core facts"),
             (f"🛠️ Fact corrected in Batch {fx[0][0]} — before: {fx[0][3].lower()}; now: {fx[0][4][:1].lower() + fx[0][4][1:]}" if fx else ""),
             (f"📷 {len(bk.get('photos') or [])} photos and the guest score ({bk['score']:.1f}{', ' + str(bk['reviews']) + ' reviews' if bk.get('reviews') else ''}) come from Booking.com, unedited" if bk.get("score") else ("📷 Not listed on Booking.com — shown with an illustration, never a copied photo" if not bk.get("photos") else "📷 Photos from Booking.com, unedited")),
             (f"🗓️ First scored {added_txt(r)}" if r.get("added") else "🗓️ Scored since MaldivesScore launched (November 2026)"),
             "💸 No payment, gift or hosted stay from the resort; a Booking.com commission never changes a score"]
    return base + (f'<div class="panel howbuilt" id="howbuilt"><h2>🧾 How this review was built</h2><p class="sub">Every number on this page, traceable. The score is our editorial judgement; the facts come from the sources listed.</p>'
                   f'<ul class="hbl">' + "".join(f"<li>{E(x)}</li>" for x in facts if x) + '</ul>'
                   f'<details class="dtab"><summary>See the maths: how {r["score"]}/100 is calculated</summary><div style="overflow-x:auto"><table class="cmptable"><caption class="sr">Sub-score times weight for {E(r["name"])}</caption><thead><tr><th scope="col">Criterion</th><th scope="col">Sub-score</th><th scope="col">Weight</th><th scope="col">Points</th></tr></thead><tbody>{rows}<tr><th scope="row">Total</th><td></td><td>100%</td><td><b>{tot:.2f}</b></td></tr></tbody></table></div><p>{tot:.2f} × 10 = <b>{round(tot*10)}/100</b> — rank #{r["rank"]} of {len(RESORTS)}. Same formula for every resort: <a href="/methodology/#rubric">what each sub-score means</a>.</p></details>'
                   f'<p class="btnrow" style="margin:14px 0 0"><a class="btn btn-ghost sm" href="/corrections/#report">Spotted something out of date?</a><a class="btn btn-ghost sm" href="/editorial-standards/">Our editorial standards</a><a class="btn btn-ghost sm" href="/updates/">What&#39;s new</a></p></div>')

# ---------- shared "facts behind this page" box for best-for, atoll, guide, month, compare pages ----------
def facts_box(rs, title="📑 The facts behind this page", lead="", extra_src=None, more=""):
    rs = [r for r in rs if r]
    src = [u for r in rs for u in r["d"].get("sources") or []]
    oq = [(r, u) for r in rs for u in r["d"].get("unconfirmed") or []]
    li = [f"{len(rs)} resort{'s' if len(rs) != 1 else ''} covered here, their facts checked against {len(src)} source links on {len({dom(u) for u in src})} sites"] if rs else []
    if extra_src: li.append("Also checked against: " + " · ".join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(n)}</a>' for n, u in extra_src))
    if rs: li.append(f"{len(oq)} open question{'s' if len(oq) != 1 else ''} on these resorts: " + "; ".join(f'<a href="/resorts/{r["slug"]}/#unconfirmed">{E(r["name"])}</a>' for r in {x["slug"]: x for x, _ in oq}.values()) if oq else "No open questions on these resorts' core facts")
    li.append('Scores are editorial and identical everywhere on the site · <a href="/editorial-standards/#fact-opinion">fact vs opinion</a> · <a href="/corrections/">corrections</a> · <a href="/updates/">what&#39;s new</a>')
    return f'<div class="factsbox"><h2>{title}</h2>{("<p>" + lead + "</p>") if lead else ""}<ul class="ticks">' + "".join(f"<li>{x}</li>" for x in li) + f'</ul>{more}</div>'

_orig_best_page = best_page
def best_page(b):
    h = _orig_best_page(b)
    box = facts_box(best_list(b), lead=f"Every resort in this ranking is scored with the same seven sub-scores, re-weighted for {E(b['title'].lower())} — see <a href=\"/methodology/#lists\">how the rankings work</a>.")
    return h.replace('<h2 class="h2" style="margin-top:44px">Other rankings', box + '<h2 class="h2" style="margin-top:44px">Other rankings', 1) if '<h2 class="h2" style="margin-top:44px">Other rankings' in h else _inject_before_foot(h, box)

def _inject_before_foot(h, box):
    i = h.rfind("</main>")
    return h[:i] + f'<div class="wrap" style="padding-bottom:30px">{box}</div>' + h[i:] if i > 0 else h

_orig_atoll_page = atoll_page
def atoll_page(a):
    h = _orig_atoll_page(a)
    box = facts_box([r for r in RESORTS if r["atoll"] == a], f"📑 The facts behind the {E(a)} Atoll page", extra_src=[("Statoids (atoll names & capitals)", "https://statoids.com/umv.html"), ("List of Maldives airports", "https://en.wikipedia.org/wiki/List_of_airports_in_the_Maldives")], lead="Atoll names, capital and nearest airport are verified facts; resort counts, averages and transfer times are worked out from our data; the month strip is editorial guidance — <a href=\"/methodology/#atolls\">how we describe atolls</a>.")
    return _inject_before_foot(h, box)

_orig_blog_post = blog_post
def blog_post(p):
    h = _orig_blog_post(p)
    body = p["body"](RESORTS)
    ext = list(dict.fromkeys(dom(u) for u in re.findall(r'href="(https?://[^"]+)"', body) if "booking.com" not in u and "kqzyfj" not in u))
    rs = post_resorts(p)
    li = [f"Updated {datetime.date.today().strftime('%B %Y')} · {len(rs)} resort{'s' if len(rs) != 1 else ''} recommended, every one picked by our published scores — <a href=\"/methodology/#guides\">how guides pick resorts</a>"]
    li.append(("External sources cited: " + ", ".join(E(x) for x in ext[:8]) + (" …" if len(ext) > 8 else "")) if ext else "Resort facts come from the sources listed on each linked review")
    li.append("No resort paid to appear in this guide; prices are never quoted — we link to live rates")
    li.append('Spotted something out of date? See our <a href="/corrections/">corrections policy</a> · <a href="/editorial-standards/">editorial standards</a>')
    box = '<div class="factsbox gfacts"><h2>About this guide</h2><ul class="ticks">' + "".join(f"<li>{x}</li>" for x in li) + '</ul></div>'
    return h.replace('<p style="margin-top:40px"><a class="btn btn-primary" href="/#quiz" data-quiz>', box + '<p style="margin-top:40px"><a class="btn btn-primary" href="/#quiz" data-quiz>', 1)

_orig_blog_index = blog_index
def blog_index():
    h = _orig_blog_index()
    box = ('<div class="factsbox"><h2>🧭 How our guides are made</h2><ul class="ticks">'
           f'<li>Every resort a guide recommends comes from the same published scores — no hand-picked favourites, no paid inclusions (<a href="/methodology/#guides">how guides pick resorts</a>).</li>'
           '<li>Taxes, climate figures and marine-life seasons come from named official sources and carry their date.</li>'
           '<li>Every guide shows when it was last updated; every change is in the <a href="/updates/">public update log</a>.</li>'
           f'<li>Found a mistake? <a href="/corrections/">Corrections</a> · <a href="/editorial-standards/">editorial standards</a></li></ul></div>')
    return _inject_before_foot(h, box)

_orig_month_page = month_page
def month_page(i):
    h = _orig_month_page(i)
    box = facts_box([r for r, _ in mbest(i, 8)], f"📑 Where the {MONTHS[i][0]} numbers come from", extra_src=[("Weather Atlas — Malé climate", "https://www.weather-atlas.com/en/maldives/male-climate"), ("NOAA NCEI — WMO 1981–2010 normals", "https://www.ncei.noaa.gov/products/wmo-climate-normals")], lead="Temperatures, rainfall and rain days are long-term averages for Malé, not a forecast; the five 1–5 ratings and resort picks follow our published rules — <a href=\"/methodology/#months\">how we rate months</a>.")
    return _inject_before_foot(h, box)

_orig_when_page = when_page
def when_page():
    h = _orig_when_page()
    box = facts_box([], "📑 Where these numbers come from", extra_src=[("Weather Atlas — Malé climate", "https://www.weather-atlas.com/en/maldives/male-climate"), ("NOAA NCEI — WMO 1981–2010 normals", "https://www.ncei.noaa.gov/products/wmo-climate-normals")], lead="Monthly temperatures, rainfall and rain days are long-term averages for Malé (Hulhulé), cross-checked against the WMO 1981–2010 normals. Seasons vary year to year, and wildlife sightings are never guaranteed — <a href=\"/methodology/#months\">how we rate months</a>.")
    return _inject_before_foot(h, box)

_orig_compare = compare
def compare():
    h = _orig_compare()
    box = ('<div class="factsbox"><h2>⚖️ How the compare tool decides</h2><ul class="ticks">'
           '<li>Each row highlights the higher sub-score; equal rows stay unmarked. Shorter transfers and lower price bands win their rows; facts like atoll or villa count are shown, never “won”.</li>'
           '<li>The verdict uses the MaldivesScore only — a gap of 0–1 points is a near tie, 2–4 a close call, 5+ a clear winner (<a href="/methodology/#vs">full rules</a>).</li>'
           f'<li>Every fact comes from the sources listed on each resort&#39;s review; <a href="/corrections/#open">{len(open_questions())} open questions</a> are flagged on those pages rather than guessed.</li>'
           '<li>Booking.com guest scores are shown as published, next to — never mixed into — our score.</li></ul></div>')
    return _inject_before_foot(h, box)

_orig_home = home
def home():
    h = _orig_home()
    b = LASTB
    band = (f'<section class="trustband" aria-labelledby="tbh"><div class="wrap"><div class="tbhead"><div><span class="kicker">Why trust MaldivesScore</span><h2 id="tbh" class="h2" style="margin:6px 0 8px">Every score explained. Every fix in public.</h2><p class="muted" style="max-width:640px;margin:0">One method for all {len(RESORTS)} resorts, facts traced to official sources, open questions shown instead of guesses — and nothing for sale.</p></div>'
            + (f'<a class="tbnew" href="/updates/#b{b["n"]}"><small>Latest update · {nice_date(b["date"])}</small><b>Batch {b["n"]}: {E(b["theme"][:70])}</b><span>{len(b["bullets"])} changes →</span></a>' if b else "")
            + f'</div>{stat_grid(trust_stats())}{trust_cards()}</div></section>')
    h = h.replace("</head>", ldtag(org_ld()) + "</head>", 1)
    i = h.rfind("</main>")
    j = h.rfind('<section', 0, i)
    # put it before the last section on the page (the FAQ/closing block) when possible
    k = h.find('id="faq"')
    if k > 0:
        j = h.rfind('<section', 0, k)
        return h[:j] + band + h[j:]
    return h[:i] + band + h[i:]

# ---------- schema: publisher principles on every MaldivesScore Organization ----------
_extra_json = ", ".join(f'"{k}": "{v}"' for k, v in ORG_EXTRA.items())
_orig_write = write
def write(path, content):
    if path.endswith("/") or path.endswith(".html"):
        content = re.sub(r'(\{"@type": ?"Organization", ?"name": ?"MaldivesScore")(?!, ?"publishingPrinciples")', lambda m: m.group(1) + ", " + _extra_json, content)
        content = content.replace('"@type":"Organization","name":"MaldivesScore"', '"@type":"Organization","name":"MaldivesScore",' + _extra_json.replace(": ", ":").replace(", ", ","))
    return _orig_write(path, content)

# ---------- search: index the new trust pages ----------
_orig_search_index = search_index
def search_index():
    out = _orig_search_index()
    out += [dict(t="What's new: public update log", u="/updates/", k="Site", m=f"{NCHANGES} changes in {NB} updates", p="", s="updates update log changelog what's new whats new changes news batch"),
            dict(t="Corrections policy & log", u="/corrections/", k="Site", m=f"{len(FACT_FIXES)} fact corrections, {len(open_questions())} open questions", p="", s="corrections correction mistake error wrong fix report open questions unconfirmed rebrand former name"),
            dict(t="Editorial standards", u="/editorial-standards/", k="Site", m="Fact vs opinion, sources, independence", p="", s="editorial standards independence sources trust ethics fact opinion paid sponsored commission policy"),
            dict(t="About MaldivesScore", u="/about/", k="Site", m="Who we are and how the site is funded", p="", s="about who we are mission funded funding contact team")]
    for x in out[-4:]: x["s"] = " ".join(dict.fromkeys(x["s"].split()))
    return out

# ---------- Batch 18: resort hero trust line links to the evidence; vs + index pages get a facts box ----------
_orig_detail = detail
def detail(r):
    h = _orig_detail(r)
    n = len(r["d"].get("unconfirmed") or [])
    extra = (f' · <a href="#unconfirmed">{n} open question{"s" if n != 1 else ""}</a>' if n else "") + ' · <a href="#howbuilt">how this score is built</a>'
    return re.sub(r'(scores reviewed [A-Z][a-z]+ \d{4}) · <a href="/methodology/">how we score</a>', lambda m: m.group(1) + extra, h, count=1)

_orig_vs_page = vs_page
def vs_page(a, b):
    h = _orig_vs_page(a, b)
    return _inject_before_foot(h, facts_box([a, b], "📑 The facts behind this head-to-head", lead='The winner is the higher MaldivesScore; each row is compared on its own and equal rows stay unmarked — <a href="/methodology/#vs">how we decide a head-to-head</a>.'))

_orig_best_index = best_index
def best_index():
    return _inject_before_foot(_orig_best_index(), facts_box(RESORTS, "📑 One method behind every ranking", lead=f'All {len(BESTS)} rankings re-weight the same seven published sub-scores; hard requirements (surf, all-inclusive, no seaplane…) are applied from verified facts only — <a href="/methodology/#lists">how the rankings work</a>.'))
_orig_atolls_index = atolls_index
def atolls_index():
    return _inject_before_foot(_orig_atolls_index(), facts_box(RESORTS, "📑 The facts behind the atoll guides", extra_src=[("Statoids (atoll names & capitals)", "https://statoids.com/umv.html"), ("List of Maldives airports", "https://en.wikipedia.org/wiki/List_of_airports_in_the_Maldives")], lead='The map is schematic, not to scale; atoll names, capitals and airports are verified facts, the rest is worked out from our resort data — <a href="/methodology/#atolls">how we describe atolls</a>.'))
_orig_vs_index = vs_index
def vs_index(pairs):
    return _inject_before_foot(_orig_vs_index(pairs), facts_box([], "📑 How every head-to-head is decided", lead=f'{len(pairs)} match-ups, one set of rules: higher MaldivesScore wins, 0–1 points is a near tie, 2–4 a close call, 5+ a clear winner — <a href="/methodology/#vs">full rules</a>.'))

# ===== Batch 24 (ROADMAP 96): worked example per sub-score on /methodology/ =====
def _worked_example():
    import json as _j
    try: FX = _j.load(open("facts.json"))
    except Exception: FX = {}
    r = next((x for x in sorted(RESORTS, key=lambda x: -x["score"]) if x["slug"] in FX), None)
    if not r: return ""
    f = FX[r["slug"]]; tot = f.get("totals") or {}; sg = f.get("spa_gym") or {}; kc = f.get("kids_club") or {}
    ev = {
        "villas": f"{len(f.get('villas') or [])} villa categories on the official site" + (f", {tot['villas']} villas in total" if tot.get("villas") else "") + f"; {sum(1 for v in f.get('villas') or [] if v.get('private_pool'))} categories with a private pool.",
        "reef": ((f.get("house_reef") or {}).get("description") or "House reef as described by the resort.")[:220],
        "dining": f"{len(f.get('restaurants') or [])} restaurants and bars listed by name on the official site.",
        "fitness": "; ".join(x for x in [sg.get("spa_name") and f"Spa: {sg['spa_name']}", (sg.get("gym_note") or "")[:120], (sg.get("yoga") or "")[:120]] if x),
        "service": "Editorial judgement from the resort's service model and Booking.com guest feedback" + (f" (guest score {BK[r['slug']]['score']:.1f})" if BK.get(r['slug'], {}).get('score') else "") + ".",
        "value": f"Price tier {TIER_TXT[r['tier']]} weighed against what is included; dated Booking.com price snapshots, never invented prices.",
        "family": (f"Kids' club: {kc.get('name')}, ages {kc.get('ages', 'not stated')}." if kc.get("name") else "Kids' facilities as described by the resort."),
    }
    rows = "".join(f'<tr><th scope="row">{LABELS[k]}</th><td>{r["s"][k]}/10</td><td>× {int(w*100)}%</td><td>{r["s"][k]*w:.2f}</td><td>{E(ev.get(k, ""))}</td></tr>' for k, w in WEIGHTS.items())
    t = sum(r["s"][k]*w for k, w in WEIGHTS.items())
    return (f'<h2 id="worked">Worked example: {E(r["name"])}</h2><p>How one real score is built, criterion by criterion. The sub-score is our editorial judgement; the right-hand column is the official evidence it rests on (from <a href="/resorts/{r["slug"]}/">{E(r["name"])}</a>&#39;s own website, checked 30 November 2026).</p>'
            f'<div style="overflow-x:auto"><table class="cmptable"><caption class="sr">Worked score example</caption><thead><tr><th scope="col">Criterion</th><th scope="col">Sub-score</th><th scope="col">Weight</th><th scope="col">Points</th><th scope="col">Evidence</th></tr></thead><tbody>{rows}</tbody>'
            f'<tfoot><tr><th scope="row">Total</th><td colspan="2"></td><td><b>{t:.2f}</b></td><td>× 10 = {t*10:.1f}, rounded to <b>{r["score"]}/100</b>.</td></tr></tfoot></table></div>'
            f'<p class="muted">Every resort page has the same table under “How this review was built”.</p>')

_b24_meth = methodology
def methodology():
    h = _b24_meth()
    return h.replace('<h2 id="allscores">', _worked_example() + '<h2 id="allscores">', 1)


# ---------- press & media (Batch 25, ROADMAP 99) ----------
def press_page():
    F25 = {k: v for k, v in json.load(open("facts.json")).items() if not k.startswith("_")}
    nv = sum(len(F25[s].get("villas") or []) for s in F25)
    stats = [(str(len(RESORTS)), "resorts scored on 7 criteria"), (str(len(POSTS)), "guides"), (str(len(F25)), "resorts with official fact files"), (str(nv), "villa categories documented")]
    data = [("/data/house-reef-ranking/", "House-reef ranking", "every resort's house-reef score with transfer data"), ("/data/transfer-times/", "Transfer times", "type and minutes from Velana airport for every resort"),
            ("/data/price-seasonality/", "Prices by season", "dated Booking.com from-prices for a February, May and August stay"), ("/blog/maldives-weather-by-month/", "Weather by month", "WMO 1991–2020 climate normals for three stations"),
            ("/blog/all-maldives-atolls/", "All 20 atolls", "codes, capitals and inhabited islands from the 2022 census"), ("/expert/", "Maldives Expert", "a free AI guide that answers only from this site's data")]
    faq = [("Can I quote MaldivesScore data?", "Yes. Scores, rankings and our datasets are free to quote with a link to the page you used. The datasets are published under CC BY 4.0."),
           ("Can I use your photos?", "No. Resort photos on this site are Booking.com affiliate content shown under that programme; we cannot license them to anyone."),
           ("Do resorts pay to appear?", "No. Listings, scores and rankings are never for sale. See how we make money."),
           ("How do I report a mistake in your data?", "See the corrections page: it lists open questions and every correction we have made.")]
    ld = [crumbs_ld([("Home", "/"), ("Press & media", "/press/")]), faq_ld(faq), {"@context": "https://schema.org", "@type": "WebPage", "name": "MaldivesScore press & media", "url": SITE + "/press/", "dateModified": TODAY, "publisher": org_ld()}]
    body = f'''<p class="lead" style="font-size:19px">Writing about the Maldives? Everything on MaldivesScore is free to cite: independent resort scores, official facts with their sources, open datasets and a free AI guide. This page collects what journalists, bloggers and researchers ask for most.</p>
<h2 id="numbers">The site in numbers</h2>{stat_grid(stats, "c4")}
<h2 id="data">Free data and tools you can cite</h2><ul class="ticks">{"".join(f'<li><a href="{u}"><b>{E(t)}</b></a> — {E(d)}</li>' for u, t, d in data)}</ul>
<h2 id="cite">How to cite us</h2><p style="overflow-wrap:anywhere">Use the page title and link, for example: “Source: MaldivesScore, <i>Maldives house-reef ranking</i>, {SITE}/data/house-reef-ranking/ (accessed {nice_date(TODAY)})”. Scores are editorial judgements; facts on resort pages carry their own official source link — please cite that source for a fact, and us for a score or ranking.</p>
<h2 id="method">Method in one paragraph</h2><p>Each resort is scored 1–10 on villas, house reef, dining, gym &amp; wellness, service, value and families, then weighted to a score out of 100. Facts come from the resort&#39;s own website and fact sheet first; conflicts are shown, not hidden. Full detail: <a href="/methodology/">how we score</a> · <a href="/editorial-standards/">editorial standards</a> · <a href="/corrections/">corrections</a> · <a href="/updates/">public update log</a>.</p>
<h2 id="contact">Contact</h2><div class="repbox"><p><b>A public press contact arrives with our move to the maldivesscore.com domain.</b> Until then, every figure on this page links to its source, and our update log shows when each page last changed.</p></div>
<h2 id="brand">Name and logo</h2><p>Please write the name as one word, <b>MaldivesScore</b>. You may use our <a href="/assets/icon-512.png">square logo (PNG, 512 px)</a> when linking to us; please don&#39;t alter it.</p>
{faq_block(faq)}'''
    return head("Press & Media: Cite MaldivesScore Data, Rankings and Tools", f"For journalists and researchers: free Maldives datasets (house reefs, transfer times, prices by season, climate normals), how to cite MaldivesScore, our method and logo.", "/press/", "".join(ldtag(x) for x in ld)) + thero("Press &amp; media", "Free Maldives data, rankings and tools to cite.", 3, [("Press & media", None)]) + f'<section style="padding-top:34px"><div class="wrap"><article class="article">{body}</article></div></section>' + foot()
