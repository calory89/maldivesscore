# Batch 11 — pillar guides: budget, all-inclusive, honeymoon, families (+ meal plans, transfers).
# Facts about taxes and named all-inclusive plans are taken from the sources in SRC and must stay verifiable.
def _e(x): return str(x).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def _a(r): return f'<a href="/resorts/{r["slug"]}/">{_e(r["name"])}</a>'
def _j(l): return ", ".join(_a(r) for r in l)
TIERW = {3: "Mid-range ($$$)", 4: "Luxury ($$$$)", 5: "Ultra-luxury ($$$$$)"}
SEA = lambda r: any(x in r["transfer"] for x in ["Seaplane", "flight"])

SRC = {
    "tax": "https://kpmg.com/us/en/taxnewsflash/news/2024/11/tnf-maldives-amendments-gst-tourism-act-airport-fees-ratified.html",
    "lily": "https://www.lilybeachmaldives.com/news/experience-the-maldives-leading-all-inclusive-platinum-plan-at-lily-beach/",
    "siyam": "https://www.sunsiyam.com/media/lc4fomsq/sw-wow-all-inclusive-package.pdf",
    "siyam2": "https://www.wtm.com/portfolio/en-gb/blog/show-news/sun-siyam-resorts-introduces-24-hour-all-inclusive-across-all-five-maldives-properties.html",
    "ozen": "https://theozencollection.com/ozenreserve-bolifushi/?p=2547",
}
# Verified named all-inclusive plans (checked 29 Nov 2026 against the official pages in SRC).
AI_PLANS = {
    "lily-beach": dict(plan="Platinum Plan", src=SRC["lily"], inc=["international buffets at Lily Maa plus à la carte lunches at AQVA and Vibes", "one specialty dinner at Tamarind", "a wine list of around 80 labels and Champagne by the glass", "three excursions, non-motorised watersports and snorkelling gear", "a daily replenished minibar and the Turtle Kids' Club"]),
    "siyam-world": dict(plan="WOW! Premium All-Inclusive (24-hour)", src=SRC["siyam"], inc=["24-hour drinks and snacks at the Kulhivaru sports bar", "a dine-around dinner across a buffet and specialty restaurants", "unlimited access to the Siyam Water World floating water park", "one cruise or excursion (sunset cruise, snorkelling safari or local island)", "a daily minibar refill and a US$50 per adult spa credit per stay"]),
    "ozen-reserve-bolifushi": dict(plan="The RESERVE Plan", src=SRC["ozen"], inc=["return airport transfers by catamaran", "all meals at the Vista Del Mar all-day restaurant", "a premium drinks list including Champagne, wines, spirits and aged whiskies", "snorkelling equipment and non-motorised watersports", "Hiyani (butler) service"]),
}
TAX_FAQ = ("What taxes are added to a Maldives resort bill?", "Resort prices are often quoted before tax. Tourism GST (T-GST) rose from 16% to 17% on 1 July 2025, resorts charge a green tax of US$12 per guest per night (from 1 January 2025; infants under two are exempt), and most resorts add a 10% service charge. The airport departure tax for foreign economy passengers rose to US$50 on 1 December 2024 and is usually included in your airline ticket.")


def _ttable(rows, head):
    return '<div class="tscroll"><table class="cmptable gtable"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join((f'<th scope="row">{c}</th>' if i == 0 else f"<td>{c}</td>") for i, c in enumerate(row)) + "</tr>" for row in rows) + "</tbody></table></div>"


def _vk(r): return r["s"]["value"] * 3 + r["score"] / 10 - (r["tier"] - 3) * 2


