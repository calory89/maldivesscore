// Batch 29 (ROADMAP 100): "I stayed here" reader tips, moderated before anything is published.
// Needs a KV namespace bound as TIPS (Cloudflare Pages settings, needs Carlos). Until then GET says disabled and the
// form stays hidden. Tips are stored as pending; nothing is shown on the site until approved and added to the repo.
const H = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" };
const R = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: H });
const seen = new Map();
export async function onRequestGet({ env }) { return R({ enabled: !!env.TIPS }); }
export async function onRequestPost({ request, env }) {
  if (!env.TIPS) return R({ error: "Tips are not open yet." }, 503);
  const ip = request.headers.get("cf-connecting-ip") || "x", now = Date.now();
  const t = (seen.get(ip) || []).filter(x => now - x < 36e5);
  if (t.length >= 3) return R({ error: "Thanks — you have sent several tips already. Please try later." }, 429);
  let b; try { b = await request.json(); } catch { return R({ error: "Bad request" }, 400); }
  if (b.website) return R({ ok: true });  // honeypot
  const slug = String(b.slug || "").replace(/[^a-z0-9-]/g, "").slice(0, 60);
  const tip = String(b.tip || "").replace(/<[^>]*>/g, "").trim().slice(0, 1200);
  const when = String(b.when || "").replace(/[^0-9a-zA-Z -]/g, "").slice(0, 20);
  const name = String(b.name || "").replace(/<[^>]*>/g, "").trim().slice(0, 40);
  if (!slug || tip.length < 40) return R({ error: "Please write at least a couple of sentences (40+ characters)." }, 400);
  if (/https?:\/\//i.test(tip)) return R({ error: "Please leave out links." }, 400);
  t.push(now); seen.set(ip, t);
  await env.TIPS.put(`pending:${slug}:${new Date().toISOString()}`, JSON.stringify({ slug, tip, when, name }), { expirationTtl: 60 * 60 * 24 * 365 });
  return R({ ok: true });
}
