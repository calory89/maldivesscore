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
]
