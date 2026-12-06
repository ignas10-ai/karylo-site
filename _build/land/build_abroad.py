"""Užsienio lietuvių verslo puslapiai (2026-11-01): /svetainiu-kurimas-anglijoje, -airijoje, -norvegijoje, -svedijoje.
Kelias toks pat kaip miestų puslapių, tik po v19 perjungimo:
  1) abroad.py + abroad_tpl.py -> senas maketas -> reskin() -> v15 puslapis į archives/pre-v19/src (site19 fazės 2 šaltinis);
  2) site19.build_phase2 (--prod) -> v19 puslapis į karylo-site;
  3) vercel.json rewrites + PASLĖPTI (2026-11-01, Igno sprendimas, kaip built.lt Skandinavijos puslapiai):
     gyvuose puslapiuose NĖRA nuorodų į šiuos 4 (footer, 404, apie) – tik jų tarpusavio „Taip pat žiūrėkite“;
     sitemap.xml jų NĖRA – jie atskirame sitemap-lt-abroad-9k2.xml, kuris niekur nenurodytas (nei robots.txt).
     Puslapiai indeksuojami (be noindex). src/index.html #fIndex ir src/sitemap.xml jie lieka – tai tik site19
     įvestis (kad būtų sugeneruoti); site19.footer() ir prod_config() juos išfiltruoja.
Paleisti: python -I -X utf8 build_abroad.py          (kartojamas saugiai – idempotentiška)
          python -I -X utf8 build_abroad.py --hide   (tik 3 žingsnis: nuorodų/sitemap valymas, be generavimo)"""
import os, sys, re, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import chrome15 as K  # noqa: E402
import new_pages as NP  # noqa: E402
from reskin import reskin  # noqa: E402
from tpl2 import a  # noqa: E402
import abroad_tpl as T  # noqa: E402
from abroad import PAGES  # noqa: E402
import importlib.util as _iu  # noqa: E402  („build“ vardu sys.path'e yra ir v14/build.py – kraunam pagal kelią)
_sp = _iu.spec_from_file_location("land_build", os.path.join(HERE, "build.py")); _lb = _iu.module_from_spec(_sp); _sp.loader.exec_module(_lb)
check_page = _lb.check_page

SITE = K.SITE_DIR
SRC = os.path.normpath(os.path.join(SITE, "..", "..", "archives", "pre-v19", "src"))
V19 = os.path.normpath(os.path.join(SITE, "..", "karylo-v9-preview", "_v19"))
TPL = open(os.path.join(K.FROZEN, "svetainiu-kurimas-kaune.html"), encoding="utf-8").read()  # tik karkasas (CSS, skriptai)
assert [p["path"] for p in PAGES] == [x[0] for x in NP.ABROAD]
MARIJ_V15 = '<a href="/svetainiu-kurimas-marijampoleje" data-en="in Marijampolė">Marijampolėje</a>'
MARIJ_V19 = '<a href="/svetainiu-kurimas-marijampoleje" data-en="In Marijampolė">Marijampolėje</a>'
HEAD_OLD, HEAD_NEW = '<span data-en="Cities">Miestai</span>', '<span data-en="Cities and countries">Miestai ir šalys</span>'


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, s):
    open(p, "w", encoding="utf-8", newline="\n").write(s)


def old_page(d):
    i, j = TPL.index('<meta name="viewport"'), TPL.index('<link rel="preconnect"')
    m0, m1 = TPL.index('<main id="turinys">'), TPL.index("</main>")
    en = "<!-- en: { title: " + json.dumps(d["en_title"], ensure_ascii=False) + ", desc: " + json.dumps(d["en_desc"], ensure_ascii=False) + " } -->\n"
    body = T.body(d)
    k = body.index('<section class="sec fade" id="forma">')  # „Taip pat žiūrėkite“ – prieš formą
    body = body[:k] + NP.rel_section(d["rel"]) + chr(10) + body[k:]
    return TPL[:i] + en + T.meta(d) + TPL[j:m0] + '<main id="turinys">\n' + body + TPL[m1:]


HIDDEN_SM = "sitemap-lt-abroad-9k2.xml"  # ponytail: niekur nenurodytas; pateikti Search Console ranka, jei reikės


def sitemap_hide(path_xml, lastmod):
    """iš pagrindinio sitemap.xml išima šalių URL; jie – atskirame HIDDEN_SM (perrašomas kiekvieną kartą)"""
    sm = rd(path_xml)
    sm2 = re.sub(r"\s*<url>\s*<loc>https://karylo\.lt(?:" + "|".join(re.escape(p) for p, _, _ in NP.ABROAD) + r")</loc>.*?</url>", "", sm, flags=re.S)
    if sm2 != sm:
        wr(path_xml, sm2)
    wr(os.path.join(os.path.dirname(path_xml), HIDDEN_SM),
       '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
       + "".join(f"  <url>\n    <loc>https://karylo.lt{p}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n"
                 for p, _, _ in NP.ABROAD) + "</urlset>\n")
    return sm.count("<url>") - sm2.count("<url>")


