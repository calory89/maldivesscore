// Batch 31 (ROADMAP 72): opt-in price-drop alerts, double opt-in. Switched off until Carlos binds a KV namespace ALERTS
// and adds a RESEND_API_KEY secret (+ ALERT_FROM, a verified sender) in Cloudflare Pages. Until then GET reports
// disabled and the form on resort pages stays hidden. Nothing is ever sent without the reader confirming by email.
// Sending the actual "price dropped" emails also needs a live price feed (see docs/NEEDS-CARLOS.md); this endpoint only
// stores confirmed watches: alert:<slug>:<token> -> {email, slug, max, ci, co, lang}.
const H = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" };
const R = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: H });
const SITE = "https://maldivesscore.pages.dev";
const seen = new Map();
const on = env => !!(env.ALERTS && env.RESEND_API_KEY && env.ALERT_FROM);
const page = (t, b) => new Response(`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${t} | MaldivesScore</title><body style="font:17px/1.5 system-ui,sans-serif;max-width:560px;margin:60px auto;padding:0 20px"><h1>${t}</h1><p>${b}</p><p><a href="/">← MaldivesScore</a></p></body></html>`, { headers: { "content-type": "text/html; charset=utf-8" } });

export async function onRequestGet({ request, env }) {
  const u = new URL(request.url), c = u.searchParams.get("confirm"), x = u.searchParams.get("unsub");
  if (!c && !x) return R({ enabled: on(env) });
  if (!env.ALERTS) return page("Alerts are not open yet", "Nothing was stored.");
  if (c) {
    const raw = await env.ALERTS.get(`pending:${c}`);
    if (!raw) return page("Link expired", "This confirmation link is no longer valid. You can sign up again on the resort page.");
    const a = JSON.parse(raw);
    await env.ALERTS.put(`alert:${a.slug}:${c}`, raw, { expirationTtl: 60 * 60 * 24 * 365 });
    await env.ALERTS.delete(`pending:${c}`);
    return page("Price alert confirmed", `We will email you if a price snapshot for this resort drops below US$${a.max} a night. Every email has a one-click unsubscribe link.`);
  }
  const list = await env.ALERTS.list({ prefix: "alert:" });
  for (const k of list.keys) if (k.name.endsWith(":" + x)) await env.ALERTS.delete(k.name);
  await env.ALERTS.delete(`pending:${x}`);
  return page("Unsubscribed", "Your price alert has been deleted. We keep no copy of your email address.");
}

export async function onRequestPost({ request, env }) {
  if (!on(env)) return R({ error: "Price alerts are not open yet." }, 503);
  const ip = request.headers.get("cf-connecting-ip") || "x", now = Date.now();
  const t = (seen.get(ip) || []).filter(v => now - v < 36e5);
  if (t.length >= 5) return R({ error: "Too many sign-ups — please try later." }, 429);
  let b; try { b = await request.json(); } catch { return R({ error: "Bad request" }, 400); }
  if (b.website) return R({ ok: true });  // honeypot
  const email = String(b.email || "").trim().toLowerCase().slice(0, 120);
  const slug = String(b.slug || "").replace(/[^a-z0-9-]/g, "").slice(0, 60);
  const max = Math.round(Number(b.max));
  const d = v => /^\d{4}-\d{2}-\d{2}$/.test(String(v || "")) ? String(v) : "";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return R({ error: "Please enter a valid email." }, 400);
  if (!slug || !(max >= 50 && max <= 50000)) return R({ error: "Please enter a nightly budget in US$ (50–50,000)." }, 400);
  if (!b.consent) return R({ error: "Please tick the box to agree to alert emails." }, 400);
  t.push(now); seen.set(ip, t);
  const token = crypto.randomUUID().replace(/-/g, "");
  const rec = { email, slug, max, ci: d(b.ci), co: d(b.co), lang: String(b.lang || "en").slice(0, 2), at: new Date().toISOString() };
  await env.ALERTS.put(`pending:${token}`, JSON.stringify(rec), { expirationTtl: 60 * 60 * 48 });
  const name = String(b.name || slug).replace(/[<>]/g, "").slice(0, 80);
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST", headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({ from: env.ALERT_FROM, to: [email], subject: `Confirm your price alert for ${name}`,
      text: `Hi,\n\nSomeone (hopefully you) asked MaldivesScore to email this address when ${name} drops below US$${max} a night.\n\nConfirm: ${SITE}/api/alert?confirm=${token}\n\nIf this wasn't you, ignore this email: nothing is stored after 48 hours.\nUnsubscribe at any time: ${SITE}/api/alert?unsub=${token}\n\nMaldivesScore` })
  });
  if (!r.ok) return R({ error: "Could not send the confirmation email — please try later." }, 502);
  return R({ ok: true });
}
