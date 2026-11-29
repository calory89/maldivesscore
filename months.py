# Batch 12: month pages data (facts checked November 2026)
# Climate: Weather Atlas, Malé (monthly averages) — https://www.weather-atlas.com/en/maldives/male-climate
# Cross-check: WMO 1981–2010 normals for Hulhulé (Malé airport), NOAA NCEI: annual rainfall 1,973.5 mm, 142.5 rain days, 2,782 sunshine hours.
# Holidays: officeholidays.com Maldives 2027 (Islamic dates depend on moon sighting). Easter Sunday 2027 = 28 March; Chinese New Year 2027 = 6 February.
CLIM = [  # (avg high °C, avg low °C, rain mm, rain days ≥1 mm, sea °C)
 (30.0, 25.4, 75.2, 4.6, 28.3), (30.4, 25.6, 49.7, 3.5, 28.7), (31.2, 25.8, 72.8, 6.1, 29.1), (31.5, 26.4, 131.6, 9.1, 29.9),
 (31.0, 26.2, 215.7, 14.3, 29.6), (30.5, 25.8, 171.9, 12.9, 29.2), (30.4, 25.6, 147.2, 11.9, 29.0), (30.2, 25.5, 187.7, 12.8, 28.9),
 (30.0, 25.1, 242.8, 15.8, 28.9), (30.0, 25.2, 222.0, 14.6, 28.8), (30.1, 25.3, 201.0, 13.3, 28.8), (29.9, 25.1, 231.7, 11.8, 28.3)]
CLIM_SRC = ('<p class="srcs">Climate: monthly averages for Malé from <a href="https://www.weather-atlas.com/en/maldives/male-climate" rel="nofollow noopener" target="_blank">Weather Atlas</a>, '
            'cross-checked against the <a href="https://ncei.noaa.gov/pub/data/normals/WMO/1981-2010/RA-II/Maldives/43555_maldives_hulhule.pdf" rel="nofollow noopener" target="_blank">WMO 1981–2010 normals for Hulhulé</a> '
            '(about 1,974 mm of rain, 142 rain days and 2,782 hours of sunshine a year). Averages, not a forecast; the far north and south of the country can differ.</p>')
HOL_SRC = '<p class="srcs">Public holidays from <a href="https://www.officeholidays.com/countries/maldives/2027" rel="nofollow noopener" target="_blank">Office Holidays — Maldives 2027</a>. Islamic holidays depend on the moon sighting and can move by a day or two.</p>'
EVENTS = [
 [("1 Jan", "New Year's Day (public holiday)"), ("Early Jan", "Festive peak prices run until the first week of January, then ease slightly")],
 [("6 Feb", "Chinese New Year 2027 — a busy week with travellers from Asia"), ("~9 Feb", "Expected start of Ramadan 2027"), ("Mid-Feb", "European half-term holidays")],
 [("~9 Mar", "Eid al-Fitr, end of Ramadan (public holiday)"), ("28 Mar", "Easter Sunday 2027 — Easter school holidays begin around it")],
 [("Early Apr", "Easter school holidays in much of Europe"), ("Late Apr", "Prices fall as the season turns — a sweet spot")],
 [("1 May", "Workers' Day (public holiday)"), ("~15–16 May", "Hajj Day and Eid al-Adha (public holidays)")],
 [("~6 Jun", "Islamic New Year (public holiday)")],
 [("26 Jul", "Independence Day — the national holiday"), ("Mid-Jul", "European summer holidays begin")],
 [("~4 Aug", "Qaumee Dhuvas (National Day, public holiday)"), ("~15 Aug", "Prophet's Birthday (public holiday)"), ("All month", "European summer holidays")],
 [("~3 Sep", "The Day Maldives Embraced Islam (public holiday)"), ("All month", "After the summer holidays: often the quietest month")],
 [("Late Oct", "European autumn half-term holidays")],
 [("3 Nov", "Victory Day (public holiday)"), ("11 Nov", "Republic Day (public holiday)")],
 [("Mid-Dec", "Prices start to climb towards Christmas"), ("24 Dec–6 Jan", "Festive peak — the most expensive weeks; many resorts set minimum stays")],
]
# extra honest note per month (where averages differ from the folk wisdom)
NOTE = {
 11: "December is when the northeast monsoon takes over, but Malé still averages about 230 mm of rain this month while the new season settles in. Showers are usually short; for the driest weather, January to March is a safer bet.",
 3: "April is the hottest month and the sea peaks near 30 °C. Rain starts to return towards the end of the month as the monsoon turns.",
 4: "May is the changeover month and one of the wettest on average, with breezy days and choppier transfers. Prices drop sharply.",
 8: "September has the most rain on average (about 240 mm over roughly 16 days), but showers often come as short bursts between sunny spells.",
 1: "February is the driest month on average — about 50 mm of rain over three or four days.",
}
PACK = {
 "dry": ["Reef-safe high-factor sunscreen and a rash vest — the sun is fierce on calm, clear days", "Your own mask that fits: calm, clear water makes this the best snorkelling of the year", "Book transfers and villas early: peak months sell out"],
 "tr": ["A light rain jacket for passing showers", "Motion-sickness tablets if you are taking a long speedboat or seaplane ride", "Flexible plans: keep a buffer day before your flight home"],
 "wet": ["A light rain jacket or packable umbrella", "Something to do indoors: check the spa and gym before you book", "Leave a buffer before your flight home — windy days can delay seaplanes and boats", "A rash vest: UV is strong even through cloud"],
}
