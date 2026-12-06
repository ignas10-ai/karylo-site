"""Bendras subpuslapių generatorius: senas (pre-v15) puslapis -> tas pats turinys, URL, meta, schema – v15 apvalkale.
Paleisti: python -I -X utf8 reskin.py  (perrašo karylo-site/*.html subpuslapius iš archives/pre-v15-2026-10-25)."""
import os, re, json, html as H, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome15 as K
from scope import scope
from skin import SKIN

COMMON = ("DUK ACCORDION", "kchatBtn", "/* Reveal", "' in window) document.documentElement", "Hero analizatorius")
NAV_KEY = {"/darbai": "/darbai", "/kainos": "/kainos", "/blogas": "/blogas", "/paslaugos": "/paslaugos"}
ABBR = {"t.y", "t.t", "a.k", "val", "min", "pvz", "el", "mėn", "sav", "tel", "proc", "vnt", "psl", "str", "kt", "nr", "pan", "t", "y", "m", "d", "g", "a", "p", "k", "vs", "etc", "e.g", "i.e"}


# ── pagalbinės ──
def element_span(s, i, tag="div"):
    """[i, j) – viso elemento, prasidedančio ties i (<tag ...>), ribos su įdėtais to paties tag'o elementais."""
    depth, k, op, cl = 0, i, re.compile(rf"<{tag}\b"), f"</{tag}>"
    while True:
        o, c = op.search(s, k), s.find(cl, k)
        if o and o.start() < c:
            depth += 1; k = o.end()
        else:
            depth -= 1; k = c + len(cl)
            if depth == 0:
                return i, k


def drop_elements(s, open_re, must, tag="div"):
    """Išmeta elementus (open_re atidarymas), kurių turinyje yra `must` (regex)."""
    out, pos = [], 0
    for m in re.finditer(open_re, s):
        if m.start() < pos:
            continue
        a, b = element_span(s, m.start(), tag)
        if re.search(must, s[a:b]):
            out.append(s[pos:a]); pos = b
            while pos < len(s) and s[pos] in " \t": pos += 1
            if s[pos:pos + 1] == "\n": pos += 1
    return "".join(out) + s[pos:]


def sentence_case(text):
    """„… pasakau. riba priklauso“ -> „… pasakau. Riba priklauso“ (be santrumpų: val., pvz., el., m. …)."""
    def fix(m):
        word = m.group(1).lower()
        return m.group(0) if word in ABBR or word.isdigit() else m.group(0)[:-1] + m.group(2).upper()
    return re.sub(r"(\b[\wąčęėįšųūž.]+)[.!?] ([a-ząčęėįšųūž])", fix, text)


def fix_text(main):
    """sakinio pradžios tekste ir data-en vertimuose (be <script>/<style>)"""
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", main, flags=re.S)
    for n in range(0, len(parts), 2):
        p = re.sub(r">([^<]+)<", lambda m: ">" + sentence_case(m.group(1)) + "<", parts[n])
        p = re.sub(r'data-en="([^"]*)"', lambda m: 'data-en="' + sentence_case(m.group(1)) + '"', p)
        # sakinys baigiasi viename <span>, kitas prasideda kitame („kaina.</span><br><span>be …“)
        p = re.sub(r"(\b[\w.]+)([.!?])((?:\s*<(?:/?span|br|/?b|/?em)\b[^>]*>\s*)+)([a-ząčęėįšųūž])",
                   lambda m: m.group(0) if m.group(1).lower() in ABBR else m.group(0)[:-1] + m.group(4).upper(), p)
        # elemento LT tekstas prasideda didžiąja -> ir jo EN vertimas
        p = re.sub(r'data-en="([a-z])([^"]*)"([^>]*>)([A-ZĄČĘĖĮŠŲŪŽ])', lambda m: f'data-en="{m.group(1).upper()}{m.group(2)}"{m.group(3)}{m.group(4)}', p)
        parts[n] = p
    return "".join(parts)


MONTHLY_SENT = [" Yra ir mėnesinis planas — nuo 60 €/mėn visiškai be avanso.", " There is also a monthly plan — from 60 €/mo with no deposit at all.",
                " Yra ir mėnesinis planas nuo 60 €/mėn visiškai be avanso.", " There is also a monthly plan from 60 €/mo with no deposit at all.",
                " Mėnesinė priežiūra (domenas + atnaujinimai) yra atskiras papildymas nuo 19 €/mėn.",
                " Monthly care (domain + updates) is a separate add-on from 19 €/mo.",
                " Yra ir mėnesinis planas be avanso (nuo 60&nbsp;€/mėn)."]


