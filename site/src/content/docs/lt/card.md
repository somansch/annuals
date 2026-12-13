---
title: "Kortelė"
description: "Kortelės pridėjimas, jos kalba, dydis ir pačios Home Assistant kalendoriaus kortelė."
---

Annuals turi savo Lovelace kortelę (`custom:annuals-card`). Atskiro frontend paketo diegti nereikia: ji pateikiama kartu su integracija ir užsiregistruoja automatiškai.

Pridėkite ją į prietaisų skydelį įprastu būdu – kortelių parinkiklyje ieškokite „Annuals Card“ – arba pridėkite ją **Pagal subjektą**. Ten pasirinkus Annuals įvykio jutiklį, vieną iš pačios Annuals kalendorių ar bet kurį kitą kalendorių, kortelė siūloma tarp pasiūlymų, jau sukonfigūruota pagal jūsų pasirinkimą.

Visa kita nustatoma vizualiajame redaktoriuje, YAML nereikia: kokius įvykių tipus rodyti, laiko langas, VIP ir svarbių įvykių filtrai, kiekvieno eilutės elemento išvaizda, kaip atrodo praėjusių, šiandienos ir artimiausių dienų eilutės, ir neprivalomas fono paveikslėlis ar spalva. Jei importavote ir tikrąją, *ir* švenčiamą šventės datą, **Pirmenybė švenčiamai datai** (Nustatymai → Įvykiai) sujungia porą į vieną įrašą – pašalina priesagą „(švenčiama)“ ir paslepia dublikatą.

Pačios kortelės sąsajos tekstas (ne integracijos subjektai ir konfigūravimo langai, kurie naudoja jūsų serverio kalbos nustatymą) rodomas **jūsų asmeninio profilio kalba** – tai **Kalba** jūsų profilio puslapyje (spustelėkite savo vardą šoninės juostos apačioje) – ir yra tomis pačiomis 18 kalbų kaip ir visa integracija.

Norėdami tai pakeisti konkrečiai kortelei, nustatykite **Kalba** (Nustatymai → Bendra) į vieną iš tų 18 kalbų kodų: tada kortelė visiems ją matantiems skaitoma vienodai, kad ir kieno profilis į ją žiūrėtų – tai praverčia ant sienos pakabintai planšetei, bendram namų skydeliui arba tiesiog kortelei, kurią norite matyti konkrečia kalba. Nustatymas apima ir kortelės tekstą, ir datos bei laiko formatą, todėl jie niekada nebūna skirtingomis kalbomis. Palikus **Automatiškai**, kiekvienas žiūrintysis kaip ir anksčiau mato savo kalbą. Kortelės *redaktorius* visada lieka jūsų profilio kalba, todėl nustatę kortelei kalbą, kurios nemokate, niekada neužstrigsite formoje, iš kurios nerastumėte kelio atgal. Trūksta kalbos? Iš karto po lauku esanti nuoroda **„Trūksta jūsų kalbos?“** atidaro iš anksto užpildytą prašymą ją pridėti.

**Tekstas, kai įvykių nėra** (Nustatymai → Bendra) yra tai, ką kortelė rašo vietoj sąrašo, kai neturi ko rodyti. Paliktas tuščias jis lieka įtaisyta frazė, išversta į kalbą, kuria skaitoma kortelė – taip pat, kaip tuščias **Kortelės pavadinimas** išlaiko numatytąjį. Jo išvaizda nustatoma skiltyje Išdėstymas → **Dizainas**, bloke iš karto po kortelės pavadinimu: spalva, dydis ir keturi stiliaus jungikliai, kaip ir visų kitų elementų. Abu išdėstymai grįžta prie tos pačios eilutės, todėl šis blokas rodomas visada ir nepriklauso nuo eilutės stulpelių.

Viena integracija, šeši būdai skaityti tuos pačius įvykius – sąrašo rodinys, laiko juosta, kompaktiška vienos eilutės kortelė, minimali eilutė, sekamos užduotys ir darbotvarkės stiliaus sąrašas:

