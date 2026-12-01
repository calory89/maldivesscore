# Batch 31: German language pack for lang.py (ROADMAP 92). Same facts and sources as the Spanish/English guides.
CODE = "de"; LOCALE = "de_DE"; FLAG = "🇩🇪"; GDIR = "ratgeber"
G = {"visa": ("malediven-visum-einreise", "maldives-visa-entry-requirements"),
     "tax": ("malediven-steuern-gebuehren", "maldives-taxes-and-fees-explained"),
     "time": ("beste-reisezeit-malediven", "best-time-to-visit-maldives")}
MES = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
LAB = {"villas": "Villen", "reef": "Riff & Schnorcheln", "dining": "Kulinarik", "fitness": "Fitness & Wellness", "service": "Service", "value": "Preis-Leistung", "family": "Familien"}
TRF = {"Seaplane": "Wasserflugzeug", "Speedboat": "Schnellboot", "Yacht": "Yacht", "Domestic flight + boat": "Inlandsflug + Boot"}
TIER = {3: "Mittelklasse", 4: "Luxus", 5: "Ultra-Luxus"}
SEASON = {"Dry": "Trocken", "Wet": "Feucht", "Dry → transition": "Trocken → Übergang", "Wet season begins": "Regenzeit beginnt", "Wet → transition": "Feucht → Übergang", "Transition": "Übergang"}
DEMAND = {"Peak": "Höchste", "High": "Hoch", "Shoulder": "Mittel", "Low": "Niedrig", "Low–shoulder": "Niedrig–mittel"}
MNOTE = ["Ruhige See und hervorragende Sicht; einer der verlässlichsten Monate.",
         "Meist der trockenste Monat: ideal für Flitterwochen und Schnorcheln.",
         "Heiß, sonnig und ruhig; im Süden nimmt die Surfsaison Fahrt auf.",
         "Das wärmste Wasser; Ostern treibt die Preise. Ende April ist ein guter Mittelweg.",
         "Monsunwechsel: mehr Schauer und Wind, sinkende Preise.",
         "Schauer und windigere Tage, aber preislich einer der besten Monate; im Baa-Atoll beginnt die Mantasaison.",
         "Sommerferien erhöhen die Nachfrage; die Manta-Aktivität im Baa-Atoll ist meist stark.",
         "Wechselhaft mit sonnigen Phasen; gute Wellen und Mantas.",
         "Oft der ruhigste Monat: große Ersparnis, wenn Sie flexibel sind.",
         "Das Wetter beruhigt sich; gute Preise vor der Hochsaison.",
         "Unser Preistipp: Das Wetter wird besser, bevor die Dezemberpreise kommen.",
         "Die Trockenzeit kehrt zurück; Weihnachten und Silvester sind die teuersten Wochen."]
BESTM = {"Baa": "Dezember bis April für das trockenste Wetter; etwa Juni bis November für die Mantasaison in der Hanifaru Bay",
         "South Ari": "Dezember bis April für ruhige See; Walhaie können das ganze Jahr über auftauchen",
         "Laamu": "Dezember bis April für trockenes Wetter; Surfsaison etwa März bis Oktober",
         "Thaa": "Dezember bis April für trockenes Wetter; Surfsaison etwa März bis Oktober",
         "North Malé": "Dezember bis April, Trockenzeit; die Wellen laufen am besten etwa von März bis Oktober"}
BESTM_DEF = "Dezember bis April, Trockenzeit; Ende April und November für den Preis"
ATOLL = {"North Malé": "Nord-Malé", "South Malé": "Süd-Malé", "North Ari": "Nord-Ari", "South Ari": "Süd-Ari"}


def at(a): return ATOLL.get(a, a) + "-Atoll"
def int_(n): return f"{n:,}".replace(",", ".")
def usd(n): return f"{n:,.0f} US$".replace(",", ".")
def num(x): return f"{x:.1f}".replace(".", ",")
def fdate(d, m, y, short=False): return f"{d}. {MES[m][:3] + '.' if short and len(MES[m]) > 4 else MES[m]} {y}"


