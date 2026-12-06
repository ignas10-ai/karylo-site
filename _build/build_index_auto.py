"""Titulinis + automatizacijos (2026-10-31, PREVIEW – laukia Igno „taip“). Bazė = GYVAS karylo-site/index.html (ne build_index.py,
nes gyvame yra rankinių pataisų); ant jo uždedama: H1 apie svetaines IR automatizacijas, dvi „durys“ po hero, kompaktiškas
automatizacijų blokas prieš kontaktų formą, nav/meniu/footer nuoroda, „Automatizacijų kainos“ prie kainų, modale „automatizacija“.
  python -I -X utf8 build_index_auto.py   -> karylo-v9-preview/v16.html (noindex)
Prod: tas pats transform turės eiti į build_index.py (lt + en), kitaip kitas build_index paleidimas jį ištrins."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_automatizacijos as A
from base import ICO, ARROW, svg

SRC = os.path.join(A.K.SITE_DIR, "index.html")
OUT = os.path.join(A.PREVIEW_DIR, "v16.html")
NE = ICO["ne"]


def rep(h, old, new, n=1):
    assert h.count(old) == n, (old[:80], h.count(old))
    return h.replace(old, new)


# H1 variantai (Ignas rinksis) – renderyje (a)
H1 = """<!-- H1 variantai su automatizacijomis (Ignas rinksis; renderyje – a):
         a) „Svetainės ir automatizacijos, / kurios dirba už Jus.“ / "Websites and automation / that work for you."
         b) „Svetainė parduoda, / sistema tvarko rutiną.“ / "The website sells, / the system handles the routine."
         c) „Daugiau klientų iš svetainės, / mažiau rutinos su sistema.“ / "More customers from your website, / less routine with automation."
         Senas: „Svetainė, kuri parduoda, / kol Jūs dirbate.“ -->
    <h1 class="hc-h1">
      <span class="ln" data-en="Websites and automation">Svetainės ir automatizacijos,</span>
      <span class="ln" data-en="that work for you.">kurios dirba už Jus.</span>
    </h1>
    <p class="h-sub" data-en="A website that brings in enquiries, and automation that handles bookings, customer emails and documents. I build both myself.">Svetainė, kuri atneša užklausų, ir automatizacijos, kurios sutvarko registracijas, laiškus klientams ir dokumentus. Abu kuriu pats.</p>"""

GLOBE = svg('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>')
GEAR = svg('<path d="M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>')


def door(href, ico, col, k, p, m):
    return (f'<a class="door" href="{href}"><span class="door-ico" style="--c:{col[0]};--s:{col[1]}">{ico}</span>'
            f'<span class="door-txt"><span class="door-k" data-en="{k[1]}">{k[0]}</span>'
            f'<span class="door-p" data-en="{p[1]}">{p[0]}</span><span class="door-m" data-en="{m[1]}">{m[0]}</span></span>'
            f'<span class="door-go" aria-hidden="true">{ARROW}</span></a>')


DOORS = f"""<section class="doors" id="kryptys" aria-label="Ką darau">
  <div class="wrap">
    <div class="doors-in">
      {door("/paslaugos", GLOBE, ("#ffe1c9", "#b4521c"), ("Svetainės", "Websites"),
            ("Svetainės ir el. parduotuvės, kurios atneša užklausų. Pirmą variantą pamatote nemokamai.", "Websites and online shops that bring in enquiries. You see the first concept for free."),
            ("nuo 500 € · paslaugos ir kainos", "from €500 · services and pricing"))}
      {door("/automatizacijos", GEAR, ("#dcefe2", "#2f7a4f"), ("Automatizacijos", "Automation"),
            ("Registracijos, laiškai klientams ir dokumentai, kuriuos tvarko sistema, o ne Jūs.", "Bookings, customer emails and documents handled by the system, not by you."),
            ("nemokamas bandymas · demo", "free trial · demo"))}
    </div>
  </div>
