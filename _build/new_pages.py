"""Nauji SEO puslapiai (2026-10-25): miestai ir sritys. Vienas sąrašas footeriui (.f-index), titulinio pill'ams,
sitemap'ui ir kryžminėms nuorodoms. Turinys – _build/land/."""
# (kelias, LT footeriui, EN footeriui)
CITIES = [("/svetainiu-kurimas-vilniuje", "Vilniuje", "in Vilnius"), ("/svetainiu-kurimas-panevezyje", "Panevėžyje", "in Panevėžys"),
          ("/svetainiu-kurimas-kedainiuose", "Kėdainiuose", "in Kėdainiai"), ("/svetainiu-kurimas-alytuje", "Alytuje", "in Alytus"),
          ("/svetainiu-kurimas-marijampoleje", "Marijampolėje", "in Marijampolė")]
NICHES = [("/svetaines-kirpykloms", "kirpykloms ir barberiams", "barbers and hair salons"),
          ("/svetaines-odontologijos-klinikoms", "odontologijos klinikoms", "dental clinics"),
          ("/svetaines-buhalterines-apskaitos-imonems", "buhalterinės apskaitos įmonėms", "accounting firms"),
          ("/svetaines-valymo-paslaugoms", "valymo paslaugoms", "cleaning services"),
          ("/svetaines-restoranams-ir-kavinems", "restoranams ir kavinėms", "restaurants and cafés")]
# užsienio lietuvių verslui (2026-11-01, _build/land/build_abroad.py) – PASLĖPTI: ne footeryje, ne sitemap.xml,
# tik sitemap-lt-abroad-9k2.xml ir jų tarpusavio „Taip pat žiūrėkite“. Į CITY_PILLS/CROSS/footerį NEdėti.
ABROAD = [("/svetainiu-kurimas-anglijoje", "Anglijoje", "in England"), ("/svetainiu-kurimas-airijoje", "Airijoje", "in Ireland"),
          ("/svetainiu-kurimas-norvegijoje", "Norvegijoje", "in Norway"), ("/svetainiu-kurimas-svedijoje", "Švedijoje", "in Sweden")]
# titulinio „Svetainės pagal Jūsų veiklą“ pill'ams – trumpesni pavadinimai
NICHE_PILLS = [("/svetaines-kirpykloms", "kirpykloms", "barbers"), ("/svetaines-odontologijos-klinikoms", "odontologijai", "dentists"),
               ("/svetaines-buhalterines-apskaitos-imonems", "buhalterijai", "accountants"),
               ("/svetaines-valymo-paslaugoms", "valymui", "cleaning"), ("/svetaines-restoranams-ir-kavinems", "restoranams", "restaurants")]
CITY_PILLS = [("/svetainiu-kurimas-vilniuje", "Vilniuje", "Vilnius"), ("/svetainiu-kurimas-panevezyje", "Panevėžyje", "Panevėžys"),
              ("/svetainiu-kurimas-kedainiuose", "Kėdainiuose", "Kėdainiai"), ("/svetainiu-kurimas-alytuje", "Alytuje", "Alytus"),
              ("/svetainiu-kurimas-marijampoleje", "Marijampolėje", "Marijampolė")]

# Kryžminės nuorodos iš esamų puslapių („Taip pat žiūrėkite“ juosta prieš kontaktus): failas -> [(kelias, LT, EN)]
_C = {p: (lt, en) for p, lt, en in CITY_PILLS}
_N = {p: (lt, en) for p, lt, en in NICHES}
def _c(*ps): return [(p, "Svetainių kūrimas " + _C[p][0], "Websites in " + _C[p][1]) for p in ps]
def _n(*ps): return [(p, "Svetainės " + _N[p][0], "Websites for " + _N[p][1]) for p in ps]
CROSS = {
    "svetainiu-kurimas-kaune.html": _c("/svetainiu-kurimas-kedainiuose", "/svetainiu-kurimas-marijampoleje", "/svetainiu-kurimas-alytuje"),
    "svetainiu-kurimas-siauliuose.html": _c("/svetainiu-kurimas-panevezyje", "/svetainiu-kurimas-vilniuje"),
    "svetainiu-kurimas-klaipedoje.html": _c("/svetainiu-kurimas-vilniuje", "/svetainiu-kurimas-kedainiuose"),
    "svetaines-grozio-sveikatingumo-paslaugoms.html": _n("/svetaines-kirpykloms", "/svetaines-odontologijos-klinikoms"),
    "svetaines-masazo-salonams.html": _n("/svetaines-kirpykloms", "/svetaines-odontologijos-klinikoms"),
    "svetaines-automobiliu-detailingui.html": _n("/svetaines-valymo-paslaugoms") + _c("/svetainiu-kurimas-marijampoleje"),
    "svetaines-autoplovykloms.html": _n("/svetaines-valymo-paslaugoms"),
    "svetainiu-kurimas-autoservisams.html": _c("/svetainiu-kurimas-marijampoleje", "/svetainiu-kurimas-vilniuje"),
    "svetaines-sodyboms.html": _n("/svetaines-restoranams-ir-kavinems") + _c("/svetainiu-kurimas-alytuje"),
    "svetaines-pramogu-verslams.html": _n("/svetaines-restoranams-ir-kavinems") + _c("/svetainiu-kurimas-alytuje"),
    "svetaines-statybos-imonems.html": _n("/svetaines-buhalterines-apskaitos-imonems") + _c("/svetainiu-kurimas-panevezyje"),
}


def rel_section(links, title=("Taip pat žiūrėkite", "See also")):
    a = "".join(f'<a href="{h}" data-en="{en}">{lt}</a>' for h, lt, en in links)
    return (f'<section class="sec rel-sec" aria-label="{title[0]}"><div class="wrap"><div class="rel">'
            f'<span class="rel-t" data-en="{title[1]}">{title[0]}</span><nav class="rel-l">{a}</nav></div></div></section>\n')


def insert_rel(main, links, title=("Taip pat žiūrėkite", "See also")):
    """prieš kontaktų sekciją (jei yra), kitaip prieš </main>"""
    sec = rel_section(links, title)
    k = main.find('id="kontaktai"')
    if k > -1:
        i = main.rfind("<section", 0, k)
        return main[:i] + sec + "\n" + main[i:]
    return main.replace("</main>", sec + "</main>", 1)
