# Kaip papildyti karylo.lt blogo eilę

Skaito automatinis rašytojas (debesies užduotis) ir Claude langai. Repo viešas: jokių klientų vardų, kontaktų ar raktų.

## Darbas
1. `ls _build/blog/eile/*.json | wc -l`. Tikslas: eilėje 14 straipsnių. Jei jau 14 ar daugiau, nieko nedaryk ir baik.
2. Per vieną kartą parašyk tiek, kiek trūksta iki 14, bet ne daugiau kaip 7.
3. Temą imk iš sąrašo apačioje, iš viršaus. Praleisk tas, kurių slug ar esmė jau yra `blogas/*.html` arba `eile/`.
   Kai sąrašas baigsis, sugalvok naujų pagal tą pačią logiką: konkretus klausimas, kurį Lietuvos smulkaus verslo savininkas įvestų į Google.
4. Prieš rašydamas perskaityk 3 naujausius `eile/paskelbta/*.json`, kad pagautum balsą ir formatą.
5. Failas `_build/blog/eile/YYYY-MM-DD--slug.json`. Data = diena po paskutinės eilės datos (tik eiliškumui, tikrą datą įrašo publish.mjs).
6. `node _build/blog/check.mjs` turi rodyti „su klaidomis 0". Patikros netaisyk ir neapeik: taisyk straipsnį.
7. Perskaityk kiekvieną straipsnį dar kartą nuo pradžios iki galo ir pataisyk linksnius, derinimą, skyrybą, nenatūralius sakinius.
8. Keisk TIK `_build/blog/eile/*.json`. Commit ir push į savo `claude/...` šaką. PR nekurk: `pildymas.yml` pats patikrins ir perkels į main.

## Formatas
Laukai kaip pavyzdžiuose: slug, date, cat, seo_title, title, desc, card, tldr, body, related, cover.
- `cat`: Kainos | Google matomumas | Planavimas | Funkcijos | Platformos
- `seo_title` iki 65 ženklų su „| Karylo", pagrindinė paieškos frazė pradžioje. `desc` 110–165. `card` 60–170. `tldr` 3–5 eilutės.
- `body`: 550–850 žodžių, tik `<p> <h2> <h3> <ul> <ol> <li> <strong> <em> <a href="/...">`.
- 2–4 nuorodos tekste, tik į esamus šio repo puslapius (`/blogas/slug`, `/kainos`, `/el-parduotuves-kurimas`, `/analize`, `/svetainiu-prieziura`, `/automatizacijos`, `/kontaktai`, nišų puslapiai). Į eilėje laukiančius straipsnius nuorodų nedėk.
- `cover.pal`: peach | rose | sand | sage | mist | lilac. 4–5 `items` iki 32 ženklų.

## Balsas
- Rašo Ignas, pats kuriantis svetaines smulkiam verslui. Kreipinys „Jūs". Paprasti žodžiai, terminas paaiškinamas ten pat.
- Pirma pastraipa: atpažįstama situacija arba tiesus atsakymas. Be „šiame straipsnyje aptarsime" ir be „šiais laikais".
- Sąžininga: kada paslaugos NEREIKIA, ką žmogus gali pasidaryti pats.
- Lietuviškos kabutės „…“. Ilgo brūkšnio (—) nenaudok. Be šūkių, be „ne tik X, bet ir Y" virtinių, be trijų būdvardžių iš eilės.
- Kiekvienas straipsnis turi atsakyti į savo klausimą kitaip nei kiti. Nekartok pastraipų iš senų.

