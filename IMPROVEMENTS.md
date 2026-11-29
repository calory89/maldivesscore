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