# ---------- Budget pillar ----------
def budget(R):
    val = sorted(R, key=lambda r: -_vk(r))
    t3 = [r for r in val if r["tier"] == 3][:4]
    t4 = [r for r in val if r["tier"] == 4][:4]
    boat = sorted([r for r in R if not SEA(r)], key=lambda r: -_vk(r))[:4]
    ai = sorted([r for r in R if "all-inclusive" in r["tags"]], key=lambda r: -_vk(r))[:4]
    rows = [[_a(r), TIERW[r["tier"]], f'{r["s"]["value"]}/10', f'{r["score"]}', f'{_e(r["transfer"])} ~{r["mins"]} min', "Yes" if "all-inclusive" in r["tags"] else "—"] for r in val[:12]]
    return f"""<p>The Maldives has a reputation for being the most expensive beach holiday on earth, and at the top end it is. But the gap between a smart Maldives trip and a careless one is enormous: two couples on the same flight can pay wildly different totals for a week that feels almost identical. The difference is rarely the headline villa rate. It is the month, the transfer, the meal plan, the taxes nobody mentioned and a handful of choices made in the first ten minutes of searching.</p>
<p>This guide is the long version. It explains where the money actually goes, which levers move the total the most, and which resorts in our ranking give you the most island for your money. We never quote live prices — they change daily — so use the <b>Check prices</b> buttons to see real rates for your dates.</p>
<p><b>Quick answer:</b> on our value weighting (value score counts triple, then overall quality, with a penalty for each price band upwards) the best-value resorts right now are {_j(val[:3])}. Travel between May and early November, choose a speedboat resort near Malé, and do the maths on all-inclusive before you book.</p>
<h2>1. Where the money goes on a Maldives trip</h2><p>A resort island is a closed economy: one company runs your bed, every meal, every drink, the boat that brings you and the boat that takes you snorkelling. That is why the total for a week splits into five parts, and why comparing villa rates alone is misleading:</p>
<ul><li><b>The villa</b> — usually the biggest single line, and the one everyone compares.</li><li><b>Transfers</b> — speedboat, seaplane or domestic flight plus boat, charged per person and both ways. On remote atolls this can rival a night's stay.</li><li><b>Food and drink</b> — on bed and breakfast, every lunch, dinner, coffee and bottle of water is at resort prices.</li><li><b>Taxes and service charge</b> — often shown only at the final booking step (see the next section).</li><li><b>Experiences</b> — spa, diving, excursions and private dinners. These are optional, which makes them the easiest line to control.</li></ul>
<p>When you compare two resorts, compare all five lines for your exact dates. A cheaper villa behind a long seaplane ride and an expensive menu is frequently the more expensive holiday.</p>
<h2>2. Taxes and charges you should expect</h2><p>Maldives resort prices are often quoted before tax, and the government raised several tourism charges recently. These are the ones to add when you compare (checked against the <a href="{SRC['tax']}" rel="nofollow noopener" target="_blank">ratified amendments</a>):</p>
<ul><li><b>Tourism GST (T-GST): 17%</b> on resort services since 1 July 2025 (up from 16%).</li><li><b>Green tax: US$12 per guest per night</b> at resorts since 1 January 2025 (up from US$6). Infants under two are exempt. On a seven-night stay for two adults that is US$168 on its own.</li><li><b>Service charge:</b> most resorts add 10% to room, food and drink bills.</li><li><b>Airport departure tax:</b> US$50 for foreign economy passengers since 1 December 2024, with higher amounts in business and first class. It is normally built into your airline ticket rather than paid at the resort.</li></ul>
<p>The practical rule: when a booking site shows a price, check whether it says "includes taxes and fees". If it doesn't, add roughly a third once T-GST, service charge and green tax are stacked, and confirm the exact figure before you pay.</p>
<h2>3. Lever one: the month you travel</h2><p>The dry northeast monsoon, roughly December to April, is the most reliable weather and the most expensive time to go. Christmas, New Year and Easter are the peak of the peak, often with minimum stays. The wetter southwest monsoon, roughly May to November, brings more showers and wind but usually lower rates and more offers — and it is manta season in Baa Atoll, so it is not a compromise for everyone.</p>
<p>The sweet spots for value are the shoulder months: late April and early May, and September to mid-November. You get a good chance of fine weather with prices well below the January peak. Our <a href="/when-to-go/">month-by-month planner</a> shows the weather, marine life and the best resorts for each month.</p>
<h2>4. Lever two: the transfer</h2><p>Transfers are the most underestimated cost. Resorts in North and South Malé atolls are reached by speedboat, often in under an hour, and usually cost far less than a seaplane. Seaplanes fly only in daylight, so a late international arrival can add a night in a Malé or airport hotel on top. Remote atolls reached by domestic flight plus boat are quieter and wonderful, but the transfer is a real line in the budget.</p>
<p>The best-value resorts in our ranking that need no seaplane or domestic flight: {_j(boat)}. Every speedboat resort we score is compared in <a href="/blog/maldives-resorts-near-male-airport/">resorts near Malé airport</a>, and the <a href="/best/no-seaplane/">no-seaplane ranking</a> sorts them by score.</p>
<h2>5. Lever three: the meal plan</h2><p>On a private island there is no supermarket and no cheap café around the corner. Bed and breakfast looks cheapest on the booking screen, but every meal and drink after that is charged at resort prices plus service charge and T-GST. For most couples who enjoy a drink, and for almost every family, half board or all-inclusive works out cheaper over a week. If you rarely drink and want to try every restaurant on a dining-led island, B&amp;B keeps you flexible.</p>
<p>Do the five-minute maths in our <a href="/blog/maldives-meal-plans-explained/">meal plans guide</a>, and read the <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive guide</a> before you choose a plan — "all-inclusive" means very different things at different resorts. Best-value all-inclusive resorts on our scores: {_j(ai)}.</p>
<h2>6. Lever four: the villa</h2><p>Overwater villas are the postcard, and they usually cost more than beach villas at the same resort. Three ways to get the view for less:</p>
<ul><li><b>Split the stay</b> — book most nights in a beach villa and the last two or three overwater. The resort is the same, the transfer is the same, and many couples say the overwater nights feel more special as a finale.</li><li><b>Go one band down</b> — a top villa at a strong four-star island often beats the entry room at an ultra-luxury resort, in both size and view.</li><li><b>Skip the pool if you'll be in the lagoon</b> — a private pool adds a lot to the rate; if you plan to snorkel all day, a water villa without a pool may be all you need.</li></ul>
<p>Not sure which villa type suits you? <a href="/blog/maldives-villa-types-explained/">Maldives villa types explained</a> walks through every category.</p>
<h2>7. Lever five: offers and length of stay</h2><p>Maldives resorts reward longer stays. Look for "stay X, pay Y" free nights, early-booking discounts, free meal-plan upgrades and transfer offers, especially in the green season. Compare the offer price against the flexible rate — some offers are non-refundable — and check whether the discount applies to the meal plan and transfer or only to the room.</p>
<h2>8. Best-value resorts by budget band</h2><p>Our value score rewards resorts that deliver more than their price band suggests. These are the strongest in each band:</p>
<ul><li><b>Mid-range ($$$):</b> {_j(t3) if t3 else "—"}.</li><li><b>Luxury ($$$$):</b> {_j(t4) if t4 else "—"}.</li></ul>
<p>The full list, with filters for transfer and meal plan, is the <a href="/best/value/">best-value ranking</a>.</p>
{_ttable(rows, ["Resort", "Price band", "Value", "Score", "Transfer", "All-inclusive"])}
<p class="small">Price bands are our editorial guide to typical rates, not live prices. Scores are MaldivesScore editorial scores; <a href="/methodology/">see how we score</a>.</p>
<h2>9. The local-island alternative</h2><p>Since guesthouses were allowed on inhabited islands in 2009, a very different, much cheaper Maldives has grown up on islands such as Maafushi, Thoddoo and Dhigurah. You stay with Maldivian families or in small hotels, eat in local cafés and take public or shared boats. The trade-offs are real: inhabited islands are dry (alcohol is served only on resort islands and boats), modest dress is expected away from designated bikini beaches, and the beaches and reefs vary a lot. A popular compromise is a few nights on a local island and the rest at a resort — or day trips from a guesthouse to a resort that sells day passes. Our <a href="/blog/maldives-local-islands-guesthouses/">local islands guide</a> covers the rules, the best islands and the lower green tax.</p>
<h2>10. Your budget checklist</h2><ol><li>Pick your month first — it moves the price more than any other choice.</li><li>Check your flight's arrival time; a late landing rules out seaplanes or adds a night near Malé.</li><li>Shortlist three resorts and compare the <b>total</b>: villa, transfer, meal plan, T-GST, service charge and green tax.</li><li>Decide on the meal plan with the five-minute maths, not by the room rate.</li><li>Consider splitting beach and overwater nights.</li><li>Look for free-night and meal-plan offers, and check the cancellation terms.</li><li>Leave a buffer for one or two experiences you'll remember — a dive, a sandbank dinner or a sunset cruise.</li></ol>
<p>Compare your shortlist side by side in the <a href="/compare/">compare tool</a>, or let the <a href="/#quiz">60-second quiz</a> match you to resorts in your budget band.</p>"""


