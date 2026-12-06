"""Užsienio lietuvių verslo puslapiai (2026-11-01): Anglija, Airija, Norvegija, Švedija.
Tas pats kelias kaip miestų puslapiai: senas (pre-v15) maketas -> reskin() -> site19 fazė 2 (v19 apvalkalas).
Visi tekstai – (LT, EN) poros; turinys – abroad.py."""
import json
from tpl import a, sp, h2, work, CHK, CAL, TEL, WA, ARR, MAIL, PLUS
from tpl2 import faq, SITE, OG
from common import REAL_SIAURES, REAL_DNL, REAL_IRM

RATE_DATE = "2026-10-30"  # ECB euro foreign exchange reference rates (eurofxref-daily.xml)
COUNTRIES = [("Jungtinė Karalystė", "United Kingdom"), ("Airija", "Ireland"), ("Norvegija", "Norway"), ("Švedija", "Sweden"), ("Kita šalis", "Other country")]


def hero(d):
    chips = "\n          ".join(f'<span class="chip-mini" data-en="{a(c[1])}">{c[0]}</span>' for c in d["chips"])
    rows = "".join(f'<div class="spec-row"><span class="k" data-en="{a(k[1])}">{k[0]}</span><span class="v" data-en="{a(v[1])}">{v[0]}</span></div>'
                   for k, v in d["card_rows"])
    return f"""<section class="page-hero">
  <div class="wrap">
    <div class="ph-grid">
      <div>
        <span class="chip-pill"><span class="dot"></span>{sp(d["pill"])}</span>
        <h1>{sp(d["h1"][0])} {sp(d["h1"][1])}</h1>
        <p class="lead" data-en="{a(d["lead"][1])}">{d["lead"][0]}</p>
        <div class="actions">
          <a href="#forma" class="btn btn-grad">{CAL}<span data-en="Get a free first concept">Gauti nemokamą pirmą variantą</span></a>
          <a href="https://wa.me/37060925279" target="_blank" rel="noopener" class="btn btn-soft">{WA}<span data-en="WhatsApp in Lithuanian">WhatsApp lietuviškai</span></a>
        </div>
        <div class="hero-facts">
          {chips}
        </div>
      </div>
      <div class="spec-card on-dark">
        <div class="spec-head">{sp(d["card"], "sl")}<span class="chip-mini" data-en="2026 prices">2026 kainos</span></div>
        {rows}
        <a class="spec-cta" href="#forma"><span data-en="Get a free first concept">Gauti nemokamą pirmą variantą</span><span aria-hidden="true">→</span></a>
      </div>
    </div>
  </div>
</section>
"""


def problems(d):
    cards = []
    for c in d["probs"]:
        li = "".join(f"<li>{CHK}{sp(x)}</li>" for x in c["li"])
        cards.append(f"""      <div class="pcard">
        <div class="pcard-top"><h3 data-en="{a(c["h"][1])}">{c["h"][0]}</h3><span class="chip-mini" data-en="{a(c["tag"][1])}">{c["tag"][0]}</span></div>
        <p data-en="{a(c["p"][1])}">{c["p"][0]}</p>
        <ul class="incl-list">{li}</ul>
      </div>""")
    return f"""<section class="sec sec-gray fade" id="klientai">
  <div class="wrap">
    <div class="sec-head">
      {h2(d["prob_h2"])}
      <p class="h-note" data-en="{a(d["prob_note"][1])}">{d["prob_note"][0]}</p>
    </div>
    <div class="cards3">
{chr(10).join(cards)}
    </div>
  </div>
</section>
"""


