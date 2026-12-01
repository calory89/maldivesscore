# ===== Batch 30 (1-dec-2026): Spanish version (ROADMAP 91, first part) + hreflang (83).
# /es/ tree: home, the top 20 resort pages (translated editorial text, same verified facts), a guides hub and
# three key guides (visa/entry, taxes, best time). Facts come from the same data files as the English site;
# only the wording is translated. Villa and restaurant names stay as the resorts publish them.
import json, re, os, html

ES_TXT = json.load(open("es_resorts.json"))
E = lambda s: html.escape(str(s), quote=True)
MES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
LAB = {"villas": "Villas", "reef": "Arrecife y snorkel", "dining": "Gastronomía", "fitness": "Gimnasio y bienestar", "service": "Servicio", "value": "Relación calidad-precio", "family": "Familias"}
TRF = {"Seaplane": "hidroavión", "Speedboat": "lancha rápida", "Yacht": "yate", "Domestic flight + boat": "vuelo doméstico + barco"}
TIER = {3: "Gama media", 4: "Lujo", 5: "Ultralujo"}
SEASON = {"Dry": "Seca", "Wet": "Húmeda", "Dry → transition": "Seca → transición", "Wet season begins": "Empieza la húmeda", "Wet → transition": "Húmeda → transición", "Transition": "Transición"}
DEMAND = {"Peak": "Máxima", "High": "Alta", "Shoulder": "Intermedia", "Low": "Baja", "Low–shoulder": "Baja–intermedia"}
MNOTE = ["Mar en calma y visibilidad excelente; de los meses más fiables.",
         "Normalmente el mes más seco: ideal para lunas de miel y snorkel.",
         "Calor, sol y calma; la temporada de surf empieza a coger fuerza en el sur.",
         "El agua más cálida; Semana Santa sube los precios. Finales de abril es un buen punto medio.",
         "Cambio de monzón: más chubascos y viento, precios a la baja.",
         "Chubascos y días con más brisa, pero de lo mejor en precio del año; arranca la temporada de mantas en Baa.",
         "Las vacaciones de verano suben la demanda; la actividad de mantas en Baa suele ser fuerte.",
         "Tiempo variable con ratos de sol; buen surf y mantas.",
         "A menudo el mes más tranquilo: grandes ahorros si tienes flexibilidad.",
         "El tiempo empieza a asentarse; buen precio antes de la temporada alta.",
         "Nuestra elección por precio: el tiempo mejora antes de los precios de diciembre.",
         "Vuelve la estación seca; Navidad y Fin de Año son las semanas más caras."]
BESTM = {"Baa": "de diciembre a abril para el tiempo más seco; aproximadamente de junio a noviembre para la temporada de mantas de Hanifaru Bay",
         "South Ari": "de diciembre a abril para el mar en calma; los tiburones ballena pueden verse todo el año",
         "Laamu": "de diciembre a abril para el tiempo seco; temporada de surf aproximadamente de marzo a octubre",
         "Thaa": "de diciembre a abril para el tiempo seco; temporada de surf aproximadamente de marzo a octubre",
         "North Malé": "de diciembre a abril, estación seca; las olas funcionan mejor aproximadamente de marzo a octubre"}
BESTM_DEF = "de diciembre a abril, estación seca; finales de abril y noviembre por precio"
ATOLL = {"North Malé": "Malé Norte", "South Malé": "Malé Sur", "North Ari": "Ari Norte", "South Ari": "Ari Sur"}
G = {"visa": ("visado-requisitos-entrada-maldivas", "maldives-visa-entry-requirements"),
     "tax": ("impuestos-tasas-maldivas", "maldives-taxes-and-fees-explained"),
     "time": ("mejor-epoca-para-viajar-a-maldivas", "best-time-to-visit-maldives")}
PAIRS = {}  # en path -> es path (for hreflang)
URLS = []


def at(a): return "atolón " + ATOLL.get(a, a)
def esr(r): return r["slug"] in ES_TXT
def rurl(r): return f"/es/resorts/{r['slug']}/" if esr(r) else f"/resorts/{r['slug']}/"
def usd(n): return f"{n:,.0f} US$".replace(",", ".")


def head(B, title, desc, path, en_path, extra="", og=None):
    h = B.head(title, desc, path, extra + alt_links(B, en_path, path) + '<meta property="og:locale" content="es_ES">', og=og)
    h = h.replace('<html lang="en"', '<html lang="es"', 1).replace(">Skip to content<", ">Saltar al contenido<", 1)
    h = re.sub(r'<nav id="mainnav">.*?</nav>', '<nav id="mainnav" aria-label="Menú principal"><a href="/es/#ranking">Ranking</a><a href="/es/guias/' + G["time"][0] + '/">Mejor época</a><a href="/es/guias/' + G["tax"][0] + '/">Precios e impuestos</a><a href="/es/guias/">Guías</a><a href="/expert/" lang="en">Expert (EN)</a><a href="' + (en_path or "/") + '" hreflang="en" lang="en">English</a></nav>', h, count=1, flags=re.S)
    h = h.replace('<a class="logo" href="/">', '<a class="logo" href="/es/">', 1)
    h = re.sub(r'<a class="btn btn-primary" href="/#quiz" data-quiz>Find my resort</a><a class="mquiz"[^>]*>.*?</a>', '<a class="btn btn-primary" href="/es/#ranking">Ver ranking</a>', h, count=1, flags=re.S)
    h = h.replace('aria-label="Search MaldivesScore (Ctrl+K)" title="Search — press / or Ctrl+K"', 'aria-label="Buscar en MaldivesScore" title="Buscar (en inglés)"', 1).replace("<span>Search</span>", "<span>Buscar</span>", 1)
    h = h.replace('aria-label="Your shortlist"', 'aria-label="Tu lista de favoritos"', 1).replace('aria-label="Menu"', 'aria-label="Menú"', 1)
    return h


def alt_links(B, en, es):
    if not en: return ""
    PAIRS[en] = es
    return (f'<link rel="alternate" hreflang="en" href="{B.SITE}{en}"><link rel="alternate" hreflang="es" href="{B.SITE}{es}">'
            f'<link rel="alternate" hreflang="x-default" href="{B.SITE}{en}">')


BNAV = '<nav class="bnav" aria-label="Accesos rápidos"><a href="/es/#ranking"><span aria-hidden="true">🏆</span>Ranking</a><a href="/es/guias/"><span aria-hidden="true">📚</span>Guías</a><a href="/shortlist/"><span aria-hidden="true">♥</span>Favoritos <i data-slc></i></a><a href="/es/guias/' + G["tax"][0] + '/"><span aria-hidden="true">💲</span>Precios</a></nav>'


