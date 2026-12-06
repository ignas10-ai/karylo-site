"""Nauji miestų ir sričių SEO puslapiai (2026-10-25). Turinys – cities_*.py / niches_*.py, maketas – tpl.py / tpl2.py,
v15 apvalkalas – bendras ../reskin.py (tas pats kelias kaip esamiems miestų/sričių puslapiams).
Paleisti: python -I -X utf8 build.py   (po to – ../reskin.py, ../build_index.py, ../build_paslaugos.py, ../blog/build.py, kad footeris visur sutaptų)"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import chrome15 as K  # noqa: E402
import new_pages as NP  # noqa: E402
from reskin import reskin  # noqa: E402
from tpl import hero, problems, needs  # noqa: E402
from tpl2 import proof, prices, faq, contact, meta  # noqa: E402
from cities_a import VILNIUS  # noqa: E402
from cities_a2 import PANEVEZYS  # noqa: E402
from cities_b import KEDAINIAI  # noqa: E402
from cities_b2 import ALYTUS  # noqa: E402
from cities_b3 import MARIJAMPOLE  # noqa: E402
from niches_a import KIRPYKLOS  # noqa: E402
from niches_a2 import ODONTOLOGIJA  # noqa: E402
from niches_a3 import BUHALTERIJA  # noqa: E402
from niches_b import VALYMAS  # noqa: E402
from niches_b2 import RESTORANAI  # noqa: E402

PAGES = [VILNIUS, PANEVEZYS, KEDAINIAI, ALYTUS, MARIJAMPOLE, KIRPYKLOS, ODONTOLOGIJA, BUHALTERIJA, VALYMAS, RESTORANAI]
TPL = open(os.path.join(K.FROZEN, "svetainiu-kurimas-kaune.html"), encoding="utf-8").read()  # tik karkasas (CSS, skriptai)
assert {p["path"] for p in PAGES} == {x[0] for x in NP.CITIES + NP.NICHES}
BANNED_TXT = ["48 val", "48 h", "60 €", "19 €", "mėnesinis planas", "biurą turime", "mūsų biure", "atsiliepim", "klientų skaičius"]


def old_page(d):
    i, j = TPL.index('<meta name="viewport"'), TPL.index('<link rel="preconnect"')
    m0, m1 = TPL.index('<main id="turinys">'), TPL.index("</main>")
    en = "<!-- en: { title: " + json.dumps(d["en_title"], ensure_ascii=False) + ", desc: " + json.dumps(d["en_desc"], ensure_ascii=False) + " } -->\n"
    body = "".join([hero(d), problems(d), needs(d), proof(d), prices(d), faq(d), contact(d)])
    body = NP.insert_rel(body, d["rel"], ("Daugiau šia tema", "More on this"))
    head = TPL[:i] + en
    return head + meta(d) + TPL[j:m0] + '<main id="turinys">\n' + body + TPL[m1:]


def check_page(d, html):
    main = html[html.index("<main"):html.index("</main>")]
    vis = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", main, flags=re.S)
    for b in BANNED_TXT:
        if b == "atsiliepim":  # leidžiama tik „Google atsiliepimai“ kaip svetainės dalis, ne išgalvoti skaičiai
            assert not re.search(r"\d+\s*(atsiliepim|įvertinim)", vis), d["path"]
            continue
        assert b not in vis, (d["path"], b)
    assert '"@type": "FAQPage"' in html and html.count('"@type": "Question"') == len(d["faq"]), d["path"]
    assert 4 <= len(d["faq"]) <= 6 and len(d["title"]) <= 65 and len(d["desc"]) <= 170, (d["path"], len(d["title"]), len(d["desc"]))
    assert f'<link rel="canonical" href="https://karylo.lt{d["path"]}">' in html
    assert "/_vercel/insights/script.js" in html
    # vidinės nuorodos be .html
    assert not re.search(r'href="/[^"]*\.html"', html), d["path"]


def sitemap():
    p = os.path.join(K.SITE_DIR, "sitemap.xml")
    sm = open(p, encoding="utf-8").read()
    add = "".join(f"  <url>\n    <loc>https://karylo.lt{d['path']}</loc>\n    <lastmod>2026-10-25</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n"
                  for d in PAGES if f"<loc>https://karylo.lt{d['path']}</loc>" not in sm)
    if add:
        cut = sm.index("  <url>\n    <loc>https://karylo.lt/blogas</loc>")  # blogas – failo gale (perrašo blog/build.py)
        sm = sm[:cut] + add + sm[cut:]
        open(p, "w", encoding="utf-8", newline="\n").write(sm)
    print("sitemap +", add.count("<url>"))


def run():
    for d in PAGES:
        html = reskin(old_page(d), d["path"], "/paslaugos")
        check_page(d, html)
        f = d["path"].strip("/") + ".html"
        open(os.path.join(K.SITE_DIR, f), "w", encoding="utf-8", newline="\n").write(html)
        print(f"{f:48s} {len(html):7d}  faq={len(d['faq'])}  title={len(d['title'])} desc={len(d['desc'])}")
    sitemap()


if __name__ == "__main__":
    run()
