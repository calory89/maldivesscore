# Videos, creators and the resort-partner programme (2-dec-2026).
# Carlos: "haz esto dentro de la web para que nos inviten si o si" — (1) a ranking of the Maldives YouTubers/creators
# with views and engagement, (2) one own "MaldivesScore Verified" video slot per hotel on top, third-party videos below,
# (3) a dashboard per hotel (visits, Booking clicks, ranking position), (4) a YouTube aggregator as filler.
# Data: data/yt_videos.json + data/yt_creators.json (YouTube Data API via Composio, public statistics only),
# videos.json (official resort channels). Videos are embedded on click (youtube-nocookie), never copied or hosted.
# No thumbnails are hotlinked: the click-to-play facade is the existing .ytlite button.
import json, os, re, datetime
import hotelpages as HP

_D = os.path.dirname(os.path.abspath(__file__))
def _j(p, d):
    try: return json.load(open(os.path.join(_D, p)))
    except Exception: return d
YT = _j("data/yt_videos.json", {})
CR = _j("data/yt_creators.json", [])
OFF = {k: v for k, v in _j("videos.json", {}).items() if not k.startswith("_")}
CHECKED = "2026-12-02"
B = None  # build module, set by register()
# Official resort / hotel-group channels are not creators: kept as videos, left out of the creator ranking.
_G = re.compile(r"hotels? ?(&|and) ?resorts|resorts ?(&|and) ?(hotels|spas|private)|six senses|anantara|sun siyam|one ?& ?only|hyatt|waldorf|m[eé]ridien|lily beach|heritance|emerald collection|coco collection|\| official|mgallery|bandos|baros|nautilus|conrad|vilamendhoo|angsana|intercontinental|jobmaldives|travel trade", re.I)
def brand(name, resorts):
    l = name.lower()
    if _G.search(name): return True
    for r in resorts:
        c = re.sub(r"\b(maldives|resort|spa|island|private|the|at|&|and|hotel|lagoon)\b", "", r["name"], flags=re.I).strip(" -|,").lower()
        if len(c) >= 5 and c in l: return True
    return False


def n(x):
    x = int(x or 0)
    if x >= 1e6: return f"{x/1e6:.1f}M".replace(".0M", "M")
    if x >= 1e3: return f"{x/1e3:.0f}K" if x >= 1e4 else f"{x/1e3:.1f}K".replace(".0K", "K")
    return str(x)

def eng(l, c, v): return (l + c) / v * 100 if v else 0

def dur(d):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m: return ""
    h, mi, s = (int(x or 0) for x in m.groups())
    return f"{h}:{mi:02d}:{s:02d}" if h else f"{mi}:{s:02d}"

def vids(slug):
    off = OFF.get(slug, {}).get("id")
    return [v for v in YT.get(slug, []) if v["id"] != off]


def ytbtn(id_, title, ch):
    E = B.E
    return (f'<button type="button" class="ytlite" data-yt="{E(id_)}" aria-label="Play video: {E(title)}">'
            f'<span class="ytplay" aria-hidden="true">▶</span><span class="yttitle">{E(title)}</span><span class="ytch">{E(ch)} · YouTube</span></button>')

def vcard(v, r=None):
    E = B.E
    meta = f'{n(v["v"])} views · {n(v["l"])} likes · {eng(v["l"], v["c"], v["v"]):.1f}% engagement · {dur(v["d"])} · {v["p"][:7]}'
    res = f'<a href="/resorts/{r["slug"]}/videos/">{E(r["name"])}</a> · ' if r else ""
    return (f'<figure class="vcard">{ytbtn(v["id"], v["t"], v["ch"])}<figcaption><b>{E(v["t"])}</b>'
            f'<span class="muted">{res}<a href="https://www.youtube.com/channel/{E(v["cid"])}" rel="nofollow noopener" target="_blank">{E(v["ch"])}</a> ({n(v["subs"])} subscribers)</span>'
            f'<span class="vmeta">{meta}</span></figcaption></figure>')

def vld(v, r):
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": v["t"][:200],
            "description": f'{v["t"]} — video about {r["name"]} (Maldives) by {v["ch"]} on YouTube.',
            "thumbnailUrl": f'https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg', "uploadDate": v["p"],
            "duration": v["d"], "embedUrl": f'https://www.youtube-nocookie.com/embed/{v["id"]}',
            "interactionStatistic": {"@type": "InteractionCounter", "interactionType": {"@type": "WatchAction"}, "userInteractionCount": int(v["v"])},
            "author": {"@type": "Person", "name": v["ch"], "url": f'https://www.youtube.com/channel/{v["cid"]}'}}


