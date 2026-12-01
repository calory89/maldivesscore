# Batch 31: Italian language pack for lang.py (ROADMAP 93). Same facts and sources as the Spanish/English guides.
CODE = "it"; LOCALE = "it_IT"; FLAG = "🇮🇹"; GDIR = "guide"
G = {"visa": ("visto-maldive-requisiti-ingresso", "maldives-visa-entry-requirements"),
     "tax": ("tasse-maldive-resort", "maldives-taxes-and-fees-explained"),
     "time": ("periodo-migliore-maldive", "best-time-to-visit-maldives")}
MES = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
LAB = {"villas": "Ville", "reef": "Reef e snorkeling", "dining": "Ristorazione", "fitness": "Fitness e benessere", "service": "Servizio", "value": "Rapporto qualità-prezzo", "family": "Famiglie"}
TRF = {"Seaplane": "idrovolante", "Speedboat": "motoscafo", "Yacht": "yacht", "Domestic flight + boat": "volo interno + barca"}
TIER = {3: "Fascia media", 4: "Lusso", 5: "Ultra lusso"}
SEASON = {"Dry": "Secca", "Wet": "Umida", "Dry → transition": "Secca → transizione", "Wet season begins": "Inizia la umida", "Wet → transition": "Umida → transizione", "Transition": "Transizione"}
DEMAND = {"Peak": "Massima", "High": "Alta", "Shoulder": "Media", "Low": "Bassa", "Low–shoulder": "Bassa–media"}
MNOTE = ["Mare calmo e visibilità eccellente; uno dei mesi più affidabili.",
         "Di solito il mese più secco: ideale per lune di miele e snorkeling.",
         "Caldo, sole e calma; al sud la stagione del surf prende slancio.",
         "L'acqua più calda; Pasqua fa salire i prezzi. Fine aprile è un buon compromesso.",
         "Cambio di monsone: più rovesci e vento, prezzi in calo.",
         "Rovesci e giornate più ventose, ma tra i mesi migliori per il prezzo; a Baa inizia la stagione delle mante.",
         "Le vacanze estive fanno salire la domanda; l'attività delle mante a Baa di solito è intensa.",
         "Tempo variabile con schiarite; buon surf e mante.",
         "Spesso il mese più tranquillo: grandi risparmi se siete flessibili.",
         "Il tempo inizia a stabilizzarsi; buoni prezzi prima dell'alta stagione.",
         "La nostra scelta per il prezzo: il tempo migliora prima dei prezzi di dicembre.",
         "Torna la stagione secca; Natale e Capodanno sono le settimane più care."]
BESTM = {"Baa": "da dicembre ad aprile per il tempo più secco; all'incirca da giugno a novembre per la stagione delle mante di Hanifaru Bay",
         "South Ari": "da dicembre ad aprile per il mare calmo; gli squali balena si possono avvistare tutto l'anno",
         "Laamu": "da dicembre ad aprile per il tempo secco; stagione del surf all'incirca da marzo a ottobre",
         "Thaa": "da dicembre ad aprile per il tempo secco; stagione del surf all'incirca da marzo a ottobre",
         "North Malé": "da dicembre ad aprile, stagione secca; le onde funzionano meglio all'incirca da marzo a ottobre"}
BESTM_DEF = "da dicembre ad aprile, stagione secca; fine aprile e novembre per il prezzo"
ATOLL = {"North Malé": "Malé Nord", "South Malé": "Malé Sud", "North Ari": "Ari Nord", "South Ari": "Ari Sud"}


def at(a): return "atollo di " + ATOLL.get(a, a)
def int_(n): return f"{n:,}".replace(",", ".")
def usd(n): return f"{n:,.0f} US$".replace(",", ".")
def num(x): return f"{x:.1f}".replace(".", ",")
def fdate(d, m, y, short=False): return f"{d} {MES[m][:3] if short else MES[m]} {y}"


