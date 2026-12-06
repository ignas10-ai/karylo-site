"""Naujų puslapių antra dalis: pavyzdžiai, kainos, DUK, kontaktai, meta + JSON-LD."""
import json
from tpl import a, sp, h2, work, CHK, CAL, TEL, WA, ARR, MAIL, PIN, VID, PLUS, TR

SITE = "https://karylo.lt"
OG = "https://karylo.lt/karylo_og_1200x630.png"


def proof(d):
    p = d["proof"]
    works = [p["main"]] + list(p.get("more") or [])
    assert len(works) == 2, d["path"]
    url, lab = p["btn"]
    return f"""<section class="sec sec-gray fade" id="pavyzdys">
  <div class="wrap">
    <div class="sec-head">
      {h2(p["h2"])}
      <p class="h-note" data-en="{a(p["p"][1])}">{p["p"][0]}</p>
    </div>
    <div class="works-grid works-grid-2">
      {"".join(work(w, True) for w in works)}
    </div>
    <p class="proof-note" style="max-width:760px;margin:28px auto 0;text-align:center;font-size:15px" data-en="{a(p["note"][1])}">{p["note"][0]}</p>
    <div class="works-cta" style="gap:10px;flex-wrap:wrap">
      <a href="{url}" target="_blank" rel="noopener" class="btn btn-dark">{ARR}{sp(lab)}</a>
      <a href="/darbai" class="btn btn-soft"><span data-en="See all work">Pamatyti visus darbus</span></a>
    </div>
  </div>
</section>
"""


def _card(title, chip, rng, desc, li, dark):
    lis = "".join(f"<li>{CHK}{sp(x)}</li>" for x in li)
    btn = "btn-white" if dark else "btn-dark"
    return f"""      <div class="price-card{" dark on-dark" if dark else ""}">
        <div class="pc-top"><h3 data-en="{a(title[1])}">{title[0]}</h3><span class="chip-mini" data-en="{a(chip[1])}">{chip[0]}</span></div>
        <div class="pc-range">{rng}<span class="cur">€</span></div>
        <div class="pc-note" data-en="one-time payment">vienkartinis mokėjimas</div>
        <p class="pc-desc" data-en="{a(desc[1])}">{desc[0]}</p>
        <div class="pc-line"></div>
        <ul class="pc-list">{lis}</ul>
        <div class="pc-btns-1"><a href="#" data-quote-open class="btn {btn}">{CAL}<span data-en="Get a quote">Gauti pasiūlymą</span></a></div>
      </div>"""


def prices(d):
    viz = _card(("Vizitinė svetainė", "One-page site"), ("1 puslapis", "1 page"),
                '<span class="pc-from-in" data-en="from">nuo</span>500', d["viz"], d["viz_li"], False)
    bus = _card(("Verslo svetainė", "Business website"), ("5+ puslapių", "5+ pages"), "800–1&nbsp;500", d["bus"], d["bus_li"], True)
    return f"""<section class="sec fade" id="kaina">
  <div class="wrap">
    <div class="sec-head">
      {h2(d["price_h2"])}
      <p class="h-note" data-en="{a(d["price_note"][1])}">{d["price_note"][0]}</p>
    </div>
    <div class="price-grid-2">
{viz}
{bus}
    </div>
    <div class="price-strip">
      <span class="ic">{TR}</span>
      <span data-en="An online shop is €1,500–2,500. The first concept is free; the deposit is half the price and only after you approve the design, the rest after launch.">El. parduotuvė – 1&nbsp;500–2&nbsp;500 €. Pirmas variantas nemokamas; avansas – pusė sumos ir tik patvirtinus dizainą, likutis – po paleidimo.</span>
      <a class="lnk" href="/kainos" data-en="Full price list →">Visos kainos →</a>
    </div>
  </div>
</section>
"""