def verified_slot(r):
    E = B.E
    return (f'<div class="panel vslot" id="verified"><span class="vbadge">✓ MaldivesScore Verified</span>'
            f'<h2>Our own video of {E(r["name"])}: not filmed yet</h2>'
            f'<p>We are filming our own <b>MaldivesScore Verified</b> videos: one unsponsored walk-through per resort, shot during a real stay with the same checklist everywhere — '
            f'arrival and transfer, villa, house reef, restaurants, gym and spa, kids&#39; club. The video sits here, at the top of this page, above every third-party video. '
            f'{E(r["name"])} has not been filmed yet.</p>'
            f'<p><a class="btn btn-ghost sm" href="/for-resorts/#invite">Work at {E(r["name"])}? Invite our team →</a> '
            f'<a class="btn btn-ghost sm" href="/partners/{r["slug"]}/">Resort dashboard</a></p>'
            f'<p class="muted" style="font-size:13px">A stay never buys a score: the score follows <a href="/methodology/">the same method</a> for every resort, invited or not.</p></div>')


def resort_page(r, shell):
    E = B.E; s = r["slug"]; nm = E(r["name"]); vs = vids(s); off = OFF.get(s)
    tv = sum(v["v"] for v in vs); chans = sorted({(v["cid"], v["ch"]) for v in vs}, key=lambda c: -max(x["subs"] for x in vs if x["cid"] == c[0]))
    body = verified_slot(r)
    if off:
        body += (f'<div class="panel" id="official"><h2>Official video from {E(off["channel"])}</h2>'
                 f'<p>Published by the resort or its group on YouTube. Marketing footage: good for the layout and the look of the villas and lagoon, not a review.</p>'
                 f'{ytbtn(off["id"], off["title"], off["channel"])}</div>')
    if vs:
        top = max(vs, key=lambda v: eng(v["l"], v["c"], v["v"]) if v["v"] > 5000 else 0)
        body += (f'<div class="panel" id="creators"><h2>{len(vs)} creator videos of {nm}, by views</h2>'
                 f'<p>Independent YouTube videos that name {nm} in the title, sorted by views. Together they have <b>{n(tv)} views</b> from {len(chans)} channel{"s" if len(chans) != 1 else ""}. '
                 f'The most watched is <b>{E(vs[0]["t"])}</b> by {E(vs[0]["ch"])} ({n(vs[0]["v"])} views); the most engaging (likes and comments per view) is by {E(top["ch"])} at {eng(top["l"], top["c"], top["v"]):.1f}%. '
                 f'Statistics are public YouTube data, checked {CHECKED}. Videos only load, in YouTube&#39;s privacy-enhanced mode, when you press play.</p>'
                 f'<div class="vgrid">{"".join(vcard(v) for v in vs)}</div></div>')
        body += (f'<div class="panel"><h2>Who films {nm}</h2><ul class="ticks">' + "".join(
                 f'<li><a href="https://www.youtube.com/channel/{E(c)}" rel="nofollow noopener" target="_blank">{E(ch)}</a> — {n(max(x["subs"] for x in vs if x["cid"] == c))} subscribers, '
                 f'{sum(1 for x in vs if x["cid"] == c)} video{"s" if sum(1 for x in vs if x["cid"] == c) != 1 else ""} here</li>' for c, ch in chans[:8])
                 + '</ul><p>See the full <a href="/creators/">ranking of Maldives resort creators</a> and the <a href="/videos/">best Maldives resort videos</a>.</p></div>')
    else:
        body += f'<div class="panel"><h2>Creator videos</h2><p>We have not found an independent YouTube video that names {nm} in its title yet. Browse the <a href="/videos/">best Maldives resort videos</a> instead.</p></div>'
    body += (f'<div class="panel"><h2>Watch, then check the facts</h2><p>Videos show one stay on one day. Before you book, compare the {nm} '
             f'<a href="/resorts/{s}/villas/">villas</a>, <a href="/resorts/{s}/snorkelling-diving/">house reef</a> and <a href="/resorts/{s}/reviews/">guest scores</a> — '
             f'MaldivesScore rates it <b>{r["score"]}/100</b>, #{r["rank"]} of {len(B.RESORTS)}.</p></div>')
    faq = [(f"Is there a video tour of {r['name']}?", (f"Yes — the official video from {off['channel']} and " if off else "Yes — ") + f"{len(vs)} independent creator videos, listed on this page by views." if (vs or off) else "Not one we could verify yet."),
           (f"Does MaldivesScore have its own video of {r['name']}?", "Not yet. Our MaldivesScore Verified videos are filmed during a real stay with the same checklist at every resort; this one is on our list.")]
    ld = [vld(v, r) for v in vs[:6]]
    return shell(r, "videos", f"{r['name']} Videos: Tours by YouTubers & Official Film ({B.YEAR})",
                 f"Video tours of {r['name']}: {len(vs)} creator videos sorted by views ({n(tv)} views in total){', plus the official film' if off else ''}. Watch before you book.",
                 f"{nm}: video tours", body, faq, ld)


