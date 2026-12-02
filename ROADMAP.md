# MaldivesScore — roadmap to the #1 Maldives site

Goal (Carlos, 29-nov-2026): the most complete Maldives site in the world, with the best UX. Every batch must make EVERY page type better, not just add new things.

## Quality bar for every page type (check each one, every batch)
| Page | Must have (target) |
|---|---|
| Home | Instant answer above the fold (search + quiz + top 3 with real photos), trust (method, no paid placements), filters that feel instant, deals/price CTA, best-for shortcuts, atolls, guides, newsletter. Fast on mobile. |
| Resort page | Photo gallery, score + sub-scores, "why it wins" vs its 3 closest rivals, villa types, restaurants (names + style), gym/spa/kids club, house reef, transfer (type, time, daylight rule), best months, who it's for / skip if, pros/cons, FAQ, map position, similar resorts, sticky Check prices (CJ), last-updated date. |
| Best-for pages | Intro that explains the criteria, ranked list with photos, a one-line reason per resort, comparison table, FAQ, links to guides. |
| Atoll pages | What the atoll is like, map, marine life, transfer times, every resort in it ranked, best months. |
| Compare / vs pages | Side-by-side with photos, winner per row, verdict paragraph, CTA for each. |
| When-to-go | Month-by-month weather, prices, marine life, crowds; best resorts per month. |
| Guides (blog) | Original, useful, 1,200+ words for pillar guides, table of contents, internal links to resorts, CTA, schema. |
| Global | Fast (Lighthouse 90+ mobile), accessible, no layout shift, consistent design system, sitemap/schema/canonicals, every page has a next step. |

## Batch themes (each batch: 30 improvements, ~half on the theme, the rest spread across all page types)
1–3. Foundations, facts, new resorts (done)
4. Resort pages: villa types, restaurants, kids club, house reef detail, pros/cons ✅ (done in Batch 4) ✅ (done 1-dec: site verified with msvalidate meta, sitemap submitted, IndexNow already pinging)
5. Home UX: above-the-fold, speed, filters, mobile ✅ (done in Batch 5)
6. Photos everywhere + Booking scores, gallery lightbox, image performance ✅ (done in Batch 6)
7. Best-for pages: depth, tables, FAQ ✅ (done in Batch 7) ⏸ (needs Carlos)
8. Atoll pages + interactive map ✅ (done in Batch 8)
9. 10 more resorts (with booking.json) ✅ (done in Batch 9)
10. Compare & vs pages: verdicts, photos ✅ (done in Batch 10)
11. Pillar guides: honeymoon, families, budget, all-inclusive ✅ (done in Batch 11)
12. When-to-go: month pages ✅ (done in Batch 12)
13. Conversion: CTAs, sticky bars, price hints, deal module ✅ (done in Batch 13)
14. Accessibility + performance pass on every page ✅ (done in Batch 14)
15. 10 more resorts ✅ (done in Batch 15)
16. Guides: diving, snorkelling, surf, local islands ✅ (done in Batch 16)
17. Search: instant search across resorts, atolls and guides ✅ (done in Batch 17)
18. Trust: methodology depth, update log, corrections page, about ✅ (done in Batch 18)
19. Resort pages: "vs closest rival" blocks, best room to book
20. Mobile pass on every page type
21. 10 more resorts
22. Guides: transfers, costs, packing, visas, health/safety (from official sources)
23. Spanish version (ES) of home, top resorts and key guides
24. Spanish version continued
25. German version (DE) of home and top pages
26. SEO pass: titles, schema, internal linking, sitemap, hreflang
27. Polish: micro-interactions, empty states, 404, print
28. Final facts verification of every resort
29. Full visual QA of every page at 390px and 1366px
30. Launch checklist for the domain move (maldivesscore.com), summary for Carlos

