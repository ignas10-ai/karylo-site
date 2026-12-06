"""/automatizacijos (2026-10-31, PREVIEW – laukia Igno „taip“). Tas pats v15 chrome kaip /paslaugos (chrome15: nav, footer,
LT/EN, užklausos modalas, chatbotas, inline forma); naujas tik turinys. Be tikrų klientų/projektų (Igno sprendimas 10-31), kainos – placeholder.
  python -I -X utf8 build_automatizacijos.py          -> karylo-v9-preview/automatizacijos.html (noindex, nuorodos į karylo.lt)
  python -I -X utf8 build_automatizacijos.py --prod   -> karylo-site/automatizacijos.html (tik po Igno „taip“; žr. TODO gale)"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome15 as K
from base import ICO, ARROW, svg
from sec_c import talk

PROD = "--prod" in sys.argv
PREVIEW_DIR = os.path.join(os.path.dirname(K.SITE_DIR), "karylo-v9-preview")
URL = "https://karylo.lt/automatizacijos"
TITLE = "Verslo procesų automatizavimas | Karylo"
DESC = ("Registracija su AI asistentu, automatiniai laiškai klientams, dokumentai į Excel ir valdymo skydeliai. "
        "Nemokamas bandymas su Jūsų pavyzdžiu, kaina fiksuojama iš anksto.")
EN_T = "Business process automation | Karylo"
EN_D = ("Online booking with an AI assistant, automatic customer emails, documents into Excel and admin panels. "
        "A free trial on your own example, with a fixed price agreed upfront.")
OG = "https://karylo.lt/karylo_og_1200x630.png"
NE = ICO["ne"]

# ── DUK: (klausimas LT, EN, atsakymas LT, EN) – naudojama ir FAQPage JSON-LD ──
FAQ = [
    ("ar reikės keisti programas, kurias naudoju dabar?", "will I need to change the tools I use now?",
     "Dažniausiai ne. Automatizaciją jungiu prie to, ką jau naudojate: svetainės, el. pašto, Excel ar el. parduotuvės (pvz., WooCommerce). Jei kažko be pakeitimų sujungti nepavyks, pasakysiu tai per pirmą pokalbį – dar prieš sutariant kainą.",
     "Usually not. I connect the automation to what you already use: your website, e-mail, Excel or online shop (e.g. WooCommerce). If something can't be connected without changes, I'll tell you on the first call – before we agree on a price."),
    ("kieno bus duomenys?", "who owns the data?",
     "Jūsų. Klientų duomenys, dokumentai ir prieigos lieka Jūsų vardu. Prieš paleidimą parodau, kur duomenys saugomi ir kokie įrankiai (taip pat AI) juos apdoroja. Jūsų duomenų nenaudoju kitiems projektams.",
     "Yours. Customer data, documents and accounts stay in your name. Before launch I show you where the data is stored and which tools (including AI) process it. I don't use your data for other projects."),
    ("kas bus, jei kažkas sugenda?", "what if something breaks?",
     "Pirmas 30 dienų po paleidimo pataisymai nemokami. Vėliau taisau pagal sutartą valandinį įkainį arba pagal neprivalomą priežiūrą (nuo 49 €/mėn.), kai sistemą prižiūriu nuolat.",
     "Fixes are free for the first 30 days after launch. After that I fix things at an agreed hourly rate or under optional maintenance (from €49/mo), where I look after the system continuously."),
    ("kiek laiko tai užtrunka?", "how long does it take?",
     "Priklauso nuo apimties. Terminą pasakau po pokalbio ir įrašau į pasiūlymą kartu su fiksuota kaina. Didesnės sistemos daromos etapais, kad pirmą naudą pajustumėte anksčiau.",
     "It depends on the scope. I give you the timeline after our call and put it in the offer together with the fixed price. Larger systems are built in stages so you benefit sooner."),
    ("ar galima pradėti nuo mažo?", "can I start small?",
     "Taip, ir dažniausiai tai siūlau. Pradedame nuo vieno proceso, kuris atima daugiausia laiko, o kitus jungiame tik tada, kai pirmas pasiteisina.",
     "Yes, and that's usually what I suggest. We start with the one process that takes the most time and add others only once the first one pays off."),
    ("ar galima kartu su svetaine?", "can it come with a website?",
     "Taip. Svetainę ir automatizacijas kuriu pats, todėl registracija, užklausų forma ar AI asistentas gali būti svetainės dalis nuo pirmos dienos.",
     "Yes. I build both the website and the automation, so booking, an enquiry form or an AI assistant can be part of the website from day one."),
]
LD = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Pradžia", "item": "https://karylo.lt/"},
          {"@type": "ListItem", "position": 2, "name": "Automatizacijos", "item": URL}]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
          {"@type": "Question", "name": q[0].upper() + q[1:], "acceptedAnswer": {"@type": "Answer", "text": a}} for q, _, a, _ in FAQ]}]

CSS = """
.svc .hc-h1{margin:28px auto 22px}
.svc-lead{max-width:660px;margin:0 auto;font-size:18.5px;line-height:1.6;color:var(--ink-2)}
.svc-acts{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin-top:32px}
.svc-acts .btn .ne,.ac-acts .btn .ne{width:15px;height:15px}
.incl .h-note,.cases .h-note{max-width:620px;margin-top:12px;font-size:17px;line-height:1.6;color:var(--ink-3)}
/* ── demo pavyzdžiai ── */
.cases{padding:0 0 112px}
.acases{display:grid;gap:18px;margin-top:40px}
.acase{display:grid;grid-template-columns:1fr 1.12fr;gap:44px;align-items:center;padding:40px;border-radius:32px;background:#faf8f4;border:1px solid rgba(17,17,17,.07)}
.acase:nth-child(even) .ac-media{order:-1}
.ac-lab{display:flex;align-items:center;flex-wrap:wrap;gap:8px;font-size:14px;font-weight:600;color:var(--ink-2)}
.ac-tag{height:24px;line-height:22px;padding:0 10px;border-radius:999px;font-size:12.5px;font-weight:600;color:#1f6b3f;background:#e7f4ec;box-shadow:inset 0 0 0 1px rgba(31,107,63,.18)}
.ac-tag.is-demo{color:var(--accent-ink);background:var(--accent-soft);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--accent-strong) 22%,transparent)}
.acase h3{margin-top:14px;font-size:clamp(24px,2.3vw,30px);font-weight:600;line-height:1.15;letter-spacing:-0.035em}
.ac-p{margin-top:10px;font-size:16px;line-height:1.6;color:var(--ink-2)}
.acase .pr-list{margin:20px 0 26px}
.ac-acts{display:flex;flex-wrap:wrap;gap:10px}
.ac-acts .btn{height:44px;padding:0 18px;font-size:15px}
.ac-note{font-size:13.5px;color:var(--ink-3);margin-top:12px}
.ab{border-radius:14px;background:#f1f1f3;overflow:hidden;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 30px 60px -34px rgba(60,40,20,.4)}
.ab img{width:100%;height:auto}
/* dokumentai -> Excel (iliustracija, be skaičių) */
.mock{position:relative;border-radius:22px;background:#fff;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 30px 60px -34px rgba(60,40,20,.35);padding:28px}
.dx{display:grid;grid-template-columns:auto 34px 1fr;align-items:center;gap:14px}
.dx-files{display:grid;gap:10px}
.dfile{display:flex;align-items:center;gap:10px;height:52px;padding:0 14px 0 10px;border-radius:12px;background:var(--soft);font-size:13.5px;font-weight:600;white-space:nowrap}
.dfile b{display:grid;place-items:center;width:32px;height:32px;border-radius:8px;background:#fde2dc;color:#b23a2a;font-size:10px;letter-spacing:.04em}
.dx-arr{color:var(--ink-3)}
.dx-arr svg{width:26px;height:26px;stroke-width:1.8}
.sheet{border-radius:12px;overflow:hidden;box-shadow:0 0 0 1px rgba(17,17,17,.1)}
.sh-top{display:flex;align-items:center;gap:8px;height:34px;padding:0 12px;background:#1f7a4a;color:#fff;font-size:12.5px;font-weight:600}
.sh-row{display:grid;grid-template-columns:1.3fr 1fr 1fr 34px;border-top:1px solid #e6e6ea}
.sh-row span{height:30px;border-left:1px solid #eeeef1;display:flex;align-items:center;padding:0 8px}
.sh-row span:first-child{border-left:0}
.sh-row i{display:block;height:7px;width:70%;border-radius:4px;background:#e4e4e8}
.sh-head{background:#f6f6f8;font-size:11.5px;font-weight:600;color:var(--ink-2)}
.sh-row .ok{color:#1f8a4c;justify-content:center}
.sh-row .ok svg{width:15px;height:15px;stroke-width:2.6}
.mock-cap{margin-top:16px;font-size:13px;color:var(--ink-3)}
/* valdymo skydelis (iliustracija) */
.pnl{display:grid;grid-template-columns:150px 1fr;min-height:300px;padding:0}
.pnl-side{background:#141416;border-radius:22px 0 0 22px;padding:22px 14px;display:flex;flex-direction:column;gap:4px}
.pnl-side span{height:34px;display:flex;align-items:center;padding:0 12px;border-radius:9px;color:rgba(255,255,255,.7);font-size:13.5px;font-weight:500}
.pnl-side span.on{background:rgba(255,255,255,.12);color:#fff}
.pnl-main{padding:24px 24px 22px}
.pnl-h{display:flex;justify-content:space-between;align-items:center;font-size:15px;font-weight:600}
.pnl-save{height:32px;padding:0 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:12.5px;font-weight:600;display:inline-flex;align-items:center}
.pfld{margin-top:16px}
.pfld small{display:block;font-size:12px;font-weight:600;color:var(--ink-3);margin-bottom:6px}
.pfld div{height:38px;border-radius:10px;background:var(--soft);border:1px solid rgba(17,17,17,.08);display:flex;align-items:center;padding:0 12px}
.pfld div i{display:block;height:7px;border-radius:4px;background:#d9d9de}
.pfld.is-focus div{background:#fff;border-color:var(--ink)}
.pnl-ver{margin-top:18px;display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--ink-3)}
.pnl-ver svg{width:15px;height:15px;stroke-width:1.8}
/* kainos: 3 kortelės */
.prices.p3{grid-template-columns:repeat(3,1fr);max-width:none;margin:0}
.p3 .price{padding-top:44px}
.p3 .price-main h3{background:none;padding:0}
.pr-pop{display:inline-block;margin-left:8px;height:24px;line-height:24px;padding:0 10px;border-radius:999px;background:var(--ink);color:#fff;font-size:12px;font-weight:600;vertical-align:2px}
.p3 .pr-num{font-size:32px}
.pr-strip{max-width:900px;margin:22px auto 0;text-align:center;font-size:15px;line-height:1.6;color:var(--ink-2)}
#duk{padding-top:104px}
@media(max-width:980px){
  .acase{grid-template-columns:1fr;gap:28px;padding:30px}
  .acase:nth-child(even) .ac-media{order:0}
  .prices.p3{grid-template-columns:1fr;max-width:520px;margin:0 auto}
}
@media(max-width:560px){
  .svc-lead{font-size:17px}.svc-acts .btn{width:100%}
  .acase{padding:22px 18px;border-radius:26px}
  .ac-acts .btn{width:100%}
  .mock{padding:18px}
  .dx{grid-template-columns:1fr;gap:10px}
  .dx-arr{justify-self:center;transform:rotate(90deg)}
  .pnl{grid-template-columns:1fr;padding:0}
  .pnl-side{flex-direction:row;overflow-x:auto;border-radius:22px 22px 0 0;padding:10px}
  .pnl-side span{flex:none}
  .cases{padding-bottom:72px}
}
"""


def sp(lt, en):
    return f'<span data-en="{en}">{lt}</span>'


def li(lt, en):
    return f'<li>{ICO["chk"]}{sp(lt, en)}</li>'


def hero():
    return f"""<section class="hero svc" id="pradzia">
  <div class="glow" aria-hidden="true"></div>
  <div class="wrap">
    <p class="avail"><i class="pulse" aria-hidden="true"></i><span data-en="Websites and automation from one person">Svetainės ir automatizacijos iš vieno žmogaus</span></p>
    <h1 class="hc-h1">
      <span class="ln" data-en="The system does the routine,">Rutiną daro sistema,</span>
      <span class="ln" data-en="you do your work.">o Jūs – savo darbą.</span>
    </h1>
    <p class="svc-lead" data-en="Bookings, enquiries, invoices and reminders are handled automatically – even when you're not working. I build the website and the automation myself, so they work together from day one.">Registracijos, užklausos, sąskaitos ir priminimai tvarkomi savaime – net kai Jūs nedirbate. Svetainę ir automatizaciją kuriu pats, todėl jos veikia kartu nuo pirmos dienos.</p>
    <div class="svc-acts">
      <a href="#" data-quote-open class="btn btn-grad">{ICO["cal"]}<span data-en="Free trial">Nemokamas bandymas</span></a>
      <a href="https://karyloautomationdemo.vercel.app" target="_blank" rel="noopener" class="btn btn-dark"><span data-en="Try the demo">Išbandyti demo</span>{NE}</a>
    </div>
  </div>
</section>
"""


WHAT_ICO = {
    "chat": svg('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>'),
    "calc": svg('<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h.01M12 19h.01M16 19h.01"/>'),
    "sheet": svg('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8M12 11v8"/>'),
    "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
    "panel": svg('<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>'),
    "bell": svg('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>'),
}
WHAT = [("chat", ("#ffe1c9", "#b4521c"), "Registracija internetu ir AI asistentas", "Online booking and an AI assistant",
         "Atsako į klientų klausimus visą parą, užrašo klientą į laiką ir iškart praneša Jums.",
         "Answers customer questions around the clock, books the customer in and lets you know straight away."),
        ("calc", ("#fff0c2", "#946500"), "Kainos skaičiuoklė su užklausa", "Price calculator with an enquiry",
         "Klientas pats pasiskaičiuoja orientacinę kainą, o Jūs gaunate užklausą su visais duomenimis.",
         "Customers work out an estimate themselves, and you receive the enquiry with all the details."),
        ("sheet", ("#dcefe2", "#2f7a4f"), "Dokumentai į Excel", "Documents into Excel",
         "AI perskaito PDF ir sąskaitas, o reikalingi duomenys sugula į Jūsų Excel šabloną.",
         "AI reads PDFs and invoices, and the data you need lands in your own Excel template."),
        ("mail", ("#ffdcdf", "#b23a55"), "Automatiniai laiškai klientams", "Automatic customer emails",
         "Patvirtinimai, instrukcijos prieš atvykstant, dovanų kuponai – išsiunčiami be Jūsų.",
         "Confirmations, before-you-arrive instructions, gift vouchers – sent without you lifting a finger."),
        ("panel", ("#efe3cc", "#76572a"), "Valdymo skydelis", "Admin panel",
         "Kainas, tekstus ir nuotraukas keičiate patys – be programuotojo.",
         "You change prices, copy and photos yourself – no developer needed."),
        ("bell", ("#ffd8cb", "#b8452a"), "Priminimai", "Reminders",
         "Klientui – prieš vizitą, Jums – apie naujas registracijas.",
         "For the customer before the visit, for you about new bookings.")]


def what():
    cards = "\n      ".join(
        f'<div class="icard"><i style="--c:{c[0]};--s:{c[1]}">{WHAT_ICO[k]}</i><h3 data-en="{he}">{h}</h3><p data-en="{pe}">{p}</p></div>'
        for k, c, h, he, p, pe in WHAT)
    return f"""<section class="incl" id="ka-automatizuoju">
  <div class="wrap">
    <h2 class="h2 fade" data-en="What I automate.">Ką automatizuoju.</h2>
    <p class="h-note fade" data-en="The work that repeats every day and takes time away from customers.">Darbus, kurie kartojasi kasdien ir atima laiką nuo klientų.</p>
    <div class="igrid fade">
      {cards}
    </div>
  </div>
</section>
"""


def browser(src, dom, alt, w, h):
    return (f'<div class="ab"><div class="b-bar"><i></i><i></i><i></i><span class="b-url">{dom}</span></div>'
            f'<img src="darbai/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></div>')


def mock_panel():
    side = "".join(f'<span{" class=\"on\"" if i == 0 else ""} data-en="{en}">{lt}</span>' for i, (lt, en) in
                   enumerate((("Kainos", "Prices"), ("Tekstai", "Copy"), ("Nuotraukos", "Photos"), ("Kontaktai", "Contacts"))))
    hist = svg('<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l3 2"/>')
    return f"""<div class="mock pnl" aria-hidden="true">
        <div class="pnl-side">{side}</div>
        <div class="pnl-main">
          <div class="pnl-h"><span data-en="Prices">Kainos</span><span class="pnl-save" data-en="Save">Išsaugoti</span></div>
          <div class="pfld"><small data-en="Service">Paslauga</small><div><i style="width:46%"></i></div></div>
          <div class="pfld is-focus"><small data-en="Price">Kaina</small><div><i style="width:22%;background:var(--ink)"></i></div></div>
          <div class="pfld"><small data-en="Note">Pastaba</small><div><i style="width:64%"></i></div></div>
          <p class="pnl-ver">{hist}<span data-en="Version history – a mistake can be undone">Versijų istorija – klaidą galima atšaukti</span></p>
        </div>
      </div>"""


# Igno sprendimas 2026-10-31: jokių tikrų klientų/projektų – tik demo
CASES = [
    dict(lab=("Auto detailingo studija · išgalvotas verslas", "Car detailing studio · made-up business"), tag=("gyvas demo", "live demo"), demo=True,
         h=("AI registracijos asistentas", "AI booking assistant"),
         p=("Parašykite kaip klientas – asistentas atsako ir užrašo Jus į laiką. Verslas išgalvotas, sistema veikia.",
            "Write as a customer would – the assistant answers and books you in. The business is made up; the system works."),
         li=[("Atsako apie paslaugas, kainas ir darbo laiką", "Answers about services, prices and opening hours"),
             ("Užrašo vardą, telefoną, paslaugą ir laiką", "Records the name, phone, service and time"),
             ("Registracija iškart atsiranda savininko skydelyje", "The booking appears in the owner's panel straight away")],
         acts=[("https://karyloautomationdemo.vercel.app", "Išbandyti demo", "Try the demo", "btn-dark")],
         media=lambda: browser("auto-asistentas.jpg", "karyloautomationdemo.vercel.app", "AI asistento demo: pokalbis su klientu ir registracija savininko skydelyje", 1000, 422)),
    dict(lab=("Paslaugų verslas · iliustracija", "Service business · illustration"), tag=("demo", "demo"), demo=True,
         h=("Valdymo skydelis", "Admin panel"),
         p=("Svetainės turinį verslas keičia pats, prisijungęs slaptažodžiu – be programuotojo ir be WordPress.",
            "The business edits its own website content after logging in with a password – no developer and no WordPress."),
         li=[("Kainos, tekstai, kontaktai ir nuotraukos", "Prices, copy, contacts and photos"),
             ("Pakeitimai svetainėje matosi iškart", "Changes show on the website straight away"),
             ("Saugomos ankstesnės versijos – klaidą galima atšaukti", "Earlier versions are kept – a mistake can be undone")],
         acts=[("#", "Parodyti gyvai", "Show me live", "btn-dark quote")],
         media=mock_panel),
]


def cases():
    out = []
    for c in CASES:
        tag = f'<span class="ac-tag{" is-demo" if c["demo"] else ""}" data-en="{c["tag"][1]}">{c["tag"][0]}</span>'
        acts = ""
        for href, lt, en, cls in c["acts"]:
            if "quote" in cls:
                acts += f'<a href="#" data-quote-open class="btn btn-dark">{sp(lt, en)}</a>'
            else:
                acts += f'<a href="{href}" target="_blank" rel="noopener" class="btn {cls}">{sp(lt, en)}{NE}</a>'
        note = f'<p class="ac-note" data-en="{c["note"][1]}">{c["note"][0]}</p>' if c.get("note") else ""
        out.append(f"""    <article class="acase fade">
      <div class="ac-txt">
        <p class="ac-lab"><span data-en="{c["lab"][1]}">{c["lab"][0]}</span>{tag}</p>
        <h3 data-en="{c["h"][1]}">{c["h"][0]}</h3>
        <p class="ac-p" data-en="{c["p"][1]}">{c["p"][0]}</p>
        <ul class="pr-list">{"".join(li(a, b) for a, b in c["li"])}</ul>
        {f'<div class="ac-acts">{acts}</div>' if acts else ""}{note}
      </div>
      <div class="ac-media">{c["media"]()}</div>
    </article>""")
    return f"""<section class="cases" id="pavyzdziai">
  <div class="wrap">
    <h2 class="h2 fade" data-en="What it looks like.">Kaip tai atrodo.</h2>
    <p class="h-note fade" data-en="Two demos: one you can try yourself, and one I'll show you live on a call.">Du demo: vieną galite išbandyti patys, kitą parodysiu gyvai per pokalbį.</p>
    <div class="acases">
{chr(10).join(out)}
    </div>
  </div>
</section>
"""


STEP_ICO = [svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
            svg('<path d="M9 2h6M10 2v6L4.5 18a2 2 0 0 0 1.7 3h11.6a2 2 0 0 0 1.7-3L14 8V2"/><path d="M7 15h10"/>'),
            svg('<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>'),
            svg('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>')]
STEPS = [("15 min.", "15 min", "Pokalbis", "A call",
          "Papasakojate, kas atima daugiausia laiko. Išrenkame vieną procesą pradžiai.", "You tell me what takes the most time. We pick one process to start with."),
         ("0 €", "€0", "Nemokamas bandymas", "Free trial",
          "Su vienu Jūsų pavyzdžiu – dokumentu, užklausa ar užsakymu – parodau, kaip tai veiktų.", "With one example of yours – a document, an enquiry or an order – I show you how it would work."),
         ("Prieš pradedant", "Before we start", "Fiksuota kaina", "Fixed price",
          "Kainą ir terminą gaunate raštu. 50 % patvirtinus, 50 % paleidus.", "You get the price and timeline in writing. 50% on approval, 50% at launch."),
         ("30 d. pataisymai", "30 days of fixes", "Paleidimas", "Launch",
          "Sistema pradeda dirbti. 30 dienų po paleidimo pataisymai – nemokamai.", "The system goes live. Fixes are free for 30 days after launch.")]

# KAINOS: laukia Igno – placeholder intervalai iš užduoties
PRICES = [("Vienas procesas", "One process", "500–1&nbsp;200&nbsp;€", "€500–1,200", False,
           [("Pvz. registracija su AI asistentu arba dokumentai į Excel", "E.g. booking with an AI assistant or documents into Excel"),
            ("Nemokamas bandymas su Jūsų pavyzdžiu", "Free trial on your own example"), ("30 d. nemokamų pataisymų", "30 days of free fixes")]),
          ("Keli sujungti procesai", "Several connected processes", "1&nbsp;500–3&nbsp;500&nbsp;€", "€1,500–3,500", True,
           [("Pvz. registracija + priminimai + laiškai klientams", "E.g. booking + reminders + customer emails"),
            ("Sujungiama su Jūsų svetaine ir el. paštu", "Connected to your website and e-mail"),
            ("Valdymo skydelis, jei norite keisti patys", "An admin panel if you want to edit things yourself"),
            ("30 d. nemokamų pataisymų", "30 days of free fixes")]),
          ("Individuali sistema", "Custom system", "nuo 4&nbsp;000&nbsp;€", "from €4,000", False,
           [("Kai procesų daug arba reikia savos vidinės sistemos", "When there are many processes or you need your own internal system"),
            ("Daroma etapais, kiekvienas su savo kaina", "Built in stages, each with its own price"), ("30 d. nemokamų pataisymų", "30 days of free fixes")])]


def process():
    steps = "\n      ".join(
        f'<li class="step{" on" if i == 1 else ""}" data-i="{i}"><span class="s-ico">{STEP_ICO[i]}</span><span class="s-time" data-en="{te}">{t}</span>'
        f'<b data-en="{he}">{h}</b><p data-en="{pe}">{p}</p></li>' for i, (t, te, h, he, p, pe) in enumerate(STEPS))
    cards = []
    for t, te, pr, pre, main, items in PRICES:
        pop = '<span class="pr-pop" data-en="most common">dažniausiai</span>' if main else ""
        btn = (f'<a href="#" data-quote-open class="btn btn-grad pr-btn"><span data-en="Free trial">Nemokamas bandymas</span></a>' if main else
               f'<a href="#" data-quote-open class="btn btn-text"><span data-en="Ask for a price">Sužinoti kainą</span></a>')
        cards.append(f"""<div class="price{" price-main" if main else ""}">
        <h3><span data-en="{te}">{t}</span>{pop}</h3>
        <p class="pr-num"><span data-en="{pre}">{pr}</span></p>
        <p class="pr-sub" data-en="one-off, price fixed before we start">vienkartinai, kaina fiksuojama prieš pradedant</p>
        <ul class="pr-list">{"".join(li(a, b) for a, b in items)}</ul>
        <div class="pr-acts">{btn}</div>
      </div>""")
    return f"""<section class="process" id="procesas">
  <div class="wrap">
    <h2 class="h2 fade" data-en="How it works. Price fixed before we start.">Kaip tai vyksta. Kaina fiksuojama prieš pradedant.</h2>
    <ol class="steps fade" id="steps">
      {steps}
    </ol>
    <!-- KAINOS: laukia Igno -->
    <div class="prices p3 fade" id="kainos">
      {"".join(cards)}
    </div>
    <p class="pr-strip fade" data-en="Maintenance is optional – from €49/mo. Payment: 50% on approval, 50% at launch.">Priežiūra – neprivaloma, nuo 49&nbsp;€/mėn. Mokėjimas: 50 % patvirtinus, 50 % paleidus.</p>
    <!-- /KAINOS -->
  </div>
</section>
"""


PLUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'


def faq():
    items = [f"""<div class="faq-item">
          <button class="faq-q" aria-expanded="false">
            <span data-en="{qe}">{q}</span>
            <span class="faq-icon">{PLUS}</span>
          </button>
          <div class="faq-a"><div class="faq-a-inner" data-en="{ae}">{a}</div></div>
        </div>""" for q, qe, a, ae in FAQ]
    col = lambda xs: '<div class="faq-col">' + "\n".join(xs) + "</div>"
    return f"""<section class="faq" id="duk">
  <div class="wrap">
    <h2 class="h2 faq-h fade" data-en="Frequently asked questions">Dažni klausimai</h2>
    <div class="faq-grid fade">{col(items[:3])}{col(items[3:])}</div>
  </div>
</section>
"""


def cta():
    """inline forma (ta pati kaip tituliniame), tik tekstai apie automatizaciją"""
    h = talk()
    for a, b in [('data-en="First concept €0">Pirmas variantas 0 €', 'data-en="Trial €0">Bandymas 0 €'),
                 ('data-en="60+ projects">60+ darbų', 'data-en="Websites + automation">Svetainės + automatizacijos'),
                 ('data-en="Let\'s start with a call.">Pradėkime nuo pokalbio.', 'data-en="Let\'s start with one process.">Pradėkime nuo vieno proceso.'),
                 ('data-en="I make the first concept for free. Leave your details – within 24 hours I\'ll get back to you and we\'ll set up a 15-minute call.">Pirmą variantą padarau nemokamai. Palikite kontaktus – per 24 val. susisieksiu ir sutarsime 15 min. pokalbį.',
                  'data-en="Tell me what takes the most time. I\'ll get back to you within 24 hours, and I\'ll do the trial on your own example for free.">Parašykite, kas atima daugiausia laiko. Per 24 val. susisieksiu, o bandymą su Jūsų pavyzdžiu padarysiu nemokamai.'),
                 ('data-en="Get a free first concept">Gauti nemokamą pirmą variantą', 'data-en="Get a free trial">Gauti nemokamą bandymą'),
                 ('data-en="I\'ll use your contacts only for your website.">Kontaktus naudosiu tik dėl Jūsų svetainės.',
                  'data-en="I\'ll use your contacts only for your enquiry.">Kontaktus naudosiu tik dėl Jūsų užklausos.')]:
        assert a in h, a
        h = h.replace(a, b, 1)
    return h


# užklausos modalas: „automatizacija“ variantas ir pažymimas automatiškai šiame puslapyje
CHIP_OLD = '<button type="button" class="chip" data-val="Vizitinė svetainė (1 psl.)">'
CHIP_NEW = '<button type="button" class="chip" data-val="Automatizacija"><span data-en="automation">automatizacija</span></button>\n          ' + CHIP_OLD
PRESELECT_JS = """<script>
/* /automatizacijos: atidarius užklausos formą, „automatizacija“ jau pažymėta (modalas formą išvalo – todėl po jo) */
document.addEventListener('click', function(e){
  if(!(e.target.closest && e.target.closest('[data-quote-open]'))) return;
  setTimeout(function(){ var c = document.querySelector('#quoteModal .chip[data-val="Automatizacija"]'); if(c) c.classList.add('selected'); }, 0);
});
</script>
"""


PREVIEW_HOME = "/v16"  # titulinio preview su automatizacijomis (build_index_auto.py)


def preview(html):
    """noindex; logotipas/pradžia -> preview titulinis, /automatizacijos lieka, visa kita -> gyvas karylo.lt"""
    html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex,nofollow">\n'
                        "<script>window.KARYLO_BASE = 'https://karylo.lt';</script>\n<meta name=\"viewport\"", 1)  # finder/analizatorius -> gyvas
    html = html.replace('href="/"', 'href="@HOME@"').replace('href="/#', 'href="@HOME@#')
    html = re.sub(r'href="/(?!automatizacijos|favicon|apple-touch)', 'href="https://karylo.lt/', html)
    html = html.replace("@HOME@", PREVIEW_HOME)
    return html.replace("fetch('/api/chat'", "fetch('https://karylo.lt/api/chat'")  # ponytail: be CORS nepavyks -> chatboto atsarginiai atsakymai


def build():
    ld ="\n".join('<script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=2) + "\n</script>" for x in LD)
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
{ld}"""
    body = "".join([hero(), what(), cases(), process(), faq(), cta()])
    nav = K.nav().replace('<a href="/paslaugos" data-en="Services">Paslaugos</a>',
                          '<a href="/paslaugos" data-en="Services">Paslaugos</a><a href="/automatizacijos" class="is-active" aria-current="page" data-en="Automation">Automatizacijos</a>', 1)
    nav = nav.replace('href="/#patikra" class="nav-check"', 'href="/analize" class="nav-check"', 1)  # kaip gyvame (10-27 rankinė pataisa)
    mm = K.mobile_menu("automatizacijos")
    m_old = '<a class="m-link" href="/paslaugos" data-en="services">paslaugos</a>'
    assert "/automatizacijos" in nav and m_old in mm
    mm = mm.replace(m_old, m_old + '\n  <a class="m-link is-active" aria-current="page" href="/automatizacijos" data-en="automation">automatizacijos</a>', 1)
    tail = K.tail(EN_T, EN_D)
    f_old = '<a href="/paslaugos" data-en="services">paslaugos</a>'
    assert f_old in tail and CHIP_OLD in tail
    tail = tail.replace(f_old, f_old + '\n          <a href="/automatizacijos" data-en="automation">automatizacijos</a>', 1).replace(CHIP_OLD, CHIP_NEW, 1)
    # šaltinis laiške ir WhatsApp žinutėje
    tail = tail.replace("'Nauja užklausa (titulinio forma) — karylo.lt'", "'Nauja užklausa (automatizacijos) — karylo.lt'")
    tail = tail.replace("Sveiki, užpildžiau formą karylo.lt.", "Sveiki, užpildžiau formą karylo.lt (automatizacijos).")
    html = "".join([K.head(meta, CSS), nav, mm, '<main id="turinys">\n', body, "</main>\n\n", tail, PRESELECT_JS, "</body>\n</html>\n"])
    html = K.absolutize(html)
    K.check(html, "/automatizacijos")
    vis = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", "", html, flags=re.S)
    for bad in ("Smart Wash", "Smartwash", "smartwash", "Audri", "Vijoklių", "nrg-isvestys", "TODO", "Keturra", "keturra", "kadastr", "Kadastr", "Energinio", "tikras klientas", "tikras projektas", "Tikri pavyzd"):
        assert bad not in vis, bad
    assert html.count("<!-- KAINOS: laukia Igno -->") == 1 and len(TITLE) <= 65 and len(DESC) <= 170, (len(TITLE), len(DESC))
    if PROD:
        out = os.path.join(K.SITE_DIR, "automatizacijos.html")
    else:
        # preview: noindex, visos vidinės nuorodos -> gyvas karylo.lt (preview projekte kitų puslapių nėra)
        html = preview(html)
        out = os.path.join(PREVIEW_DIR, "automatizacijos.html")
    open(out, "w", encoding="utf-8", newline=chr(10)).write(html)
    print(out, len(html))


if __name__ == "__main__":
    build()

# TODO prieš --prod (po Igno „taip“): nav „Automatizacijos“ visuose puslapiuose (base.nav / v14 NAV + perbuildinti: build_index,
# build_paslaugos, reskin, land/build, blog/build), FOOT_MORE nuoroda (chrome15), vercel.json rewrite /automatizacijos,
# sitemap.xml įrašas, api/chat.js SYSTEM_PROMPT („tik svetainės“ -> + automatizacijos).
