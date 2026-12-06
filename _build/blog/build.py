"""⚠️ NELEISTI (2026-12-06): pasenęs v15 apvalkalas, perrašo gyvą v19 blogą. Nauji straipsniai: publish.mjs + eile/*.json.
Blogo generatorius (perkeltas iš scratchpad į karylo-site/_build/blog, 2026-10-25).
Straipsnių turinys – posts.py; puslapis surenkamas senu šablonu ir perleidžiamas per bendrą v15 apvalkalą (../reskin.py).
Paleisti: python -I -X utf8 build.py"""
import json, math, re, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from posts import POSTS as P0
from posts_a import POSTS_A
from posts_b import POSTS_B
from posts_c import POSTS_C
from reskin import reskin

SITE = pathlib.Path(r"C:\Users\User\.claude\projects\EA\projects\karylo-site")
T = (SITE / "archives" / "pre-v15-2026-10-25" / "svetaines-sodyboms.html").read_text(encoding="utf-8")  # senas šablonas – tik karkasui, apvalkalą duoda reskin()
OG = "https://karylo.lt/karylo_og_1200x630.png"
MONTHS = ["sausio", "vasario", "kovo", "balandžio", "gegužės", "birželio", "liepos", "rugpjūčio", "rugsėjo", "spalio", "lapkričio", "gruodžio"]
# pirmi 4 straipsniai paskelbti 2026-10-24; kategorijos jiems čia, kad posts.py liktų tik turinys
OLD_META = {"kiek-kainuoja-svetaine-2026": "Kainos", "facebook-puslapis-ar-svetaine": "Platformos",
            "wix-wordpress-ar-uzsakyta-svetaine": "Platformos", "kodel-el-parduotuves-laiskai-ateina-angliskai": "Funkcijos"}
for p in P0:
    p.setdefault("date", "2026-10-24"); p.setdefault("cat", OLD_META[p["slug"]])
POSTS = sorted(P0 + POSTS_A + POSTS_B + POSTS_C, key=lambda p: p["date"], reverse=True)
assert len({p["slug"] for p in POSTS}) == len(POSTS) == 16 and all(p["date"] <= "2026-10-25" for p in POSTS)
CATS = ["Kainos", "Google matomumas", "Planavimas", "Funkcijos", "Platformos"]
assert all(p["cat"] in CATS for p in POSTS), [p["cat"] for p in POSTS]


def date_lt(d):
    y, m, dd = map(int, d.split("-"))
    return f"{y} m. {MONTHS[m - 1]} {dd} d."


def cover(slug):
    assert (SITE / "blogas" / "img" / f"{slug}.webp").exists(), slug
    return f"/blogas/img/{slug}.webp"

def between(a, b, incl_b=False):
    i = T.index(a); j = T.index(b, i)
    return T[i:j + (len(b) if incl_b else 0)]

# Bendros dalys iš šablono — paimtos 1:1, pakeistos tik nuorodos.
BASE_CSS = between("<style>", "</style>", True)
FONTS = between('<link rel="preconnect"', "<style>")
FAVICON = between('<link rel="icon"', "\n")
NAV = between('<a class="skip-link"', '<main id="turinys">')
NAV = NAV.replace('<a href="#duk" data-en="faq">duk</a>', '<a href="/blogas" data-en="blog">blogas</a>')
NAV = NAV.replace('<a class="m-link" href="#duk" data-en="faq">duk</a>', '<a class="m-link" href="/blogas" data-en="blog">blogas</a>')
FOOTER = between("<!-- FOOTER -->", "</footer>", True)
FOOTER = FOOTER.replace('<a href="/atvejo-studijos" data-en="case studies">atvejų studijos</a>',
                        '<a href="/atvejo-studijos" data-en="case studies">atvejų studijos</a>\n        <a href="/blogas" data-en="blog">blogas</a>')
