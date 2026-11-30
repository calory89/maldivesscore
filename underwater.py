# Batch 15 guide: underwater Maldives — built only from verified facts in details.json / data.py.
import json, re
_DT = json.load(open("details.json"))
UW = re.compile(r"undersea|underwater|under sea", re.I)
GL = re.compile(r"glass[- ](floor|bottom|panel)", re.I)

def _a(r): return f'<a href="/resorts/{r["slug"]}/">{r["name"]}</a>'
def _e(s): return s.replace("&", "&amp;").replace("<", "&lt;")

def undersea_restaurants(R):
    out = []
    for r in R:
        for x in _DT.get(r["slug"], {}).get("restaurants") or []:
            if UW.search(x["name"] + " " + x["style"]) and "(at " not in x["name"]:
                out.append((r, x))
    return sorted(out, key=lambda t: -t[0]["score"])

def glass_spas(R):
    out = []
    for r in R:
        t = (_DT.get(r["slug"], {}).get("spa_gym") or "") + " " + r["gym"]
        if GL.search(t) or ("glass" in t.lower() and "spa" in t.lower()): out.append(r)
    return sorted(out, key=lambda r: -r["score"])

def body(R):
    by = {r["slug"]: r for r in R}
    ur = undersea_restaurants(R)
    gs = glass_spas(R)
    rows = "".join(f'<tr><th scope="row">{_a(r)}</th><td>{_e(x["name"])}</td><td>{_e(x["style"])}</td><td>{r["atoll"]}</td><td>{r["transfer"]} · ~{r["mins"]} min</td><td>{"Yes" if r["adults"] else "No"}</td><td>{r["score"]}</td></tr>' for r, x in ur)
    table = f'<div class="tscroll" tabindex="0" role="region" aria-label="Undersea restaurants table"><table class="cmptable gtable"><caption class="sr">Every undersea restaurant at a resort we score</caption><thead><tr><th scope="col">Resort</th><th scope="col">Restaurant</th><th scope="col">Style</th><th scope="col">Atoll</th><th scope="col">Transfer</th><th scope="col">Adults-only island</th><th scope="col">Our score</th></tr></thead><tbody>{rows}</tbody></table></div>'
    hf = by.get("huvafen-fushi"); sf = by.get("sirru-fen-fushi"); cr = by.get("conrad-maldives-rangali"); kd = by.get("kudadoo-private-island"); hu = by.get("hurawalhi"); ob = by.get("oblu-select-lobigili"); ha = by.get("heritance-aarah")
    gl = ", ".join(_a(r) for r in gs)
    quick = [r for r, _ in ur if r["transfer"] in ("Speedboat", "Yacht")]
    sea = [r for r, _ in ur if "Seaplane" in r["transfer"]]
    return f"""<p>The Maldives is about 99% water, so it is no surprise that some resorts have gone below the surface. Of the {len(R)} resorts we score, {len(ur)} have a restaurant set under the sea, one has a spa treatment room underwater, several have spa rooms with glass floors over the lagoon — and one has an underwater art installation you can snorkel to. This guide lists every one we have verified, explains what each experience is really like and how to fit it into your trip, and links to the full review of each resort.</p>
<p><b>Quick answer:</b> for the classic undersea dinner, {_a(ur[0][0]) if ur else "see below"} has the highest overall score of the resorts with an undersea restaurant. If you are flying in late and want to avoid a seaplane, {", ".join(_a(r) for r in quick) if quick else "check the transfer column below"} {"are" if len(quick) > 1 else "is"} reached by boat. For a spa treatment with fish swimming past, {_a(hf) if hf else "see the spa section"} has the only underwater treatment room among the resorts we score.</p>
<h2>1. Every undersea restaurant at a resort we score</h2><p>These are the restaurants whose dining room sits below the waterline, taken from each resort's own restaurant list. The table shows the transfer and whether the whole island is adults-only, because both change who can go and how easily.</p>{table}
<p>A few things the table can't show:</p><ul><li><b>They are small.</b> An undersea dining room usually seats only a handful of tables, so places go quickly in peak season (roughly December to April). Ask the resort to reserve a table when you book your villa, not when you arrive.</li><li><b>They usually cost extra.</b> Even on an all-inclusive or full-board plan, expect an undersea dinner to be charged separately or to need a supplement — check your meal plan's small print. Our <a href="/blog/maldives-meal-plans-explained/">meal plans guide</a> explains how supplements work.</li><li><b>Lunch can beat dinner.</b> Fish are easier to see in daylight, when sunlight reaches the reef. Dinner is more romantic, but the water outside is darker.</li><li><b>Age rules vary.</b> Some undersea restaurants set a minimum age or keep certain sittings for adults. {(_a(hu) + " and " + _a(ob) + " are adults-only islands, so families should look elsewhere.") if hu and ob else ""}</li></ul>
<h2>2. The resorts, one by one</h2>""" + "".join(f'<h3>{_a(r)} — {_e(x["name"])}</h3><p>{_e(r["why"])} {_e(r["dining"])} It sits in {r["atoll"]} Atoll, {r["transfer"].lower()} ~{r["mins"]} minutes from Malé, and scores <b>{r["score"]}/100</b> overall (dining {r["s"]["dining"]}/10).</p>' for r, x in ur) + f"""
{('<p><b>Staying nearby?</b> ' + _a(kd) + ' lists 5.8 Undersea at neighbouring Hurawalhi among its dining options (at an extra charge), so you can book the experience without staying on Hurawalhi itself.</p>') if kd else ''}
<h2>3. An underwater spa room — and glass floors over the lagoon</h2><p>{(_a(hf) + "'s Huvafen Spa has an underwater couple's treatment room — the only fully underwater spa room among the resorts we score. " + _e(_DT.get("huvafen-fushi", {}).get("spa_gym", ""))) if hf else ""}</p>
<p>If you would rather stay above the surface, several spas have overwater treatment rooms with glass floors or glass panels, so you can watch fish below the massage table: {gl}. These are a good compromise for anyone who finds the idea of an enclosed undersea room claustrophobic.</p>
<h2>4. Glass-floor villas and underwater art</h2><ul>{('<li>' + _a(ha) + ': the Ocean Villas have glass-floor panels — see the full villa list on the review.</li>') if ha else ''}{('<li>' + _a(cr) + ': home to Ithaa and also to The Muraka, a residence with a bedroom below the waterline.</li>') if cr else ''}{('<li>' + _a(sf) + ': the Coralarium is an underwater art installation in the lagoon that you can visit on a guided snorkel.</li>') if sf else ''}</ul>
<p>Glass floors are fun for the first evening; for the rest of the stay, the villa's deck, ladder and position matter more. Our <a href="/blog/maldives-villa-types-explained/">villa types guide</a> explains what to look for in an overwater villa.</p>
<h2>5. Underwater without the walls: snorkelling and diving</h2><p>An undersea restaurant shows you the reef through glass. A good house reef lets you swim straight into it. If marine life is the main reason for your trip, the reef sub-score matters more than any dining room — see our <a href="/best/snorkelling/">best resorts for snorkelling</a> ranking and the <a href="/blog/best-house-reefs-maldives/">snorkelling and house reefs guide</a>. Divers should read our <a href="/blog/scuba-diving-maldives-guide/">diving guide</a>, and the <a href="/blog/manta-rays-whale-sharks-maldives/">mantas and whale sharks guide</a> covers Hanifaru Bay and South Ari. Timing helps too: manta season in Baa runs roughly May–November, and whale sharks can be seen year-round in South Ari; the <a href="/when-to-go/">month-by-month guide</a> has the details.</p>
<h2>6. Which one should you choose?</h2><ul><li><b>Landing late or short on time:</b> pick a boat-transfer resort — {", ".join(_a(r) for r in quick) if quick else "none of the undersea-restaurant resorts is reached by boat"} — because seaplanes only fly in daylight.</li><li><b>Want the seaplane moment as well:</b> {", ".join(_a(r) for r in sea) if sea else "see the table"}.</li><li><b>Couples who want no children around:</b> the adults-only islands in the table.</li><li><b>Families:</b> choose a resort that is not adults-only, and check the restaurant's age policy for your sitting before you promise the kids.</li><li><b>Spa first:</b> {_a(hf) if hf else "a glass-floor spa"} for the underwater room, or one of the glass-floor spas above.</li></ul>
<h2>7. Tips for the experience</h2><ol><li><b>Book with the villa.</b> Tables and treatment slots are limited.</li><li><b>Pick a calm day.</b> Visibility through the glass is best when the sea is calm and the sun is high, so keep your date flexible and move it if the weather turns.</li><li><b>Turn off the flash.</b> Photos through thick acrylic come out better with the flash off and the lens close to the glass.</li><li><b>Check the dress code and the price before you go</b> — and remember service charge and taxes are usually added on top of menu prices in the Maldives.</li><li><b>Compare the whole stay, not one dinner.</b> One special meal should not decide a week-long holiday: compare your shortlist in the <a href="/compare/">compare tool</a>.</li></ol>"""