def sitemap_add(path_xml, lastmod):
    """tik src/sitemap.xml (site19 įvestis), ne gyvam"""
    sm = rd(path_xml)
    add = "".join(f"  <url>\n    <loc>https://karylo.lt{p}</loc>\n" + (f"    <lastmod>{lastmod}</lastmod>\n" if lastmod else "")
                  + "    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n"
                  for p, _, _ in NP.ABROAD if f"<loc>https://karylo.lt{p}</loc>" not in sm)
    if add:
        wr(path_xml, sm.replace("</urlset>", add + "</urlset>", 1))
    return add.count("<url>")


def src_footer():
    """site19 footerio miestų sąrašas imamas iš src/index.html #fIndex – pridedam šalis po Marijampolės"""
    p = os.path.join(SRC, "index.html")
    h = rd(p)
    if NP.ABROAD[0][0] + '"' not in h[h.index('id="fIndex"'):]:
        assert h.count(MARIJ_V15) == 1
        h = h.replace(MARIJ_V15, MARIJ_V15 + "".join(f'\n          <a href="{x[0]}" data-en="{x[2]}">{x[1]}</a>' for x in NP.ABROAD), 1)
        wr(p, h)


def live_footers():
    """visi gyvi karylo-site puslapiai (footer + 404 rodyklė): šalių nuorodų NĖRA, antraštė vėl „Miestai“.
    Šalių puslapių tarpusavio „Taip pat žiūrėkite“ (data-en="Websites in …") nelieka paliesti."""
    links = [f'<a href="{x[0]}" data-en="{a(x[2][0].upper() + x[2][1:])}">{x[1]}</a>' for x in NP.ABROAD]
    inline = re.compile(r'<a href="(?:' + "|".join(re.escape(x[0]) for x in NP.ABROAD) + r')">([^<]+)</a>')  # apie: tekste
    n = 0
    for f in glob.glob(os.path.join(SITE, "*.html")) + glob.glob(os.path.join(SITE, "blogas", "*.html")):
        h = rd(f)
        h2 = h.replace(HEAD_NEW, HEAD_OLD)
        for ln in links:
            h2 = h2.replace(ln, "")
        h2 = inline.sub(r"\1", h2)
        if h2 != h:
            wr(f, h2)
            n += 1
    return n


def hide():
    print("puslapių be šalių nuorodų:", live_footers(), "| iš sitemap.xml išimta:", sitemap_hide(os.path.join(SITE, "sitemap.xml"), "2026-11-01"), "->", HIDDEN_SM)


def vercel():
    p = os.path.join(SITE, "vercel.json")
    j = json.load(open(p, encoding="utf-8"))
    have = {r["source"] for r in j["rewrites"]}
    add = [{"source": x[0], "destination": x[0] + ".html"} for x in NP.ABROAD if x[0] not in have]
    if add:
        i = next(k for k, r in enumerate(j["rewrites"]) if r["source"] == "/svetainiu-kurimas-kaune")
        j["rewrites"][i + 1:i + 1] = add
        wr(p, json.dumps(j, ensure_ascii=False, indent=2))
    return len(add)


def run():
    # 1) v15 puslapiai -> src
    for d in PAGES:
        html = reskin(old_page(d), d["path"], "/paslaugos")
        check_page(d, html)
        wr(os.path.join(SRC, d["path"].strip("/") + ".html"), html)
    print("src sitemap +", sitemap_add(os.path.join(SRC, "sitemap.xml"), None))
    src_footer()
    # 2) v19 apvalkalas -> karylo-site (site19 importuojamas tik dabar: jis skaito src sitemap ir footerį importo metu)
    sys.argv = [sys.argv[0], "--prod"]
    sys.path.insert(0, V19)
    import site19 as S  # noqa: E402
    assert S.PROD and S.OUT == S.SITE and all(x[0] in [c[0] for c in S.CITIES] for x in NP.ABROAD)
    allp = {p: S.live(p) for p in S.PAGES if os.path.exists(os.path.join(SRC, (p or "index") + ".html"))}
    norm = lambda s: re.sub(r"\s+", " ", re.sub(r"^<script\b[^>]*>|</script>$", "", s).strip())
    idx = allp[""]
    idx_scripts = {norm(s) for s in re.findall(r"<script\b[^>]*>.*?</script>", idx[idx.index("</main>"):], re.S)}
    cnt = {}
    for h in allp.values():
        for s in {norm(x) for x in re.findall(r"<script\b[^>]*>.*?</script>", h[h.index("</main>"):], re.S)}:
            cnt[s] = cnt.get(s, 0) + 1
    for d in PAGES:
        fn, _ = S.build_phase2(d["path"].strip("/"), idx_scripts, cnt, len(allp))
        h = rd(fn)
        assert h.count("</head>") == 1 and "abForm" in h and 'name="robots"' not in h
        h = h.replace(K.FB_OLD, K.FB)  # v17 footeris dar su senu FB adresu (gyvame – karylo.lt)
        if "main.pg .ab-form-card" not in h:
            h = h.replace("</head>", T.CSS + "</head>", 1)
        wr(fn, h)
        print(f"{os.path.basename(fn):44s} {len(h):7d}")
    # 3) vercel rewrites; footer/404/apie/sitemap – be šalių (paslėpti)
    print("vercel rewrites +", vercel())
    hide()


if __name__ == "__main__":
    hide() if "--hide" in sys.argv else run()