U = dict(
    skip="Vai al contenuto", menu_main="Menu principale", nav_rank="Classifica", nav_time="Periodo migliore", nav_tax="Prezzi e tasse", nav_guides="Guide",
    see_rank="Vedi la classifica", search_label="Cerca su MaldivesScore", search_title="Cerca (in inglese)", search="Cerca", shortlist="I tuoi preferiti", menu="Menu",
    quick="Accesso rapido", fav="Preferiti", prices="Prezzi",
    about="La classifica indipendente e basata sui dati dei resort delle Maldive. Un punteggio, lo stesso metodo per tutti e fatti con fonte ufficiale.",
    f_here="In italiano", home="Home", rank_all="Classifica dei resort", all_guides="Tutte le guide", g_time="Periodo migliore", g_visa="Visto e ingresso", g_tax="Tasse e imposte",
    f_en="In inglese (più dettagli)", f_method="Come valutiamo (EN)", f_std="Standard editoriali (EN)", f_corr="Correzioni (EN)", f_money="Come guadagniamo (EN)",
    promises_l="Le nostre promesse", promises=["Lo stesso metodo per ogni resort", "Nessuna posizione a pagamento", "Fatti con fonte ufficiale", "Correzioni pubbliche"],
    legal="I punteggi sono valutazioni editoriali indipendenti. Se prenotate tramite i nostri link potremmo ricevere una commissione: non cambia mai un punteggio.",
    dark="Attiva la modalità scura", faq="Domande frequenti", of="su",
    price_h="Prezzo di riferimento", season="Stagione", dates="Date", from_n="Da / notte", no_avail="Non disponibile", peak="Alta stagione (febbraio)", shoulder="Media stagione (maggio)", low="Bassa stagione (agosto)",
    price_note='Camera più economica restituita da Booking.com per 2 adulti e 3 notti, in dollari, rilevata il {date}. È un\'istantanea, non un preventivo: i prezzi cambiano ogni giorno. Tasse e imposte: <a href="{tax}">guida alle tasse delle Maldive</a>.',
    price_btn="Vedi i prezzi per le tue date", photos="Foto", maldives="Maldive", photo_n="foto {i} di Booking.com", photo_cr="Foto: Booking.com.",
    late_sea="Gli idrovolanti volano solo con la luce del giorno: se atterrate nel tardo pomeriggio o di sera, di solito si dorme prima a Malé o Hulhumalé. Trans Maldivian Airways chiede di atterrare entro le 15:30 per la coincidenza in giornata e consente 20 kg di bagaglio in stiva più 5 kg a mano a persona.",
    late_boat="Il trasferimento non dipende dalla luce del giorno, quindi funziona anche con i voli che arrivano tardi.",
    late_flight="Volo interno e barca seguono orari fissi; chiedete al resort entro che ora deve atterrare il vostro volo internazionale.",
    q_worth="{n} merita?", a_worth="{n} ottiene {sc}/100 su MaldivesScore ed è al n. {rk} su {tot} resort. Eccelle in: {strong}. {why}",
    q_get="Come si arriva a {n}?", a_get="Dall'aeroporto internazionale Velana (Malé) il trasferimento è in {trf}, di circa {m} minuti. {late}",
    q_when="Qual è il periodo migliore per {n}?", a_when="Si trova nell'{at}: {bm}. Nella nostra classifica mese per mese rende al meglio a {mo}.",
    q_kids="{n} ha un kids club?", q_reef="Si fa snorkeling a {n}?", reef_note="Il nostro voto per il reef: {v}/10.",
    q_rest="Quanti ristoranti ha {n}?", a_rest="Contiamo {k} ristoranti e bar: {names}.",
    q_manta="Da {n} si vedono le mante?", a_manta="Si trova nell'atollo di Baa, dove c'è Hanifaru Bay: un'area marina protetta riservata allo snorkeling, famosa per le concentrazioni di mante in alimentazione, all'incirca da maggio a novembre. Le visite sono guidate e a numero chiuso; chiedete al resort di prenotarle.",
    q_tax="Quali tasse si aggiungono al prezzo?", a_tax='La maggior parte dei resort aggiunge il 10 % di servizio, il 17 % di T-GST (dal 1° luglio 2025) su prezzo più servizio e una green tax di 12 US$ per ospite a notte (dal 1° gennaio 2025; esenti i bambini sotto i due anni). Lo spieghiamo nella nostra <a href="{tax}">guida alle tasse</a>.',
    q_alt="Quale alternativa c'è a {n}?", a_alt='Per profilo, la più simile è <a href="{u}">{n}</a> ({sc}/100, {at}).',
    r_title="{n}: recensione e punteggio {y} ({sc}/100)", r_desc="{n} ({at}) ottiene {sc}/100: ville, reef, ristoranti, trasferimento in {trf}, kids club e periodo migliore, con fonti ufficiali.",
    villas_n="{n} ha {k} ville.", villas_cat="Categorie principali (con il nome ufficiale):",
    rank_pill="N. {rk} su {tot}", r_h1="recensione e punteggio", hero_btn="Vedi i prezzi su Booking.com", summary="In breve", score="Punteggio", rank_of="n. {rk} su {tot}",
    location="Posizione", transfer="Trasferimento", trf_line="{trf}, circa {m} min da Malé", bk_score="Voto su Booking.com", reviews="{k} recensioni", highlight="Punto di forza", best_m="Mesi migliori",
    why_h="Perché ha {sc}", shines="Dove brilla:", weakest="Punto più debole:", ideal="Ideale per:", skip_if="Evitatelo se cercate:", by_cat="Punteggio per categoria",
    bars_note='Voti editoriali da 0 a 10 con lo stesso metodo per tutti i {tot} resort (<a href="/methodology/" hreflang="en">metodologia, in inglese</a>).',
    rest_h="Ristoranti e bar", name="Nome", style="Stile", spa_h="Spa e palestra", fit_note="Il nostro voto per fitness e benessere: <b>{v}/10</b>.",
    kids_h="Bambini e famiglie", no_kids="Il resort non pubblica un kids club strutturato.", fam_note="Voto per le famiglie: <b>{v}/10</b>.",
    reef_h="Reef e snorkeling", no_reef="Il resort non pubblica dettagli concreti sul suo house reef; il nostro voto si basa sull'atollo e sulle recensioni verificate.", reef_note2="Voto del reef: <b>{v}/10</b>.",
    get_h="Come arrivare", get_p="Dall'aeroporto internazionale Velana (Malé): <b>{trf}</b>, circa <b>{m} minuti</b>.",
    when_h="Periodo migliore", when_p='{at}: {bm}. Nella nostra classifica mese per mese, {n} rende al meglio a <b>{mo}</b>. Mese per mese: <a href="{u}">periodo migliore per andare alle Maldive</a>.',
    pc_h="Pro e contro", pros="Pro", cons="Contro", alt_h="Alternative simili", more_h="Più dettagli (in inglese)",
    more_p='La versione inglese ha 13 pagine per resort: <a href="/resorts/{s}/villas/" hreflang="en">ville</a>, <a href="/resorts/{s}/restaurants/" hreflang="en">ristoranti</a>, <a href="/resorts/{s}/getting-there/" hreflang="en">trasferimento</a>, <a href="/resorts/{s}/best-time/" hreflang="en">mese per mese</a>, <a href="/resorts/{s}/reviews/" hreflang="en">recensioni</a> e altro.',
    sources="Fonti ufficiali:", updated="Aggiornato: dicembre {y}",
    l_honey="💑 Luna di miele", l_fam="👨‍👩‍👧 Famiglie", l_reef="🐠 Snorkeling e reef", l_nosea="🚤 Senza idrovolante", l_fit="🏋️ Benessere e palestra", l_val="💸 Miglior rapporto qualità-prezzo",
    full_rank_en="Classifica completa (EN) →", list_name="Classifica dei resort delle Maldive", h_pill="Edizione italiana · {n} resort valutati",
    h_h1="I migliori resort delle Maldive, valutati con i dati",
    h_lead="Una classifica indipendente di {n} resort con lo stesso metodo per tutti: ville, reef, ristorazione, palestra, servizio, prezzo e famiglie. Nessuna posizione a pagamento e ogni dato collegato alla sua fonte ufficiale.",
    h_guides_btn="Guide pratiche", h_top3="I primi tre", h_bytrip="Per tipo di viaggio", h_full="Classifica completa: {n} resort",
    h_full_sub="I resort senza la sigla «EN» hanno una scheda in italiano; gli altri per ora rimandano alla scheda in inglese, e li stiamo traducendo tutti.",
    col_n="N.", col_sc="Voto", h_plan="Guide per organizzare il viaggio", h_how="Come lavoriamo",
    h_how_p="Valutiamo ogni resort da 0 a 10 su sette criteri con pesi fissi e lo convertiamo in un punteggio su 100. I dati (ville, ristoranti, kids club, trasferimenti, reef) provengono dai siti e dalle schede ufficiali di ogni resort, e li colleghiamo. I prezzi sono istantanee datate di Booking.com, mai inventati. Se prenotate dai nostri pulsanti potremmo ricevere una commissione, che non cambia nessun voto.",
    h_title="Migliori resort delle Maldive {y}: classifica con i dati | MaldivesScore", h_desc="Classifica indipendente di {n} resort delle Maldive con lo stesso metodo: ville, reef, ristoranti, trasferimento, prezzi e periodo migliore. Nessuna posizione a pagamento.",
    g_src="Fonti (consultate il 30 novembre 2026):", g_src_tail="Le regole cambiano: verificatele prima di partire.", keep="Continua a leggere", about_min="circa {m} min",
    hub_h1="Guide alle Maldive in italiano", hub_lead="Le cose pratiche prima di prenotare: quando andare, quali documenti servono e cosa si aggiunge al prezzo. Con fonti ufficiali.",
    hub_more_h="Altre guide in inglese",
    hub_more_p='Abbiamo oltre 45 guide in inglese: <a href="/blog/maldives-trip-cost/" hreflang="en">quanto costa il viaggio</a>, <a href="/blog/maldives-seaplane-guide/" hreflang="en">idrovolanti</a>, <a href="/blog/maldives-with-kids/" hreflang="en">con i bambini</a>, <a href="/blog/maldives-honeymoon-guide/" hreflang="en">luna di miele</a>, <a href="/blog/maldives-local-islands-guesthouses/" hreflang="en">isole locali</a> e <a href="/blog/" hreflang="en">tutte le altre</a>.',
    hub_title="Guide alle Maldive in italiano | MaldivesScore", hub_desc="Guide pratiche alle Maldive in italiano: periodo migliore mese per mese, visto e dichiarazione IMUGA, tasse e imposte dei resort, con fonti ufficiali.",
)