FAQ = [
    ("Which Maldives resorts have an underwater restaurant?", "Of the resorts we score: Conrad Maldives Rangali Island (Ithaa), Hurawalhi (5.8 Undersea Restaurant), OBLU SELECT Lobigili (Only BLU) and Anantara Kihavah (SEA). Kudadoo guests can also book 5.8 at neighbouring Hurawalhi."),
    ("Is there an underwater spa in the Maldives?", "Huvafen Fushi in North Malé Atoll has an underwater couple's treatment room in Huvafen Spa. Several other resorts have overwater treatment rooms with glass floors instead."),
    ("Which underwater restaurant is closest to Malé airport?", "Among the resorts we score, OBLU SELECT Lobigili is the closest — about 15 minutes by speedboat — but it is adults-only."),
    ("Can children eat at an undersea restaurant?", "It depends on the resort and the sitting: some set a minimum age or keep certain sittings for adults, and Hurawalhi and OBLU SELECT Lobigili are adults-only islands. Ask the resort before you book."),
    ("Is an undersea dinner included in all-inclusive?", "Usually not in full: expect a separate charge or a supplement even on all-inclusive or full-board plans. Check your package's terms."),
]
TAKEAWAYS = ["Four resorts we score have a true undersea restaurant; book a table when you book the villa.", "Huvafen Fushi has the only underwater spa room among the resorts we score; several others have glass-floor spa rooms.", "Undersea dining usually costs extra, even on all-inclusive.", "Lunch shows more fish; dinner is more romantic.", "For a late landing, choose a boat-transfer resort — seaplanes fly only in daylight."]
POST = dict(slug="underwater-maldives-undersea-restaurants-spas", cat="Food", date="2026-11-30", title="Underwater Maldives: every undersea restaurant, spa and glass floor we've verified",
            desc="Every undersea restaurant, the underwater spa room and the glass-floor spas at the resorts we score — with transfers, age rules, costs and how to choose.",
            body=body, faq=FAQ, takeaways=TAKEAWAYS)
