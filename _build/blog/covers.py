"""Blogo viršeliai: UI maketų kortelės ant švelnaus fono (Karylo v15 šilta paletė) -> blogas/img/<slug>.webp 1600×900.
Paleisti: python -I -X utf8 covers.py [slug ...]   (be argumentų – visi)"""
import io, sys, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).resolve().parents[2] / "blogas" / "img"

# fonas, akcentas, švelnus akcentas
PAL = {
    "peach": ("#ffe2cd", "#d9683a", "#fdece3"),
    "rose":  ("#ffd8d0", "#d8574a", "#fde6e1"),
    "sand":  ("#f5e8cd", "#b9822c", "#fbf1dc"),
    "sage":  ("#dde9d8", "#3f8656", "#e8f2e4"),
    "mist":  ("#dbe7ee", "#3f7598", "#e6f0f6"),
    "lilac": ("#e7e0f1", "#7a5fa8", "#efe9f7"),
}

LEAF = "M0,-9 C10,-9 17,-19 17,-31 C17,-41 10,-48 0,-48 C-10,-48 -17,-41 -17,-31 C-17,-19 -10,-9 0,-9Z"
MARK = ('<svg viewBox="0 0 100 100" width="40" height="40"><g fill="#111" transform="translate(50 50)">'
        + "".join(f'<path transform="rotate({r})" d="{LEAF}"/>' for r in (0, 90, 180, 270)) + "</g></svg>")