def gets(d):
    li = "".join(f'<li>{CHK}<span><b data-en="{a(b[1])}">{b[0]}</b> <span data-en="{a(r[1])}">{r[0]}</span></span></li>' for b, r in d["gets"])
    steps = "".join(f'<div class="pay-step"><span class="ps-num">{n}</span><span class="ps-txt">{sp(t, "ps-title")}{sp(w, "ps-when")}</span><span class="ps-amount">{amt}</span></div>'
                    for n, (t, w, amt) in enumerate(d["steps"], 1))
    return f"""<section class="sec fade" id="ka-gaunate">
  <div class="wrap">
    <div class="sec-head">
      {h2(d["get_h2"])}
      <p class="h-note" data-en="{a(d["get_note"][1])}">{d["get_note"][0]}</p>
    </div>
    <div class="extras-grid">
      <div class="extras-box">
        <h3 data-en="Included in the price">Įskaičiuota į kainą</h3>
        <p class="eb-sub" data-en="{a(d["get_sub"][1])}">{d["get_sub"][0]}</p>
        <ul class="incl-list">{li}</ul>
      </div>
      <div class="pay-card">
        <div class="pc-label" data-en="How it goes – 3 steps">Kaip tai vyksta – 3 žingsniai</div>
        {steps}
        <p class="pay-foot" data-en="Until you approve the first concept you pay nothing. The price is agreed before we start and does not change during the work.">Kol nepatvirtinate pirmo varianto, nemokate nieko. Kaina sutariama prieš pradedant ir darbų eigoje nesikeičia.</p>
      </div>
    </div>
  </div>
</section>
"""


def _price_card(title, chip, big, loc, note, desc, li, feat):
    lis = "".join(f"<li>{CHK}{sp(x)}</li>" for x in li)
    loc_html = f'<div class="ab-loc" data-en="{a(loc[1])}">{loc[0]}</div>' if loc else ""
    return f"""      <div class="price-card{" dark on-dark" if feat else ""}">
        <div class="pc-top"><h3 data-en="{a(title[1])}">{title[0]}</h3><span class="chip-mini" data-en="{a(chip[1])}">{chip[0]}</span></div>
        <div class="pc-range">{big}</div>
        {loc_html}
        <div class="pc-note" data-en="{a(note[1])}">{note[0]}</div>
        <p class="pc-desc" data-en="{a(desc[1])}">{desc[0]}</p>
        <div class="pc-line"></div>
        <ul class="pc-list">{lis}</ul>
        <div class="pc-btns-1"><a href="#forma" class="btn btn-grad">{CAL}<span data-en="Get a free first concept">Gauti nemokamą pirmą variantą</span></a></div>
      </div>"""


def _cmp(c):
    rows = "".join(f'<div class="ab-cmp-row"><span data-en="{a(k[1])}">{k[0]}</span><b data-en="{a(v[1])}">{v[0]}</b></div>' for k, v in c["rows"])
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{n}</a> <span data-en="{a(w[1])}">{w[0]}</span></li>' for n, u, w in c["src"])
    return f"""    <div class="ab-cmp">
      <h3 data-en="{a(c["h"][1])}">{c["h"][0]}</h3>
      {rows}
      <div class="ab-cmp-row ab-cmp-us"><span data-en="{a(c["us"][0][1])}">{c["us"][0][0]}</span><b data-en="{a(c["us"][1][1])}">{c["us"][1][0]}</b></div>
      <p class="ab-cmp-note" data-en="{a(c["note"][1])}">{c["note"][0]}</p>
      <ul class="ab-src">{src}</ul>
    </div>"""


