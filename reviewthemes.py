"""Batch 26 (ROADMAP 23): what Booking.com guests praise / mention as drawbacks, paraphrased.
reviews.json comes from the Booking.com connector (answer_property_qa_by_ids_v2) — themes from the reviews
the connector can see, rewritten in our words. Only shown with the Booking score and review count beside it."""
import json, os, html
E = lambda s: html.escape(str(s), quote=True)
RV = json.load(open("reviews.json")) if os.path.exists("reviews.json") else {}
META = RV.pop("_meta", {})


def panel(r, bk):
    t = RV.get(r["slug"])
    if not t or not bk: return ""
    pr = "".join(f"<li>{E(x)}</li>" for x in t["praise"])
    cm = "".join(f"<li>{E(x)}</li>" for x in t["complaints"]) or "<li>No recurring complaint in the reviews the connector could see.</li>"
    return (f'<div class="panel" id="themes"><h2>💬 What Booking.com guests say</h2><p class="muted" style="margin-top:-6px">Guest score <b>{bk["score"]:.1f}/10</b> from {bk["reviews"]:,} Booking.com reviews. Themes paraphrased by us, not quotes.</p>'
            f'<div class="pc"><div><h3>👍 Often praised</h3><ul class="ticks">{pr}</ul></div><div><h3>👎 Drawbacks mentioned</h3><ul class="ticks">{cm}</ul></div></div>'
            f'<p class="muted fsrc">Source: Booking.com guest reviews, summarised via the Booking.com connector on {E(META.get("captured", ""))}. “One review” means a single guest raised it — not a pattern. Our own score is separate: <a href="/methodology/">how we score</a>.</p></div>')


def kb(slug):
    t = RV.get(slug)
    if not t: return ""
    return "Booking.com guests often praise: " + "; ".join(t["praise"]) + ". Drawbacks mentioned: " + ("; ".join(t["complaints"]) or "none recurring") + f" (themes from Booking.com reviews, {META.get('captured','')})."


WN = json.load(open("whatsnew.json")) if os.path.exists("whatsnew.json") else {}
WN.pop("_meta", None)


def whatsnew(r):
    """Batch 26 (ROADMAP 26): dated, sourced changes at the resort."""
    L = WN.get(r["slug"])
    if not L: return ""
    from urllib.parse import urlparse
    li = "".join(f'<li><b>{E(x["date"] or "Undated")} — {E(x["title"])}:</b> {E(x["text"])} <a class="fsrc" href="{E(x["src"])}" rel="nofollow noopener" target="_blank">{E(urlparse(x["src"]).netloc.replace("www.", ""))}</a></li>' for x in L)
    return f'<div class="panel" id="new"><h2>🆕 What&#39;s new at {E(r["name"])}</h2><ul class="ticks">{li}</ul><p class="muted fsrc">Renovations, rebrands and closures from the resort&#39;s own pages, last verified 1 December 2026. Check with the resort before booking.</p></div>'