def home_faqs(ed, B, rs):
    n = len(rs); E = __import__("html").escape
    return [("Qual è il miglior resort delle Maldive?", f'Nella nostra classifica di {n} resort, il n. 1 è <a href="{ed.rurl(rs[0])}">{E(rs[0]["name"])}</a> ({rs[0]["score"]}/100), seguito da {E(rs[1]["name"])} e {E(rs[2]["name"])}. Il migliore per voi dipende dal viaggio: famiglia, luna di miele, snorkeling o budget.'),
            ("Quando è meglio andare alle Maldive?", f'Da dicembre ad aprile è la stagione secca, con il mare più calmo e i prezzi più alti. Fine aprile e novembre di solito bilanciano tempo e prezzo. Mese per mese nella nostra <a href="{ed.gurl("time")}">guida al periodo migliore</a>.'),
            ("Serve il visto per le Maldive?", f'Non va richiesto prima: il visto turistico viene rilasciato all\'arrivo. Bisogna però compilare la dichiarazione IMUGA nelle 96 ore prima del volo e avere il passaporto valido almeno un mese. Dettagli nella <a href="{ed.gurl("visa")}">guida a visto e ingresso</a>.'),
            ("Quali tasse ha un resort alle Maldive?", f'Di solito il 10 % di servizio, il 17 % di T-GST e 12 US$ di green tax per ospite a notte: insieme circa un terzo in più sul prezzo netto. Esempio completo nella <a href="{ed.gurl("tax")}">guida alle tasse</a>.'),
            ("Come valuta MaldivesScore?", "Ogni resort riceve un voto da 0 a 10 su sette criteri — ville, reef, ristorazione, fitness e benessere, servizio, rapporto qualità-prezzo e famiglie — con lo stesso metodo per tutti, e un punteggio finale su 100. Non accettiamo posizioni a pagamento.")]