![Šeši tų pačių įvykių vaizdai greta: sąrašas su paieškos lauku, laiko juosta, kompaktiška vienos eilutės kortelė, minimali eilutė, sekamos užduotys ir darbotvarkė, kurios kalendoriaus naršymo juosta yra virš datos blokų, po vieną kiekvienai dienai](../../../assets/docs/annuals-card-summary.png)

## Kortelės dydis

**Skilčių** rodinyje kortelės dydį galima keisti: atidarykite jos redaktorių, pasirinkite skirtuką **Išdėstymas**, ir vienas slankiklis nustatys plotį dvyliktosiomis skilties dalimis, o kitas – aukštį 56px eilutėmis. Kortelė užima lygiai tiek, kiek jai skirta. Aukštis priklauso nuo turinio, kol nenustatote eilučių skaičiaus – **automatinis aukštis**, – nes tokia ir yra ši kortelė: tokio ilgio sąrašas, kiek jame įvykių. Nustačius mažesnį aukštį, nei reikia įvykiams, sąrašas slenkamas turimame aukštyje.

Mažiausias dydis sąrašo išdėstyme yra **viena eilutė** ir **šeši iš dvylikos stulpelių**: siauriau nei apie 240px eilutės nebetelpa į savo plotį, o vardai laužomi, kol kortelė tampa dvigubai aukštesnė. **Laiko juosta** reikalauja keturių, nes yra viena horizontali ašis, kuri išlieka vientisa ir gerokai siauriau.

![Aukšta sąrašo kortelė, suskleista po penkių įvykių, su rodykle po jais, laiko juostos kortelė ir vienos eilutės aukščio kortelė, rodanti vieną įvykį](../../../assets/docs/annuals-card-flexible-sizing.png)

**Suskleisti likusius** (Išdėstymas → **Sąrašo rodinys**) rodo tik kelis pirmuosius įvykius, o likusius paslepia už rodyklės; laukas **Rodomų įvykių** nurodo, kiek jų lieka prieš ją – trys, jei nenurodote kitaip. Likusieji visai nekuriami, kol nebakstelima rodyklė, todėl ilgas sąrašas už jos nieko nekainuoja. Rodyklė yra po sąrašu, o ne jame, ir lieka vietoje, kol sąrašas slenka virš jos. Ją bakstelėjus pakeičiamas tik vaizdas, o ne nustatymas: tai niekada neįrašoma į prietaisų skydelį, todėl išskleidę kortelę savo telefone neišskleisite jos visiems kitiems. Tik sąrašo išdėstyme – [laiko juosta](../card-timeline/) jau turi savo mygtuką **Išsamiau** po ašimi.

**Minimali (viena eilutė, siauri kraštai)** yra tame pačiame skirtuke iš karto po *Kompaktiškai* ir siūloma, kol įjungtas kompaktiškas režimas. Ji sumažina pačios kortelės kraštus nuo 16px iki 6px, o eilutės tarpus nuo 6px iki 2px – būtent dėl to viena eilutė telpa į vienos tinklelio eilutės aukščio kortelę: vien įprasti kraštai užima daugiau nei pusę jos, o eilutei su piktograma iš 56 reikia 42px. Eilutė centruojama likusiame aukštyje, o ne kabo nuo viršutinio krašto. Abu sumažinimai skirti kortelei, rodančiai **vieną įvykį**: jei jų daugiau, likusieji nukerpami arba juos tenka slinkti, kaip ir anksčiau.

## Integruota kalendoriaus kortelė

Norėdami įprasto kalendoriaus vaizdo, pridėkite kortelę **Kalendorius** ir nurodykite vieną ar kelis `calendar.annuals_<type>` subjektus:

![Kalendoriai pagal tipus](../../../assets/docs/calendars.png)

**Pačios Annuals `calendar.annuals_*` subjektai veikia lygiai kaip bet kuris kitas Home Assistant kalendorius** – įdėkite juos į integruotą kalendoriaus kortelę arba bet kurią kitą trečiųjų šalių kortelę, palaikančią kalendorių subjektus. **Arba atvirkščiai:** naudokite pačios Annuals prietaisų skydelio kortelę ir įtraukite į ją jau *turimus* kalendorius (Google, CalDAV, vietinį kalendorių, ...) greta Annuals įvykių – žr. [Išoriniai kalendoriai](../card-settings/#išoriniai-kalendoriai).