FOOTER = FOOTER.replace("<span>© 2026 karylo · karylo.lt</span>", '<span>© <span id="yr">2026</span> karylo · karylo.lt</span>')
STICKY = between("<!-- MOBILUS STICKY BAR -->", "<!-- WHATSAPP FAB -->")
MODAL = between("<!-- UŽKLAUSOS FORMA (pilno ekrano) -->", "<script>\n// ═══ DUK ACCORDION")
SCRIPT = between("<script>\n// ═══ DUK ACCORDION", "</body>")
SCRIPT = SCRIPT.replace("</script>", "document.getElementById('yr').textContent = new Date().getFullYear();\n</script>", 1)
assert "blogas" in NAV and "blogas" in FOOTER and 'id="yr"' in FOOTER

BLOG_CSS = """<style>
:root{--ink-body:#3f3f46}
/* 6 nuorodos (+blogas) netelpa į 790px kapsulę — „atvejų studijos“ lūždavo į 2 eilutes. */
.navcap{max-width:860px}.navlinks{gap:22px}.navlinks a{white-space:nowrap}
/* Uždaryto mobilaus meniu šešėlis šablone matosi kaip pilka juosta dešiniame krašte. */
.mobile-menu:not(.open){box-shadow:none}
/* ── Straipsnis: siauras stulpelis ── */
.post{padding:150px 0 0}
.post-col{max-width:680px;margin:0 auto;padding:0 24px}
.post-back{display:inline-flex;align-items:center;gap:6px;font-size:14px;font-weight:500;color:var(--ink-3);margin-bottom:26px;transition:color .16s ease}
.post-back:hover{color:var(--ink)}
.post h1{font-size:clamp(31px,4.3vw,46px);letter-spacing:-0.042em;line-height:1.08;margin-bottom:20px}
.post-meta{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14px;color:var(--ink-3);margin-bottom:34px}
.tldr{background:var(--gray);border-radius:var(--r-card);padding:22px 24px 14px;margin-bottom:44px}
.tldr-t{display:block;font-size:13px;font-weight:500;color:var(--ink-3);margin-bottom:12px}
.tldr li{position:relative;padding-left:18px;font-size:16px;line-height:1.55;color:var(--ink);margin-bottom:9px}
.tldr li::before{content:"";position:absolute;left:2px;top:.62em;width:6px;height:6px;border-radius:50%;background:var(--ink)}
.prose{font-size:18px;line-height:1.65;color:var(--ink-body)}
.prose p{margin-bottom:1.1em}
.prose h2{font-size:clamp(24px,2.7vw,30px);color:var(--ink);line-height:1.15;margin:2em 0 .7em}
.prose ul,.prose ol{margin:0 0 1.2em;padding-left:1.3em}
.prose ul{list-style:disc}.prose ol{list-style:decimal}
.prose li{margin-bottom:.5em;padding-left:.2em}
.prose li::marker{color:var(--ink-3)}
.prose strong{color:var(--ink);font-weight:600}
.prose a{color:var(--ink);text-decoration:underline;text-decoration-color:var(--line-2);text-underline-offset:3px;transition:text-decoration-color .16s ease}
.prose a:hover{text-decoration-color:var(--ink)}
.prose figure{margin:1.8em 0}
.prose figure img{width:100%;border-radius:14px;box-shadow:var(--sh-shot);background:var(--gray)}
.prose figcaption{font-size:14px;color:var(--ink-3);margin-top:12px}
.tbl-wrap{overflow-x:auto;margin:0 0 1.4em;border-radius:var(--r);box-shadow:inset 0 0 0 1px var(--line)}
.prose table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.45;min-width:520px}
.prose th,.prose td{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.prose thead th{background:var(--gray);color:var(--ink);font-weight:600}
.prose tbody th{color:var(--ink);font-weight:500;white-space:nowrap}
.prose tbody tr:last-child th,.prose tbody tr:last-child td{border-bottom:0}
/* ── Pabaigos blokas ── */
.post-end{background:var(--dark);color:#fff;border-radius:var(--r-big);padding:30px 28px;margin:56px 0 0;box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 18px 44px rgba(24,24,27,.22)}
.post-end h2{font-size:clamp(24px,2.7vw,30px);margin-bottom:10px}
.post-end p{font-size:15px;line-height:1.6;color:rgba(255,255,255,.66);margin-bottom:22px;max-width:520px}
.post-end .acts{display:flex;gap:10px;flex-wrap:wrap}
.more{margin:56px 0 112px}
.more-t{display:block;font-size:13px;font-weight:500;color:var(--ink-3);margin-bottom:12px}
.more a{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 0;border-bottom:1px solid var(--line);font-size:16px;font-weight:500;letter-spacing:-0.015em;transition:color .16s ease}
.more a:first-of-type{border-top:1px solid var(--line)}
.more a::after{content:"→";color:var(--ink-3);flex:none}
.more a:hover{color:var(--ink-2)}
/* ── Indeksas ── */
.blog-hero{padding:150px 0 46px;text-align:center}
.blog-hero .chip-pill{margin-bottom:24px}
.blog-hero h1{font-size:clamp(32px,4.1vw,50px);letter-spacing:-0.042em;line-height:1.07;max-width:760px;margin:0 auto 18px}
.blog-hero .lead{font-size:16px;line-height:1.62;color:var(--ink-2);max-width:600px;margin:0 auto}
.bfilter{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:0 0 34px}
.bfilter button{height:40px;padding:0 18px;border-radius:999px;border:0;background:#fff;box-shadow:0 0 0 1px rgba(17,17,17,.12);font:inherit;font-size:15px;font-weight:500;color:var(--ink-2);cursor:pointer;
  transition:background .15s ease,color .15s ease,box-shadow .15s ease}
.bfilter button:hover{box-shadow:0 0 0 1px rgba(17,17,17,.3);color:var(--ink)}
.bfilter button[aria-pressed="true"]{background:var(--ink);color:#fff;box-shadow:none}
.bgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;padding-bottom:112px}
.bcard{display:flex;flex-direction:column;background:#faf8f4;border:1px solid rgba(17,17,17,.07);border-radius:26px;padding:12px 12px 24px;
  transition:transform .25s cubic-bezier(.22,1,.36,1),box-shadow .25s ease}
.bcard:hover{transform:translateY(-3px);box-shadow:0 22px 40px -26px rgba(90,55,25,.4)}
.bcard[hidden]{display:none}
.bc-img{display:block;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#f3ece3}
.bc-img img{width:100%;height:100%;object-fit:cover;transition:transform .5s cubic-bezier(.22,1,.36,1)}
.bcard:hover .bc-img img{transform:scale(1.025)}
.bc-cat{display:block;font-size:13.5px;font-weight:500;color:var(--accent-ink,#a9502b);margin:18px 12px 8px}
.bcard h2{font-size:20px;letter-spacing:-0.025em;line-height:1.22;margin:0 12px 10px}
.bcard p{font-size:15px;line-height:1.58;color:var(--ink-2);margin:0 12px 16px}
.bc-meta{margin:auto 12px 0;font-size:13.5px;color:var(--ink-3)}
.post-cover{margin:0 0 40px}
.post-cover img{width:100%;height:auto;border-radius:22px;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 24px 48px -30px rgba(60,40,20,.4)}
.post-meta .pm-cat{color:var(--accent-ink,#a9502b);font-weight:500}
@media(min-width:1000px){.post-cover{margin:0 -90px 44px}}
@media(min-width:1021px){.bgrid:not(.filtered) .bcard:first-child{grid-column:1/-1;flex-direction:row;align-items:center;gap:8px;padding:12px}
  .bgrid:not(.filtered) .bcard:first-child .bc-img{flex:0 0 58%}
  .bgrid:not(.filtered) .bcard:first-child .bc-txt{padding:12px 28px}
  .bgrid:not(.filtered) .bcard:first-child h2{font-size:30px;line-height:1.14}
  .bgrid:not(.filtered) .bcard:first-child p{font-size:16.5px}}
.bc-txt{display:flex;flex-direction:column;flex:1}
@media(max-width:1020px){.bgrid{grid-template-columns:1fr 1fr}}
@media(max-width:860px){.post,.blog-hero{padding-top:124px}}
@media(max-width:620px){.bgrid{grid-template-columns:1fr}.bfilter{justify-content:flex-start;flex-wrap:nowrap;overflow-x:auto;margin:0 calc(-1*var(--gut,16px)) 26px;padding:2px var(--gut,16px);scrollbar-width:none}.bfilter button{flex:none}}
@media(max-width:560px){
  .post-col{padding:0 20px}
  .prose{font-size:17.5px}
  .post-end{padding:26px 22px}
  .post-end .acts .btn{width:100%}
  .more{margin-bottom:80px}
}
</style>"""