def foot(B):
    f = B.foot()
    tail = f[f.index("</footer>") + len("</footer>"):]
    return BNAV + f'''</main><footer><div class="wrap"><div class="cols"><div><a class="logo" href="/es/" style="color:#fff;opacity:1"><span class="dot"><i style="background:var(--navy);color:#fff">92</i></span><span>Maldives<b>Score</b></span></a><p style="max-width:340px;opacity:.75">El ranking independiente y basado en datos de los resorts de Maldivas. Una puntuación, el mismo método para todos y hechos con fuente oficial.</p><p class="follow"><a href="/de/" hreflang="de" lang="de">🇩🇪 Deutsch</a> · <a href="/it/" hreflang="it" lang="it">🇮🇹 Italiano</a></p></div>
<div><h2 class="fh">En español</h2><a href="/es/">Inicio</a><a href="/es/#ranking">Ranking de resorts</a><a href="/es/guias/">Todas las guías</a><a href="/es/guias/{G["time"][0]}/">Mejor época para ir</a><a href="/es/guias/{G["visa"][0]}/">Visado y entrada</a><a href="/es/guias/{G["tax"][0]}/">Impuestos y tasas</a></div>
<div><h2 class="fh">En inglés (más detalle)</h2><a href="/" hreflang="en">English homepage</a><a href="/best/" hreflang="en">Best for… rankings</a><a href="/atolls/" hreflang="en">Atolls</a><a href="/when-to-go/" hreflang="en">Month by month</a><a href="/expert/" hreflang="en">Maldives Expert (AI)</a></div>
<div><h2 class="fh">MaldivesScore</h2><a href="/methodology/" hreflang="en">Cómo puntuamos (EN)</a><a href="/editorial-standards/" hreflang="en">Normas editoriales (EN)</a><a href="/corrections/" hreflang="en">Correcciones (EN)</a><a href="/methodology/#money" hreflang="en">Cómo ganamos dinero (EN)</a></div></div>
<p class="ftrust" aria-label="Nuestras promesas"><span>✓ El mismo método para cada resort</span><span>✓ Sin posiciones pagadas</span><span>✓ Hechos con fuente oficial</span><span>✓ Correcciones públicas</span></p>
<div class="legal">© {B.YEAR} MaldivesScore. Las puntuaciones son valoraciones editoriales independientes. Podemos ganar una comisión si reservas a través de nuestros enlaces; nunca cambia una puntuación.</div></div></footer>''' + tail


def write(B, path, content):
    content = B.a11y(content)
    import builtins
    g = vars(B)
    if "THEME_INIT" in g: content = content.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + g["THEME_INIT"], 1).replace('<button class="burger"', g["THEME_BTN"].replace("Switch to dark mode", "Cambiar a modo oscuro") + '<button class="burger"', 1)
    p = os.path.join(B.OUT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content)
    URLS.append(path)


def faq_html(faqs):
    return ('<div class="panel" id="faq"><h2>Preguntas frecuentes</h2>' + "".join(f'<details class="faq"><summary>{E(q)}</summary><p>{a}</p></details>' for q, a in faqs) + '</div>')


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}


def bars(r):
    return '<div class="bars">' + "".join(f'<div class="bar"><span>{LAB[k]}<b style="color:var(--ink)">{r["s"][k]}/10</b></span><i role="meter" aria-valuemin="0" aria-valuemax="10" aria-valuenow="{r["s"][k]}" aria-label="{LAB[k]}: {r["s"][k]} de 10"><b style="width:{r["s"][k]*10}%"></b></i></div>' for k in LAB) + '</div>'


def months_es(B, r): return ", ".join(MES[i] for i in B.rmonths(r))


def price_panel(B, r):
    P = json.load(open("prices.json")); p = P.get(r["slug"]); meta = P["_meta"]
    if not p: return ""
    st = meta["stays"]
    fmt = lambda d: f"{int(d[8:])} {MES[int(d[5:7])-1][:3]} {d[:4]}"
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{fmt(st[k][0])} – {fmt(st[k][1])}</td><td>{usd(p[k]) if p.get(k) else "Sin disponibilidad"}</td></tr>' for k, lab in (("peak", "Temporada alta (febrero)"), ("shoulder", "Intermedia (mayo)"), ("low", "Baja (agosto)")))
    return (f'<div class="panel" id="precio"><h2>💲 Precio de referencia</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Temporada</th><th scope="col">Fechas</th><th scope="col">Desde / noche</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="muted fsrc">Habitación más barata que devolvió Booking.com para 2 adultos y 3 noches, en dólares, consultada el {fmt(meta["captured"])}. Es una foto fija, no un presupuesto: los precios cambian a diario. Impuestos y tasas: <a href="/es/guias/{G["tax"][0]}/">guía de impuestos en Maldivas</a>.</p>'
            f'<p><a class="btn btn-primary" href="{B.aff(r, "es-resort-price")}" rel="sponsored nofollow">Ver precios para tus fechas</a></p></div>')


