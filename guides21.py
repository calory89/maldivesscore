"""Batch 21 guides (ROADMAP 32 taxes & fees, 33 visa & entry, 34 alcohol rules).
Every rule here is from an official or primary source, linked at the end of each guide:
- Velana International Airport arrival guide (Maldives Airports Company): velana.macl.aero/guide/arrival
- UK FCDO Maldives entry requirements (page updated 26 Nov 2026)
- KPMG tax news flash on the ratified GST / Tourism Act amendments (T-GST 17% from 1 Jul 2025, green tax US$12 from 1 Jan 2025)
Checked 30 Nov 2026. No visa fee is quoted because no official page we read states one.
"""
import html
import prices as PR

E = lambda s: html.escape(str(s), quote=True)
VELANA = "https://velana.macl.aero/guide/arrival"
FCDO = "https://www.gov.uk/foreign-travel-advice/maldives/entry-requirements"
KPMG = "https://kpmg.com/us/en/taxnewsflash/news/2024/11/tnf-maldives-amendments-gst-tourism-act-airport-fees-ratified.html"


def _src(items):
    return '<p class="srcs">Sources (checked 30 November 2026): ' + " · ".join(f'<a href="{u}" rel="nofollow noopener" target="_blank">{t}</a>' for t, u in items) + ". Rules change — check them again before you fly.</p>"


def _a(r, sub=""): return f'<a href="/resorts/{r["slug"]}/{sub}">{E(r["name"])}</a>'


# ---------- taxes & fees ----------
def _tax(R):
    room, n, g = 1000, 7, 2
    sc = room * n * 0.10; gst = (room * n + sc) * 0.17; green = 12 * g * n
    tot = room * n + sc + gst + green
    pr = sorted([(PR.lowest(r["slug"]), r) for r in R if PR.lowest(r["slug"])], key=lambda t: t[0])[:10]
    rows = "".join(f'<tr><th scope="row">{_a(r, "best-time/")}</th><td>{E(r["atoll"])}</td><td>{PR.usd(p)}</td><td>{r["score"]}</td></tr>' for p, r in pr)
    return f"""<p>A Maldives resort price you see online is often not the price you pay. Three charges sit on top of most room rates: a service charge, Tourism GST and the green tax. Together they add roughly a third to a pre-tax rate. Here is what each one is, how they stack, and how to check whether a price already includes them.</p>
<h2 id="charges">The three charges on a resort bill</h2>
<table class="cmptable stack"><thead><tr><th scope="col">Charge</th><th scope="col">Rate</th><th scope="col">Charged on</th><th scope="col">Since</th></tr></thead><tbody>
<tr><th scope="row">Service charge</th><td data-l="Rate">10%</td><td data-l="Charged on">Room, food, drinks and most services (added by most resorts)</td><td data-l="Since">Long-standing</td></tr>
<tr><th scope="row">Tourism GST (T-GST)</th><td data-l="Rate">17%</td><td data-l="Charged on">Tourism goods and services, usually on the price plus service charge</td><td data-l="Since">1 July 2025 (was 16%)</td></tr>
<tr><th scope="row">Green tax</th><td data-l="Rate">US$12 per guest per night</td><td data-l="Charged on">Each guest at resorts; infants under two are exempt</td><td data-l="Since">1 January 2025 (was US$6)</td></tr>
</tbody></table>
<h2 id="example">Worked example: a US$1,000-a-night villa for a week</h2>
<p>Two adults, seven nights, a pre-tax room rate of US$1,000 a night. The arithmetic, using the rates above:</p>
<ul class="ticks"><li>Room: 7 × US$1,000 = <b>US${room*n:,.0f}</b></li><li>Service charge 10%: <b>US${sc:,.0f}</b></li><li>T-GST 17% on room + service charge: <b>US${gst:,.0f}</b></li><li>Green tax: 12 × 2 guests × 7 nights = <b>US${green:,.0f}</b></li><li>Total: <b>US${tot:,.0f}</b> — about <b>US${tot/n:,.0f}</b> a night, <b>{round(100*(tot/(room*n)-1))}% more</b> than the pre-tax rate.</li></ul>
<p>The same maths applies to everything you sign for on the island: a US$100 dinner becomes about US${100*1.1*1.17:,.0f} once the service charge and T-GST are added. Transfers (seaplane or speedboat) are usually a separate line and are taxed too. Our <a href="/blog/maldives-on-a-budget/#cost">true-cost calculator</a> does this for any rate, dates and number of guests.</p>
<h2 id="included">How to tell if a price already includes tax</h2>
<ol><li><b>Look for the words.</b> “Includes taxes and charges” on the final booking screen means the three charges are inside the total; “+ taxes and charges” means they are not.</li><li><b>Check the green tax line.</b> It is per guest per night, so it often appears as a separate amount even when the rest is included — and some resorts collect it on arrival.</li><li><b>Compare the per-night total to the headline.</b> If the total is about a third higher than the advertised nightly rate, the rate was pre-tax.</li><li><b>Read the meal plan.</b> Half board, full board and all-inclusive change what you will sign for later — see <a href="/blog/maldives-meal-plans-explained/">meal plans explained</a>.</li></ol>
<h2 id="snapshot">What resorts actually cost: a dated snapshot</h2>
<p>On {PR.CAPTURED} we priced the same three stays at every resort we score on Booking.com (2 adults, 3 nights). The ten lowest from-prices per night:</p>
<div class="tscroll"><table class="cmptable"><thead><tr><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">Lowest from-price / night</th><th scope="col">Score</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted">{E(PR.basis())} Full table for all resorts and all three seasons: <a href="/data/price-seasonality/">Maldives resort prices by season</a>.</p>
<h2 id="save">Five ways to pay less tax</h2>
<ul class="ticks"><li><b>Travel in the low season.</b> The taxes are percentages, so a cheaper rate shrinks them too — compare February, May and August in our <a href="/data/price-seasonality/">price table</a>.</li><li><b>Pick a plan that matches how you eat.</b> Every à la carte dinner adds service charge and T-GST; a full-board or all-inclusive plan bundles them into one taxed price.</li><li><b>Choose a resort near the airport.</b> A speedboat transfer is usually cheaper than a seaplane, and it is taxed too — see <a href="/blog/maldives-resorts-near-male-airport/">resorts near Malé airport</a>.</li><li><b>Count infants correctly.</b> Under-twos are exempt from the green tax; make sure the booking shows their age.</li><li><b>Stay longer in fewer villas.</b> The green tax is per guest per night, not per villa, so it is the same whichever villa you choose.</li></ul>
""" + _src([("KPMG — ratified GST, Tourism Act and airport fee amendments", KPMG), ("Booking.com connector price snapshot", "/data/price-seasonality/")])


