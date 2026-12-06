"""Bendri duomenys naujiems puslapiams. Tikri klientai – tik šie faktai (Igno patvirtinta 2026-10-25):
Šiaurės Servisas (autoservisas, Kaunas), DNL Detailing (Šiauliai), Irmantas – masažai (Šiauliai), Ričardas – valymas (Kėdainiai).
Demo projektai visada pažymimi „demo projektas“."""

PILL = ("Priimu naujus projektus · dirbu visoje Lietuvoje", "Taking new projects · working across Lithuania")

# (darbai/<raktas>.jpg, pavadinimas, (žyma LT, EN), url)
REAL_SIAURES = ("siaures", "Šiaurės Servisas", ("Autoservisas · Kaunas · klientas", "Car service · Kaunas · client"), "https://siauresservisas.lt/")
REAL_DNL = ("dnl", "DNL Detailing", ("Auto detailingas · Šiauliai · klientas", "Car detailing · Šiauliai · client"), "https://dnlauto.lt/")
REAL_IRM = ("prisilietimas", "Irmanto masažai", ("Masažai · Šiauliai · klientas", "Massage · Šiauliai · client"), "https://www.gydanciurankuprisilietimas.lt/")
REAL_RIC = ("ricardas", "Ričardo valymo paslaugos", ("Valymas · Kėdainiai · klientas", "Cleaning · Kėdainiai · client"), "https://ricardosvara.lt/")
DEMO_ZIRKLES = ("zirkles", "Žirklės", ("Kirpykla · Karylo demo projektas", "Barbershop · Karylo demo project"), "https://zirkles.karylo.lt/")
DEMO_DRUSKA = ("druska", "Druska", ("Restoranas · Karylo demo projektas", "Restaurant · Karylo demo project"), "https://druska.karylo.lt/")

# blogo įrašai „Daugiau šia tema“ juostai: (kelias, LT, EN)
BLOG = {
    "kaina": ("/blogas/kiek-kainuoja-svetaine-2026", "Kiek kainuoja svetainė 2026 m.", "What a website costs in 2026"),
    "fb": ("/blogas/facebook-puslapis-ar-svetaine", "Facebook puslapis ar svetainė?", "Facebook page or website?"),
    "wix": ("/blogas/wix-wordpress-ar-uzsakyta-svetaine", "Wix, WordPress ar užsakyta svetainė?", "Wix, WordPress or a custom site?"),
    "gbp": ("/blogas/google-verslo-profilis", "Google verslo profilis", "Google Business Profile"),
    "atsiliepimai": ("/blogas/kaip-surinkti-google-atsiliepimus", "Kaip surinkti Google atsiliepimus", "How to collect Google reviews"),
    "nerodoma": ("/blogas/svetaine-nerodoma-google", "Svetainė nerodoma Google?", "Site not showing on Google?"),
    "pasenusi": ("/blogas/pozymiai-kad-svetaine-pasenusi", "Požymiai, kad svetainė pasenusi", "Signs your site is outdated"),
    "paruosti": ("/blogas/ka-paruosti-pries-svetaines-kurima", "Ką paruošti prieš svetainės kūrimą", "What to prepare before a website"),
    "vienpuslape": ("/blogas/vienpuslape-ar-keliu-puslapiu-svetaine", "Vienpuslapė ar kelių puslapių svetainė?", "One page or several pages?"),
    "registracija": ("/blogas/registracijos-forma-svetaineje", "Registracijos forma svetainėje", "A booking form on your site"),
    "domenas": ("/blogas/domenas-ir-verslo-el-pastas", "Domenas ir verslo el. paštas", "Domain and business email"),
    "auto": ("/blogas/kiek-kainuoja-svetaine-autoservisui", "Kiek kainuoja svetainė autoservisui", "What a car service website costs"),
    "grozis": ("/blogas/kiek-kainuoja-svetaine-grozio-salonui", "Kiek kainuoja svetainė grožio salonui", "What a beauty salon website costs"),
    "sodyba": ("/blogas/kiek-kainuoja-svetaine-sodybai", "Kiek kainuoja svetainė sodybai", "What a guesthouse website costs"),
    "statyba": ("/blogas/kiek-kainuoja-svetaine-statybos-imonei", "Kiek kainuoja svetainė statybos įmonei", "What a construction website costs"),
}
REL_BASE = [("/kainos", "Visos kainos", "Full price list"), ("/darbai", "Visi darbai", "All work")]