CHK = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.2 4.2L19 7"/></svg>'
STAR = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="{c}" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3 6.1 20.6l1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1600px;height:900px;overflow:hidden}
body{font-family:'Familjen Grotesk',sans-serif;color:#111;background:var(--bg);position:relative;-webkit-font-smoothing:antialiased}
body::before{content:"";position:absolute;inset:0;background:radial-gradient(60% 70% at 62% 42%,rgba(255,255,255,.62),rgba(255,255,255,0) 70%)}
body::after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(17,17,17,.07) 1.2px,transparent 1.6px);background-size:30px 30px;
  -webkit-mask-image:radial-gradient(50% 60% at 20% 20%,#000,transparent 75%)}
.brand{position:absolute;left:60px;bottom:52px;display:flex;align-items:center;gap:12px;font-size:34px;font-weight:600;letter-spacing:-.045em;z-index:3}
.stage{position:absolute;inset:0;z-index:2}
.card{position:absolute;background:#fff;border-radius:26px;box-shadow:0 0 0 1px rgba(17,17,17,.05),0 40px 80px -40px rgba(70,40,20,.45),0 12px 24px -14px rgba(70,40,20,.2);padding:34px 36px}
.eyebrow{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:500;color:#6b6b70;margin-bottom:10px}
.eyebrow i{width:30px;height:30px;border-radius:9px;background:var(--soft);color:var(--acc);display:grid;place-items:center;font-style:normal;font-size:17px;font-weight:700}
.ttl{font-size:34px;font-weight:600;letter-spacing:-.03em;line-height:1.1;margin-bottom:22px}
.row{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:17px 20px;border-radius:14px;background:#f7f5f2;font-size:23px;margin-top:10px}
.row b{font-weight:600}.row small{display:block;font-size:16px;color:#8a8a8f;margin-top:2px}
.row.hi{background:var(--soft);box-shadow:inset 0 0 0 2px var(--acc)}
.row.hi b{color:var(--acc)}
.chk{display:flex;align-items:center;gap:14px;font-size:23px;margin-top:15px}
.chk span{width:30px;height:30px;border-radius:9px;background:var(--acc);display:grid;place-items:center;flex:none}
.chk.off span{background:#fff;box-shadow:inset 0 0 0 2px #d8d4ce}
.chk.off{color:#8a8a8f}
.pill{display:inline-flex;align-items:center;height:44px;padding:0 20px;border-radius:999px;font-size:19px;font-weight:600;background:var(--acc);color:#fff}
.pill.ghost{background:#fff;color:#111;box-shadow:inset 0 0 0 1.5px #dcd7d0}
.ln{height:14px;border-radius:7px;background:#ece9e4;margin-top:12px}
.field{border-radius:14px;box-shadow:inset 0 0 0 1.5px #e3dfd9;padding:12px 18px;margin-top:12px;font-size:21px}
.field small{display:block;font-size:15px;color:#8a8a8f;margin-bottom:2px}
.bar{display:flex;align-items:center;gap:14px;height:62px;border-radius:999px;box-shadow:inset 0 0 0 1.5px #e3dfd9;padding:0 26px;font-size:24px}
.dots{display:flex;gap:9px;margin-bottom:22px}.dots i{width:14px;height:14px;border-radius:50%;background:#e6e2dc}
.phone{position:absolute;width:330px;height:660px;border-radius:52px;background:#111;padding:12px;box-shadow:0 50px 90px -40px rgba(60,30,10,.55)}
.phone .scr{width:100%;height:100%;border-radius:42px;background:#fff;overflow:hidden;padding:46px 22px 22px;position:relative}
.phone .scr::before{content:"";position:absolute;top:14px;left:50%;width:96px;height:26px;margin-left:-48px;border-radius:14px;background:#111}
.tag{position:absolute;padding:12px 20px;border-radius:14px;background:#fff;font-size:21px;font-weight:600;box-shadow:0 18px 40px -20px rgba(70,40,20,.5);display:flex;align-items:center;gap:10px}
.tag i{width:12px;height:12px;border-radius:50%;background:var(--acc)}
"""


def chk(items, off=()):
    return "".join(f'<div class="chk{" off" if i in off else ""}"><span>{"" if i in off else CHK}</span>{t}</div>' for i, t in enumerate(items))


def price(niche, icon, factors, hi="nuo 500 €", hi_note="vizitinė svetainė"):
    rows = [("Kūrimo įrankis", "darote patys", "10–30 €/mėn"), ("Laisvai samdomas", "kūrėjas ar studija", "500–1 500 €"),
            ("Agentūra", "komanda", "nuo 2 000 €")]
    r = "".join(f'<div class="row"><span>{a}<small>{b}</small></span><b>{c}</b></div>' for a, b, c in rows)
    return f"""
<div class="card" style="left:600px;top:120px;width:700px">
  <div class="eyebrow"><i>€</i>{niche} · 2026</div>
  <div class="ttl">Orientacinės kainos</div>{r}
  <div class="row hi"><span><b>karylo</b><small>{hi_note}</small></span><b>{hi}</b></div>
</div>
<div class="card" style="left:240px;top:300px;width:380px;padding:28px 30px">
  <div class="eyebrow"><i>{icon}</i>{niche}</div>
  <div class="ttl" style="font-size:26px;margin-bottom:6px">Kas lemia kainą</div>{chk(factors)}
</div>"""


def ico(d):
    return f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


I = {
    "wrench": ico('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8 6.2 21l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.5-.6-.6-2.5z"/>'),
    "scissors": ico('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>'),
    "house": ico('<path d="M3 11 12 3l9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
    "crane": ico('<path d="M3 21h18M6 21V5l12 0M6 5l4 4M18 5v5"/><path d="M16 10h4v3h-4z"/>'),
    "globe": ico('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'),
    "search": ico('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'),
    "pin": ico('<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
    "mail": ico('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
    "list": ico('<path d="M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01"/>'),
}


def stars(n, size=30, c="#f2a93b"):
    return "".join(STAR.format(s=size, c=c if i < n else "#e6e2dc") for i in range(5))


def generic(eyebrow, ttl, items, tag):
    # ponytail: vienas universalus viršelis eilės straipsniams (publish.mjs), kad nereiktų kodo kiekvienam
    return f"""
<div class="card" style="left:300px;top:120px;width:680px">
  <div class="eyebrow"><i>{I['list']}</i>{eyebrow}</div>
  <div class="ttl">{ttl}</div>
  {chk(items)}
</div>
<div class="tag" style="left:900px;top:600px"><i></i>{tag}</div>"""


def checklist():
    return f"""
<div class="card" style="left:300px;top:110px;width:620px">
  <div class="eyebrow"><i>{I['list']}</i>Prieš svetainės kūrimą</div>
  <div class="ttl">Ką paruošti</div>
  {chk(["Ką darote ir kam", "Paslaugų sąrašas", "Orientacinės kainos", "Savos nuotraukos", "Logotipas", "Kontaktai ir rekvizitai"], off=(4, 5))}
</div>
<div class="card" style="left:960px;top:250px;width:380px;padding:26px">
  <div class="eyebrow">Nuotraukos · 3/8</div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:8px">
    {''.join(f'<div style="aspect-ratio:1;border-radius:12px;background:{c}"></div>' for c in ("var(--acc)", "var(--soft)", "#f1d9c6", "#ece9e4", "#ece9e4", "#ece9e4"))}
  </div>
</div>
<div class="tag" style="left:1010px;top:560px"><i></i>Tekstus galima papasakoti telefonu</div>"""


def search():
    return f"""
<div class="card" style="left:280px;top:110px;width:820px">
  <div class="dots"><i></i><i></i><i></i></div>
  <div class="bar">{I['search']}<span>site:<b>jusuverslas.lt</b></span></div>
  <div style="padding:34px 8px 6px">
    <div style="font-size:26px;font-weight:600;margin-bottom:8px">Nerasta jokių rezultatų</div>
    <div style="font-size:20px;color:#6b6b70">Google šio puslapio dar nemato.</div>
    <div class="ln" style="width:92%;margin-top:30px"></div><div class="ln" style="width:70%"></div><div class="ln" style="width:80%"></div>
  </div>
</div>
<div class="card" style="left:960px;top:430px;width:400px;padding:26px 30px">
  <div class="ttl" style="font-size:26px;margin-bottom:4px">Ką patikrinti</div>
  {chk(["Search Console", "sitemap.xml", "Nėra „noindex“"], off=(2,))}
</div>"""


def maps():
    streets = ('<svg width="100%" height="100%" viewBox="0 0 760 260" preserveAspectRatio="none" style="position:absolute;inset:0">'
               '<path d="M0 180 L760 120" stroke="#fff" stroke-width="18"/><path d="M220 0 L300 260" stroke="#fff" stroke-width="14"/>'
               '<path d="M540 0 L500 260" stroke="#fff" stroke-width="12"/><path d="M0 60 L760 40" stroke="#fff" stroke-width="8"/>'
               '<path d="M0 230 Q380 200 760 250" stroke="#cfe3f0" stroke-width="22" fill="none"/></svg>')
    return f"""
<div class="card" style="left:300px;top:90px;width:800px;padding:0;overflow:hidden">
  <div style="position:relative;height:280px;background:#eef0e8">{streets}
    <div style="position:absolute;left:390px;top:96px;color:var(--acc)"><svg width="64" height="64" viewBox="0 0 24 24"><path fill="currentColor" d="M12 22s7-6.4 7-12A7 7 0 0 0 5 10c0 5.6 7 12 7 12z"/><circle cx="12" cy="10" r="2.6" fill="#fff"/></svg></div>
  </div>
  <div style="padding:28px 36px 34px">
    <div style="font-size:32px;font-weight:600;letter-spacing:-.03em">Jūsų verslas</div>
    <div style="font-size:20px;color:#6b6b70;margin-top:6px">Autoservisas · <span style="color:#1f9d57;font-weight:600">Atidaryta</span> · iki 18:00</div>
    <div style="display:flex;gap:12px;margin-top:22px"><span class="pill">Skambinti</span><span class="pill ghost">Maršrutas</span><span class="pill ghost">Svetainė</span></div>
  </div>
</div>
<div class="card" style="left:1010px;top:470px;width:360px;padding:26px 30px">
  <div class="ttl" style="font-size:24px;margin-bottom:2px">Profilis užpildytas</div>
  {chk(["Kategorija", "Darbo laikas", "Nuotraukos", "Paslaugos"], off=(3,))}
</div>"""


def qr(n=21):
    import random
    r = random.Random(7)
    fin = lambda x, y: x < 7 and y < 7 or x >= n - 7 and y < 7 or x < 7 and y >= n - 7
    cells = []
    for y in range(n):
        for x in range(n):
            if fin(x, y):
                fx, fy = x % (n - 7) if x >= n - 7 else x, y % (n - 7) if y >= n - 7 else y
                on = fx in (0, 6) or fy in (0, 6) or (2 <= fx <= 4 and 2 <= fy <= 4)
            else:
                on = r.random() < .48
            if on:
                cells.append(f'<rect x="{x}" y="{y}" width="1" height="1"/>')
    return f'<svg viewBox="0 0 {n} {n}" width="160" height="160" shape-rendering="crispEdges" fill="#111">{"".join(cells)}</svg>'


def reviews():
    return f"""
<div class="phone" style="left:380px;top:120px"><div class="scr">
  <div style="font-size:16px;color:#8a8a8f;text-align:center;margin:8px 0 18px">Šiandien 18:42</div>
  <div style="background:#f1efeb;border-radius:22px 22px 22px 6px;padding:16px 18px;font-size:19px;line-height:1.35">Ačiū, kad užsukote! Jei viskas patiko, būsime dėkingi už trumpą atsiliepimą Google.</div>
  <div style="background:var(--soft);border-radius:16px;padding:14px 16px;margin-top:10px;font-size:17px;font-weight:600;color:var(--acc)">g.page/jusu-verslas/review</div>
  <div style="font-size:14px;color:#8a8a8f;text-align:right;margin-top:8px">Pristatyta</div>
  <div style="position:absolute;left:18px;right:18px;bottom:22px;height:48px;border-radius:999px;box-shadow:inset 0 0 0 1.5px #e3dfd9"></div>
</div></div>
<div class="card" style="left:770px;top:180px;width:560px">
  <div class="eyebrow">{I['pin']}Jūsų verslas</div>
  <div class="ttl">Įvertinkite apsilankymą</div>
  <div style="display:flex;gap:8px">{stars(5, 52)}</div>
  <div class="field" style="margin-top:22px;color:#8a8a8f">Pasidalinkite, kaip sekėsi…</div>
  <div style="display:flex;justify-content:flex-end;margin-top:18px"><span class="pill">Paskelbti</span></div>
</div>
<div class="card" style="left:1180px;top:560px;width:200px;padding:20px">
  {qr()}
  <div style="font-size:16px;text-align:center;margin-top:10px;color:#6b6b70">QR prie kasos</div>
</div>"""


def oldsite():
    return f"""
<div class="card" style="left:250px;top:120px;width:640px;padding:0;overflow:hidden;filter:saturate(.5)">
  <div style="display:flex;align-items:center;gap:12px;padding:16px 22px;background:#f1efeb">
    <span style="font-size:17px;font-weight:600;color:#c0392b">Nesaugu</span><span style="font-size:17px;color:#8a8a8f">http://jusuverslas.lt</span></div>
  <div style="padding:30px 34px;font-family:'Times New Roman',serif">
    <div style="font-size:40px;color:#2a4d8f;text-decoration:underline">Sveiki atvykę!</div>
    <div style="display:flex;gap:18px;margin-top:22px"><div style="width:190px;height:140px;background:#d9d9d9"></div>
      <div style="flex:1"><div class="ln"></div><div class="ln"></div><div class="ln" style="width:70%"></div><div class="ln" style="width:85%"></div></div></div>
    <div style="font-size:19px;color:#999;margin-top:26px">© 2014 · Atnaujinta 2016-03-12</div>
  </div>
</div>
<div class="tag" style="left:780px;top:96px"><i></i>Nėra HTTPS</div>
<div class="tag" style="left:200px;top:560px"><i></i>Senas © metai</div>
<div class="card" style="left:960px;top:240px;width:420px">
  <div class="ttl" style="font-size:28px;margin-bottom:6px">Pasenimo požymiai</div>
  {chk(["Netelpa telefone", "Lėtai kraunasi", "Neveikia forma", "Senos kainos", "Nerodoma Google"])}
</div>"""


def pages():
    sec = lambda h, c="#ece9e4": f'<div style="height:{h}px;border-radius:12px;background:{c};margin-top:10px"></div>'
    node = lambda t, x, y, hi=False: (f'<div style="position:absolute;left:{x}px;top:{y}px;padding:12px 18px;border-radius:12px;font-size:20px;font-weight:600;'
                                      f'background:{"var(--acc);color:#fff" if hi else "#f7f5f2"}">{t}</div>')
    return f"""
<div class="card" style="left:300px;top:100px;width:330px;padding:26px">
  <div class="eyebrow">1 puslapis</div>
  {sec(90, "var(--soft)")}{sec(60)}{sec(110)}{sec(60)}{sec(80)}
  <div style="margin-top:16px;font-size:24px;font-weight:600">nuo 500 €</div>
</div>
<div class="card" style="left:700px;top:180px;width:640px;height:440px;padding:26px 30px">
  <div class="eyebrow">5+ puslapiai</div>
  <svg width="580" height="320" style="position:absolute;left:30px;top:80px" fill="none" stroke="#d8d4ce" stroke-width="2.5">
    <path d="M290 50 V95 M90 95 H490 M90 95 V140 M290 95 V140 M490 95 V140 M90 190 V235 M290 190 V235"/></svg>
  {node("Pradžia", 280, 100, True)}{node("Paslaugos", 50, 210)}{node("Darbai", 290, 210)}{node("Kontaktai", 460, 210)}
  {node("Diagnostika", 30, 330)}{node("Kaune", 290, 330)}
  <div style="position:absolute;right:30px;bottom:24px;font-size:24px;font-weight:600">800–1 500 €</div>
</div>"""


def phoneform():
    f = lambda l, v: f'<div class="field" style="font-size:18px;padding:9px 14px"><small>{l}</small>{v}</div>'
    return f"""
<div class="phone" style="left:420px;top:110px"><div class="scr">
  <div style="font-size:24px;font-weight:600;letter-spacing:-.02em;margin:6px 0 6px">Registracija</div>
  {f("Vardas", "Jonas")}{f("Telefonas", "+370 600 00000")}{f("Automobilis", "VW Golf 2015, 1.6 TDI")}{f("Paslauga", "Diagnostika")}
  <div style="margin-top:16px;height:50px;border-radius:999px;background:var(--acc);color:#fff;display:grid;place-items:center;font-size:19px;font-weight:600">Siųsti užklausą</div>
  <div style="font-size:13px;color:#8a8a8f;text-align:center;margin-top:10px">Laiką patvirtinsime telefonu</div>
</div></div>
<div class="card" style="left:830px;top:230px;width:520px;padding:28px 32px">
  <div class="eyebrow">{I['mail']}Naujas laiškas · 21:47</div>
  <div class="ttl" style="font-size:28px;margin-bottom:8px">Nauja užklausa: diagnostika</div>
  <div style="font-size:20px;color:#45454a;line-height:1.5">Jonas · +370 600 00000<br>VW Golf 2015, 1.6 TDI</div>
</div>
<div class="tag" style="left:900px;top:510px"><i></i>Užklausa, ne patvirtintas laikas</div>"""


def domainmail():
    return f"""
<div class="card" style="left:270px;top:120px;width:760px">
  <div class="eyebrow">{I['globe']}Domeno paieška</div>
  <div class="bar" style="justify-content:space-between"><span><b>jusuverslas</b>.lt</span><span style="color:#1f9d57;font-weight:600;font-size:21px">laisvas</span></div>
  <div class="row"><span>jusuverslas.eu</span><b style="color:#1f9d57">laisvas</b></div>
  <div class="row"><span>jusu-verslas.lt</span><b style="color:#8a8a8f">užimtas</b></div>
</div>
<div class="card" style="left:830px;top:430px;width:520px;padding:28px 32px">
  <div class="eyebrow">{I['mail']}Gautieji</div>
  <div style="display:flex;gap:16px;align-items:center">
    <div style="width:54px;height:54px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font-size:24px;font-weight:600">J</div>
    <div><div style="font-size:24px;font-weight:600">info@jusuverslas.lt</div><div style="font-size:19px;color:#6b6b70">Dėl pasiūlymo</div></div>
  </div>
</div>"""


def langmail():
    return f"""
<div class="card" style="left:300px;top:110px;width:720px">
  <div class="eyebrow">{I['mail']}Užsakymas #1042</div>
  <div style="font-size:34px;font-weight:600;color:#a9a9ae;text-decoration:line-through;text-decoration-color:var(--acc);text-decoration-thickness:3px">Hi John,</div>
  <div style="font-size:34px;font-weight:600;letter-spacing:-.03em;margin:6px 0 18px">Sveiki, Jonai,</div>
  <div style="font-size:21px;color:#45454a">gavome Jūsų užsakymą ir jau jį ruošiame.</div>
  <div class="row"><span>Dovanų kuponas</span><b>1 vnt.</b></div>
  <div class="row"><span>Mokėjimo būdas</span><b>Banko pavedimas</b></div>
</div>
<div class="card" style="left:1000px;top:420px;width:360px;padding:26px 30px">
  <div class="ttl" style="font-size:24px;margin-bottom:2px">Testinis užsakymas</div>
  {chk(["Laiškas atėjo", "Lietuviškai", "Ne šlamšte"])}
</div>"""


def fbsite():
    post = ('<div style="background:#f7f5f2;border-radius:16px;padding:14px;margin-top:12px"><div style="display:flex;gap:10px;align-items:center">'
            '<div style="width:34px;height:34px;border-radius:50%;background:#e6e2dc"></div><div class="ln" style="width:110px;margin:0"></div></div>'
            '<div style="height:110px;border-radius:10px;background:#ece9e4;margin-top:12px"></div></div>')
    dot = '<i style="width:13px;height:13px;border-radius:50%;background:#e0dcd5"></i>'
    return f"""
<div class="phone" style="left:330px;top:120px"><div class="scr">
  <div style="font-size:22px;font-weight:600;margin:6px 0 4px">Įrašai</div>{post}{post}{post}
</div></div>
<div class="card" style="left:700px;top:170px;width:640px;padding:0;overflow:hidden">
  <div style="padding:16px 24px;background:#f7f5f2;display:flex;gap:9px">{dot}{dot}{dot}</div>
  <div style="padding:30px 36px 36px">
    <div style="font-size:19px;color:#6b6b70">jusuverslas.lt</div>
    <div style="font-size:36px;font-weight:600;letter-spacing:-.03em;margin:8px 0 18px">Paslaugos, kainos ir registracija vienoje vietoje</div>
    <div style="display:flex;gap:12px"><span class="pill">Registruotis</span><span class="pill ghost">Kainos</span></div>
  </div>
</div>"""


def platforms():
    def opt(t, s, w, hi=False):
        return (f'<div class="row{" hi" if hi else ""}" style="padding:22px 24px"><span><b style="color:#111">{t}</b><small>{s}</small></span>'
                f'<span style="font-size:18px;color:#6b6b70">{w}</span></div>')
    return f"""
<div class="card" style="left:330px;top:120px;width:760px">
  <div class="eyebrow">{I['list']}Kuo kurti svetainę?</div>
  <div class="ttl">Trys keliai</div>
  {opt("Kūrimo įrankis", "Wix, Hostinger ir pan.", "darote patys")}
  {opt("WordPress", "šablonas + įskiepiai", "reikia priežiūros")}
  {opt("Užsakyta svetainė", "dizainas Jūsų verslui", "padaro kūrėjas", True)}
</div>
<div class="tag" style="left:1010px;top:600px"><i></i>Pasirinkimas pagal biudžetą ir laiką</div>"""


AUTO = ["Registracijos forma", "Paslaugų sąrašas", "Kainos „nuo“", "Darbo laikas"]
COVERS = {
    "kiek-kainuoja-svetaine-2026": ("peach", lambda: price("Svetainė", I["globe"], ["Puslapių skaičius", "Tekstai ir nuotraukos", "Formos", "Kalbos"])),
    "facebook-puslapis-ar-svetaine": ("mist", fbsite),
    "wix-wordpress-ar-uzsakyta-svetaine": ("lilac", platforms),
    "kodel-el-parduotuves-laiskai-ateina-angliskai": ("sand", langmail),
    "kiek-kainuoja-svetaine-autoservisui": ("rose", lambda: price("Autoservisas", I["wrench"], AUTO)),
    "kiek-kainuoja-svetaine-grozio-salonui": ("lilac", lambda: price("Grožio salonas", I["scissors"], ["Paslaugos ir kainos", "Registracija", "Darbų galerija", "Komanda"])),
    "kiek-kainuoja-svetaine-sodybai": ("sage", lambda: price("Sodyba", I["house"], ["Nuotraukų galerija", "Užklausos forma", "Kainos sezonais", "Kelias iki sodybos"])),
    "kiek-kainuoja-svetaine-statybos-imonei": ("sand", lambda: price("Statybos įmonė", I["crane"], ["Paslaugų puslapiai", "Objektų galerija", "Sąmatos užklausa", "Rekvizitai"], "800–1 500 €", "verslo svetainė")),
    "svetaine-nerodoma-google": ("mist", search),
    "google-verslo-profilis": ("sage", maps),
    "kaip-surinkti-google-atsiliepimus": ("peach", reviews),
    "pozymiai-kad-svetaine-pasenusi": ("rose", oldsite),
    "ka-paruosti-pries-svetaines-kurima": ("sand", checklist),
    "vienpuslape-ar-keliu-puslapiu-svetaine": ("lilac", pages),
    "registracijos-forma-svetaineje": ("peach", phoneform),
    "domenas-ir-verslo-el-pastas": ("mist", domainmail),
}


FIT = """window.fit=function(){var st=document.getElementById('st');st.style.transform='';var a=1e9,b=1e9,c=-1e9,d=-1e9;
for(var e of st.children){var r=e.getBoundingClientRect();a=Math.min(a,r.left);b=Math.min(b,r.top);c=Math.max(c,r.right);d=Math.max(d,r.bottom);}
var w=c-a,h=d-b,k=Math.min(1.3,1220/w,640/h);
st.style.transformOrigin='0 0';st.style.transform='translate('+(800-(a+w/2)*k)+'px,'+(425-(b+h/2)*k)+'px) scale('+k+')';};fit();"""


def page(slug):
    pal, fn = COVERS[slug]
    bg, acc, soft = PAL[pal]
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>:root{{--bg:{bg};--acc:{acc};--soft:{soft}}}{CSS}</style></head>
<body><div class="stage" id="st">{fn()}</div><div class="brand">{MARK}<span>karylo</span></div><script>{FIT}</script></body></html>"""


def render(slugs):
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        for s in slugs:
            pg.set_content(page(s), wait_until="networkidle")
            pg.evaluate("document.fonts.ready.then(() => fit())")
            png = pg.screenshot(type="png")
            im, q = Image.open(io.BytesIO(png)).convert("RGB"), 86
            while True:  # ponytail: mažinam kokybę, kol telpa į 120 KB
                buf = io.BytesIO()
                im.save(buf, "WEBP", quality=q, method=6)
                if buf.tell() <= 120_000 or q <= 50:
                    break
                q -= 6
            assert buf.tell() <= 120_000, s
            (OUT / f"{s}.webp").write_bytes(buf.getvalue())
            print(f"{s:48s} {buf.tell() // 1024:4d} KB q{q}")
        b.close()


if __name__ == "__main__":
    if sys.argv[1:2] == ["--json"]:  # eilės straipsniai: covers.py --json eile/x.json ...
        import json
        slugs = []
        for f in sys.argv[2:]:
            q = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
            c = q["cover"]
            COVERS[q["slug"]] = (c["pal"], lambda c=c: generic(c["eyebrow"], c["ttl"], c["items"], c["tag"]))
            slugs.append(q["slug"])
        render(slugs)
    else:
        render(sys.argv[1:] or list(COVERS))
