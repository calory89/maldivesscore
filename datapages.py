"""Batch 20 (ROADMAP 8): linkable data assets — open tables journalists and forums can cite.
/data/ index, /data/transfer-times/ (all resorts, CSV), /data/house-reef-ranking/ (CSV).
Only our own data: transfer type and minutes (data.py, checked against official resort pages), straight-line km from
Booking.com coordinates, reef sub-scores (editorial), house-reef text from details.json / facts.json (official sources).
"""
import csv, io, os
import hotelpages as HP
import factpages as FP

LIC = "CC BY 4.0 — free to reuse with a link to MaldivesScore"


def build(B):
    E = B.E; R = B.RESORTS; out = []

    def page(path, title, desc, h1, lead, body, csvname=None, cols=None, rows=None):
        ld = [B.crumbs_ld([("Home", "/"), ("Open data", "/data/")] + ([(h1, path)] if path != "/data/" else []))]
        if csvname:
            ld.append({"@context": "https://schema.org", "@type": "Dataset", "name": title, "description": desc, "url": B.SITE + path,
                       "license": "https://creativecommons.org/licenses/by/4.0/", "creator": {"@type": "Organization", "name": "MaldivesScore", "url": B.SITE},
                       "dateModified": B.TODAY, "spatialCoverage": "Maldives", "variableMeasured": cols,
                       "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{B.SITE}/data/{csvname}"}]})
            buf = io.StringIO(); w = csv.writer(buf); w.writerow(cols); w.writerows(rows)
            os.makedirs(f"{B.OUT}/data", exist_ok=True); open(f"{B.OUT}/data/{csvname}", "w").write(buf.getvalue())
        cite = (f'<div class="panel"><h2>Use this data</h2><p style="overflow-wrap:anywhere">Licence: <b>{LIC}</b>. Download: <a href="/data/{csvname}" download>{csvname}</a> ({len(rows)} rows). '
                f'Suggested citation: <i>MaldivesScore, “{E(title)}”, updated {B.TODAY}, {B.SITE}{path}</i>. Found an error? <a href="/corrections/">Tell us</a> — every fix is logged in public.</p></div>') if csvname else ""
        html = B.head(title, desc, path, "".join(B.ldtag(x) for x in ld)) + f'''
<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / {'<a href="/data/">Open data</a> / ' if path != "/data/" else ""}{E(h1)}</div><span class="pill">Open data · updated {B.TODAY}</span><h1 style="font-size:clamp(30px,4.6vw,52px);margin:12px 0 10px">{E(h1)}</h1><p style="opacity:.88;max-width:720px">{lead}</p></div></section>
<div class="wrap"><div class="sbody">{body}{cite}<p class="muted" style="font-size:13px">Data from official resort sources and Booking.com listing data; scores are MaldivesScore editorial ratings. <a href="/editorial-standards/">Editorial standards</a> · <a href="/methodology/">How we score</a>.</p></div></div>''' + B.foot()
        B.write(path, html); out.append(path)

    # ---- transfer times ----
    def dist(r):
        c = HP.coords(r); return round(HP.km(c, HP.MLE)) if c else None
    rs = sorted(R, key=lambda r: (r["mins"], r["name"]))
    by = {}
    for r in R: by.setdefault(r["transfer"], []).append(r)
    summ = "".join(f'<tr><th scope="row">{E(t)}</th><td>{len(v)}</td><td>{min(x["mins"] for x in v)}–{max(x["mins"] for x in v)} min</td><td>{round(sum(x["mins"] for x in v)/len(v))} min</td></tr>' for t, v in sorted(by.items(), key=lambda kv: -len(kv[1])))
    rows = []; trs = ""
    for i, r in enumerate(rs):
        d = dist(r); ok = B.late_ok(r)[0]
        of = (FP.get(r["slug"]).get("transfer") or {}).get("notes")
        rows.append([r["name"], r["atoll"], r["transfer"], r["mins"], d if d is not None else "", "yes" if ok else "plan ahead", r["score"], f"{B.SITE}/resorts/{r['slug']}/getting-there/"])
        trs += f'<tr><td>{i+1}</td><th scope="row"><a href="/resorts/{r["slug"]}/getting-there/">{E(r["name"])}</a></th><td>{E(r["atoll"])}</td><td>{E(r["transfer"])}</td><td><b>{r["mins"]}</b></td><td>{d if d is not None else "—"}</td><td>{"✓ usually" if ok else "Plan ahead"}{" ⓘ" if of else ""}</td><td>{r["score"]}</td></tr>'
    under30 = [r for r in R if r["mins"] <= 30]; sea = by.get("Seaplane", [])
    body = (f'<div class="panel"><h2>Key numbers</h2><ul class="ticks"><li><b>{len(R)}</b> resorts we score, ranked from shortest to longest transfer from Velana International Airport (MLE).</li>'
            f'<li><b>{len(under30)}</b> resorts are 30 minutes or less from the airport; the shortest is <a href="/resorts/{rs[0]["slug"]}/">{E(rs[0]["name"])}</a> (~{rs[0]["mins"]} min).</li>'
            f'<li><b>{len(sea)}</b> resorts are reached by seaplane — seaplanes fly in daylight only, so a late landing usually means a night near the airport.</li>'
            f'<li>The longest transfer in our list is <a href="/resorts/{rs[-1]["slug"]}/">{E(rs[-1]["name"])}</a> (~{rs[-1]["mins"]} min by {E(rs[-1]["transfer"].lower())}).</li></ul></div>'
            f'<div class="panel"><h2>By transfer type</h2><div class="tscroll"><table class="cmptable" style="min-width:0"><thead><tr><th scope="col">Transfer</th><th scope="col">Resorts</th><th scope="col">Range</th><th scope="col">Average</th></tr></thead><tbody>{summ}</tbody></table></div></div>'
            f'<div class="panel"><h2>Every resort, shortest transfer first</h2><div class="tscroll"><table class="cmptable"><thead><tr><th scope="col">#</th><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">Transfer</th><th scope="col">Minutes</th><th scope="col">km (straight line)</th><th scope="col">Late arrival</th><th scope="col">Score</th></tr></thead><tbody>{trs}</tbody></table></div>'
            '<p class="muted">Minutes are the typical one-way time the resort states; seaplane times depend on the route and stops. km is the straight-line distance from the airport to the resort&#39;s Booking.com map pin, not the route. ⓘ = the resort publishes extra transfer rules (see its Getting there page). Domestic-flight transfers add check-in time at the airport.</p></div>'
            '<div class="panel"><h2>How to read it</h2><p>Under ~45 minutes by speedboat means you can usually land on an evening flight and sleep on the island the same night. Seaplane resorts are often the most remote and beautiful, but plan your international flight to land before mid-afternoon. Read <a href="/blog/seaplane-vs-speedboat/">seaplane vs speedboat</a>, the <a href="/best/no-seaplane/">best resorts without a seaplane</a> and the <a href="/data/house-reef-ranking/">house reef ranking</a>.</p></div>')
    page("/data/transfer-times/", "Maldives Resort Transfer Times: All Resorts Ranked (Open Data)", f"Transfer type, minutes and distance from Malé airport for all {len(R)} resorts we score, shortest first. Free CSV download (CC BY 4.0).",
         "Maldives resort transfer-time table", f"How long it takes to get from Malé airport to each of the {len(R)} resorts we score — by seaplane, speedboat, yacht or domestic flight — in one table you can sort, download and cite.",
         body, "maldives-resort-transfer-times.csv", ["resort", "atoll", "transfer", "minutes", "km_straight_line_from_MLE", "late_arrival", "maldivesscore", "url"], rows)

    # ---- house reef ranking ----
    rr = sorted(R, key=lambda r: (-r["s"]["reef"], -r["score"]))
    rows = []; trs = ""
    for i, r in enumerate(rr):
        hr = (r["d"].get("house_reef") or "")
        dc = FP.get(r["slug"]).get("dive_centre") or {}
        op = dc.get("operator") or ""
        rows.append([i + 1, r["name"], r["atoll"], r["s"]["reef"], r["score"], hr, op, f"{B.SITE}/resorts/{r['slug']}/snorkelling-diving/"])
        trs += f'<tr><td>{i+1}</td><th scope="row"><a href="/resorts/{r["slug"]}/snorkelling-diving/">{E(r["name"])}</a></th><td>{E(r["atoll"])}</td><td><b>{r["s"]["reef"]}</b>/10</td><td>{E(hr[:150]) + ("…" if len(hr) > 150 else "") if hr else "<span class=muted>Not confirmed</span>"}</td></tr>'
    top = [r for r in rr if r["s"]["reef"] >= 9]
    body = (f'<div class="panel"><h2>Key numbers</h2><ul class="ticks"><li><b>{len(top)}</b> resorts score 9 or 10 out of 10 for their reef and snorkelling.</li>'
            f'<li><b>{sum(1 for r in R if r["d"].get("house_reef"))}</b> of {len(R)} resorts have a house reef we could describe from official sources.</li>'
            f'<li>Top three: ' + ", ".join(f'<a href="/resorts/{r["slug"]}/snorkelling-diving/">{E(r["name"])}</a> ({r["s"]["reef"]}/10)' for r in rr[:3]) + '.</li></ul>'
            '<p>The reef score is our editorial rating of how good snorkelling is straight from the beach: distance to the drop-off, coral and fish life, and whether you need a boat. It is not a scientific reef survey. Reefs change with bleaching events, so we review the scores in every update.</p></div>'
            f'<div class="panel"><h2>Every resort ranked by house reef</h2><div class="tscroll"><table class="cmptable"><thead><tr><th scope="col">#</th><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">Reef score</th><th scope="col">House reef (official sources)</th></tr></thead><tbody>{trs}</tbody></table></div></div>'
            '<div class="panel"><h2>Snorkel safely</h2><p>Ask the dive centre about currents and the best tide before you swim out, use the marked reef entry points, and never stand on coral. Read our <a href="/blog/best-house-reefs-maldives/">best house reefs guide</a>, the <a href="/best/snorkelling/">best resorts for snorkelling</a> and the <a href="/data/transfer-times/">transfer-time table</a>.</p></div>')
    page("/data/house-reef-ranking/", "Maldives House Reef Ranking: Best Resort Reefs for Snorkelling (Open Data)", f"All {len(R)} resorts ranked by house reef and snorkelling score, with what each resort says about its reef. Free CSV (CC BY 4.0).",
         "Maldives house reef ranking", f"Every resort we score ranked by its house reef — the reef you can snorkel straight from the beach — with the facts each resort publishes.",
         body, "maldives-house-reef-ranking.csv", ["rank", "resort", "atoll", "reef_score_10", "maldivesscore", "house_reef", "dive_centre", "url"], rows)

    # ---- index ----
    body = ('<div class="panel"><h2>Datasets</h2><ul class="ticks">'
            f'<li><a href="/data/transfer-times/"><b>Resort transfer-time table</b></a> — {len(R)} resorts, transfer type, minutes, km from Malé airport, late-arrival rule. <a href="/data/maldives-resort-transfer-times.csv" download>CSV</a></li>'
            f'<li><a href="/data/house-reef-ranking/"><b>House reef ranking</b></a> — {len(R)} resorts ranked by reef score with official house-reef facts. <a href="/data/maldives-house-reef-ranking.csv" download>CSV</a></li>'
            '</ul><p>All datasets are free to reuse under <b>CC BY 4.0</b>: credit “MaldivesScore” with a link. We never publish invented numbers; prices are not included because they change daily.</p></div>'
            '<div class="panel"><h2>Ask the data</h2><p>The <a href="/expert/">Maldives Expert</a> answers questions from the same data, for free.</p></div>')
    page("/data/", "Maldives Open Data: Resort Transfer Times & House Reef Ranking", "Free, citable Maldives resort datasets from MaldivesScore: transfer times and house reef ranking, with CSV downloads (CC BY 4.0).",
         "Maldives open data", "Free tables built from our resort data — for travellers, journalists and anyone writing about the Maldives.", body)
    return out