def register(build_module):
    global B
    B = build_module
    if not any(p[0] == "videos" for p in HP.PAGES): HP.PAGES.append(("videos", "Videos", "🎬"))
    if resort_page not in HP.EXTRA: HP.EXTRA.append(resort_page)


# ---------------- hubs ----------------
def _hero(crumb, h1, p):
    return (f'<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / {crumb}</div>'
            f'<h1 style="font-size:clamp(30px,5vw,52px);margin:10px 0 8px">{h1}</h1><p style="opacity:.9;max-width:760px;margin:0">{p}</p></div></section>')

def _faq(faq):
    E = B.E
    return '<div class="panel faq"><h2>FAQ</h2>' + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq) + "</div>"

def _faqld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def videos_hub():
    E = B.E; RS = {r["slug"]: r for r in B.RESORTS}
    allv = [(v, RS[s]) for s in YT if s in RS for v in vids(s)]
    seen, top = set(), []
    for v, r in sorted(allv, key=lambda x: -x[0]["v"]):
        if v["id"] in seen: continue
        seen.add(v["id"]); top.append((v, r))
    tot = sum(v["v"] for v, _ in top)
    per = sorted({r["slug"]: r for _, r in top}.values(), key=lambda r: -sum(v["v"] for v in vids(r["slug"])))
    rows = "".join(f'<tr><th scope="row"><a href="/resorts/{r["slug"]}/videos/">{E(r["name"])}</a></th><td>{len(vids(r["slug"]))}</td><td>{n(sum(v["v"] for v in vids(r["slug"])))}</td><td>{"✓" if r["slug"] in OFF else "—"}</td><td>{r["score"]}</td></tr>' for r in per)
    faq = [("What is the most watched Maldives resort video on YouTube?", f'Among the videos we track, it is "{top[0][0]["t"]}" by {top[0][0]["ch"]} about {top[0][1]["name"]}, with {n(top[0][0]["v"])} views (checked {CHECKED}).'),
           ("How do you pick these videos?", "We search YouTube for every resort we rank, keep only embeddable videos that name the resort in the title, and sort them by public view counts. Statistics come from the YouTube Data API."),
           ("What is a MaldivesScore Verified video?", "Our own unsponsored walk-through of a resort, filmed during a real stay with the same checklist everywhere. It sits above all third-party videos on each resort's video page.")]
    ld = [B.crumbs_ld([("Home", "/"), ("Videos", "/videos/")]), _faqld(faq),
          {"@context": "https://schema.org", "@type": "ItemList", "name": "Most watched Maldives resort videos", "numberOfItems": 24,
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{B.SITE}/resorts/{r["slug"]}/videos/', "name": v["t"][:120]} for i, (v, r) in enumerate(top[:24])]}]
    html = B.head(f"Best Maldives Resort Videos {B.YEAR}: {len(top)} YouTube Tours Ranked", f"The most watched video tours of Maldives resorts: {len(top)} YouTube videos across {len(per)} resorts, {n(tot)} views, ranked by views and engagement.", "/videos/", "".join(B.ldtag(x) for x in ld)) + _hero(
        "Videos", "🎬 The best Maldives resort videos", f"{len(top)} YouTube tours of {len(per)} resorts we rank, {n(tot)} views in total — sorted by views, with likes and engagement. Click to play; nothing loads from YouTube until you do.") + f'''
<div class="wrap" style="margin:22px auto 40px">
<div class="panel"><h2>The 24 most watched</h2><div class="vgrid">{"".join(vcard(v, r) for v, r in top[:24])}</div></div>
<div class="panel"><h2>Videos by resort</h2><div class="tblwrap"><table class="cmptable"><thead><tr><th scope="col">Resort</th><th scope="col">Creator videos</th><th scope="col">Views</th><th scope="col">Official film</th><th scope="col">Score</th></tr></thead><tbody>{rows}</tbody></table></div></div>
<div class="panel"><h2>Coming: MaldivesScore Verified</h2><p>Every resort video page has a slot at the top for our own unsponsored walk-through, filmed with the same checklist at every resort. <a href="/creators/">Who films the Maldives</a> · <a href="/for-resorts/">For resorts</a></p></div>
{_faq(faq)}</div>''' + B.foot()
    B.write("/videos/", html)


def creators_page():
    E = B.E; RS = {r["slug"]: r for r in B.RESORTS}
    byc = {}
    for s, L in YT.items():
        for v in L: byc.setdefault(v["cid"], {})[v["id"]] = v
    rows, cards = "", ""
    lst = [c for c in CR if c.get("mviews") and not brand(c["name"], B.RESORTS)][:100]
    for i, c in enumerate(lst):
        vs = list(byc.get(c["cid"], {}).values())
        e = eng(sum(v["l"] for v in vs), sum(v["c"] for v in vs), sum(v["v"] for v in vs))
        res = [RS[s] for s in c["res"] if s in RS]
        rl = ", ".join(f'<a href="/resorts/{r["slug"]}/videos/">{E(r["name"])}</a>' for r in res[:4]) + (f" +{len(res)-4}" if len(res) > 4 else "")
        rows += (f'<tr><td>{i+1}</td><th scope="row"><a href="https://www.youtube.com/channel/{E(c["cid"])}" rel="nofollow noopener" target="_blank">{E(c["name"])}</a></th>'
                 f'<td>{n(c["subs"])}</td><td>{c["mv"]}</td><td>{n(c["mviews"])}</td><td>{f"{e:.1f}%" if e else "hidden"}</td><td>{rl}</td></tr>')
    t = lst[0]
    faq = [("Who is the biggest Maldives resort YouTuber?", f'By views on Maldives resort videos in our set, {t["name"]} ranks first: {t["mv"]} videos, {n(t["mviews"])} views, {n(t["subs"])} subscribers (checked {CHECKED}).'),
           ("How is this ranking calculated?", "We rank channels by total views on their YouTube videos that name a Maldives resort we cover. Engagement is likes plus comments divided by views on those videos. All numbers are public YouTube statistics."),
           ("Can creators or resorts pay to be listed?", "No. The ranking comes only from public YouTube data. Creators who are missing can tell us about their videos and we add them if they qualify.")]
    ld = [B.crumbs_ld([("Home", "/"), ("Creators", "/creators/")]), _faqld(faq),
          {"@context": "https://schema.org", "@type": "ItemList", "name": "Top Maldives resort YouTube creators", "numberOfItems": len(lst),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["name"], "url": f'https://www.youtube.com/channel/{c["cid"]}'} for i, c in enumerate(lst[:50])]}]
    html = B.head(f"Top Maldives Travel YouTubers {B.YEAR}: {len(lst)} Creators Ranked by Views", f"The {len(lst)} YouTube creators with the most-watched Maldives resort videos, ranked by views, with subscribers, engagement and the resorts they filmed.", "/creators/", "".join(B.ldtag(x) for x in ld)) + _hero(
        "Creators", "📹 Top Maldives resort creators", f"The {len(lst)} independent YouTube creators whose Maldives resort videos get the most views — {len(CR)} channels tracked across {len(YT)} resorts; official resort and hotel-group channels are left out. Public YouTube data, checked {CHECKED}.") + f'''
<div class="wrap" style="margin:22px auto 40px">
<div class="panel"><h2>Ranking by views on Maldives resort videos</h2><div class="tblwrap"><table class="cmptable crtable"><thead><tr><th scope="col">#</th><th scope="col">Channel</th><th scope="col">Subscribers</th><th scope="col">Resort videos</th><th scope="col">Views</th><th scope="col">Engagement</th><th scope="col">Resorts filmed</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted" style="font-size:13px">Views and engagement count only the channel&#39;s videos about resorts we rank. Engagement = (likes + comments) ÷ views.</p></div>
<div class="panel" id="get-listed"><h2>For creators</h2><p>Filmed a Maldives resort and missing here? Your public YouTube videos qualify automatically when the title names a resort we rank. Resorts use this list to find creators to host — <a href="/for-resorts/">see how resorts use it</a>.</p></div>
<div class="panel"><h2>For resorts</h2><p>Want to host the creators who move the most views for resorts like yours? We match resorts with creators from this list. <a class="btn btn-primary sm" href="/for-resorts/#invite">Get matched</a></p></div>
{_faq(faq)}</div>''' + B.foot()
    B.write("/creators/", html)


