#!/usr/bin/env python3
"""Verifica finale del sito statico Circle (sola lettura)."""
import re, sys, os
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).parent
PAGES = ["index.html", "carrozzerie.html", "problemi-carrozzerie.html", "periti.html", "tracking.html", "principi.html", "contatti.html", "risorse.html"] + sorted(p.name for p in ROOT.glob("risorsa-*.html"))
errors, warnings = [], []

# ---------- 1. Classi CSS: HTML + JS vs styles.css ----------
css_text = (ROOT / "styles.css").read_text(encoding="utf-8")
js_text = (ROOT / "script.js").read_text(encoding="utf-8")
html_classes, html_class_attr = set(), {}
cls_re = re.compile(r'class="([^"]+)"')
for p in PAGES:
    for m in cls_re.finditer((ROOT / p).read_text(encoding="utf-8")):
        for c in m.group(1).split():
            html_classes.add(c)
            html_class_attr.setdefault(c, p)

css_classes = set(re.findall(r'\.([a-zA-Z][a-zA-Z0-9_-]*)', css_text))
js_added = set(re.findall(r"classList\.(?:add|toggle|remove)\('([^']+)'", js_text))
js_added |= {"visibile", "aperto", "evidenziato", "form-error"}

missing = {c: html_class_attr[c] for c in sorted(html_classes) if c not in css_classes and c not in js_added}
# pseudo-class comuni/prefissi utility da ignorare
skip_prefixes = ("js-", "no-")
missing = {c: f for c, f in missing.items() if not any(c.startswith(p) for p in skip_prefixes)}
if missing:
    errors.append(f"Classi senza CSS: {missing}")
else:
    print("OK  1. Tutte le classi HTML hanno stili CSS (o sono gestite via JS).")

# classi JS aggiunte ma mai usate
unused_js = {c for c in js_added if c not in css_text}
if unused_js:
    warnings.append(f"Classi JS non presenti nel CSS: {unused_js}")

# ---------- 2. Tag bilanciati ----------
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
class BalanceChecker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.problems = [], []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))
    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack:
            self.problems.append(f"chiusura orfana </{tag}> a riga {self.getpos()[0]}")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            # cerca nello stack (mismatch)
            names = [t for t, _ in self.stack]
            if tag in names:
                while self.stack and self.stack[-1][0] != tag:
                    t, pos = self.stack.pop()
                    self.problems.append(f"<{t}> aperto a riga {pos[0]} mai chiuso (prima di </{tag}> riga {self.getpos()[0]})")
                self.stack.pop()
            else:
                self.problems.append(f"</{tag}> inatteso a riga {self.getpos()[0]}")

for p in PAGES:
    ch = BalanceChecker()
    ch.feed((ROOT / p).read_text(encoding="utf-8"))
    leftovers = [f"<{t}> riga {pos[0]}" for t, pos in ch.stack]
    probs = ch.problems + ([f"non chiusi: {leftovers}"] if leftovers else [])
    if probs:
        errors.append(f"{p}: {probs}")
if not any(e.startswith(tuple(PAGES)) and ":" in e for e in errors):
    print("OK  2. Tutti i tag sono bilanciati in ogni pagina.")

# ---------- 3. Link interni (file + anchor) ----------
all_ids = {}
for p in PAGES:
    txt = (ROOT / p).read_text(encoding="utf-8")
    all_ids[p] = set(re.findall(r'id="([^"]+)"', txt))

href_re = re.compile(r'href="([^"#]+\.html)(?:#([^"]+))?"')
ok_links = True
for p in PAGES:
    txt = (ROOT / p).read_text(encoding="utf-8")
    for m in href_re.finditer(txt):
        if m.group(1).startswith(("http://", "https://")):  # canonical e URL assoluti: verificati a parte
            continue
        target, anchor = m.group(1), m.group(2)
        if not (ROOT / target).exists():
            errors.append(f"{p}: link a file inesistente {target}")
            ok_links = False
        elif anchor and anchor not in all_ids.get(target, set()):
            errors.append(f"{p}: anchor #{anchor} assente in {target}")
            ok_links = False
    for m in re.finditer(r'href="#([^"]+)"', txt):
        if m.group(1) not in all_ids[p]:
            errors.append(f"{p}: anchor interna #{m.group(1)} assente")
            ok_links = False
if ok_links:
    print("OK  3. Tutti i link interni e gli anchor puntano a destinazioni esistenti.")

# ---------- 4. Nessun riferimento obsoleto ----------
for pat in ["#software", "mail-big", "index.html#software"]:
    hits = []
    for p in PAGES:
        if pat in (ROOT / p).read_text(encoding="utf-8"):
            hits.append(p)
    if hits:
        errors.append(f"Riferimento obsoleto '{pat}' ancora in: {hits}")
print("OK  4. Nessun riferimento a #software o mail-big." if not any("obsoleto" in e for e in errors) else "")

# ---------- 5. Ogni pagina ha canonical, og:url assoluti, Sora ----------
for p in PAGES:
    txt = (ROOT / p).read_text(encoding="utf-8")
    if f'rel="canonical"' not in txt: errors.append(f"{p}: manca canonical")
    if 'og:image" content="https://' not in txt: errors.append(f"{p}: og:image non assoluta")
    if "Sora" not in txt: errors.append(f"{p}: manca il font Sora")
    if 'name="theme-color"' not in txt: errors.append(f"{p}: manca theme-color")
print("OK  5. SEO head completo in tutte le pagine." if not any(": manca" in e for e in errors) else "")

# ---------- 6. Refusi noti e anglicismi ----------
typos = ["Il tuo officina", "si misure", "Se al sei", "vive sparsi", "di sospese", "che supporta",
         "end-to-end", "reinterpretarla", "desk di un ufficio", "chiede di buttare", "doppioni di dati",
         "stare in attesa allineato", "consulta sul proprio lato", "resta dimenticato", "come è fatta la tua perizia"]
for t in typos:
    for p in PAGES:
        if t in (ROOT / p).read_text(encoding="utf-8"):
            errors.append(f"{p}: refuso residuo '{t}'")
print("OK  6. Nessun refuso noto residuo." if not any("refuso" in e for e in errors) else "")

# ---------- 6b. Skip link: destinazione focalizzabile ----------
for p in PAGES:
    txt = (ROOT / p).read_text(encoding="utf-8")
    if '<main id="contenuto" tabindex="-1">' not in txt:
        errors.append(f"{p}: main senza tabindex=\"-1\" (skip link non sposta il focus)")
print("OK  6b. Skip link: tutte le pagine hanno main con tabindex=-1." if not any("skip link" in e for e in errors) else "")

# ---------- 7. Navigazione coerente in tutte le pagine ----------
nav_expect = ["prodotti", "perche", "investitori"]
for p in PAGES:
    txt = (ROOT / p).read_text(encoding="utf-8")
    menu = txt[txt.find('<ul class="menu"'):txt.find('</ul>')]
    for item in nav_expect:
        if f'#{item}' not in menu:
            errors.append(f"{p}: voce di menu mancante #{item}")
    if 'principi.html' not in menu or 'contatti.html' not in menu:
        errors.append(f"{p}: menu senza voci principi/contatti")
print("OK  7. Navigazione coerente su tutte le pagine." if not any("voce di menu" in e for e in errors) else "")

print()
if warnings:
    print("AVVISI:")
    for w in warnings: print(" -", w)
if errors:
    print("ERRORI:")
    for e in errors: print(" -", e)
    sys.exit(1)
print("TUTTO OK: verifica superata.")