def g_visa(ed, B):
    body = f'''<div class="tldr"><h2>L'essenziale</h2><ul class="ticks"><li><b>Nessun visto in anticipo:</b> il visto turistico viene rilasciato all'arrivo a tutte le nazionalità; il Ministero degli Esteri britannico parla di 30 giorni.</li><li><b>Dichiarazione IMUGA:</b> obbligatoria per tutti i viaggiatori in entrata e in uscita; l'aeroporto chiede di compilarla nelle 96 ore prima del volo.</li><li><b>Passaporto:</b> valido almeno un mese dopo l'arrivo (la compagnia aerea può chiedere di più).</li><li><b>Alcol:</b> non si può introdurre; quello comprato al duty free viene confiscato. I resort però lo servono.</li></ul></div>
<h2>Visto turistico: si ottiene all'arrivo</h2><p>Il gestore dell'aeroporto internazionale Velana indica che il visto turistico viene rilasciato all'arrivo a tutte le nazionalità, senza approvazione preventiva. Il Ministero degli Esteri del Regno Unito precisa che si tratta di un visto di 30 giorni. Il visto di lavoro, invece, va richiesto prima di partire.</p><p>L'ingresso lo decide l'agente dell'immigrazione in aeroporto. Tenete a portata di mano il biglietto di ritorno o di uscita confermato, una prenotazione confermata e pagata in un hotel o resort registrato, oppure la prova di fondi sufficienti per il soggiorno. I bambini hanno bisogno del proprio passaporto.</p>
<h2>La dichiarazione IMUGA (prima di partire)</h2><p>Tutti i viaggiatori che entrano o escono dalle Maldive devono inviare la Traveller Declaration sul portale ufficiale IMUGA del Governo. L'aeroporto chiede di completarla nelle <b>96 ore prima del volo</b>. Bastano pochi minuti a persona: chiede il volo, i dati del passaporto e dove alloggiate, quindi tenete a portata di mano la prenotazione del resort. Va ripetuta per il viaggio di ritorno.</p>
<h2>Validità del passaporto</h2><p>Il passaporto deve scadere almeno un mese dopo il giorno di arrivo, secondo il Ministero degli Esteri britannico; l'aeroporto richiede inoltre un passaporto a lettura ottica e non accetta passaporti con validità prorogata. Molte compagnie aeree applicano regole proprie più severe: verificate anche con la vostra.</p>
<h2>Salute: febbre gialla solo se arrivate da un Paese a rischio</h2><p>Il certificato di vaccinazione contro la febbre gialla è richiesto solo se arrivate da un Paese con rischio di trasmissione; i bambini sotto un anno sono esenti. Le pagine ufficiali non citano altri certificati di vaccinazione.</p>
<h2>Cosa non potete portare</h2><p>Le Maldive sono un Paese musulmano e le regole doganali lo riflettono. L'aeroporto considera <b>vietati</b>: stupefacenti e sostanze psicotrope, materiale pornografico, materiale religioso offensivo per l'islam, idoli destinati al culto e maiali vivi. E <b>soggetti a restrizioni</b> (serve un permesso): alcol e liquori, carne di maiale e derivati, prodotti chimici, animali domestici, armi da fuoco, piante e animali vivi e medicinali (portate la ricetta). La franchigia di tabacco è di 200 sigarette, 25 sigari e 250 g di tabacco.</p>
<h2>Alcol: al resort sì, in valigia no</h2><p>Non portate alcol: importarlo senza autorizzazione è vietato e l'aeroporto confisca all'arrivo l'alcol comprato al duty free. I resort e gli hotel turistici lo servono con una licenza speciale. Sulle isole abitate (quelle delle guesthouse) l'alcol non si vende; resort e barche turistiche sono l'eccezione.</p>
<h2>Atterrate tardi? Scegliete un resort raggiungibile</h2><p>Dopo il volo ci sono l'immigrazione e il banco dei trasferimenti, e gli idrovolanti volano solo di giorno. Se il vostro volo arriva nel tardo pomeriggio o di sera, questi resort della nostra classifica hanno i trasferimenti in barca più brevi da Velana:</p>{ed.late_list(B)}
<h2>Lista di controllo</h2><ul class="ticks"><li>Passaporto valido almeno un mese dopo l'arrivo (o di più, se lo chiede la compagnia aerea).</li><li>Dichiarazione IMUGA inviata nelle 96 ore precedenti, per ogni viaggiatore.</li><li>Biglietto di ritorno e conferma del resort, stampati o sul telefono.</li><li>Certificato di febbre gialla se arrivate da un Paese a rischio.</li><li>Niente alcol, maiale o idoli religiosi in valigia; ricette per i vostri medicinali.</li></ul>'''
    faqs = [("Serve il visto per andare alle Maldive?", "Non va richiesto prima. Il visto turistico viene rilasciato all'arrivo a tutte le nazionalità; il Ministero degli Esteri britannico indica 30 giorni."),
            ("Cos'è la dichiarazione IMUGA?", "È la dichiarazione di viaggio online del Governo delle Maldive. Tutti i viaggiatori in entrata e in uscita devono inviarla; l'aeroporto chiede di farlo nelle 96 ore prima del volo."),
            ("Quanta validità deve avere il passaporto?", "Almeno un mese dopo la data di arrivo, secondo il Ministero degli Esteri britannico e l'aeroporto; la vostra compagnia aerea può chiedere di più."),
            ("Posso portare alcol alle Maldive?", "No. Importare alcol senza autorizzazione è vietato e quello comprato al duty free viene confiscato in aeroporto. Resort e hotel lo vendono con licenza speciale.")]
    srcs = [("Aeroporto Internazionale Velana — guida all'arrivo", "https://velana.macl.aero/guide/arrival"), ("UK Foreign Office — requisiti di ingresso alle Maldive", "https://www.gov.uk/foreign-travel-advice/maldives/entry-requirements")]
    return body, faqs, srcs