def faq(d):
    items = []
    for q, ans in d["faq"]:
        items.append(f"""        <div class="faq-item">
          <button class="faq-q" aria-expanded="false">
            <span data-en="{a(q[1])}">{q[0]}</span>
            <span class="faq-icon">{PLUS}</span>
          </button>
          <div class="faq-a"><div class="faq-a-inner" data-en="{a(ans[1])}">{ans[0]}</div></div>
        </div>""")
    return f"""<section class="sec sec-gray fade" id="duk">
  <div class="wrap">
    <div class="faq-grid">
      <div class="faq-left">
        {h2(d["faq_h2"])}
        <p data-en="Still have questions? Write to me – I answer myself.">Liko klausimų? Parašykite – atsakau pats.</p>
        <a href="https://wa.me/37060925279" target="_blank" rel="noopener" class="btn btn-white">{WA}<span data-en="Write a message">Rašyti žinutę</span></a>
      </div>
      <div class="faq-list">
{chr(10).join(items)}
      </div>
    </div>
  </div>
</section>
"""


def contact(d):
    return f"""<section class="sec fade" id="kontaktai">
  <div class="wrap">
    <div class="contact-grid">
      <div>
        {h2(d["cta_h2"])}
        <p data-en="{a(d["cta_p"][1])}">{d["cta_p"][0]}</p>
        <div style="display:flex;gap:10px;flex-wrap:wrap">
          <a href="tel:+37060925279" class="btn btn-dark">{TEL}<span>+370 609 25279</span></a>
          <a href="#" data-quote-open class="btn btn-soft">{CAL}<span data-en="Fill in the quote form">Užpildyti pasiūlymo formą</span></a>
        </div>
      </div>
      <div class="contact-card">
        <a class="contact-row" href="tel:+37060925279"><span class="ic">{TEL}</span><span><span class="lab" data-en="phone">Telefonas</span><span class="val">+370 609 25279</span></span></a>
        <a class="contact-row" href="https://wa.me/37060925279" target="_blank" rel="noopener"><span class="ic">{WA}</span><span><span class="lab">WhatsApp</span><span class="val" data-en="Message me →">Rašykite žinutę →</span></span></a>
        <a class="contact-row" href="mailto:info@karylo.lt"><span class="ic">{MAIL}</span><span><span class="lab" data-en="email">El. paštas</span><span class="val">info@karylo.lt</span></span></a>
        <div class="contact-row"><span class="ic">{VID}</span><span><span class="lab" data-en="consultation">Konsultacija</span><span class="val" data-en="By phone or video call">Telefonu arba video skambučiu</span></span></div>
        <div class="contact-row"><span class="ic">{PIN}</span><span><span class="lab" data-en="area">Aptarnaujama</span><span class="val" data-en="{a(d["area"][1])}">{d["area"][0]}</span></span></div>
      </div>
    </div>
  </div>
</section>
"""


def meta(d):
    url = SITE + d["path"]
    area = ({"@type": "City", "name": d["city"], "address": {"@type": "PostalAddress", "addressLocality": d["city"], "addressCountry": "LT"}}
            if d.get("city") else {"@type": "Country", "name": "Lietuva"})

    def off(n, lo, hi):
        ps = {"@type": "PriceSpecification", "priceCurrency": "EUR", "minPrice": lo}
        if hi:
            ps["maxPrice"] = hi
        return {"@type": "Offer", "name": n, "url": url, "priceSpecification": ps}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": d["ld_name"], "serviceType": "Svetainių kūrimas", "url": url,
           "description": d["ld_desc"], "areaServed": area, "audience": {"@type": "BusinessAudience", "name": d["audience"]},
           "provider": {"@type": "ProfessionalService", "name": "Karylo", "url": SITE + "/", "image": OG, "telephone": "+37060925279",
                        "email": "info@karylo.lt", "priceRange": "€€", "areaServed": {"@type": "Country", "name": "Lietuva"}},
           "offers": [off("Vizitinė svetainė", 500, None), off("Verslo svetainė", 800, 1500), off("El. parduotuvė", 1500, 2500)]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Pradžia", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Paslaugos", "item": SITE + "/paslaugos"},
        {"@type": "ListItem", "position": 3, "name": d["ld_name"], "item": url}]}

    def ld(o):
        return '<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False, indent=2) + "\n</script>\n"
    faqph = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": []}  # reskin() užpildo iš matomo DUK
    return f"""<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{d["title"]}</title>
<meta name="description" content="{a(d["desc"])}">
<meta property="og:title" content="{a(d["title"])}">
<meta property="og:description" content="{a(d["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:locale" content="lt_LT">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{ld(svc)}{ld(crumbs)}{ld(faqph)}"""
