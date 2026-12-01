// Maldives Expert — chat UI (floating on every page + full page at /expert/).
import { retrieve } from "/assets/retrieve.js?v=202e6d36";

const H = [];             // conversation history sent to /api/ask
let KB = null;
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const ev = (n, p) => { try { window.gtag && gtag("event", n, p || {}); window.clarity && clarity("event", n); } catch (e) {} };

async function kb() {
  if (!KB) KB = await (await fetch("/expert/kb.json")).json();
  return KB;
}

// Minimal, safe markdown: escape everything, then allow **bold**, [text](/internal/path) and "- " lists.
function md(t) {
  const lines = esc(t).split(/\n+/);
  let html = "", list = false;
  for (let l of lines) {
    l = l.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")
         .replace(/\[([^\]]+)\]\((\/[a-z0-9\-\/#?=]*|https:\/\/maldivesscore\.(?:pages\.dev|com)\/[^)\s]*)\)/gi, '<a href="$2">$1</a>');
    const m = l.match(/^\s*(?:[-*•]|\d+\.)\s+(.*)/);
    if (m) { if (!list) { html += "<ul>"; list = true; } html += `<li>${m[1]}</li>`; }
    else { if (list) { html += "</ul>"; list = false; } if (l.trim()) html += `<p>${l}</p>`; }
  }
  return html + (list ? "</ul>" : "");
}

function cards(slugs) {
  if (!KB || !slugs || !slugs.length) return "";
  const by = Object.fromEntries(KB.resorts.map(r => [r.slug, r]));
  return '<div class="xcards">' + slugs.map(s => by[s]).filter(Boolean).map(r =>
    `<div class="xcard">${r.p ? `<img src="${esc(r.p)}" alt="${esc(r.n)}" loading="lazy" width="200" height="110">` : ""}<div><b><a href="${r.u}">${esc(r.n)}</a></b><small>${r.sc}/100 · ${esc(r.at)} · ${esc(r.tr)} ${r.m} min</small><a class="btn btn-primary" href="${esc(r.a)}" rel="nofollow sponsored noopener" target="_blank">Check prices</a></div></div>`).join("") + "</div>";
}

// Answer without AI: built only from kb.json (used when the AI is unavailable).
function local(q) {
  const here = (location.pathname.match(/^\/resorts\/([a-z0-9-]+)\//) || [])[1];
  const ret = retrieve(KB, H.filter(m => m.role === "user").map(m => m.content).concat(q).join(" "), q);
  const es = /[ñ¿¡]|\b(mejor|quiero|para|niños|ninos|cuando|donde|qué|que)\b/i.test(q);
  const hr = here && KB.resorts.find(r => r.slug === here);
  if (hr && !/\b(alternative|instead|similar|other|otro|alternativa)/i.test(q)) ret.resorts = [hr, ...ret.resorts.filter(r => r !== hr)];
  const top = ret.resorts.slice(0, 3);
  let t = (es ? "Esto es lo que encuentro en nuestros datos:\n" : "Here is what our data says:\n") +
    top.map(r => `- [${r.n}](${r.u}) — ${r.sc}/100, ${r.at} Atoll, ${r.tr} ${r.m} min. ${r.why}`).join("\n");
  for (const i of ret.months.slice(0, 1)) {
    const m = KB.months[i];
    t += `\n\n**${m.n}:** ${m.wx}, ${m.season} season. ${m.d} ${m.life}. [${es ? "Ver el mes" : "See the month"}](${m.u})`;
  }
  if (ret.guides[0]) t += `\n\n${es ? "Guía útil" : "Useful guide"}: [${ret.guides[0].n}](${ret.guides[0].u})`;
  return { answer: t, picks: top.map(r => r.slug) };
}

function mount(root) {
  const log = root.querySelector(".xlog"), form = root.querySelector("form"), ta = root.querySelector("textarea");
  const add = (cls, html) => { const d = document.createElement("div"); d.className = "xmsg " + cls; d.innerHTML = html; log.appendChild(d); log.scrollTop = log.scrollHeight; return d; };
  async function ask(q) {
    q = q.trim(); if (!q) return;
    add("xme", `<p>${esc(q)}</p>`); ta.value = "";
    const wait = add("xbot", '<span class="xtyping" aria-label="Thinking"><i></i><i></i><i></i></span>');
    ev("expert_ask", { len: q.length });
    let res = null;
    try {
      const [r] = await Promise.all([fetch("/api/ask", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ q, h: H, page: location.pathname }) }), kb()]);
      res = await r.json();
      if (r.status === 429) res = { answer: res.error, picks: [] };
    } catch (e) { res = null; }
    await kb();
    if (!res || !res.answer) res = local(q);
    H.push({ role: "user", content: q }, { role: "assistant", content: res.answer });
    while (H.length > 8) H.shift();
    // Batch 28 (ROADMAP 58): every resort the answer links gets a card with photo + Check prices (max 3)
    const linked = [...String(res.answer).matchAll(/\(\/resorts\/([a-z0-9-]+)\//g)].map(m => m[1]);
    const picks = [...new Set([...linked, ...(res.picks || [])])].slice(0, 3);
    wait.innerHTML = md(res.answer) + cards(picks) + `<p class="xshare"><button type="button" class="xcopy" data-q="${esc(q)}">🔗 Share this answer</button></p>`;
    log.scrollTop = wait.offsetTop - 8;
  }
  form.addEventListener("submit", e => { e.preventDefault(); ask(ta.value); });
  ta.addEventListener("keydown", e => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); ask(ta.value); } });
  root.addEventListener("click", e => {
    const c = e.target.closest(".xchip"); if (c) return ask(c.textContent);
    const s = e.target.closest(".xcopy");
    if (s) { const u = location.origin + "/expert/?q=" + encodeURIComponent(s.dataset.q); (navigator.share ? navigator.share({ title: "Maldives Expert", url: u }).catch(() => {}) : navigator.clipboard.writeText(u).then(() => { s.textContent = "✓ Link copied"; })); ev("expert_share"); }
  });
  // Voice input (where the browser supports it)
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (SR) {
    const mic = document.createElement("button"); mic.type = "button"; mic.className = "xmic"; mic.setAttribute("aria-label", "Ask by voice"); mic.textContent = "🎤";
    form.insertBefore(mic, form.querySelector("button[type=submit]"));
    mic.addEventListener("click", () => {
      const rec = new SR(); rec.lang = navigator.language || "en-US"; rec.interimResults = false;
      mic.classList.add("on"); rec.onresult = e => { ta.value = e.results[0][0].transcript; ask(ta.value); };
      rec.onend = () => mic.classList.remove("on"); rec.onerror = () => mic.classList.remove("on"); rec.start(); ev("expert_voice");
    });
  }
  return { ask, ta };
}

const page = document.querySelector('[data-expert="page"]');
if (page) {
  const x = mount(page);
  const q = new URLSearchParams(location.search).get("q");
  if (q) x.ask(q);
} else {
  const fab = document.createElement("button");
  fab.className = "xfab"; fab.type = "button"; fab.setAttribute("aria-haspopup", "dialog");
  fab.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm3 6.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zm5 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zm5 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z"/></svg><span>Ask the Maldives Expert</span>';
  fab.setAttribute("aria-label", "Ask the Maldives Expert — free AI guide");
  const p = document.createElement("div");
  p.className = "xpanel"; p.setAttribute("role", "dialog"); p.setAttribute("aria-label", "Maldives Expert chat");
  const name = (document.querySelector("h1") || {}).textContent || "";
  const onResort = /^\/resorts\/[^/]+\//.test(location.pathname);
  const hint = onResort ? `<button type="button" class="xchip">Who is ${esc(name.split(":")[0].trim())} best for?</button><button type="button" class="xchip">What are the best alternatives?</button>` :
    '<button type="button" class="xchip">Best honeymoon resort?</button><button type="button" class="xchip">Best family resort with a short transfer?</button><button type="button" class="xchip">Where to see manta rays?</button>';
  p.innerHTML = `<header><b>🏝️ Maldives Expert</b><span><a href="/expert/">Full screen</a> <button type="button" aria-label="Close">×</button></span></header>
<div class="xchat"><div class="xlog" aria-live="polite"><div class="xmsg xbot"><p>Hi! Ask me anything about the Maldives — resorts, atolls, months, mantas, transfers. Free, answers from our verified data.</p><div class="xchips">${hint}</div></div></div>
<form class="xform" autocomplete="off"><label class="sr" for="xqf">Your question</label><textarea id="xqf" rows="2" maxlength="500" placeholder="Ask anything…"></textarea><button class="btn btn-primary" type="submit">Ask</button></form></div>`;
  document.body.append(fab, p);
  const x = mount(p);
  const open = v => { p.classList.toggle("open", v); fab.hidden = v; if (v) { x.ta.focus(); ev("expert_open"); kb(); } };
  fab.addEventListener("click", () => open(true));
  p.querySelector("header button").addEventListener("click", () => { open(false); fab.focus(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && p.classList.contains("open")) open(false); });
}