def g_tax(ed, B):
    rows, cap = ed.cheap_rows(B)
    body = f'''<div class="tldr"><h2>L'essenziale</h2><ul class="ticks"><li>La maggior parte dei resort aggiunge il <b>10 % di servizio</b>.</li><li>Poi il <b>17 % di T-GST</b> (imposta turistica, dal 1° luglio 2025) su prezzo più servizio.</li><li>E una <b>green tax di 12 US$ per ospite a notte</b> (dal 1° gennaio 2025; esenti i bambini sotto i due anni).</li><li>Su una tariffa netta, tutto insieme fa <b>circa un terzo in più</b>.</li></ul></div>
<p>Il prezzo di un resort alle Maldive che vedete online spesso non è quello che pagate. Sopra la tariffa della camera ci sono tre voci: servizio, T-GST e green tax. Qui spieghiamo cos'è ciascuna, come si sommano e come capire se un prezzo le include già.</p>
<h2>Le tre voci del conto</h2><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Voce</th><th scope="col">Importo</th><th scope="col">Su cosa</th><th scope="col">Dal</th></tr></thead><tbody><tr><th scope="row">Servizio</th><td>10 %</td><td>Camera, cibo, bevande e quasi tutti i servizi (la applica la maggior parte dei resort)</td><td>Da anni</td></tr><tr><th scope="row">T-GST (imposta turistica)</th><td>17 %</td><td>Beni e servizi turistici, di solito su prezzo più servizio</td><td>1° luglio 2025 (prima 16 %)</td></tr><tr><th scope="row">Green tax</th><td>12 US$ per ospite a notte</td><td>Ogni ospite nei resort; esenti i bambini sotto i due anni</td><td>1° gennaio 2025 (prima 6 US$)</td></tr></tbody></table></div>
<h2>Esempio: una villa da 1.000 US$ a notte per una settimana</h2><p>Due adulti, sette notti, tariffa netta di 1.000 US$ a notte:</p><ul><li>Camera: 7 × 1.000 = 7.000 US$</li><li>Servizio 10 %: 700 US$</li><li>T-GST 17 % su camera + servizio: 1.309 US$</li><li>Green tax: 12 × 2 ospiti × 7 notti = 168 US$</li><li><b>Totale: 9.177 US$</b>, circa 1.311 US$ a notte: il 31 % in più della tariffa netta.</li></ul><p>Lo stesso calcolo vale per tutto ciò che firmate sull'isola: una cena da 100 US$ diventa circa 129 US$ con servizio e T-GST. I trasferimenti (idrovolante o motoscafo) di solito si pagano a parte e sono anch'essi tassati.</p>
<h2>Come capire se un prezzo include le tasse</h2><ul class="ticks"><li><b>Leggete la schermata finale.</b> «Tasse e costi inclusi» significa che tutte e tre sono nel totale; «+ tasse e costi», che si aggiungono dopo.</li><li><b>Cercate la riga della green tax.</b> È per ospite a notte, quindi spesso compare a parte anche quando il resto è incluso, e alcuni resort la incassano all'arrivo.</li><li><b>Confrontate il totale per notte con il prezzo pubblicizzato.</b> Se è circa un terzo più alto, l'annuncio era al netto.</li><li><b>Guardate il trattamento.</b> Mezza pensione, pensione completa o all inclusive cambiano ciò che firmerete dopo.</li></ul>
<h2>Quanto costano davvero: istantanea datata</h2><p>Il {fdate(int(cap[8:]), int(cap[5:7]) - 1, cap[:4])} abbiamo cercato su Booking.com lo stesso soggiorno (2 adulti, 3 notti) in tutti i resort che valutiamo. Gli otto prezzi «da» a notte più bassi:</p><div class="tblwrap"><table class="tbl"><thead><tr><th scope="col">Resort</th><th scope="col">Atollo</th><th scope="col">Da / notte</th><th scope="col">Voto</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted fsrc">Camera più economica restituita da Booking.com per 2 adulti e 3 notti, in dollari. È un'istantanea, non un preventivo. Tabella completa (in inglese): <a href="/data/price-seasonality/" hreflang="en">prezzi per stagione</a>.</p>
<h2>Cinque modi per pagare meno</h2><ol><li><b>Viaggiate in bassa stagione.</b> Le tasse sono percentuali: se la tariffa scende, scendono anche loro.</li><li><b>Scegliete il trattamento in base a come mangiate.</b> Ogni cena alla carta aggiunge servizio e T-GST; pensione completa o all inclusive li raggruppano in un solo prezzo.</li><li><b>Scegliete un resort vicino all'aeroporto.</b> Il motoscafo di solito costa meno dell'idrovolante, ed è anch'esso tassato.</li><li><b>Dichiarate correttamente i neonati.</b> I bambini sotto i due anni non pagano la green tax: verificate che la prenotazione ne indichi l'età.</li><li><b>Ricordate che la green tax è a persona.</b> È uguale qualunque villa scegliate.</li></ol>'''
    faqs = [("Quante tasse si aggiungono al prezzo di un resort alle Maldive?", "La maggior parte aggiunge il 10 % di servizio, il 17 % di T-GST su prezzo più servizio e una green tax di 12 US$ per ospite a notte. Su una tariffa netta, circa un terzo in più."),
            ("Cos'è la green tax delle Maldive?", "Una tassa di 12 US$ per ospite a notte nei resort dal 1° gennaio 2025 (prima erano 6 US$). I bambini sotto i due anni sono esenti."),
            ("La T-GST si applica anche al servizio?", "Di solito sì: la T-GST si calcola sul prezzo più il 10 % di servizio."),
            ("I prezzi di Booking.com includono le tasse delle Maldive?", "Guardate la schermata finale: «tasse e costi inclusi» significa che sono nel totale; «+ tasse e costi», che si aggiungono. La green tax a volte compare a parte o si paga al resort.")]
    srcs = [("KPMG — riforme di GST, legge sul turismo e tasse aeroportuali", "https://kpmg.com/us/en/taxnewsflash/news/2024/11/tnf-maldives-amendments-gst-tourism-act-airport-fees-ratified.html"), ("Istantanea dei prezzi dal connettore Booking.com", "https://www.kqzyfj.com/click-101900239-17288959?sid=maldivesscore-source&url=https%3A%2F%2Fwww.booking.com%2F")]
    return body, faqs, srcs


