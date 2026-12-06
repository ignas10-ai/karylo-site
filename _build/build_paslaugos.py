"""/paslaugos (naujas, nes v15 meniu turi „Paslaugos“): titulinio hero + patvirtintos v15 sekcijos (kas įskaičiuota,
procesas ir kainos, sritys, DUK, patikra). Naujo teksto – tik hero. Paleisti: python -I -X utf8 build_paslaugos.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome15 as K
from base import ICO
from sec_b import included, process
from sec_c import faq, check

URL = "https://karylo.lt/paslaugos"
TITLE = "Paslaugos: svetainių ir el. parduotuvių kūrimas | Karylo"
DESC = "Svetainių kūrimas nuo 500 € ir el. parduotuvės nuo 1 500 €: dizainas, tekstai, SEO pagrindai, domenas ir hostingas. Kaina sutariama prieš pradedant."
EN_T = "Services: websites and online shops | Karylo"
EN_D = "Websites from €500 and online shops from €1,500: design, copy, SEO basics, domain and hosting. Price agreed before we start."
OG = "https://karylo.lt/karylo_og_1200x630.png"
LD = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Pradžia", "item": "https://karylo.lt/"},
    {"@type": "ListItem", "position": 2, "name": "Paslaugos", "item": URL}]}
CSS = """
.svc .hc-h1{margin:28px auto 22px}
.svc-lead{max-width:640px;margin:0 auto;font-size:18.5px;line-height:1.6;color:var(--ink-2)}
#duk{padding-top:104px}
.svc-acts{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin-top:32px}
@media(max-width:560px){.svc-lead{font-size:17px}.svc-acts .btn{width:100%}}
"""


def hero():
    return f"""<section class="hero svc" id="pradzia">
  <div class="glow" aria-hidden="true"></div>
  <div class="wrap">
    <p class="avail"><i class="pulse" aria-hidden="true"></i><span data-en="Websites and online shops · all of Lithuania">Svetainės ir el. parduotuvės · visa Lietuva</span></p>
    <h1 class="hc-h1">
      <span class="ln" data-en="Websites and online shops">Svetainės ir el. parduotuvės</span>
      <span class="ln" data-en="for your business.">Jūsų verslui.</span>
    </h1>
    <p class="svc-lead" data-en="Design, copy, SEO basics and the technical side in one place. The price is agreed before we start, and you see the first concept for free.">Dizainas, tekstai, SEO pagrindai ir techninė pusė – vienoje vietoje. Kaina sutariama prieš pradedant, o pirmą variantą pamatote nemokamai.</p>
    <div class="svc-acts">
      <a href="#" data-quote-open class="btn btn-grad">{ICO["cal"]}<span data-en="Get a first concept">Gauti pirmą variantą</span></a>
      <a href="/darbai" class="btn btn-dark"><span data-en="See the work">Peržiūrėti darbus</span></a>
    </div>
  </div>
</section>
"""


def build():
    meta = f"""<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{OG}">
<meta property="og:locale" content="lt_LT">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG}">
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">
{json.dumps(LD, ensure_ascii=False, indent=2)}
</script>"""
    body = "".join([hero(), included(), process(), faq(), check()])
    html = "".join([K.head(meta, CSS), K.nav("/paslaugos"), K.mobile_menu("paslaugos"), '<main id="turinys">\n', body, "</main>\n\n",
                    K.tail(EN_T, EN_D), K.AN_JS_HOME(), "</body>\n</html>\n"])
    for x in (" Mėnesinė priežiūra (domenas + atnaujinimai) yra atskiras papildymas nuo 19 €/mėn.", " Monthly care (domain + updates) is a separate add-on from €19/mo."):
        html = html.replace(x, "")
    html = K.absolutize(html)
    K.check(html, "/paslaugos")
    open(os.path.join(K.SITE_DIR, "paslaugos.html"), "w", encoding="utf-8", newline=chr(10)).write(html)
    print("paslaugos.html", len(html))


if __name__ == "__main__":
    build()