def for_resorts():
    E = B.E
    nv = sum(len(vids(s)) for s in YT)
    opts = "".join(f'<option value="{r["slug"]}">{E(r["name"])}</option>' for r in sorted(B.RESORTS, key=lambda r: r["name"]))
    faq = [("Does hosting MaldivesScore change a resort's score?", "No. Scores follow the same published method for every resort. A Verified video adds footage, never points."),
           ("What does a resort get?", "Its MaldivesScore Verified video at the top of its video page, a public dashboard with its ranking positions and page activity, and introductions to creators from our ranking."),
           ("Is this paid?", "No fee to be ranked or listed, ever. Hosting our filming team is an invitation, not a payment for coverage.")]
    ld = [B.crumbs_ld([("Home", "/"), ("For resorts", "/for-resorts/")]), _faqld(faq)]
    html = B.head("For Resorts: MaldivesScore Verified Videos, Dashboard & Creators", "Resorts: get a MaldivesScore Verified video on your page, a dashboard with your ranking and page activity, and introductions to the top Maldives creators.", "/for-resorts/", "".join(B.ldtag(x) for x in ld)) + _hero(
        "For resorts", "🏝️ For resorts", f"{len(B.RESORTS)} resorts ranked, {nv} creator videos tracked, {len(CR)} YouTube channels. Here is what we offer resorts — none of it changes a score.") + f'''
<div class="wrap" style="margin:22px auto 40px">
<div class="fr3">
<div class="panel"><h2>✓ Verified video</h2><p>We film an unsponsored walk-through during a real stay — arrival, villa, reef, restaurants, gym, spa, kids&#39; club — and place it at the top of your <a href="/resorts/{B.RESORTS[0]["slug"]}/videos/">resort video page</a>, above every third-party video. You may reuse it with credit.</p></div>
<div class="panel"><h2>📊 Resort dashboard</h2><p>Every resort has a dashboard: overall rank, sub-scores, positions in our <a href="/best/">best-for</a> and <a href="/top10/">top 10</a> lists, video coverage and live page views and Booking.com clicks from our site. Find yours below.</p></div>
<div class="panel"><h2>📹 Creator matching</h2><p>We introduce you to creators from our <a href="/creators/">Maldives creator ranking</a>, chosen by views and engagement on resorts like yours.</p></div></div>
<div class="panel"><h2>Find your dashboard</h2><form class="pfind" action="/partners/" data-pfind><label for="pfs">Resort</label> <select id="pfs" name="s">{opts}</select> <button class="btn btn-primary sm" type="submit">Open dashboard</button></form></div>
<div class="panel" id="invite"><h2>Invite our team / get matched with creators</h2>
<form class="pform" data-partner novalidate><div class="pf2"><label>Resort<select name="resort" required>{opts}</select></label>
<label>Your name<input name="name" autocomplete="name" required maxlength="80"></label><label>Role<input name="role" maxlength="80" placeholder="e.g. Marketing manager"></label>
<label>Work email<input name="email" type="email" autocomplete="email" required maxlength="120"></label></div>
<fieldset><legend>Interested in</legend><label><input type="checkbox" name="want" value="verified" checked> Verified video</label> <label><input type="checkbox" name="want" value="creators"> Creator introductions</label> <label><input type="checkbox" name="want" value="dashboard"> Dashboard walkthrough</label></fieldset>
<label>Message<textarea name="msg" rows="4" maxlength="1500"></textarea></label><input name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<p class="muted" style="font-size:13px">We use these details only to reply to you. They are not published or shared.</p>
<button class="btn btn-primary" type="submit">Send</button> <span class="pmsg" role="status"></span></form></div>
{_faq(faq)}</div>''' + B.foot()
    B.write("/for-resorts/", html)