def g_time(ed, B):
    atl = "".join(f'<li><b>{at(a)[:1].upper() + at(a)[1:]}:</b> {v}.</li>' for a, v in BESTM.items())
    body = f'''<div class="tldr"><h2>L'essenziale</h2><ul class="ticks"><li><b>Da dicembre ad aprile</b> è la stagione secca: mare calmo, ottima visibilità e i prezzi più alti.</li><li><b>Da maggio a ottobre</b> arriva il monsone umido: più rovesci e vento, ma prezzi molto più bassi e stagione delle mante a Baa.</li><li><b>Fine aprile e novembre</b> sono spesso il miglior equilibrio tra tempo e prezzo.</li><li>Natale, Capodanno e Pasqua sono le settimane più care.</li></ul></div>
<p>Le Maldive hanno un clima tropicale tutto l'anno, quindi non esiste un periodo sbagliato per fare il bagno: cambiano la probabilità di pioggia e vento, le condizioni del mare e soprattutto il prezzo. Questa tabella riassume ogni mese con la nostra lettura della stagione e i tre resort che quel mese ottengono il punteggio più alto nella nostra classifica mensile (che pesa il reef, la vita marina di ogni atollo e il prezzo).</p>
<h2>Le Maldive mese per mese</h2><div class="tblwrap"><table class="tbl stack"><thead><tr><th scope="col">Mese</th><th scope="col">Stagione</th><th scope="col">Domanda e prezzo</th><th scope="col">Cosa aspettarsi</th><th scope="col">Migliori resort quel mese</th></tr></thead><tbody>{ed.month_rows(B)}</tbody></table></div><p class="muted fsrc">I mesi rimandano alle nostre pagine mensili in inglese, con clima ufficiale e prezzi.</p>
<h2>A seconda dell'atollo</h2><p>L'atollo conta quanto il mese. Le differenze principali:</p><ul>{atl}<li><b>Altri atolli:</b> {BESTM_DEF}.</li></ul>
<h2>Stagione delle mante e degli squali balena</h2><p>Hanifaru Bay, nell'atollo di Baa, è un'area marina protetta riservata allo snorkeling dove le mante si radunano per nutrirsi, all'incirca da maggio a novembre; le visite sono guidate e a numero chiuso. Nell'atollo di Ari Sud, il reef esterno è noto per gli incontri con gli squali balena durante tutto l'anno, anche se non sono mai garantiti.</p>
<h2>Surf</h2><p>La stagione delle onde va all'incirca da marzo a ottobre. Gli atolli di Malé Nord, Laamu e Thaa concentrano gli spot più conosciuti.</p>
<h2>Quando risparmiare?</h2><p>Le tasse sono percentuali, quindi una tariffa più bassa riduce anche il conto finale. Nella nostra istantanea dei prezzi di Booking.com, lo stesso soggiorno ad agosto è risultato in molti resort molto più economico che a febbraio. Lo spieghiamo con un esempio nella <a href="{ed.gurl("tax")}">guida a tasse e imposte</a>.</p>'''
    faqs = [("Qual è il mese migliore per andare alle Maldive?", "Febbraio è di solito il mese più secco e gennaio uno dei più affidabili. Per equilibrio tra tempo e prezzo, fine aprile e novembre."),
            ("Quando è la stagione delle piogge alle Maldive?", "Il monsone umido va all'incirca da maggio a ottobre, con più rovesci e vento; di solito piove a tratti, non per giornate intere, e i prezzi scendono."),
            ("Quando si vedono le mante alle Maldive?", "A Hanifaru Bay (atollo di Baa), all'incirca da maggio a novembre, in visite guidate di snorkeling a numero chiuso."),
            ("Quando costa meno andare alle Maldive?", "Da giugno a settembre ci sono di solito i prezzi più bassi; settembre è spesso il mese più tranquillo.")]
    srcs = [("Classifica mensile di MaldivesScore (EN)", f"{B.SITE}/when-to-go/"), ("Clima mese per mese, dati ufficiali (EN)", f"{B.SITE}/blog/maldives-weather-by-month/")]
    return body, faqs, srcs


GSPEC = [("time", "Periodo migliore per le Maldive: mese per mese", "Periodo migliore per andare alle Maldive (mese per mese)", "Stagione secca e umida, prezzi, mante, surf e i migliori resort per ogni mese dell'anno, con la nostra classifica mensile.", g_time),
         ("visa", "Visto per le Maldive 2026: IMUGA, passaporto e dogana", "Visto e requisiti di ingresso alle Maldive", "Visto all'arrivo, dichiarazione IMUGA nelle 96 ore prima, validità del passaporto, cosa non si può portare e l'alcol, con fonti ufficiali.", g_visa),
         ("tax", "Tasse alle Maldive: T-GST, green tax e servizio", "Tasse e imposte alle Maldive: cosa si aggiunge al prezzo", "Servizio del 10 %, T-GST del 17 % e green tax di 12 US$ a persona a notte: come si sommano, un esempio reale e come pagare meno.", g_tax)]