# ---------- All-inclusive pillar ----------
def allinc(R):
    ai = sorted([r for r in R if "all-inclusive" in r["tags"]], key=lambda r: -r["score"])
    rows = [[_a(r), _e(r["atoll"]), TIERW[r["tier"]], f'{r["score"]}', f'{r["s"]["dining"]}/10', f'{r["s"]["family"]}/10', f'{_e(r["transfer"])} ~{r["mins"]} min', _e(AI_PLANS[r["slug"]]["plan"]) if r["slug"] in AI_PLANS else "Check plan"] for r in ai]
    fam = sorted(ai, key=lambda r: (-r["s"]["family"], -r["score"]))[:3]
    cpl = sorted([r for r in ai if r["adults"] or "romance" in r["tags"] or r["s"]["family"] <= 7], key=lambda r: -r["score"])[:3] or ai[:3]
    near = sorted([r for r in ai if not SEA(r)], key=lambda r: r["mins"])[:3]
    plans = "".join(f'<h3>{_a(next(r for r in R if r["slug"] == s))}: {_e(p["plan"])}</h3><ul>' + "".join(f"<li>{_e(x[0].upper() + x[1:])}.</li>" for x in p["inc"]) + f'</ul><p class="small">Source: <a href="{p["src"]}" rel="nofollow noopener" target="_blank">the resort\'s own plan description</a>. Inclusions change — confirm the current version before booking.</p>' for s, p in AI_PLANS.items() if any(r["slug"] == s for r in R))
    return f"""<p>All-inclusive used to be a dirty word in the Maldives — the cheap option for people who didn't care about food. That has changed completely. Several of the most-loved resorts now sell all-inclusive as their main product, with dine-around dinners, proper wine lists, excursions and even spa credits rolled in. On an island where a cocktail can cost as much as a main course elsewhere, it is often the smartest way to control the bill.</p>
<p>But "all-inclusive" is not a regulated term. One resort's plan covers every restaurant and premium spirits around the clock; another covers the buffet and house wine until 11pm. This guide explains how to read a plan, when it saves money, and which all-inclusive resorts score best on our independent ranking.</p>
<p><b>Quick answer:</b> the highest-scoring all-inclusive resorts we rate are {_j(ai[:3])}. For families, look first at {_j(fam)}; for couples, {_j(cpl)}. The full ranking is on <a href="/best/all-inclusive/">best all-inclusive resorts</a>.</p>
<h2>1. What "all-inclusive" usually covers in the Maldives</h2><p>A typical Maldives all-inclusive plan bundles:</p>
<ul><li><b>All meals</b>, usually at the main restaurant, sometimes with a set number of dinners at specialty restaurants.</li><li><b>A defined drinks list</b> — house wines, beer, spirits, soft drinks — often with time limits and a separate premium list at extra cost.</li><li><b>Minibar</b> — sometimes refilled daily, sometimes soft drinks only.</li><li><b>Activities</b> — non-motorised watersports, snorkel gear, a fixed number of excursions.</li><li><b>Extras on premium tiers</b> — dine-around privileges, spa credits, Champagne by the glass, transfers.</li></ul>
<p>What is usually <b>not</b> included: diving, motorised watersports, private dinners and in-villa dining, premium wines and spirits outside the plan list, spa treatments beyond any credit, and seaplane transfers (unless stated).</p>
<h2>2. Real examples: three named plans</h2><p>To show how different plans can be, here is what three resorts in our ranking publish for their flagship plans.</p>{plans}
<h2>3. Ten questions to ask before you book</h2><ol><li>Which restaurants are included — every night, or a set number of dinners?</li><li>Is there a dress code or booking limit for the specialty restaurants?</li><li>Which drinks are on the list: house wine only, or a wider cellar? Is Champagne included?</li><li>Are drinks included 24 hours, or until a set time?</li><li>Is the minibar included, and how often is it refilled?</li><li>Which excursions are included, and how many per stay?</li><li>Is there a spa or diving credit?</li><li>Are transfers included, and for which villa types?</li><li>Do children get the same plan, and is the kids' club included?</li><li>Is the plan the same for every villa category, or is there a premium version for top villas?</li></ol>
<h2>4. When all-inclusive saves money — and when it doesn't</h2><p>All-inclusive tends to win for <b>families</b> (children snack all day, and the kids' club is often included), for <b>couples who enjoy a drink</b> at sunset and with dinner, and for anyone who wants <b>no bill shock</b> at check-out. Remember that drinks on a bed-and-breakfast plan carry service charge and 17% T-GST on top of menu prices.</p>
<p>It tends to lose for <b>light drinkers</b>, for <b>short stays</b> of two or three nights, and on <b>dining-led islands</b> where the best restaurants sit outside the plan — paying for a buffet you skip is not a bargain. If you are unsure, half board plus a drinks budget is a sensible middle ground. Our <a href="/blog/maldives-meal-plans-explained/">meal plans guide</a> has a five-minute calculation.</p>
<h2>5. All-inclusive for families</h2><p>The best family all-inclusive resorts combine a real kids' club, beach or family villas, and a plan that covers children's meals. On our family sub-score, the strongest all-inclusive options are {_j(fam)}. Check the kids' club age range and hours in our <a href="/blog/maldives-kids-clubs-compared/">kids' clubs comparison</a>, and read <a href="/blog/maldives-with-kids/">the Maldives with kids</a> before booking.</p>
<h2>6. All-inclusive for couples and honeymoons</h2><p>Couples get the most from plans that include dine-around dinners and a wide wine list, so every night feels different. Our best-scoring all-inclusive options with a couples-leaning feel: {_j(cpl)}. Pair this with the <a href="/blog/maldives-honeymoon-guide/">honeymoon guide</a>.</p>
<h2>7. No seaplane needed</h2><p>Several all-inclusive resorts are a speedboat ride from Malé, which saves money and makes late arrivals easy: {_j(near) if near else "none in our current ranking"}. Speedboats run after dark, so these are the safe picks if your flight lands in the evening.</p>
<h2>8. Every all-inclusive resort we score</h2>{_ttable(rows, ["Resort", "Atoll", "Price band", "Score", "Dining", "Families", "Transfer", "Named plan"])}
<p class="small">"Named plan" is shown only where we have checked the plan on the resort's own site; otherwise ask the resort for the current all-inclusive terms. Price bands are editorial, not live prices.</p>
<h2>9. How to book all-inclusive for less</h2><ul><li>Look for <b>free meal-plan upgrades</b> — resorts sometimes upgrade half board to all-inclusive as a seasonal offer.</li><li>Travel in the <b>shoulder months</b> (late April–May, September–mid-November) when the same plan costs less. See <a href="/when-to-go/">when to go</a>.</li><li>Compare the all-inclusive rate with the half-board rate plus your realistic drinks spend.</li><li>Check whether <b>transfers are part of the plan</b> — on some resorts they are, which changes the comparison.</li></ul>
<p>Also read <a href="/blog/maldives-on-a-budget/">the Maldives on a budget</a> for every other lever, or compare your shortlist side by side in the <a href="/compare/">compare tool</a>.</p>"""