def no_monthly(s):
    """Igno sprendimas (2026-10-25): mėnesinio plano (60 €/mėn) ir priežiūros už 19 € niekur nesiūlom."""
    for x in MONTHLY_SENT:
        s = s.replace(x, "")
    s = drop_elements(s, r'<div class="spec-row">', r"monthly plan|mėnesinis planas")
    s = drop_elements(s, r'<div class="price-card[^"]*">', r'data-en="monthly plan"')
    s = drop_elements(s, r'<div class="addon-row">', r"Mėnesinė priežiūra")
    s = drop_elements(s, r'<div class="faq-item">', r"monthly plan without a deposit")
    s = drop_elements(s, r'<li>', r"Mėnesinis planas nuo 60", "li")
    s = s.replace("Galimi du modeliai: vienkartinis arba mėnesinis — pasirenkate, kuris Jūsų verslui patogesnis.", "")
    s = s.replace("Mėnesiniai papildymai — atsiliepimų sistema, priežiūra — pasirenkami atskirai, tik jei jų reikia.",
                  "Mėnesiniai papildymai, pvz. atsiliepimų sistema, pasirenkami atskirai, tik jei jų reikia.")
    return s


def remap_classes(main):
    def tag(m):
        t = m.group(0)
        if "data-quote-open" in t and "btn-dark" in t:
            t = t.replace("btn-dark", "btn-grad")
        return t
    main = re.sub(r"<a\b[^>]*>", tag, main)
    for a, b in (("btn-soft", "btn-line"), ("btn-white", "btn-grad"), ("btn-ondark", "btn-line"),
                 ("price-card dark on-dark", "price-card feat"), ("price-card dark", "price-card feat")):
        main = re.sub(rf'(class="[^"]*)\b{a}\b', rf"\1{b}", main)
    main = re.sub(r'(class="[^"]*?) on-dark\b', r"\1", main)
    return main


def mark_domains(main):
    """elementai, kurių tekstas prasideda domenu (siauresservisas.lt) – be didžiosios raidės"""
    def f(m):
        attrs = m.group(2)
        attrs = re.sub(r'class="', 'class="dom ', attrs, 1) if 'class="' in attrs else attrs + ' class="dom"'
        return f"<{m.group(1)}{attrs}>{m.group(3)}"
    return re.sub(r"<(span|a|div)\b([^>]*)>(\s*[a-z0-9-]+\.(?:lt|eu|com|app)\b)", f, main)


def faq_ld(main):
    items = []
    for blk in re.findall(r'<div class="faq-item">(.*?)</div></div>', main, re.S):
        q = re.search(r'<button class="faq-q"[^>]*>\s*<span[^>]*>(.*?)</span>', blk, re.S)
        a = re.search(r'<div class="faq-a-inner"[^>]*>(.*)', blk, re.S)
        clean = lambda x: H.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip()
        items.append({"@type": "Question", "name": clean(q.group(1)), "acceptedAnswer": {"@type": "Answer", "text": clean(a.group(1))}})
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}