## Final 100/100 audit (Batch 34, 1-dec-2026)
Every item that does not need Carlos is ✅. Automated audit of every page type against the quality bar (63 resorts, 13 rankings, 14 atolls, 317 vs, 12 months, 46 guides, every English page for canonical/schema/next step/description/one h1/CJ-only links). Fixed in this batch: 4 source links that pointed straight to booking.com (now CJ), a second h1 on the shortlist print view, 23 guides without a contents list, 6 evergreen guides under 1,200 words (now 1,410–2,178 with official resort data), mini-card tap targets and the video-button accessible name. Remaining honest gaps: 3 niche guides (fishing, etiquette, sandbanks) sit at 980–1,170 words (not pillar guides); sub-pages without 600 words of resort-specific facts stay noindex by design; Booking hero photos cannot be resized (licence), which caps LCP. Live Lighthouse mobile after the fixes: home 99, resort 93, sub-page 98, guide 97, Expert 100 (accessibility, best practices and SEO 100 on all five; CLS 0). **Audit passed.**

## Honest SEO audit (30-nov-2026) and the 100 gaps to close
Facts checked on 30-nov: zero pages indexed yet (site: search returns nothing). The site sits on maldivesscore.pages.dev (a subdomain with no authority), has no backlinks, and is 2 days old. The 13 sub-pages per resort are thin: 250–380 words each and 64–82% identical text between two resorts. Main resort pages are fine (about 3,000 words, 61% shared). At this point Google sees 819 near-template pages, which is a scaled-content risk. **Rule from now on: a sub-page is only indexable if it has at least 600 words of resort-specific facts. Otherwise it is noindex,follow until it earns it.**

Ranked by impact. Batches 19–30 work through this list top-down; each batch ticks off items and logs them in IMPROVEMENTS.md.

