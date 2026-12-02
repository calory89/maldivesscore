# MaldivesScore
Static site. Edit source (data.py, posts.py, build.py, assets/), run `python3 build.py`, commit source AND dist/.
Cloudflare Pages serves `dist/` (no build command). Push to `main` = live deploy on maldivesscore.com (maldivesscore.pages.dev and www 301 to it).
Rules: English site. Facts about resorts must be stable/verifiable — never invent awards, prices or numbers; scores are editorial.
Resort photos: ONLY the Booking.com photos in booking.json (Booking affiliate content, credited "Photos: Booking.com"); never other hotlinked photos. Keep the design system in assets/style.css. Test with headless Chrome before pushing.
Log every batch in IMPROVEMENTS.md. Follow ROADMAP.md: every batch must improve EVERY page type against its quality bar, not just add new things.

## Booking.com affiliate (live)
- All "Check prices" buttons go through CJ, same setup as Happy Low Cost / Top3Hotels: https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-<where>&url=<encoded booking.com hotel URL>. Built by aff() in build.py. Never link to booking.com directly.
- booking.json: slug -> Booking hotel page URL, 5 photos, Booking guest score/reviews (pulled with the Booking.com connector, accommodations_search_headless + accommodations_details). When adding a resort, add its booking.json entry the same way. Resorts not on Booking (JOALI Maldives, Velaa, One&Only Reethi Rah, Kudadoo, Kuramathi, Centara Grand, Raffles Meradhoo, Mirihi) fall back to a Booking search link and the illustration.