# ---------- Honeymoon additions ----------
def _hk(r): return r["s"]["villas"] * 2 + r["s"]["service"] * 2 + r["s"]["dining"] - (0 if ("romance" in r["tags"] or r["adults"]) else 6)
def honey_extra(R):
    top = sorted(R, key=lambda r: -_hk(r))[:10]
    rows = [[_a(r), _e(r["atoll"]), f'{r["score"]}', f'{r["s"]["villas"]}/10', f'{r["s"]["service"]}/10', f'{r["s"]["dining"]}/10', "Yes" if r["adults"] else "No", f'{_e(r["transfer"])} ~{r["mins"]} min', TIERW[r["tier"]]] for r in top]
    by = {t: sorted([r for r in R if r["tier"] == t], key=lambda r: -_hk(r))[:3] for t in (5, 4, 3)}
    ai = sorted([r for r in R if "all-inclusive" in r["tags"]], key=lambda r: -_hk(r))[:3]
    return f"""<h2>Honeymoon resorts compared</h2><p>Our ten strongest honeymoon resorts on the honeymoon weighting, side by side. Tap a column on a phone to swipe across.</p>{_ttable(rows, ["Resort", "Atoll", "Score", "Villas", "Service", "Dining", "Adults-only", "Transfer", "Price band"])}
<h2>The best honeymoon resort at every budget</h2><ul><li><b>Ultra-luxury:</b> {_j(by[5])}.</li><li><b>Luxury:</b> {_j(by[4])}.</li><li><b>Mid-range:</b> {_j(by[3]) or "—"}.</li><li><b>All-inclusive:</b> {_j(ai)} — see the <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive guide</a>.</li></ul>
<p>Remember to budget for the green tax (US$12 per guest per night at resorts), 17% T-GST and the usual 10% service charge — the <a href="/blog/maldives-on-a-budget/">budget guide</a> breaks the total down.</p>"""