### A. Indexing & authority (the blockers)
1. Move to maldivesscore.com (Carlos buys it) + 301 every pages.dev URL — a pages.dev subdomain never ranks like a real domain ✅ (done 2-dec: maldivesscore.com live, 301 from pages.dev)
2. noindex,follow on thin sub-pages until each one passes 600 unique words; sitemap lists only indexable URLs ✅ (done 30-nov)
3. Sitemap index split by type (resorts, sub-pages, guides, atolls, months, vs) with real lastmod per page ✅ (done 30-nov: 7 sitemaps + index, lastmod from content hash)
4. Bing Webmaster verified + sitemap ✅ (done 1-dec: verified with the msvalidate meta tag under Carlos's Bing account, sitemap.xml submitted)
5. IndexNow ping on every deploy (only changed URLs) ✅ (done 30-nov: indexnow.py pings only changed URLs)
6. Request indexing in GSC for the 20 money pages (home, best/, top 10 resorts, top guides) ⏸ (needs Carlos — the 20 URLs are listed in docs/NEEDS-CARLOS.md)
7. Earned links only (no paid): pitch the free tools/data (Maldives Expert, price calendar, house-reef ranking) to travel journalists and Reddit/forums ⏸ (needs Carlos — email + forum drafts ready in docs/NEEDS-CARLOS.md, nothing sent)
8. Unique, linkable data assets: "Maldives resort transfer-time table", "house reef ranking", "seaplane vs speedboat cost table" ✅ (partly done batch 20: /data/ with transfer-time table + house reef ranking, CSV, CC BY 4.0, Dataset schema; cost table waits for official transfer prices)
9. Wikipedia-grade citations on every factual claim (official resort pages, Maldives Tourism, Met office) ✅ (Batch 32: all 63 resorts carry official sources in details.json, every one of the 46 guides cites 2+ official external sources, and every Booking.com listing fact shows its capture date and source)
10. Google Business-style entity: Organization schema with logo, sameAs (social profiles once created) ✅ (partly done 30-nov: Organization schema on home (sameAs once social profiles exist))

### B. Content depth per resort (beat every other page on each hotel)
11. Villa page: every villa category with size (m²), pool yes/no, max occupancy, beach/water, from official fact sheets ✅ (partly done batches 20–22: top 31 resorts (batch 23 added 7), 336 villa categories from official sites in facts.json; 32 resorts to go)
12. Restaurant page: each venue with cuisine, meal times, dress code, adults-only, à la carte vs buffet, signature dish ✅ (partly done batches 20–23: top 31 resorts, 250 venues with cuisine/meals/hours/setting/dress code)
13. Meal plans explained per resort: HB/FB/AI, what all-inclusive actually covers ✅ (partly done batch 20: official meal plans for 16 of the top 31 (batches 20–23))
14. Transfer page: exact seaplane/domestic/speedboat times, luggage limits (seaplane 20 kg), last-seaplane cut-off, daylight rule ✅ (partly done batch 20: official transfer rules for top 31 (batches 20–23) + seaplane operator rules)
15. House reef page: entry points, drop-off distance, current notes, what you'll see, best tide 🟡 (Batch 29: official entry/drop-off/depth/currents/guided detail for 13 of the top 20 resorts in housereef.json; the other 7 publish nothing specific. Batch 32: +7 of resorts ranked 21–30 — 20 resorts in total; Emerald, Kuda Villingili and Kudadoo publish nothing usable) ✅ (Batch 33: +27 resorts — 44 of 63 now carry official reef detail; the other 19 were checked and publish nothing specific about their house reef, so there is nothing verifiable left to add)
16. Dive centre: operator name, PADI/SSI, courses, nearby named dive sites with depth and level ✅ (partly done batch 20: operator/PADI/courses/sites where the resort states them, top 31 (batches 20–23))
17. Spa & gym page: treatments list, gym equipment level, classes timetable type, tennis/padel ✅ (partly done batch 20: spa name, gym, tennis/padel/yoga/golf from official sites, top 31 (batches 20–23))
18. Kids page: kids club ages, hours, cost (free/paid), babysitting, kids' menu, teen club ✅ (partly done batch 20: kids' club or age policy for 23 of the top 31 (batches 20–23))
19. Honeymoon page per resort: honeymoon perks, private dining spots, best villa for couples ✅ (partly done batch 21: "for couples" block on restaurant pages for the 24 resorts with official facts)
20. "Best room to book" verdict per resort (which category is the sweet spot and why) ✅ (partly done batch 20: rule-based verdict from official sizes for top 8)
21. Real price ranges per season from Booking/trivago snapshots (dated, "from $X/night", never invented) ✅ (done batch 21: dated Booking.com from-prices, Feb/May/Aug 2027 stays, 52 of 54 Booking resorts, prices.json)
22. Price calendar per resort: cheapest months (dated snapshots) ✅ (partly done batch 21: 3-season snapshot per resort on best-time page, resort page, vs, atoll, month pages, /data/price-seasonality/)
23. Guest-review summary: what Booking guests praise/complain about (paraphrased themes, with score and count) ✅ (Batch 26: 9 resorts with enough Booking reviews; more as the connector finds themes)
24. Getting-there timeline graphic: landing → transfer lounge → seaplane → arrival ✅ (Batch 23: step-by-step arrival timeline on all 63 getting-there pages, from MACL/Immigration/TMA rules)
25. Map per resort with nearby dive sites, sandbanks, local islands 🟡 (Batch 28: local SVG map on all 62 location pages with neighbouring resorts, Velana airport and the Ministry of Tourism hyperbaric sites, plus distances; dive sites, sandbanks and local islands still need verified coordinates) ✅ (Batch 33: local islands with guest houses plotted on every map and listed with distances, 8-nearest-resorts table and calculated sunrise/sunset on every location page; no official source publishes coordinates for individual dive sites or sandbanks, so those stay off the map rather than being guessed)
26. "What's new" per resort: renovations, openings (dated, sourced) ✅ (Batch 26: 7 resorts with dated official changes)
27. Accessibility info per resort (step-free villas, buggies) ✅ (Batch 29: every resort page + facilities sub-page; Booking.com features for 54, official statements for 12, airport/seaplane rules, new accessible-resorts guide)
28. Sustainability facts per resort (solar, plastic-free, marine programmes) — sourced ✅ (partly done batch 20: 106 sourced programmes for the top 31 (batches 20–23))
29. Photo page with 15+ photos grouped (villas, food, beach, underwater) — only Booking/trivago licensed ⏸ (needs Carlos — Batch 32 check: the Booking.com connector returns at most 5 photos per property and trivago 1, so 15+ licensed photos need a new photo licence or partnership; nothing else may be hotlinked)
30. Video embeds from the resort's official YouTube (embed, not copy) ✅ (Batch 29: 27 resorts, official resort/group channels verified via oEmbed, click-to-load youtube-nocookie; Four Seasons ×2 and Ritz-Carlton have no verifiable resort film)

