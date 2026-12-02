// 2-dec: anonymous per-resort counters for /partners/<slug>/ dashboards. KV QLOG keys: h:v:<slug>:<day>, h:c:<slug>:<day>.
// No IP, cookie or user data is stored — only a daily count per resort.
const seen = new Map();
export async function onRequestPost({ request, env }) {
  const ok = new Response(null, { status: 204 });
  if (!env.QLOG) return ok;
  let b; try { b = JSON.parse(await request.text()); } catch { return ok; }
  const s = String(b.s || ""), k = b.k === "c" ? "c" : "v";
  if (!/^[a-z0-9-]{3,60}$/.test(s)) return ok;
  const ip = request.headers.get("cf-connecting-ip") || "x", now = Date.now(), key0 = ip + k + s;
  if (now - (seen.get(key0) || 0) < (k === "v" ? 1800e3 : 60e3)) return ok;  // one view per resort per visitor per 30 min
  seen.set(key0, now); if (seen.size > 5000) seen.clear();
  const key = `h:${k}:${s}:${new Date().toISOString().slice(0, 10)}`;
  try { const n = parseInt(await env.QLOG.get(key)) || 0; await env.QLOG.put(key, String(n + 1), { expirationTtl: 60 * 60 * 24 * 400 }); } catch {}
  return ok;
}