# ---------- visa, entry & alcohol ----------
def _entry(R):
    near = sorted(R, key=lambda r: (r["mins"], -r["score"]))[:10]
    li = "".join(f'<li>{_a(r, "getting-there/")} — {E(r["transfer"].lower())}, ~{r["mins"]} min</li>' for r in near)
    return f"""<p>Getting into the Maldives is easy for tourists: there is no visa to apply for in advance. But three things catch travellers out every week — the online traveller declaration, passport validity and what you are not allowed to bring in, alcohol above all. This guide sets out the rules as the airport operator and the UK Foreign Office publish them.</p>
<h2 id="visa">Tourist visa: granted on arrival</h2>
<ul class="ticks"><li>The airport operator states that tourist visas are granted on arrival <b>for all nationalities</b>, with <b>no pre-approval required</b>.</li><li>The UK Foreign Office says tourists get a <b>30-day visa on arrival</b>. A work visa must be obtained before you travel.</li><li>Entry is decided by the immigration officer at the airport. Have ready a <b>confirmed return or onward ticket</b>, a <b>prepaid, confirmed booking at a registered hotel or resort</b>, or proof of enough funds for your stay.</li><li>Children need <b>their own passports</b>.</li></ul>
<h2 id="imuga">The IMUGA traveller declaration (do it before you fly)</h2>
<p>Every traveller entering <i>or leaving</i> the Maldives must submit the Traveller Declaration online through the government's <b>IMUGA</b> portal. The airport asks you to complete it <b>within 96 hours of your flight</b>. It takes a few minutes per person and asks for your flight, passport details and where you are staying, so have your resort booking to hand. Fill it in again for the journey home.</p>
<h2 id="passport">Passport validity</h2>
<p>The Foreign Office says your passport must have an expiry date <b>at least one month after the day you arrive</b>; the airport asks for a passport with a machine-readable zone and at least one month's validity, and says passports with extended validity are not accepted. Many airlines apply stricter rules of their own, so check with yours too.</p>
<h2 id="health">Health: yellow fever only if you come from a risk country</h2>
<p>A yellow fever vaccination certificate is required only if you arrive from a country listed as a transmission risk; children under one are exempt. No other vaccination certificate is listed on the official pages.</p>
<h2 id="customs">What you cannot bring in</h2>
<p>The Maldives is a Muslim country, and customs rules follow from that. The airport lists as <b>prohibited</b>: narcotics and psychotropic substances, pornographic material, religious materials offensive to Islam, idols for worship and live pigs. It lists as <b>restricted</b> (needs a permit): alcohol and liquor, pork and pork products, chemicals, pets, firearms, live plants and animals, and medicines (carry a valid prescription). The Foreign Office goes further and calls bringing in pork, alcohol, bibles and idols for worship illegal. Duty-free allowance for tobacco: 200 cigarettes, 25 cigars and 250 g of tobacco.</p>
<h2 id="alcohol">Alcohol rules: resorts yes, your suitcase no</h2>
<ul class="ticks"><li><b>Do not bring alcohol.</b> Importing it without prior approval is prohibited, and the airport says duty-free alcohol bought on the way <b>is confiscated on arrival</b>.</li><li><b>Resorts and hotels serve it.</b> Beer, wine and spirits are readily available at tourist resorts and hotels, which import them under a special licence.</li><li><b>Local islands are different.</b> Alcohol is not sold on inhabited islands, so a guesthouse has no bar; resort islands and tourist boats are the exception. Many guesthouse visitors take a day trip to a resort for a drink. Read our <a href="/blog/maldives-local-islands-guesthouses/">local islands guide</a> before you book one.</li><li><b>All-inclusive covers it.</b> If you want drinks without signing for each one, compare <a href="/blog/all-inclusive-maldives-resorts-guide/">all-inclusive resorts</a>.</li></ul>
<h2 id="arrival">Landing late? Pick a resort you can still reach</h2>
<p>Immigration and the transfer desk come after the flight, and seaplanes fly only in daylight. If your flight lands in the evening, these resorts have the shortest transfers from Velana International Airport:</p><ul class="ticks">{li}</ul>
<p>See every resort ranked in our <a href="/data/transfer-times/">transfer-time table</a>.</p>
<h2 id="checklist">Checklist before you fly</h2>
<ol><li>Passport valid for at least one month after arrival (longer if your airline says so).</li><li>IMUGA traveller declaration submitted within 96 hours of the flight — for each traveller.</li><li>Return or onward ticket and resort confirmation printed or on your phone.</li><li>Yellow fever certificate if you come from a risk country.</li><li>No alcohol, pork or religious idols in your luggage; prescriptions for any medicines.</li></ol>
""" + _src([("Velana International Airport — arrival guide", VELANA), ("UK Foreign Office — Maldives entry requirements", FCDO)])


