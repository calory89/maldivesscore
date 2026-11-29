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