U = dict(
    skip="Zum Inhalt springen", menu_main="Hauptmenü", nav_rank="Ranking", nav_time="Beste Reisezeit", nav_tax="Preise & Steuern", nav_guides="Ratgeber",
    see_rank="Zum Ranking", search_label="MaldivesScore durchsuchen", search_title="Suche (auf Englisch)", search="Suche", shortlist="Ihre Merkliste", menu="Menü",
    quick="Schnellzugriff", fav="Merkliste", prices="Preise",
    about="Das unabhängige, datenbasierte Ranking der Resorts auf den Malediven. Eine Punktzahl, dieselbe Methode für alle und Fakten mit offizieller Quelle.",
    f_here="Auf Deutsch", home="Startseite", rank_all="Resort-Ranking", all_guides="Alle Ratgeber", g_time="Beste Reisezeit", g_visa="Visum & Einreise", g_tax="Steuern & Gebühren",
    f_en="Auf Englisch (mehr Details)", f_method="So bewerten wir (EN)", f_std="Redaktionelle Standards (EN)", f_corr="Korrekturen (EN)", f_money="So verdienen wir Geld (EN)",
    promises_l="Unsere Versprechen", promises=["Dieselbe Methode für jedes Resort", "Keine bezahlten Platzierungen", "Fakten mit offizieller Quelle", "Öffentliche Korrekturen"],
    legal="Die Punktzahlen sind unabhängige redaktionelle Bewertungen. Wenn Sie über unsere Links buchen, erhalten wir möglicherweise eine Provision; an einer Punktzahl ändert das nie etwas.",
    dark="Dunkelmodus einschalten", faq="Häufige Fragen", of="von",
    price_h="Preis-Momentaufnahme", season="Saison", dates="Daten", from_n="Ab / Nacht", no_avail="Nicht verfügbar", peak="Hochsaison (Februar)", shoulder="Zwischensaison (Mai)", low="Nebensaison (August)",
    price_note='Günstigstes Zimmer, das Booking.com für 2 Erwachsene und 3 Nächte in US-Dollar lieferte, abgefragt am {date}. Eine Momentaufnahme, kein Angebot: Preise ändern sich täglich. Steuern und Gebühren: <a href="{tax}">Ratgeber zu Steuern auf den Malediven</a>.',
    price_btn="Preise für Ihre Daten ansehen", photos="Fotos", maldives="Malediven", photo_n="Foto {i} von Booking.com", photo_cr="Fotos: Booking.com.",
    late_sea="Wasserflugzeuge fliegen nur bei Tageslicht: Wer am späten Nachmittag oder abends landet, übernachtet in der Regel zuerst in Malé oder Hulhumalé. Trans Maldivian Airways empfiehlt eine Landung vor 15:30 Uhr für den Anschluss am selben Tag und erlaubt 20 kg Aufgabegepäck plus 5 kg Handgepäck pro Person.",
    late_boat="Der Transfer hängt nicht vom Tageslicht ab und funktioniert daher auch bei späten Ankünften.",
    late_flight="Inlandsflug und Boot fahren nach festem Plan; fragen Sie beim Resort nach, bis wann Ihr internationaler Flug landen muss.",
    q_worth="Lohnt sich {n}?", a_worth="{n} erreicht bei MaldivesScore {sc}/100 und liegt auf Platz {rk} von {tot} Resorts. Stark bei: {strong}. {why}",
    q_get="Wie kommt man nach {n}?", a_get="Vom internationalen Flughafen Velana (Malé) geht es per {trf} in etwa {m} Minuten zum Resort. {late}",
    q_when="Wann ist die beste Reisezeit für {n}?", a_when="Das Resort liegt im {at}: {bm}. In unserem Monatsranking schneidet es am besten ab im {mo}.",
    q_kids="Hat {n} einen Kinderclub?", q_reef="Kann man in {n} schnorcheln?", reef_note="Unsere Riff-Note: {v}/10.",
    q_rest="Wie viele Restaurants hat {n}?", a_rest="Wir zählen {k} Restaurants und Bars: {names}.",
    q_manta="Sieht man von {n} aus Mantas?", a_manta="Das Resort liegt im Baa-Atoll mit der Hanifaru Bay: einem Meeresschutzgebiet nur für Schnorchler, berühmt für die Ansammlungen fressender Mantas, etwa von Mai bis November. Die Ausflüge sind geführt und kontingentiert; lassen Sie sie vom Resort reservieren.",
    q_tax="Welche Steuern kommen zum Preis hinzu?", a_tax='Die meisten Resorts berechnen 10 % Servicegebühr, 17 % T-GST (seit 1. Juli 2025) auf Preis plus Service und eine Green Tax von 12 US$ pro Gast und Nacht (seit 1. Januar 2025; Kinder unter zwei Jahren sind befreit). Alles erklärt in unserem <a href="{tax}">Steuer-Ratgeber</a>.',
    q_alt="Welche Alternative gibt es zu {n}?", a_alt='Vom Profil her am ähnlichsten ist <a href="{u}">{n}</a> ({sc}/100, {at}).',
    r_title="{n}: Test & Bewertung {y} ({sc}/100)", r_desc="{n} ({at}) erreicht {sc}/100: Villen, Riff, Restaurants, Transfer per {trf}, Kinderclub und beste Reisezeit, mit offiziellen Quellen.",
    villas_n="{n} hat {k} Villen.", villas_cat="Die wichtigsten Kategorien (mit offiziellem Namen):",
    rank_pill="Platz {rk} von {tot}", r_h1="Test & Bewertung", hero_btn="Preise bei Booking.com ansehen", summary="Auf einen Blick", score="Punktzahl", rank_of="Platz {rk} von {tot}",
    location="Lage", transfer="Transfer", trf_line="{trf}, etwa {m} Min. ab Malé", bk_score="Booking.com-Bewertung", reviews="{k} Bewertungen", highlight="Highlight", best_m="Beste Monate",
    why_h="Warum {sc} Punkte", shines="Hier glänzt es:", weakest="Schwächster Punkt:", ideal="Ideal für:", skip_if="Nichts für Sie, wenn Sie suchen:", by_cat="Bewertung nach Kategorie",
    bars_note='Redaktionelle Noten von 0 bis 10 nach derselben Methode für alle {tot} Resorts (<a href="/methodology/" hreflang="en">Methodik, auf Englisch</a>).',
    rest_h="Restaurants & Bars", name="Name", style="Stil", spa_h="Spa & Fitness", fit_note="Unsere Note für Fitness & Wellness: <b>{v}/10</b>.",
    kids_h="Kinder & Familien", no_kids="Das Resort veröffentlicht keinen festen Kinderclub.", fam_note="Familien-Note: <b>{v}/10</b>.",
    reef_h="Riff & Schnorcheln", no_reef="Das Resort veröffentlicht keine konkreten Angaben zu seinem Riff; unsere Note stützt sich auf das Atoll und verifizierte Bewertungen.", reef_note2="Riff-Note: <b>{v}/10</b>.",
    get_h="Anreise", get_p="Vom internationalen Flughafen Velana (Malé): <b>{trf}</b>, etwa <b>{m} Minuten</b>.",
    when_h="Beste Reisezeit", when_p='{at}: {bm}. In unserem Monatsranking schneidet {n} am besten ab im <b>{mo}</b>. Monat für Monat: <a href="{u}">beste Reisezeit für die Malediven</a>.',
    pc_h="Vor- und Nachteile", pros="Pro", cons="Contra", alt_h="Ähnliche Alternativen", more_h="Mehr Details (auf Englisch)",
    more_p='Die englische Version hat 13 Seiten pro Resort: <a href="/resorts/{s}/villas/" hreflang="en">Villen</a>, <a href="/resorts/{s}/restaurants/" hreflang="en">Restaurants</a>, <a href="/resorts/{s}/getting-there/" hreflang="en">Transfer</a>, <a href="/resorts/{s}/best-time/" hreflang="en">Monat für Monat</a>, <a href="/resorts/{s}/reviews/" hreflang="en">Bewertungen</a> und mehr.',
    sources="Offizielle Quellen:", updated="Aktualisiert: Dezember {y}",
    l_honey="💑 Flitterwochen", l_fam="👨‍👩‍👧 Familien", l_reef="🐠 Schnorcheln & Riff", l_nosea="🚤 Ohne Wasserflugzeug", l_fit="🏋️ Wellness & Fitness", l_val="💸 Bestes Preis-Leistungs-Verhältnis",
    full_rank_en="Komplettes Ranking (EN) →", list_name="Ranking der Malediven-Resorts", h_pill="Deutsche Ausgabe · {n} Resorts bewertet",
    h_h1="Die besten Resorts der Malediven, mit Daten bewertet",
    h_lead="Ein unabhängiges Ranking von {n} Resorts mit derselben Methode für alle: Villen, Riff, Kulinarik, Fitness, Service, Preis und Familien. Keine bezahlten Platzierungen, jede Angabe mit offizieller Quelle verlinkt.",
    h_guides_btn="Praktische Ratgeber", h_top3="Die ersten drei", h_bytrip="Nach Reiseart", h_full="Komplettes Ranking: {n} Resorts",
    h_full_sub="Resorts ohne das Kürzel „EN“ haben eine deutsche Seite; die übrigen verlinken vorerst auf die englische Seite – wir übersetzen nach und nach alle.",
    col_n="Nr.", col_sc="Note", h_plan="Ratgeber für Ihre Planung", h_how="So arbeiten wir",
    h_how_p="Wir bewerten jedes Resort von 0 bis 10 in sieben Kriterien mit festen Gewichten und rechnen das in eine Punktzahl von 100 um. Die Daten (Villen, Restaurants, Kinderclubs, Transfers, Riff) stammen von den offiziellen Websites und Factsheets der Resorts, und wir verlinken sie. Preise sind datierte Momentaufnahmen von Booking.com, nie erfunden. Wenn Sie über unsere Buttons buchen, erhalten wir möglicherweise eine Provision – an keiner Note ändert das etwas.",
    h_title="Die besten Malediven-Resorts {y}: Ranking mit Daten | MaldivesScore", h_desc="Unabhängiges Ranking von {n} Malediven-Resorts nach derselben Methode: Villen, Riff, Restaurants, Transfer, Preise und beste Reisezeit. Keine bezahlten Platzierungen.",
    g_src="Quellen (abgerufen am 30. November 2026):", g_src_tail="Regeln ändern sich: Prüfen Sie sie vor dem Abflug.", keep="Weiterlesen", about_min="etwa {m} Min.",
    hub_h1="Malediven-Ratgeber auf Deutsch", hub_lead="Das Praktische vor der Buchung: wann reisen, welche Dokumente Sie brauchen und was zum Preis hinzukommt. Mit offiziellen Quellen.",
    hub_more_h="Mehr Ratgeber auf Englisch",
    hub_more_p='Wir haben über 45 Ratgeber auf Englisch: <a href="/blog/maldives-trip-cost/" hreflang="en">was die Reise kostet</a>, <a href="/blog/maldives-seaplane-guide/" hreflang="en">Wasserflugzeuge</a>, <a href="/blog/maldives-with-kids/" hreflang="en">mit Kindern</a>, <a href="/blog/maldives-honeymoon-guide/" hreflang="en">Flitterwochen</a>, <a href="/blog/maldives-local-islands-guesthouses/" hreflang="en">Einheimischeninseln</a> und <a href="/blog/" hreflang="en">alle weiteren</a>.',
    hub_title="Malediven-Ratgeber auf Deutsch | MaldivesScore", hub_desc="Praktische Malediven-Ratgeber auf Deutsch: beste Reisezeit Monat für Monat, Visum und IMUGA-Erklärung, Steuern und Gebühren der Resorts, mit offiziellen Quellen.",
)