# ---------- Family additions ----------
def fam_extra(R):
    top = sorted([r for r in R if r["d"].get("kids_club")], key=lambda r: (-r["s"]["family"], -r["score"]))[:12]
    def fv(r): return ", ".join(v for v in r["d"].get("villas") or [] if any(w in v.lower() for w in ("family", "two-bedroom", "2-bedroom", "three-bedroom", "residence", "estate", "two bedroom"))) or "Ask for connecting villas"
    rows = [[_a(r), _e(r["d"]["kids_club"]), f'{r["s"]["family"]}/10', _e(fv(r)), f'{_e(r["transfer"])} ~{r["mins"]} min', "Yes" if "all-inclusive" in r["tags"] else "—"] for r in top]
    boat = sorted([r for r in R if not SEA(r) and r["d"].get("kids_club")], key=lambda r: (-r["s"]["family"], r["mins"]))[:3]
    ai = sorted([r for r in R if "all-inclusive" in r["tags"] and r["d"].get("kids_club")], key=lambda r: -r["s"]["family"])[:3]
    val = sorted([r for r in R if r["d"].get("kids_club") and r["tier"] <= 4], key=lambda r: -(r["s"]["family"] + r["s"]["value"]))[:3]
    return f"""<h2>Family resorts compared: kids' clubs, family villas and transfers</h2><p>Every resort below has a kids' club we have confirmed by name. "Family villas" lists the multi-bedroom or family categories on the resort's own villa list.</p>{_ttable(rows, ["Resort", "Kids' club", "Families", "Family villas", "Transfer", "All-inclusive"])}
<h2>Shortcuts by situation</h2><ul><li><b>Toddlers or nervous travellers — no seaplane:</b> {_j(boat) or "see the no-seaplane ranking"}.</li><li><b>Fixed budget — all-inclusive with a kids' club:</b> {_j(ai) or "—"}. Read the <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive guide</a>.</li><li><b>Best family value:</b> {_j(val)}.</li></ul>
<p>Children over two pay the green tax (US$12 per night at resorts; infants under two are exempt), and seaplane fares are charged per seat — both add up quickly for a family of four. The <a href="/blog/maldives-on-a-budget/">budget guide</a> has every lever.</p>"""


def meal_extra(R):
    return """<h2>Taxes change the maths</h2><p>Menu prices on a bed-and-breakfast plan usually exclude the 10% service charge and the 17% tourism GST (T-GST, since 1 July 2025), so a drinks bill grows by more than a quarter at check-out. A plan price normally already includes them for everything it covers — one more reason all-inclusive often wins for families and social couples. Every tax is explained in <a href="/blog/maldives-on-a-budget/">the Maldives on a budget</a>.</p>
<h2>Quick decision table</h2><div class="tscroll"><table class="cmptable gtable"><thead><tr><th scope="col">You are…</th><th scope="col">Usually best</th><th scope="col">Why</th></tr></thead><tbody><tr><th scope="row">A family with children</th><td>All-inclusive or full board</td><td>Snacks, soft drinks and kids' meals add up fast</td></tr><tr><th scope="row">A couple who enjoys sundowners</th><td>All-inclusive</td><td>Two or three drinks a day each often covers the supplement</td></tr><tr><th scope="row">Foodies on a dining-led island</th><td>Half board or B&amp;B</td><td>Freedom to try every restaurant</td></tr><tr><th scope="row">Light drinkers, short stay</th><td>Half board</td><td>Dinner covered without paying for drinks you won't have</td></tr><tr><th scope="row">On a fixed budget</th><td>All-inclusive</td><td>No bill shock at check-out</td></tr></tbody></table></div>
<p>Before choosing, read <a href="/blog/all-inclusive-maldives-resorts-guide/">the complete all-inclusive guide</a> — it shows what three named plans actually include.</p>"""


def sea_extra(R):
    sb = sorted([r for r in R if not SEA(r)], key=lambda r: (r["mins"], -r["score"]))[:8]
    sp = sorted([r for r in R if r["transfer"] == "Seaplane"], key=lambda r: -r["score"])[:5]
    rows = [[_a(r), _e(r["atoll"]), f'{_e(r["transfer"])}', f'~{r["mins"]} min', f'{r["score"]}'] for r in sb]
    return f"""<h2>The trade-off in one table</h2><div class="tscroll"><table class="cmptable gtable"><thead><tr><th scope="col"></th><th scope="col">Speedboat</th><th scope="col">Seaplane</th><th scope="col">Domestic flight + boat</th></tr></thead><tbody><tr><th scope="row">Night arrivals</th><td>Usually fine</td><td>No — daylight only</td><td>Depends on the flight schedule</td></tr><tr><th scope="row">Atolls</th><td>North &amp; South Malé, nearby</td><td>Baa, Noonu, Lhaviyani, Ari and more</td><td>Far south and centre (e.g. Laamu, Gaafu)</td></tr><tr><th scope="row">Cost</th><td>Lowest</td><td>Usually highest</td><td>High, varies</td></tr><tr><th scope="row">Wow factor</th><td>Moderate</td><td>Very high</td><td>Some aerial views</td></tr><tr><th scope="row">Luggage</th><td>Generous</td><td>Stricter weight limits — check</td><td>Airline limits apply</td></tr></tbody></table></div>
<h2>Shortest transfers we score</h2>{_ttable(rows, ["Resort", "Atoll", "Transfer", "Time", "Score"])}
<h2>Top-rated seaplane resorts — worth the flight</h2><p>If the budget allows and you land in daylight, the seaplane is part of the experience. The highest scorers that need one: {_j(sp)}.</p>
<h2>How transfers affect your budget</h2><p>Transfers are charged per person and both ways, so they weigh more for families and on short stays. If you land late, a seaplane resort usually means an extra night near the airport. Our <a href="/blog/maldives-on-a-budget/">budget guide</a> shows how to compare the true total.</p>"""


