# MaldivesScore — improvement log
Plan: 30 batches × 30 improvements, one batch every 30 min. Each batch appends its list here.

## Batch 0 — v1 (2026-11-29)
- 34 resorts scored on 7 weighted criteria; home with filters, sort, search, quiz, compare tray
- Resort pages with score ring, sub-scores, gym, dining, transfer, FAQ + JSON-LD
- 9 "Best for…" pages, compare page, 6 guides, methodology, about, 404, sitemap, robots

## Batch 1 — 2026-11-29
- Fact fix: Soneva Jani seaplane corrected from ~70 to 40 min (official Soneva page); domestic-flight alternative noted
- Fact fix: Kuramathi transfer is a 20-min seaplane (speedboat ~90 min), no longer shown as "seaplane/speedboat 20 min"
- Fact fix: Kudadoo Private Island is no longer adults-only — flag, tags and "skip if" copy corrected
- New resort: Milaidhoo Maldives (Baa, 35-min seaplane, children 8+, Milaidhoo Caves house reef) — verified
- New resort: Niva Kurumba Maldives (North Malé, 10-min speedboat, first resort 1972, 7 restaurants, kids' club) — verified
- New resort: Niva Velassaru Maldives (South Malé, 25–30 min speedboat, 5 restaurants, over-water spa, no kids' club) — verified
- New resort: LUX* South Ari Atoll (25-min seaplane, 8 restaurants/5 bars, PLAY kids' club 3–11, 193 villas) — verified
- "Good to know" verified-facts panel on resort pages (new `extra` field in data.py)
- Favourites: ♥ on every card and resort page, saved in the browser, plus a "♥ Saved" filter chip
- Atoll filter dropdown on the ranking
- Price-tier filter dropdown ($$$ / $$$$ / $$$$$)
- Max-transfer-time filter (≤20 / ≤30 / ≤45 min)
- "Clear N filters" button with active-filter count; all filters persist in shareable URLs
- Quiz results banner with top pick + "Start over"; quiz from non-home pages now redirects to results
- Quiz accessibility: role=dialog, aria-modal, Esc closes, focus moves in and is trapped, focus returns to opener
- Share button on resort pages (Web Share API, copy-link fallback)
- Back-to-top button
- Mobile sticky "Check prices" bar on resort pages
- Resort pages: "vs the Maldives average" table per criterion + prev/next ranking navigation + head-to-head links
- New /atolls/ hub with schematic interactive atoll map (resort counts, airport marker)
- 12 new atoll landing pages (/atolls/<atoll>/) with ItemList schema
- ~60 new resort-vs-resort SEO pages (/vs/a-vs-b/) with verdict, FAQ schema and compare-tool link, plus /vs/ index
- New month-by-month planner (/when-to-go/) with interactive month picker, season table, manta/surf/whale-shark picks, FAQ schema
- New guide: The Maldives atolls explained
- New guide: Adults-only & couples resorts (honest shortlist)
- New guide: The Maldives with kids
- Blog: auto table of contents, anchor headings and reading time; Article schema with publisher/dates
- SEO: BreadcrumbList JSON-LD on resort, best-for, blog, atoll, vs and planner pages; editorial Review rating on Hotel schema; sitemap lastmod/priority; new hubs in nav/footer
- Accessibility: skip link, focus-visible outlines, chips are real buttons with aria-pressed, burger aria-expanded, labelled compare selects, reduced-motion support, print styles
- Performance/mobile: cache-busted assets (?v=hash) with 1-year immutable caching + security headers; fixed 390px horizontal overflow (footer grid) and stacked compare pickers on mobile

## Batch 2 — 2026-11-29
- Fact fix: Gili Lankanfushi transfer corrected from 20 to ~30 min speedboat (official FAQ); OZEN RESERVE Bolifushi from 15 to ~35 min; Coco Bodu Hithi from 40 to ~35 min (official factsheet)
- Fact fix: One&Only Reethi Rah now shown as a shared-yacht transfer of ~45 min (official wording); age policies added for Baros (children 8+, no kids' club) and Hurawalhi (adults-only 15+); Patina, Velaa, St. Regis Vommuli and Conrad transfers re-verified
- New resort: Constance Halaveli (North Ari, ~25-min seaplane, 86 villas all with plunge pools, 4 restaurants, kids' club 4–11) — verified
- New resort: Constance Moofushi (South Ari, ~25-min seaplane, premium all-inclusive, house reef, no kids' club) — verified
- New resort: The Nautilus Maldives (Baa, 30–35 min seaplane, 26 pool houses, "unscripted" no-schedule concept, 5 dining venues) — verified
- New resort: Raffles Maldives Meradhoo (Gaafu Alifu, domestic flight + 15-min speedboat, 38 pool villas on two islands) — verified; new Gaafu Alifu atoll page + map dot
- New resort: Emerald Maldives Resort & Spa (Raa, ~40-min seaplane, all-inclusive, 120 villas, 1,500 m² kids' club) — verified
- "Rank by what matters to you": 7 weight sliders re-sort the ranking live, show "You: NN" on every card, add a "Your weights" sort and persist in the URL (?w=)
- Score-profile radar chart on every resort page (resort vs Maldives average)
- Radar chart on the compare page overlaying up to three resorts, with colour legend
- "Copy link to this comparison" button on the compare page
- Recently viewed resorts strip on the ranking (stored in the browser)
- Keyboard shortcut: "/" jumps to resort search
- Guides index: category filter chips (Planning, Money, …) and richer meta description
- New guide: Maldives meal plans explained (B&B vs half board vs full board vs all-inclusive)
- New guide: Maldives honeymoon guide
- New guide: How to choose a Maldives resort — a 10-point checklist
- Best-for pages: "Quick answer" intro, ItemList + FAQPage schema, FAQ block and cross-links to every other ranking
- Home: FAQ section with FAQPage schema + WebSite/SearchAction schema
- Atoll pages: stats strip (resorts, average score, fastest transfer, top score) + FAQ with schema
- Resort pages: atoll-specific "best months" (Baa mantas, South Ari whale sharks, surf atolls) instead of one generic line
- Resort pages: "Facts last checked <month>" trust line; detail transfer copy now correct for yacht transfers
- SEO: canonical URLs, sitemap, robots and schema now use the live https://maldivesscore.pages.dev instead of an unowned .com domain
- SEO/social: branded 1200×630 Open Graph image + og:image/twitter:image/og:site_name on every page
- RSS feed for guides (/blog/feed.xml) with autodiscovery link
- Web app manifest + 180/512 px app icons (add to home screen)
- Accessibility: every score ring now has role="img" and an aria-label ("Score 92 out of 100"); radar charts have descriptive labels; weight sliders labelled
- Performance: content-visibility:auto on resort cards for faster rendering of the long ranking
- Mobile: filter chips become a single swipeable row at ≤700px; fixed "Clear 0 filters" button showing when hidden ([hidden] now always wins)
- 404 page: search box, top-3 resorts and noindex

## Real photos + Booking.com affiliate (2026-11-29, by Carlos's request)
- 35 resorts matched to their Booking.com hotel pages; 5 real photos each (cards, podium, hero, resort gallery)
- All "Check prices" buttons now CJ affiliate links (PID 101900239, Booking.com AID 17288959, sid per placement)
- Booking.com guest score + review count badge on resort pages; "Photos: Booking.com" credit

## Batch 4 — 2026-11-29
Theme: resort pages (villa types, restaurants, kids' club, house reef, pros/cons). Audit (1366 + 390 px, every page type) found: resort pages lacked villa/restaurant/kids/reef detail and a rival block; gallery had no lightbox; best-for and atoll pages had no comparison table; compare/vs pages had no photos or per-resort CTAs; month planner had no resort picks; guide cards used illustrations; methodology was thin.
New verified data file `details.json` (43 resorts, researched from official sites/factsheets + reputable press, sources stored per resort; unverifiable items left out).
- Resort pages: villa types panel with official category names and total villa count (43 resorts)
- Resort pages: restaurants & bars table with venue names and style (≈250 venues listed by name)
- Resort pages: house reef & snorkelling panel with the verified reef description (or an honest "not confirmed")
- Resort pages: families & kids panel with kids' club name and ages, family score and links to the family ranking/guide
- Resort pages: spa, gym & wellness panel naming the spa and facilities, merged with transfer info
- Resort pages: verified pros & cons block (green/red) for every resort
- Resort pages: "vs its closest rival" block — nearest score profile within one price tier, per-criterion winners, restaurants/kids/transfer rows, verdict, photo mini-cards with CJ Check prices, links to vs page and compare tool
- Resort pages: 15 new rival vs pages generated so every rival block links to a full head-to-head (189 → 206 pages)
- Resort pages: sticky in-page section nav (Overview, Pros & cons, Villas, Dining, House reef, Families, Spa & gym, vs rival, FAQ) with active-section highlighting
- Resort pages: "at a glance" strip (villas, restaurants & bars, kids' club, transfer time)
- Resort pages: full-screen photo lightbox (click/Enter, arrows, swipe, Esc, focus trap, counter + Booking.com credit)
- Resort pages: desktop floating price bar after the hero; mobile/desktop bar now shows the Booking.com guest score next to the MaldivesScore
- Resort pages: FAQ expanded with villa types, number of restaurants, kids' club, house reef and closest alternative (FAQPage schema)
- Resort pages: Hotel schema enriched with numberOfRooms, Booking.com images and amenityFeature (kids' club, restaurant, spa, house reef)
- Resort pages: "Facts checked against" source line per resort
- All listing pages (home, best-for, atolls, similar resorts): cards show "🍽️ N restaurants & bars" and a "🧒 Kids' club" badge
- Home ranking: new "🧒 Kids' club" filter chip (instant, URL-persisted like the other chips)
- Home search: now matches restaurant names, villa categories and kids' club names (e.g. "ithaa" finds Conrad's undersea restaurant)
- Best-for pages: "At a glance" comparison table (rank, score, the criterion that matters for the trip, transfer, price, CJ Prices button)
- Best-for pages: a verified one-line reason per resort (kids' club for families, house reef for snorkelling, venues for food, spa for wellness, villas for honeymoon) + "Read next" pillar guide link
- Atoll pages: "Planning a stay" panel (best months, transfer types and time range, confirmed house reefs, kids' clubs, price levels) + new kids' club FAQ (schema)
- Atoll pages: ranked table of every resort in the atoll with CTA
- vs pages: Booking.com photos on both resort cards, Check prices row for each resort, and new villa types / restaurants / kids' club / house reef rows
- vs pages: side-by-side pros and cons + links to both full reviews
- Compare tool: photos and a Check prices button in each column, plus villa types, restaurants, kids' club and house reef rows
- Compare tool: automatic verdict panel (highest score + each resort's outright wins and who it's for)
- When-to-go: "Where to stay in <month>" — three resort picks per month (mantas, whale sharks, value, surf, short transfer) with photos and CTAs, no duplicates
- Guides: real Booking.com cover photos on guide cards (unique per guide) and a "Resorts in this guide" strip with photos and CTAs at the end of every guide
- New pillar guide: Maldives kids' clubs compared (~1,150 words, table of every verified club, adults-only list, checklist)
- New pillar guide: Maldives villa types explained (~1,600 words, water vs beach vs pool vs residence, every resort's villa line-up table)
- Methodology: score bands with resort counts, "Where our facts come from" (data coverage counts), "Our score vs guest scores"; mobile fixes (grid min-width overflow on resort pages, compact rank tables at 390 px)

## Batch 5 — 2026-11-29
Theme: home UX (above-the-fold, speed, filters, mobile). Audit (1366 + 390 px, every page type) found: home top 3 sat below the fold, search had no suggestions, the toolbar was crowded on mobile and scrolled away, no atolls or month module on home, best-for shortcuts used illustrations; resort hero had no price CTA; best-for/atoll/guide heroes had no photo; atoll pages lacked marine life; when-to-go lacked marine life and crowds; compare had no ready-made match-ups; vs pages had no quick verdict; blog index had no search; methodology had no worked example.
Home (theme):
- Hero: "Top 3 right now" strip with Booking.com photos, scores and CJ Check prices, now visible above the fold (swipeable on mobile); tighter hero
- Hero search: instant suggestions (resorts with photo + score, atolls, rankings, guides, planner) with full keyboard support (↑ ↓ Enter Esc) and ARIA combobox; index in /assets/search.json loaded on focus
- Hero intent shortcuts (Honeymoon, Families, Snorkelling, Value, No seaplane, All-inclusive) that filter the ranking instantly
- Ranking toolbar is now sticky under the header while scrolling (count, search, filters, sort, view)
- Mobile: atoll/price/transfer/sort move into a bottom-sheet "Filters & sort" with a live "Show N resorts" button
- Active-filter pills under the toolbar, each removable with one tap
- Live match counts on every filter chip; chips that would give zero results are dimmed and disabled
- Card ↔ compact list view toggle (remembered in the browser)
- Booking.com guest score badge on every resort card + new "Booking.com guest score" sort
- Default view shows the top 12 with "Show all 43 resorts" (lighter first screen on mobile); filters/sorts always show every match
- Smart empty state: suggests which single filter to remove and how many resorts that would show
- "Going in <month>?" module with this month's three picks, season/price/crowds and CTAs
- Best-for shortcuts now use the #1 resort's real photo and name its top pick
- New atolls module on home: map + atoll chips with resort counts and top score
- Trust strip (no paid placements, facts checked, guest scores separate, update date) and a newsletter band
- Mobile header "✨ Quiz" button (quiz was hidden on phones)
- Speed: LCP image preloaded with fetchpriority=high, width/height on all images (no layout shift), Google Fonts loaded non-blocking on every page
Other page types:
- Resort pages: Check prices (with guest score) and "⚖️ Compare" buttons in the hero, above the fold
- Resort pages: mobile gallery photo counter ("1 / 5 · swipe") and desktop "All 5 photos" button opening the lightbox
- Resort pages: new "📍 Where it is" panel — atoll map with the resort highlighted, transfer details and the other resorts in the same atoll
- Best-for pages: photo hero (the #1 resort's Booking.com photo) with credit
- Best-for pages: "How we rank this list" panel showing exactly which sub-scores are weighted and how
- Best-for index: real photos and the top 3 of every ranking
- Atoll pages: photo hero + jump-to-ranking button; new "🐢 Marine life & diving" panel (Hanifaru Bay, Fish Head, Manta Point, Kandooma Thila, Hammerhead Point…) checked against PADI and SSI, honest note where unverified
- Atolls index: photo cards with resort count, fastest transfer and top resort
- Compare: "Popular head-to-heads" grid with photos of both resorts + "Compare my saved resorts" button
- vs pages: "Quick verdict" box (overall, couples, families, snorkelling, food, value, quicker transfer)
- When-to-go: crowds and "marine life & sea" columns (sourced), month detail shows both, deep links (?m=6) used by the home month module
- Guides: photo hero with description + reading-progress bar
- Blog index: instant guide search with live count, read time on every guide card
- Methodology: worked example (the #1 resort's full score calculation) and a score-distribution histogram

## Batch 6 — 2026-11-29
Theme: photos everywhere + Booking.com guest scores, gallery lightbox, image performance. Audit (1366 + 390 px, every page type) found: lightbox only on resort galleries; no way to see photos from a card; compare, vs index, blog index, methodology, when-to-go, atolls/best indexes and 404 had plain heroes; guest scores from tiny samples (2–15 reviews) looked as solid as 1,000-review scores; no guest-score context anywhere; vs pages had text-only heroes; atoll pages had one photo; social shares all used the same og image; most guides were 120–600 words; methodology didn't show how our score relates to guest scores; vs cards overflowed at 390 px on long names.
Theme (photos, guest scores, lightbox, image performance):
- One shared lightbox for every photo set on the site: thumbnail strip, caption, counter, "Check prices" (CJ) and "Full review" buttons, loading spinner, preloading of the next/previous photo, swipe, arrows, Esc and focus trap
- "📷 5" photo button on every resort card (home, best-for, atolls, similar resorts) opens that resort's Booking.com photos in the lightbox; photos load on demand from a new /assets/photos.json (prefetched on hover)
- Resort galleries open in the new lightbox with a CJ Check prices button; resorts not on Booking.com now show a clearly labelled illustration, an explanation (we never borrow photos) and a search link
- Small-sample flag: Booking.com guest scores from fewer than 20 reviews are marked everywhere (card badge, gallery badge, mobile price bar, ranking tables, compare tool, vs pages)
- Resort pages: new "Guest score in context" panel — score bar vs the average of the 35 resorts we track, position among them, review count, small-sample warning, and how it relates to our editorial rank
- New ranking: /best/guest-favourites/ — highest Booking.com guest scores with at least 30 reviews, with its own "how we rank", table, FAQ and schema
- Home: "What guests rate highest" module (top 6 guest favourites with photos, review counts and our score side by side; swipeable on mobile)
- Ranking tables on best-for and atoll pages: new "Guests" column with small-sample asterisk and a legend
- Compare tool: Booking.com guest score row (score, review count, small-sample flag)
- vs pages: split photo hero with both resorts, "Booking.com guests" row in the table, and a "Photos side by side" section that opens in the lightbox
- Atoll pages: "Photo tour" grid of every resort's photos in the atoll, opening a single lightbox across all of them (lighter on mobile)
- Photo heroes on compare, best-for index, atolls index, vs index, blog index, when-to-go, methodology, about and 404 (each a different resort, credited)
- vs index: "Most-compared match-ups" photo cards and an instant filter over all head-to-heads
- Methodology: scatter chart of MaldivesScore vs Booking.com guest score for 35 resorts (dot size = reviews, small samples hollow), correlation, and the biggest disagreements both ways; new "Photos" policy section
- Image performance: preconnect to the Booking.com image host on every page, LCP photo preloaded with fetchpriority=high on resort, best-for, atoll and guide pages, decoding=async on galleries, soft skeleton background while photos load, and a clean placeholder if a remote photo ever fails
- Per-page social images: og:image/twitter:image now use the page's own Booking.com photo on resort, best-for, atoll, vs, guide and when-to-go pages; image sitemap entries (image:image) for every resort photo
- Blog index: featured "Start here" guide with a large photo; when-to-go season blocks (mantas, surf, whale sharks) now use photo mini-cards with CJ Check prices
Other page types:
- Resort pages: "Is it right for you?" quick-fit chips (couples, families, snorkellers, food, fitness, late arrivals, value, surf) from sub-scores and verified facts
- Resort pages: "Where it ranks" — the resort's position in every trip-type ranking it appears in, linked
- Resort pages: 12-month "Best months to go" strip (dry/transition/wet, lower-price months, Baa manta season, South Ari whale sharks, surf season) linking to each month in the planner; section nav gains "Right for you?" and "Guest score"
- Best-for pages: five new data-driven FAQs (most affordable pick, shortest transfer, adults-only, kids' clubs, what guests say) in FAQPage schema
- Best-for pages: "Best pick at every budget" ($$$ / $$$$ / $$$$$) with photo mini-cards and CJ buttons
- Atoll pages: transfer-time chart for every resort in the atoll, quickest first
- vs pages: on-page FAQ (overall, transfer, couples, families, snorkelling, guest scores) and "Also compared" photo cards linking the other head-to-heads of either resort
- When-to-go: colour-coded year strip (season colour + price level on every month button) with legend
- Guides: Maldives honeymoon guide rewritten as a 1,300+ word pillar (10 sections, live resort picks for privacy/food/reef/no-seaplane/value, budget and checklist)
- Guides: best time to visit rewritten as a ~1,200 word pillar (monsoons explained, all 12 months, best month by priority, green-season tips, Ramadan note, quick answers)
- Methodology: public update log generated from this file
- Home FAQ: "Which resorts do guests rate highest?" and "Why is your score different from Booking.com's?" (FAQPage schema)
- Compare (mobile): sticky first column so labels stay visible while scrolling across resorts; vs pages: fixed horizontal overflow on long resort names at 390 px

## Batch 7 — 2026-11-29
Theme: best-for pages — depth, tables, FAQ. Audit (1366 + 390 px, every page type) found: best-for pages stopped at 8 resorts with no podium, no editorial criteria, no way to sort or filter the table, no month or map context, and "required" lists (surf, all-inclusive, no-seaplane) were padded with resorts that don't meet the requirement; no overwater, diving or ultra-luxury rankings; resort heroes didn't show ranking wins; atoll pages lacked "best in this atoll for…"; compare had no quick presets; vs pages didn't show trip-type placings; when-to-go had no trip-type timing; the Maldives-with-kids guide was only ~330 words; guides didn't link to rankings; methodology didn't explain the list weightings.
Theme (best-for pages):
- New ranking: /best/overwater/ — only resorts with verified water-villa categories qualify; villas ×2, service ×1
- New ranking: /best/diving/ — reef ×3 plus dive/marine-life focus and Baa (mantas) / South Ari (whale sharks) bonuses
- New ranking: /best/ultra-luxury/ — $$$$$ resorts only, ranked on villas, service and dining
- Strict qualification: surf, all-inclusive, no-seaplane, overwater, ultra-luxury and guest-favourites lists now only include resorts that meet the requirement (surf is an honest 3, not 3 + 5 fillers), with "N of 43 qualify" shown
- Rankings extended from top 8 to top 10, plus "Honourable mentions" #11–15
- Top-3 photo podium with medal, score, guest score, one-line reason and CJ Check prices (stacked rows on mobile)
- "What makes a great … resort?" editorial criteria panel for all 13 rankings, next to "How we rank this list"
- "The key score, compared" bar chart: the list's focus sub-score vs overall score for the top 6
- Sortable comparison table (rank, score, guests, focus score, transfer, price) with aria-sort and keyboard-focusable headers — on best-for and atoll pages
- Instant filters on every best-for page (price level, ≤30 min transfer, kids' club, no seaplane) filtering both the table and the reviews, with a live count
- 2 trip-specific FAQs per ranking (e.g. water-villa safety for kids, manta season, surf season, dining at other resorts) + a "when to go" FAQ, all in FAQPage schema
- "Best time to go" panel per ranking with month chips deep-linking into the planner
- "Where they are" atoll map highlighting every atoll in the top 10, with counts and links
- Trust strip (updated date, how many resorts qualify, 0 paid placements, link to method) and "Compare the top 3 side by side" button
- Sticky "#1 for … — Check prices" bar (CJ) on best-for pages, mobile and desktop
- "Other rankings" grid with each list's current #1, and a "Read next" guide card
- Best-for index: "Which ranking is for you?" chooser table (what matters, #1, how many qualify) + ItemList schema
Other page types:
- Resort pages: podium badges in the hero (e.g. "🥇 #1 for families", "🥉 #3 for diving") linking to the rankings
- Atoll pages: "Best in this atoll for…" panel — the top resort from the atoll in every trip-type ranking with its Maldives-wide position
- Atoll pages: three new FAQs (most affordable, best for snorkelling, adults-only) in FAQPage schema
- Compare: "Quick start" presets that load the top 3 of any ranking
- vs pages: "Where they rank by trip type" table with the better placing highlighted
- When-to-go: "Best months by trip type" table with month chips and each ranking's #1
- Guides: "The Maldives with kids" rewritten as a ~1,500-word pillar (8 sections: transfers, kids' clubs, villa types, meal plans, activities, budget, timing, health) with live resort picks
- Guides: "Rankings for this trip" box on every guide, matched to its category
- Blog index: "Start with a ranking" grid of all 13 lists with their #1
- Methodology: new "How the trip-type rankings work" section with every list's weighting, requirement, qualifier count and #1
- Home: FAQ answers for diving and overwater villas pointing at the new rankings
- Footer: Rankings column now links diving, overwater, value and all rankings
- 404: "Or start with a ranking" grid

## Batch 8 — 2026-11-29
Theme: atoll pages + interactive map. Audit (1366 + 390 px, every page type) found: atoll pages had a one-line description and no verified atoll facts (official/traditional names, capital, nearest airport), no "is it right for you", no month view, no comparison with neighbouring atolls, no filters, section nav or sticky CTA; the atoll map was static everywhere (no preview, no filtering); the atolls index had no way to compare atolls or choose one by trip type; the atolls guide was ~400 words; resort, vs, best-for, compare, when-to-go and guide pages barely used atoll context.
Theme (atolls + map):
- Atoll pages: "At a glance" facts box — administrative atoll, traditional name, capital, region, nearest airport for guests, transfer types — verified against Statoids and the Wikipedia list of Maldives airports, with sources shown
- Atoll pages: "Is this atoll right for you?" great-for / think-twice lists worked out from the resorts we score (late arrivals, seaplane, mantas, whale sharks, surf, kids' clubs, adults-only, price, choice)
- Atoll pages: month-by-month strip (season colour, price level, manta / whale-shark / surf windows) linking into the planner
- Atoll pages: "vs the nearest atolls" comparison table (resorts, average score, fastest transfer, price, top resort)
- Atoll pages: instant filters (price level, ≤30 min transfer, kids' club) on the ranked table and the review cards
- Atoll pages: sticky "#1 in this atoll — Check prices" bar (CJ)
- Atoll pages: sticky section navigation (at a glance, right for you, months, photos, marine life, transfers, ranked, nearby atolls, FAQ)
- Atoll pages: "Best pick at every budget" mini-cards with CJ buttons
- Atoll pages: three new FAQs (official name, nearest airport, late arrival) and TouristDestination schema
- Atoll pages: "Getting there" now explains late arrivals, daylight-only seaplanes and which domestic airport is used
- Interactive atoll map everywhere: hover, keyboard focus or tap any atoll for a live preview card (photo, region, resorts, average score, transfer, price range, top pick, link); first tap previews on touch screens
- Atolls index: filter chips (speedboat, mantas, whale sharks, surf, kids' clubs, adults-only, $$$, remote) that dim non-matching atolls on the map and filter the cards and table
- Atolls index: "Every atoll compared" sortable table (resorts, average score, top resort, fastest transfer, price from, kids' clubs)
- Atolls index: "Which atoll is for you?" chooser — 8 trip priorities, each answered from our data
- Atolls index: atolls grouped into Northern / Central / Southern regions with an intro per region
- Guides: "The Maldives atolls explained" rewritten as a ~1,600-word pillar (admin vs traditional names, transfers and domestic airports, marine life, every region, comparison table, best months, common mistakes) with links to every atoll page
Other page types:
- Home: atoll map gets the live preview card (Baa shown by default)
- Resort pages: "Where it is" shows the resort's position in its atoll (#2 of 8 in Baa), region, atoll average, official/traditional atoll name, capital, nearest airport and links to neighbouring atolls
- Resort pages: "Other resorts in this atoll" photo mini-cards with CJ buttons
- Best-for pages: "Best atoll for this trip" callout (the atoll with most of the top 10)
- vs pages: new "Where they are" panel — map with both atolls highlighted, same-atoll/different-atoll explanation, transfer difference, late-arrival advice and each resort's rank within its atoll
- Compare: "Top resorts in one atoll" quick-start presets
- When-to-go: "Atoll by atoll, month by month" table (season colours + manta, whale-shark and surf windows)
- When-to-go: the month card now lists "Atolls in season" with links
- Blog index: "Explore by atoll" grid with each atoll's #1
- Guides: "Atolls in this guide" box on every guide, linking the atoll pages it mentions
- Methodology: new "How we describe atolls" section (verified facts vs computed numbers vs editorial guidance, sources, schematic map)
- Search: atoll results now show a photo and the traditional name, and match official/traditional names, capitals and airports (e.g. "Maalhosmadulu")
- 404: "Or pick an atoll" grid
- Sitemap: atoll and best-for pages get resort image entries and a higher priority

## Batch 9 — 2026-11-29
Theme: 10 more resorts (with booking.json). Audit (1366 + 390 px, every page type: home, resort, best-for, atoll, compare, vs index + vs page, when-to-go, guide, blog index, methodology) found: coverage stopped at 43 resorts with obvious gaps (W, Park Hyatt, InterContinental, Anantara Dhigu, Banyan Tree, Bandos…), no way to see what is new, rebrands not handled (Fairmont → Sirru Fen Fushi), the resort FAQ told speedboat guests that "seaplanes only fly in daylight", resort pages compared against only one rival, vs-index photo tiles overlapped their titles at 390 px, and no guide for travellers landing late near Malé.
Theme (new resorts):
- New resort: W Maldives (North Ari) — reopened March 2025; 77 villas, FISH/FIRE/KITCHEN/SIP, house reef, AWAY Spa; Booking.com photos + guest score
- New resort: Park Hyatt Maldives Hadahaa (Gaafu Alifu) — 51 villas, reef around the island, Ocean Lab, Vidhun Spa; Booking.com photos + guest score
- New resort: InterContinental Maldives Maamunagau (Raa) — 81 pool villas, Planet Trekkers kids' club, adults-only Retreat, Manta Trust experience; Booking.com photos + guest score
- New resort: Kuda Villingili Resort Maldives (North Malé) — Chickens surf break, seven dining concepts, Kuda Fiyo Kids Club; Booking.com photos + guest score
- New resort: Sirru Fen Fushi Private Lagoon Resort (Shaviyani, formerly Fairmont) — Coralarium, ~9 km house reef, Arufen Spa; Booking.com photos + guest score
- New resort: Anantara Dhigu (South Malé) — Dhoni Kids' Club, surf school, dining shared with Anantara Veli; Booking.com photos + guest score
- New resort: Banyan Tree Vabbinfaru (North Malé) — 48 pool villas, house reef, Marine Lab since 2004; Booking.com photos + guest score
- New resort: Bandos Maldives (North Malé) — 10–15 min speedboat, Dive Bandos + decompression chamber, Kokko Club (not on Booking.com: search-link fallback + illustration)
- New resort: Vilamendhoo Island Resort & Spa (South Ari) — house reef all round, All Inclusive Plus, Euro-Divers; Booking.com photos + guest score
- New resort: Angsana Velavaru (Dhaalu) — two-storey InOcean Pool Villas, all-inclusive packages, Angsana Rangers' Club; Booking.com photos + guest score
- Every new resort has verified villa categories + count, restaurants by name, kids' club, house reef, spa/gym, pros/cons and sources in details.json (official sites and fact sheets first)
- New atoll: Shaviyani — on the map, its own atoll page, verified facts (North Miladhunmadulu, capital Funadhoo, Funadhoo Airport), Northern region text updated
- Rebrands: new "formerly" data — shown on cards and resort heroes, added to search ("Fairmont" finds Sirru Fen Fushi), a "same as…?" FAQ and schema alternateName
- "New" ribbon on every card of a newly reviewed resort, "New review · November 2026" pill on its page and "first scored" date in the sidebar
- Home: "10 new resort reviews" module (photo mini-cards with CJ buttons) and a "show them in the ranking" link (?q=new filters the grid to the 10 new resorts)
Other page types:
- Resort pages: transfer FAQ fixed — speedboat, seaplane and domestic-flight resorts each get the right late-arrival advice (no more "seaplanes only fly in daylight" on speedboat resorts)
- Resort pages: "Late arrival OK / Daylight arrival needed" callout under the at-a-glance stats
- Resort pages: new "Why it wins (and loses) vs its 3 closest rivals" table — score, where each side wins, head-to-head link and CJ button, plus a compare-all-three link
- Best-for pages: "New in this ranking" panel showing where each newly reviewed resort enters the list
- Best-for index: "+N new" badge on every ranking that gained new resorts
- Atoll pages: "New reviews in this atoll" panel
- Compare: new quick-start presets pitting each new resort against its closest rival
- vs: 49 new head-to-head pages generated for the new resorts; vs index gets a "New match-ups" photo grid
- vs index: photo tiles fixed at 390 px (images no longer overlap the match-up titles)
- When-to-go: three new FAQs (surf season, whale sharks, late arrivals) answered with resorts from our data
- Guides: new ~1,400-word pillar "Maldives resorts near Malé airport" — every speedboat resort compared in a table, North vs South Malé, best pick for families/snorkelling/value/surf, late-arrival checklist, common mistakes
- Home: new FAQ "Which Maldives resorts are closest to the airport?" computed from transfer times, linking the new guide
- Blog index: "New resort reviews" grid
- Methodology: new "How we add a new resort" section (shortlist, fact check, rebrands, Booking.com photos, scoring) listing the latest additions
- 404: "Or browse our newest reviews" grid

## Batch 10 — 2026-11-29
Theme: Compare & vs pages — verdicts, photos. Audit (1366 + 390 px, every page type) found: 69 broken internal links (the resort-page "3 closest rivals" table linked to head-to-heads that were never generated), vs pages with a template-only verdict and no bottom line, no visual of the score gaps, no price/value or late-arrival comparison, only one resort column visible in the vs table at 390 px, small square photos on the vs cards, no sticky price bar on vs pages; the compare tool had no photo for resorts without Booking.com photos, no suggestions, no "differences only" view and no link to existing head-to-heads; the vs index was one long list with a name filter only.
Theme (compare & vs):
- Fixed 69 broken head-to-head links: every resort's 3 closest rivals, every ranking's #1 vs #2 and the top 3 of each atoll now get a vs page (142 → 227 head-to-heads)
- vs pages: "The bottom line" box — winner, margin, how many of the 7 criteria each side takes, a Near tie / Close call / Clear winner label and a Check prices button for each
- vs pages: "Score by score" mirrored bar chart for the seven sub-scores, winner of each line highlighted
- vs pages: "Which one is for you?" — a photo card per resort with "pick this if you want…" reasons (criteria won, shorter transfer, lower price band, late arrivals, adults-only, kids' club, verified pros) and CJ buttons
- vs pages: comparison table extended — atoll, price level, villa count, overwater villas, restaurant count, adults-only, late-arrival access and best months, with winners highlighted where it makes sense
- vs pages: new "Price and value" panel (price bands + value score, honest note that bands are not live rates) with live-price buttons for both
- vs pages: "Neither quite right? Consider" — a higher-scoring alternative that shares both resorts' traits and a best-value alternative, picked from our data
- vs pages: sticky dual price bar (both resorts, both CJ links) after the hero, on desktop and mobile
- vs pages: big photo resort cards, closeness pill in the hero, dynamic intro and meta description naming the margin, "Which is cheaper?" FAQ, ItemList schema
- vs pages: trust line — update date, link to the new head-to-head method, "no resort can pay", and the official sources the facts were checked against
- vs pages, mobile: both resort columns now fit at 390 px (no hidden column), tighter table type; accessible table with caption and row/column header scopes
- vs index: "The closest calls" and "Same-atoll showdowns" sections, every tile labelled Near tie / Close call / Clear winner, higher score first
- vs index: filter the full list by atoll, "same atoll only" and "close calls (≤ 2 pts)" with a live count; ?atoll= and ?q= deep links
- Compare tool: illustration + score/rank/atoll line in the header for every resort, sticky row names when swiping on phones, "Clear all"
- Compare tool: "Add a close rival" suggestions when fewer than three resorts are picked, and links to the full head-to-head pages for the selected pairs
- Compare tool: new rows (late arrival, adults-only, overwater villas, villa count, restaurant count, best months), "Show only the differences" toggle, smarter winners (shorter transfer, lower price), and a verdict with the biggest difference plus a "pick this if" card per resort
Other page types:
- Resort pages: "Every head-to-head for <resort>" photo grid (all its vs pages) replaces the one-line list
- Best-for pages: "#1 vs #2: the decider" panel with both resorts, where each wins and the head-to-head link
- Atoll pages: "Head-to-heads in <atoll> Atoll" panel plus a link to every match-up involving that atoll
- Home: new "Settle it head to head" module with the closest calls
- When-to-go: each month's picks get a "Compare these 3 side by side" button
- Guides: "Head-to-heads for resorts in this guide" box on every guide
- Blog index: "Torn between two resorts?" closest-calls grid
- Methodology: new "How we decide a head-to-head" section (tie rules, closeness thresholds, which rows are won, how alternatives and pairs are chosen)
- Search: all 227 head-to-heads are searchable ("soneva vs" finds them), with their score and closeness
- 404: "Or settle a head-to-head" grid; sitemap: vs pages now carry both resorts' Booking.com photos
- Build: internal link checker — the build now fails if any page links to a page that does not exist

## Batch 11 — 2026-11-29
Theme: Pillar guides — honeymoon, families, budget, all-inclusive. Audit (1366 + 390 px, every page type, no JS errors or horizontal scroll) found: the budget guide was only ~410 words with no table of contents, there was no all-inclusive guide at all, five guides were under 450 words (gym 125, restaurants 128, adults-only 242, house reefs 251, seaplane 360), no guide had an FAQ, FAQ schema or a shortlist with prices, and best-for, resort, atoll, vs and compare pages never pointed travellers to the guides. New facts were checked against official sources: the ratified Maldives tax amendments (T-GST 17% from 1 Jul 2025, green tax US$12 per guest per night at resorts from 1 Jan 2025 with infants exempt, US$50 economy departure tax from 1 Dec 2024) and the resorts' own all-inclusive plan pages (Lily Beach Platinum Plan, Siyam World WOW! Premium All-Inclusive, OZEN RESERVE Bolifushi's RESERVE Plan).
Theme (pillar guides):
- Budget guide rewritten as a ~1,900-word pillar: where the money goes, every tax and charge (verified), the five levers (month, transfer, meal plan, villa, offers), best value by price band, a 12-resort value table, the local-island alternative and a checklist
- New pillar guide: "All-inclusive Maldives resorts: the complete guide" — what plans cover and exclude, three named plans with verified inclusions and sources, 10 questions to ask, when it saves money, family/couple/no-seaplane picks and a table of every all-inclusive resort we score
- Honeymoon guide: 10-resort comparison table (villas, service, dining, adults-only, transfer, price band) and the best honeymoon resort at every budget, including all-inclusive
- Families guide: comparison table of every confirmed kids' club with family villa categories, transfer and all-inclusive flag, plus shortcuts (no seaplane, all-inclusive, best value) and the green-tax rule for children
- Meal plans guide: how service charge and T-GST change the maths, and a "who should pick which plan" decision table
- Every guide can now carry an FAQ section with FAQPage schema — 10 guides have one (42 questions)
- "Key takeaways" box at the top of the four pillar guides
- Desktop guides get a sticky sidebar table of contents that highlights the section you are reading; on phones the contents stay at the top
- "Your shortlist from this guide": photo cards with score, atoll, price band, Check prices (CJ, sid guide-shortlist) and a one-click "compare the top 3"
- "The MaldivesScore planning series": pillar badge in the hero and cards linking the four pillar guides at the end of every guide
- Sticky guide price bar (top pick + CJ Check prices + quiz) that appears after the intro and hides at the footer; tuned for 390 px
- Article schema enriched with image, word count, section, language and publisher logo; reading-time line now shows word count and links to how we pick resorts
- Blog index: "The planning series" row of the four pillar guides above all guides; the featured guide is now the longest non-pillar guide
- Home: new "The planning series" module with the four pillar guides
- Search: every guide section and guide FAQ is now searchable and deep-links to its anchor
Other page types:
- House reefs guide expanded (what makes a great reef, a 12-resort table of what each resort says about its reef, mantas & whale sharks, safety)
- Gym & wellness guide expanded (what separates a wellness resort, a 12-resort facilities table, training tips)
- Food guide expanded (why dining matters, restaurants named by resort for the top 12, meal-plan caveats)
- Seaplane vs speedboat guide expanded (trade-off table, shortest transfers we score, top seaplane resorts, budget impact, FAQ)
- Adults-only & couples guide: comparison table of adults-only and couples-leaning resorts plus FAQ
- Resort pages: "Is it right for your trip?" panel — rank and verdict in the honeymoon, families, value and all-inclusive rankings, with links to each pillar guide
- Resort pages: verified all-inclusive plan line and an "Is it all-inclusive?" FAQ for Lily Beach, Siyam World and OZEN RESERVE Bolifushi
- Best-for pages: pillar-guide callout under the hero and a "read the full guide" box before the FAQ (9 rankings mapped to their guide)
- Atoll pages: "Plan a <atoll> trip by trip type" panel — romance, kids' club, budget band and all-inclusive options in that atoll, each linked to its guide
- Compare tool: quick-start chips that load the top 3 for honeymoon, families, value, all-inclusive, no-seaplane and snorkelling
- vs pages: "Better for which trip?" table — both resorts' places in the four trip-type rankings with the winner of each
- When-to-go: "Timing tips from our pillar guides" section for honeymoon, families, budget and all-inclusive
- Methodology: new "How our guides pick resorts" section with the exact honeymoon, family, value and all-inclusive formulas and the tax sources
- 404: "Or start with a planning guide" pillar cards
- Print stylesheet hides the sticky bar, sidebar and series cards on guides; guide tables use scoped headers and swipe on phones

## Batch 12 — 2026-11-29
Theme: When-to-go month pages. Audit (1366 + 390 px, every page type, no JS errors or horizontal scroll) found: the planner was a single page with no real weather numbers (no temperatures, rainfall or sea temperature), only 3 resort picks per month, no per-month pages for search, no holidays, and resort/atoll/best-for/vs pages could only link to `?m=` states of the planner. It also called December "dry" without saying Malé averages ~230 mm of rain that month. New facts were checked: monthly climate for Malé (Weather Atlas) cross-checked against the WMO 1981–2010 normals for Hulhulé (NOAA NCEI: 1,973.5 mm, 142.5 rain days, 2,782 sunshine hours a year), 2027 Maldives public holidays (Office Holidays; Ramadan expected ~9 Feb, Eid al-Fitr ~9 Mar, Eid al-Adha ~16 May, Independence Day 26 Jul, Victory Day 3 Nov, Republic Day 11 Nov), Easter Sunday 28 Mar 2027 and Chinese New Year 6 Feb 2027.
Theme (month pages):
- 12 new month pages (/when-to-go/january/ … /december/) with a photo hero, verdict and five stat tiles (high, low, rain, rain days, sea temperature)
- Verified climate panel on every month page with sources, plus an honest note where the averages contradict folk wisdom (December rain, September wettest, February driest)
- Clickable rainfall/temperature chart (SVG, swipeable on phones) on the hub and every month page
- Editorial month ratings — sunshine, value, calm seas, wildlife, quiet — and a month score out of 100, with the formula published
- "The 8 best resorts for <month>": month-adjusted ranking (mantas in Baa, surf season, whale sharks, low-season value, kids' clubs in school holidays, short speedboats and sheltered reefs in windy months) with photos, reason and CJ "Check <month> prices" (sid month-<month>)
- "Is <month> right for your trip?" verdict table for honeymoon, families, snorkelling, diving & mantas, surf and budget
- "Holidays & events in <month> 2027" with the source and the moon-sighting caveat
- "Pack & plan" tips per season, including Ramadan etiquette on local islands and festive minimum stays
- "<month> vs the months either side" comparison table (score, season, price, crowds, rain, temperatures, #1 resort) plus the best weather/price alternative
- Six-question FAQ per month with FAQPage, Article and Breadcrumb schema
- 12-month navigation strip with month scores, previous/next links and a sticky price bar (top pick + compare the top 3)
- Hub: "Pick a month: 12 full guides" cards with temperatures, rain, sea, prices and the #1 resort
- Hub: "Which month suits you?" instant finder (sunshine, value, calm seas, wildlife, quiet, surf)
- Hub: month table gains a climate column, month scores and links; scoped headers and caption; the month picker gets a "Full guide" button, correct aria-pressed and now uses the same month-adjusted resort picks as the month pages
- Every month link on the site (resort month strips, atoll month strips, best-for chips, trip-timing table, home module) now goes to the matching month page instead of a planner state
Other page types:
- Resort pages: "Its best months on our month-by-month rankings" line with the resort's rank in each of its three best months
- Resort pages: new "When is the best time to visit <resort>?" FAQ (in FAQ schema)
- Compare tool and vs pages: the "Best months" row is now resort-specific (its top three months), not just the atoll rule
- vs pages: "Which is better in your month?" 12-month panel showing who is placed higher each month and the best month for both
- Atoll pages: "Our pick of months" with wildlife/surf windows and the best-placed resort in those months
- Atoll pages: new "When is the best time to visit <atoll> Atoll?" FAQ
- Best-for pages: best-month chips now show the month score and average rain and link to the month pages
- Guide: "Best time to visit the Maldives" expanded to ~1,850 words — climate table, "December is not as dry as you think", 2027 Ramadan and holiday dates, links to all 12 month pages and a five-question FAQ with schema
- Blog index and 404: new "Plan by month" strip
- Home: plan-by-month strip with month scores; the "Travelling soon?" module links to the full month guide
- Methodology: new "How we rate months" section (rating rules, month score formula, month bonuses for resorts, sources)
- Search: all 12 month pages are searchable (e.g. "june rain", "december")
- Sitemap: 12 month pages with Booking.com image entries; footer: "The Maldives by month" links on every page
- Performance: resort illustration SVGs rewritten as one path per layer — about 41% smaller (home HTML 340 KB → 320 KB)

## Batch 13 — 2026-11-30
Theme: Conversion. Audit (1366 + 390 px, every page type, no JS errors, no horizontal scroll, no direct Booking.com links) found: every "Check prices" button opened Booking.com without dates, so travellers landed on a page with no prices; no way to remember dates across pages; no price guidance beyond a $$$ band; no help comparing tax-inclusive totals; saved (♥) resorts had nowhere to live; the compare tool had no price CTA once you scrolled; methodology had no next step and the site never explained how it makes money near the buttons. Tax facts re-checked against KPMG/MIRA reporting: T-GST 17% since 1 Jul 2025, green tax US$12 per guest per night at resorts since 1 Jan 2025 (under-twos exempt), 10% service charge at most resorts. No prices, discounts or deals were invented.
Theme (conversion):
- Trip dates remembered on the device (check-in, check-out, adults, children) and passed to Booking.com on every CJ "Check prices" link sitewide — including links created later by the lightbox, compare tool and shortlist (checkin/checkout/group_adults/group_children/no_rooms inside the CJ url parameter; sid tracking unchanged)
- Resort pages: "Check availability" box in the sidebar replaces the single button — live summary ("6 Mar – 13 Mar · 7 nights · 2 adults") and a dated CTA label
- Resort pages on phones: the same availability box inside the main column (the sidebar sits far below on mobile)
- Resort sticky price bar: "📅 Add dates" chip that shows the chosen dates and jumps to the date picker
- Resort pages: "What will you really pay?" true-cost calculator — room, 10% service charge, 17% T-GST, US$12 green tax per guest per night, total and per night; reverse mode for tax-inclusive prices; pre-filled with the saved nights and guests; sourced
- The same calculator in the budget guide and the all-inclusive guide (#cost), linked from the home page and search
- Resort pages: "💰 Price guide" panel — price band with the count of resorts in each band, value rank within its band, the two cheapest months to check (with its rank in those months) and a tax reminder
- Resort pages: "Similar feel for less" — the strongest lower-band alternative with shared traits, with its own CJ button (sid price-alt)
- Resort FAQ: "How much does <resort> cost?" (in FAQ schema) — band, value score, taxes and cheapest months, no invented prices
- Month pages: every Check prices link opens a real 7-night stay in that month (next occurrence, from the first Saturday after the 8th, 2 adults), with a visible notice; the user's own dates never override a month page's dates
- When-to-go hub: new "The cheapest months, ranked" table with the best-value resort each month and a dated "check a week" button
- Home: "Value radar — best value right now, no fake deals": best-value resort per price band with photo and CTA, cheapest-month chips, calculator link and a search-every-resort date box
- New /shortlist/ page: every ♥ saved resort with photo, scores, transfer and a dated CTA; compare my top 3, share link (?s=), import a shared list, print, clear; empty state with the top 6 (noindex)
- Header: ♥ shortlist link with a live count on every page
- Compare tool: sticky price bar with a CTA for each resort being compared (colour-keyed to the radar)
- vs pages: "Check both for your dates" box with one button per resort
- Atoll pages: dated "Check dates at the top <atoll> resorts" box with the two best-placed resorts
- Best-for pages: "Check dates at the top 2 for <trip>" box plus the 📅 date chip in the sticky #1 bar
- Best-for and atoll pages: "💰 Price check" strip — price-band mix and the strongest pick in the cheapest band, with CTA
- Affiliate disclosure under every availability box ("free to check · you pay the same price · we may earn a commission") and a new "How we make money" section on the methodology page
Other page types:
- Resort pages: "Facts checked <month> against N official sources" line in the hero (quality-bar last-updated date)
- Best-for pages: "How much do the top 10 resorts for <trip> cost?" FAQ (in FAQ schema)
- Atoll pages: "How much do <atoll> resorts cost?" FAQ (in FAQ schema)
- Guides: "Ready to check dates?" box at the end of every guide, pointing at the guide's top pick (or a Maldives-wide search)
- Blog index: "Know your dates? Search every Maldives resort" box under the featured guide
- Methodology: "Your next step" block (top 3 with CTAs, ranking, quiz, compare) — it was the only page with no next step
- About: "How the site is funded" section with links to the policy, ranking and shortlist
- Home FAQ: "How much does a Maldives resort cost?" (in FAQ schema) with the tax stack and calculator link
- 404: link to the shortlist; search: shortlist and calculator are searchable ("green tax", "how much")
- Mobile: header fits at 390 px with the new heart (tighter gap, Quiz button no longer wraps); new tables and boxes have scoped headers, captions, 44 px touch targets, visible focus rings and aria-live summaries; print styles for the shortlist hide tools and bars

## Batch 14 — 2026-11-30
Theme: Accessibility + performance pass on every page. Audit (axe-core 4.10 + Lighthouse 12 on one page of every type at 1366 and 390 px; no JS errors, no horizontal scroll) found: teal-on-sand/white text at 2.0–2.2:1 contrast on every page (logo, kickers, list numbers, "why" lines), grey counts and winner cells under 4.5:1, duplicate image-only links with no accessible name in every mini card, the atoll map and charts exposed as images while containing links, ARIA misuse (labels on plain spans, a list without list items), empty or <td> table headers, footer headings out of order, a guide sidebar landmark nested in main, winners shown by colour only, 156 pages with duplicate SVG ids, and a newsletter form that claimed "You're in" but stored nothing. Lighthouse accessibility was 91–92; it is now 100 on every page type tested.
Theme (accessibility + performance):
- New --lagoon-t colour token: deep teal (#087568, 5.6:1 on white) for teal text on light surfaces, bright lagoon kept on dark ones (hero, footer, lightbox, bars) — fixes the contrast failures on every page
- Greys and greens raised to ≥4.5:1: chip counts, trip-fit labels, "trip" boxes (no more 70% opacity), winner cells, vs tags, small-sample notes, photo credit and gallery counter overlays, guest-score small text
- Duplicate photo links in mini cards (every page) and guide shortlists removed from the tab order and screen readers — one link per resort instead of an unnamed one plus a named one
- Atoll map: role="group" instead of "img" (it contains links) and an SVG title for every atoll ("Baa Atoll: 8 resorts we score") so the accessible name matches what you see
- Sitewide post-processing in write(): any SVG chart that contains links becomes a group (rainfall chart, scatter), so keyboard and screen-reader users can reach its links
- Table headers fixed everywhere: header-row cells become <th scope="col">, empty headers get screen-reader text, resort venue tables get proper headers
- Month rating dots get role="img"; the atoll month strip is a labelled group with full spoken labels ("June: wet season, low prices, manta season")
- Footer headings are now <h2> (heading order valid on every page); best-for index cards and the month planner use the right heading levels
- Guide table of contents is a <nav aria-label="On this page"> instead of a nested <aside>
- Removed the fake newsletter form (footer + home band) that said "You're in" but saved no email; replaced with honest "Follow every score change" links to the RSS feed and the public update log
- Mobile menu: Escape closes it and returns focus, tapping outside or a link closes it, the button says "Open menu"/"Close menu" and shows ✕ when open; focus moves into the menu
- Speculation rules on every page: Chrome prepares internal pages when you hover or touch a link, so most clicks open almost instantly (compare/shortlist and all affiliate links excluded)
- Minified CSS and JS shipped in dist/ (source files stay readable)
- content-visibility:auto on heavy below-the-fold blocks (newsletter band, mini-card grids, guide grids, vs grids) to cut rendering work on long pages
- _headers: security headers on every page (X-Frame-Options, Permissions-Policy) and sensible caching for photos.json and the web manifest
- New /accessibility/ statement: WCAG 2.2 AA target, how we test, what is built in, known limitations (Booking.com photo alt text, schematic map, Booking.com pages) — linked from the footer and in the sitemap
- Build-time accessibility guard (check_a11y): the build fails on an image without alt, an empty table header, an SVG "image" containing links, duplicate ids, a missing lang or anything but one <h1> per page
- That guard found duplicate SVG gradient ids on 156 pages (the same illustration twice on a page); ids are now made unique per page
Other page types:
- Home, resort, compare: every score bar is a meter for screen readers ("Villas: 9 out of 10"); the big score number is announced once instead of twice; the card photo link now names the resort, rank, highlight and scores it shows
- Compare tool, vs pages and resort rival tables: winners are labelled in text ("Better:"/"Best:" for screen readers), not by colour only (WCAG 1.4.1)
- Best-for and atoll ranking tables: screen-reader captions ("15 resorts ranked by Reef & snorkel; use the column buttons to sort")
- Every scrollable table (best-for, atoll, resort, vs, month, guides, methodology) is keyboard-focusable with a visible focus ring and a unique label, so phone-width tables can be scrolled without a mouse
- When-to-go hub and all 12 month pages: the rainfall chart gets a "Show the data as a table" alternative (month, rain, daytime high, sea temperature, season) that also prints; chart bars get titles so names match what is shown
- Methodology: the score histogram and the score-vs-guest-score scatter each get a data-table alternative (all resorts, both scores, review counts)
- Every page with a search box: press "/" to jump into it (announced with aria-keyshortcuts and a tooltip)
- Resort pages: the "All photos" button announces that it opens a dialog; compare tray is a labelled region with live names and a labelled clear button
- Skip link now really moves focus into the main content (main is focusable), and month chips, footer links and footer month links meet the 24 px target size (WCAG 2.5.8)
- Keyboard focus is visible on whole cards: home/best-for resort cards, guide cards and mini cards light up with a lagoon ring when anything inside has focus
- Windows High Contrast / forced-colours mode: score bars, meters, month dots, rainfall bars, selected chips and buttons keep visible outlines and fills
- Site search (home, 404): the accessibility statement and "How we score" are now searchable ("screen reader", "wcag", "update log")
Results: Lighthouse accessibility 100 on home, resort, best-for, atoll index, compare, vs index, when-to-go hub and month page, guide, methodology, shortlist and the new statement page (was 91–92); axe-core reports zero violations on every page type at 1366 and 390 px

## Batch 15 — 2026-11-30
Theme: 10 more resorts. Audit (headless Chrome, one page of every type at 1366 and 390 px; no JS errors): resort, best-for and atoll pages scrolled sideways at 390 px (screen-reader-only table text escaped its scroll box); the mobile sticky price bar's subtitle ran under the "Add dates" chip; the compare price bar cut the second resort name mid-word on phones; the best-for trust pills stacked into a tall column on phones (two components shared one class name); the atoll "at a glance" grid left an orphan card at desktop width; Lhaviyani had no verified marine-life facts; and rebuilding with new resorts would have silently deleted 37 published vs pages.
Theme (10 more resorts — 63 now; every one with Booking.com photos and guest score in booking.json, facts checked against the resort's own site first, and a list of sources on the page):
- Six Senses Kanuhura (Lhaviyani) — 85 villas, two castaway islands, Grow With Six Senses kids' club (3–11), Bottega, The Point, Drift and The Market; 82/100, #16
- Le Méridien Maldives Resort & Spa (Lhaviyani) — 134 villas on Thilamaafushi, turtle house reef, glass-floor Explore Spa, Turquoise, Tabemasu and Riviera; 78/100
- Huvafen Fushi (North Malé) — 46 pool bungalows and pavilions, the only underwater spa treatment room we score, Vinum wine cellar, 30-min speedboat; 77/100
- Jumeirah Olhahali Island (North Malé) — 67 villas each with an infinity pool and rooftop, Kayto (Japanese-Peruvian), kids' club 4–11; 77/100
- Heritance Aarah (Raa) — Premium All-Inclusive with 150 villas, adults-only Ocean Suite zone, Ranba, Baani, Ambula and the Sky Overwater Bar; 77/100
- Hilton Maldives Amingiri (North Malé) — 109 villas all with private pools, 20-min speedboat, Krakengiri Kids' Club and a teens' rooftop lounge; 76/100
- The Westin Maldives Miriandhoo (Baa) — 70 pool villas in the UNESCO Biosphere Reserve near Hanifaru Bay, Heavenly Spa, The Pearl, Island Kitchen and Hawker; 75/100
- NOVA Maldives (South Ari, formerly Vakarufalhi — searchable by either name) — 76 villas, house reef, whale-shark country, Mizu, Flames and Soul Kitchen; 71/100
- Kandima Maldives (Dhaalu) — 270 studios and villas on a nearly 3 km island, 100 m pool, Kandiland kids' club (6 months–12 years); best-value family pick, 69/100
- OBLU SELECT Lobigili (North Malé) — adults-only all-inclusive, 68 villas, Only BLU underwater restaurant, 15-min speedboat; 64/100
- "New" now means the latest batch only: the home "Just added" module, New badges, the 🆕 filter and the compare chips show these 10; the Batch 9 resorts keep their "first scored" date and are listed as "Added earlier" on the methodology page
- 12 curated head-to-heads for the new resorts (e.g. Kanuhura vs Le Méridien, Huvafen Fushi vs Jumeirah Olhahali, OBLU SELECT vs Hurawalhi, Kandima vs Siyam World), each with a new "Why travellers compare these two" panel built from verified facts
- New "🔍 What we could not fully confirm" box on every new resort page: conflicting villa counts, unpublished kids' club ages, press-only house-reef claims — shown openly instead of guessed
- Methodology: new Corrections policy (official source wins, conflicts shown, silence is not a yes, every fix logged) linked from those boxes
- Lhaviyani atoll page now has verified marine life: Kuredu Express drift dive, The Shipyard wrecks and the turtle house reefs (PADI, Visit Maldives sources)
- vs pages are never dropped: vs_published.json keeps every match-up URL we have published (37 pages would otherwise have 404'd after re-ranking); the build adds new pairs to it
- Resort pages: earlier additions show "first scored <month>" in the facts line, not just the newest batch
Other page types:
- Mobile: no more sideways scrolling at 390 px on resort, best-for and atoll pages (screen-reader-only table text is now anchored inside the page)
- Resort and best-for pages: the mobile sticky price bar truncates the subtitle cleanly instead of running it under the "Add dates" chip
- Compare: the phone price bar truncates names cleanly and shows each resort's radar colour dot
- Best-for pages: the trust pills (updated, how many qualify, 0 paid placements, how rankings work) are a compact wrapped row on phones instead of a tall stack (class clash fixed)
- Atoll pages: the "at a glance" fact grid is a balanced 3-column layout on desktop
- Home: two new ranking filters — "🌊 Undersea dining/spa" and "🆕 New reviews"
- Compare: three new quick-start presets — top 3 undersea dining, top 3 new reviews, adults-only islands
- New guide: "Underwater Maldives" (1,387 words) — every undersea restaurant we score in one table (transfer, adults-only, score), the underwater spa room, glass-floor spas and villas, the Coralarium, booking tips, how to choose, FAQ schema and key takeaways; generated from verified resort data so it updates itself; linked from the food guide
- Resort pages: a 🌊 "Undersea dining" / "Underwater spa room" badge links to the new guide
- When-to-go: every month with 8+ rain days gets a "☔ Rainy-day plan" — undersea restaurants, glass-floor and underwater spas, and the top gym scores
- Home FAQ: "Which Maldives resorts have an underwater restaurant?" (in FAQ schema)
- Blog index: the newest guide gets a "New" badge
- Search (home ranking box and site search): "underwater", "undersea" or "glass" now finds every resort with an undersea restaurant or underwater spa room, including Huvafen Fushi and Kudadoo, whose names and tags never mentioned it

## Batch 16 — 2026-11-30
Theme: guides — diving, snorkelling, surf, local islands. Audit (headless Chrome, one page of every type at 1366 and 390 px; no JS errors, no sideways scroll): the house-reef guide was only 878 words (below the 1,200-word pillar bar); there was no diving, surf or local-island guide at all; the surf and diving rankings listed resorts but not a single named break or dive site; Laamu and Thaa atoll pages said "named dive sites not yet verified" and had no surf detail; month pages and the planner had no water-sports view; atoll pages repeated the "best time to visit" FAQ twice; compare and vs pages said nothing about surf or marine life. Facts checked against resort surf pages (Four Seasons, Six Senses, COMO, Anantara), Visit Maldives, Dreaming of Maldives surf lists, PADI, the Manta Trust/CMS Hanifaru factsheet, DAN and KPMG; sources are listed under every table that uses them.
Theme (the new "ocean series"):
- New guide: Scuba diving in the Maldives (≈1,700 words with FAQ) — kandu/thila/giri/faru explained, 18 named dive sites by atoll in one table, which atoll for which diver, monsoon timing, DAN flying-after-diving rule (12 h / 18 h, counted to the seaplane), house reef vs boat dives, the top 10 dive bases, liveaboard vs resort, questions to ask a dive centre; FAQ schema + key takeaways
- New guide: Surfing in the Maldives (≈1,450 words) — season (Mar/Apr–Oct, peak Jun–Sep), the three surf regions, 21 named breaks with direction, level and access, who can surf where (Pasta Point and Kandooma Right are guest-only, Sultans is open), the five surf resorts we score with their programmes, resort vs charter vs local island, reef-safety tips
- New guide: Maldives local islands and guesthouses (≈1,250 words) — 2009 Tourism Act change, alcohol and dress rules, bikini beaches, island-by-island table (Maafushi, Thulusdhoo, Dhigurah, Ukulhas, Dharavandhoo, Gulhi/Dhiffushi, Fuvahmulah), green tax US$6 vs US$12, getting around, guesthouse checklist, a 7-night local-island + resort plan
- New guide: Manta rays and whale sharks (≈1,200 words) — Hanifaru Bay (MPA since 8 June 2009, snorkel-only, guided, capped, fee to the Baa Atoll Conservation Fund), South Ari year-round whale sharks and the MWSRP code of conduct, the closest resorts table, in-water behaviour, photography tips
- Snorkelling guide rewritten and expanded (878 → ≈1,350 words): top-12 house reefs table with each resort's own reef description (or "not confirmed"), what makes a great reef, safety, etiquette, picks for families / no-seaplane / all-inclusive, what you might see, pre-booking checklist, FAQ schema
- Ocean series navigation (six numbered guides, current one highlighted, "Part n of 6 · Next" link) on every ocean guide, the blog index, the home page, the atolls index, the best-for index and the 404 page
- Best for surf: new "Every surf programme, side by side" table plus all named breaks with access rules and sources; the page now links to the surf guide as its pillar
- Best for diving: named dive sites in the atolls of the top 10, the flying-after-diving rule, sources; pillar link to the diving guide and "read next" to mantas & whale sharks
- Best for snorkelling: "Before you book a snorkelling trip" checklist with links to the snorkelling and manta guides
- Resort pages: new "🌊 Beyond the house reef" block in the reef panel — named dive sites in the atoll, manta/whale-shark notes, and the resort's surf programme (or an honest "no surf programme confirmed" where breaks exist nearby)
- Atoll pages: "🏄 Surf in this atoll" table (North Malé, South Malé, Laamu, Thaa) — Laamu and Thaa finally get verified named spots
- Atoll pages: "🤿 Named dive sites" table for every atoll with verified sites
- Month pages: "🌊 In the water in <month>" panel — 1–5 ratings for diving, snorkelling, surf, mantas and whale sharks, month-specific note and surf or reef picks
- When-to-go: new "water calendar" — 5 activities × 12 months heat-map table (screen-reader text for every cell)
- Search: every dive site and surf break is now searchable (e.g. "Hanifaru", "Pasta Point") with 🤿/🏄 icons; resorts are findable by the breaks they surf; atolls by their sites and breaks
Other page types:
- Home: new "🐋 Mantas & whale sharks" instant filter chip (Baa, South Ari and manta/whale-shark resorts)
- Home: "Into the water" section with the ocean series
- Home FAQ (+ schema): surf season, mantas & whale sharks, local island vs resort
- Resort pages: new FAQ entries (in schema) — "Can you surf at …?" for surf resorts, "Can you see manta rays from …?" for Baa and "Can you swim with whale sharks from …?" for South Ari
- Compare: two new rows — surf programme (winner highlighted) and big marine life nearby
- vs pages: three new rows — surf programme, big marine life nearby, named dive sites in the atoll
- When-to-go month finder: new 🤿 Diving and 🐋 Mantas buttons; surf ranking now uses the graded surf calendar instead of an on/off month list
- Atoll pages: duplicate "When is the best time to visit" FAQ removed (it appeared twice in the page and schema); new surf and dive-site FAQs
- Atoll pages: "🏘️ Local-island base" box for South Malé, North Malé, South Ari, North Ari and Baa, linking to the local islands guide
- Atolls index: new "The water, atoll by atoll" table — dive sites, surf breaks, mantas, whale sharks and best house reef per atoll
- Best-for index: "Planning around the water?" panel with the snorkelling, diving and surf rankings and the ocean series
- Blog index: "🌊 The ocean series" section; new categories (Diving, Surf, Local islands, Marine life) appear in the instant filter
- Methodology: new "How we source dive, snorkel and surf facts" section (named sources only, seasons are rules of thumb, rules can change, gaps shown)
- Best time to visit guide: new "In the water" section linking the water calendar and ocean guides; budget pillar and underwater guide now link to the local-islands, diving and manta guides
- 404 page: ocean series added to the recovery links
- Mobile: month water panel uses a compact 2-column grid; single-atoll tables drop the redundant atoll column; water calendar fits 12 months

## Batch 17 — 2026-11-30
Theme: search — instant search across resorts, atolls and guides. Audit (headless Chrome, one page of every type at 1366 and 390 px; no JS errors, no sideways scroll): search existed only on the home page and the 404 page — 13 of 15 page types had no way to search; exact substring matching meant a typo ("kuramati"), a missing accent ("male") or an everyday word ("kids", "cheap") found nothing; the SearchAction in our schema pointed at the home ranking, not a results page; the 364 restaurants and the kids' clubs we verified were not searchable; search.json sat under the 1-year immutable cache, so returning visitors could keep a stale index after every batch; the compare tool made you scroll a 63-option dropdown; the best-for index, atolls index and methodology had no filter; and the compare presets stacked into a 350 px column on phones.
Theme (search):
- 🔍 Search on every page: a header search button (a "Search ⌘K" pill on wide screens, an icon on phones) opens a site-wide search dialog
- Keyboard first: Ctrl/Cmd+K opens it anywhere; "/" opens it on pages without their own search box; ↑ ↓ Enter Esc, focus trapped and returned, results announced as a listbox
- Typo-tolerant matching (edit distance with transpositions, prefix-aware): "kuramati", "soneva jany", "gilli lankanfushi", "vilamendo" all find the right resort
- Accents and everyday words: "male" finds Malé, "kids"/"children" find kids' clubs and family picks, "cheap"/"budget" find value picks, "water villa" finds overwater, "ai" finds all-inclusive, "christmas" finds December, "summer" finds June–August, "underwater" finds every undersea restaurant
- New /search/ results page (?q= shareable, noindex): results grouped into resorts, atolls, rankings, months, guides & tools, restaurants, dive sites & surf breaks and head-to-heads, with type tabs and live counts, "show all" per group, popular searches and hubs when empty
- Quick answer: when you search a resort by name, the top result is a card with photo, score, atoll, transfer, price band, Booking.com guest score and a Check prices button (CJ, sid=maldivesscore-search)
- "Did you mean …?" when nothing matches (closest resort, atoll or month name)
- Recent searches (kept in your browser only) and popular searches in the dialog and on the results page; matched words highlighted in every result
- 364 restaurants and bars and every kids' club are now searchable and open the right section of the review (#dining, #families) — e.g. "Ithaa", "Blu", "Krakengiri"
- Richer, smaller index: resorts carry their transfer type, price band words, adults-only, kids' club, overwater and all-inclusive keywords; duplicate keywords removed; overlay caps head-to-heads and guide sections so they do not crowd out resorts
- Cache fix: the index is now published as a content-hashed file (search.<hash>.json) referenced from every page, so new resorts and guides are searchable the moment a batch goes live
- Schema: the WebSite SearchAction now targets /search/?q= (sitelinks search box)
- 404 page: reads the broken URL and suggests what you were looking for ("/xyz/kuda-huraa" → Four Seasons Kuda Huraa and its head-to-heads); its search box now searches the whole site
- Home hero suggestions use the new engine, add "All site results" and "Did you mean", and the ranking filter box now forgives typos and understands synonyms
- Footer on every page: popular searches row
Other page types:
- Resort pages: "Compare <resort> with any other resort" — type a name and land on the head-to-head verdict page, or the compare tool if none is written yet; arriving on a section from search (#dining, #reef…) scrolls clear of the sticky bars and briefly highlights the panel
- Compare: "Add a resort by typing its name" — fills the empty slot or replaces resort 3 and says which one it replaced
- Compare on phones: the eight quick-start presets are one swipeable row instead of a 350 px stack
- vs pages: new "Neither feels right? Swap one out" panel with a picker for each side
- vs index: the 317-match-up filter forgives typos and accents and also matches former resort names
- Best-for index: filter the 13 rankings by trip type or by resort ("Soneva" shows every ranking that includes a Soneva resort)
- Best-for pages and the larger atoll pages (North Malé, Baa, South Ari): "Find a resort in this table" above the ranking table, with highlighted matches
- Atolls index: "Which atoll is my resort in?" — type a resort, jump to its atoll's ranked list
- When-to-go hub: the month picker is a 6 × 2 grid on phones (was three ragged rows)
- Guides: every section heading gets a "#" copy-link button; linked sections are highlighted on arrival
- Blog index: the guide filter is typo-tolerant and also lists matching sections and FAQs "inside the guides" (e.g. "green tax")
- Methodology: new "Every resort's seven sub-scores" table — all 63 resorts × 7 sub-scores, filterable by resort or atoll and sortable by any column (also searchable from anywhere as "all scores")
- Shortlist: "Add a resort to this shortlist" picker
- Mobile header: with the new search icon the bar still fits 390 px (the quiz button becomes ✨ only below 440 px); print styles hide all search UI; accessibility statement updated for Ctrl+K and the search dialog

## Batch 18 — 2026-11-30
Theme: trust — methodology depth, update log, corrections page, about. Audit (headless Chrome, one page of every type at 1366 and 390 px; no JS errors, no sideways scroll): the About page was three paragraphs with no numbers, no schema and no way to see how the site works; the "public update log" was a list of batch titles buried at the bottom of the methodology page; there was no corrections page, so the 14 fact corrections we had published and the 19 open questions on resort pages were invisible unless you found them one by one; there was no editorial-standards page saying what is fact and what is opinion, which sources win, or that we are desk research; the methodology page was very long with no contents and no explanation of what a 5, 7 or 9 means; resort pages did not show the score maths; best-for, atoll, compare, month, guide and vs pages gave no view of the sources behind them; the footer "Popular searches" stacked into a tall single column on desktop; and when two resorts had identical sub-scores the rival panel said "X wins on no single criterion; Y wins on no single criterion". No resort facts were changed this batch (we tried to re-check three open questions but could not reach the sources, so they stay open).
Theme (trust):
- New /updates/ page — the full public update log: every logged change (484) in every update, newest first, with what that update's audit found wrong before it; search the log (typo-tolerant), filter by area (resorts, rankings, guides, planning, tools, speed & access, trust), jump-to-update chips, deep links (#b17) that open the right update
- New updates RSS feed (/updates/feed.xml) — one item per batch with every change, linked from the footer, update log and methodology
- New /corrections/ page: the corrections policy (five rules, incl. "corrections never come with a price") and a table of all 14 published fact corrections with before/now and the batch that fixed them (Soneva Jani seaplane, Kuramathi transfer, Kudadoo no longer adults-only, Gili/OZEN RESERVE/Coco Bodu Hithi transfers, Reethi Rah yacht, Baros/Hurawalhi ages, the speedboat "daylight" FAQ, Sirru Fen Fushi rebrand, December rain, the removed fake newsletter form…)
- Corrections page: all 19 "could not fully confirm" points gathered in one place, grouped by resort and linked to each review's open-questions box
- Corrections page: names, rebrands and official names we track (formerly Fairmont / Vakarufalhi / W Retreat, full official names), every audit's findings since Batch 4, and an honest "Spotted a mistake?" section (what a useful report contains; contact address arrives with the domain move)
- New /editorial-standards/ page: independence, a "fact vs opinion" table for everything you see on a page, how we research (stated plainly: desk research, no claim of stays), the order in which sources win, photo/guest-score rules, no invented prices, deals or awards
- Editorial standards: source library — 142 source links on 78 sites grouped by type, plus a filterable table of every resort's sources and open questions
- About page rebuilt: live coverage numbers (resorts, atolls, restaurants, rankings, head-to-heads, guides), the five-step path from shortlist to re-check, funding, "what MaldivesScore is not", trust cards, the project timeline from the update log, FAQ, AboutPage + Organization schema
- Methodology: "On this page" contents sidebar (like the guides), hero trust numbers (63 resorts, 142 sources, 78 sites, 19 open questions, 484 logged changes, 0 paid placements) and a last-reviewed line
- Methodology: new "What a 5, a 7 and a 9 look like" rubric for each of the seven criteria
- Methodology: new "What moves a score — and what never does" and "The limits of our method" (desk research, service is hardest, one point is not a verdict, fixed weights are a choice, facts age)
- Methodology: FAQ with FAQPage schema; the long corrections and update-log sections now summarise and link to the new dedicated pages
- Resort pages: new "🧾 How this review was built" panel — sources and sites checked, open questions, any published correction for that resort (before → now), Booking.com photo/guest-score provenance, first-scored date, no-payment statement, and "See the maths" (sub-score × weight = points → score)
- Resort pages: the hero facts line links straight to the open questions and to "how this score is built"; "How it's scored" added to the section nav
- Home: new "Why trust MaldivesScore" band — latest update card, live trust numbers and six trust cards (how we score, editorial standards, corrections, what's new, about, how we make money)
- Schema: every MaldivesScore Organization (home, resort reviews, guides, months, trust pages) now carries publishingPrinciples, correctionsPolicy, ethicsPolicy, ownershipFundingInfo and actionableFeedbackPolicy
- Footer on every page: About us, Editorial standards, Corrections, What's new and How we make money links, plus a row of four trust promises; "Public update log" now opens /updates/
Other page types:
- Footer: the "Popular searches" row was a tall stacked column on desktop — now a wrapped inline row like the month links
- Resort pages + vs pages: honest wording when sub-scores are identical ("identical sub-scores on all seven criteria…") or one side wins nothing ("ahead on … and behind on nothing"), in the rival panel, the decider cards, the 3-closest-rivals table and the vs FAQ
- Best-for pages: "📑 The facts behind this page" — how many resorts and source links back the ranking, every open question among its resorts, and how the list is weighted
- Atoll pages: facts box for the atoll — sources behind its resorts, open questions, Statoids and airport-list references, and which parts are verified facts vs worked-out numbers vs editorial guidance
- vs pages: facts box — sources and open questions for both resorts and how a head-to-head is decided
- Compare tool: "⚖️ How the compare tool decides" — row winners, near tie / close call / clear winner thresholds, sources, guest scores kept separate
- When-to-go hub and all 12 month pages: "Where these numbers come from" — Weather Atlas and NOAA/WMO normals linked, averages not forecasts; month pages also list sources and open questions for that month's resort picks
- Guides: "About this guide" box — update date, how many resorts are recommended and how they were picked, external sources cited in the guide, no paid inclusions, corrections link
- Blog index: "🧭 How our guides are made" box
- Best-for, atolls and vs indexes: one-method facts boxes explaining how every ranking, atoll page and head-to-head is built
- Search: the update log, corrections, editorial standards and about pages are searchable ("corrections", "what's new", "sponsored", "rebrand"…); sitemap lists the three new pages

## 30-nov-2026 (afternoon) — SEO honesty fix + Maldives Expert
1. Honest audit: 0 pages indexed yet; sub-pages were 250–380 words and 64–82% identical between resorts (scaled-content risk).
2. Sub-pages with fewer than 600 words are now `noindex,follow` and left out of the sitemap (all 819 for now). They come back one by one as batches add real resort-specific facts.
3. Sitemap now lists 455 solid pages instead of 1,272.
4. `head()` takes a `robots` value per page.
5. NEW Maldives Expert: free AI guide at /expert/ plus a floating "Ask the Maldives Expert" button on every page.
6. Pages Function `functions/api/ask.js` runs on Cloudflare Workers AI (Llama 3.3 70B, falling back to 3.1 8B). It answers only from `/expert/kb.json` (63 resorts, 34 guides and rankings, 12 months, atolls) and never invents prices.
7. The Expert has a browser fallback with no AI (same retrieval, `assets/retrieve.js`) for when AI is unavailable or the free quota is used up.
8. Resort cards inside answers show a photo, the score, the transfer and a Check prices button via CJ (sid=maldivesscore-expert).
9. It answers in the user's language and handles EN/ES/DE/IT/FR synonyms in retrieval.
10. A rate limit of 25 questions per 10 minutes per IP; questions are capped at 500 characters.
11. The /expert/ page has WebApplication + FAQ schema and a crawlable "what it knows" section.
12. Nav and footer link to the Expert. The nav no longer wraps at 900–1366 px.
13. ROADMAP.md: the 100-gap list (sections A–H), ranked, which drives batches 19–30.

## Batch 19 (30-nov, evening): roadmap items 2, 3, 5, 10, 61, 65, 78, 82, 84, 88, 89
1. Sitemap index plus 7 sitemaps by type (pages, rankings, guides, atolls, comparisons, months, resorts). The lastmod date only changes when a page's content changes (`lastmod.json`).
2. `indexnow.py` pings Bing, Yandex and IndexNow with only the URLs that changed.
3. Build guard `check_seo()`: unique titles and descriptions, canonical = own URL, no duplicate robots tags, no orphan pages. It already caught two robots tags on /search/ and /shortlist/ and one on 404, all fixed.
4. Self-hosted fonts: Inter and Fraunces under the OFL licence. No more Google Fonts request (faster LCP, no third-party call).
5. Organization schema on the home page (logo, publishing principles, corrections policy).
6. Resort titles carry the search intent: "X Review 2026: Villas, Food, Reef & Transfer (score)".
7. Maldives Expert: a "Share this answer" link (/expert/?q=), voice input (mic button), and the retrieve.js import is versioned (assets have a 1-year immutable cache). Permissions-Policy now allows the microphone on our own origin.
8. The 404 page links to the Maldives Expert.
9. Nav buttons no longer wrap at 1366 px.

## Batch 20 (30-nov, night): roadmap items 8, 11, 12, 13, 14, 16, 17, 18, 20, 28 (partly) + 4, 6, 7 prepared for Carlos
1. Build fix: the public update log crashed the build on the Batch 19 heading ("30-nov" date, numbered list). The parser now reads both date styles and numbered lists.
2. New `facts.json`: official-source facts for the top 8 resorts (Four Seasons Landaa Giraavaru, Soneva Fushi, Soneva Jani, JOALI Maldives, Velaa, Six Senses Laamu, Waldorf Astoria Ithaafushi, Gili Lankanfushi), researched on the resorts' own websites and press sites. Every object has its source URL; prices are stripped by rule.
3. Villa sub-pages: every category with size (m²), private pool, bedrooms, setting and occupancy as published (109 categories), plus a "What each villa is like" list. On mobile the table turns into cards.
4. "Which villa to book" verdict on villa pages: entry pool villa, cheapest overwater, most beach space, smallest multi-bedroom — worked out from the official sizes.
5. Restaurant sub-pages: 74 venues with cuisine, meals or hours, setting and dress code; official meal plans where the resort publishes them.
6. Getting-there, reef & diving, kids, spa & gym and facilities sub-pages: official transfer rules (daylight seaplanes, luggage), house reef, dive centre (operator, PADI, courses, named sites), kids club ages/hours/free/teen/babysitting, spa/gym/tennis/padel/golf, key facts and sustainability programmes — each block with its sources and "checked" date.
7. FAQ sub-pages get up to 13 new fact-based answers per resort (villa sizes, pools, meal plans, kids-club ages, dive operator, cuisines, overwater dining, dress code, multi-bedroom villas, spa, sports, sustainability). Indexable sub-pages: 0 → 19 of 819 (they pass 600 words of resort facts).
8. Resort pages: new "Official facts at a glance" box linking to each sub-page.
9. New open data section /data/: Maldives resort transfer-time table and house reef ranking, all 63 resorts, CSV downloads, CC BY 4.0, Dataset schema, suggested citation. Linked from the footer, atoll pages, month pages and the seaplane, near-airport, how-to-choose, house-reef and diving guides.
10. Atoll pages: "transfer and house reef" table for that atoll. Month pages: "Plan with our data" box with an Expert link for that month. Villa-types guide links every official villa table.
11. vs pages: "Official facts side by side" (villa count, sizes, pools, venues, kids club, dive centre) when both resorts have official facts.
12. Maldives Expert: the new facts flow into kb.json (`of` field), are searched by retrieve.js and passed to the AI as "Official facts (resort website)"; new suggestion "How big are the villas at JOALI Maldives?". Fixed a 59 px sideways scroll on /expert/ at 390 px.
13. docs/NEEDS-CARLOS.md: domain-move plan with the ready 301 middleware, Bing steps, the 20 URLs to submit in Search Console, outreach email and forum drafts (not sent), author-page decision.
14. Fact correction: JOALI Maldives kids' club was "all ages"; it is ages 4–12 and free (joali.com). Kids'-club lines for Four Seasons Landaa, Six Senses Laamu, Waldorf Astoria and Soneva Jani now carry the official ages. The Expert now reads kids, transfer and meal-plan facts first.

## Batch 21 (30-nov, night): roadmap items 19, 21, 22, 32, 33, 34 + 11–18 and 28 extended to 16 resorts
1. Official facts for 8 more resorts in `facts.json` (Amilla, Sirru Fen Fushi, Cheval Blanc Randheli, JOALI BEING, One&Only Reethi Rah, Anantara Kihavah, Kandolhu, Six Senses Kanuhura): 85 villa categories, 56 venues, transfer rules, house reefs, dive centres, kids' clubs, spas and sustainability programmes, each with its official source URL. Conflicts on official pages are kept as notes, never resolved by guessing.
2. New `prices.json` + `prices.py`: dated Booking.com from-prices (2 adults, 3 nights, USD) for a February, May and August 2027 stay, captured 30 Nov 2026 with the Booking.com connector — 52 of 54 Booking resorts. Every figure shows its stay dates and capture date and is labelled "snapshot, not a quote".
3. Price snapshot panel on every resort page and best-time sub-page (with the seasonal saving in %), and a same-day price comparison against similar resorts on every alternatives sub-page.
4. New open dataset /data/price-seasonality/ (CSV, CC BY 4.0, Dataset schema): every resort's three-season price, peak-to-low drop, medians.
5. vs pages: price snapshot for both resorts. Atoll pages: price table for that atoll. February, May and August month pages: median price and the 8 best-scoring resorts with their dated price. Best-time, budget and meal-plan guides link the price dataset.
6. New "for couples and honeymooners" block on restaurant sub-pages (overwater pool villas, dinner over the water or on the sand, adults-only and in-villa dining, spa), derived only from the official facts (roadmap 19).
7. New guide: Maldives taxes and fees explained — 10% service charge, 17% T-GST, US$12 green tax, a worked example, how to spot pre-tax prices, cheapest snapshot resorts.
8. New guide: Maldives visa & entry requirements — visa on arrival, IMUGA within 96 hours, passport validity, yellow fever, customs bans, alcohol rules (airport operator + UK Foreign Office). No visa fee quoted: no official page we read states one.
9. Maldives Expert: price snapshots flow into kb.json as their own field (`px`) and the AI may quote them only with dates and the "snapshot" label; the new guides' answers are in kb.json; new suggestions "Do I need a visa for the Maldives?" and "What did Soneva Fushi cost in August?".
10. Consistency: resort cost FAQs, the home FAQ and the methodology page no longer say "we never quote prices" — they point to the dated snapshot. Indexable sub-pages: 19 → 50 of 819.

## Batch 22 (30-nov, late night): roadmap items 31, 35, 39, 48, 51, 98 + 11–18, 19, 28 extended to 24 resorts
1. Official facts for 8 more resorts in `facts.json` (Ritz-Carlton Fari Islands, Conrad Rangali, St. Regis Vommuli, Vakkaru, Four Seasons Kuda Huraa, Patina, The Nautilus, Emerald): 87 villa categories, 69 venues, transfer rules, house reefs, dive centres, kids' clubs, spas and sustainability programmes, every object with its official source URL. Conflicts between official pages are kept as notes; expired offers, award claims and a third-party dive listing were dropped. Facts now cover the top 24 resorts (281 villa categories, 199 venues).
2. Facts loader hygiene: null/empty values are stripped so a missing size or bedroom count shows "—", never "None".
3. New `travel.json` (Trans Maldivian Airways, Manta Air, IEC World Plugs, Velana airport, visitmaldives.com, CAA Maldives) — the source for the new planning guides and the Maldives Expert.
4. New guide: Maldives seaplane guide — check-in, Noovilu terminal, daylight-only rule and 15:30 landing cut-off, 20 + 5 kg luggage table for both operators, weather/delay rules, every resort's own transfer rules, every seaplane resort by flight time (roadmap 35).
5. New guide: Maldives overwater villas — every overwater category at 24 resorts from official pages, smallest and largest, resort-stated details, 7 checks before booking (roadmap 48).
6. New guide: Maldives with a baby or toddler — kids' clubs that take under-fours, ages/hours/babysitting table, minimum-age resorts, shortest transfers, questions to ask (roadmap 39).
7. New guide: Maldives packing list — 230 V and plug types, the 25 kg seaplane limit, money, reef-safe sunscreen advice, resort dress codes, drone permits, checklist (roadmap 51).
8. New guide: How much does a Maldives trip cost — dated Booking.com medians by season and price band, tax maths, meal plans; transfer and flight prices deliberately not quoted (roadmap 31).
9. Every page type: resort getting-there, villas and kids sub-pages link the new guides; home FAQ (seaplane, cost), month pages, atoll price panels, vs/alternatives price tables, best-for "read next" (overwater, no-seaplane) and guide data panels point to them. Fixed a 32 px horizontal overflow on long fact lists at 390 px (`.kv` grid).
10. Maldives Expert: the 8 new resorts' facts and the 5 guides' answers flow into kb.json. Indexable sub-pages: 50 → 82 of 819. Roadmap 98 (public corrections log) confirmed live at /corrections/.

## Batch 23 (30-nov, late night): roadmap items 24, 36, 40, 55, 76 (partly) + 11–18, 19, 28 extended to 31 resorts
1. Official facts for 7 more resorts in `facts.json` (InterContinental Maamunagau, Lily Beach, Milaidhoo, Raffles Meradhoo, Kudadoo, COMO Maalifushi, Constance Halaveli): 55 villa categories, 51 venues, transfer rules, house reefs, dive centres, kids' clubs, spas and sustainability, each with its official source URL. Conflicts between official pages kept as notes (e.g. Raffles Royal Residence size left blank, COMO Residence 12 vs 13 guests). Award claims and prices dropped. Kuda Villingili held back: its pages could not be read normally, so it waits for the next batch. Facts now cover the top 31 resorts (336 villa categories, 250 venues).
2. New guide: Malé Velana airport guide — T1 (opened July 2025), T2 domestic, Noovilu seaplane terminal, IMUGA within 96 h, customs, lounges, SIM cards, ferry and bridge to Malé, the 15:30 seaplane cut-off; 44 facts from MACL, Maldives Immigration, the President's Office and Visit Maldives (roadmap 36). Conflicting capacity figures and outdated lounge lists are flagged, not repeated as fact.
3. New guide: Maldives for solo travellers — rooms priced for two, social, diving, surf, wellness, short-transfer, value and adults-only picks from our scores plus official yoga facts (roadmap 40).
4. New guide: Maldives glossary — 46 terms (thila, kandu, giri, faru, finolhu, atoll names, T-GST, green tax, IMUGA, bodu beru…), each with an authoritative source (Visit Maldives, gov.mv, MIRA, MMA, the national biodiversity report, FAO, gov.uk, PADI) (roadmap 55). New `glossary.json`; airport facts in `travel.json`.
5. Resort sub-pages: "Your arrival, step by step" timeline on all 63 getting-there pages (land → customs → seaplane terminal / domestic terminal / jetty → resort), built from the airport and TMA rules (roadmap 24). Indexable sub-pages: 82 → 102 of 819.
6. Resort pages: the "Official facts at a glance" box links to the arrival timeline.
7. vs pages: transfer row in "Official facts side by side" and a link to the airport guide. Atoll pages: glossary pointer in the at-a-glance box. Month pages: airport and solo-travel guide links. Home FAQ: new "What do I need to know about Malé airport?".
8. Best-for bug fix: the "Read next" map had duplicate keys, so /best/surf/ pointed to the atolls guide and /best/diving/ to the house-reef guide; surf now reads the surfing guide, diving the manta/whale-shark guide, no-seaplane the airport guide.
9. Maldives Expert: the 7 new resorts' facts, all 44 airport facts and the 46 glossary terms flow into kb.json; new suggestions "What is a thila?" and "I land at 17:00 — can I still take a seaplane?".
10. Roadmap 76 checked: guides already have a sticky table of contents with scroll spy; resort pages still to do.

## Batch 24 (30-nov, night): roadmap items 42, 43, 44, 46, 47, 52, 53, 96 + 11–18, 19, 28 extended to 38 resorts
1. Official facts for 7 more resorts in `facts.json` (Baros, Sun Siyam Iru Fushi, Le Méridien, COMO Cocoa Island, OZEN RESERVE Bolifushi, LUX* South Ari Atoll, W Maldives): 57 villa categories and 59 venues, each with its official source URL. Conflicts kept as notes (Sun Siyam website vs factsheet sizes and SSI/PADI, LUX 193 vs 180 villas, OZEN brochure sizes, Le Méridien airport distance). Kuda Villingili again held back (official site unreadable). Facts now cover the top 38 resorts.
2. New guide: Maldives marine-life calendar — month table for reef and oceanic mantas, whale sharks, turtle nesting, hammerheads, blue whales and coral spawning, plus 40 facts from visitmaldives, Manta Trust, Olive Ridley Project, MWSRP, CMS, IWC, NOAA and PADI; source conflicts on Hanifaru season and turtle nesting shown, not hidden (roadmap 42).
3. New guides: liveaboards (Tourism Act safari-vessel category, 2003 diving regulation: 30 m, no deco, no solo, 12 h before flying), fishing (pole-and-line, shark ban 2010, rays protected 2014, turtles, whale sharks) and sandbank / picnic-island trips (EPA protected areas, sand movement) (roadmap 46, 44, 43). New `ocean_facts.json`.
4. New guide: wellness & yoga retreats — spa, yoga and facilities for every resort with official facts, plus our wellness picks (roadmap 47).
5. New guide: health & safety — 911, Malé hospitals, the Ministry of Tourism's five hyperbaric sites, insurance, controlled medicines, dengue, sun, currents; UK/Australia/Canada advice; the 911 vs old 119/102/118 conflict flagged (roadmap 52). New `safety.json`.
6. New guide: etiquette, dress code and Ramadan 2027 with the 2027 public-holiday table (moon-dependent dates marked tentative) (roadmap 53).
7. Resort sub-pages: every reef & diving page gets "Diving safely from <resort>": the two nearest hyperbaric sites with an approximate straight-line distance, the national diving rules, protected species and an atoll-specific marine note (Hanifaru, South Ari whale sharks, Raa and North Malé manta sides, Rasdhoo hammerheads). Spa & gym pages link the wellness table. Indexable sub-pages: 102 → 130 of 819.
8. How we score: worked example table for the #1 resort — sub-score × weight with the official evidence behind each criterion (roadmap 96).
9. Month pages link the marine calendar and the etiquette/Ramadan guide; atoll pages link the marine calendar; home FAQ adds "When can I see mantas and whale sharks?". vs pages gain the 7 new resorts' official facts automatically.
10. Maldives Expert: the 7 resorts' facts and all 157 new guide facts (marine, liveaboard, fishing, sandbank, health, etiquette, 2027 holidays) flow into kb.json; new suggestions "nearest hyperbaric chamber" and "Ramadan 2027". CSS: new scrollable `.tblwrap/.tbl` tables (fixed a 390 px overflow).
11. Expert bug fix: the live test answer linked /resorts/kuredu/, a resort we do not cover; /api/ask now strips links to resort pages that are not in kb.json.

## Batch 25 (30-nov, night): roadmap items 41, 49, 50, 54, 86, 99 + 11–18, 19, 28 extended to 45 resorts
1. Official facts for 7 more resorts in `facts.json` (Huvafen Fushi, Jumeirah Olhahali Island, Heritance Aarah, Kuramathi, Hilton Maldives Amingiri, Siyam World, Mirihi): 62 villa categories and 79 venues, each with its official source URL. Conflicts kept as notes (Siyam World 54 ha vs 54 acres, Heritance villa counts, Jumeirah 5 vs 6 venues, Mirihi residence 230 vs 180 m², Kuramathi factsheet vs current site). Rebrands recorded from official sites: Kuramathi now trades as Niva Kuramathi Maldives, Mirihi as V Villas Maldives at Mirihi – MGallery. Jumeirah's announced 2026 refurbishment noted. Facts now cover the top 45 resorts.
2. New guide: Maldives weather by month — WMO 1991–2020 climate normals for Malé/Hulhulé, Gan and Hanimaadhoo (max/min °C, rain, rain days, sunshine), NOAA Coral Reef Watch sea temperature by month, the two monsoons with every official dating (roadmap 41). New `climate.json`.
3. Every month page (12) gets a "climate normals" panel: the three stations for that month plus the sea temperature, linked to the weather guide (roadmap 41).
4. New guide: climate change and reef health — elevation, IPCC/World Bank sea-level projections, the 1998, 2016 and 2024 bleaching events, the 2026 Coral Reefs study (central atolls −40%, Huvadhoo spared), recovery, 93 protected areas, NDC targets, what visitors can do; 40 facts, source conflicts shown (roadmap 50).
5. New guide: all 20 Maldives atolls — administrative and geographic names, codes, capitals and inhabited islands from the 2022 census, highlights from Visit Maldives/UNESCO, and the resorts we rank in each (roadmap 54). New `atolls.json`. Visit Maldives' "UNESCO World Heritage" claim for Hukuru Miskiiy not repeated (it is on the Tentative List only).
6. New guide: Maldives vs Seychelles vs Mauritius vs Bora Bora vs Bali — islands, land area, airports, entry rules, tourist taxes, currency, time zone and seasons from tourism boards, immigration and revenue authorities; cells we could not verify say so (roadmap 49). New `compare.json`.
7. Atoll pages: new "in official records" box (admin atoll, code, capital, inhabited islands); resort location sub-pages show it too (excluded from the 600-word indexing count because it is shared text); resort "Official facts at a glance" and vs "Official facts side by side" gain the official atoll name and code.
8. Best-for pages get a second "Also useful" guide (reef health for snorkelling/diving, the destination comparison for overwater/honeymoon, weather for surf/value/families, all atolls for no-seaplane). Home FAQ: new "Maldives or Seychelles…?" and "Are the reefs still healthy?", weather link on "best time".
9. New /press/ page (roadmap 99): site numbers, free datasets and tools to cite, how to cite, method summary, logo; linked in the footer and sitemap. Public contact address waits for the domain (needs Carlos). ImageObject schema with Booking.com credit on resort pages and photo sub-pages (roadmap 86).
10. Maldives Expert: 7 resorts' facts, all 180 climate-normal lines, 40 reef/climate facts, 21 atoll records and 44 comparison facts flow into kb.json; new suggestions "How much does it rain in July?" and "Maldives or Seychelles for a honeymoon?".
11. Bug fixes at 390 px: the "Nearest resorts" table on every location sub-page overflowed by ~95 px (now scrolls in its own box); long source names in fact lists now wrap. Indexable sub-pages: 130 → 152 of 819. Roadmap: 57/100 done.

## Batch 26 (1-dec): roadmap items 23, 26, 37, 38, 45, 73, 97 + 11–18, 19, 28 extended to 54 resorts
1. Official facts for 9 more resorts in `facts.json` (Coco Bodu Hithi, Niva Kurumba, Park Hyatt Hadahaa, Anantara Dhigu, Westin Miriandhoo, Finolhu, Constance Moofushi, Banyan Tree Vabbinfaru, Vilamendhoo): 64 villa categories and 70 venues, each with its official source URL. Conflicts kept as notes (Coco Bodu Hithi 5/6/9 villa types, Anantara Dhigu 110 vs 115 villas and venues shared with Veli, Park Hyatt Kaadedhdhoo vs Kooddoo, Moofushi 25 vs 35 min seaplane, Vilamendhoo 2 vs 3 pools). Park Hyatt's total transfer time is not published as one figure, so none is shown. Facts now cover the top 54 resorts (only Kuda Villingili, unreadable, and 8 resorts at the bottom of the ranking remain).
2. New guide: Maldives local islands, island by island — 16 islands (Maafushi, Thulusdhoo, Huraa, Himmafushi, Gulhi, Guraidhoo, Dhiffushi, Fulidhoo, Rasdhoo, Ukulhas, Thoddoo, Mathiveri, Dhigurah, Dhangethi, Fenfushi, Hangnaameedhoo) with atoll, census 2022 population and 154 facts from Visit Maldives, its 2025 destination guide and the Bureau of Statistics; source conflicts (alcohol wording, Dhangethi population) shown (roadmap 37). New `islands_surf.json`.
3. New guide: Maldives on a budget — real, dated Booking.com prices for 50 well-reviewed guesthouses on six islands (Feb 2027, 2 adults, 3 nights, captured 1 Dec) next to the 10 cheapest resorts we rank in peak and low season; guesthouse links go through CJ (roadmap 38). New `guesthouses.json`.
4. New guide: Maldives surf breaks, break by break — 35 breaks with direction, level, nearest island/resort and access rules, plus season, etiquette and board rules; Visit Maldives vs resort season conflicts shown; Tombstones and Kates left out (no official source) (roadmap 45).
5. Resort pages: "What Booking.com guests say" — praise and drawbacks paraphrased from the Booking.com connector, beside the guest score and review count, single-guest points labelled "one review" (9 resorts; roadmap 23). Also on the Scores & reviews sub-page. New `reviews.json`, `reviewthemes.py`.
6. Resort pages: "What's new" — dated, sourced renovations, rebrands and closures from official pages (Conrad Muraka back 15 Dec 2026, W Maldives reopened 2025, Jumeirah Olhahali refurbishment, Constance Halaveli renovation, Coco Bodu Hithi restaurant closure, Kuramathi and Mirihi rebrands) (roadmap 26). New `whatsnew.json`.
7. Every fact block on resort pages and sub-pages now says "last verified <date>" per resort with its source links (roadmap 97).
8. Mobile bottom nav (Search · Expert · Shortlist · Prices) on pages without their own sticky price bar (roadmap 73).
9. Every page type: atoll pages get "Local islands and surf" (islands with population and guesthouse from-price, named breaks linked); month pages get a surf-season and local-island note (February adds the guesthouse median); best-for surf/value "Also useful" now point to the surf-break and budget guides; older surf, local-island, budget, trip-cost, solo and manta guides get a "Go deeper" panel; home FAQ adds "Can I stay on a local island instead of a resort?".
10. Maldives Expert: the 9 resorts' facts, review themes, what's-new items, 154 island facts, 68 surf facts and 50 guesthouse snapshots flow into kb.json; new suggestions "Cheapest guesthouse on Maafushi?" and "Which surf break suits a beginner?". Indexable sub-pages: 152 → 180 of 819. Roadmap: 64/100 done.

## Batch 27 (1-dec): roadmap items 66, 68, 69, 71, 74, 75, 77, 79, 80, 85 — site-wide UX layer
1. Breadcrumbs on every page (visible + BreadcrumbList schema; the home, rankings hub, guides hub, compare, vs hub, search and other hubs were missing them) and a "Next best page" block at the end of every page, chosen per page type: resort → next sub-page / closest-rival head-to-head / its atoll; best-for → #1 resort / compare top 3 / when to go; atoll → best resort / compare its top 3 / atoll map; month → best resort that month / next month / price seasonality; guide → its top resort / next guide / Expert; vs → winner / three-way compare / all head-to-heads (roadmap 75). New `batch27.py` wraps write() so every page gets it.
2. Dark mode: follows the system setting, 🌙/☀️ toggle in the header (remembered per device), no flash on load; every white panel, table, chip, form and the bottom nav re-themed; tinted boxes (pros/cons, notes, month strips) keep their tint with dark text; prints always in light (roadmap 74).
3. Search finds every resort sub-page (819) and the answers from every visible FAQ (home, rankings, atolls, months, guides, resort overview and FAQ pages) through a second, lazy index (`search-deep.json`, ~110 KB gzipped, loaded after the main index so typing is never slowed); answers show a snippet in the results and get their own "💬 Answers" tab on /search/ (roadmap 77).
4. Compare tool takes 4 resorts (tray, typed picker, presets, "compare my saved" and radar with a 4th colour) and adds official rows from facts.json: villa categories, villa size range (m²), categories with a private pool, largest villa occupancy, official restaurant count, spa & gym (roadmap 69).
5. Shortlist → "Print my trip plan": one printable page with your dates and nights, a table of the saved resorts (score, guest score, atoll, transfer, late-arrival rule, price band), resort-by-resort best months / house reef / kids' club / dated Booking.com price snapshot, and the tax maths for your party (green tax total computed) (roadmap 79).
6. Trip dates travel in links: `?ci=&co=&ad=&ch=` on any URL sets the dates on the new device, and the shortlist share link now carries list + dates — the cross-device sync without accounts (roadmaps 66, 68; date-filled CJ deep links already existed since Batch 13).
7. Quiz result → "📤 Share my result": a 1200×630 PNG card drawn on the device (top 3 matches with scores) shared through the phone's share sheet, or downloaded with the link copied on desktop; the link reopens the same matches (roadmap 71).
8. Offline / installable: service worker (network-first pages with an offline copy, cache-first versioned assets, never touches /api/), /offline/ fallback page, richer web manifest (id, scope, description, category) (roadmap 80).
9. Schema guard: FAQPage JSON-LD is filtered at build time to questions visible on the page (0 hidden questions found across 664 pages); no AggregateRating anywhere, the only Review is MaldivesScore's own editorial rating with its author (roadmap 85).
10. Maldives Expert: new "MaldivesScore tools" knowledge doc (shortlist, share-with-dates, trip plan, 4-way compare, dark mode, offline, deep search) and suggestion "Can I print my shortlist as a trip plan?". Indexable sub-pages unchanged at 180 of 819 (this batch was UX, no new resort facts). Roadmap: 74/100 done.

## Batch 28 (1-dec): roadmap items 58, 59, 67, 70, 87 + 25 (partial) — resort finder map, trip planner, deeper sub-pages
1. New /map/ resort finder (roadmap 70 + 67): all 63 resorts on a two-panel map of the atolls (north/central and south at the same scale) drawn from listing coordinates, with filters that combine — budget per night (dated Booking.com snapshots, Feb/May/Aug 2027), transfer type, maximum transfer time, travel month (re-ranks by month fit and uses the nearest price season), atoll, adults only, kids' club, top house reef (8+/10), all-inclusive option, overwater villas, guest score 9+. Filters live in the URL (shareable), map dots and list highlight each other, "Compare the top 4" link, shortcuts, FAQ. Server-rendered list, so it works without JS. New `assets/finder.json`.
2. Trip planner on /expert/#plan (roadmap 59): month + nights + who's going + nightly budget + priority + no-seaplane → 5 ranked resorts with the month reason, a room-only estimate (snapshot × nights, labelled before transfers and taxes), Check prices (CJ), compare/map links and a one-tap "Ask the Expert about this shortlist".
3. Maldives Expert (roadmap 58): every resort the answer links now gets a photo card with Check prices (max 3), not only the server picks. New kb.json doc on the finder, planner and local maps; new suggestion "Plan a family trip in August under $800 a night".
4. Location sub-pages (roadmap 25, partial): local SVG map around each resort with the resorts we score nearby (tap to jump to their map), Velana airport (or a direction arrow with distance) and the Ministry of Tourism hyperbaric sites, plus a resort-specific paragraph with distances. Dive sites, sandbanks and local islands wait for verified coordinates.
5. Alternatives sub-pages: new "When to pick an alternative instead" — for 6 alternatives, where each scores higher or lower (with the sub-scores), transfer difference, villa count and restaurant count from official facts, adults-only/kids' club differences and the Booking.com guest-score gap. All 63 alternatives pages now pass the 600-word bar.
6. Reef & diving sub-pages: new "How the reef compares with its neighbours" — the five nearest resorts with distance, reef score and their official dive centre/affiliation. 52 of 63 now pass the bar. Indexable sub-pages: 180 → 265 of 819.
7. Internal linking (roadmap 87): build-time rule — every resort overview links its atoll, month pages, every best-for list where it ranks top 10 (with its position) and 5+ rivals, plus its atoll on the map; every guide links at least 10 resorts (guides below that get "Resorts to read next" from the matching best-for ranking). Verified: 0 resorts and 0 guides below the bar.
8. Every page type gets an entry into the finder: home (button), atolls hub and each atoll (pre-filtered), each best-for list (pre-filtered: families → kids' club, honeymoon → adults only, snorkelling/diving → top reef, no-seaplane → boat/flight transfers…), each month (ranked for that month + planner link), each vs page, footer.
9. Bug avoided: the planner first reused the class name of the printable trip plan (hidden on screen); renamed. Green-tax wording in the planner matches the KB (US$12 per guest per night, 10% service charge, 17% T-GST).
10. Tested headless Chrome at 390 px and 1366 px: /map/, location, alternatives, reef & diving, /expert/ planner — no horizontal overflow, no JS errors. Roadmap: 79/100 done (+25 partial).

## Batch 29 (1-dec): roadmap items 27, 30, 90 + 15, 81 (partial) + 62, 100 prepared (need Carlos)
1. Accessibility on every resort page and facilities sub-page (roadmap 27): official statements for 12 resorts from their own/brand pages (Amilla's Inclucare detail; Marriott pages saying no accessible rooms can be booked online shown as written), accessibility features named by Booking.com for 54 resorts, accessible villa categories from fact sheets, plus Velana airport, Manta Air and TMA assistance rules. New `access.json`.
2. New guide: Accessible Maldives resorts — every resort we score in one table (level, Booking.com features, official statement, transfer), what resorts officially say, airport/seaplane rules, questions to ask before booking.
3. Official video on 27 resort pages and their photo sub-pages (roadmap 30): resort or group YouTube channels only, each verified through YouTube oEmbed `author_name`; click-to-load with youtube-nocookie (no thumbnail hotlinking, nothing loads before you press play). New `videos.json`.
4. House reef in detail (roadmap 15, partial): entry points, drop-off, depth, currents/tides, guided options and named marine life from official pages for 13 of the top 20 resorts, on the resort page and the reef & diving sub-page. Conflicts kept (Anantara Kihavah "Yellow" vs "Golden" Wall). New `housereef.json`.
5. Best-time sub-pages: "<resort> month by month" — month-fit score, rank among all 63 that month and the reason, dated Booking.com price snapshots for Feb/May/Aug with the % gap, and the nearest WMO climate station with its driest/wettest month and rain in the resort's best months. 26 best-time pages now pass the 600-word bar. Indexable sub-pages: 265 → 302 of 819.
6. Performance (roadmap 81, partial): exactly one high-priority (LCP) image per page — others lazy; GA4 and Clarity load after the page is idle. Core Web Vitals (LCP, CLS, INP) now reported to GA4 as a `web_vitals` event per page type (roadmap 90). Booking photo URLs are not resized: the connector forbids building image URLs, so no srcset.
7. Every page type: home FAQ adds "Which resorts are wheelchair accessible?" and a duplicated "local island" question was removed; vs pages get a reef-detail / accessibility / official-video row table; atoll pages list resorts with published house-reef detail and the most accessible ones; best-for pages get "Go deeper on the top picks" (videos, reef detail, accessibility); month pages get "Watch before you book" for that month's top resorts.
8. Maldives Expert: house-reef detail, accessibility (official + Booking.com) and video facts flow into each resort's kb.json doc; transport assistance facts into the guide; new suggestion "Which resorts are wheelchair accessible?".
9. Expert question log (roadmap 62) and moderated "I stayed here" tips (roadmap 100) built: `/api/ask` logs anonymised questions and `/api/questions` ranks them; `/api/tip` + a form on every reviews sub-page store pending tips. Both stay off until Carlos binds the KV namespaces (steps in docs/NEEDS-CARLOS.md).
10. Tested headless Chrome at 390 px and 1366 px on 13 changed pages (home, resort, facilities, best-time, reef, photos, reviews, guide, vs, atoll, best-for, month, Expert): no overflow, no JS errors, video plays on click. Roadmap: 82/100 done.

## Batch 30 (1-dec): roadmap items 91, 83 (partial) + 29 checked — Spanish edition
1. Spanish edition at /es/ (roadmap 91, first part): Spanish home with the full ranking of all 63 resorts, top-3 cards with Booking.com photos, six "por tipo de viaje" lists, method and how we make money, FAQ with schema. Separate tree, `lang="es"`, Spanish header, bottom nav and footer. New `es.py`.
2. 20 Spanish resort pages (/es/resorts/<slug>/) for the top 20: translated editorial text (why, best for / skip if, spa & gym, kids' club, house reef, pros/cons, restaurant styles) in new `es_resorts.json`; same verified facts and sources as the English pages; villa and restaurant names kept as officially published; score bars, Booking photos, dated Booking.com price snapshot, transfer with the TMA daylight/15:30 rule, best months, alternatives, FAQ + Hotel/Review/Breadcrumb schema, CJ "Ver precios" links (sid es-resort-*).
3. Three Spanish guides + hub (/es/guias/): best time month by month (season, demand, note and top 3 resorts per month, atoll differences, mantas, surf), visa & entry (visa on arrival, IMUGA within 96 h, passport, customs, alcohol, late-arrival resorts), taxes (10% service, 17% T-GST, US$12 green tax, worked example, cheapest from-prices snapshot) — same official sources as the English guides.
4. hreflang (roadmap 83, partial): en / es / x-default alternates on both sides of every pair, visible "🇪🇸 Leer en español" link on the English pages that have a Spanish version, and a "🇪🇸 En español" link in the footer of every English page. New `sitemap-es.xml` (25 URLs).
5. Build checks extended: the a11y guard accepts `lang="es"`; links, a11y and SEO checks pass with the Spanish pages (unique titles/descriptions, self canonicals, no orphans).
6. Maldives Expert: Spanish guide docs (with their FAQ facts) and a "MaldivesScore en español" doc listing the 20 Spanish resort pages go into kb.json; each translated resort doc gets its `es` path. The Expert already replies in the user's language.
7. Roadmap 29 (15+ photos) checked: the Booking.com connector returns at most 5 photos per property and trivago 1, so it stays partial until a new licensed photo source exists.
8. Tested headless Chrome at 390 px and 1366 px on /es/, two Spanish resort pages, the three guides, the hub, an English resort page and home: no horizontal overflow, no JS errors. Indexable sub-pages unchanged at 302 of 819. Roadmap: 82/100 done (+ 91, 83 partial).

## Batch 31 (1-dec): roadmap items 83, 91 + 92, 93 (partial) + 72 prepared (needs Carlos) — German and Italian editions
1. German edition at /de/ (roadmap 92): home with the full ranking of all 63 resorts, top-3 cards with Booking.com photos, six "Nach Reiseart" lists, method, FAQ with schema; 20 German resort pages (/de/resorts/<slug>/) with translated editorial text (new `de_resorts.json`), the same verified facts and sources, dated Booking.com price snapshot, TMA daylight/15:30 rule, CJ "Preise ansehen" links (sid de-resort-*); Ratgeber hub + 3 guides (beste Reisezeit, Visum/IMUGA, Steuern & Gebühren) with the same official sources.
2. Italian edition at /it/ (roadmap 93): the same page set — home + full ranking, 20 resort pages (new `it_resorts.json`), guide hub + 3 guides (periodo migliore, visto/IMUGA, tasse), CJ links with sid it-resort-*.
3. New generic edition engine `lang.py` + language packs `lang_de.py`, `lang_it.py`: next languages (or resorts 21–63) only need a pack/JSON, no new page code.
4. Spanish edition finished (roadmap 91): all 63 resorts now have a Spanish page (43 new entries in `es_resorts.json`, translated from the English editorial text and details.json; names kept as published); the Spanish ranking no longer links any resort to English.
5. hreflang (roadmap 83): one cluster en/es/de/it/x-default written into every member page after all editions are built (replaces the per-language links), the English pages show "🇪🇸 Leer en español · 🇩🇪 Auf Deutsch lesen · 🇮🇹 Leggi in italiano", footers link the other editions. New sitemaps `sitemap-de.xml`, `sitemap-it.xml`; Spanish sitemap grows to 68 URLs.
6. Price-drop alerts (roadmap 72, prepared): double opt-in form on every resort page and best-time sub-page, `/api/alert` with email confirmation, one-click unsubscribe, rate limit and honeypot; hidden until Carlos adds the ALERTS KV binding, a Resend key and a sender (docs/NEEDS-CARLOS.md). No email is ever sent without the reader confirming.
7. Every page type: home FAQ adds "Is MaldivesScore available in other languages?"; month pages get "This month in Spanish, German or Italian" (links to the translated best-time guides); best-for pages link the translated rankings; atoll pages link the translated when-to-go guides; vs pages link both resorts' ES/DE/IT reviews; resort pages and best-time sub-pages get the price-alert box.
8. Maldives Expert: German and Italian guides (with their FAQ facts) and an edition doc per language flow into kb.json; each resort doc carries its es/de/it paths, and the Expert now links the Spanish/German/Italian page when the question is in that language.
9. Build checks: the a11y guard accepts lang de/it; links, a11y and SEO checks pass with 906 pages (unique titles/descriptions, self canonicals, no orphans).
10. Tested headless Chrome at 390 px and 1366 px on /de/, /it/, a German and an Italian resort page, a German and an Italian guide, the German hub, two new Spanish resort pages, /es/, an English resort page, a month, a vs page, a best-for page and home: no horizontal overflow, no JS errors. Indexable sub-pages unchanged at 302 of 819. Roadmap: 84/100 done (+ 92, 93 partial).

## Batch 32 (1-dec): roadmap items 92, 93, 9 + 15 (partial) + 29, 94 checked (need Carlos) — every resort in German and Italian, listing terms everywhere
1. German edition complete (roadmap 92): the 43 remaining resorts translated into `de_resorts.json` — /de/resorts/ now has all 63 resort pages; the German ranking no longer links any resort to English.
2. Italian edition complete (roadmap 93): the same 43 resorts in `it_resorts.json` — all 63 /it/resorts/ pages; hreflang en/es/de/it now covers every resort.
3. Edition fix: a restaurant row with an empty translated style falls back to the official English style instead of showing a blank cell (Patina).
4. New `booking_terms.json` + `terms32.py`: the fine print each property publishes on its own Booking.com listing (captured 30 Nov 2026) for 54 resorts, paraphrased, with amounts, ages and dates exactly as listed — transfer fares (46 resorts priced), transfer rules, child rules, meal-plan and festive-dinner rules, booking conditions. Expired price periods (Vakkaru, Constance Moofushi) are left out.
5. Sub-pages: Getting there gets a transfer-price table + rules, Kids gets the listing's child rules, Restaurants gets meal-plan and gala-dinner rules, Facilities gets booking conditions and house rules, Best time gets a Christmas/New Year panel (22 resorts) and the atoll's marine seasons (Baa, South Ari, Raa, North Malé, North Ari). Indexable sub-pages 302 → 352 of 819 (getting-there 1 → 19, best-time 26 → 44, facilities 13 → 24, restaurants 45 → 48).
6. New open dataset /data/transfer-prices/ with CSV (CC BY 4.0): every listed seaplane, speedboat, yacht and domestic-flight fare, child fares, basis and validity, cheapest first; linked from /data/, every getting-there page and the guides.
7. House reef (roadmap 15): official detail for 7 more resorts ranked 21–30 (Four Seasons Kuda Huraa, Patina, The Nautilus, InterContinental Maamunagau, Lily Beach, Milaidhoo, Raffles Meradhoo) — 20 resorts now; only resort-domain sources.
8. Every page type: resort pages show a "Transfer cost" box (cheapest listed adult fare); best-for pages a transfer-cost table for their top 10; atoll pages transfer prices for their resorts; vs pages transfer cost side by side; the December month page lists the 22 resorts with festive gala rules; seaplane, seaplane-vs-speedboat and trip-cost guides show the real fare range (US$482–1,420 shared seaplane round trip, 13 fares); home FAQ answers "How much does a seaplane transfer cost?".
9. Maldives Expert: each resort doc carries its listed transfer fares and child/meal/booking rules; a new transfer-prices doc with the seaplane range and the cheapest fare per resort; German and Italian docs for all 63 resorts.
10. Roadmap check: 9 closed (all 63 resorts and all 46 guides cite official sources); 29 needs a photo licence (Booking connector gives max 5 photos, trivago 1) and 94 needs Search Console demand data — both marked "needs Carlos". Build checks pass (1,043 pages; links, a11y, SEO); headless Chrome at 390 px and 1366 px on 15 changed pages: no overflow, no JS errors. Roadmap: 87/100 done; open without Carlos: 15, 25, 81.

## Batch 33 (1-dec): roadmap items 15, 25, 81 closed — house reefs for 44 resorts, official spa/gym facts, sun times, local islands
1. House reef (roadmap 15, closed): official detail for 27 more resorts (24 ranked 31–63 plus COMO Maalifushi, Le Méridien, JOALI) — 44 of 63 resorts now show entry, depth, conditions, guided snorkels and named marine life with resort-domain sources; the other 19 were checked and publish nothing specific.
2. New `wellness.json`: spa (name, treatment rooms, overwater or not, hours), gym, yoga and wellness programmes for the top 32 resorts, from official resort pages and fact sheets only (resort superlatives and awards left out).
3. Spa & gym sub-pages: official table, quick answers (overwater spa? 24-hour gym? yoga? programmes?) and the spas at the nearest checked resorts. Indexable spa-gym pages 0 → 20.
4. Location sub-pages: calculated sunrise, sunset, daylight and sunset direction for four dates of 2027 at each resort's coordinates (NOAA equations, Maldives Time), plus a table of the 8 nearest resorts with distance, transfer and score. Indexable location pages 0 → 60.
5. Maps (roadmap 25, closed): the 6 local islands we cover (Maafushi, Thulusdhoo, Dhigurah, Ukulhas, Fulidhoo, Thoddoo) are plotted on every resort map from the centre of their Booking.com guest-house listings, with the nearest ones named and linked in the text; dive sites and sandbanks have no official coordinates, so they stay off.
6. Indexable sub-pages 357 → 444 of 819 (best-time 44 → 51 with a daylight line).
7. Every page type: resort pages get a "From the resort itself" box (house reef + spa in the resort's words); best-for gym-wellness/honeymoon get an official spa table and snorkelling/diving/families a house-reef access table; atoll pages list nearby local islands and which resorts have official reef/spa detail; vs pages compare reef entry, spa and gym in the resorts' own words; month pages show daylight on the 15th; the wellness guide lists yoga at 27 resorts; the local-islands guide lists the nearest scored resorts per island; home FAQ answers "Which resorts have an overwater spa?".
8. Maldives Expert: each resort doc now carries official spa/gym/yoga facts and its calculated sun times; house-reef detail for the 27 new resorts flows in automatically.
9. Performance (roadmap 81): off-screen resort cards and sub-page panels use `content-visibility:auto` with intrinsic sizes, so the browser skips rendering them until they scroll near; GA4 and Clarity now load on the first interaction (or 7 s after load). Live Lighthouse mobile went from 87/75/85/80/87 to 95/96/98/95/100 (home, resort, location sub-page, guide, Expert); TBT 410–610 ms → 10–190 ms; CLS 0.
10. Roadmap: 90/100 done; every item that does not need Carlos is now ✅ — next run is the final 100/100 audit. Checks: build passes (links, a11y, SEO); headless Chrome at 390 px and 1366 px on 13 changed page types: no overflow, no JS errors.

## Batch 34 (1-dec): final 100/100 audit — quality bar checked on every page type, failures fixed
1. Audit: a script checked all 63 resort pages, 13 rankings, 14 atolls, 317 vs pages, 12 month pages and 46 guides against the quality bar in ROADMAP.md, plus canonical, JSON-LD, meta description, single h1, next step and "CJ links only" on every English page.
2. Rule fix: 4 source links (budget-guesthouses guide and the ES/DE/IT tax guides) pointed straight to booking.com; they now go through the CJ link.
3. Guides: the contents list now builds from any `<h2>`, with or without an id — 23 guides that had none now have "In this guide" navigation.
4. Guides: six evergreen guides under 1,200 words now carry resort-by-resort tables from official data we already hold (facts.json, wellness.json, housereef.json): meal plans at 36 resorts, restaurant counts and unusual settings, spa/gym/yoga at 32, transfer modes and shortest times at 54, private-pool and no-kids'-club lists, the largest one-bedroom overwater pool villas, the top three per criterion and the largest entry villas. Word counts 739–1,183 → 1,410–2,178.
5. Key takeaways on those six guides are computed from the same data and flow into kb.json, so the Maldives Expert can answer them.
6. Every page with resort mini-cards: larger, separated "Check prices" tap targets (Lighthouse target-size).
7. Resort pages: the official-video button's accessible name now matches its visible text (label-content-name-mismatch).
8. Shortlist: the printable trip plan uses an h2, so the page keeps a single h1.
9. ROADMAP: "Final 100/100 audit" section with what was checked, fixed and the honest remaining gaps.
10. Checks: build passes (links, a11y, SEO); headless Chrome at 390 px and 1366 px on 17 pages: no overflow, no JS errors. Live Lighthouse mobile (performance/accessibility/best-practices/SEO): home 99/100/100/100, resort 93/100/100/100, location sub-page 98/100/100/100, guide 97/96→100 after the tap-target fix/100/100, Expert 100/100/100/100; CLS 0 and page weight 187–509 KB everywhere; LCP 1.4–3.3 s (the resort hero is the Booking.com photo we may not resize). Audit passed.

## Batch 35 (1-dec): closing run — 100/100 confirmed, hourly task should stop
1. Re-verified after the Batch 34 audit: `python3 build.py` passes (links, a11y, SEO), 1,135 pages, 1,134 sitemap URLs; live site, a resort page, a sub-page, /blog/ (guides), /es/ and /expert/ return 200; live /api/ask answers grounded (Soneva Jani seaplane 40 min).
2. Every ROADMAP item that does not need Carlos is ✅ and the final audit passed, so the final report was sent to Carlos. Disabling the hourly task from inside the run was refused by the permission check, so Carlos has to switch it off himself; until then each run only re-confirms and stops.
3. Numbers: 444 of 819 resort sub-pages indexable (the rest stay noindex until they hold 600 words of resort-specific facts), 46 guides, 4 languages (EN + ES/DE/IT, 68 URLs each), 317 vs pages, 14 atolls, 12 months, 13 rankings.
4. Still needs Carlos (docs/NEEDS-CARLOS.md): 1 domain maldivesscore.com + 301s, 4 Bing Webmaster, 6 GSC indexing requests, 7 outreach (drafts ready, nothing sent), 29 photo licence, 62/72/100 Cloudflare KV + secrets, 94 RU/ZH demand data, 95 author page.

## 1-dec (afternoon, Carlos: "implementa, no pares")
1. Bing Webmaster Tools: added maldivesscore.pages.dev under Carlos's Bing account, verified with the msvalidate meta tag (BING_META in build.py), and submitted sitemap.xml (status: Processing).
2. Cloudflare: created KV namespaces maldivesscore-qlog and maldivesscore-tips and bound them as QLOG and TIPS. The Expert now logs anonymous questions, and the "Stayed here? Share one tip" form is live (/api/tip → enabled:true). Tips are stored as pending; nothing is published without review.
3. Google Search Console: the home page is indexed. Request indexing hit the daily quota, so the remaining key URLs carry over to the next days. sitemap.xml was resubmitted (it is now an index of 12 sitemaps); Googlebot gets 200 for every sitemap.
4. maldivesscore.com is still available to register. The purchase waits for Carlos's yes.

## Batch 36 (1-dec, evening): re-check only — nothing left to improve without Carlos
1. Live site, /expert/ and /blog/ return 200; live /api/ask answers grounded (Soneva Jani seaplane 40 min).
2. ROADMAP 4 (Bing Webmaster) marked ✅ after the afternoon verification; ROADMAP 62 notes that the QLOG question log is now live and collecting.
3. Safety stop: the run found nothing left to improve. Switching the hourly task off was refused again by the permission check, so Carlos has to disable it himself (already reported in Batch 35).

## Batch 37 (1-dec, night): re-check only — safety stop
1. Live home, /expert/ and /api/tip return 200; /api/tip reports enabled:true; live /api/ask answers grounded (Soneva Jani seaplane 40 min).
2. ROADMAP 100 (moderated reader tips) marked ✅: the TIPS KV namespace is bound and the form is live; tips stay pending until reviewed.
3. Nothing else left to improve without Carlos; the run tries again to switch the hourly task off.

## Batch 38 (2-dec): re-check only — safety stop
1. Live home, /expert/, /blog/ and /es/ return 200; live /api/ask answers grounded (Soneva Jani seaplane 40 min, cited resort page).
2. No ROADMAP item left that does not need Carlos. Switching the hourly task off was refused again by the permission check; Carlos has to disable it himself.

## Batch 39 (2-dec): re-check only — safety stop
1. Live home, /expert/, /blog/, /es/ and a resort page return 200; live /api/ask answers grounded (Soneva Jani seaplane 40 min, cited resort page).
2. No ROADMAP item left that does not need Carlos. Switching the hourly task off was refused again by the permission check; Carlos has to disable it himself.

## Batch 40 (2-dec): re-check only — safety stop
1. Live home, /expert/, /blog/ and /es/ return 200; live /api/ask answers grounded (Soneva Jani seaplane 40 min, cited resort page).
2. No ROADMAP item left that does not need Carlos. Switching the hourly task off was refused again by the permission check; Carlos has to disable it himself.

## Batch 41 (2-dec): guest-review themes for 43 resorts, data fixes, 16 more sub-pages indexable
1. Reviews sub-pages and resort pages: "What Booking.com guests say" themes expanded from 9 to 43 resorts (Booking.com connector, answer_property_qa_by_ids_v2, captured 2 Dec 2026), paraphrased; single-review points are labelled "(one review)". Resorts whose connector data had no review text (Six Senses Laamu, Ritz-Carlton, The Nautilus, InterContinental, W) or very small samples are left out. The themes flow into kb.json for the Maldives Expert.
2. Facilities sub-pages: the official "facts at a glance" summary (villa sizes and pools, dining venues, kids' club, dive centre) now opens every facilities page with links to the deeper sub-pages; 22 more facilities pages pass the 600-word bar.
3. Getting-there sub-pages: removed the duplicated "seaplanes fly in daylight only" sentence (shown twice on 44 seaplane resorts). Six pages fell back under 600 words and honestly return to noindex.
4. Emerald Maldives: the spa line said "nine treatment rooms", contradicting the official site (10 treatment bungalows); fixed to "ten treatment bungalows, sauna and Turkish bath".
5. Indexable resort sub-pages: 444 → 460 of 819 (sitemap 1,134 → 1,150 URLs).
6. Checks: build passes (links, a11y, SEO); headless Chrome at 390 px and 1366 px on the changed page types and home: no overflow, no JS errors.

## Batch 42 (2-dec): official spa facts for 16 more resorts, transfer and family neighbours, 47 more sub-pages indexable
1. Spa & gym sub-pages, resort pages, the wellness guide and the Maldives Expert: official spa, gym, yoga, sports and programme facts added for 16 more resorts (ranks 33–48: Le Méridien, Baros, Sun Siyam Iru Fushi, COMO Cocoa Island, OZEN RESERVE Bolifushi, LUX* South Ari, W Maldives, Huvafen Fushi, Jumeirah Olhahali, Heritance Aarah, Kuramathi, Hilton Amingiri, Siyam World, Mirihi, Coco Bodu Hithi, Niva Kurumba) from their own websites and fact sheets, with source URLs (wellness.json now 48 resorts). Awards, superlatives and prices left out. New "Sports & courts" row.
2. Getting-there sub-pages: new "Transfers at the resorts closest to X" table (five nearest resorts, distance, official transfer type and time) with the quickest neighbour called out.
3. Kids sub-pages: new "Family options near X" table (five nearest resorts, family score, kids' club). Kids pages still sit under 600 words and stay noindex.
4. Wellness panel shows the real check date per resort (1 or 2 Dec 2026).
5. build.py writes docs/subpage-words.tsv (word count per sub-page) so thin pages can be tracked batch to batch.
6. Indexable resort sub-pages: 460 → 507 of 819 (getting-there 50 → 17 noindex, spa-gym 43 → 29). Sitemap 1,150 → 1,197 URLs.
7. Notes for later: Mirihi now trades as "V Villas Maldives at Mirihi – MGallery" (official Accor pages); Kuramathi pages redirect to nivakuramathi.com (possible rebrand, not yet confirmed). Names on the site unchanged until verified.
8. Checks: build passes (links, a11y, SEO); headless Chrome at 390 px and 1366 px on home, resort, spa-gym, getting-there, kids, wellness guide and /expert/: no overflow, no JS errors.

## Batch 43 (2-dec): family-villa planner on kids pages, official spa facts for 14 more resorts, 56 more sub-pages indexable
1. Kids sub-pages: new "Villas that fit a family" table built only from the official villa facts already held (categories sleeping 4+ or with 2+ bedrooms: bedrooms, max guests, size, private pool, occupancy notes), adults-only categories called out, plus a "Planning X with children" checklist (official transfer type and time, meal plans, kids'-club ages and hours, babysitting, teen programmes). Adults-only resorts get neither. 44 kids pages now pass the 600-word bar (was 0).
2. Spa & gym sub-pages, resort pages, the wellness guide and the Maldives Expert (kb.json): official spa, gym, yoga, sports and programme facts for 14 more resorts (ranks 49–62: Park Hyatt Hadahaa, Anantara Dhigu, Westin Miriandhoo, Finolhu, Constance Moofushi, Banyan Tree Vabbinfaru, Vilamendhoo, Niva Velassaru, Bandos, Angsana Velavaru, Centara Grand, Hurawalhi, NOVA, Kandima) from their own websites, with source URLs; wellness.json now 62 resorts. OBLU SELECT Lobigili left out: its official site blocks automated checks.
3. Indexable resort sub-pages: 507 → 563 of 819 (kids 0 → 44, spa-gym 34 → 46). Sitemap 1,253 URLs.
4. Notes for later (names unchanged until confirmed): Centara's own spa page and 2025 fact sheet now call the resort "Machchafushi Island Resort & Spa Maldives, The Centara Collection"; Marriott lists Finolhu as "Finolhu, A Seaside Collection Resort"; velassaru.com redirects to nivavelassaru.com (spa now "LIME Wellbeing").
5. Maldives Expert: when the question names one or two resorts, they go first and the detail context is cut from five resorts to three, and a named resort's official-facts block is passed in full (up to 12,000 characters instead of 4,000). Cause found in a live test: it wrongly said Vilamendhoo has no padel court because that fact sat past the 4,000-character cut. The model still missed it inside an 80,000-character context, so the sentences from a named resort's facts that contain the question's words now open the context as "Facts that match the question".
6. Checks: build passes (links, a11y, SEO); headless Chrome at 390 px and 1366 px on home, two kids pages, a new spa-gym page, the wellness guide and /expert/: no overflow, no JS errors.

## 2-dec: maldivesscore.com live + Top 10 lists
1. Bought maldivesscore.com on Cloudflare Registrar ($11.17/yr, approved by Carlos) and added maldivesscore.com and www as custom domains of the Pages project.
2. SITE = https://maldivesscore.com. Canonicals, sitemaps, schema, llms.txt and IndexNow all use the new domain.
3. `functions/_middleware.js` 301-redirects *.pages.dev and www to the same path on the apex domain.
4. New /top10/ hub with 10 lists: gym, tennis, diving, restaurants, spa, yoga, kids' clubs, snorkelling, water sports, pools.
5. A resort only qualifies when its Booking.com facility list confirms the facility. Lists are ranked by sub-scores, with the official resort detail as the reason.
6. Each list has ItemList + FAQ + breadcrumb schema, Booking photos and CJ buttons (sid top10-*).
7. Nav: "Top 10" link. The header no longer overflows at any width from 821 to 1480 px.

## 2-dec-2026 (b) — Videos, creators and the resort-partner programme
Carlos: "haz esto dentro de la web para que nos inviten si o si". Built inside maldivesscore (no second domain):
- **/resorts/<slug>/videos/** (63 pages, new 🎬 Videos tab on every resort page): "MaldivesScore Verified" slot on top (own video, not filmed yet, CTA to invite our team), official film, then up to 8 creator videos by views with views, likes, engagement, duration, channel and subscribers; VideoObject schema; click-to-play youtube-nocookie (no thumbnails hotlinked). 53 indexable, 10 thin → noindex.
- **/videos/** hub: 24 most-watched Maldives resort videos + table by resort.
- **/creators/**: top 100 independent creators ranked by views on Maldives resort videos (subscribers, videos, views, engagement, resorts filmed). Official resort/hotel-group channels excluded.
- **/for-resorts/**: pitch (Verified video, dashboard, creator matching) + invite form → /api/partner (KV TIPS, key partner:<time>:<slug>).
- **/partners/<slug>/** (noindex): rank, score, sub-scores, positions in best-for and top-10 lists, video coverage, live 30-day page views and Booking clicks (/api/hit beacon + /api/stats, KV QLOG keys h:v|c:<slug>:<day>; no personal data).
- Data: data/yt_videos.json, data/yt_creators.json (YouTube Data API via Composio, public stats, checked 2-dec). Refresh is manual for now.