def home_faqs(ed, B, rs):
    n = len(rs); E = __import__("html").escape
    return [("Welches ist das beste Resort der Malediven?", f'In unserem Ranking von {n} Resorts liegt <a href="{ed.rurl(rs[0])}">{E(rs[0]["name"])}</a> ({rs[0]["score"]}/100) auf Platz 1, gefolgt von {E(rs[1]["name"])} und {E(rs[2]["name"])}. Welches für Sie das beste ist, hängt von der Reise ab: Familie, Flitterwochen, Schnorcheln oder Budget.'),
            ("Wann ist die beste Reisezeit für die Malediven?", f'Dezember bis April ist Trockenzeit, mit der ruhigsten See und den höchsten Preisen. Ende April und November bieten oft das beste Verhältnis von Wetter und Preis. Monat für Monat in unserem <a href="{ed.gurl("time")}">Ratgeber zur besten Reisezeit</a>.'),
            ("Braucht man ein Visum für die Malediven?", f'Nicht im Voraus: Das Touristenvisum wird bei der Ankunft erteilt. Die IMUGA-Erklärung muss jedoch in den 96 Stunden vor dem Flug ausgefüllt werden, und der Reisepass muss noch mindestens einen Monat gültig sein. Details im <a href="{ed.gurl("visa")}">Ratgeber zu Visum und Einreise</a>.'),
            ("Welche Steuern fallen in einem Malediven-Resort an?", f'Meist 10 % Service, 17 % T-GST und 12 US$ Green Tax pro Gast und Nacht: zusammen rund ein Drittel auf den Nettopreis. Ein vollständiges Beispiel im <a href="{ed.gurl("tax")}">Steuer-Ratgeber</a>.'),
            ("Wie bewertet MaldivesScore?", "Jedes Resort erhält eine Note von 0 bis 10 in sieben Kriterien – Villen, Riff, Kulinarik, Fitness & Wellness, Service, Preis-Leistung und Familien – nach derselben Methode für alle, und daraus eine Gesamtpunktzahl von 100. Bezahlte Platzierungen akzeptieren wir nicht.")]