## Faktai
- NEIŠGALVOK: klientų istorijų, statistikos, atsiliepimų, tyrimų, terminų, konkrečių svetimų kainų. Neaišku = rašyk, kaip pasitikrinti.
- Teisė ir mokesčiai: tik bendrai, su patarimu pasitikrinti VMI, VVTAT ar pas buhalterį. Tarifų, ribų ir straipsnių numerių nerašyk.
- Karylo kainos (tik šios): vizitinė 500–800 €, verslo svetainė 800–1 500 €, el. parduotuvė 1 500–2 500 €, priežiūra 25 €/mėn. (neprivaloma).
- Pirmos vietos Google nežadėk. Konkurentų vardais neminėk. Skaičiavimo pavyzdį aiškiai pavadink išgalvotu.

## Temos (iš viršaus)
- el-parduotuves-prieziura: kas vyksta parduotuvei atsidarius, savaitės ir mėnesio darbai
- shopify-parduotuves-kaina: iš ko susideda Shopify parduotuvės kaina (planas, programėlės, kūrimas)
- logotipo-kurimas: logotipas su dirbtiniu intelektu, pačiam ar pas dizainerį
- kaip-parduoti-per-instagram: Instagram parduotuvės kelias nuo žinutės iki užsakymo
- crm-ar-lentele NErašyti (yra crm-sistema-kas-tai)
- svetaines-perkelimas-neprarandant-google: nukreipimai, sąrašas prieš ir po
- slapuku-politika: kada slapukų lango reikia ir ką jame rašyti
- privatumo-politika-svetainei: ką įrašyti, kad atitiktų tikrovę
- google-reklama-kaina: kaip skaičiuoti Google Ads biudžetą smulkiam verslui
- google-reklama-ar-facebook-reklama: kuri tinka kokiam verslui
- omniva-shopify-woocommerce: kaip prijungiami paštomatai
- dovanu-kuponai-svetaineje: kaip parduoti kuponus internetu
- google-analytics-ar-search-console: ką kuris rodo ir kurio užtenka
- svetaines-greitis: kaip pasimatuoti ir ką taisyti pirmiausia
- wordpress-svetaines-prieziura: atnaujinimai, kopijos, įskiepiai
- svetaine-dviem-kalbom: kada antra kalba atsiperka
- verslo-procesu-automatizavimas: nuo kurio darbo pradėti
- dirbtinis-intelektas-mazam-verslui: penki naudingi panaudojimai ir ko neduoti
- pokalbiu-robotas-svetaineje: kada padeda, kada erzina
- automatiniai-priminimai-klientams: SMS ar el. paštas
- nusileidimo-puslapis: kuo skiriasi nuo svetainės ir kada jo reikia
- svetaines-tekstai: kaip parašyti patiems per vakarą
- apie-mus-puslapis: ką jame rašyti
- nuotraukos-svetainei: kaip nufotografuoti savo darbus telefonu
- kainos-svetaineje: rodyti ar nerodyti
- uzklausos-forma-neveikia: kodėl laiškai nepasiekia ir kaip patikrinti
- krepselio-apleidimas: laiškas pirkėjui, kuris nebaigė užsakymo
- prekiu-likuciai: kaip nesuklysti parduodant dviejose vietose
- el-parduotuves-nuolaidos: kaip rodyti seną ir naują kainą sąžiningai
- neigiamas-atsiliepimas-google: kaip atsakyti
- svetaine-valymo-imonei, svetaine-fotografui, svetaine-baldu-gamintojui, svetaine-restoranui: ko klientas ieško (ne kainų šablonas, kiekvienas su savo tikrais klausimais, ne daugiau 1 per partiją)
- domenas-lt-ar-com: kurį rinktis ir ką daryti, jei užimtas
- svetaine-nulauzta: pirmos valandos veiksmai
- svetaines-kurimo-sutartis: ką joje patikrinti
- kiek-laiko-kuriama-svetaine: nuo ko priklauso terminas
- puslapiu-kurejas-dingo: kaip atgauti prieigas
- el-pastas-patenka-i-slamsta: ką patikrinti savo domene
- facebook-pixel-kas-tai: ką jis matuoja ir kada jo reikia
- pirmi-100-lankytoju: iš kur juos gauti naujai svetainei