def head(title, desc, url, og_type, ld, extra="", img=OG):
    return f"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title, quote=False)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="{1600 if img != OG else 1200}">
<meta property="og:image:height" content="{900 if img != OG else 630}">
<meta property="og:locale" content="lt_LT">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{img}">{extra}
<link rel="canonical" href="{url}">
{FAVICON}
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
{FONTS}{BASE_CSS}
{BLOG_CSS}
<script>
if ('IntersectionObserver' in window) document.documentElement.className += ' js-anim';
</script>
</head>
<body>

"""

def tail():
    return f"""
{FOOTER}

{STICKY}
{MODAL}
{SCRIPT}</body>
</html>
"""

def words(s):
    return len(re.findall(r"[\w’'-]+", re.sub(r"<[^>]+>", " ", html.unescape(s))))

PUBLISHER = {"@type": "Organization", "name": "Karylo", "url": "https://karylo.lt/",
             "logo": {"@type": "ImageObject", "url": OG}}
CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

report = []
(SITE / "blogas").mkdir(exist_ok=True)
for p in POSTS:
    url = f"https://karylo.lt/blogas/{p['slug']}"
    img = "https://karylo.lt" + cover(p["slug"])
    n = words(" ".join(p["tldr"]) + p["body"])
    mins = max(1, round(n / 200))
    p["n"], p["mins"], p["url"] = n, mins, url
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["headline"],
          "description": p["desc"], "image": img, "datePublished": p["date"], "dateModified": p["date"], "articleSection": p["cat"],
          "inLanguage": "lt-LT", "wordCount": n,
          "author": {"@type": "Person", "name": "Ignas"}, "publisher": PUBLISHER,
          "mainEntityOfPage": {"@type": "WebPage", "@id": url}}
    # ponytail: 4 susiję – pirma ta pati kategorija, tada naujausi (POSTS jau surikiuoti nuo naujausio)
    others = sorted((o for o in POSTS if o is not p), key=lambda o: o['cat'] != p['cat'])[:4]
    more = "\n".join(f'    <a href="/blogas/{o["slug"]}">{o["headline"]}</a>' for o in others)
    tl = "\n".join(f"      <li>{t}</li>" for t in p["tldr"])
    link, label = p["end_link"]
    out = head(p["title"], p["desc"], url, "article", ld,
               f'\n<meta property="article:published_time" content="{p["date"]}">\n<meta property="article:section" content="{p["cat"]}">\n<meta property="article:author" content="Ignas">', img)
    out += NAV + f"""<main id="turinys">
