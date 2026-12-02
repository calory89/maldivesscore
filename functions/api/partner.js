// 2-dec: resort partner requests from /for-resorts/ (Verified video, creator matching, dashboard). Stored in KV TIPS as partner:<time>.
const H = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" };
const R = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: H });
const seen = new Map();
const clean = (x, n) => String(x || "").replace(/<[^>]*>/g, "").trim().slice(0, n);
export async function onRequestPost({ request, env }) {
  if (!env.TIPS) return R({ error: "Requests are not open yet — please try later." }, 503);
  const ip = request.headers.get("cf-connecting-ip") || "x", now = Date.now();
  const t = (seen.get(ip) || []).filter(x => now - x < 36e5);
  if (t.length >= 3) return R({ error: "Thanks — we already have your request." }, 429);
  let b; try { b = await request.json(); } catch { return R({ error: "Bad request" }, 400); }
  if (b.website) return R({ ok: true });
  const o = { resort: clean(b.resort, 60).replace(/[^a-z0-9-]/g, ""), name: clean(b.name, 80), role: clean(b.role, 80), email: clean(b.email, 120),
    want: (Array.isArray(b.want) ? b.want : []).map(x => clean(x, 20)).slice(0, 3), msg: clean(b.msg, 1500), at: new Date().toISOString() };
  if (!o.resort || !o.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(o.email)) return R({ error: "Please add your name and a valid work email." }, 400);
  t.push(now); seen.set(ip, t);
  await env.TIPS.put(`partner:${o.at}:${o.resort}`, JSON.stringify(o), { expirationTtl: 60 * 60 * 24 * 730 });
  return R({ ok: true });
}