def prices(d):
    site = _price_card(("Svetainė", "Website"), ("vienkartinai", "one-time"), '<span class="pc-from-in" data-en="from">nuo</span>990<span class="cur">€</span>',
                       d["loc_price"], ("50 % avansu, 50 % paleidus", "50% deposit, 50% at launch"), d["site_desc"], d["site_li"], False)
    care = _price_card(("Priežiūra", "Care"), ("nebūtina", "optional"), '25<span class="cur">€/mėn.</span>', d["loc_care"],
                       ("galite atsisakyti bet kada", "cancel any time"),
                       ("Smulkūs tekstų, kainų ir nuotraukų pakeitimai, techninė priežiūra ir pagalba, kai ko nors reikia. Be jos svetainė vis tiek lieka Jūsų.",
                        "Small changes to texts, prices and photos, technical upkeep and help when you need something. Without it the site is still yours."),
                       [("Pakeitimai pagal Jūsų prašymą", "Changes when you ask"), ("Techninė priežiūra ir atnaujinimai", "Technical upkeep and updates"), ("Bendravimas lietuviškai", "Communication in Lithuanian")], True)
    why = "".join(f"<li>{CHK}{sp(x)}</li>" for x in d["why_li"])
    cmp_html = _cmp(d["cmp"]) if d.get("cmp") else ""
    return f"""<section class="sec fade" id="kaina">
  <div class="wrap">
    <div class="sec-head">
      {h2(d["price_h2"])}
      <p class="h-note" data-en="{a(d["price_note"][1])}">{d["price_note"][0]}</p>
    </div>
    <div class="price-grid-2">
{site}
{care}
    </div>
    <div class="ab-why-grid{" ab-why-solo" if not cmp_html else ""}">
    <div class="ab-why">
      <h3 data-en="Why not the Lithuanian price?">Kodėl ne Lietuvos kaina?</h3>
      <p data-en="{a(d["why_p"][1])}">{d["why_p"][0]}</p>
      <ul class="incl-list">{why}</ul>
    </div>
{cmp_html}
    </div>
  </div>
</section>
"""


def proof(d):
    works = "".join(work(w) for w in (REAL_SIAURES, REAL_DNL, REAL_IRM))
    return f"""<section class="sec sec-gray fade" id="darbai">
  <div class="wrap">
    <div class="sec-head">
      {h2((("Mūsų darbai, kuriuos galite", "Our work you can"), ("atsidaryti patys.", "open yourself.")))}
      <p class="h-note" data-en="{a(d["proof_p"][1])}">{d["proof_p"][0]}</p>
    </div>
    <div class="works-grid works-grid-3">
      {works}
    </div>
    <div class="works-cta" style="gap:10px;flex-wrap:wrap">
      <a href="/darbai" class="btn btn-soft"><span data-en="See all work">Pamatyti visus darbus</span></a>
    </div>
  </div>
</section>
"""


def _opt(c, sel):
    return f'<option value="{c[0]}"{" selected" if c[0] == sel else ""} data-en="{a(c[1])}">{c[0]}</option>'


