# Circle Claims — Sito pubblico

Sito statico di **Circle Claims S.r.l.** (startup innovativa, Milano): la piattaforma che gestisce il sinistro auto dal principio alla fine — dalla richiesta alla riparazione al pagamento — con carrozzerie, periti e compagnie sullo stesso flusso.

**Online:** <https://automativo-circle.github.io/website/>

## Struttura

```
index.html        Home: flusso, prodotti, benefici, roadmap e sezione investitori
carrozzerie.html  Circle Carrozzerie — il gestionale del processo in officina
periti.html       Circle Periti — la perizia guidata
tracking.html     Circle Tracking — il tracciamento verso le compagnie
principi.html     Principi: le regole di progetto di Circle
contatti.html     Contatti: form mailto (nessun dato viene inviato a server)
styles.css        Stili (brand blu → ciano, Inter + Sora)
script.js         Menu mobile, reveal on scroll, form contatti
assets/           Logo e illustrazioni SVG
```

## Documentazione

- `docs/analisi-mercato-sinistri-auto-italia.md` — analisi del mercato della gestione sinistri (fonti verificate, niente numeri non attribuiti).
- `docs/superpowers/specs/2026-12-01-redesign-mirato-design.md` — specifica del redesign mirato: obiettivi, decisioni e verifiche.

## Sviluppo in locale

```bash
python3 -m http.server 8000
# poi apri http://localhost:8000/
```

## Verifiche automatiche

```bash
python3 verify_site.py
```

Controlla che ogni classe usata nell'HTML abbia uno stile corrispondente, che i link interni e gli anchor puntino a destinazioni esistenti, che i tag siano bilanciati e che la navigazione sia coerente su tutte le pagine.

## Flusso di pubblicazione

- Il lavoro avviene sul branch **`staging`** (commit piccoli, messaggi in italiano).
- GitHub Pages pubblica il sito dal branch **`main`**: per pubblicare si apre una pull request `staging → main`, revisionata e approvata prima del merge.
- Nessun segreto, token o dato riservato nei file o nella cronologia.