def dashboard(r):
    E = B.E; s = r["slug"]; vs = vids(s)
    best = B.ranked_in(r)
    t10 = getattr(B, "T10POS", {}).get(s, [])
    t10h = "".join(f'<a class="rin" href="/top10/{L["slug"]}/"><b>#{p}</b> {L["emoji"]} Top 10 {E(L["short"].lower())}</a>' for L, p in t10)
    subs = "".join(f'<tr><th scope="row">{k.title()}</th><td>{v}/10</td></tr>' for k, v in r["s"].items())
    path = f"/partners/{s}/"
    html = B.head(f"{r['name']} — MaldivesScore resort dashboard", f"Ranking, sub-scores, list positions, video coverage and page activity for {r['name']} on MaldivesScore.", path, robots="noindex,follow") + _hero(
        f'<a href="/for-resorts/">For resorts</a> / Dashboard', f"📊 {E(r['name'])}", f"Public dashboard · updated live from our site. Rank #{r['rank']} of {len(B.RESORTS)} · {r['score']}/100.") + f'''
<div class="wrap" style="margin:22px auto 40px">
<div class="dkpis"><div class="panel"><span>Rank</span><b>#{r["rank"]}</b><small>of {len(B.RESORTS)}</small></div><div class="panel"><span>Score</span><b>{r["score"]}</b><small>/100</small></div>
<div class="panel"><span>Page views (30 days)</span><b data-pst="v">…</b><small>all {E(r["name"])} pages</small></div><div class="panel"><span>Booking.com clicks (30 days)</span><b data-pst="c">…</b><small>from MaldivesScore</small></div></div>
<div class="panel"><h2>Last 30 days</h2><div class="pchart" data-pstats="{s}" aria-label="Daily page views and Booking.com clicks"><p class="muted">Loading…</p></div><p class="muted" style="font-size:13px">Counted since 2 Dec 2026. Page views of the resort review and its sub-pages; clicks on “Check prices” buttons for this resort.</p></div>
<div class="panel"><h2>Ranking positions</h2><div class="rins">{"".join(best) + t10h or "<p>Not in a top-10 list yet.</p>"}</div></div>
<div class="panel"><h2>Sub-scores</h2><table class="cmptable"><tbody>{subs}</tbody></table><p><a href="/methodology/">How we score</a> · <a href="/resorts/{s}/">Public review</a></p></div>
<div class="panel"><h2>Video coverage</h2><p>{"Official film ✓ · " if s in OFF else "No official film found · "}{len(vs)} creator videos · {n(sum(v["v"] for v in vs))} views · MaldivesScore Verified: <b>not filmed yet</b>. <a href="/resorts/{s}/videos/">Video page</a></p>
<p><a class="btn btn-primary sm" href="/for-resorts/#invite">Invite our team</a></p></div></div>''' + B.foot()
    B.write(path, html)