FAQS = {
    "maldives-on-a-budget": [
        ("What is the cheapest time to visit the Maldives?", "Rates are usually lowest in the wetter southwest monsoon, roughly May to November, with the best balance of weather and price in the shoulder months — late April to May and September to mid-November. Christmas, New Year and Easter are the most expensive."),
        TAX_FAQ,
        ("Is all-inclusive cheaper in the Maldives?", "Often, for families and for couples who drink — every drink on a bed-and-breakfast plan is charged at resort prices plus service charge and T-GST. For light drinkers on short stays, half board is often cheaper. Do the five-minute calculation in our meal plans guide."),
        ("How do I avoid paying for a seaplane?", "Choose a resort in North or South Malé Atoll reached by speedboat. Our resorts-near-Malé guide and the no-seaplane ranking list every one we score."),
        ("Can I visit the Maldives without staying at a resort?", "Yes. Guesthouses on inhabited islands such as Maafushi or Thoddoo are much cheaper, but those islands are dry and modest dress is expected away from bikini beaches. Many travellers combine a few local-island nights with a resort stay."),
    ],
    "all-inclusive-maldives-resorts-guide": [
        ("Which Maldives resorts are all-inclusive?", "Among the resorts we score, all-inclusive is the main offer at resorts such as Lily Beach (Platinum Plan), Siyam World (WOW! Premium All-Inclusive) and OZEN RESERVE Bolifushi (The RESERVE Plan), plus several others listed in the table in this guide."),
        ("Are drinks included in Maldives all-inclusive?", "Usually a defined list is — house wines, beer, spirits and soft drinks — but premium wines and spirits outside the list cost extra, and some plans have time limits. Check the plan's drinks list before you book."),
        ("Does all-inclusive include the seaplane?", "Usually not, unless the plan says so. Some resorts include transfers in their plan (OZEN RESERVE Bolifushi's RESERVE Plan includes catamaran airport transfers), but most charge them separately."),
        ("Is all-inclusive worth it in the Maldives?", "For families and couples who enjoy a drink it usually is, because resort menu prices carry a 10% service charge and 17% T-GST on top. For light drinkers or on a dining-led island, half board can be better value."),
        TAX_FAQ,
    ],
    "maldives-honeymoon-guide": [
        ("What is the best month for a Maldives honeymoon?", "December to April has the most reliable weather but the highest prices; late April and November are good-value shoulder months. If you want mantas in Baa Atoll, aim for the southwest monsoon season, roughly May to November."),
        ("Overwater or beach villa for a honeymoon?", "Overwater gives the iconic view and direct lagoon access; beach villas are often more private at ground level with bigger gardens. Many couples split the stay — beach first, overwater for the last nights."),
        ("Do Maldives resorts give honeymoon perks?", "Many mark the occasion, but policies vary and change, and some ask for proof of a recent marriage. Tell the resort when you book and again before arrival, and never book on the promise of a specific perk."),
        ("How many nights should a Maldives honeymoon be?", "Five to seven nights on one island feels unhurried for most couples. For ten nights or more, consider splitting between two resorts in the same atoll."),
        TAX_FAQ,
    ],
    "maldives-with-kids": [
        ("Which Maldives resorts have the best kids' clubs?", "The table in this guide lists every resort we score with a confirmed kids' club, sorted by our family score. Our kids' clubs comparison goes into age ranges and facilities."),
        ("Is a seaplane safe with young children?", "Seaplanes are routine transfers, but they are noisy, have luggage limits and fly only in daylight. With toddlers many families prefer a speedboat resort near Malé — see the no-seaplane shortcut above."),
        ("Do children pay the Maldives green tax?", "Infants under two are exempt from the green tax since 1 January 2025; older children pay the resort rate of US$12 per night like adults."),
        ("Are overwater villas safe for kids?", "They can be, with constant supervision — many have open decks and ladders into the lagoon. Families with children who can't swim usually choose beach or pool villas or a family residence."),
        ("Is all-inclusive good for families in the Maldives?", "Usually yes: snacks, soft drinks and kids' meals add up quickly at resort prices. See our all-inclusive guide for what plans typically include."),
    ],
    "maldives-meal-plans-explained": [
        ("What is half board in the Maldives?", "Breakfast and dinner, usually at the main restaurant. Drinks are normally extra."),
        ("Is food expensive at Maldives resorts?", "Yes — every meal is on the island, and menu prices usually exclude a 10% service charge and 17% T-GST."),
        ("Can I change my meal plan at the resort?", "Often yes, on request and subject to the resort's rules, but upgrades booked in advance or as part of an offer are usually cheaper."),
    ],
    "seaplane-vs-speedboat": [
        ("Do seaplanes fly at night in the Maldives?", "No. Seaplanes operate in daylight only, so if your international flight lands in the evening you will usually need a night near Malé or a speedboat resort."),
        ("Which is cheaper, seaplane or speedboat?", "Speedboat transfers are usually much cheaper than seaplanes and run after dark."),
        ("How long are speedboat transfers from Malé?", "Resorts in North and South Malé atolls are typically between about 10 minutes and an hour by speedboat; the table above shows the shortest we score."),
    ],
}
TAKEAWAYS = {
    "maldives-on-a-budget": ["The month you travel moves the price more than any other choice.", "Add T-GST (17%), service charge (10%) and the US$12 green tax per guest per night before comparing.", "A speedboat resort near Malé saves the seaplane fare and the airport-hotel night.", "All-inclusive often beats B&B for families and couples who drink.", "Split beach and overwater nights to get the view for less."],
    "all-inclusive-maldives-resorts-guide": ["'All-inclusive' is not a standard — read the plan's restaurants, drinks list and hours.", "Premium plans can include dine-around dinners, spa credits and even transfers.", "It usually saves money for families and couples who enjoy a drink.", "Diving, motorised sports and private dinners are almost never included."],
    "maldives-honeymoon-guide": ["Rank privacy, food and adventure before you look at villas.", "Seaplanes fly in daylight only — check your landing time.", "Five to seven nights on one island suits most couples.", "Budget for transfers, meal plan, taxes and green tax, not just the villa."],
    "maldives-with-kids": ["Confirm the kids' club ages, hours and cost in writing.", "Beach or pool villas are safer than overwater for non-swimmers.", "A speedboat resort avoids seaplane noise, luggage limits and night-arrival problems.", "All-inclusive usually wins for families."],
}
EXTRA = {"maldives-honeymoon-guide": honey_extra, "maldives-with-kids": fam_extra, "maldives-meal-plans-explained": meal_extra, "seaplane-vs-speedboat": sea_extra}
PILLARS = ["maldives-honeymoon-guide", "maldives-with-kids", "maldives-on-a-budget", "all-inclusive-maldives-resorts-guide"]