def g_visa(ed, B):
    body = f'''<div class="tldr"><h2>Das Wichtigste</h2><ul class="ticks"><li><b>Kein Visum vorab:</b> Das Touristenvisum wird allen Nationalitäten bei der Ankunft erteilt; das britische Außenministerium spricht von 30 Tagen.</li><li><b>IMUGA-Erklärung:</b> Pflicht für alle Reisenden bei Ein- und Ausreise; der Flughafen verlangt sie in den 96 Stunden vor dem Flug.</li><li><b>Reisepass:</b> mindestens einen Monat über die Ankunft hinaus gültig (Ihre Airline kann mehr verlangen).</li><li><b>Alkohol:</b> darf nicht eingeführt werden; Duty-free-Alkohol wird beschlagnahmt. Resorts schenken ihn aber aus.</li></ul></div>
<h2>Touristenvisum: wird bei der Ankunft erteilt</h2><p>Der Betreiber des internationalen Flughafens Velana gibt an, dass das Touristenvisum allen Nationalitäten bei der Ankunft erteilt wird, ohne vorherige Genehmigung. Das britische Außenministerium präzisiert, dass es sich um ein 30-Tage-Visum handelt. Ein Arbeitsvisum muss dagegen vor der Reise beantragt werden.</p><p>Über die Einreise entscheidet der Grenzbeamte am Flughafen. Halten Sie das bestätigte Rück- oder Weiterflugticket bereit, eine bestätigte und bezahlte Buchung in einem registrierten Hotel oder Resort oder einen Nachweis ausreichender Mittel für den Aufenthalt. Kinder brauchen einen eigenen Reisepass.</p>
<h2>Die IMUGA-Erklärung (vor dem Abflug)</h2><p>Alle Reisenden, die auf die Malediven ein- oder ausreisen, müssen die Traveller Declaration im offiziellen IMUGA-Portal der Regierung abgeben. Der Flughafen verlangt sie in den <b>96 Stunden vor dem Flug</b>. Das dauert pro Person ein paar Minuten: abgefragt werden Flug, Passdaten und Unterkunft, halten Sie also die Resortbuchung bereit. Für den Rückflug muss sie erneut ausgefüllt werden.</p>
<h2>Gültigkeit des Reisepasses</h2><p>Der Reisepass muss laut britischem Außenministerium mindestens einen Monat über den Ankunftstag hinaus gültig sein; der Flughafen verlangt außerdem einen maschinenlesbaren Pass und akzeptiert keine Pässe mit verlängerter Gültigkeit. Viele Airlines haben strengere eigene Regeln: Fragen Sie auch bei Ihrer nach.</p>
<h2>Gesundheit: Gelbfieber nur bei Einreise aus einem Risikoland</h2><p>Eine Gelbfieberimpfung muss nur nachweisen, wer aus einem Land mit Übertragungsrisiko einreist; Kinder unter einem Jahr sind befreit. Andere Impfnachweise werden auf den offiziellen Seiten nicht erwähnt.</p>
<h2>Was Sie nicht mitnehmen dürfen</h2><p>Die Malediven sind ein muslimisches Land, und die Zollregeln spiegeln das wider. Als <b>verboten</b> nennt der Flughafen: Betäubungsmittel und psychotrope Substanzen, pornografisches Material, für den Islam anstößiges religiöses Material, Götzenbilder zur Anbetung und lebende Schweine. <b>Eingeschränkt</b> (mit Genehmigung): Alkohol und Spirituosen, Schweinefleisch und Produkte daraus, Chemikalien, Haustiere, Schusswaffen, lebende Pflanzen und Tiere sowie Medikamente (Rezept mitführen). Die Tabak-Freimenge liegt bei 200 Zigaretten, 25 Zigarren und 250 g Tabak.</p>
<h2>Alkohol: im Resort ja, im Koffer nein</h2><p>Bringen Sie keinen Alkohol mit: Die Einfuhr ohne Genehmigung ist verboten, und im Duty-free gekaufter Alkohol wird bei der Ankunft beschlagnahmt. Resorts und touristische Hotels schenken ihn mit einer Sonderlizenz aus. Auf bewohnten Inseln (denen mit Gästehäusern) wird kein Alkohol verkauft; Resorts und Touristenboote sind die Ausnahme.</p>
<h2>Späte Landung? Wählen Sie ein erreichbares Resort</h2><p>Nach dem Flug kommen Einreisekontrolle und Transferschalter, und Wasserflugzeuge fliegen nur bei Tageslicht. Wenn Ihr Flug am späten Nachmittag oder Abend landet, haben diese Resorts aus unserem Ranking die kürzesten Bootstransfers ab Velana:</p>{ed.late_list(B)}
<h2>Checkliste</h2><ul class="ticks"><li>Reisepass mindestens einen Monat über die Ankunft hinaus gültig (oder länger, wenn Ihre Airline es verlangt).</li><li>IMUGA-Erklärung in den 96 Stunden vorher abgegeben, für jeden Reisenden.</li><li>Rückflugticket und Resortbestätigung, ausgedruckt oder auf dem Handy.</li><li>Gelbfieber-Nachweis, wenn Sie aus einem Risikoland kommen.</li><li>Kein Alkohol, kein Schweinefleisch, keine religiösen Götzenbilder im Koffer; Rezepte für Ihre Medikamente.</li></ul>'''
    faqs = [("Brauche ich ein Visum für die Malediven?", "Nicht im Voraus. Das Touristenvisum wird allen Nationalitäten bei der Ankunft erteilt; das britische Außenministerium nennt 30 Tage."),
            ("Was ist die IMUGA-Erklärung?", "Die Online-Reiseerklärung der maledivischen Regierung. Alle Reisenden bei Ein- und Ausreise müssen sie abgeben; der Flughafen verlangt sie in den 96 Stunden vor dem Flug."),
            ("Wie lange muss der Reisepass gültig sein?", "Mindestens einen Monat über das Ankunftsdatum hinaus, laut britischem Außenministerium und Flughafen; Ihre Airline kann mehr verlangen."),
            ("Darf ich Alkohol auf die Malediven mitnehmen?", "Nein. Die Einfuhr ohne Genehmigung ist verboten, und Duty-free-Alkohol wird am Flughafen beschlagnahmt. Resorts und Hotels verkaufen ihn mit Sonderlizenz.")]
    srcs = [("Internationaler Flughafen Velana — Ankunftsinformationen", "https://velana.macl.aero/guide/arrival"), ("UK Foreign Office — Einreisebestimmungen Malediven", "https://www.gov.uk/foreign-travel-advice/maldives/entry-requirements")]
    return body, faqs, srcs


