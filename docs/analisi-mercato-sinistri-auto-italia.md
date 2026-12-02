# Analisi di mercato — Gestione sinistri auto e piattaforme per carrozzerie, periti, compagnie
*Documento di lavoro per Circle Claims S.r.l. — Milano. Redatto senza consultazione web: tutte le indicazioni quantitative vanno verificate su fonti (ANIA, IVASS, OIV, report di settore) prima di qualsiasi uso pubblico.*

---

## 1) Quadro del mercato (in 6 punti)

1. **Struttura a tre poli guidata dalle compagnie.** Il flusso sinistro coinvolge assicurato, compagnia, rete di perizia (periti/valestatori danni, spesso come rete per esterni) e rete riparazioni (carrozzerie). Le compagnie decidono come lavora la filiera: reti convenzionate, SLA, listini, modalità di incarico. Ogni piattaforma che entra nel mercato deve confrontarsi con questo rapporto di forza asimmetrico.
2. **Dimensione qualitativamente rilevante.** L'Italia è storicamente uno dei primi mercati RCA europei per premi raccolti e per numero di sinistri RL gestiti; la spesa per indennizzi e per le spese di gestione interna (SAI) è una voce centrale di conto economico delle compagnie. *(Ordini di grandezza da verificare su dati ANIA/IVASS prima di citarli.)*
3. **Frammentazione estrema lato officine.** Il tessuto riparazioni italiano è fatto in gran parte di PMI familiari, spesso raggruppate in reti convenzionate (proprie delle compagnie o di terzi) e aggregatori. Concentrazione in corso, ma il mercato resta polveroso: standardizzazioni e digitalizzazione si scontrano con decine di migliaia di realtà di taglia piccolissima. *(Numeri da verificare.)*
4. **Perizia in trasformazione.** Il modello storico di perizia "sul posto" convive oggi con perizie documentali (su foto/video) e con incarichi a rete. Il ruolo del perito si sposta dal sopralluogo sistematico alla valutazione, al controllo qualità e alla gestione dei casi complessi.
5. **Digitalizzazione disomogenea.** Il front-end è spesso digitale (app per l'assicurato, constatazione amichevole elettronica, foto-danno), ma il back-office resta in larga parte su email, telefonate, PDF, fogli di calcolo e portali non comunicanti. Il "last mile" digitale tra gli attori è il vero gap.
6. **Contesto normativo e di settore spinge su tempi e tracciabilità.** Il codice civile e il Codice delle Assicurazioni Private pongono termini stringenti su perizia e liquidazione RCA, con obblighi crescenti di trasparenza verso l'assicurato e obbligo per le compagnie di offrire la constatazione amichevole elettronica. *(Quadro normativo da verificare nel dettaglio prima di citarlo in materials pubblici.)*

---

## 2) Dolenze concrete per attore

**Carrozzeria**
- Marginalità compressa: prezzi e tempi fortemente condizionati dalle convenzioni con compagnie e network.
- Carico amministrativo: autorizzazioni, foto, preventivi in formati diversi per ogni committente; doppio inserimento su gestionale interno e portali esterni.
- Attese: tempi di autorizzazione e di pagamento incerti, poca visibilità sullo stato del sinistro.
- Sfide tecniche crescenti: ADAS (calibrazioni), veicoli elettrici, discontinuità nella disponibilità dei ricambi.
- Carenza di personale qualificato: ogni ora di lavoro amministrativo è una ora sottratta alla produzione.

**Perito**
- Logistica inefficiente: appuntamenti mancati, spostamenti non ottimizzati, sopralluoghi fatti per danni che potevano essere valutati su documentazione.
- Documentazione frammentata: foto su canali informali, preventivi cartacei o PDF, informazioni da ricomporre a mano.
- Pressione su volumi e tempi con strumenti legacy e scarsa interoperabilità tra software di perizia e sistemi delle compagnie.
- Rischio percepito di "invisibilità": il valore del proprio lavoro non emerge nel flusso, che appare come black box lato compagnia.
- Responsabilità professionale su valutazioni in contesti con dati poveri o inaffidabili.

**Compagnia**
- Costo del sinistro: indennizzi, SAI e costo della frode come leve dirette sul combined ratio.
- Tempi di liquidazione regolamentari e reputazionali: ritardi generano reclami, contenzioso e danno d'immagine.
- Reti riparazioni e perizie da coordinare con qualità non uniforme e visibilità limitata sullo stato lavori.
- Dati sinistro poco strutturati: difficile fare analytics, benchmark di rete, previsione di costi e riserve.
- Esperienza assicurato frammentata: la gestione sinistro è il momento di verità della relazione, ma è spesso il processo meno "prodotto" dell'azienda.
- Dipendenza da sistemi legacy e da catene di fornitori point solution poco integrate.

---

## 3) Trend rilevanti

- **Perizia a distanza / documentale.** Valutazione su foto e video inviati dall'assicurato o dall'officina per danni leggeri-medi; sopralluogo solo dove serve. Accelerata dal periodo Covid, oggi è prassi consolidata in molte compagnie e sta diventando aspettativa di default. Effeetti: riduzione costi di gestione, tempi più corti, riqualificazione del ruolo del perito.
- **AI applicata ai danni.** Computer vision per la stima automatica del danno da immagini, triage automatico dei casi (gravità, speditezza, sospetto frode), previsione di costi e tempi, assistenti conversazionali per apertura e follow-up sinistro. Evoluzione attesa: agenti AI che dialogano tra i sistemi degli attori (officina-perito-compagnia) riducendo il lavoro manuale di coordinamento.
- **Flussi digitali end-to-end assicurato → officina → perito → compagnia.** Dal modello "portali paralleli" a un flusso unico: apertura digitale, perizia documentale, autorizzazione, prenotazione riparazione, stato lavori, fatturazione e pagamento su un'unica timeline condivisa. La leva è l'interoperabilità (API, dati strutturati) più che la singola funzione.
- **Pressione sui tempi di liquidazione.** Termini regolamentari e attese consumer (aggiornamenti in tempo reale, stile tracking consegne) comprimono le tolleranze. Le compagnie cercano SLA misurabili; officine e periti chiedono in cambio autorizzazioni e pagamenti più rapidi: il tempo è diventato la valuta dello scambio nella filiera.
- **Trend di contesto (da tenere presenti nel posizionamento).** Aumento costo medio riparazione (ADAS, elettrico, ricambi), cura della riparabilità e circular economy, consolidamento delle reti riparatori, crescita di insurtech e modelli MGA che chiedono infrastrutture di claims flessibili.

---

## 4) Categorie di concorrenti (nomi noti, uso qualitativo)

- **AI per la valutazione visiva dei danni:** Tractable, Solera (Audatex / Qapter), Bdeo, Nect. Focalizzati sulla stima da immagini e sul triage dei sinistri, venduti soprattutto alle compagnie.
- **Piattaforme di gestione riparazioni / repair networks:** Fixico (rete digitale di carrozzerie e gestione del flusso riparazione), Snapsheet (gestione digitale claims, origine USA). Forti sul collegamento compagnia–officina.
- **Antifrode e analytics sinistri:** FRISS, Shift Technology. Posizionati su scoring, rilevazione frodi e ottimizzazione del processo claims per compagnie.
- **Piattaforme software per la stima e il preventivo officina:** l'ecosistema Audatex/Solera e attori analoghi offrono strumenti di quotazione e perizia usati da officine e periti.
- **Gestionali verticali per carrozzerie (menzione generica).** In Italia esistono diversi gestionali verticali storici per carrozzerie (anagrafiche, preventivi, ordini di lavoro, magazzino ricambi, fatturazione) e software per la redazione di perizie. Sono radinati nelle PMI del settore: non vanno considerati diretti concorrenti su tutto il flusso, ma punti di integrazione obbligati. *(Evitare nomi e caratteristiche specifiche senza verifica diretta.)*

**Letture d'insieme:** nessun attore dominante copre in Italia l'intero arco richiesta → perizia → riparazione → pagamento con i tre attori sullo stesso piano; i nomi noti sopra puntano ciascuno a un segmento del processo e vendono prevalentemente a un solo attore (di solito la compagnia).

---

## 5) 5 implicazioni di posizionamento per Circle

1. **Posizionarsi come "strato di orchestrazione", non come altro gestionale.** Il claim "convive con i gestionali esistenti" è un differenziatore concreto: Circle connette, non sostituisce. Va detto esplicitamente nel sito, perché la prima obiezione di una carrozzeria è "non voglio cambiare gestionale" e quella di una compagnia è "un altro silo".
2. **La neutralità federata è il differenziatore più difendibile.** I competitor vendono a un attore (tipicamente la compagnia) e gli altri due si adattano. Il modello in cui i dati restano a chi li produce è un messaggio potente soprattutto verso carrozzerie e periti: fiducia come leva di adozione dal basso.
3. **Parlare di esiti, non di tecnologia.** Tempi di liquidazione, marginalità della carrozzeria, visibilità e controllo per la compagnia: l'AI è il mezzo, non il messaggio. Il copy deve essere misurato ("AI che dialoga tra loro") per restare credibile con un pubblico tecnico e scettico.
4. **Adottare e nominare una categoria.** Categorie come "claims orchestration" o "flusso sinistro condiviso" permettono a Circle di definire il campo di gioco invece di competere dentro categorie altrui (gestionale carrozzerie, software perizia, antifrode). Da usare con coerenza su sito e materiali.
5. **Evidence di interoperabilità e adozione dal basso.** La strategia commerciale plausibile è partire da reti ristrette di carrozzerie e periti (adozione bottom-up) e usare i dati di flusso come prova per le compagnie (top-down). Il sito dovrebbe rispecchiare questo doppio binario: pagine per attore + una narrazione unica sul flusso.

---

## 6) 5 frasi di copy orientate al mercato (asciutte, credibili, per il sito)

1. "Il sinistro auto, dall'apertura all'indennizzo, in un unico flusso condiviso tra carrozzeria, perito e compagnia."
2. "Meno telefonate, meno email, meno attese: ogni fase del sinistro è visibile a chi deve agire."
3. "La perizia parte dalla documentazione, non dall'appuntamento: sopralluogo solo quando serve davvero."
4. "Circle non sostituisce i tuoi strumenti: li mette in comunicazione. E i tuoi dati restano tuoi."
5. "Tempi di liquidazione sotto controllo: ogni passaggio tracciato, ogni autorizzazione più vicina."

*Variante più diretta per la homepage (da testare): "Un sinistro, tre attori, un solo flusso. Circle gestisce richiesta, perizia, riparazione e pagamento."*

---

### Nota metodologica
Analisi basata esclusivamente su conoscenza pregressa del settore, senza fonti aggiornate. Prima di pubblicare numeri (premi RCA, numero officine, dimensioni di mercato, quote competitor) verificare su: ANIA (rapporti annuali e dati RCA), IVASS (banche dati e monitoraggi sui tempi di liquidazione), report dei principali fornitori e studi di settore. Anche i riferimenti ai termini normativi (art. 1917 c.c., Codice delle Assicurazioni Private, obblighi CAE) vanno riverificati nella versione vigente prima dell'uso in materiali pubblici.
