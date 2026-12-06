"""karylo.lt v15 gyvas karkasas: head / nav / mobilus meniu / footer / skriptai visiems puslapiams.
Dizainas ir funkciniai blokai imami iš patvirtinto v15 (karylo-v9-preview/_v15/v15), čia tik gyvo domeno pataisos:
be noindex, absoliutūs /fonts /darbai keliai, be LinkedIn (URL nepatvirtintas), be preview nuorodų perrašymo,
subpuslapiuose kalbos jungiklis neliečia canonical."""
import os, sys, re, json
V15 = r"C:\Users\User\.claude\projects\EA\projects\karylo-v9-preview\_v15\v15"
sys.path.insert(0, V15)
import base  # noqa: E402
from base import B, CANON_JS  # noqa: E402
from chrome import FONTS, mobile_menu as _mm  # noqa: E402  (v14)
from css_a import CSS_A  # noqa: E402
from css_b import CSS_B  # noqa: E402
from css_c import CSS_C  # noqa: E402
from css_d import CSS_D  # noqa: E402
from js import JS  # noqa: E402

SITE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FROZEN = os.path.join(SITE_DIR, "archives", "pre-v15-2026-10-25")
CSS_V15 = CSS_A + CSS_B + CSS_C + CSS_D
GFONT = "https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;500;600;700&display=swap"
FONT_LINKS = ('<link rel="preload" href="/fonts/fraunces-144pt-soft-bold.woff2" as="font" type="font/woff2" crossorigin>\n'
              '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
              f'<link href="{GFONT}" rel="stylesheet">\n')
LINKEDIN_TODO = "<!-- TODO: LinkedIn pill'as – įdėti, kai bus patvirtintas tikras Karylo LinkedIn URL -->"
FB = "https://www.facebook.com/karylo.lt"
FB_OLD = "https://www.facebook.com/people/Karylolt/61590727097041/"
base.PREVIEW = {}  # ponytail: tail_blocks skaito modulio globalą kvietimo metu
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
import new_pages as NP  # noqa: E402  nauji miestų/sričių puslapiai (2026-10-25)
if NP.NICHE_PILLS[0] not in base.FIELDS:  # titulinio „Svetainės pagal Jūsų veiklą“ ir „Taip pat pagal miestą“
    base.FIELDS.extend(NP.NICHE_PILLS)
    base.CITIES.insert(0, NP.CITY_PILLS[0])
    base.CITIES.extend(NP.CITY_PILLS[1:])


def foot_links(t0):
    """footer .f-index: nauji sričių ir miestų puslapiai"""
    a = '<a href="/svetaines-pramogu-verslams" data-en="leisure and rentals">pramogų verslams</a>'
    k = '<a href="/svetainiu-kurimas-kaune" data-en="in Kaunas">Kaune</a>'
    kl = '<a href="/svetainiu-kurimas-klaipedoje" data-en="in Klaipėda">Klaipėdoje</a>'
    assert a in t0 and k in t0 and kl in t0
    ln = lambda x: f'\n          <a href="{x[0]}" data-en="{x[2]}">{x[1]}</a>'
    t0 = t0.replace(a, a + "".join(ln(x) for x in NP.NICHES), 1)
    t0 = t0.replace(k, ln(NP.CITIES[0]).strip() + "\n          " + k, 1)
    return t0.replace(kl, kl + "".join(ln(x) for x in NP.CITIES[1:] + NP.ABROAD), 1)


def absolutize(html):
    """darbai/… ir fonts/… -> /darbai/…, /fonts/… (kad veiktų ir /blogas/<slug> puslapiuose)."""
    html = re.sub(r"""(["'(])(darbai|fonts)/""", r"\1/\2/", html)
    # cleanUrls (vercel.json): vidinės nuorodos ir canonical be .html
    html = re.sub(r'((?:href|content)="(?:https://karylo\.lt)?/[a-z0-9/-]+)\.html"', r'\1"', html)
    return html


def nav(active=None, home=False):
    h = base.nav()
    if not home:
        h = h.replace('href="#patikra"', 'href="/#patikra"')
    if active:
        h = h.replace(f'<a href="{active}" data-en', f'<a href="{active}" class="is-active" aria-current="page" data-en', 1)
    return h


def mobile_menu(key):
    return _mm(key)


FOOT_MORE = """<div class="f-col">
        <span class="f-col-t" data-en="karylo">karylo</span>
        <div class="f-col-l">
          <a href="/darbai" data-en="work">darbai</a>
          <a href="/paslaugos" data-en="services">paslaugos</a>
          <a href="/kainos" data-en="pricing">kainos</a>
          <a href="/atvejo-studijos" data-en="case studies">atvejų studijos</a>
          <a href="/blogas" data-en="blog">blogas</a>
          <a href="/analize" data-en="free website analysis">nemokama svetainės analizė</a>
          <a href="/privatumo-politika" data-en="privacy policy">privatumo politika</a>
        </div>
      </div>
    </nav>"""