def form(d):
    opts = "".join(_opt(c, d["country"][0]) for c in COUNTRIES)
    return f"""<section class="sec fade" id="forma">
  <div class="wrap">
    <div class="contact-grid">
      <div>
        {h2((("Pirmas variantas –", "The first concept –"), ("nemokamai.", "free of charge.")))}
        <p data-en="{a(d["cta_p"][1])}">{d["cta_p"][0]}</p>
        <div class="contact-card ab-contacts">
          <a class="contact-row" href="https://wa.me/37060925279" target="_blank" rel="noopener"><span class="ic">{WA}</span><span><span class="lab">WhatsApp</span><span class="val" data-en="+370 609 25279 – message us">+370 609 25279 – rašykite</span></span></a>
          <a class="contact-row" href="tel:+37060925279"><span class="ic">{TEL}</span><span><span class="lab" data-en="phone">Telefonas</span><span class="val">+370 609 25279</span></span></a>
          <a class="contact-row" href="mailto:info@karylo.lt"><span class="ic">{MAIL}</span><span><span class="lab" data-en="email">El. paštas</span><span class="val">info@karylo.lt</span></span></a>
        </div>
      </div>
      <div class="ab-form-card">
        <form id="abForm" novalidate data-page="{d["path"]}">
          <h3 data-en="Tell us briefly about your business">Trumpai apie Jūsų verslą</h3>
          <div class="ab-f"><label for="abName" data-en="Name">Vardas</label><input id="abName" name="Vardas" type="text" autocomplete="name" required data-ph-lt="Jūsų vardas" data-ph-en="Your name" placeholder="Jūsų vardas"></div>
          <div class="ab-f"><label for="abWhat" data-en="What do you do?">Ką dirbate?</label><input id="abWhat" name="Veikla" type="text" required data-ph-lt="{a(d["ph_what"][0])}" data-ph-en="{a(d["ph_what"][1])}" placeholder="{a(d["ph_what"][0])}"></div>
          <div class="ab-f"><label for="abCountry" data-en="Country">Šalis</label><select id="abCountry" name="Šalis">{opts}</select></div>
          <div class="ab-f2">
            <div class="ab-f"><label for="abTel" data-en="Phone (local or +370)">Telefonas (vietinis arba +370)</label><input id="abTel" name="Telefonas" type="tel" autocomplete="tel" inputmode="tel" data-ph-lt="{a(d["ph_tel"])}" data-ph-en="{a(d["ph_tel"])}" placeholder="{a(d["ph_tel"])}"></div>
            <div class="ab-f"><label for="abMail" data-en="Email">El. paštas</label><input id="abMail" name="El. paštas" type="email" autocomplete="email" data-ph-lt="vardas@imone.com" data-ph-en="name@company.com" placeholder="vardas@imone.com"></div>
          </div>
          <input type="text" name="_honey" class="ab-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
          <p class="ab-hint" id="abHint" data-en="A phone number or an email is enough.">Užtenka telefono arba el. pašto.</p>
          <p class="ab-err" id="abErr" role="alert" hidden></p>
          <button type="submit" class="btn btn-grad ab-submit">{ARR}<span data-en="Get a free first concept">Gauti nemokamą pirmą variantą</span></button>
          <p class="ab-priv"><span data-en="We use your details only to contact you.">Duomenis naudojame tik tam, kad su Jumis susisiektume.</span> <a href="/privatumo-politika" data-en="Privacy policy">Privatumo politika</a></p>
        </form>
        <div class="ab-ok" id="abOk" hidden tabindex="-1">
          <span class="ab-ok-ic" aria-hidden="true">{CHK}</span>
          <h3 data-en="Thank you – we got it.">Ačiū – gavome.</h3>
          <p data-en="We will get back to you in Lithuanian – by phone, WhatsApp or email, whichever you left.">Susisieksime lietuviškai – telefonu, WhatsApp ar el. paštu, pagal tai, ką nurodėte.</p>
          <a href="https://wa.me/37060925279" target="_blank" rel="noopener" class="btn btn-soft">{WA}<span data-en="In a hurry? WhatsApp">Skubu? WhatsApp</span></a>
        </div>
      </div>
    </div>
  </div>
</section>
<script>
/* Užsienio puslapių forma: tas pats kanalas kaip kitos karylo.lt formos (FormSubmit AJAX -> info@karylo.lt). */
(function(){{
  var f = document.getElementById('abForm'); if(!f) return;
  var ok = document.getElementById('abOk'), err = document.getElementById('abErr'), btn = f.querySelector('.ab-submit');
  function en(){{ return (document.documentElement.lang || 'lt').indexOf('en') === 0; }}
  function t(lt, e){{ return en() ? e : lt; }}
  function ph(){{ f.querySelectorAll('[data-ph-lt]').forEach(function(i){{ i.placeholder = en() ? i.dataset.phEn : i.dataset.phLt; }}); }}
  document.querySelectorAll('.lang-btn').forEach(function(b){{ b.addEventListener('click', function(){{ setTimeout(ph, 0); }}); }}); ph();
  function bad(msg, els){{
    err.textContent = msg; err.hidden = false;
    els.forEach(function(el){{ el.setAttribute('aria-invalid', 'true'); }});
    f.classList.remove('ab-shake'); void f.offsetWidth; f.classList.add('ab-shake');
    if(els[0]) els[0].focus();
  }}
  f.addEventListener('input', function(e){{ e.target.removeAttribute('aria-invalid'); err.hidden = true; }});
  f.addEventListener('submit', function(e){{
    e.preventDefault();
    if(f._honey.value) return;
    var name = f.Vardas, what = f.Veikla, tel = f.Telefonas, mail = f['El. paštas'];
    var miss = [name, what].filter(function(i){{ return !i.value.trim(); }});
    if(miss.length) return bad(t('Įrašykite vardą ir ką dirbate.', 'Please enter your name and what you do.'), miss);
    if(!tel.value.trim() && !mail.value.trim()) return bad(t('Palikite telefoną arba el. paštą – kad galėtume atsakyti.', 'Leave a phone number or an email so we can reply.'), [tel, mail]);
    if(tel.value.trim() && tel.value.replace(/\\D/g, '').length < 7) return bad(t('Patikrinkite telefono numerį.', 'Please check the phone number.'), [tel]);
    if(mail.value.trim() && !mail.checkValidity()) return bad(t('Patikrinkite el. pašto adresą.', 'Please check the email address.'), [mail]);
    var payload = {{ _subject: 'Karylo užsienis: ' + f['Šalis'].value + ' – ' + name.value.trim(), _template: 'table',
      Vardas: name.value.trim(), Veikla: what.value.trim(), 'Šalis': f['Šalis'].value, Telefonas: tel.value.trim(), 'El. paštas': mail.value.trim(),
      Puslapis: location.pathname, Kalba: en() ? 'EN' : 'LT' }};
    btn.disabled = true; btn.classList.add('is-busy');
    fetch('https://formsubmit.co/ajax/info@karylo.lt', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }}, body: JSON.stringify(payload) }})
      .then(function(r){{ return r.json().then(function(j){{ if(!r.ok || String(j.success) !== 'true') throw new Error(j.message || r.status); }}); }})
      .then(function(){{ f.hidden = true; ok.hidden = false; ok.focus(); }})
      .catch(function(){{ btn.disabled = false; btn.classList.remove('is-busy');
        bad(t('Nepavyko išsiųsti. Parašykite mums WhatsApp +370 609 25279 arba info@karylo.lt.', 'Sending failed. Message us on WhatsApp +370 609 25279 or at info@karylo.lt.'), []); }});
  }});
}})();
</script>
"""


