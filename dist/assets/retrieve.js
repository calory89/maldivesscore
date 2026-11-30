// Shared retrieval for the Maldives Expert (server: functions/api/ask.js, browser: /assets/retrieve.js).
// Keyword scoring over MaldivesScore's knowledge base with EN/ES/DE/IT/FR synonyms.
export function norm(s) {
  return String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9$]+/g, " ").trim();
}

const STOP = new Set("the a an and or of to in on for with at is are be i we my our me you it this that what which who how best good great want looking resort resorts hotel hotels maldives maldivas malediven maldive el la los las de del en con para por que un una y o mi mis es son quiero mejor mejores hotel der die das und mit fur ich il le di per con une des et pour avec".split(" "));

// query word -> extra terms to search for
const SYN = {
  honeymoon: "honeymoon romance couples privacy", lunademiel: "honeymoon romance couples", luna: "honeymoon romance", miel: "honeymoon", flitterwochen: "honeymoon romance", romantic: "romance honeymoon couples", romantico: "romance honeymoon", pareja: "couples romance honeymoon", couple: "couples romance",
  kids: "kids family children club", children: "kids family children club", family: "family kids children", families: "family kids children", ninos: "kids family children club", nino: "kids family children", hijos: "kids family", familia: "family kids children", bebe: "kids family baby cot", baby: "kids family baby cot", kinder: "kids family children", familie: "family kids", bambini: "kids family children",
  snorkel: "reef snorkelling house", snorkelling: "reef snorkelling house", snorkeling: "reef snorkelling house", esnorquel: "reef snorkelling house", snorkel_es: "reef", arrecife: "reef house snorkelling", reef: "reef house snorkelling", schnorcheln: "reef snorkelling house",
  diving: "diving dive reef marine manta", buceo: "diving dive reef marine", bucear: "diving dive reef", tauchen: "diving dive reef", dive: "diving dive reef marine",
  manta: "manta marine baa hanifaru diving", mantas: "manta marine baa hanifaru", whale: "whale shark ari marine", tiburon: "whale shark marine", ballena: "whale shark", shark: "whale shark marine",
  overwater: "overwater water villa lagoon", water: "overwater water villa lagoon", agua: "overwater water villa lagoon", sobre: "overwater", wasservilla: "overwater water villa",
  allinclusive: "all inclusive allinclusive", inclusive: "all inclusive", todo: "all inclusive", incluido: "all inclusive",
  cheap: "value budget affordable", budget: "value budget affordable", barato: "value budget affordable", economico: "value budget affordable", value: "value budget", gunstig: "value budget affordable", precio: "value",
  luxury: "luxury ultra iconic private", lujo: "luxury ultra iconic", luxus: "luxury ultra",
  gym: "gym fitness wellness yoga", gimnasio: "gym fitness wellness", fitness: "gym fitness wellness", yoga: "yoga wellness fitness", spa: "spa wellness",
  food: "dining restaurant food chef", comida: "dining restaurant food", restaurante: "dining restaurant food", restaurants: "dining restaurant", essen: "dining restaurant food",
  undersea: "undersea underwater restaurant", underwater: "undersea underwater restaurant", submarino: "undersea underwater",
  surf: "surf surfing breaks", surfing: "surf surfing breaks",
  seaplane: "seaplane", hidroavion: "seaplane", speedboat: "speedboat boat short transfer", lancha: "speedboat boat", short: "speedboat short transfer close", cerca: "speedboat short transfer close", rapido: "speedboat short", close: "speedboat short transfer",
  adults: "adults only adults-only", adultos: "adults only adults-only", adult: "adults adults-only",
  eco: "eco sustainable", sustainable: "eco sustainable", sostenible: "eco sustainable",
  private: "private island privacy", privada: "private island privacy",
};

const MONTHS = { january: 0, jan: 0, enero: 0, januar: 0, gennaio: 0, february: 1, feb: 1, febrero: 1, februar: 1, march: 2, mar: 2, marzo: 2, marz: 2, april: 3, apr: 3, abril: 3, may: 4, mayo: 4, mai: 4, maggio: 4, june: 5, jun: 5, junio: 5, juni: 5, july: 6, jul: 6, julio: 6, juli: 6, august: 7, aug: 7, agosto: 7, september: 8, sep: 8, sept: 8, septiembre: 8, october: 9, oct: 9, octubre: 9, oktober: 9, november: 10, nov: 10, noviembre: 10, december: 11, dec: 11, diciembre: 11, dezember: 11 };

function terms(q) {
  const nq = norm(q);
  const out = [];
  for (const w of nq.split(" ")) {
    if (!w || STOP.has(w) || w.length < 2) continue;
    out.push(w);
    if (SYN[w]) out.push(...SYN[w].split(" "));
  }
  if (/luna de miel/.test(nq)) out.push("honeymoon", "romance");
  if (/todo incluido|all inclusive/.test(nq)) out.push("all-inclusive", "allinclusive", "inclusive");
  if (/adults? only|solo adultos/.test(nq)) out.push("adults-only");
  return [...new Set(out)];
}

function blob(r) {
  return norm([r.n, r.at, r.tags.join(" "), r.why, r.best, r.hl, r.gym, r.din, r.vil.join(" "), r.rest.join(" "), r.kc, r.reef, r.spa, r.pros.join(" "), r.tr, r.ai, r.of || "", r.px || "", r.ad ? "adults-only adults only" : "kids family", r.tier].join(" "));
}

export function retrieve(kb, ctxQ, q) {
  const t = terms(ctxQ), tq = terms(q || ctxQ);
  const nq = norm(ctxQ);
  const wantShort = /short|speedboat|no seaplane|sin hidroavion|cerca|rapido|close|quick|lancha|1 hour|one hour|una hora/.test(nq);
  const wantCheap = /cheap|budget|barato|econom|value|afford|gunstig/.test(nq);
  const wantAdults = /adults? only|solo adultos|adults-only/.test(nq);
  const wantKids = /kid|child|famil|nino|hijo|bebe|baby|kinder|bambin/.test(nq);
  const scored = kb.resorts.map(r => {
    const b = blob(r), nn = norm(r.n);
    let s = 0;
    for (const w of t) {
      if (nn.includes(w) && w.length > 3) s += 6;
      if (norm(r.at).includes(w)) s += 3;
      if (r.tags.some(x => norm(x).includes(w))) s += 3;
      const c = b.split(w).length - 1; s += Math.min(c, 3);
    }
    if (nq.includes(nn)) s += 40;
    if (wantShort) s += r.m <= 60 && !/seaplane|flight/i.test(r.tr) ? 8 : -4;
    if (wantCheap) s += r.s.value * 1.2;
    if (wantAdults) s += r.ad ? 10 : -6;
    if (wantKids) s += r.ad ? -12 : r.s.family;
    s += r.sc / 25;
    return [s, r];
  }).sort((a, b) => b[0] - a[0]);
  const docs = kb.guides.map(g => {
    const b = norm(g.n + " " + g.d + " " + (g.t || []).join(" "));
    let s = 0; for (const w of tq) s += Math.min(b.split(w).length - 1, 3);
    return [s, g];
  }).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]);
  const months = [...new Set(nq.split(" ").filter(w => w in MONTHS).map(w => MONTHS[w]))];
  return { resorts: scored.map(x => x[1]), guides: docs.map(x => x[1]), months, strong: scored[0] && scored[0][0] > 12 };
}