<article class="post">
  <div class="post-col">
    <a class="post-back" href="/blogas">← <span data-en="blog">blogas</span></a>
    <h1>{p['h1']}</h1>
    <div class="post-meta"><span class="pm-cat">{p['cat']}</span><span aria-hidden="true">·</span><span>Ignas</span><span aria-hidden="true">·</span><time datetime="{p['date']}">{date_lt(p['date'])}</time><span aria-hidden="true">·</span><span>{mins} min. skaitymo</span></div>
    <figure class="post-cover"><img src="{cover(p['slug'])}" alt="{html.escape(p['headline'])}: iliustracija" width="1600" height="900" fetchpriority="high"></figure>
    <aside class="tldr" aria-label="Trumpai">
      <span class="tldr-t">trumpai</span>
      <ul>
{tl}
      </ul>
    </aside>
    <div class="prose">
{p['body'].strip()}
    </div>
    <section class="post-end on-dark" aria-label="Pirmas dizainas">
      <h2>pirmas dizainas 0 €</h2>
      <p>Parašykite, ką dirbate. Pirmą Jūsų svetainės variantą padarau nemokamai ir be įsipareigojimų. {p['end_text']}</p>
      <div class="acts">
        <a href="#" data-quote-open class="btn btn-white">{CAL}<span>gauti nemokamą dizainą</span></a>
        <a href="{link}" class="btn btn-ondark">{ARR}<span>{label}</span></a>
      </div>
    </section>
    <nav class="more" aria-label="Kiti straipsniai">
      <span class="more-t">skaitykite toliau</span>
{more}
    </nav>
  </div>