</section>
"""


def acard(media, tag, demo, h, p, link):
    href, lt, en, ext = link
    a = (f'<a class="acard-l" href="{href}" target="_blank" rel="noopener"><span data-en="{en}">{lt}</span>{NE}</a>' if ext else
         f'<a class="acard-l" href="{href}"><span data-en="{en}">{lt}</span>{ARROW}</a>')
    return f"""<article class="acard">
        <div class="acard-m">{media}</div>
        <div class="acard-b">
          <p class="ac-lab"><span class="ac-tag{" is-demo" if demo else ""}" data-en="{tag[1]}">{tag[0]}</span></p>
          <h3 data-en="{h[1]}">{h[0]}</h3>
          <p data-en="{p[1]}">{p[0]}</p>
          {a}
        </div>
      </article>"""


MINI_DOC = ('<div class="mdoc" aria-hidden="true"><div class="dx-files"><div class="dfile"><b>PDF</b><span data-en="Invoice">Sąskaita</span></div>'
            '<div class="dfile"><b>PDF</b><span data-en="Order">Užsakymas</span></div></div>'
            f'<div class="dx-arr">{ARROW}</div><div class="sheet"><div class="sh-top">Excel</div>'
            + "".join(f'<div class="sh-row"><span><i style="width:{w}%"></i></span><span><i></i></span></div>' for w in (80, 62, 74)) + "</div></div>")

AUTOS = f"""<section class="autos" id="automatizacijos">
  <div class="wrap">
    <div class="sec-top">
      <h2 class="h2 fade" data-en="Automation: what it looks like.">Automatizacijos: kaip tai atrodo.</h2>
      <a class="more-link" href="/automatizacijos" data-en="All automation →">Visos automatizacijos →</a>
    </div>
    <p class="h-note fade" data-en="What repeats every day is done by the system: bookings, emails, documents.">Tai, kas kartojasi kasdien, daro sistema: registracijos, laiškai, dokumentai.</p>
    <div class="agrid fade">
      {acard('<img src="darbai/auto-asistentas.jpg" alt="AI asistento demo: pokalbis su klientu ir registracija savininko skydelyje" width="1000" height="422" loading="lazy">',
             ("gyvas demo", "live demo"), True, ("AI registracijos asistentas", "AI booking assistant"),
             ("Atsako klientams bet kuriuo metu ir užrašo juos į laiką. Registracija iškart matosi savininkui.", "Answers customers at any time and books them in. The owner sees the booking straight away."),
             ("https://karyloautomationdemo.vercel.app", "Išbandyti demo", "Try the demo", True))}
      {acard(A.mock_panel(), ("demo", "demo"), True, ("Valdymo skydelis", "Admin panel"),
             ("Kainas, tekstus ir nuotraukas verslas keičia pats – be programuotojo.", "The business changes prices, copy and photos itself – no developer needed."),
             ("/automatizacijos#pavyzdziai", "Kaip tai atrodo", "What it looks like", False))}
      {acard(MINI_DOC, ("galimybė", "capability"), True, ("Dokumentai į Excel", "Documents into Excel"),
             ("AI perskaito PDF ir sąskaitas, o reikalingi duomenys sugula į Jūsų Excel šabloną.", "AI reads PDFs and invoices, and the data you need lands in your own Excel template."),
             ("/automatizacijos#ka-automatizuoju", "Ką dar automatizuoju", "What else I automate", False))}
    </div>
  </div>
