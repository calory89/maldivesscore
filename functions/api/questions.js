// Batch 29 (ROADMAP 62): most-asked Maldives Expert questions, for turning into guide sections.
// Needs a KV namespace bound as QLOG and a secret QLOG_KEY (Cloudflare Pages settings, needs Carlos).
// GET /api/questions?days=30 with header "x-key: <QLOG_KEY>" -> [{q, n}] sorted by count.
export async function onRequestGet({ request, env }) {
  const h = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" };
  if (!env.QLOG || !env.QLOG_KEY) return new Response(JSON.stringify({ enabled: false }), { headers: h });
  if (request.headers.get("x-key") !== env.QLOG_KEY) return new Response(JSON.stringify({ error: "forbidden" }), { status: 403, headers: h });
  const days = Math.min(120, Math.max(1, parseInt(new URL(request.url).searchParams.get("days") || "30", 10)));
  const since = new Date(Date.now() - days * 864e5).toISOString().slice(0, 10);
  const counts = {}; let cursor;
  do {
    const page = await env.QLOG.list({ prefix: "q:", cursor });
    for (const k of page.keys) {
      if (k.name.slice(2, 12) < since) continue;
      const v = await env.QLOG.get(k.name);
      if (!v) continue;
      const norm = v.replace(/[?!.,]+$/g, "").replace(/\s+/g, " ").trim();
      counts[norm] = (counts[norm] || 0) + 1;
    }
    cursor = page.list_complete ? null : page.cursor;
  } while (cursor);
  const out = Object.entries(counts).map(([q, n]) => ({ q, n })).sort((a, b) => b.n - a.n).slice(0, 200);
  return new Response(JSON.stringify({ enabled: true, days, questions: out }), { headers: h });
}