def apply(POSTS):
    for p in POSTS:
        if p["slug"] == "maldives-on-a-budget":
            p["body"] = budget
            p["title"] = "The Maldives on a budget: the complete guide to cutting the cost"
            p["desc"] = "Where the money goes, every tax and charge, the five levers that cut the total and the best-value resorts at each price band — the complete Maldives budget guide."
            p["date"] = "2026-11-29"
        if p["slug"] in EXTRA:
            f, x = p["body"], EXTRA[p["slug"]]
            p["body"] = (lambda f, x: lambda R: f(R) + x(R))(f, x)
        p["faq"] = FAQS.get(p["slug"])
        p["takeaways"] = TAKEAWAYS.get(p["slug"])
        p["pillar"] = p["slug"] in PILLARS
    POSTS.append(dict(slug="all-inclusive-maldives-resorts-guide", cat="Money", date="2026-11-29", title="All-inclusive Maldives resorts: the complete guide",
                      desc="What Maldives all-inclusive plans really include, three named plans compared, when it saves money, and every all-inclusive resort we score — ranked.",
                      body=allinc, faq=FAQS["all-inclusive-maldives-resorts-guide"], takeaways=TAKEAWAYS["all-inclusive-maldives-resorts-guide"], pillar=True))


# ---------- Depth for the short guides (data from verified details.json) ----------
def reef_extra(R):
    rs = sorted([r for r in R if r["d"].get("house_reef")], key=lambda r: (-r["s"]["reef"], -r["score"]))[:12]
    rows = [[_a(r), f'{r["s"]["reef"]}/10', _e(r["atoll"]), _e(r["d"]["house_reef"])] for r in rs]
    manta = [r for r in R if "manta" in r["tags"] or r["atoll"] == "Baa"][:3]
    ws = [r for r in R if "whale-shark" in r["tags"] or r["atoll"] == "South Ari"][:3]
    return f"""<h2>What makes a great house reef</h2><p>Three things separate a reef you will snorkel every day from one you will try once: <b>distance to the drop-off</b> (the edge where the reef falls away and the big fish live), <b>easy entry points</b> such as jetty ladders or sandy channels, and <b>reef health</b>. A lagoon that is very wide and shallow can be beautiful for paddling but means a long swim before you see much.</p>
<h2>House reefs compared</h2><p>What each resort tells us about its house reef, sorted by our reef sub-score.</p>{_ttable(rows, ["Resort", "Reef score", "Atoll", "House reef"])}
<h2>Beyond the house reef: mantas and whale sharks</h2><p>Some of the Maldives' biggest marine encounters happen off the house reef. Baa Atoll is famous for manta gatherings in the southwest monsoon season (roughly May to November) — resorts nearby include {_j(manta)}. South Ari Atoll is known for year-round whale-shark sightings — see {_j(ws)}. Check the <a href="/when-to-go/">month planner</a> for timing.</p>
<h2>Snorkelling safety</h2><ul><li>Snorkel with a buddy and tell someone where you're going.</li><li>Ask the dive centre about currents and the safest channels — they change with the tide.</li><li>Wear a rash vest; the equatorial sun is strong even in the water.</li><li>Keep your distance from turtles and never touch or stand on coral.</li></ul>
<p>Pick by reef first? Use the <a href="/best/snorkelling/">best house reefs ranking</a> or the <a href="/best/diving/">diving ranking</a>.</p>"""


