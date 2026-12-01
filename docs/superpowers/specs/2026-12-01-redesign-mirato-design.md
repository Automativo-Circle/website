# Redesign mirato di sito e copy — Circle Claims

**Data:** 2026-12-01 · **Stato:** approvato (approccio B) · **Branch:** `staging`

## Intento e perché
L'analisi di mercato (`docs/analisi-mercato-sinistri-auto-italia.md`) posiziona Circle come
**orchestratore del flusso** tra carrozzerie, periti e compagnie: si vendono esiti (visibilità,
tempi, meno coordinamento a mano), non tecnologia. Il sito deve rispecchiare questo posizionamento
e correggere i difetti emersi da audit di design e copy.

## Obiettivi
1. Correggere il bug di annidamento della figura hero in `index.html` (la figura è dentro `div.numbers`).
2. Riportare tutte le affermazioni a onestà di prodotto in sviluppo (obiettivi, non fatti).
3. Copy orientato al beneficio: H1 delle pagine prodotto non solo nominali; CTA differenziate e oneste
   (niente demo promesse, ma "primo utilizzatore" / "avvisami al lancio").
4. SEO: title ≤ 60 caratteri, meta description ≤ 155, niente duplicazione title/description/hero-sub.
5. Design: scala tipografica fluida unica, ritmo verticale fluido, contrasti AA (link, badge, t-fase),
   focus visibile su fondi scuri, stati `:active`, hover solo con puntatore fine, griglie fluide senza salti,
   hero riequilibrata (H1 punto focale, logo ridotto, figura sotto la banda numeri).

## Non obiettivi / anti-obiettivi
- Nessun cambio di identità: palette blu→ciano, Sora+Inter, logo e tavole blueprint restano.
- Nessuna statistica di mercato non verificata pubblicata sul sito.
- Nessuna promessa di risultato ("chiusura certa", "0 telefonate" come fatto) senza quadro di progetto.

## Approcci considerati
- **A. Rifinitura conservativa** — solo fix bug + CSS puntuale + copy errato. Scartata: il miglioramento
  di posizionamento richiesto dal mercato non emerge.
- **B. Redesign mirato, identità invariata** — scelto: tutto A più copy riscritto dal posizionamento,
  hero ristrutturata, SEO e nomenclatura unificate. Miglior rapporto impatto/rischio.
- **C. Restyling radicale** — nuovo sistema visivo. Scartata: tradisce il brand e il tono onesto.

## Decisioni
- H1 home: "Il sinistro auto è un processo. Circle lo tiene insieme." (posizionamento di processo).
- Terzo prodotto rinominato **Circle Tracking** (coerenza di famiglia: Circle Carrozzerie, Circle Periti,
  Circle Tracking) in tutti i testi HTML; le tavole SVG esistenti restano invariate.
- CTA: home hero "Richiedi una presentazione"; Carrozzerie "Diventa primo utilizzatore";
  Periti "Raccontaci il tuo flusso"; Tracking "Avvisami al lancio". Il bottone del pannello contatti
  non è più l'indirizzo email nudo ma un'etichetta azionabile.
- Colori: nuovo token `--link: #3557c4` (AA su bianco e su chiaro); badge e t-fase a `#3457b8`;
  spunte decoratorie su fondi chiari con `--grad-sicuro`.

## Assegnazione file
- Lead: `styles.css`, `index.html`, `script.js` (solo se necessario), README, sitemap.
- Subagente 1: `carrozzerie.html`, `tracking.html` (solo testo/head).
- Subagente 2: `periti.html`, `principi.html`, `contatti.html` (solo testo/head).

## Verifica
`python3 verify_site.py` dopo ogni batch; revisione `git diff` prima di ogni commit;
commit piccoli con messaggi in italiano; push su `staging`; pubblicazione solo via PR `staging → main`
su conferma dell'utente.
