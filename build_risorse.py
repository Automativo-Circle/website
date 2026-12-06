#!/usr/bin/env python3
"""Genera le risorse gratuite (lead magnet) del sito come asset.

Sorgente: risorse/dati/*.json (una risorsa per file).
Output:   risorsa-<slug>.html  (pagina della risorsa)
          risorse.html         (indice)
          risorse/<slug>.pdf   (versione stampabile, con --pdf; richiede Chrome)

Header e footer sono presi da problemi-carrozzerie.html, così la navigazione
resta allineata al resto del sito. Uso:  python3 build_risorse.py [--pdf]
"""
import html, json, subprocess, sys, shutil
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://automativo-circle.github.io/website/"
DATI = sorted((ROOT / "risorse" / "dati").glob("*.json"))
e = html.escape


def cornice():
    t = (ROOT / "problemi-carrozzerie.html").read_text(encoding="utf-8")
    testa = t[: t.index('<main id="contenuto"')]
    piede = t[t.index("  <!-- ===================== FOOTER"):]
    return testa, piede


def testa_per(testa, titolo, descr, url):
    testa = testa.replace("I problemi delle carrozzerie — Circle Claims", f"{titolo} — Circle Claims")
    testa = testa.replace("Marginalità compressa, doppio inserimento, attese su autorizzazioni e pagamenti: i problemi concreti delle officine e come Circle li affronta.", descr)
    testa = testa.replace("I problemi concreti delle officine italiane e come Circle è progettato per affrontarli.", descr)
    testa = testa.replace(BASE + "problemi-carrozzerie.html", BASE + url)
    return testa


def pagina_risorsa(r, testa, piede):
    passi = "\n".join(
        f'          <li class="check-voce"><span class="check-box" aria-hidden="true"></span>'
        f'<div><strong>{e(t)}</strong><p>{e(d)}</p></div></li>'
        for t, d in r["passi"]
    )
    corpo = f"""<main id="contenuto" tabindex="-1">
    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Percorso"><a href="index.html">Home</a> / <a href="risorse.html">Risorse</a> / <span aria-current="page">{e(r['titolo'])}</span></nav>
        <h1>{e(r['titolo'])}</h1>
        <p class="hero-sub">{e(r['sotto'])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="risorse/{r['slug']}.pdf" download>Scarica il PDF</a>
          <button class="btn btn-ghost js-stampa" type="button">Stampa</button>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container risorsa">
        <p class="risorsa-intro">{e(r['intro'])}</p>
        <p class="risorsa-tempo">Tempo necessario: <strong>{e(r['tempo'])}</strong></p>
        <ol class="check-lista">
{passi}
        </ol>
        <p class="risorsa-chiusura">{e(r['chiusura'])}</p>
        <div class="risorsa-cta">
          <p>Vuoi vedere dove si fermano le tue pratiche?</p>
          <a class="btn btn-primary" href="contatti.html">Parla con noi</a>
        </div>
      </div>
    </section>
  </main>

"""
    t = testa_per(testa, r["titolo"], r["sotto"], f"risorsa-{r['slug']}.html")
    return t + corpo + piede


def pagina_indice(rs, testa, piede):
    card = "\n".join(
        f"""          <article class="card reveal">
            <h3>{e(r['titolo'])}</h3>
            <p>{e(r['sotto'])}</p>
            <a class="card-link" href="risorsa-{r['slug']}.html">Apri la risorsa</a>
          </article>"""
        for r in rs
    )
    corpo = f"""<main id="contenuto" tabindex="-1">
    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Percorso"><a href="index.html">Home</a> / <span aria-current="page">Risorse</span></nav>
        <h1>Risorse gratuite per chi gestisce pratiche di sinistro</h1>
        <p class="hero-sub">Checklist e mappe pensate per l'officina: da aprire sul telefono o da stampare.</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="grid-3">
{card}
        </div>
      </div>
    </section>
  </main>

"""
    t = testa_per(testa, "Risorse gratuite", "Checklist e mappe per chi gestisce pratiche di sinistro: da aprire o stampare.", "risorse.html")
    return t + corpo + piede


def main():
    rs = [json.loads(p.read_text(encoding="utf-8")) for p in DATI]
    testa, piede = cornice()
    for r in rs:
        (ROOT / f"risorsa-{r['slug']}.html").write_text(pagina_risorsa(r, testa, piede), encoding="utf-8")
    (ROOT / "risorse.html").write_text(pagina_indice(rs, testa, piede), encoding="utf-8")
    print(f"pagine generate: {len(rs)} risorse + indice")
    if "--pdf" in sys.argv:
        chrome = shutil.which("google-chrome") or shutil.which("chromium")
        if not chrome:
            sys.exit("Chrome non trovato: impossibile generare i PDF")
        (ROOT / "risorse").mkdir(exist_ok=True)
        for r in rs:
            out = ROOT / "risorse" / f"{r['slug']}.pdf"
            subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                            "--virtual-time-budget=4000", f"--print-to-pdf={out}",
                            (ROOT / f"risorsa-{r['slug']}.html").as_uri()],
                           check=True, capture_output=True)
            print("pdf:", out.name, out.stat().st_size, "byte")


if __name__ == "__main__":
    main()