def build(build_module):
    global B
    B = build_module
    videos_hub(); creators_page(); for_resorts()
    for r in B.RESORTS: dashboard(r)
    return ["/videos/", "/creators/", "/for-resorts/"]


CSS = r"""
/* Videos, creators, partners (2-dec) */
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin-top:12px}
.vcard{margin:0;display:flex;flex-direction:column;gap:8px}.vcard figcaption{display:flex;flex-direction:column;gap:3px;font-size:14px}
.vcard figcaption b{font-size:15px;line-height:1.3}.vmeta{font-size:12.5px;color:var(--muted,#5b6b73)}
.vcard .ytlite{aspect-ratio:16/9}.vcard .yttitle{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.vslot{border:2px dashed #17c3b2;background:#f1fbfa}.vbadge{display:inline-block;background:#062a3d;color:#fff;font-weight:700;font-size:13px;border-radius:999px;padding:4px 12px}
.tblwrap{overflow-x:auto}.crtable td,.crtable th{white-space:nowrap}.crtable td:last-child{white-space:normal;min-width:220px}
.fr3{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}.fr3 .panel{margin:0}
.pform label{display:flex;flex-direction:column;gap:4px;font-weight:600;font-size:14px;margin:8px 0}.pform fieldset label{display:inline-flex;flex-direction:row;font-weight:400;margin-right:12px}
.pform input:not([type=checkbox]),.pform select,.pform textarea,.pfind select{font:inherit;padding:10px;border:1px solid #c9d8de;border-radius:10px}
.pf2{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0 14px}.pform fieldset{border:1px solid #dbe8ec;border-radius:10px;margin:10px 0}.hp{position:absolute;left:-9999px}
.dkpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}.dkpis .panel{margin:0;display:flex;flex-direction:column}.dkpis b{font:700 34px Fraunces,serif;color:#0a7d72}.dkpis span,.dkpis small{color:#5b6b73;font-size:13px}
.pchart{display:flex;align-items:flex-end;gap:3px;height:160px;padding-top:10px}.pchart i{flex:1;background:#17c3b2;border-radius:3px 3px 0 0;min-height:2px;position:relative}.pchart i em{position:absolute;bottom:0;left:0;right:0;background:#062a3d;border-radius:3px 3px 0 0}
.rins{display:flex;flex-wrap:wrap;gap:8px}
"""