</section>
"""

PB = (f'<a class="pb" href="/automatizacijos#kainos"><i>{GEAR}</i><span data-en="Automation pricing">Automatizacijų kainos</span>{ARROW}</a>\n      ')

CSS = "\n".join(l for l in A.CSS.splitlines() if l.startswith((".ac-lab", ".ac-tag", ".dfile", ".dx-arr", ".sheet", ".sh-", ".mock", ".pnl", ".pfld"))) + """
.h-sub{max-width:640px;margin:-8px auto 30px;font-size:18px;line-height:1.6;color:var(--ink-2)}
/* ── dvi kryptys po hero ── */
.doors{padding:0 0 56px;background:#fff}
.doors-in{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:1112px;margin:0 auto}
.door{display:grid;grid-template-columns:auto 1fr auto;gap:20px;align-items:center;padding:28px 26px 28px 24px;border-radius:28px;background:#fff;border:1px solid rgba(17,17,17,.1);box-shadow:0 24px 48px -40px rgba(60,40,20,.45);transition:border-color var(--duration-quick) ease,transform var(--duration-fast) var(--ease)}
.door:hover{border-color:var(--ink);transform:translateY(-2px)}
.door-ico{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:var(--c);color:var(--s);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.7)}
.door-ico svg{width:24px;height:24px;stroke-width:1.7}
.door-k{display:block;font-family:var(--serif);font-weight:750;font-size:clamp(28px,2.6vw,34px);line-height:1.05;letter-spacing:-0.03em}
.door-p{display:block;margin-top:8px;font-size:15.5px;line-height:1.55;color:var(--ink-2)}
.door-m{display:block;margin-top:12px;font-size:13.5px;font-weight:600;color:var(--accent-ink)}
.door-go{width:44px;height:44px;flex:none;border-radius:50%;display:grid;place-items:center;box-shadow:0 0 0 1px var(--line);transition:transform var(--duration-fast) var(--ease),background var(--duration-quick) ease,color var(--duration-quick) ease}
.door-go svg{width:18px;height:18px;stroke-width:2}
.door:hover .door-go{background:var(--ink);color:#fff;transform:translateX(3px)}
/* ── automatizacijų blokas ── */
.autos{padding:112px 0 0}
.autos .sec-top{padding:0}
.autos .h-note{max-width:620px;margin-top:12px;font-size:17px;line-height:1.6;color:var(--ink-3)}
.agrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:32px}
.acard{display:flex;flex-direction:column;border-radius:24px;overflow:hidden;background:#faf8f4;border:1px solid rgba(17,17,17,.07)}
.acard-m{height:200px;overflow:hidden;background:#f1f1f3;border-bottom:1px solid rgba(17,17,17,.06)}
.acard-m img{width:100%;height:100%;object-fit:cover;object-position:top left}
.acard-b{flex:1;display:flex;flex-direction:column;padding:22px 24px 24px}
.acard h3{margin-top:12px;font-size:19px;font-weight:600;letter-spacing:-0.02em}
.acard-b > p:not(.ac-lab){margin-top:8px;font-size:15px;line-height:1.6;color:#555}
.acard-l{margin-top:auto;padding-top:18px;align-self:flex-start;display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:600}
.acard-l span{border-bottom:1.5px solid var(--line-2);padding-bottom:2px;transition:border-color var(--duration-quick) ease}
.acard-l:hover span{border-color:var(--ink)}
.acard-l svg{width:15px;height:15px;stroke-width:2}
.mdoc{height:100%;display:grid;grid-template-columns:auto 26px 1fr;align-items:center;gap:10px;padding:20px;background:#fff}
.mdoc .dx-files{display:grid;gap:8px}
.mdoc .dfile{height:44px;font-size:12.5px}
.mdoc .sh-row{grid-template-columns:1.4fr 1fr}
.acard-m .mock{height:100%;border-radius:0;box-shadow:none}
.acard-m .pnl{min-height:0;grid-template-columns:104px 1fr}
.acard-m .pnl-side{border-radius:0;padding:14px 8px}
.acard-m .pnl-side span{height:28px;font-size:12.5px;padding:0 10px}
.acard-m .pnl-main{padding:14px 16px}
.acard-m .pfld{margin-top:8px}
.acard-m .pfld div{height:30px}
.acard-m .pnl-ver{display:none}
@media(max-width:980px){.doors-in{grid-template-columns:1fr}.agrid{grid-template-columns:1fr;max-width:560px;margin-left:auto;margin-right:auto}}
@media(max-width:640px){
  .h-sub{font-size:16.5px;margin-top:-10px}
  .doors{padding-bottom:40px}
  .door{grid-template-columns:auto 1fr;padding:22px 18px;gap:16px;border-radius:24px}
  .door-ico{width:48px;height:48px;border-radius:14px;align-self:start}
  .door-go{display:none}
  .autos{padding-top:72px}
  .autos .sec-top{flex-direction:column;align-items:flex-start;gap:6px}
}
"""


def build():
    h = open(SRC, encoding="utf-8").read()
    h = re.sub(r'    <!-- H1 alternatyvos.*?</h1>', lambda m: "    " + H1.strip(), h, count=1, flags=re.S)
    assert "kurios dirba už Jus" in h
    h = rep(h, '<section class="clients" id="klientai">', DOORS + '<section class="clients" id="klientai">')  # sekcija išimama žemiau
    h = rep(h, '<section class="talk" id="kontaktai">', AUTOS + '<section class="talk" id="kontaktai">')
    h = rep(h, '<a class="pb" href="/analize">', PB + '<a class="pb" href="/analize">')
    h = rep(h, '<a href="/paslaugos" data-en="Services">Paslaugos</a>',
            '<a href="/paslaugos" data-en="Services">Paslaugos</a><a href="/automatizacijos" data-en="Automation">Automatizacijos</a>')
    h = rep(h, '<a class="m-link" href="/paslaugos" data-en="services">paslaugos</a>',
            '<a class="m-link" href="/paslaugos" data-en="services">paslaugos</a>\n  <a class="m-link" href="/automatizacijos" data-en="automation">automatizacijos</a>')
    h = rep(h, '          <a href="/paslaugos" data-en="services">paslaugos</a>',
            '          <a href="/paslaugos" data-en="services">paslaugos</a>\n          <a href="/automatizacijos" data-en="automation">automatizacijos</a>')
    h = rep(h, A.CHIP_OLD, A.CHIP_NEW)
    # Igno sprendimas 10-31 (kaip orveo.lt): tituliniame JOKIŲ tikrų klientų – be „Klientų svetainės, gyvai“ ir „Tikri klientai, tikri faktai“
    h, n1 = re.subn(r'<section class="clients" id="klientai">.*?</section>\n', "", h, count=1, flags=re.S)
    h, n2 = re.subn(r'<!-- ═══ ATSILIEPIMAI.*?<section class="proof" id="atvejai">.*?</section>\n', "", h, count=1, flags=re.S)
    assert n1 == n2 == 1
    # JS blokai 1–2 be savo sekcijų mestų klaidą ir sustabdytų procesą/formą – apgaubiami sąlyga
    h = rep(h, "  /* 1. Klientų svetainės:", "  if(document.getElementById('ccard')){\n  /* 1. Klientų svetainės:")
    h = rep(h, "  /* 2. Atsiliepimai + atvejai", "  }\n  if(document.getElementById('csCard')){\n  /* 2. Atsiliepimai + atvejai")
    h = rep(h, "  /* 3. Proceso žingsniai", "  }\n  /* 3. Proceso žingsniai")

    h = rep(h, '<meta name="description" content="Svetainių kūrimas smulkiam verslui Lietuvoje nuo 500 €. Dizainas, tekstai ir SEO pagrindai įskaičiuoti, kaina sutariama prieš pradedant.">',
            '<meta name="description" content="Svetainių kūrimas nuo 500 € ir verslo procesų automatizavimas: registracijos, laiškai klientams, dokumentai. Kaina sutariama prieš pradedant.">')
    h = h.replace("Svetainių kūrimas smulkiam verslui Lietuvoje nuo 500 €", "Svetainių kūrimas ir verslo automatizacijos nuo 500 €")  # og/twitter — be „smulkiam" (Ignas 10-31)
    i = h.index("</style>")
    h = h[:i] + "\n/* ── titulinis + automatizacijos (2026-10-31) ── */\n" + CSS + h[i:]
    h = h.replace('src="darbai/', 'src="/darbai/')
    vis = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", "", h, flags=re.S)
    d0 = h.index('<section class="doors"')
    auto = h[d0:h.index('</section>', d0)] +h[h.index('<section class="autos"'):h.index('<section class="talk"')]
    for bad in ("Keturra", "keturra", "kadastr", "Kadastr", "tikras klientas", "tikras projektas", "tikri pavyzd"):
        assert bad not in auto, bad  # naujose dalyse – jokių tikrų klientų/projektų (Igno sprendimas 10-31)
    for bad in ("Smart Wash", "Audri", "nrg-isvestys", "Keturra", "keturraciupramogos", "Šiaurės", "siauresservisas", "veroloda", "Ričard", "ricardosvara",
                "DNL", "dnlauto", "Irmant", "prisilietim", "gydanciu", "tikras klientas", "Tikri klientai"):
        assert bad not in vis, bad
    h = A.preview(h)
    open(OUT, "w", encoding="utf-8", newline=chr(10)).write(h)
    print(OUT, len(h))


if __name__ == "__main__":
    build()