CSS = """<style>
main.pg .cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
main.pg .works-grid.works-grid-3{grid-template-columns:repeat(3,1fr);gap:16px}
main.pg .ab-loc{font-size:15px;font-weight:600;color:var(--ink-2);margin-top:4px}
main.pg .ab-why-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
main.pg .ab-why-grid.ab-why-solo{grid-template-columns:1fr}
main.pg .ab-why,main.pg .ab-cmp{background:var(--soft);border:1px solid var(--line);border-radius:20px;padding:28px}
main.pg .ab-why h3,main.pg .ab-cmp h3{font-size:22px;margin:0 0 10px}
main.pg .ab-why p{color:var(--ink-2);margin:0 0 14px;line-height:1.6}
main.pg .ab-cmp-row{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:12px 0;border-bottom:1px solid var(--line);font-size:15px;color:var(--ink-2)}
main.pg .ab-cmp-row b{color:var(--ink);font-weight:600;white-space:nowrap;font-variant-numeric:tabular-nums}
main.pg .ab-cmp-us{border-bottom:0;color:var(--ink)}
main.pg .ab-cmp-us b{color:var(--acc)}
main.pg .ab-cmp-note{font-size:13px;color:var(--ink-3);margin:8px 0 6px;line-height:1.5}
main.pg .ab-src{list-style:none;padding:0;margin:0;font-size:13px;color:var(--ink-3);line-height:1.5}
main.pg .ab-src li{margin-top:4px}
main.pg .ab-src a{color:var(--acc);text-decoration:underline;text-underline-offset:2px}
main.pg .ab-contacts{margin-top:22px}
main.pg .ab-form-card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:28px;box-shadow:var(--sh-card-h)}
main.pg .ab-form-card h3{font-size:22px;margin:0 0 16px}
main.pg .ab-f{display:flex;flex-direction:column;gap:6px;margin-bottom:14px;min-width:0}
main.pg .ab-f2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
main.pg .ab-f label{font-size:14px;font-weight:600;color:var(--ink)}
main.pg .ab-f :is(input,select){font:inherit;font-size:16px;color:var(--ink);background:#fff;border:1px solid var(--line-2);border-radius:12px;padding:12px 14px;width:100%;min-height:48px;transition:border-color .2s cubic-bezier(.2,.8,.2,1),box-shadow .2s cubic-bezier(.2,.8,.2,1)}
main.pg .ab-f :is(input,select):focus{outline:none;border-color:var(--acc);box-shadow:0 0 0 3px var(--accent-soft)}
main.pg .ab-f :is(input,select)[aria-invalid="true"]{border-color:#c62828;box-shadow:0 0 0 3px rgba(198,40,40,.12)}
main.pg .ab-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
main.pg .ab-hint{font-size:13px;color:var(--ink-3);margin:-4px 0 12px}
main.pg .ab-err{font-size:14px;color:#c62828;margin:0 0 12px;font-weight:500}
main.pg .ab-submit{width:100%;justify-content:center}
main.pg .ab-submit.is-busy{opacity:.6;cursor:progress}
main.pg .ab-priv{font-size:13px;color:var(--ink-3);margin:12px 0 0}
main.pg .ab-priv a{color:var(--acc)}
main.pg .ab-ok{text-align:center;padding:24px 8px;outline:none;animation:abIn .4s cubic-bezier(.2,.8,.2,1)}
main.pg .ab-ok-ic{display:inline-grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--accent-soft);color:var(--acc);margin-bottom:12px}
main.pg .ab-ok-ic svg{width:28px;height:28px;stroke-width:2.4;stroke-dasharray:30;stroke-dashoffset:30;animation:abCheck .5s .15s cubic-bezier(.2,.8,.2,1) forwards}
main.pg .ab-ok p{color:var(--ink-2);margin:0 0 18px}
main.pg .ab-shake{animation:abShake .36s cubic-bezier(.36,.07,.19,.97)}
@keyframes abShake{20%,60%{transform:translateX(-6px)}40%,80%{transform:translateX(6px)}}
@keyframes abIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes abCheck{to{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){main.pg .ab-shake,main.pg .ab-ok,main.pg .ab-ok-ic svg{animation:none;stroke-dashoffset:0}}
@media (max-width:980px){main.pg .cards3{grid-template-columns:1fr}main.pg .ab-why-grid{grid-template-columns:1fr}main.pg .works-grid.works-grid-3{grid-template-columns:1fr 1fr}}
@media (max-width:640px){main.pg .works-grid.works-grid-3{grid-template-columns:1fr}main.pg .ab-f2{grid-template-columns:1fr;gap:0}main.pg .ab-why,main.pg .ab-cmp,main.pg .ab-form-card{padding:22px 18px}main.pg .ab-cmp-row{flex-direction:column;gap:2px}main.pg .ab-cmp-row b{white-space:normal}}
</style>
"""


def meta(d):
    url = SITE + d["path"]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": d["ld_name"], "serviceType": "Svetainių kūrimas", "url": url,
           "description": d["desc"], "areaServed": {"@type": "Country", "name": d["country"][1]},
           "availableLanguage": ["lt", "en"], "audience": {"@type": "BusinessAudience", "name": d["audience"]},
           "provider": {"@type": "ProfessionalService", "name": "Karylo", "url": SITE + "/", "image": OG, "telephone": "+37060925279",
                        "email": "info@karylo.lt", "priceRange": "€€"},
           "offers": [{"@type": "Offer", "name": "Svetainė", "url": url, "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "EUR", "minPrice": 990}},
                      {"@type": "Offer", "name": "Priežiūra", "url": url, "priceSpecification": {"@type": "UnitPriceSpecification", "priceCurrency": "EUR", "price": 25, "unitText": "MONTH"}}]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Pradžia", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Svetainės", "item": SITE + "/svetaines"},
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


def body(d):
    return "".join([hero(d), problems(d), gets(d), prices(d), proof(d), faq(d), form(d)])
