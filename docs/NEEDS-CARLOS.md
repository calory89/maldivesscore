# Things only Carlos can do (prepared by the hourly batches)

Nothing here has been bought, sent or signed up for. Each item is ready for you to act on.

## 1. Domain move to maldivesscore.com (ROADMAP 1) — ✅ DONE 2-dec: bought on Cloudflare Registrar ($11.17/yr, auto-renew), custom domains maldivesscore.com + www active, SITE switched, functions/_middleware.js 301s pages.dev and www
1. Buy `maldivesscore.com` (any registrar; Cloudflare Registrar is at cost).
2. Cloudflare dashboard → Workers & Pages → `maldivesscore` → Custom domains → add `maldivesscore.com` and `www.maldivesscore.com`.
3. Tell the next batch "domain is live". The batch will then:
   - change `SITE` in build.py to `https://maldivesscore.com` (canonicals, sitemaps, schema, IndexNow key location);
   - add `functions/_middleware.js` below, which sends every `*.pages.dev` request to the same path on the new domain with a 301:
     ```js
     export async function onRequest({ request, next }) {
       const u = new URL(request.url);
       if (u.hostname.endsWith(".pages.dev")) { u.hostname = "maldivesscore.com"; return Response.redirect(u.toString(), 301); }
       return next();
     }
     ```
   - re-submit the sitemaps in Search Console (new property) and ping IndexNow.
4. In Google Search Console: add the new Domain property, then use **Settings → Change of address** from the pages.dev property.

## 4. Bing Webmaster Tools (ROADMAP 4) — ✅ DONE 1-dec (verified with meta tag under Carlos's Bing account, sitemap submitted)
1. Sign in at https://www.bing.com/webmasters with your Microsoft account.
2. "Import from Google Search Console" (fastest) or add `https://maldivesscore.com/` and choose the HTML meta-tag method.
3. If you use the meta tag, paste the code into the chat; the batch adds it to `verif()` in build.py.
4. Submit `https://maldivesscore.com/sitemap.xml`. (IndexNow pings already reach Bing on every deploy.)

## 6. Request indexing in Google Search Console (ROADMAP 6) — in progress: home is indexed; daily request quota was used up on 1-dec, continue from /best/ on the next days
URL Inspection → paste each URL → "Request indexing" (about 10 a day are allowed):
- https://maldivesscore.com/
- https://maldivesscore.com/best/
- https://maldivesscore.com/best/honeymoon/
- https://maldivesscore.com/best/families/
- https://maldivesscore.com/best/snorkelling/
- https://maldivesscore.com/expert/
- https://maldivesscore.com/data/transfer-times/
- https://maldivesscore.com/data/house-reef-ranking/
- https://maldivesscore.com/resorts/four-seasons-landaa-giraavaru/
- https://maldivesscore.com/resorts/soneva-fushi/
- https://maldivesscore.com/resorts/soneva-jani/
- https://maldivesscore.com/resorts/joali-maldives/
- https://maldivesscore.com/resorts/velaa-private-island/
- https://maldivesscore.com/resorts/six-senses-laamu/
- https://maldivesscore.com/resorts/waldorf-astoria-ithaafushi/
- https://maldivesscore.com/resorts/gili-lankanfushi/
- https://maldivesscore.com/when-to-go/
- https://maldivesscore.com/blog/best-time-to-visit-maldives/
- https://maldivesscore.com/blog/maldives-honeymoon-guide/
- https://maldivesscore.com/blog/seaplane-vs-speedboat/

## 7. Earned links — outreach drafts (ROADMAP 7). Not sent.
Send from your own address, one by one, to people who write about the Maldives. Never pay for a link.

**Subject:** Free data: transfer times and house-reef ranking for 63 Maldives resorts

Hi {name},

I run MaldivesScore, an independent Maldives resort ranking (no paid placements). We have published two free tables that may be useful for your readers:

- Transfer time from Malé airport for all 63 resorts we score, with seaplane/speedboat and the late-arrival rule: https://maldivesscore.com/data/transfer-times/
- House reef ranking, with what each resort officially says about its reef: https://maldivesscore.com/data/house-reef-ranking/

Both are CC BY 4.0 with CSV downloads, so you can reuse them with a link. There is also a free "Maldives Expert" that answers questions only from this data: https://maldivesscore.com/expert/

If anything looks wrong, tell me and I will correct it publicly (https://maldivesscore.com/corrections/).

Best, Carlos

**Forum/Reddit version (only where self-promotion rules allow it, e.g. a weekly resources thread):**
"I put together a free table of transfer times from Malé for 63 resorts (seaplane vs speedboat, which ones work for late arrivals) — CSV included, no sign-up: https://maldivesscore.com/data/transfer-times/. Corrections welcome."

## 95. Author page (ROADMAP 95)
Needs your decision on what of your identity to publish (name, photo, background). The batches will not publish anything personal until you say so.

## Batch 29 (1-dec): two Cloudflare switches — ✅ DONE 1-dec: KV maldivesscore-qlog bound as QLOG, maldivesscore-tips bound as TIPS (live: /api/tip enabled). QLOG_KEY secret not set on purpose: read the question log in Cloudflare → Workers KV → maldivesscore-qlog
In Cloudflare dashboard → Workers & Pages → maldivesscore → Settings → Bindings:
1. Add KV namespace binding **QLOG** (create namespace "maldivesscore-qlog") and an environment secret **QLOG_KEY** (any long random string). The Expert then logs anonymous questions (no IP, emails/numbers stripped, kept 120 days) and `GET /api/questions` with header `x-key: <QLOG_KEY>` lists the most-asked ones → ROADMAP 62.
2. Add KV namespace binding **TIPS** (namespace "maldivesscore-tips"). The "Stayed here? Share one tip" form on every resort reviews page appears automatically; tips are stored as pending and nothing is published until reviewed → ROADMAP 100.
Redeploy (or push any commit) after adding bindings.

## Batch 31 (1-dec): price-drop alerts (ROADMAP 72) — optional, free tier is enough
The opt-in form ("🔔 Price alert") is already on every resort page and best-time sub-page, hidden until switched on.
1. Cloudflare → Workers & Pages → maldivesscore → Settings → Bindings: add KV namespace binding **ALERTS** (namespace "maldivesscore-alerts").
2. Create a free Resend account (resend.com), verify a sending domain, then add environment secrets **RESEND_API_KEY** and **ALERT_FROM** (e.g. `MaldivesScore <alerts@yourdomain>`). Best done after buying maldivesscore.com (item 1), so the sender matches the site.
3. Redeploy. Readers then get a confirmation email; only confirmed alerts are stored (`alert:<resort>:<token>`), each email has a one-click unsubscribe.
4. Still missing for the actual "price dropped" email: a live price feed the site may poll automatically (Booking.com Affiliate/Demand API or CJ product feed access through your CJ account). Once you have API credentials, a scheduled Worker can compare prices with stored alerts. Nothing is ever emailed until you approve that step.
