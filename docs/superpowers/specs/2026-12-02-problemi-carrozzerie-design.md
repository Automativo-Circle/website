# Design — Pagina "I problemi delle carrozzerie"

*Data: 2026-12-02 · Approccio scelto: A ("Fai tu, vai con A") · Taglia: piccola (1 pagina + agganci)*

## Intento e perché
Una pagina di contenuto che fotografa i problemi concreti delle carrozzerie italiane e mostra come Circle li ha presi come bussola di progetto. Pubblico: titolari e referenti di officine che valutano Circle (e chi glielo presenta). CTA di ingresso e uscita della pagina: `carrozzerie.html` (prodotto) e `contatti.html` (contatto).

## Obiettivi / non-obiettivi
- **Obiettivo**: empatia e credibilità ("capiscono il nostro lavoro"), ponte verso Circle Carrozzerie, footprint SEO minimo ma pulito.
- **Non-obiettivo**: articolo SEO lungo; contenuti per investitori; pubblicare statistiche di mercato.

## Vincoli
1. **Nessun numero non verificato**: l'analisi di mercato (`docs/analisi-mercato-sinistri-auto-italia.md`) vieta statistiche senza fonti ANIA/IVASS. La pagina è qualitativa: 5 temi ricorrenti + 1 sintesi.
2. **Solo componenti CSS esistenti**: nessuna modifica a `styles.css` (grid-3, card, split, feature-list, note-banner, cta-panel, page-hero, breadcrumb…).
3. **Onestà sul prodotto**: formulazioni di progetto ("è progettato per", "l'obiettivo è"), niente promesse.
4. **Verifica**: aggiunta a `PAGES` in `verify_site.py` (la garanzia deve valere anche per la nuova pagina); nuova URL in `sitemap.xml`; link contestuale da `carrozzerie.html`; menu/header/footer identici alle altre pagine.

## Approcci considerati
- **A — Pagina "problemi → risposta" in stile sito** ✅ *scelto*: coerente col resto, riusa i componenti, trasforma la lettura in contatto.
- **B — Articolo editoriale SEO**: scartato: senza numeri verificati rischia di essere generico e il tono esce dal sito.
- **C — Pagina "perché esiste Circle" per investitori**: scartata: mescola i pubblici, la richiesta riguardava le carrozzerie.

## Design della pagina (`problemi-carrozzerie.html`)
1. **Hero**: breadcrumb Home / Problemi delle carrozzerie · H1 "I problemi delle carrozzerie, per come le vivono" · sub che anticipa i 5 problemi + progetto · CTA primaria "Scopri Circle Carrozzerie" + ghost "I cinque problemi" (#problemi).
2. **Sezione 1 `#problemi`** — grid-3 con 6 card (5 problemi: marginalità compressa, doppio inserimento, attese senza visibilità, riparazioni più complesse, ore sottratte alla produzione; +1 card sintesi "il tema comune: il tempo"). Solo descrizioni, senza soluzioni.
3. **Sezione 2 (muted, split)** — "I problemi non mancano di strumenti: mancano di un flusso": posizionamento (collegare, non sostituire) + feature-list di 4 risposte di progetto + figura riutilizzata `assets/img/flusso-sinistro.svg`.
4. **note-banner**: Circle Carrozzerie in sviluppo, la pagina come bussola, invito a raccontarsi (link contatti).
5. **CTA finale**: "Il tempo torna alla produzione" + "Diventa primo utilizzatore".
6. **SEO**: title "I problemi delle carrozzerie — Circle Claims" (44c), meta ≤155c, og: sincronizzati, canonical assoluto.

## Agganci
- `sitemap.xml`: nuova URL (priority 0.7, lastmod 2026-12-02) + lastmod di carrozzerie aggiornato.
- `carrozzerie.html`: paragrafo di rimando dopo la feature-list "Perché Circle Carrozzerie".
- `verify_site.py`: `problemi-carrozzerie.html` in `PAGES`.
- **Nav principale invariata**: la pagina vive da link contestuali e sitemap (scelta: tenere il menu compatto).

## Lasciato al builder
Micro-copy definitivo, icon SVG inline delle card (stile stroke coerente col sito), respiro delle sezioni.