def fix_meta(meta, main):
    def ld(m):
        body = m.group(1)
        try:
            obj = json.loads(body)
        except ValueError:
            return m.group(0)
        if obj.get("@type") == "FAQPage":
            obj = faq_ld(main)
            assert obj["mainEntity"], "FAQPage be klausimų"
        return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>"
    meta = re.sub(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', ld, meta, flags=re.S)
    return no_monthly(meta)


def reskin(old, path, active=None, main_fn=None):
    """old = viso seno puslapio HTML; path = URL kelias (/kainos). Grąžina naują HTML."""
    head = old[:old.index("</head>")]
    meta = head[head.index('<meta name="viewport"'):head.index('<link rel="preconnect"')]
    styles = [x for x in re.findall(r"<style[^>]*>(.*?)</style>", head, re.S) if ".kchat-btn" not in x]
    main = old[old.index('<main id="turinys">'):old.index("</main>") + 7]
    after = old[old.index("</main>"):]
    scripts = [x for x in re.findall(r"<script>(.*?)</script>", after, re.S) if not any(k in x for k in COMMON)]
    en = re.search(r"en: \{ title: (['\"])(.*?)\1,\s*desc: (['\"])(.*?)\3 \}", old, re.S)
    en_t, en_d = (en.group(2).replace("\'", "'"), en.group(4).replace("\'", "'")) if en else (None, None)

    main = main.replace('<main id="turinys">', '<main id="turinys" class="pg">', 1)
    main = remap_classes(no_monthly(main))
    if main_fn:
        main = main_fn(main)
    main = fix_text(main)
    main = mark_domains(main)
    for a, b in (("per whatsapp", "per WhatsApp"), ("on whatsapp", "on WhatsApp"), ("google akimis", "Google akimis"), ("through google's eyes", "through Google's eyes")):
        main = main.replace(a, b)
    meta = fix_meta(meta, main)
    if not en_t:  # blogas neturi EN – paliekam LT
        en_t = re.search(r"<title>(.*?)</title>", meta).group(1)
        en_d = re.search(r'<meta name="description" content="([^"]*)"', meta).group(1)
    css = scope("\n".join(styles)) + SKIN
    page_js = "".join(f"<script>{x}</script>\n" for x in scripts)
    html = "".join([K.head(meta, css), K.nav(NAV_KEY.get(active)), K.mobile_menu((active or "").strip("/")),
                    main, "\n\n", K.tail(en_t, en_d), page_js, "</body>\n</html>\n"])
    html = K.absolutize(no_monthly(html))
    K.check(html, path)
    return html


PAGES = {  # failas -> (kelias, aktyvus meniu punktas)
    "darbai.html": ("/darbai", "/darbai"), "kainos.html": ("/kainos", "/kainos"),
    "atvejo-studijos.html": ("/atvejo-studijos", None), "analize.html": ("/analize", None),
    "privatumo-politika.html": ("/privatumo-politika", None), "el-parduotuves-kurimas.html": ("/el-parduotuves-kurimas", "/paslaugos"),
}
NICHE = [f for f in os.listdir(K.FROZEN) if f.startswith(("svetaines-", "svetainiu-kurimas-"))]


import new_pages as NP

PRIV_OLD = "(nėra Google Analytics, Facebook Pixel ar panašių sekimo įrankių).</p>"
PRIV_NEW = PRIV_OLD + ("\n        <p>Lankomumo statistikai naudojame <strong>Vercel Web Analytics</strong> – ji anoniminė ir veikia be slapukų: "
                       "į jūsų įrenginį nieko neįrašoma, o konkretus lankytojas neatpažįstamas.</p>")


def privacy(main):
    assert PRIV_OLD in main and "birželio 20 d." in main
    main = main.replace(PRIV_OLD, PRIV_NEW, 1)
    return main.replace('data-en="updated: 20 June 2026">atnaujinta: 2026 m. birželio 20 d.', 'data-en="updated: 25 October 2026">atnaujinta: 2026 m. spalio 25 d.', 1)


MAIN_FN = {"privatumo-politika.html": privacy}


def cross_fn(f):
    """kryžminės nuorodos į naujus miestų/sričių puslapius (new_pages.CROSS)"""
    return (lambda m: NP.insert_rel(m, NP.CROSS[f])) if f in NP.CROSS else None


def run(only=None):
    files = list(PAGES) + sorted(NICHE)
    for f in files:
        if only and f not in only:
            continue
        path, active = PAGES.get(f, ("/" + f[:-5], "/paslaugos"))
        old = open(os.path.join(K.FROZEN, f), encoding="utf-8").read()
        new = reskin(old, path, active, MAIN_FN.get(f) or cross_fn(f))
        open(os.path.join(K.SITE_DIR, f), "w", encoding="utf-8", newline=chr(10)).write(new)
        print(f"{f:48s} {len(old):7d} -> {len(new):7d}")


if __name__ == "__main__":
    assert sentence_case("pokalbio. riba pvz. auto, per 48 val. · be el. paštas") == "pokalbio. Riba pvz. auto, per 48 val. · be el. paštas"
    assert "mėnesinis" not in drop_elements('<div class="x"><div class="spec-row"><span>mėnesinis planas</span></div><div class="spec-row">ok</div></div>', r'<div class="spec-row">', "mėnesinis")
    run(sys.argv[1:] or None)