def tail(en_title, en_desc, home=False):
    t = base.tail_blocks(en_title, en_desc)
    # footer: LinkedIn – tik TODO; „Karylo“ stulpelis (blogas, atvejai, privatumas) šalia sričių ir miestų
    t[0] = re.sub(r'\s*<!-- TODO: patikslinti Karylo LinkedIn URL -->\s*<a class="fp" href="https://www.linkedin.com/company/karylo".*?</a>',
                  "\n    " + LINKEDIN_TODO, t[0], count=1, flags=re.S)
    t[0] = t[0].replace(FB_OLD, FB)  # v15 base.py dar turi seną FB adresą (gyvame – facebook.com/karylo.lt)
    assert "linkedin.com" not in t[0] and FB in t[0]
    i = t[0].index("</nav>", t[0].index('id="fDrawer"'))
    t[0] = t[0][:i] + FOOT_MORE + t[0][i + len("</nav>"):]
    t[0] = foot_links(t[0])
    # be apvalaus WhatsApp FAB (Igno sprendimas v15), „Klausk“ didžiąja
    fab = t[1].index("<!-- WHATSAPP FAB -->")
    t[1] = t[1][:fab] + t[1][t[1].index("</a>", fab) + 4:]
    t[2] = t[2].replace('data-en="ask">klausk<', 'data-en="Ask">Klausk<')
    MP = " Yra ir mėnesinis planas be avanso (nuo 60&nbsp;€/mėn)."  # Igno sprendimas: mėnesinio plano nesiūlom
    assert MP in t[2]
    t[2] = t[2].replace(MP, "")
    if not home:  # subpuslapio canonical lieka jo paties
        assert CANON_JS in t[4]
        t[4] = t[4].replace(CANON_JS, "/* canonical lieka puslapio */")
    # preview nuorodų perrašymas gyvame nereikalingas
    t[5] = re.sub(r"/\* preview \(ne karylo\.lt\).*?\}\)\(\);\n", "", t[5], count=1, flags=re.S)
    assert "KARYLO_BASE = " not in t[5]
    t[5] = t[5].replace("f.addEventListener('submit',", "f && f.addEventListener('submit',")
    js = JS
    if not home:
        t[6] = ""  # hero analizatorius tik tituliniame
        js = js.replace("  /* 2. Atsiliepimai", "  if(document.getElementById('csCard')){\n  /* 2. Atsiliepimai", 1)
        js = js.replace("  /* 3. Proceso", "  }\n  /* 3. Proceso", 1)
        js = js.replace("  /* 5. Forma", "  if(document.getElementById('leadForm')){\n  /* 5. Forma", 1)
        js = js.replace("  /* 6. Footer", "  }\n  /* 6. Footer", 1)
    return "".join(t) + js


# Vercel Web Analytics: anonimiška, be slapukų. Įvykiai (window.va): užklausos modalas, analizatorius, telefonas, WhatsApp.
# Custom events Vercel rodo tik Pro plane; Hobby plane jie ignoruojami, puslapių peržiūros skaičiuojamos.
ANALYTICS = """<script>
window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
(function(){
  function t(n, d){ try { window.va('event', { name: n, data: d || {} }); } catch(e){} }
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a,button'); if(!a) return;
    var h = a.getAttribute('href') || '', p = location.pathname;
    if (a.hasAttribute('data-quote-open')) t('Quote modal open', { page: p });
    else if (h.indexOf('tel:') === 0) t('Phone click', { page: p });
    else if (h.indexOf('wa.me') > -1) t('WhatsApp click', { page: p });
  }, true);
  document.addEventListener('submit', function(e){
    var id = e.target && e.target.id;
    if (id === 'heroAn' || id === 'anForm') t('Analyzer submit', { page: location.pathname });
  }, true);
})();
</script>
<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","z6nrrdi0j2");clarity("consentv2",{ad_Storage:"denied",analytics_Storage:"denied"});</script>
<script defer src="/_vercel/insights/script.js"></script>
"""


def head(meta_block, css, lang="lt"):
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
{meta_block.strip()}
{FONT_LINKS}<style>{B_FUNC_CSS()}
{B.QUOTE_CSS}
{CSS_V15}
{css}</style>
{B.HEAD_JS}{ANALYTICS}</head>
<body>

<a class="skip-link" href="#turinys" data-en="Skip to content">Pereiti prie turinio</a>
"""


def B_FUNC_CSS():
    from v12_data import FUNC_CSS
    return FUNC_CSS


BANNED = [r"\b60(\s|&nbsp;)?€", r"\b19(\s|&nbsp;)?€", r"\b19\s?€", r"€\s?19\b", r"\b60\s?€\s?/\s?mėn", r"\b60€", r"€60",  r'<meta[^>]*name="robots"[^>]*noindex', "linkedin.com", "Lorem", "Your Company"]


def check(html, name):
    head_part = html[:html.index("</head>")]
    for b in BANNED:
        assert not re.search(b, html), (name, b)
    t = re.search(r"<title>(.*?)</title>", head_part).group(1)
    d = re.search(r'<meta name="description" content="([^"]*)"', head_part).group(1)
    assert "48" not in t and "48" not in d, (name, t, d)
    assert html.count("<main") == 1 and 'rel="canonical"' in head_part, name


def AN_JS_HOME():
    """telefono patikros forma (#heroAn) -> /analize?url=… (ta pati, kaip tituliniame)"""
    return B.AN_JS
