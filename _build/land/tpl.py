"""Naujų miestų/sričių puslapių HTML (senas pre-v15 maketas -> per reskin() gauna v15 apvalkalą).
Visi tekstai – (LT, EN) poros; žr. data_*.py."""
import html as H

CHK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>'
TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.37 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.33 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M5 12h14"/><path d="m13 5 7 7-7 7"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><polyline points="22,6 12,13 2,6"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>'
VID = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="m22 8-6 4 6 4z"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
TR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/></svg>'


def a(x):
    return H.escape(x, quote=True)


def sp(t, cls=""):
    """(LT, EN) -> <span data-en>"""
    c = f' class="{cls}"' if cls else ""
    return f'<span{c} data-en="{a(t[1])}">{t[0]}</span>'


def h2(t):
    return f"<h2>{sp(t[0])} {sp(t[1])}</h2>"


def hero(d):
    chips = "\n          ".join(f'<span class="chip-mini" data-en="{a(c[1])}">{c[0]}</span>' for c in d["chips"])
    return f"""<section class="page-hero">
  <div class="wrap">
    <div class="ph-grid">
      <div>
        <span class="chip-pill"><span class="dot"></span>{sp(d["pill"])}</span>
        <h1>{sp(d["h1"][0])} {sp(d["h1"][1])}</h1>
        <p class="lead" data-en="{a(d["lead"][1])}">{d["lead"][0]}</p>
        <div class="actions">
          <a href="#" data-quote-open class="btn btn-dark">{CAL}<span data-en="Get a free first concept">Gauti nemokamą pirmą variantą</span></a>
          <a href="tel:+37060925279" class="btn btn-soft">{TEL}<span data-en="Call">Skambinti</span></a>
        </div>
        <div class="hero-facts">
          {chips}
        </div>
      </div>
      <div class="spec-card on-dark">
        <div class="spec-head">{sp(d["card"], "sl")}<span class="chip-mini" data-en="2026 prices">2026 kainos</span></div>
        <div class="spec-row"><span class="k" data-en="one-page site">Vizitinė svetainė</span><span class="v" data-en="from €500">nuo 500 €</span></div>
        <div class="spec-row"><span class="k" data-en="business website">Verslo svetainė</span><span class="v" data-en="€800–1,500">800–1 500 €</span></div>
        <div class="spec-row"><span class="k" data-en="online shop">El. parduotuvė</span><span class="v" data-en="€1,500–2,500">1 500–2 500 €</span></div>
        <div class="spec-row"><span class="k" data-en="first concept">Pirmas variantas</span><span class="v">0 €</span></div>
        <div class="spec-row"><span class="k" data-en="consultation">Konsultacija</span><span class="v" data-en="phone / video">telefonu / video</span></div>
        <a class="spec-cta" href="#pavyzdys">{sp(d["card_cta"])}<span aria-hidden="true">→</span></a>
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
    return f"""<section class="sec sec-gray fade" id="problemos">
  <div class="wrap">
    <div class="sec-head">
      {h2(d["prob_h2"])}
      <p class="h-note" data-en="{a(d["prob_note"][1])}">{d["prob_note"][0]}</p>
    </div>
    <div class="cards2">
{chr(10).join(cards)}
    </div>
  </div>
</section>
"""


STEPS = [(("Trumpas pokalbis", "Short call"), None, "15 min"),
         (("Pirmas variantas su Jūsų pavadinimu", "First concept with your name"), ("be įsipareigojimų", "no commitment"), "0 €"),
         (("Patvirtinate dizainą – avansas", "You approve the design – deposit"), ("pusė sutartos sumos", "half of the agreed price"), "50 %"),
         (("Paleidimas ant Jūsų domeno – likutis", "Launch on your domain – balance"), ("hostingas, techninė pusė, Google Maps", "hosting, technical side, Google Maps"), "50 %")]


def needs(d):
    li = "".join(f'<li>{CHK}<span><b data-en="{a(b[1])}">{b[0]}</b> <span data-en="{a(r[1])}">{r[0]}</span></span></li>' for b, r in d["needs"])
    steps = []
    for n, (t, w, amt) in enumerate(STEPS, 1):
        w = w or d["step1"]
        steps.append(f'<div class="pay-step"><span class="ps-num">{n}</span><span class="ps-txt">{sp(t, "ps-title")}{sp(w, "ps-when")}</span><span class="ps-amount">{amt}</span></div>')
    return f"""<section class="sec fade" id="kas-svetaineje">
  <div class="wrap">
    <div class="sec-head">
      {h2(d["need_h2"])}
      <p class="h-note" data-en="{a(d["need_note"][1])}">{d["need_note"][0]}</p>
    </div>
    <div class="extras-grid">
      <div class="extras-box">
        <h3 data-en="{a(d["need_t"][1])}">{d["need_t"][0]}</h3>
        <p class="eb-sub" data-en="{a(d["need_sub"][1])}">{d["need_sub"][0]}</p>
        <ul class="incl-list">{li}</ul>
      </div>
      <div class="pay-card">
        <div class="pc-label" data-en="How it goes">Kaip tai vyksta</div>
        {"".join(steps)}
        <p class="pay-foot" data-en="Until you approve the design you pay nothing. The price is agreed before we start and does not change during the work.">Kol nepatvirtinate dizaino, nemokate nieko. Kaina sutariama prieš pradedant ir darbų eigoje nesikeičia.</p>
      </div>
    </div>
  </div>
</section>
"""


def work(w, big=False):
    key, name, tag, url = w
    return f"""<a class="work{" work-lg" if big else ""}" href="{url}" target="_blank" rel="noopener">
        <div class="work-img"><img src="darbai/{key}.jpg" alt="{a(name)} svetainės vaizdas" loading="lazy" width="900" height="564"></div>
        <div class="work-meta"><span class="work-name">{name}</span><span class="work-tag" data-en="{a(tag[1])}">{tag[0]}</span></div>
      </a>"""