def resort_page(B, r):
    t = ES_TXT[r["slug"]]; d = r["d"]; n = len(B.RESORTS); s = r["slug"]
    trf = TRF.get(r["transfer"], r["transfer"].lower())
    sea = r["transfer"] == "Seaplane"
    bk = B.BK.get(s) or {}
    photos = bk.get("photos") or []
    gal = ("<div class=\"panel\" id=\"fotos\"><h2>📷 Fotos</h2><div class=\"esgal\">" + "".join(f'<img src="{E(u)}" alt="{E(r["name"])}, Maldivas — foto {i+1} de Booking.com" width="500" height="334" loading="{"eager" if i == 0 else "lazy"}"{" fetchpriority=\"high\"" if i == 0 else ""} decoding="async" referrerpolicy="no-referrer">' for i, u in enumerate(photos[:5])) + '</div><p class="muted fsrc">Fotos: Booking.com.</p></div>') if photos else ""
    rest = d.get("restaurants") or []
    rest_rows = "".join(f'<tr><th scope="row">{E(x["name"])}</th><td>{E(t["rest"][i] if i < len(t["rest"]) else x.get("style", ""))}</td></tr>' for i, x in enumerate(rest))
    strong = sorted(LAB, key=lambda k: -r["s"][k])[:3]; weak = min(LAB, key=lambda k: r["s"][k])
    bkscore = f'{bk["score"]:.1f}'.replace(".", ",") if bk.get("score") else None
    late = ("Los hidroaviones solo vuelan con luz de día: si aterrizas a última hora de la tarde o de noche, lo normal es dormir antes en Malé o Hulhumalé. Trans Maldivian Airways pide aterrizar antes de las 15:30 para enlazar el mismo día y permite 20 kg de equipaje facturado más 5 kg de mano por persona."
            if sea else ("El traslado no depende de la luz del día, así que funciona también con vuelos que llegan tarde." if r["transfer"] in ("Speedboat", "Yacht") else "El vuelo doméstico y el barco dependen de horarios fijos; consulta con el resort a qué hora debe aterrizar tu vuelo internacional."))
    rv = [x for x in sorted(B.RESORTS, key=lambda x: x["rank"]) if x is not r and esr(x)]
    rv = sorted(rv, key=lambda x: -(len(set(x["tags"]) & set(r["tags"])) * 10 + x["score"] / 10 + (5 if x["atoll"] == r["atoll"] else 0)))[:3]
    faqs = [(f"¿Merece la pena {r['name']}?", f"{E(r['name'])} obtiene {r['score']}/100 en MaldivesScore y es el nº {r['rank']} de {n} resorts. Destaca en {', '.join(LAB[k].lower() for k in strong)}. {E(t['why'])}"),
            (f"¿Cómo se llega a {r['name']}?", f"Desde el aeropuerto internacional Velana (Malé) el traslado es en {trf}, de unos {r['mins']} minutos. {late}"),
            (f"¿Cuál es la mejor época para ir a {r['name']}?", f"Está en el {at(r['atoll'])}: {BESTM.get(r['atoll'], BESTM_DEF)}. En nuestro ranking mes a mes rinde mejor en {months_es(B, r)}.")]
    if t.get("kids"): faqs.append((f"¿Tiene club infantil {r['name']}?", E(t["kids"]) + "."))
    if t.get("reef"): faqs.append((f"¿Se puede hacer snorkel en {r['name']}?", E(t["reef"]) + f" Nuestra nota de arrecife: {r['s']['reef']}/10."))
    if rest: faqs.append((f"¿Cuántos restaurantes tiene {r['name']}?", f"Contamos {len(rest)} restaurantes y bares: " + ", ".join(E(x["name"]) for x in rest) + "."))
    if r["atoll"] == "Baa": faqs.append((f"¿Se ven mantarrayas desde {r['name']}?", "Está en el atolón Baa, donde se encuentra Hanifaru Bay: un área marina protegida solo para snorkel, famosa por las concentraciones de mantas que se alimentan, aproximadamente de mayo a noviembre. Las visitas son guiadas y con cupo; pide al resort que las reserve."))
    faqs.append(("¿Qué impuestos se suman al precio?", f'La mayoría de los resorts añaden un 10 % de cargo por servicio, un 17 % de T-GST (desde el 1 de julio de 2025) sobre el precio más el servicio y una tasa verde de 12 US$ por huésped y noche (desde el 1 de enero de 2025; los menores de dos años están exentos). Lo explicamos en nuestra <a href="/es/guias/{G["tax"][0]}/">guía de impuestos</a>.'))
    if rv: faqs.append((f"¿Qué alternativa hay a {r['name']}?", f"Por perfil, la más parecida es <a href=\"{rurl(rv[0])}\">{E(rv[0]['name'])}</a> ({rv[0]['score']}/100, {at(rv[0]['atoll'])})."))
    srcs = d.get("sources") or []
    ld = [{"@context": "https://schema.org", "@type": "Hotel", "name": r["name"], "inLanguage": "es", "address": {"@type": "PostalAddress", "addressRegion": f"{r['atoll']} Atoll", "addressCountry": "MV"}, "url": f"{B.SITE}/es/resorts/{s}/", **({"image": photos[:3]} if photos else {}), **({"numberOfRooms": d["villa_count"]} if d.get("villa_count") else {}),
           "review": {"@type": "Review", "inLanguage": "es", "author": {"@type": "Organization", "name": "MaldivesScore"}, "reviewRating": {"@type": "Rating", "ratingValue": r["score"], "bestRating": 100, "worstRating": 0}, "reviewBody": t["why"]}},
          B.crumbs_ld([("Inicio", "/es/"), ("Resorts", "/es/#ranking"), (r["name"], f"/es/resorts/{s}/")]), faq_ld(faqs)]
    title = f"{r['name']}: opinión y puntuación {B.YEAR} ({r['score']}/100)"
    desc = f"{r['name']} ({at(r['atoll'])}) obtiene {r['score']}/100: villas, arrecife, restaurantes, traslado en {trf}, club infantil y mejor época, con fuentes oficiales."
    pre = f'<link rel="preload" as="image" href="{E(photos[0])}" fetchpriority="high">' if photos else ""
    body = f'''<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/es/">Inicio</a> / <a href="/es/#ranking">Resorts</a> / {E(r['name'])}</div>
<span class="pill">Nº {r['rank']} de {n} · {at(r['atoll'])} · {TIER[r['tier']]}</span><h1 style="font-size:clamp(32px,5vw,56px);margin:14px 0 10px">{E(r['name'])}: opinión y puntuación</h1>
<p style="font-size:19px;opacity:.88;max-width:700px;margin:0">{E(t['why'])}</p>
<p class="btnrow" style="margin-top:18px"><a class="btn btn-primary" href="{B.aff(r, 'es-resort-hero')}" rel="sponsored nofollow">Ver precios en Booking.com</a> <a class="btn btn-ghost" href="/resorts/{s}/" hreflang="en" lang="en">Full review in English</a></p></div></section>
<section><div class="wrap"><div class="esgrid">
<div class="panel" id="resumen"><h2>En resumen</h2><dl class="esfacts"><dt>Puntuación</dt><dd><b>{r['score']}/100</b> (nº {r['rank']} de {n})</dd><dt>Ubicación</dt><dd>{at(r['atoll'])}</dd><dt>Traslado</dt><dd>{trf.capitalize()}, unos {r['mins']} min desde Malé</dd>{f"<dt>Villas</dt><dd>{d['villa_count']}</dd>" if d.get('villa_count') else ''}{f"<dt>Nota en Booking.com</dt><dd>{bkscore}/10" + (f" ({bk['reviews']} opiniones)" if bk.get('reviews') else '') + "</dd>" if bkscore else ''}<dt>Lo más destacado</dt><dd>{E(t['hl'])}</dd><dt>Mejores meses</dt><dd>{months_es(B, r)}</dd></dl></div>
<div class="panel" id="por-que"><h2>Por qué tiene un {r['score']}</h2><p>{E(t['why'])}</p><p><b>Donde brilla:</b> {', '.join(LAB[k] for k in strong)}. <b>Punto más flojo:</b> {LAB[weak]} ({r['s'][weak]}/10).</p><p><b>✅ Ideal para:</b> {E(t['best'])}.<br><b>⛔ Evítalo si buscas:</b> {E(t['notfor'])}.</p></div>
<div class="panel" id="notas"><h2>Puntuación por categoría</h2>{bars(r)}<p class="muted fsrc">Notas editoriales de 0 a 10 con el mismo método para los {n} resorts (<a href="/methodology/" hreflang="en">metodología, en inglés</a>).</p></div>
{gal}
<div class="panel" id="villas"><h2>🏝️ Villas</h2><p>{(f"{E(r['name'])} tiene {d['villa_count']} villas. " if d.get('villa_count') else '')}Categorías principales (con su nombre oficial):</p><ul class="ticks">{''.join(f'<li lang="en">{E(v)}</li>' for v in d.get('villas') or [])}</ul></div>
{(f'<div class="panel" id="restaurantes"><h2>🍽️ Restaurantes y bares ({len(rest)})</h2><p>{E(t["dining"])}</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Nombre</th><th scope="col">Estilo</th></tr></thead><tbody>{rest_rows}</tbody></table></div></div>') if rest else ''}
<div class="panel" id="spa"><h2>💆 Spa y gimnasio</h2><p>{E(t['spa'] or t['gym'])}</p><p>{E(t['gym'])} Nuestra nota de gimnasio y bienestar: <b>{r['s']['fitness']}/10</b>.</p></div>
<div class="panel" id="familias"><h2>🧒 Niños y familias</h2><p>{E(t['kids']) + '.' if t.get('kids') else 'El resort no publica un club infantil formal.'} Nota para familias: <b>{r['s']['family']}/10</b>.</p></div>
<div class="panel" id="arrecife"><h2>🐠 Arrecife y snorkel</h2><p>{E(t['reef']) if t.get('reef') else 'El resort no publica detalles concretos de su arrecife; nuestra nota se basa en el atolón y en las opiniones verificadas.'} Nota de arrecife: <b>{r['s']['reef']}/10</b>.</p></div>
<div class="panel" id="traslado"><h2>🛬 Cómo llegar</h2><p>Desde el aeropuerto internacional Velana (Malé): <b>{trf}</b>, unos <b>{r['mins']} minutos</b>. {late}</p></div>
<div class="panel" id="cuando"><h2>📅 Mejor época</h2><p>{at(r['atoll']).capitalize()}: {BESTM.get(r['atoll'], BESTM_DEF)}. En nuestro ranking mes a mes, {E(r['name'])} rinde mejor en <b>{months_es(B, r)}</b>. Mes a mes: <a href="/es/guias/{G['time'][0]}/">mejor época para viajar a Maldivas</a>.</p></div>
<div class="panel" id="pros"><h2>Pros y contras</h2><div class="procon"><div><h3>👍 Pros</h3><ul class="ticks">{''.join(f'<li>{E(x)}</li>' for x in t['pros'])}</ul></div><div><h3>👎 Contras</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['cons'])}</ul></div></div></div>
{price_panel(B, r)}
{faq_html(faqs)}
{('<div class="panel" id="alternativas"><h2>Alternativas parecidas</h2><ul>' + ''.join(f'<li><a href="{rurl(x)}">{E(x["name"])}</a> — {x["score"]}/100, {at(x["atoll"])}: {E(ES_TXT[x["slug"]]["hl"])}</li>' for x in rv) + '</ul></div>') if rv else ''}
<div class="panel" id="mas"><h2>Más detalle (en inglés)</h2><p>La versión inglesa tiene 13 páginas por resort: <a href="/resorts/{s}/villas/" hreflang="en">villas</a>, <a href="/resorts/{s}/restaurants/" hreflang="en">restaurantes</a>, <a href="/resorts/{s}/getting-there/" hreflang="en">traslado</a>, <a href="/resorts/{s}/best-time/" hreflang="en">mes a mes</a>, <a href="/resorts/{s}/reviews/" hreflang="en">opiniones</a> y más.</p>{('<p class="muted fsrc">Fuentes oficiales: ' + ' · '.join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(B.dom(u))}</a>' for u in srcs) + '</p>') if srcs else ''}<p class="muted">Actualizado: diciembre de {B.YEAR}.</p></div>
</div></div></section>'''
    return head(B, title, desc, f"/es/resorts/{s}/", f"/resorts/{s}/", "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld) + pre, og=photos[0] if photos else None) + body + foot(B)


def home(B):
    rs = sorted(B.RESORTS, key=lambda r: r["rank"]); n = len(rs)
    top3 = [r for r in rs if esr(r)][:3]
    cards = "".join(f'<a class="escard" href="{rurl(r)}">{B.img(r, 0, "ph", eager=(i == 0))}<span class="esc"><b>{E(r["name"])}</b><span>{r["score"]}/100 · {at(r["atoll"])}</span><span>{E(ES_TXT[r["slug"]]["hl"])}</span></span></a>' for i, r in enumerate(top3))
    rows = "".join(f'<tr><td>{r["rank"]}</td><th scope="row"><a href="{rurl(r)}"{"" if esr(r) else " hreflang=\"en\""}>{E(r["name"])}</a>{"" if esr(r) else " <small class=\"muted\">(EN)</small>"}</th><td>{r["score"]}</td><td>{at(r["atoll"]).replace("atolón ", "")}</td><td>{TRF.get(r["transfer"])}, {r["mins"]} min</td></tr>' for r in rs)
    def pick(key, cond=lambda r: True, k=4): return [r for r in sorted(rs, key=lambda r: (-r["s"][key], r["rank"])) if cond(r)][:k]
    lists = [("💑 Lunas de miel", "/best/honeymoon/", sorted([r for r in rs if set(r["tags"]) & {"romance", "adults-only", "overwater"}], key=lambda r: r["rank"])[:4]),
             ("👨‍👩‍👧 Familias", "/best/families/", pick("family")),
             ("🐠 Snorkel y arrecife", "/best/snorkelling/", pick("reef")),
             ("🚤 Sin hidroavión", "/best/no-seaplane/", [r for r in rs if r["transfer"] in ("Speedboat", "Yacht")][:4]),
             ("🏋️ Bienestar y gimnasio", "/best/gym-wellness/", pick("fitness")),
             ("💸 Mejor relación calidad-precio", "/best/value/", pick("value"))]
    lhtml = "".join(f'<div class="panel"><h3>{lab}</h3><ol>' + "".join(f'<li><a href="{rurl(r)}">{E(r["name"])}</a> <span class="muted">{r["score"]}/100</span></li>' for r in lst) + f'</ol><p><a href="{u}" hreflang="en">Ranking completo (EN) →</a></p></div>' for lab, u, lst in lists)
    faqs = [("¿Cuál es el mejor resort de Maldivas?", f'En nuestro ranking de {n} resorts, el nº 1 es <a href="{rurl(rs[0])}">{E(rs[0]["name"])}</a> ({rs[0]["score"]}/100), seguido de {E(rs[1]["name"])} y {E(rs[2]["name"])}. El mejor para ti depende del viaje: familias, luna de miel, snorkel o presupuesto.'),
            ("¿Cuándo es mejor viajar a Maldivas?", f'De diciembre a abril es la estación seca, con el mar más tranquilo y los precios más altos. Finales de abril y noviembre suelen equilibrar tiempo y precio. Mes a mes en nuestra <a href="/es/guias/{G["time"][0]}/">guía de la mejor época</a>.'),
            ("¿Hace falta visado para ir a Maldivas?", f'No hay que pedirlo antes: el visado de turista se concede a la llegada. Sí hay que rellenar la declaración IMUGA en las 96 horas previas al vuelo y llevar el pasaporte con al menos un mes de validez. Detalles en la <a href="/es/guias/{G["visa"][0]}/">guía de visado y entrada</a>.'),
            ("¿Qué impuestos tiene un resort en Maldivas?", f'Normalmente un 10 % de servicio, un 17 % de T-GST y 12 US$ de tasa verde por huésped y noche: suman cerca de un tercio al precio sin impuestos. Ejemplo completo en la <a href="/es/guias/{G["tax"][0]}/">guía de impuestos</a>.'),
            ("¿Cómo puntúa MaldivesScore?", 'Cada resort recibe una nota de 0 a 10 en siete criterios —villas, arrecife, gastronomía, gimnasio y bienestar, servicio, relación calidad-precio y familias— con el mismo método para todos, y una puntuación final sobre 100. No aceptamos posiciones pagadas.')]
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "MaldivesScore", "url": f"{B.SITE}/es/", "inLanguage": "es"},
          {"@context": "https://schema.org", "@type": "ItemList", "name": "Ranking de resorts de Maldivas", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": B.SITE + rurl(r), "name": r["name"]} for i, r in enumerate(rs[:20])]}, faq_ld(faqs)]
    body = f'''<section class="dhero"><div class="wrap"><span class="pill">🇪🇸 Edición en español · {n} resorts puntuados</span><h1 style="font-size:clamp(32px,5vw,58px);margin:14px 0 10px">Los mejores resorts de Maldivas, puntuados con datos</h1>
<p style="font-size:19px;opacity:.88;max-width:720px;margin:0">Un ranking independiente de {n} resorts con el mismo método para todos: villas, arrecife, gastronomía, gimnasio, servicio, precio y familias. Sin posiciones pagadas y con cada dato enlazado a su fuente oficial.</p>
<p class="btnrow" style="margin-top:18px"><a class="btn btn-primary" href="#ranking">Ver el ranking</a> <a class="btn btn-ghost" href="/es/guias/">Guías prácticas</a></p></div></section>
<section><div class="wrap">
<h2 class="h2">Los tres primeros</h2><div class="escards">{cards}</div>
<h2 class="h2" style="margin-top:40px">Por tipo de viaje</h2><div class="eslists">{lhtml}</div>
<h2 class="h2" id="ranking" style="margin-top:40px">Ranking completo: {n} resorts</h2><p class="sub">Los {n} resorts tienen ficha completa en español.</p>
<div class="tblwrap"><table class="tbl esrank"><thead><tr><th scope="col">Nº</th><th scope="col">Resort</th><th scope="col">Nota</th><th scope="col">Atolón</th><th scope="col">Traslado</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2 class="h2" style="margin-top:40px">Guías para planificar</h2><div class="eslists">{guide_cards()}</div>
<div class="panel"><h2>Cómo trabajamos</h2><p>Puntuamos cada resort de 0 a 10 en siete criterios con pesos fijos y lo convertimos en una nota sobre 100. Los datos (villas, restaurantes, clubes infantiles, traslados, arrecife) salen de las webs y fichas oficiales de cada resort, y los enlazamos. Los precios son fotos fechadas de Booking.com, nunca inventados. Si reservas desde nuestros botones podemos cobrar una comisión, que no cambia ninguna nota.</p></div>
{faq_html(faqs)}
</div></section>'''
    return head(B, "Mejores resorts de Maldivas 2026: ranking con datos | MaldivesScore", f"Ranking independiente de {n} resorts de Maldivas con el mismo método: villas, arrecife, restaurantes, traslado, precios y la mejor época. Sin posiciones pagadas.", "/es/", "/", "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)) + body + foot(B)


GUIDES = []  # (slug, title, desc)


def guide_cards():
    return "".join(f'<div class="panel"><h3><a href="/es/guias/{s}/">{E(t)}</a></h3><p>{E(d)}</p></div>' for s, t, d, _ in GUIDES)


def guide_page(B, slug, en, title, h1, desc, body, faqs, srcs):
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "inLanguage": "es", "datePublished": "2026-12-01", "dateModified": B.TODAY, "author": {"@type": "Organization", "name": "MaldivesScore"}, "publisher": {"@type": "Organization", "name": "MaldivesScore"}, "mainEntityOfPage": f"{B.SITE}/es/guias/{slug}/"},
          B.crumbs_ld([("Inicio", "/es/"), ("Guías", "/es/guias/"), (h1, f"/es/guias/{slug}/")]), faq_ld(faqs)]
    src = '<p class="muted fsrc">Fuentes (consultadas el 30 de noviembre de 2026): ' + " · ".join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(l)}</a>' for l, u in srcs) + '. Las normas cambian: compruébalas antes de volar.</p>'
    others = "".join(f'<li><a href="/es/guias/{s}/">{E(t)}</a></li>' for s, t, _, _ in GUIDES if s != slug)
    page = f'''<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/es/">Inicio</a> / <a href="/es/guias/">Guías</a> / {E(h1)}</div><h1 style="font-size:clamp(30px,4.6vw,52px);margin:10px 0">{E(h1)}</h1><p style="font-size:18px;opacity:.88;max-width:720px;margin:0">{E(desc)}</p><p class="muted" style="opacity:.8">Actualizado: diciembre de {B.YEAR} · <a href="/blog/{en}/" hreflang="en" lang="en" style="color:inherit">Read in English</a></p></div></section>
<section><div class="wrap esart"><article class="panel">{body}{src}</article>{faq_html(faqs)}<div class="panel"><h2>Sigue leyendo</h2><ul>{others}<li><a href="/es/#ranking">Ranking de resorts de Maldivas</a></li></ul></div></div></section>'''
    return head(B, title, desc, f"/es/guias/{slug}/", f"/blog/{en}/", "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)) + page + foot(B)


def late_list(B):
    rs = sorted([r for r in B.RESORTS if r["transfer"] in ("Speedboat", "Yacht")], key=lambda r: (r["mins"], -r["score"]))[:8]
    return "<ul>" + "".join(f'<li><a href="{rurl(r)}"{"" if esr(r) else " hreflang=\"en\""}>{E(r["name"])}</a> — {TRF[r["transfer"]]}, unos {r["mins"]} min ({r["score"]}/100)</li>' for r in rs) + "</ul>"


def g_visa(B):
    body = f'''<div class="tldr"><h2>Lo esencial</h2><ul class="ticks"><li><b>Sin visado previo:</b> el visado de turista se concede a la llegada a todas las nacionalidades; el Ministerio de Exteriores británico habla de 30 días.</li><li><b>Declaración IMUGA:</b> obligatoria para todos los viajeros al entrar y al salir; el aeropuerto pide hacerla en las 96 horas previas al vuelo.</li><li><b>Pasaporte:</b> válido al menos un mes después de la llegada (tu aerolínea puede pedir más).</li><li><b>Alcohol:</b> no se puede entrar con él; el comprado en el duty free se confisca. Los resorts sí lo sirven.</li></ul></div>
<h2>Visado de turista: se concede al llegar</h2><p>El operador del aeropuerto internacional Velana indica que el visado de turista se concede a la llegada a todas las nacionalidades, sin aprobación previa. El Ministerio de Exteriores del Reino Unido precisa que es un visado de 30 días. El visado de trabajo, en cambio, hay que tramitarlo antes de viajar.</p><p>La entrada la decide el agente de inmigración en el aeropuerto. Ten a mano el billete de vuelta o de salida confirmado, una reserva confirmada y pagada en un hotel o resort registrado, o prueba de fondos suficientes para la estancia. Los niños necesitan su propio pasaporte.</p>
<h2>La declaración IMUGA (antes de volar)</h2><p>Todos los viajeros que entran o salen de Maldivas deben enviar la Traveller Declaration en el portal oficial IMUGA del Gobierno. El aeropuerto pide completarla en las <b>96 horas previas al vuelo</b>. Son unos minutos por persona: pide el vuelo, los datos del pasaporte y dónde te alojas, así que ten la reserva del resort a mano. Hay que repetirla para el viaje de vuelta.</p>
<h2>Validez del pasaporte</h2><p>El pasaporte debe caducar al menos un mes después del día de llegada, según el Ministerio de Exteriores británico; el aeropuerto pide además pasaporte con zona de lectura mecánica y no acepta pasaportes con validez prorrogada. Muchas aerolíneas aplican normas propias más estrictas: consúltalo también con la tuya.</p>
<h2>Salud: fiebre amarilla solo si vienes de un país de riesgo</h2><p>Solo se exige el certificado de vacunación de la fiebre amarilla si llegas desde un país con riesgo de transmisión; los menores de un año están exentos. Las páginas oficiales no mencionan ningún otro certificado de vacunación.</p>
<h2>Qué no puedes llevar</h2><p>Maldivas es un país musulmán y sus normas de aduana lo reflejan. El aeropuerto considera <b>prohibidos</b>: estupefacientes y sustancias psicotrópicas, material pornográfico, material religioso ofensivo para el islam, ídolos para el culto y cerdos vivos. Y <b>restringidos</b> (requieren permiso): alcohol y licores, cerdo y derivados, productos químicos, mascotas, armas de fuego, plantas y animales vivos y medicamentos (lleva receta). La franquicia de tabaco es de 200 cigarrillos, 25 puros y 250 g de tabaco.</p>
<h2>Alcohol: en el resort sí, en la maleta no</h2><p>No lleves alcohol: importarlo sin autorización está prohibido y el aeropuerto confisca a la llegada el alcohol comprado en el duty free. Los resorts y hoteles turísticos lo sirven con una licencia especial. En las islas habitadas (las de las casas de huéspedes) no se vende alcohol; los resorts y los barcos turísticos son la excepción.</p>
<h2>¿Aterrizas tarde? Elige un resort al que puedas llegar</h2><p>Después del vuelo vienen inmigración y el mostrador de traslados, y los hidroaviones solo vuelan de día. Si tu vuelo llega por la tarde-noche, estos resorts de nuestro ranking tienen los traslados en barco más cortos desde Velana:</p>{late_list(B)}
<h2>Lista de comprobación</h2><ul class="ticks"><li>Pasaporte válido al menos un mes después de la llegada (o más, si lo pide tu aerolínea).</li><li>Declaración IMUGA enviada en las 96 horas previas, por cada viajero.</li><li>Billete de vuelta y confirmación del resort, impresos o en el móvil.</li><li>Certificado de fiebre amarilla si vienes de un país de riesgo.</li><li>Nada de alcohol, cerdo ni ídolos religiosos en la maleta; recetas de tus medicamentos.</li></ul>'''
    faqs = [("¿Necesito visado para viajar a Maldivas?", "No hay que solicitarlo antes. El visado de turista se concede a la llegada a todas las nacionalidades; el Ministerio de Exteriores británico indica 30 días."),
            ("¿Qué es la declaración IMUGA?", "Es la declaración de viajero en línea del Gobierno de Maldivas. Todos los viajeros que entran o salen deben enviarla; el aeropuerto pide hacerlo en las 96 horas previas al vuelo."),
            ("¿Cuánta validez debe tener el pasaporte?", "Al menos un mes después de la fecha de llegada, según el Ministerio de Exteriores británico y el aeropuerto; tu aerolínea puede exigir más."),
            ("¿Puedo llevar alcohol a Maldivas?", "No. Importar alcohol sin autorización está prohibido y el comprado en el duty free se confisca en el aeropuerto. Los resorts y hoteles lo venden con licencia especial.")]
    srcs = [("Aeropuerto Internacional Velana — guía de llegada", "https://velana.macl.aero/guide/arrival"), ("UK Foreign Office — requisitos de entrada en Maldivas", "https://www.gov.uk/foreign-travel-advice/maldives/entry-requirements")]
    return body, faqs, srcs


def g_tax(B):
    P = json.load(open("prices.json")); cap = P["_meta"]["captured"]
    low = sorted([(min(v for v in p.values() if v), s) for s, p in P.items() if s != "_meta" and any(p.values()) and s in B.BY], key=lambda x: x[0])[:8]
    rows = "".join(f'<tr><th scope="row"><a href="{rurl(B.BY[s])}"{"" if esr(B.BY[s]) else " hreflang=\"en\""}>{E(B.BY[s]["name"])}</a></th><td>{at(B.BY[s]["atoll"]).replace("atolón ", "")}</td><td>{usd(v)}</td><td>{B.BY[s]["score"]}</td></tr>' for v, s in low)
    body = f'''<div class="tldr"><h2>Lo esencial</h2><ul class="ticks"><li>La mayoría de los resorts añaden un <b>10 % de cargo por servicio</b>.</li><li>Después, un <b>17 % de T-GST</b> (impuesto turístico, desde el 1 de julio de 2025) sobre el precio más el servicio.</li><li>Y una <b>tasa verde de 12 US$ por huésped y noche</b> (desde el 1 de enero de 2025; menores de dos años exentos).</li><li>Sobre una tarifa sin impuestos, todo junto suma <b>alrededor de un tercio</b>.</li></ul></div>
<p>El precio de un resort de Maldivas que ves en internet a menudo no es el que pagas. Encima de la tarifa de la habitación van tres cargos: el de servicio, el T-GST y la tasa verde. Aquí explicamos qué es cada uno, cómo se acumulan y cómo saber si un precio ya los incluye.</p>
<h2>Los tres cargos de la factura</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Cargo</th><th scope="col">Importe</th><th scope="col">Sobre qué</th><th scope="col">Desde</th></tr></thead><tbody><tr><th scope="row">Cargo por servicio</th><td>10 %</td><td>Habitación, comida, bebida y casi todos los servicios (lo añaden la mayoría de los resorts)</td><td>Desde hace años</td></tr><tr><th scope="row">T-GST (impuesto turístico)</th><td>17 %</td><td>Bienes y servicios turísticos, normalmente sobre el precio más el servicio</td><td>1 de julio de 2025 (antes, 16 %)</td></tr><tr><th scope="row">Tasa verde</th><td>12 US$ por huésped y noche</td><td>Cada huésped en resorts; menores de dos años exentos</td><td>1 de enero de 2025 (antes, 6 US$)</td></tr></tbody></table></div>
<h2>Ejemplo: una villa de 1.000 US$ la noche durante una semana</h2><p>Dos adultos, siete noches, tarifa sin impuestos de 1.000 US$ por noche:</p><ul><li>Habitación: 7 × 1.000 = 7.000 US$</li><li>Servicio 10 %: 700 US$</li><li>T-GST 17 % sobre habitación + servicio: 1.309 US$</li><li>Tasa verde: 12 × 2 huéspedes × 7 noches = 168 US$</li><li><b>Total: 9.177 US$</b>, unos 1.311 US$ por noche: un 31 % más que la tarifa sin impuestos.</li></ul><p>La misma cuenta se aplica a todo lo que firmas en la isla: una cena de 100 US$ se queda en unos 129 US$ con servicio y T-GST. Los traslados (hidroavión o lancha) suelen ir aparte y también tributan.</p>
<h2>Cómo saber si un precio ya incluye impuestos</h2><ul class="ticks"><li><b>Lee la pantalla final.</b> «Incluye impuestos y cargos» significa que los tres están en el total; «+ impuestos y cargos», que se suman después.</li><li><b>Busca la línea de la tasa verde.</b> Va por huésped y noche, así que a menudo aparece aparte aunque el resto esté incluido, y algunos resorts la cobran a la llegada.</li><li><b>Compara el total por noche con el precio anunciado.</b> Si es cerca de un tercio más alto, el anuncio era sin impuestos.</li><li><b>Mira el régimen.</b> Media pensión, pensión completa o todo incluido cambian lo que firmarás después.</li></ul>
<h2>Lo que cuestan de verdad: foto fechada</h2><p>El {int(cap[8:])} de {MES[int(cap[5:7])-1]} de {cap[:4]} consultamos en Booking.com la misma estancia (2 adultos, 3 noches) en todos los resorts que puntuamos. Los ocho precios «desde» por noche más bajos:</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Atolón</th><th scope="col">Desde / noche</th><th scope="col">Nota</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted fsrc">Habitación más barata que devolvió Booking.com para 2 adultos y 3 noches, en dólares. Es una foto fija, no un presupuesto. Tabla completa (en inglés): <a href="/data/price-seasonality/" hreflang="en">precios por temporada</a>.</p>
<h2>Cinco formas de pagar menos</h2><ol><li><b>Viaja en temporada baja.</b> Los impuestos son porcentajes: si la tarifa baja, bajan también.</li><li><b>Elige el régimen según cómo comes.</b> Cada cena a la carta suma servicio y T-GST; la pensión completa o el todo incluido los agrupan en un solo precio.</li><li><b>Elige un resort cerca del aeropuerto.</b> La lancha suele salir más barata que el hidroavión, y también tributa.</li><li><b>Declara bien a los bebés.</b> Los menores de dos años no pagan tasa verde: comprueba que la reserva indique su edad.</li><li><b>Recuerda que la tasa verde es por persona.</b> Es igual elijas la villa que elijas.</li></ol>'''
    faqs = [("¿Cuántos impuestos se suman al precio de un resort en Maldivas?", "La mayoría añaden un 10 % de servicio, un 17 % de T-GST sobre el precio más el servicio y una tasa verde de 12 US$ por huésped y noche. Sobre una tarifa sin impuestos, alrededor de un tercio más."),
            ("¿Qué es la tasa verde de Maldivas?", "Una tasa de 12 US$ por huésped y noche en los resorts desde el 1 de enero de 2025 (antes eran 6 US$). Los menores de dos años están exentos."),
            ("¿El T-GST se aplica también al cargo por servicio?", "Normalmente sí: el T-GST se calcula sobre el precio más el 10 % de servicio."),
            ("¿Los precios de Booking.com incluyen los impuestos de Maldivas?", "Mira la pantalla final: «incluye impuestos y cargos» significa que están en el total; «+ impuestos y cargos», que se añaden. La tasa verde a veces aparece aparte o se cobra en el resort.")]
    srcs = [("KPMG — reformas del GST, la Ley de Turismo y las tasas aeroportuarias", "https://kpmg.com/us/en/taxnewsflash/news/2024/11/tnf-maldives-amendments-gst-tourism-act-airport-fees-ratified.html"), ("Foto de precios del conector de Booking.com", "https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-source&url=https%3A%2F%2Fwww.booking.com%2F")]
    return body, faqs, srcs


def g_time(B):
    rows = ""
    for i, m in enumerate(B.MONTHS):
        best = [r for r, _ in B.mbest(i, 3)]
        rows += f'<tr><th scope="row"><a href="{B.murl(i)}" hreflang="en">{MES[i].capitalize()}</a></th><td>{SEASON.get(m[1], m[1])}</td><td>{DEMAND.get(m[2], m[2])}</td><td>{MNOTE[i]}</td><td>' + ", ".join(f'<a href="{rurl(r)}"{"" if esr(r) else " hreflang=\"en\""}>{E(r["name"])}</a>' for r in best) + '</td></tr>'
    atl = "".join(f'<li><b>{at(a).capitalize()}:</b> {v}.</li>' for a, v in BESTM.items())
    body = f'''<div class="tldr"><h2>Lo esencial</h2><ul class="ticks"><li><b>De diciembre a abril</b> es la estación seca: mar en calma, mucha visibilidad y los precios más altos.</li><li><b>De mayo a octubre</b> llega el monzón húmedo: más chubascos y viento, pero precios mucho más bajos y temporada de mantas en Baa.</li><li><b>Finales de abril y noviembre</b> suelen ser el mejor equilibrio entre tiempo y precio.</li><li>Navidad, Fin de Año y Semana Santa son las semanas más caras.</li></ul></div>
<p>Maldivas tiene clima tropical todo el año, así que no hay una mala época para bañarse: lo que cambia es la probabilidad de lluvia y viento, el estado del mar y, sobre todo, el precio. Esta tabla resume cada mes con nuestra lectura de la temporada y los tres resorts que mejor puntúan ese mes en nuestro ranking mensual (que pondera el arrecife, la vida marina de cada atolón y el precio).</p>
<h2>Maldivas mes a mes</h2><div class="tblwrap"><table class="tbl stack"><thead><tr><th scope="col">Mes</th><th scope="col">Estación</th><th scope="col">Demanda y precio</th><th scope="col">Qué esperar</th><th scope="col">Mejores resorts ese mes</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted fsrc">Los meses enlazan a nuestras páginas mensuales en inglés, con clima oficial y precios.</p>
<h2>Según el atolón</h2><p>El atolón importa tanto como el mes. Las diferencias principales:</p><ul>{atl}<li><b>Resto de atolones:</b> {BESTM_DEF}.</li></ul>
<h2>Temporada de mantas y tiburones ballena</h2><p>Hanifaru Bay, en el atolón Baa, es un área marina protegida solo para snorkel donde las mantas se concentran para alimentarse, aproximadamente de mayo a noviembre; las visitas son guiadas y con cupo. En el atolón Ari Sur, el arrecife exterior es conocido por los encuentros con tiburones ballena durante todo el año, aunque nunca están garantizados.</p>
<h2>Surf</h2><p>La temporada de olas va aproximadamente de marzo a octubre. Los atolones de Malé Norte, Laamu y Thaa concentran las rompientes más conocidas.</p>
<h2>¿Cuándo ahorrar?</h2><p>Los impuestos son porcentajes, así que una tarifa más baja reduce también la factura final. En nuestra foto de precios de Booking.com, la misma estancia de agosto salió en muchos resorts mucho más barata que la de febrero. Lo explicamos con un ejemplo en la <a href="/es/guias/{G["tax"][0]}/">guía de impuestos y tasas</a>.</p>'''
    faqs = [("¿Cuál es el mejor mes para ir a Maldivas?", "Febrero suele ser el mes más seco y enero, de los más fiables. Por equilibrio entre tiempo y precio, finales de abril y noviembre."),
            ("¿Cuándo es temporada de lluvias en Maldivas?", "El monzón húmedo va aproximadamente de mayo a octubre, con más chubascos y viento; suele llover en ratos, no días enteros, y los precios bajan."),
            ("¿Cuándo se ven mantarrayas en Maldivas?", "En Hanifaru Bay (atolón Baa), aproximadamente de mayo a noviembre, en visitas guiadas de snorkel con cupo."),
            ("¿Cuándo es más barato viajar a Maldivas?", "De junio a septiembre suelen estar los precios más bajos; septiembre es a menudo el mes más tranquilo.")]
    srcs = [("Ranking mensual de MaldivesScore (EN)", f"{B.SITE}/when-to-go/"), ("Clima por meses, datos oficiales (EN)", f"{B.SITE}/blog/maldives-weather-by-month/")]
    return body, faqs, srcs


GSPEC = [("time", "Mejor época para viajar a Maldivas: mes a mes", "Mejor época para viajar a Maldivas (mes a mes)", "Estación seca y húmeda, precios, mantas, surf y los mejores resorts para cada mes del año, con nuestro ranking mensual.", g_time),
         ("visa", "Visado para Maldivas 2026: IMUGA, pasaporte y aduana", "Visado y requisitos de entrada en Maldivas", "Visado a la llegada, declaración IMUGA en las 96 horas previas, validez del pasaporte, qué no se puede llevar y el alcohol, con fuentes oficiales.", g_visa),
         ("tax", "Impuestos en Maldivas: T-GST, tasa verde y servicio", "Impuestos y tasas en Maldivas: lo que se suma al precio", "Cargo por servicio del 10 %, T-GST del 17 % y tasa verde de 12 US$ por persona y noche: cómo se suman, un ejemplo real y cómo pagar menos.", g_tax)]


def build(B):
    URLS.clear(); PAIRS.clear(); GUIDES.clear()
    for k, title, h1, desc, _ in GSPEC: GUIDES.append((G[k][0], h1, desc, k))
    write(B, "/es/", home(B))
    for r in B.RESORTS:
        if esr(r): write(B, f"/es/resorts/{r['slug']}/", resort_page(B, r))
    for k, title, h1, desc, fn in GSPEC:
        body, faqs, srcs = fn(B)
        write(B, f"/es/guias/{G[k][0]}/", guide_page(B, G[k][0], G[k][1], title, h1, desc, body, faqs, srcs))
    hub = (f'<section class="dhero"><div class="wrap"><div class="crumbs"><a href="/es/">Inicio</a> / Guías</div><h1 style="font-size:clamp(30px,4.6vw,52px);margin:10px 0">Guías de Maldivas en español</h1><p style="font-size:18px;opacity:.88;max-width:720px;margin:0">Lo práctico antes de reservar: cuándo ir, qué papeles necesitas y cuánto se suma al precio. Con fuentes oficiales.</p></div></section>'
           f'<section><div class="wrap"><div class="eslists">{guide_cards()}</div><div class="panel"><h2>Más guías en inglés</h2><p>Tenemos más de 45 guías en inglés: <a href="/blog/maldives-trip-cost/" hreflang="en">cuánto cuesta el viaje</a>, <a href="/blog/maldives-seaplane-guide/" hreflang="en">hidroaviones</a>, <a href="/blog/maldives-with-kids/" hreflang="en">con niños</a>, <a href="/blog/maldives-honeymoon-guide/" hreflang="en">luna de miel</a>, <a href="/blog/maldives-local-islands-guesthouses/" hreflang="en">islas locales</a> y <a href="/blog/" hreflang="en">todas las demás</a>.</p></div></div></section>')
    write(B, "/es/guias/", head(B, "Guías de Maldivas en español | MaldivesScore", "Guías prácticas de Maldivas en español: mejor época mes a mes, visado y declaración IMUGA, impuestos y tasas de los resorts, con fuentes oficiales.", "/es/guias/", "/blog/") + hub + foot(B))
    inject_en(B)
    return list(URLS)


def inject_en(B):
    "hreflang + a visible 'Leer en español' link on every English page that has a Spanish version"
    for en, es in PAIRS.items():
        p = os.path.join(B.OUT, en.strip("/"), "index.html")
        if not os.path.exists(p): continue
        h = open(p).read()
        if 'hreflang="es"' in h: continue
        links = f'<link rel="alternate" hreflang="en" href="{B.SITE}{en}"><link rel="alternate" hreflang="es" href="{B.SITE}{es}"><link rel="alternate" hreflang="x-default" href="{B.SITE}{en}">'
        h = h.replace("</head>", links + "</head>", 1)
        h = h.replace('<main id="main" tabindex="-1">', f'<main id="main" tabindex="-1"><p class="langsw"><a href="{es}" hreflang="es" lang="es">🇪🇸 Leer en español</a></p>', 1)
        open(p, "w").write(h)
