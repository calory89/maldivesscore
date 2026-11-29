def _list(resorts, key, n=5, note=lambda r: r["why"]):
    top = sorted(resorts, key=key)[:n]
    return "<ol>" + "".join(f'<li><a href="/resorts/{r["slug"]}/"><b>{r["name"]}</b></a> — score {r["score"]}/100. {note(r)}</li>' for r in top) + "</ol>"

POSTS = [
 dict(slug="best-time-to-visit-maldives", cat="Planning", title="Best time to visit the Maldives (month by month)",
  desc="Dry season, wet season, manta season and when prices drop — the honest version.",
  body=lambda R: """<p>The short answer: <b>December to April</b> is the dry season, with the most sunshine and the highest prices. <b>May to November</b> is the wetter southwest monsoon — more showers, but also lower rates and some of the best marine-life encounters of the year.</p>
<h2>December – April: peak season</h2><p>Calm seas, blue skies and excellent visibility for snorkelling. Christmas, New Year and Easter are the most expensive weeks of the year — book far ahead.</p>
<h2>May – November: green season</h2><p>Expect short, heavy showers rather than days of rain. Prices can drop significantly, and this is when manta rays gather in Baa Atoll around Hanifaru Bay.</p>
<h2>Our pick</h2><p>For the best balance of weather and price, look at <b>late April</b> or <b>November</b>. If marine life is your priority, plan around manta season and choose a resort in Baa.</p>""" + "<h2>Resorts near Hanifaru Bay</h2>" + _list(R, lambda r: (r["atoll"] != "Baa", -r["score"]), 4)),
 dict(slug="seaplane-vs-speedboat", cat="Planning", title="Seaplane vs speedboat: which Maldives transfer is right for you?",
  desc="Cost, time, night arrivals and the wow factor — how to choose.",
  body=lambda R: """<p>How you get from Malé to your island matters more than most people think. It affects cost, how much of your first day you lose, and whether a late flight leaves you stuck for the night.</p>
<h2>Seaplane</h2><ul><li>Unforgettable views over the atolls.</li><li>Reaches resorts that are too far for a boat.</li><li><b>Daylight only</b> — land after dark and you will usually need a night near the airport.</li><li>Usually the most expensive option.</li></ul>
<h2>Speedboat</h2><ul><li>Fast for resorts in North and South Malé atolls.</li><li>Runs at night, so late arrivals are usually fine.</li><li>Often cheaper — sometimes included.</li></ul>
<h2>Domestic flight + boat</h2><p>For the far atolls (Laamu, Thaa and others). Longer, but these islands are quieter and often have great surf and reefs.</p>
<h2>Best resorts with no seaplane needed</h2>""" + _list(R, lambda r: (any(x in r["transfer"] for x in ["Seaplane", "flight"]), r["mins"], -r["score"]), 6, lambda r: f'{r["transfer"]}, ~{r["mins"]} min. {r["highlight"]}.')),
 dict(slug="best-house-reefs-maldives", cat="Snorkelling", title="The best house reefs in the Maldives",
  desc="Where you can step off the beach and snorkel with turtles and reef sharks.",
  body=lambda R: """<p>A great house reef turns every day into an adventure — no boat trips, no schedules. Not every resort has one, and a few have reefs that rival famous dive sites.</p><h2>Our top house reefs</h2>""" + _list(R, lambda r: (-r["s"]["reef"], -r["score"]), 7) + """<h2>Tips</h2><ul><li>Ask how far the drop-off is from the beach.</li><li>Use reef-safe sunscreen.</li><li>Never stand on coral.</li></ul>"""),
 dict(slug="best-maldives-resorts-gym-wellness", cat="Wellness", title="Best Maldives resorts for gym, fitness & wellness",
  desc="Train on holiday: the resorts with the best gyms, yoga and wellness programmes.",
  body=lambda R: """<p>Most Maldives resorts have a gym. Very few have one you would choose to train in. These are the islands where fitness and wellness are taken seriously.</p>""" + _list(R, lambda r: (-r["s"]["fitness"], -r["score"]), 6, lambda r: r["gym"])),
 dict(slug="maldives-on-a-budget", cat="Value", title="The Maldives on a (sensible) budget",
  desc="How to get the overwater dream without the ultra-luxury bill.",
  body=lambda R: """<p>The Maldives is never cheap, but it doesn't have to be outrageous. The biggest levers are: when you go, the transfer type, and the meal plan.</p><h2>Five rules</h2><ol><li>Travel in May, June, September or November.</li><li>Choose speedboat resorts near Malé to save on seaplane fees.</li><li>Do the maths on all-inclusive — drinks in the Maldives are expensive.</li><li>Mix villa types: a few nights in a beach villa, the last nights overwater.</li><li>Watch for 'stay 7 pay 5' and free-upgrade offers.</li></ol><h2>Best-value resorts we rate</h2>""" + _list(R, lambda r: (-r["s"]["value"], -r["score"]), 6)),
 dict(slug="best-restaurants-maldives-resorts", cat="Food", title="Best food in the Maldives: undersea restaurants & resort dining",
  desc="From undersea dining rooms to world-class chefs — where to eat.",
  body=lambda R: """<p>Dining is one of the biggest differences between Maldives resorts. You will eat every meal on one island, so variety and quality matter.</p>""" + _list(R, lambda r: (-r["s"]["dining"], -r["score"]), 7, lambda r: r["dining"])),
 dict(slug="maldives-atolls-explained", cat="Planning", date="2026-11-29", title="The Maldives atolls explained: which area should you stay in?",
  desc="North Malé, Baa, Ari, Noonu, Laamu… what each atoll is known for, how you get there and which resorts to pick.",
  body=lambda R: """<p>The Maldives is a chain of 26 natural atolls stretched across the Indian Ocean, grouped into administrative atolls with names like Baa, Noonu and Ari. For a holiday, the atoll you choose decides three things: <b>how you get there</b>, <b>what you'll see underwater</b> and, often, <b>how much you'll pay</b>. Use our <a href="/atolls/">interactive atoll map</a> alongside this guide.</p>
<h2>North & South Malé: closest to the airport</h2><p>These atolls surround Velana International Airport, so transfers are by speedboat and usually under an hour. That means no seaplane fees and no stress if your flight lands after dark. The trade-off: you may see other islands — and the occasional boat — from your beach.</p>""" + _list(R, lambda r: (r["atoll"] not in ("North Malé","South Malé"), -r["score"]), 5, lambda r: f'{r["transfer"]}, ~{r["mins"]} min.') + """
<h2>Baa: mantas and a UNESCO Biosphere Reserve</h2><p>Baa Atoll is a UNESCO Biosphere Reserve and home to Hanifaru Bay, where manta rays gather in the southwest monsoon. It's seaplane country, with some of the most celebrated resorts in the country.</p>""" + _list(R, lambda r: (r["atoll"] != "Baa", -r["score"]), 5) + """
<h2>Ari (North, South) and Rasdhoo: reefs and whale sharks</h2><p>West of Malé, Ari is a diver's favourite. South Ari is known for year-round whale-shark encounters, and short seaplane hops make it easy to reach.</p>""" + _list(R, lambda r: (r["atoll"] not in ("North Ari","South Ari","Rasdhoo"), -r["score"]), 5) + """
<h2>Noonu, Raa and Lhaviyani: the northern showpieces</h2><p>Further north you'll find big, design-led resorts with huge villas — expect a 40–50 minute seaplane or a domestic flight plus boat.</p>
<h2>Laamu, Thaa and Dhaalu: the deep south</h2><p>Fewer resorts, emptier reefs and serious surf. You'll usually fly domestically and finish by boat, so plan for a longer arrival day.</p>
<h2>How to choose in one minute</h2><ul><li>Landing late or travelling with small kids? <b>North or South Malé.</b></li><li>Marine-life bucket list? <b>Baa</b> for mantas, <b>South Ari</b> for whale sharks.</li><li>Surf or total seclusion? <b>Laamu or Thaa.</b></li><li>Iconic overwater villas and a seaplane moment? <b>Noonu, Raa or Lhaviyani.</b></li></ul>"""),
 dict(slug="adults-only-and-couples-resorts-maldives", cat="Romance", date="2026-11-29", title="Adults-only & couples resorts in the Maldives: the honest shortlist",
  desc="Truly adults-only islands vs couples-leaning resorts with age limits — and which to choose for a honeymoon.",
  body=lambda R: """<p>Very few Maldives resorts are strictly adults-only — and policies change, so always check before booking. Many more are <b>couples-leaning</b>: small islands, overwater villas, no big kids' club, and sometimes a minimum age.</p>
<h2>Strictly adults-only</h2><p>These are the resorts in our ranking that currently operate an adults-only policy.</p>""" + _list([r for r in R if r["adults"]], lambda r: -r["score"], 5) + """
<h2>Couples-leaning, with age limits or no kids' club</h2><p>Families can stay, but the island is built around couples. Check each resort's \"Good to know\" box for age policies.</p>""" + _list([r for r in R if not r["adults"] and r["s"]["family"] <= 6 and ("romance" in r["tags"] or "overwater" in r["tags"])], lambda r: -r["score"], 6, lambda r: r["notfor"] + ".") + """
<h2>Best overall for honeymoons</h2><p>Our <a href=\"/best/honeymoon/\">honeymoon ranking</a> weighs villas, service and dining most heavily. If budget matters, a speedboat resort near Malé saves seaplane fees you can spend on a better villa.</p>
<h2>Questions to ask before booking</h2><ul><li>Is there a minimum age, and does it apply to every villa type?</li><li>Are there quiet zones or adults-only pools?</li><li>How far is the nearest villa — and is there a beach villa block near the kids' club?</li></ul>"""),
 dict(slug="maldives-with-kids", cat="Families", date="2026-11-29", title="The Maldives with kids: how to pick the right family resort",
  desc="Kids' clubs, transfer length, villa safety and meal plans — a practical checklist plus our top family resorts.",
  body=lambda R: """<p>The Maldives can be a brilliant family trip — calm lagoons, sandy toes all day, and staff who make kids feel like VIPs. But the wrong island can mean a toddler on a long seaplane, an overwater villa with no railing, and nothing to do by day three.</p>
<h2>1. Shorten the journey</h2><p>A speedboat resort near the airport means no daylight-only seaplane and no overnight stop if you land late.</p>""" + _list([r for r in R if r["transfer"] == "Speedboat"], lambda r: (-r["s"]["family"], -r["score"]), 5, lambda r: f'Speedboat ~{r["mins"]} min. Family score {r["s"]["family"]}/10.') + """
<h2>2. Check the kids' club properly</h2><p>Ask about age ranges, opening hours, whether under-4s need a parent present, and if there's a separate teens' space. A great club changes the whole holiday.</p>
<h2>3. Beach villas beat overwater villas for little ones</h2><p>Overwater villas look amazing, but direct ladders into deep water and open decks are hard work with toddlers. Many families choose a beach villa with a pool — or a multi-bedroom residence.</p>
<h2>4. Do the meal-plan maths</h2><p>Kids eat (and drink) all day. An all-inclusive or full-board plan can be cheaper than paying à la carte on an island where every snack is resort-priced. See our <a href=\"/best/all-inclusive/\">all-inclusive ranking</a>.</p>
<h2>Our top family resorts</h2>""" + _list(R, lambda r: (-r["s"]["family"], -r["score"]), 7, lambda r: r["best"] + ".")),
]
