# Nauji straipsniai (B dalis): Google matomumas + pasenusi svetainė. Rašyta 2026-10-25.
POSTS_B = [
dict(
slug="svetaine-nerodoma-google", date="2026-10-05", cat="Google matomumas",
title="Svetainė nerodoma Google: ką patikrinti pačiam | Karylo",
h1="Svetainė nerodoma Google: ką patikrinti pačiam",
headline="Svetainė nerodoma Google: ką patikrinti pačiam",
desc="Jūsų svetainės nėra Google paieškoje? Septyni patikrinimai, kuriuos galite atlikti patys: site: paieška, Search Console, noindex, sitemap, puslapių pavadinimai.",
card="Nuo paprasčiausios site: paieškos iki Search Console ir pamiršto noindex. Tvarka, kuria tikrinčiau pats, ir kada problema yra ne techninė, o turinio.",
end_link=("/analize", "nemokama analizė"),
end_text="Jei nenorite kapstytis patys, nemokamoje analizėje pažiūrėsiu, ką apie Jūsų svetainę mato Google.",
tldr=[
 "Pirmiausia įveskite Google „site:jusudomenas.lt“. Jei nerodo nieko, Google svetainės dar nežino arba jai uždrausta ją rodyti.",
 "Nemokamas Google Search Console įrankis parodo, kurie puslapiai įtraukti į paiešką ir kodėl kiti ne.",
 "Dažna priežastis po svetainės perkūrimo: paliktas „noindex“ arba robots.txt draudimas.",
 "Jei svetainė rodoma tik pagal pavadinimą, bet ne pagal paslaugą, trūksta turinio: atskirų puslapių paslaugoms ir miestui.",
],
body="""
<p>Kartais žmogus paskambina ir sako: „Svetainę turime jau metus, bet Google jos nėra.“ Kai patikrinu, dažniausiai paaiškėja, kad svetainė Google vis dėlto yra. Ji tiesiog nerodoma pagal tuos žodžius, kuriuos įveda klientai. Tai dvi skirtingos problemos, ir jas reikia atskirti.</p>
<p>Žemiau surašiau tvarką, kuria tikrinu pats. Pirmi trys žingsniai užtrunka kelias minutes ir nereikalauja jokių techninių žinių.</p>

<h2>1. Ar Google apskritai žino apie Jūsų svetainę</h2>
<p>Atsidarykite Google ir paieškos laukelyje įveskite <strong>site:jusudomenas.lt</strong> (vietoj „jusudomenas.lt“ įrašykite savo adresą, be „https://“ ir be tarpo po dvitaškio).</p>
<ul>
<li><strong>Rodo Jūsų puslapius.</strong> Gerai, Google svetainę žino. Problema greičiausiai ne techninė, o tame, ko ieško žmonės. Pereikite prie 5 žingsnio.</li>
<li><strong>Rodo tik kelis puslapius iš daugelio.</strong> Dalis puslapių neįtraukta. Priežastį parodys Search Console (2 žingsnis).</li>
<li><strong>Nerodo nieko.</strong> Google svetainės nežino arba jai uždrausta ją rodyti. Tikrinkite 2–4 žingsnius.</li>
</ul>
<p>Jei svetainė paleista vos prieš kelias dienas, tuščias rezultatas yra normalus. Google naujas svetaines atranda ne iš karto, ir kiek tai užtrunka, iš anksto pasakyti neįmanoma. Bet tai nereiškia, kad reikia tiesiog laukti. Search Console padeda šį procesą paspartinti.</p>

<h2>2. Užregistruokite svetainę Google Search Console</h2>
<p><a href="https://search.google.com/search-console" target="_blank" rel="noopener">Google Search Console</a> yra nemokamas Google įrankis svetainių savininkams. Jame matyti, kurie puslapiai įtraukti į paiešką, kurie ne ir kodėl, pagal kokius žodžius žmonės Jus randa ir kiek kartų paspaudžia.</p>
<p>Prisijungus reikia patvirtinti, kad svetainė Jūsų. Patogiausias būdas dažniausiai yra per domeno nustatymus (DNS įrašas). Jei nežinote, kur jie, paklauskite to, kas svetainę kūrė arba kur pirkote domeną. Tai daroma vieną kartą.</p>
<p>Patvirtinus verta padaryti du dalykus:</p>
<ul>
<li><strong>Pateikti sitemap.</strong> Tai failas su visų svetainės puslapių sąrašu, dažniausiai adresu jusudomenas.lt/sitemap.xml. Daugelis platformų jį sukuria automatiškai. Search Console skiltyje „Sitemaps“ įrašykite jo adresą.</li>
<li><strong>Patikrinti pagrindinį puslapį.</strong> Viršuje esančiame paieškos laukelyje įklijuokite pagrindinio puslapio adresą. Google parodys, ar puslapis įtrauktas, o jei ne, galėsite paprašyti jį patikrinti.</li>
</ul>
<p>Meniu pavadinimai gali šiek tiek skirtis, Google juos kartais keičia. Bet principas tas pats.</p>

<h2>3. Pamirštas „noindex“</h2>
<p>Tai dažniausia priežastis, kurią randu po svetainės perkūrimo. Kol svetainė kuriama, kūrėjas dažnai įjungia nustatymą, kuris liepia Google jos nerodyti. Tai logiška, nes niekas nenori, kad pusiau baigtas puslapis atsidurtų paieškoje. Problema ta, kad paleidžiant jį pamirštama išjungti.</p>
<p>Kaip patikrinti:</p>
<ul>
<li><strong>WordPress.</strong> Valdymo skydelyje eikite į Nustatymai → Skaitymas (Settings → Reading). Jei pažymėta „Neleisti paieškos sistemoms indeksuoti šios svetainės“, nuimkite varnelę ir išsaugokite.</li>
<li><strong>Wix, Squarespace ir kiti kūrimo įrankiai.</strong> Ieškokite SEO nustatymuose parinkties, kuri leidžia arba neleidžia rodyti svetainės paieškoje.</li>
<li><strong>Bet kuri svetainė.</strong> Search Console, patikrinus puslapį, parodys, jei jis pažymėtas „noindex“.</li>
</ul>

<h2>4. Robots.txt draudimas</h2>
<p>Robots.txt yra mažas failas, kuris paieškos robotams sako, kur jiems galima eiti. Atsidarykite naršyklėje <strong>jusudomenas.lt/robots.txt</strong>. Jei ten matote eilutę <strong>Disallow: /</strong> (su vienu pasviruoju brūkšniu ir nieko daugiau), tai reiškia „visa svetainė uždrausta“. Tokią eilutę dažniausiai palieka tas pats kūrimo etapas.</p>
<p>Jei failo nėra visai, nieko baisaus. Tada Google tiesiog eina visur. Taisyti robots.txt verta tam, kas svetainę prižiūri, nes netyčia galima uždrausti ir tai, ko nereikia.</p>

<h2>5. Svetainė yra, bet nerodoma pagal paslaugą</h2>
<p>Dažniausias atvejis: įvedus įmonės pavadinimą svetainė randama, o įvedus „autoservisas Kaune“ ar „masažas Šiauliuose“, ne. Tai jau ne techninė klaida. Google tiesiog nemato, kad Jūsų svetainė atsako į šį klausimą.</p>
<p>Ką patikrinti:</p>
<ul>
<li><strong>Puslapio pavadinimas (title).</strong> Tai tekstas, kuris rodomas naršyklės skirtuke ir Google rezultatuose kaip mėlyna antraštė. Jei ten parašyta tik „Pradžia“ arba „Home“, Google gauna mažai informacijos. Geriau „Automobilių remontas Kaune | Įmonės pavadinimas“.</li>
<li><strong>Aprašymas (meta description).</strong> Pilkas tekstas po antrašte paieškoje. Jis tiesiogiai pozicijų nekeičia, bet nuo jo priklauso, ar žmogus paspaus.</li>
<li><strong>Ar paslauga ir miestas iš viso parašyti tekste.</strong> Skamba savaime suprantamai, bet dažnai svetainėje yra gražios nuotraukos ir šūkis, o žodžio „Kaunas“ nėra niekur.</li>
<li><strong>Ar kiekviena pagrindinė paslauga turi savo puslapį.</strong> Vienas puslapis su dešimčia paslaugų sąraše sunkiai konkuruoja su svetaine, kurioje kiekviena paslauga aprašyta atskirai. Apie tai plačiau rašiau straipsnyje <a href="/blogas/vienpuslape-ar-keliu-puslapiu-svetaine">vienpuslapė ar kelių puslapių svetainė</a>.</li>
</ul>
<p>Čia nėra greito mygtuko. Net sutvarkius viską, kiek laiko užtruks ir kurią vietą pasieksite, priklauso nuo konkurencijos Jūsų mieste ir srityje. Kas žada konkrečią vietą per konkretų laiką, to pažado tesėti negali.</p>

<h2>6. Šablono likučiai ir tušti puslapiai</h2>
<p>Svetainėse, sukurtose su kūrimo įrankiais arba iš paruošto šablono, kartais lieka puslapių su angliškais pavyzdiniais tekstais, šablono įmonės pavadinimu ar tuščiais blokais. Žmogus jų gal ir nemato, nes jie nėra meniu. Bet Google juos randa. Svetainė, kurioje pusė puslapių tušti ar angliški, atrodo nebaigta.</p>
<p>Su ta pačia site: paieška peržiūrėkite, kokie puslapiai rodomi. Jei matote ką nors, ko neatpažįstate, ištrinkite arba užpildykite.</p>

<h2>7. Google verslo profilis</h2>
<p>Kai žmogus ieško paslaugos savo mieste, viršuje dažnai rodomas žemėlapis su keliomis įmonėmis. Ten patenkama ne per svetainę, o per <strong>Google verslo profilį</strong> (anksčiau vadintą Google My Business). Jis nemokamas, ir jį verta turėti net tada, kai svetainė dar neparuošta.</p>
<p>Profilis ir svetainė vienas kitą palaiko: profilyje nurodote svetainės adresą, svetainėje tą patį adresą, telefoną ir darbo laiką. Kaip jį susikurti ir užpildyti, surašiau atskirai: <a href="/blogas/google-verslo-profilis">Google verslo profilis: praktinis gidas</a>.</p>

<h2>Kada verta kreiptis pagalbos</h2>
<p>Jei patikrinote viską aukščiau, o site: paieška vis tiek tuščia jau kelias savaites, tikėtina, kad problema giliau: neteisingai nukreiptas domenas, svetainė pasiekiama keliais adresais (su www ir be), neveikia HTTPS. Tokius dalykus geriau tvarkyti kartu su tuo, kas svetainę prižiūri.</p>
<p>Jei norite, galiu pažiūrėti iš šono. <a href="/analize">Nemokama svetainės analizė</a> parodo pagrindinius dalykus, kuriuos mato Google, ir ką verta taisyti pirmiausia.</p>
""",
),

dict(
slug="google-verslo-profilis", date="2026-10-09", cat="Google matomumas",
title="Google verslo profilis: praktinis gidas | Karylo",
h1="Google verslo profilis: kaip susikurti ir užpildyti, kad jis dirbtų",
headline="Google verslo profilis: kaip susikurti ir užpildyti, kad jis dirbtų",
desc="Kaip susikurti ar perimti Google verslo profilį, jį patvirtinti ir užpildyti: kategorija, darbo laikas, nuotraukos, paslaugos ir nuoroda į svetainę. Be žargono.",
card="Nemokamas profilis, kurį žmonės mato Google žemėlapyje. Kaip jį susikurti, patvirtinti ir užpildyti taip, kad informacija sutaptų su svetaine.",
end_link=("/blogas/kaip-surinkti-google-atsiliepimus", "kaip surinkti atsiliepimus"),
end_text="Kai profilis paruoštas, kitas žingsnis yra atsiliepimai. Kaip jų paprašyti sąžiningai, surašiau atskirai.",
tldr=[
 "Google verslo profilis nemokamas. Jis rodomas žemėlapyje ir dešinėje paieškos pusėje, kai kas nors ieško Jūsų įmonės.",
 "Prieš kurdami naują, patikrinkite, ar profilis jau neegzistuoja. Dažnai jį sukuria Google arba buvęs darbuotojas.",
 "Svarbiausia: teisinga pagrindinė kategorija, darbo laikas, savos nuotraukos ir nuoroda į svetainę.",
 "Pavadinimas, adresas ir telefonas profilyje turi sutapti su svetaine raidė į raidę.",
],
body="""
<p>Jei dirbate su klientais savo mieste, Google verslo profilis tikriausiai yra pats naudingiausias nemokamas dalykas, kurį galite susitvarkyti per vieną vakarą. Tai ta kortelė su žemėlapiu, nuotraukomis, darbo laiku ir žvaigždutėmis, kurią žmogus mato, kai Google įveda Jūsų įmonės pavadinimą arba „paslauga + miestas“.</p>
<p>Profilis svetainės nepakeičia, o svetainė nepakeičia profilio. Jie dirba kartu. Žemiau surašiau, kaip jį susikurti ir ką užpildyti, kad jis būtų naudingas, o ne tik egzistuotų.</p>

<h2>1. Patikrinkite, ar profilis jau yra</h2>
<p>Prieš kurdami naują, įveskite Google savo įmonės pavadinimą ir miestą. Neretai profilis jau egzistuoja: jį galėjo automatiškai sukurti Google, jį galėjo kažkada susikurti buvęs darbuotojas ar ankstesnis savininkas.</p>
<ul>
<li><strong>Profilio nėra.</strong> Kuriate naują (2 žingsnis).</li>
<li><strong>Profilis yra, bet niekas jo nevaldo.</strong> Kortelėje paprastai būna nuoroda, panaši į „Ar esate šios įmonės savininkas?“. Per ją galite jį perimti.</li>
<li><strong>Profilį valdo kažkas kitas</strong> (pavyzdžiui, buvęs darbuotojas ar ankstesnė agentūra). Pirmiausia paprašykite, kad Jus pridėtų kaip savininką. Jei tai neįmanoma, Google turi prašymo perimti prieigą procedūrą. Ji užtrunka, bet veikia.</li>
</ul>
<p>Dviejų profilių tai pačiai įmonei geriau neturėti. Jie konkuruoja tarpusavyje, o atsiliepimai pasiskirsto per pusę.</p>

<h2>2. Susikurkite profilį</h2>
<p>Eikite į <a href="https://www.google.com/business/" target="_blank" rel="noopener">google.com/business</a> ir prisijunkite su Google paskyra. Patarimas: naudokite paskyrą, kuri priklauso įmonei, o ne asmeninę darbuotojo paskyrą. Jei žmogus išeis, profilis neturi išeiti kartu su juo.</p>
<p>Google paklaus kelių dalykų: įmonės pavadinimo, kategorijos, ar turite vietą, kur klientai gali atvykti, ir kokioje teritorijoje aptarnaujate. Meniu ir klausimų pavadinimai gali šiek tiek skirtis, Google juos kartais keičia.</p>
<p><strong>Pavadinimas</strong> turi būti toks, kokį naudojate realiai: ant iškabos, sąskaitose, svetainėje. Į pavadinimą nerašykite papildomų žodžių, pavyzdžiui, „Autoservisas Pigiai Kaunas Visą Parą“. Tai prieštarauja Google taisyklėms, ir profilis gali būti sustabdytas.</p>

<h2>3. Adresas ar aptarnavimo teritorija</h2>
<p>Čia yra du variantai, ir svarbu pasirinkti teisingai.</p>
<ul>
<li><strong>Klientai atvyksta pas Jus</strong> (autoservisas, salonas, kirpykla, parduotuvė). Nurodote tikslų adresą, ir jis rodomas žemėlapyje.</li>
<li><strong>Jūs važiuojate pas klientus</strong> (statybos, valymas, santechnika, montavimas). Adreso galite nerodyti ir vietoj jo nurodyti miestus ar rajonus, kuriuose dirbate. Tai aktualu, jei dirbate iš namų ir nenorite, kad namų adresas būtų viešas.</li>
</ul>

<h2>4. Patvirtinimas</h2>
<p>Kad profilis būtų rodomas pilnai, Google turi patvirtinti, kad įmonė tikra ir kad ją valdote Jūs. Patvirtinimo būdai skiriasi ir priklauso nuo įmonės tipo, šalies ir dar kelių dalykų, kurių Google neatskleidžia. Gali būti pasiūlyta trumpa vaizdo filmuotė, kurioje parodote iškabą ir darbo vietą, skambutis, SMS ar laiškas paštu.</p>
<p>Iš anksto pasakyti, kurį būdą pasiūlys ir kiek laiko užtruks, negaliu. Jei patvirtinimas užstrigo, nekurkite naujo profilio. Geriau parašykite Google pagalbai per patį profilį.</p>

<h2>5. Kategorija: svarbiausias laukas</h2>
<p>Pagrindinė kategorija labai stipriai lemia, pagal kokias paieškas profilis rodomas. Pasirinkite tą, kuri tiksliausiai apibūdina pagrindinę veiklą, o ne bendriausią. „Automobilių remonto dirbtuvės“ geriau nei „Įmonė“. „Masažo terapeutas“ geriau nei „Sveikatingumas“.</p>
<p>Papildomos kategorijos skirtos kitoms realioms Jūsų veikloms. Nepridėkite dešimties vien dėl to, kad atrodo naudinga. Jei kategorija neatitinka to, ką darote, ji labiau painioja nei padeda.</p>

<h2>6. Ką užpildyti būtinai</h2>
<ul>
<li><strong>Darbo laikas.</strong> Ir švenčių dienų darbo laikas. Žmogus, atvažiavęs prie užrakintų durų, nes Google rodė „atidaryta“, retai grįžta.</li>
<li><strong>Telefonas.</strong> Tas, kuriuo realiai atsiliepiate.</li>
<li><strong>Svetainės adresas.</strong> Jei svetainės dar neturite, laukas gali palaukti. Bet kai turite, ji būtinai turi būti nurodyta.</li>
<li><strong>Paslaugos.</strong> Surašykite pagrindines paslaugas atskirai, su trumpu aprašymu ir, jei galite, orientacine kaina.</li>
<li><strong>Aprašymas.</strong> Keli sakiniai paprasta kalba: ką darote, kur, kam. Be šūkių ir be raktažodžių kratinio.</li>
<li><strong>Nuotraukos.</strong> Savos, ne iš interneto: iškaba ar įėjimas (kad žmogus atpažintų vietą), patalpos, darbai, komanda. Fasado nuotrauka padeda rasti duris, ypač jei įėjimas iš kiemo.</li>
</ul>

<h2>7. Profilis ir svetainė turi sakyti tą patį</h2>
<p>Tai dažniausiai pamirštamas dalykas. Įmonės pavadinimas, adresas ir telefonas profilyje, svetainėje ir kituose kataloguose turi sutapti. Jei svetainėje parašyta „Vilniaus g. 5“, profilyje „Vilniaus gatvė 5A“, o telefonas skirtingas, Google mažiau pasitiki abiem.</p>
<p>Svetainėje verta turėti kontaktų bloką su tuo pačiu adresu, telefonu, darbo laiku ir žemėlapiu. Jei keičiate darbo laiką ar telefoną, pakeiskite visur iš karto: profilyje, svetainėje, Facebook.</p>

<h2>8. Įrašai ir atnaujinimai</h2>
<p>Profilyje galima skelbti trumpus įrašus: naujieną, akciją, sezoninę paslaugą. Ar tai turi didelę įtaką paieškai, niekas viešai nepatvirtina, todėl nesakysiu, kad būtina. Bet gyvas profilis su šviežiomis nuotraukomis atrodo patikimiau nei tas, kuriame paskutinė nuotrauka daryta prieš kelerius metus.</p>
<p>Užtenka karto per mėnesį: įkelkite kelias naujas darbų nuotraukas ir patikrinkite, ar informacija dar teisinga. Taip pat pažiūrėkite skiltį „Klausimai ir atsakymai“, jei ji rodoma. Ten klausti gali bet kas, ir atsakyti gali bet kas, todėl geriau, kad atsakytumėte Jūs.</p>

<h2>9. Atsiliepimai</h2>
<p>Atsiliepimai yra tai, ką žmonės profilyje žiūri pirmiausia, kartu su nuotraukomis. Jų negalima pirkti ar išgalvoti, bet galima sąžiningai paprašyti klientų, kurie liko patenkinti. Kaip tai daryti, kada ir kokiais žodžiais, surašiau straipsnyje <a href="/blogas/kaip-surinkti-google-atsiliepimus">kaip surinkti Google atsiliepimus</a>.</p>

<h2>Jei profilis yra, bet žmonės vis tiek neranda</h2>
<p>Kurioje vietoje profilis rodomas žemėlapyje, priklauso nuo to, kiek arti yra ieškantis žmogus, kiek profilis pilnas ir kiek panašių įmonių aplink. Didžiuosiuose miestuose konkurencija didesnė, todėl ten ypač svarbu, kad ir svetainė aiškiai sakytų, ką darote ir kuriame mieste. Apie tai rašiau straipsnyje <a href="/blogas/svetaine-nerodoma-google">svetainė nerodoma Google</a>, o kaip atrodo svetainės vietiniam verslui, galite pažiūrėti puslapiuose apie <a href="/svetainiu-kurimas-kaune">svetainių kūrimą Kaune</a> ir <a href="/svetainiu-kurimas-siauliuose">Šiauliuose</a>.</p>
""",
),

dict(
slug="kaip-surinkti-google-atsiliepimus", date="2026-10-14", cat="Google matomumas",
title="Kaip surinkti Google atsiliepimus sąžiningai | Karylo",
h1="Kaip surinkti Google atsiliepimus sąžiningai: kada prašyti, ką parašyti ir kaip atsakyti",
headline="Kaip surinkti Google atsiliepimus sąžiningai: kada prašyti, ką parašyti ir kaip atsakyti",
desc="Kaip paprašyti klientų Google atsiliepimo be spaudimo: tiesioginė nuoroda, QR kodas, žinučių šablonai, atsakymai į neigiamus atsiliepimus ir ko Google draudžia.",
card="Tiesioginė nuoroda, tinkamas momentas ir trumpa žinutė. Plius kaip atsakyti į blogą atsiliepimą ir kokie „triukai“ baigiasi ištrintais atsiliepimais.",
end_link=("/analize", "nemokama analizė"),
end_text="Jei norite, kad kas nors peržiūrėtų Jūsų svetainę ir matomumą Google iš šono, pradėkite nuo nemokamos analizės.",
tldr=[
 "Daugelis patenkintų klientų atsiliepimo nepalieka ne todėl, kad nenori, o todėl, kad niekas nepaprašė.",
 "Susikurkite tiesioginę nuorodą į atsiliepimo langą ir siųskite ją iš karto po gero darbo.",
 "Atsakykite į kiekvieną atsiliepimą, ypač neigiamą: ramiai, trumpai, su sprendimu.",
 "Pirkti, rašyti patiems, mokėti nuolaida už atsiliepimą ar prašyti tik patenkintų Google draudžia.",
],
body="""
<p>Kai žmogus renkasi autoservisą, masažuotoją ar valymo įmonę, kurių anksčiau nepažinojo, jis beveik visada pažiūri į žvaigždutes ir paskaito kelis atsiliepimus. Tai natūralu: kito žmogaus patirtis įtikina labiau nei bet koks tekstas svetainėje.</p>
<p>Gera žinia ta, kad dauguma verslų, kuriems atsiliepimų trūksta, dirba gerai. Jie tiesiog neprašo. Patenkintas klientas padėkoja, išeina ir pamiršta. Žemiau surašiau, kaip paprašyti taip, kad nebūtų nepatogu nei Jums, nei klientui.</p>

<h2>1. Susikurkite tiesioginę nuorodą</h2>
<p>Didžiausia kliūtis yra ne noras, o kelias. Jei sakote „parašykite mums Google“, žmogus turi susirasti Jūsų profilį, rasti mygtuką, prisijungti. Daug kas pasiduoda pusiaukelėje.</p>
<p>Google verslo profilio valdyme yra galimybė gauti nuorodą, kuri iškart atidaro atsiliepimo langą. Ji paprastai vadinama panašiai kaip „Prašyti atsiliepimų“ arba „Gauti daugiau atsiliepimų“. Pavadinimai gali šiek tiek skirtis, bet ieškokite būtent šito. Nukopijuokite nuorodą ir išsisaugokite telefone, kad ją būtų galima įklijuoti per kelias sekundes.</p>
<p>Jei Google verslo profilio dar neturite, pradėkite nuo jo. Kaip jį susikurti, rašiau straipsnyje <a href="/blogas/google-verslo-profilis">Google verslo profilis: praktinis gidas</a>.</p>

<h2>2. QR kodas tiems, kurie ateina pas Jus</h2>
<p>Jei klientai būna Jūsų patalpose (salonas, autoservisas, kavinė), tą pačią nuorodą galima paversti QR kodu. Nemokamų QR generatorių internete daug. Atspausdinkite nedidelę kortelę prie kasos ar registratūroje su vienu sakiniu: „Jei patiko, būsime dėkingi už atsiliepimą Google.“</p>
<p>Kortelė pati savaime veikia silpnai. Geriausiai ji veikia tada, kai Jūs ją parodote ir pasakote tą patį sakinį gyvai.</p>

<h2>3. Kada prašyti</h2>
<p>Geriausias momentas yra tada, kai klientas ką tik pasakė, kad liko patenkintas. Atsiima automobilį ir sako „važiuoja kaip naujas“. Po masažo sako, kad nugara pagaliau atlėgo. Gavęs sutvarkytą butą parašo padėką. Tą akimirką prašymas skamba natūraliai, nes jis tęsia pokalbį.</p>
<p>Jei tą akimirką praleidote, išsiųskite žinutę tą pačią arba kitą dieną. Po savaitės žmogus jau galvoja apie kitus dalykus.</p>

<h2>4. Ką parašyti: keli šablonai</h2>
<p>Žinutė turi būti trumpa, asmeniška ir be spaudimo. Nereikia aiškinti, kodėl atsiliepimai svarbūs verslui. Štai keli variantai, kuriuos galite pasitaisyti pagal save.</p>
<ul>
<li><strong>Po paslaugos, SMS ar Messenger:</strong> „Laba diena, [vardas]! Ačiū, kad užsukote. Jei viskas patiko, būčiau labai dėkingas už trumpą atsiliepimą Google, tai užtruks minutę: [nuoroda]. Gražios dienos!“</li>
<li><strong>Kai klientas pats padėkojo:</strong> „Ačiū, labai malonu girdėti! Jei turėtumėte minutę, tą patį galėtumėte parašyti Google. Kitiems žmonėms tai labai padeda apsispręsti: [nuoroda].“</li>
<li><strong>Įmonei, el. paštu:</strong> „Sveiki, [vardas], dėkojame už bendradarbiavimą. Jei esate patenkinti darbu, būtume dėkingi už trumpą atsiliepimą Google: [nuoroda]. Jei kažkas nepatiko, parašykite tiesiai mums, pasistengsime sutvarkyti.“</li>
</ul>
<p>Prašykite vieną kartą. Jei žmogus neparašė, nesiųskite priminimų. Tai jau virsta spaudimu.</p>

<h2>5. Atsakykite į kiekvieną atsiliepimą</h2>
<p>Atsakymai skirti ne tik tam, kas parašė. Juos skaito visi, kurie vėliau žiūrės Jūsų profilį. Iš atsakymų matyti, ar už įmonės stovi gyvas žmogus.</p>
<p><strong>Į teigiamą</strong> užtenka vieno ar dviejų sakinių. Padėkokite ir, jei galite, paminėkite kažką konkretaus: „Ačiū, Tomai, smagu, kad kondicionierius vėl veikia prieš kelionę.“ Nekopijuokite to paties atsakymo po visais atsiliepimais.</p>
<p><strong>Į neigiamą</strong> atsakyti sunkiausia, bet ir svarbiausia. Keli principai, kurių laikausi pats:</p>
<ol>
<li>Neatsakykite iš karto, kol pikta. Palaukite kelias valandas.</li>
<li>Padėkokite, kad parašė, ir pripažinkite, kas iš tikrųjų nepavyko. Jei klaida Jūsų, taip ir parašykite.</li>
<li>Nesiginčykite viešai dėl detalių. Pasiūlykite susisiekti tiesiogiai ir nurodykite telefoną ar el. paštą.</li>
<li>Jei problemą išsprendėte, galite paprašyti žmogaus atnaujinti atsiliepimą. Bet tik paprašyti, ne reikalauti.</li>
</ol>
<p>Ramus, mandagus atsakymas į neigiamą atsiliepimą dažnai įtikina skaitytoją labiau nei dar vienas penkių žvaigždučių atsiliepimas.</p>
<p>Jei atsiliepimas akivaizdžiai ne iš kliento (pavyzdžiui, apie paslaugą, kurios neteikiate, arba įžeidžiantis), profilyje galite jį pažymėti kaip netinkamą. Google jį peržiūrės, bet ar pašalins, sprendžia jie.</p>

<h2>6. Ko daryti negalima</h2>
<p>Google turi aiškias taisykles atsiliepimams. Jas pažeidus, atsiliepimai gali būti ištrinti, o profilis apribotas. Be to, netikri atsiliepimai klaidina žmones, ir tai yra pagrindinė priežastis jų nerašyti.</p>
<ul>
<li><strong>Pirkti atsiliepimus.</strong> Paslaugų, kurios už pinigus parašo atsiliepimų, yra. Jos baigiasi blogai.</li>
<li><strong>Rašyti patiems</strong> ar prašyti draugų, šeimos, darbuotojų parašyti apie paslaugą, kurios jie negavo.</li>
<li><strong>Atlyginti už atsiliepimą.</strong> Nuolaida, dovana ar loterija mainais į atsiliepimą yra draudžiama, net jei atsiliepimas būtų tikras.</li>
<li><strong>Prašyti tik patenkintų.</strong> Kai pirmiausia klausiate „ar buvote patenkinti?“ ir nuorodą siunčiate tik tiems, kas atsakė „taip“, tai irgi prieštarauja taisyklėms. Prašykite visų vienodai. Mano šablone įmonei yra sakinys „jei kažkas nepatiko, parašykite mums“, bet nuoroda ten yra visiems.</li>
</ul>

<h2>7. Atsiliepimai ir svetainė</h2>
<p>Kai atsiliepimų turite, žmonės juos turi pamatyti ne tik Google. Svetainėje galima įdėti kelis tikrus atsiliepimus su vardu ir nuoroda į visą Google profilį. Svarbu: tik tikrus, tokius, kokius parašė klientai, be redagavimo.</p>
<p>Svetainėse, kurias kuriu, pavyzdžiui <a href="/svetaines-grozio-sveikatingumo-paslaugoms">grožio ir sveikatingumo paslaugoms</a> ar <a href="/svetainiu-kurimas-autoservisams">autoservisams</a>, prie kontaktų dažnai dedu nuorodą „Atsiliepimai Google“. Ji veda tiesiai į profilį, kur žmogus gali pats pasiskaityti. Tai sąžiningiau nei atsirinkti tik pačius gražiausius.</p>

<h2>Paprastas planas šiai savaitei</h2>
<ol>
<li>Susiraskite tiesioginę atsiliepimo nuorodą ir išsisaugokite telefone.</li>
<li>Atsakykite į visus esamus atsiliepimus, į kuriuos dar neatsakėte.</li>
<li>Paprašykite atsiliepimo kiekvieno kliento, su kuriuo darbas baigėsi gerai.</li>
</ol>
<p>Tai nėra greitas būdas. Atsiliepimai renkasi lėtai, po vieną. Bet kiekvienas jų tikras, ir tai matosi.</p>
""",
),

dict(
slug="pozymiai-kad-svetaine-pasenusi", date="2026-10-20", cat="Planavimas",
title="10 požymių, kad Jūsų svetainė pasenusi | Karylo",
h1="10 požymių, kad Jūsų svetainė pasenusi (ir ką su tuo daryti)",
headline="10 požymių, kad Jūsų svetainė pasenusi (ir ką su tuo daryti)",
desc="Kaip patiems patikrinti, ar svetainė pasenusi: telefonas, greitis, „nesaugi“ žyma, senos kainos, neveikianti forma. Ir kada taisyti, o kada daryti iš naujo.",
card="Dešimt dalykų, kuriuos galite patikrinti patys per penkiolika minučių telefone. Ir kaip nuspręsti: taisyti esamą svetainę ar daryti naują.",
end_link=("/analize", "nemokama analizė"),
end_text="Jei norite antros nuomonės, nemokamoje analizėje pažiūrėsiu, ką verta taisyti, o kas jau nebeapsimoka.",
tldr=[
 "Pirmiausia atsidarykite svetainę savo telefone. Dauguma klientų ją mato būtent taip.",
 "Dažniausi požymiai: nepatogu telefone, lėta, „nesaugi“ žyma, senos kainos ir neveikianti forma.",
 "Vieną ar du požymius dažnai užtenka pataisyti. Jei jų penki ir daugiau, naujas variantas dažnai būna pigesnis už lopymą.",
],
body="""
<p>Svetainė nesensta per vieną dieną. Ji sensta tyliai: vienais metais pasikeitė telefonas, kitais kainos, dar kitais naršyklė pradėjo rodyti „nesaugi“. Savininkas į savo svetainę žiūri retai, todėl dažnai paskutinis sužino, kaip ji atrodo naujam klientui.</p>
<p>Žemiau dešimt požymių, kuriuos galite patikrinti patys. Daugumai užtenka telefono ir penkiolikos minučių.</p>
<p>Prieš pradedant vienas patarimas. Tikrinkite ne kompiuteryje, prie kurio sėdite kasdien, o telefone, ir geriausia per mobilųjį internetą, ne per biuro Wi-Fi. Dar geriau paprašykite ką nors iš šeimos ar pažįstamų, kas Jūsų svetainės nėra matęs, surasti per ją telefono numerį ir kainą. Stebėkite, kur jis sustoja. Tai parodo daugiau nei bet koks įrankis.</p>

<h2>1. Telefone reikia didinti pirštais</h2>
<p>Atsidarykite svetainę savo telefone. Jei tekstas smulkus, reikia didinti dviem pirštais, o puslapis slenka į šonus, svetainė nepritaikyta mobiliesiems. Tai bene svarbiausias požymis, nes didelė dalis žmonių vietinių paslaugų ieško būtent telefone. Žmogus nesigilins, jis grįš į paiešką ir paspaus kitą rezultatą.</p>

<h2>2. Svetainė kraunasi ilgai</h2>
<p>Jei telefone, per mobilųjį internetą, svetainė užsikrauna lėtai ir kurį laiką rodo baltą ekraną, dalis žmonių nelaukia. Greitį galite pasitikrinti nemokamu Google įrankiu <a href="https://pagespeed.web.dev/" target="_blank" rel="noopener">PageSpeed Insights</a>. Neišsigąskite, jei rezultatas raudonas. Svarbiau, kaip jaučiasi pačiam: ar laukimas erzina.</p>
<p>Dažniausios lėtumo priežastys: milžiniškos nuotraukos, sukeltos tiesiai iš fotoaparato, daug įskiepių ir pigus, perkrautas hostingas.</p>

<h2>3. Naršyklė rašo „nesaugi“</h2>
<p>Pažiūrėkite į adreso juostą. Jei šalia adreso matote užrašą „Nesaugi“ arba perbrauktą spynelę, svetainė neturi veikiančio SSL sertifikato (adresas prasideda „http“, o ne „https“). Žmonėms tai atrodo kaip įspėjimas, ir daug kas neįves telefono numerio į tokią formą. Gera žinia: dažniausiai tai sutvarkoma greitai, daugelis hostingų sertifikatą duoda nemokamai.</p>

<h2>4. Senos kainos, darbo laikas ar kontaktai</h2>
<p>Perskaitykite svetainę kaip klientas. Ar kainos dar teisingos? Ar darbo laikas tas pats? Ar telefono numeris dar Jūsų? Ar komandoje dar dirba tie žmonės, kurie nuotraukose? Klientas, kuris paskambina pagal svetainėje nurodytą kainą ir išgirsta kitą, jaučiasi apgautas, net jei to nesako.</p>

<h2>5. Apačioje parašyta „© 2019“</h2>
<p>Tai smulkmena, bet labai matoma. Senas metų skaičius poraštėje, paskutinė naujiena iš prieš kelerių metų, „artėjanti akcija“, kuri seniai baigėsi. Žmogus nesąmoningai daro išvadą, kad svetainės niekas neprižiūri, o gal ir įmonė nebeveikia.</p>

<h2>6. Telefono numerio negalima paspausti</h2>
<p>Telefone paspauskite savo numerį svetainėje. Jei nieko neįvyksta, žmogui reikia jį įsiminti arba nusikopijuoti ir perrinkti. Tai vienas paprasčiausių pataisymų, bet jis labai dažnai pamirštamas. Tas pats su el. paštu: paspaudus turėtų atsidaryti laiško langas.</p>

<h2>7. Neaišku, ką žmogus turi daryti</h2>
<p>Atidarius svetainę, per kelias sekundes turi būti aišku trys dalykai: ką darote, kur dirbate ir kaip susisiekti. Jei pirmame ekrane matyti tik didelė nuotrauka ir šūkis „Kokybė ir patikimumas“, žmogus turi ieškoti. Pasenusiose svetainėse dažnai nėra aiškaus mygtuko „Skambinti“ ar „Registruotis“, o kontaktai paslėpti atskirame puslapyje.</p>

<h2>8. Stock nuotraukos ir senas dizainas</h2>
<p>Besišypsantys žmonės su šalmais, kurių nėra Jūsų komandoje. Rankos ant klaviatūros. Dizainas su šešėliais, blizgučiais ir mažu tekstu centre. Vien dėl dizaino svetainės perdaryti nereikia, bet jis veikia pasitikėjimą. Savos nuotraukos, net darytos telefonu, beveik visada veikia geriau nei svetimos.</p>

<h2>9. Negalite patys pakeisti nė vieno sakinio</h2>
<p>Jei norint pakeisti kainą ar darbo laiką reikia ieškoti žmogaus, kuris svetainę darė prieš daug metų, o jis nebeatsiliepia, tai jau problema, net jei svetainė atrodo gerai. Paklauskite savęs: ar žinote, kur svetainė laikoma, kam priklauso domenas ir kas turi prisijungimus? Jei ne, tai pirmas dalykas, kurį verta išsiaiškinti.</p>

<h2>10. Forma neveikia arba Google svetainės nerodo</h2>
<p>Užpildykite savo pačių svetainės kontaktų formą. Ar laiškas atėjo? Į kurią dėžutę? Neretai forma siunčia į seną el. pašto adresą, kurio niekas nebetikrina, arba nesiunčia niekur. Iš šono atrodo, kad užklausų tiesiog nėra.</p>
<p>Ir paskutinis patikrinimas: įveskite Google savo paslaugą ir miestą. Jei Jūsų nėra nei žemėlapyje, nei rezultatuose, pažiūrėkite straipsnį <a href="/blogas/svetaine-nerodoma-google">svetainė nerodoma Google: ką patikrinti pačiam</a>.</p>

<h2>Taisyti ar daryti iš naujo</h2>
<p>Sąžiningai: ne kiekvieną pasenusią svetainę reikia perdaryti. Štai kaip sprendžiu pats.</p>
<ul>
<li><strong>Vienas ar du požymiai</strong> (pavyzdžiui, nėra SSL, senos kainos, nepaspaudžiamas telefonas). Dažniausiai užtenka pataisyti. Tai gali padaryti tas, kas svetainę prižiūri, arba, jei turite prieigą, net Jūs patys.</li>
<li><strong>Trys ar keturi požymiai</strong>, bet svetainė telefone atrodo normaliai. Verta pasiskaičiuoti: kiek kainuos sutvarkyti viską atskirai ir kiek naujas variantas.</li>
<li><strong>Penki ir daugiau, ypač jei svetainė nepritaikyta telefonui ir negalite jos redaguoti.</strong> Tada lopymas dažnai kainuoja beveik tiek pat, kiek nauja svetainė, o rezultatas vis tiek lieka senas.</li>
</ul>
<p>Jei nuspręsite daryti naują, nemeskite visko. Tekstai, paslaugų sąrašas, nuotraukos ir domenas dažniausiai keliauja į naują svetainę. Ypač domenas: jį keisti nereikėtų. Ką paruošti prieš pradedant, surašiau straipsnyje <a href="/blogas/ka-paruosti-pries-svetaines-kurima">ką paruošti prieš svetainės kūrimą</a>.</p>

<h2>Kiek kainuoja nauja</h2>
<p>Pas mane vieno puslapio vizitinė svetainė kainuoja nuo 500 €, verslo svetainė su atskirais puslapiais paslaugoms 800–1 500 €. Pirmą dizainą padarau nemokamai ir be įsipareigojimų, kad galėtumėte palyginti su dabartine svetaine prieš ką nors mokėdami. Visos kainos <a href="/kainos">kainų puslapyje</a>.</p>
""",
),
]