POSTS = [
    dict(slug="maldives-taxes-and-fees-explained", cat="Money", date="2026-11-30",
         title="Maldives taxes and fees explained: T-GST, green tax and service charge (2026)",
         desc="17% T-GST, US$12 green tax per guest per night and a 10% service charge: how Maldives resort taxes stack, a worked example and how to spot pre-tax prices.",
         body=_tax,
         faq=[("How much tax is added to a Maldives resort price?", "Most resorts add a 10% service charge, then 17% Tourism GST (since 1 July 2025) on the price plus service charge, plus a green tax of US$12 per guest per night (since 1 January 2025). On a pre-tax rate that adds roughly a third."),
              ("What is the Maldives green tax?", "A tax of US$12 per guest per night at resorts since 1 January 2025 (it was US$6). Infants under two are exempt."),
              ("Is T-GST charged on the service charge?", "Usually yes: T-GST is generally calculated on the price plus the 10% service charge."),
              ("Do Booking.com prices include Maldives taxes?", "Check the final screen: “includes taxes and charges” means they are in the total; “+ taxes and charges” means they are added. The green tax is sometimes shown separately or collected at the resort.")]),
    dict(slug="maldives-visa-entry-requirements", cat="Planning", date="2026-11-30",
         title="Maldives visa & entry requirements 2026: IMUGA, passport, customs and alcohol rules",
         desc="Free tourist visa on arrival, the IMUGA declaration within 96 hours, passport validity, what customs bans and why you can't bring alcohol — from the official sources.",
         body=_entry,
         faq=[("Do I need a visa for the Maldives?", "No advance visa for tourists: the airport operator says tourist visas are granted on arrival for all nationalities, and the UK Foreign Office says tourists get 30 days on arrival."),
              ("What is IMUGA?", "The Maldives government's online traveller declaration. Every traveller entering or leaving must submit it; the airport asks you to do it within 96 hours of your flight."),
              ("How long must my passport be valid for the Maldives?", "At least one month after the date you arrive, according to the UK Foreign Office and the airport; your airline may require more."),
              ("Can I bring alcohol to the Maldives?", "No. Importing alcohol without approval is prohibited and duty-free alcohol is confiscated at the airport. Resorts and hotels sell it under a special licence."),
              ("Can I drink alcohol on local islands?", "Do not expect to: inhabited islands follow local law and customs. Alcohol is served at licensed tourist resorts and hotels.")]),
]

for _p in POSTS:  # the Maldives Expert reads takeaways (kb.json)
    _p["takeaways"] = [a for q, a in _p["faq"]]
