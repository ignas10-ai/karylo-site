"""Titulinis karylo.lt (+ /en) iš patvirtinto v15. Paleisti: python -I -X utf8 build_index.py"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome15 as K
from base import B
from sec_a import hero, clients
from sec_b import proof, included, process
from sec_c import talk, faq, check

TITLE = "Karylo · Svetainių kūrimas verslui nuo 500 €"
DESC = "Svetainių kūrimas smulkiam verslui Lietuvoje nuo 500 €. Dizainas, tekstai ir SEO pagrindai įskaičiuoti, kaina sutariama prieš pradedant."
EN_T = "Karylo · Websites for small business from €500"
EN_D = "Websites for small businesses in Lithuania from €500. Design, copy and SEO basics included, price agreed before we start."
OG = "https://karylo.lt/karylo_og_1200x630.png"
# Igno sprendimas (v15d): priežiūros/mėnesinio plano tituliniame nesiūlom – sakiniai išmetami ir iš DUK, ir iš FAQ schema
DROP = (" Mėnesinė priežiūra (domenas + atnaujinimai) yra atskiras papildymas nuo 19 €/mėn.",
        " Monthly care (domain + updates) is a separate add-on from €19/mo.", " Galimas ir mėnesinis planas nuo 60 €/mėn.")


def jsonld():
    ld = B.JSONLD.replace("Pirmas svetainės variantas per 48 valandas, aiškus procesas ir greitas paleidimas.",
                          "Dizainas, tekstai ir SEO pagrindai įskaičiuoti, kaina sutariama prieš pradedant.")
    for x in DROP:
        ld = ld.replace(x, "")
    assert "variantas per 48" not in ld and "60 €" not in ld and "19 €" not in ld
    return ld


def meta(lang):
    en = lang == "en"
    t, d = (EN_T, EN_D) if en else (TITLE, DESC)
    url = "https://karylo.lt/en" if en else "https://karylo.lt/"
    return f"""<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:locale" content="{"en_GB" if en else "lt_LT"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="lt" href="https://karylo.lt/">
<link rel="alternate" hreflang="en" href="https://karylo.lt/en">
<link rel="alternate" hreflang="x-default" href="https://karylo.lt/">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{jsonld()}"""


def build(lang):
    body = "".join([hero(), clients(), proof(), included(), process(), talk(), faq(), check()])
    html = "".join([K.head(meta(lang), "", lang), K.nav(home=True), K.mobile_menu("home"),
                    '<main id="turinys">\n', body, "</main>\n\n", K.tail(EN_T, EN_D, home=True), "</body>\n</html>\n"])
    for x in DROP:
        html = html.replace(x, "")
    html = K.absolutize(html)
    if lang == "en":  # LT meta – fiksuota, kad perjungus kalbą /en puslapyje neliktų EN pavadinimo
        old = "lt: { title: document.title,\n        desc: (document.querySelector('meta[name=description]')||{}).content || '' },"
        assert old in html
        html = html.replace(old, "lt: { title: " + json.dumps(TITLE, ensure_ascii=False) + ", desc: " + json.dumps(DESC, ensure_ascii=False) + " },")
    K.check(html, lang)
    name = "index.html" if lang == "lt" else "en.html"
    open(os.path.join(K.SITE_DIR, name), "w", encoding="utf-8", newline=chr(10)).write(html)
    print(name, len(html))


if __name__ == "__main__":
    build("lt"); build("en")