</article>
</main>
""" + tail()
    (SITE / "blogas" / f"{p['slug']}.html").write_text(reskin(out, f"/blogas/{p['slug']}", "/blogas"), encoding="utf-8", newline=chr(10))
    report.append((p["slug"], p["title"], p["desc"], n))

# ── Indeksas ──
url = "https://karylo.lt/blogas"
title = "Blogas apie svetaines smulkiam verslui | Karylo"
desc = "Praktiniai patarimai smulkiam verslui: kiek kainuoja svetainė, kaip pasirodyti Google, ką paruošti prieš kuriant svetainę ir kaip gauti daugiau užklausų."
ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Karylo blogas", "url": url,
      "description": desc, "inLanguage": "lt-LT", "publisher": PUBLISHER,
      "blogPost": [{"@type": "BlogPosting", "headline": p["headline"], "url": p["url"],
                    "datePublished": p["date"], "image": "https://karylo.lt" + cover(p["slug"]), "author": {"@type": "Person", "name": "Ignas"}} for p in POSTS]}
cards = "\n".join(f"""    <a class="bcard" href="/blogas/{p['slug']}" data-cat="{p['cat']}">
      <span class="bc-img"><img src="{cover(p['slug'])}" alt="" width="1600" height="900" loading="{'eager' if k < 3 else 'lazy'}"></span>
      <span class="bc-txt"><span class="bc-cat">{p['cat']}</span>
      <h2>{p['headline']}</h2>
      <p>{p['card']}</p>
      <span class="bc-meta"><time datetime="{p['date']}">{date_lt(p['date'])}</time> · {p['mins']} min.</span></span>
    </a>""" for k, p in enumerate(POSTS))
chips = "".join(f'<button type="button" data-f="{c}" aria-pressed="false">{c}</button>' for c in CATS)
FILTER_JS = """<script>
(function(){var bs=document.querySelectorAll('.bfilter button'),cs=document.querySelectorAll('.bcard');
bs.forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f');
bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
cs.forEach(function(c){c.hidden=!!f&&c.getAttribute('data-cat')!==f});document.querySelector('.bgrid').classList.toggle('filtered',!!f);});});})();
</script>"""
out = head(title, desc, url, "website", ld) + NAV + f"""<main id="turinys">
<section class="blog-hero">
  <div class="wrap">
    <span class="chip-pill"><span class="dot"></span><span data-en="blog · written by Ignas">blogas · rašo Ignas</span></span>
    <h1>ką sužinojau kurdamas svetaines smulkiam verslui.</h1>
    <p class="lead">Rašau apie tai, ko klientai klausia dažniausiai, ir apie problemas, kurias teko spręsti jų projektuose. Jei kažko nežinau, taip ir parašau.</p>
  </div>
</section>
<section class="wrap">
  <div class="bfilter" role="group" aria-label="Temos"><button type="button" data-f="" aria-pressed="true">Visi</button>{chips}</div>
  <div class="bgrid">
{cards}
  </div>
</section>
</main>
""" + tail() + FILTER_JS
(SITE / "blogas.html").write_text(reskin(out, "/blogas", "/blogas"), encoding="utf-8", newline=chr(10))

for r in report:
    print(f"{r[3]:5d} w | {r[0]} | {r[1]} ({len(r[1])}) | desc {len(r[2])}")
print("index desc", len(desc))

# ── sitemap: blogo įrašai visada failo gale, perrašomi kiekvieno build'o metu ──
sm_path = SITE / "sitemap.xml"
sm = sm_path.read_text(encoding="utf-8")
cut = sm.index("  <url>\n    <loc>https://karylo.lt/blogas</loc>")
blog_urls = f"""  <url>
    <loc>https://karylo.lt/blogas</loc>
    <lastmod>{POSTS[0]['date']}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.7</priority>
  </url>
""" + "".join(f"""  <url>
    <loc>{p['url']}</loc>
    <lastmod>{p['date']}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>
""" for p in POSTS)
sm_path.write_text(sm[:cut] + blog_urls + "</urlset>\n", encoding="utf-8", newline=chr(10))
print("sitemap blog urls:", len(POSTS) + 1)