def gym_extra(R):
    rs = sorted([r for r in R if r["d"].get("spa_gym")], key=lambda r: (-r["s"]["fitness"], -r["score"]))[:12]
    rows = [[_a(r), f'{r["s"]["fitness"]}/10', _e(r["d"]["spa_gym"])] for r in rs]
    return f"""<h2>What separates a real wellness resort</h2><p>Almost every resort has a treadmill in an air-conditioned room. The resorts that score well on our gym &amp; wellness criterion go further: a properly equipped gym you could train in, daily classes such as yoga or pilates, tennis or padel, and a spa with a real programme rather than a treatment menu. Some run full wellness villages with consultations and multi-day retreats.</p>
<h2>Gyms, spas and wellness compared</h2>{_ttable(rows, ["Resort", "Gym & wellness", "What's there"])}
<h2>How to train on a Maldives holiday</h2><ul><li>Train early — by 9am the heat and humidity make outdoor sessions hard work.</li><li>Ask whether personal training, classes and tennis are included or charged.</li><li>Swim and snorkel count: an hour on the house reef is real cardio.</li><li>Book spa treatments for the middle of the day, when the sun is strongest.</li></ul>
<p>See the full <a href="/best/gym-wellness/">gym &amp; wellness ranking</a>.</p>"""


def food_extra(R):
    rs = sorted([r for r in R if r["d"].get("restaurants")], key=lambda r: (-r["s"]["dining"], -r["score"]))[:12]
    rows = [[_a(r), f'{r["s"]["dining"]}/10', str(len(r["d"]["restaurants"])), _e(", ".join(f'{x["name"]} ({x["style"]})' for x in r["d"]["restaurants"][:5]))] for r in rs]
    return f"""<h2>Why dining matters more in the Maldives</h2><p>On a one-island resort you eat every meal in the same place. For a weekend that hardly matters; for a week or more, the number and variety of restaurants — and whether your meal plan covers them — shapes the whole holiday. Dining-led resorts typically offer a mix of an all-day restaurant, a grill, one or two speciality kitchens (Japanese, Indian, Italian) and something theatrical: an underwater room, a chef's table or a dinner on a sandbank.</p>
<h2>Restaurants by resort</h2><p>The highest dining scores in our ranking, with restaurants named on the resorts' own sites.</p>{_ttable(rows, ["Resort", "Dining", "Venues", "Restaurants & bars"])}
<h2>Meal plans and dining</h2><p>Before booking a dining-led resort, check which restaurants your meal plan covers — the most interesting venues are often outside half board and all-inclusive. Our <a href="/blog/maldives-meal-plans-explained/">meal plans guide</a> and the <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive guide</a> explain the trade-offs. Full ranking: <a href="/best/food/">best resorts for food lovers</a>.</p>"""


EXTRA.update({"best-house-reefs-maldives": reef_extra, "best-maldives-resorts-gym-wellness": gym_extra, "best-restaurants-maldives-resorts": food_extra})
FAQS["best-house-reefs-maldives"] = [("What is a house reef?", "A coral reef right next to a resort island that guests can snorkel from the beach or a jetty without taking a boat."), ("Which Maldives resort has the best house reef?", "On our reef sub-score the leaders are listed at the top of this guide; the table shows what each resort says about its reef.")]
FAQS["best-restaurants-maldives-resorts"] = [("Which Maldives resorts have the most restaurants?", "The table in this guide lists the number of restaurants and bars at each of our top dining resorts, by name."), ("Are specialty restaurants included in all-inclusive?", "Often only partly — many plans include a set number of specialty dinners or none. Check before booking.")]


def adults_extra(R):
    rs = sorted([r for r in R if r["adults"] or "romance" in r["tags"]], key=lambda r: (-r["adults"], -_hk(r)))[:12]
    rows = [[_a(r), "Adults-only" if r["adults"] else "Couples-leaning", f'{r["score"]}', f'{r["s"]["villas"]}/10', f'{r["s"]["family"]}/10', f'{_e(r["transfer"])} ~{r["mins"]} min', TIERW[r["tier"]]] for r in rs]
    return f"""<h2>Adults-only and couples resorts compared</h2><p>A low family score is a good sign here: it usually means fewer children and no big kids' club. Adults-only resorts are listed first.</p>{_ttable(rows, ["Resort", "Policy", "Score", "Villas", "Families", "Transfer", "Price band"])}
<p>Planning a honeymoon? The <a href="/blog/maldives-honeymoon-guide/">honeymoon guide</a> covers villas, timing and budget, and the <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive guide</a> explains which plans suit couples.</p>"""


EXTRA["adults-only-and-couples-resorts-maldives"] = adults_extra
FAQS["adults-only-and-couples-resorts-maldives"] = [("Are there many adults-only resorts in the Maldives?", "Only a few resorts are strictly adults-only; many more are couples-leaning with no big kids' club or a minimum age. Policies change, so check before booking."), ("Is adults-only better for a honeymoon?", "Not necessarily — many couples-leaning resorts are just as quiet. Prioritise villa privacy, service and dining.")]