def g_tax(ed, B):
    rows, cap = ed.cheap_rows(B)
    body = f'''<div class="tldr"><h2>Das Wichtigste</h2><ul class="ticks"><li>Die meisten Resorts berechnen <b>10 % Servicegebühr</b>.</li><li>Dazu <b>17 % T-GST</b> (Tourismussteuer, seit 1. Juli 2025) auf Preis plus Service.</li><li>Und eine <b>Green Tax von 12 US$ pro Gast und Nacht</b> (seit 1. Januar 2025; Kinder unter zwei Jahren befreit).</li><li>Auf einen Nettopreis kommt so insgesamt <b>rund ein Drittel</b> hinzu.</li></ul></div>
<p>Der Preis eines Malediven-Resorts, den Sie online sehen, ist oft nicht der, den Sie bezahlen. Auf den Zimmerpreis kommen drei Posten: Service, T-GST und Green Tax. Hier erklären wir, was jeder davon ist, wie sie sich addieren und woran Sie erkennen, ob ein Preis sie schon enthält.</p>
<h2>Die drei Posten auf der Rechnung</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Posten</th><th scope="col">Höhe</th><th scope="col">Worauf</th><th scope="col">Seit</th></tr></thead><tbody><tr><th scope="row">Servicegebühr</th><td>10 %</td><td>Zimmer, Essen, Getränke und fast alle Leistungen (erheben die meisten Resorts)</td><td>Seit Jahren</td></tr><tr><th scope="row">T-GST (Tourismussteuer)</th><td>17 %</td><td>Touristische Waren und Dienstleistungen, meist auf Preis plus Service</td><td>1. Juli 2025 (vorher 16 %)</td></tr><tr><th scope="row">Green Tax</th><td>12 US$ pro Gast und Nacht</td><td>Jeder Gast in Resorts; Kinder unter zwei Jahren befreit</td><td>1. Januar 2025 (vorher 6 US$)</td></tr></tbody></table></div>
<h2>Beispiel: eine Villa für 1.000 US$ pro Nacht, eine Woche lang</h2><p>Zwei Erwachsene, sieben Nächte, Nettopreis 1.000 US$ pro Nacht:</p><ul><li>Zimmer: 7 × 1.000 = 7.000 US$</li><li>Service 10 %: 700 US$</li><li>T-GST 17 % auf Zimmer + Service: 1.309 US$</li><li>Green Tax: 12 × 2 Gäste × 7 Nächte = 168 US$</li><li><b>Gesamt: 9.177 US$</b>, etwa 1.311 US$ pro Nacht: 31 % mehr als der Nettopreis.</li></ul><p>Dieselbe Rechnung gilt für alles, was Sie auf der Insel unterschreiben: Ein Abendessen für 100 US$ wird mit Service und T-GST zu rund 129 US$. Transfers (Wasserflugzeug oder Schnellboot) kommen meist extra hinzu und werden ebenfalls besteuert.</p>
<h2>Woran Sie erkennen, ob ein Preis die Steuern enthält</h2><ul class="ticks"><li><b>Lesen Sie den letzten Buchungsschritt.</b> „Inklusive Steuern und Gebühren“ heißt, alle drei sind im Gesamtpreis; „+ Steuern und Gebühren“ heißt, sie kommen hinzu.</li><li><b>Suchen Sie die Zeile der Green Tax.</b> Sie gilt pro Gast und Nacht und steht deshalb oft separat, selbst wenn der Rest enthalten ist; manche Resorts kassieren sie bei der Ankunft.</li><li><b>Vergleichen Sie den Gesamtpreis pro Nacht mit dem beworbenen Preis.</b> Liegt er rund ein Drittel höher, war die Anzeige netto.</li><li><b>Achten Sie auf die Verpflegung.</b> Halbpension, Vollpension oder All-inclusive ändern, was Sie später unterschreiben.</li></ul>
<h2>Was es wirklich kostet: datierte Momentaufnahme</h2><p>Am {fdate(int(cap[8:]), int(cap[5:7]) - 1, cap[:4])} haben wir bei Booking.com denselben Aufenthalt (2 Erwachsene, 3 Nächte) in allen bewerteten Resorts abgefragt. Die acht niedrigsten Ab-Preise pro Nacht:</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Atoll</th><th scope="col">Ab / Nacht</th><th scope="col">Note</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted fsrc">Günstigstes Zimmer, das Booking.com für 2 Erwachsene und 3 Nächte lieferte, in US-Dollar. Eine Momentaufnahme, kein Angebot. Vollständige Tabelle (auf Englisch): <a href="/data/price-seasonality/" hreflang="en">Preise nach Saison</a>.</p>
<h2>Fünf Wege, weniger zu zahlen</h2><ol><li><b>Reisen Sie in der Nebensaison.</b> Die Steuern sind Prozentsätze: Sinkt der Preis, sinken sie mit.</li><li><b>Wählen Sie die Verpflegung danach, wie Sie essen.</b> Jedes À-la-carte-Essen bringt Service und T-GST mit sich; Vollpension oder All-inclusive bündeln sie in einem Preis.</li><li><b>Wählen Sie ein Resort nahe am Flughafen.</b> Das Schnellboot ist meist günstiger als das Wasserflugzeug und wird ebenfalls besteuert.</li><li><b>Geben Sie Babys korrekt an.</b> Kinder unter zwei Jahren zahlen keine Green Tax: Prüfen Sie, dass die Buchung ihr Alter enthält.</li><li><b>Denken Sie daran: Die Green Tax gilt pro Person.</b> Sie ist gleich, egal welche Villa Sie wählen.</li></ol>'''
    faqs = [("Wie viel Steuern kommen auf den Preis eines Malediven-Resorts?", "Die meisten berechnen 10 % Service, 17 % T-GST auf Preis plus Service und eine Green Tax von 12 US$ pro Gast und Nacht. Auf einen Nettopreis rund ein Drittel mehr."),
            ("Was ist die Green Tax der Malediven?", "Eine Abgabe von 12 US$ pro Gast und Nacht in Resorts seit dem 1. Januar 2025 (vorher 6 US$). Kinder unter zwei Jahren sind befreit."),
            ("Wird die T-GST auch auf die Servicegebühr erhoben?", "In der Regel ja: Die T-GST wird auf den Preis plus 10 % Service berechnet."),
            ("Enthalten die Preise bei Booking.com die Steuern der Malediven?", "Achten Sie auf den letzten Schritt: „inklusive Steuern und Gebühren“ heißt, sie sind im Gesamtpreis; „+ Steuern und Gebühren“ heißt, sie kommen hinzu. Die Green Tax steht manchmal separat oder wird im Resort kassiert.")]
    srcs = [("KPMG — Reformen von GST, Tourismusgesetz und Flughafengebühren", "https://kpmg.com/us/en/taxnewsflash/news/2024/11/tnf-maldives-amendments-gst-tourism-act-airport-fees-ratified.html"), ("Preis-Momentaufnahme über den Booking.com-Connector", "https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-source&url=https%3A%2F%2Fwww.booking.com%2F")]
    return body, faqs, srcs


