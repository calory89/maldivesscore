// 2-dec: last 30 days of page views and Booking clicks for one resort (public, aggregate).
const H = { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=300" };
export async function onRequestGet({ request, env }) {
  const s = new URL(request.url).searchParams.get("s") || "";
  if (!/^[a-z0-9-]{3,60}$/.test(s)) return new Response(JSON.stringify({ error: "bad slug" }), { status: 400, headers: H });
  if (!env.QLOG) return new Response(JSON.stringify({ days: [] }), { headers: H });
  const days = [];
  for (let i = 29; i >= 0; i--) days.push(new Date(Date.now() - i * 864e5).toISOString().slice(0, 10));
  const out = await Promise.all(days.map(async d => ({ d, v: parseInt(await env.QLOG.get(`h:v:${s}:${d}`)) || 0, c: parseInt(await env.QLOG.get(`h:c:${s}:${d}`)) || 0 })));
  return new Response(JSON.stringify({ slug: s, days: out }), { headers: H });
}