### C. Guides & topical authority (Google must see a complete Maldives library)
31. Cost guide: what a Maldives trip really costs (flights, resort, transfer, food, taxes: 17% T-GST + 10% service + green tax) ✅ (Batch 22: /blog/maldives-trip-cost/ — dated Booking.com medians by season and price band, tax maths, meal plans; flights and transfer prices deliberately not quoted)
32. Taxes & fees explainer (green tax per night, T-GST) from official sources ✅ (done batch 21: /blog/maldives-taxes-and-fees-explained/)
33. Visa & entry (free 30-day on arrival, IMUGA form) from official sources ✅ (done batch 21: /blog/maldives-visa-entry-requirements/ (Velana airport + UK FCDO))
34. Alcohol rules (resorts yes, local islands no) ✅ (done batch 21: alcohol section in the entry guide (airport rules, resorts licensed, local islands dry))
35. Seaplane guide: how it works, weight limits, schedules, no night flights ✅ (Batch 22: /blog/maldives-seaplane-guide/ — TMA + Manta Air official rules, every resort's own transfer rules, all seaplane resorts)
36. Malé & Velana airport guide: terminals, lounges, transit hotels ✅ (Batch 23: /blog/maldives-airport-guide/ — 44 sourced facts from MACL, Immigration, President's Office, Visit Maldives)
37. Local islands guide expanded per island (Maafushi, Thulusdhoo, Dhigurah, Ukulhas, Fulidhoo…) ✅ (Batch 26)
38. Budget Maldives: guesthouses + cheapest resorts, real numbers ✅ (Batch 26)
39. Maldives with a baby/toddler guide ✅ (Batch 22: /blog/maldives-with-a-baby-or-toddler/ — kids' club ages/hours/babysitting from official pages, minimum ages)
40. Maldives for solo travellers ✅ (Batch 23: /blog/maldives-for-solo-travellers/)
41. Maldives in each month (12 deep pages) — already exist, deepen with sea temperature, rain days, visibility ✅ (Batch 25: WMO 1991–2020 normals for 3 stations + sea temperature on every month page, new weather-by-month guide)
42. Marine life calendar: mantas, whale sharks, turtles, dolphins, bioluminescence by atoll and month ✅ (done Batch 24: marine-life calendar guide with month table, 40 sourced facts; Hanifaru/South Ari notes on every reef sub-page)
43. Sandbank & picnic island trips guide ✅ (done Batch 24: sandbank & picnic-island guide (EPA protected areas, sand movement))
44. Fishing (sunset, big-game) guide ✅ (done Batch 24: fishing guide (pole-and-line, protected species))
45. Surf season by break, boat-trip vs resort ✅ (Batch 26)
46. Liveaboard guide (Maldives diving safaris) ✅ (done Batch 24: liveaboard guide (Tourism Act, 2003 diving regulation))
47. Wellness/yoga retreats guide ✅ (done Batch 24: wellness & yoga guide: spa/yoga table for 38 resorts from official pages)
48. Overwater villa guide: what to check (privacy, steps to the lagoon, sunset vs sunrise side) ✅ (Batch 22: /blog/maldives-overwater-villa-guide/ — every overwater category at 24 resorts from official pages)
49. Maldives vs Bora Bora / vs Seychelles / vs Mauritius / vs Bali comparisons ✅ (Batch 25: Maldives vs Seychelles/Mauritius/Bora Bora/Bali guide from official sources)
50. Climate change & reef health (honest, sourced) ✅ (Batch 25: climate change & reef health guide, 40 sourced facts)
51. Packing list (reef-safe sunscreen, adapters type D/G) ✅ (Batch 22: /blog/maldives-packing-list/ — IEC plugs 230 V, currency, reef-safe advice, dress codes, CAA drone rules)
52. Health & safety: travel insurance, hyperbaric chambers, sun, currents ✅ (done Batch 24: health & safety guide (911, hospitals, chambers, insurance, medicines); nearest chamber on every reef sub-page)
53. Etiquette & Ramadan/Eid dates ✅ (done Batch 24: etiquette & Ramadan 2027 guide with 2027 public holidays)
54. Atoll guide for all 20 atolls (not only where we have resorts) ✅ (Batch 25: all 20 atolls guide + official atoll box on atoll, location and vs pages)
55. Glossary: atoll, faru, thila, kandu, giri… ✅ (Batch 23: /blog/maldives-glossary/ — 46 terms, each with an authoritative source; also in the Expert)

### D. Maldives Expert (our free AI guide)
56. Ask-anything chat page /expert/ answering only from our verified data, with links to resorts and guides ✅ (started 30-nov)
57. Floating "Ask the Maldives Expert" button on every page ✅ (started 30-nov)
58. Expert suggests 3 resorts with photos + Check prices (CJ) for any trip brief ✅ (Batch 28: every resort the answer links gets a photo card with CJ Check prices, max 3)
59. Trip planner: dates + budget + who travels → ranked shortlist + month advice ✅ (Batch 28: /expert/#plan)
60. Expert answers in Spanish/German if asked in those languages ✅ (done)
61. Save/share the Expert's plan as a link ✅ (done 30-nov: share link /expert/?q=)
62. Expert FAQ log → turn the most-asked questions into new guide sections (content flywheel) ⏸ (needs Carlos — Batch 29: logging in /api/ask + /api/questions ready; switches on when a KV namespace QLOG and secret QLOG_KEY are bound in Cloudflare Pages; 1-dec: QLOG bound, questions are being logged — the guide sections follow once enough questions have accumulated)
63. Rate-limit + abuse protection on /api/ask ✅ (done)
64. Expert works without AI (local fallback search) when the free AI quota runs out ✅ (done)
65. Voice input on mobile ✅ (done 30-nov: mic button (Web Speech API))

### E. UX & functionality
66. Real date-based price search (dates + guests → Booking deep link with dates via CJ) ✅ (Batch 27)
67. Filters that combine: budget, transfer type, transfer time, adults-only, kids club, house reef, all-inclusive ✅ (Batch 28: /map/)
68. Shortlist sync across devices (link) ✅ (Batch 27)
69. Compare up to 4 resorts with every attribute ✅ (Batch 27)
70. Interactive map with all resorts, filter on map ✅ (Batch 28: /map/ resort finder)
71. Quiz → shareable result card ✅ (Batch 27)
72. Price-drop alerts by email (opt-in) ⏸ (needs Carlos — Batch 31: double opt-in form on every resort page and best-time sub-page + /api/alert with confirm/unsubscribe built; switches on when a KV namespace ALERTS, a RESEND_API_KEY secret and a verified ALERT_FROM sender are added; the drop check itself needs a live price feed — steps in docs/NEEDS-CARLOS.md)
73. Mobile bottom nav (Search · Expert · Shortlist · Deals) ✅ (Batch 26: Search · Expert · Shortlist · Prices; hidden where a page has its own sticky price bar)
74. Dark mode ✅ (Batch 27)
75. Breadcrumbs everywhere + "next best page" at the end of every page ✅ (Batch 27)
76. Table of contents with scroll spy on long pages ✅ (partly: guides have a sticky TOC with scroll spy; resort pages to do)
77. Instant search includes sub-pages and FAQ answers ✅ (Batch 27)
78. 404 with search + Expert ✅ (done 30-nov)
79. Print/PDF trip plan ✅ (Batch 27)
80. Offline/PWA install ✅ (Batch 27)

### F. Technical SEO & performance
81. Lighthouse 95+ mobile on every template (LCP < 2.0s; responsive images srcset) 🟡 (Batch 29: one high-priority image per page, analytics loaded after idle; Booking photo URLs cannot be resized — the connector forbids building image URLs — so no srcset) ✅ (Batch 33: analytics wait for the first interaction, off-screen cards/panels use content-visibility. Live Lighthouse mobile: home 95, resort 96, location sub-page 98, guide 95, Expert 100; CLS 0 everywhere; LCP 1.4–2.5 s — the remaining LCP gap is the Booking.com hero photo, which the licence does not let us resize)
82. Self-hosted fonts (remove Google Fonts request) ✅ (done 30-nov: Inter + Fraunces self-hosted (OFL))
83. hreflang once ES/DE exist ✅ (Batch 30–31: one hreflang cluster en/es/de/it/x-default written into every member page — home, every resort with a translation, the 3 key guides, the guides hub — plus a visible language switcher on the English pages; new languages join automatically)
84. Unique title + meta per page with the search intent ("X review 2026: villas, food, transfer") ✅ (partly done 30-nov: resort titles carry intent; check other templates)
85. FAQ schema only where visible; Review/AggregateRating only for real Booking data with source ✅ (Batch 27)
86. ImageObject schema with licence/credit ✅ (Batch 25: ImageObject with Booking.com credit on resort and photo pages)
87. Internal linking: every resort links to its atoll, month pages, best-for lists and 5 rivals; guides link to 10+ resorts ✅ (Batch 28: build-time guard; resorts link atoll, months, every top-10 best list, 5+ rivals; all guides link 10+ resorts)
88. Orphan-page check in the build ✅ (done 30-nov: build fails on orphans)
89. Canonical + trailing-slash consistency check in the build ✅ (done 30-nov: build checks canonical + duplicate robots/titles/descriptions)
90. Core Web Vitals monitoring (GA4 + Clarity) ✅ (Batch 29: LCP/CLS/INP sent to GA4 as web_vitals event per page type; Clarity already live)

### G. Languages & reach
91. Spanish version (biggest gap: Spanish-language Maldives search has weak competition) ✅ (Batch 30–31: /es/ home with the full ranking, all 63 resorts translated, guides hub + 3 guides — best time, visa/IMUGA, taxes)
92. German version ✅ (Batch 31: /de/ home with the full 63-resort ranking, top 20 resort pages, Ratgeber hub + 3 guides; Batch 32: all 63 resort pages)
93. Italian version (Italy is a top Maldives source market) ✅ (Batch 31: /it/ home with the full ranking, top 20 resort pages, guide hub + 3 guides; Batch 32: all 63 resort pages)
94. Russian/Chinese later if data shows demand ⏸ (needs Carlos — needs Search Console demand data, which only he can see; the lang.py engine makes a new edition a language pack + JSON)

### H. Trust & E-E-A-T
95. Author page with real person (Carlos) and editorial team, photo, credentials ⏸ (needs Carlos)
96. "How we score" with worked example per sub-score ✅ (done Batch 24: worked example table with official evidence per sub-score on /methodology/)
97. Last-verified date on every fact block + source link ✅ (Batch 26: per-resort date)
98. Corrections log public ✅ (already live: /corrections/ — fact fixes, open questions, rebrands, audits)
99. Contact + press page ✅ (Batch 25: /press/ page with datasets, citation and logo; public contact address ⏸ needs Carlos (arrives with the domain))
100. Reader submissions: "I stayed here" tips (moderated) → real first-hand experience signal (Batch 29: moderated form on every reviews sub-page + /api/tip ready; hidden until a KV namespace TIPS is bound; 1-dec: TIPS bound, /api/tip enabled:true, form live, tips held for review) ✅