def g_time(ed, B):
    atl = "".join(f'<li><b>{at(a)}:</b> {v}.</li>' for a, v in BESTM.items())
    body = f'''<div class="tldr"><h2>Das Wichtigste</h2><ul class="ticks"><li><b>Dezember bis April</b> ist Trockenzeit: ruhige See, gute Sicht und die höchsten Preise.</li><li><b>Mai bis Oktober</b> kommt der feuchte Monsun: mehr Schauer und Wind, aber deutlich niedrigere Preise und Mantasaison im Baa-Atoll.</li><li><b>Ende April und November</b> bieten oft das beste Verhältnis von Wetter und Preis.</li><li>Weihnachten, Silvester und Ostern sind die teuersten Wochen.</li></ul></div>
<p>Die Malediven haben das ganze Jahr über tropisches Klima, eine schlechte Zeit zum Baden gibt es also nicht: Was sich ändert, sind die Wahrscheinlichkeit von Regen und Wind, der Zustand des Meeres und vor allem der Preis. Diese Tabelle fasst jeden Monat zusammen, mit unserer Einschätzung der Saison und den drei Resorts, die in diesem Monat in unserem Monatsranking am besten abschneiden (es gewichtet Riff, Meeresleben des Atolls und Preis).</p>
<h2>Die Malediven Monat für Monat</h2><div class="tblwrap"><table class="tbl stack"><thead><tr><th scope="col">Monat</th><th scope="col">Saison</th><th scope="col">Nachfrage & Preis</th><th scope="col">Was Sie erwartet</th><th scope="col">Beste Resorts in diesem Monat</th></tr></thead><tbody>{ed.month_rows(B)}</tbody></table></div><p class="muted fsrc">Die Monate verlinken auf unsere englischen Monatsseiten mit offiziellen Klimadaten und Preisen.</p>
<h2>Je nach Atoll</h2><p>Das Atoll ist so wichtig wie der Monat. Die wichtigsten Unterschiede:</p><ul>{atl}<li><b>Übrige Atolle:</b> {BESTM_DEF}.</li></ul>
<h2>Mantas und Walhaie</h2><p>Die Hanifaru Bay im Baa-Atoll ist ein Meeresschutzgebiet nur für Schnorchler, in dem sich Mantas zum Fressen sammeln, etwa von Mai bis November; die Ausflüge sind geführt und kontingentiert. Im Süd-Ari-Atoll ist das Außenriff für Begegnungen mit Walhaien das ganze Jahr über bekannt, garantiert sind sie aber nie.</p>
<h2>Surfen</h2><p>Die Wellensaison reicht etwa von März bis Oktober. Die bekanntesten Breaks liegen im Nord-Malé-, Laamu- und Thaa-Atoll.</p>
<h2>Wann sparen?</h2><p>Die Steuern sind Prozentsätze, ein niedrigerer Preis senkt also auch die Endrechnung. In unserer Booking.com-Momentaufnahme war derselbe Aufenthalt im August in vielen Resorts deutlich günstiger als im Februar. Mit Beispiel erklärt im <a href="{ed.gurl("tax")}">Ratgeber zu Steuern und Gebühren</a>.</p>'''
    faqs = [("Welcher ist der beste Monat für die Malediven?", "Der Februar ist meist der trockenste Monat, der Januar einer der verlässlichsten. Für das beste Verhältnis von Wetter und Preis: Ende April und November."),
            ("Wann ist Regenzeit auf den Malediven?", "Der feuchte Monsun dauert etwa von Mai bis Oktober, mit mehr Schauern und Wind; meist regnet es phasenweise, nicht den ganzen Tag, und die Preise sinken."),
            ("Wann sieht man Mantas auf den Malediven?", "In der Hanifaru Bay (Baa-Atoll) etwa von Mai bis November, bei geführten, kontingentierten Schnorchelausflügen."),
            ("Wann ist es am günstigsten, auf die Malediven zu reisen?", "Von Juni bis September sind die Preise meist am niedrigsten; der September ist oft der ruhigste Monat.")]
    srcs = [("Monatsranking von MaldivesScore (EN)", f"{B.SITE}/when-to-go/"), ("Wetter nach Monaten, offizielle Daten (EN)", f"{B.SITE}/blog/maldives-weather-by-month/")]
    return body, faqs, srcs


GSPEC = [("time", "Beste Reisezeit Malediven: Monat für Monat", "Beste Reisezeit für die Malediven (Monat für Monat)", "Trocken- und Regenzeit, Preise, Mantas, Surfen und die besten Resorts für jeden Monat des Jahres, mit unserem Monatsranking.", g_time),
         ("visa", "Visum Malediven 2026: IMUGA, Reisepass und Zoll", "Visum und Einreisebestimmungen der Malediven", "Visum bei Ankunft, IMUGA-Erklärung in den 96 Stunden vorher, Passgültigkeit, was Sie nicht mitnehmen dürfen und Alkohol, mit offiziellen Quellen.", g_visa),
         ("tax", "Steuern auf den Malediven: T-GST, Green Tax und Service", "Steuern und Gebühren auf den Malediven: was zum Preis hinzukommt", "10 % Servicegebühr, 17 % T-GST und 12 US$ Green Tax pro Person und Nacht: wie sie sich addieren, ein echtes Beispiel und wie Sie weniger zahlen.", g_tax)]
