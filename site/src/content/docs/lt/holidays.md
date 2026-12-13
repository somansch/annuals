---
title: "Valstybinės šventės"
description: "Šalies švenčių, mokyklų atostogų ir pavadinimų jūsų kalba importavimas."
---

Skiltyje **Nustatymai → Prietaisai ir paslaugos → Annuals** raskite **„Annuals nustatymai“ hub įrašą**, spustelėkite **Konfigūruoti** ir pasirinkite **„Importuoti įvykius“ → „Šventės“**. Annuals naudoja Python biblioteką [`holidays`](https://pypi.org/project/holidays/) – ji jau yra šios integracijos priklausomybė, atskirai siųstis nereikia, – kuri apima **daugiau nei 250 šalių ir teritorijų ir daugiau nei 150 kalbų** švenčių pavadinimams, todėl daugumos šalių šventės prieinamos iš karto. Parinkiklis siūlo 249 iš jų, kurias atpažįsta pačios Home Assistant šalių parinkiklis – Jungtinė Karalystė rodoma kaip `GB` (jos ISO kodas), o ne bibliotekos pseudonimu `UK`, o Kosovo nėra, nes jis apskritai neturi oficialaus dviejų raidžių kodo.

Vediklį sudaro trys žingsniai:

1. **Šalis** – pasirinkite iš viso sąrašo, kurį palaiko biblioteka `holidays`.
2. **Ką importuoti tai šaliai** – penki pasirinkimai:
   - **Kuri data**: kiekvienos šventės **tikroji data**, praktiškai **švenčiama data** arba abi kaip atskiri įvykiai. Pagal numatytuosius nustatymus – tik tikroji. Daugelis šalių savaitgalį tenkančią šventę perkelia į artimą darbo dieną – šeštadienį tenkanti JAV federalinė šventė švenčiama penktadienį prieš tai.
   - **Kurios kelių dienų atostogų dalys**, šalims, kurios jų turi – žr. žemiau [Mokyklų atostogos](#mokyklų-atostogos-ir-kitos-kelių-dienų-atostogos).
   - **Valstijos / provincijos**: palikite tuščią, jei reikia tik nacionalinių švenčių; pasirinkus kelias, papildomai pridedamos tų regionų šventės.
   - **Kategorijos**, pavyzdžiui, `public`, `bank`, `school` arba `catholic`. Kurios siūlomos, priklauso tik nuo to, ką pateikia tos šalies švenčių duomenys – žr. lentelę žemiau.
   - **Švenčių pavadinimų kalba**, taip pat priklauso nuo šalies.

   Kai kurios kategorijos yra tik kai kuriuose regionuose – Indijos *Pasirenkama (moterų)* yra tik Himačal Pradeše, Vokietijos mokyklų atostogos nustatomos kiekvienai žemei atskirai. Pasirinkus tokią kategoriją be vieno iš tų regionų, žingsnis tai pasako ir išvardija regionus, kurie jų turi, užuot tęsęs ir nieko neimportavęs.
3. **Kurios šventės** – visos šventės, kurias duoda šie pasirinkimai, kiekviena su savo kita data (`Thanksgiving Day - 26.11.2026`), eilės tvarka, ir žymimasis langelis prie kiekvienos. Importuojamos tik pažymėtos. Pasirinkus kelias kategorijas, po kiekvienos šventės skliaustuose nurodoma jos kategorija. Nuėmus varnelę nuo šventės, kuri jau yra Annuals, ji lieka kaip buvusi; pašalinti skirta **Pašalinti įvykius → Šventės**.

Šventė, kurią mini visa šalis, saugoma **vieną kartą**, be regiono, kad ir kiek tos šalies regionų importuotumėte; pagal regionus laikomos tik tos šventės, kurias turi vien tas regionas. Taigi importavus Kaliforniją ir Jutą gaunama viena Thanksgiving, Kalifornijai dar Cesar Chavez Day, o Jutai – Pioneer Day.

| Kategorija | Reikšmė |
|---|---|
| Valstybinė | Įstatymu nustatytos nacionalinės šventės |
| Bankų | Būtent bankų šventės |
| Vyriausybės | Nedirba valdžios ir administracijos įstaigos |
| Mokyklų | Mokyklų šventės ir atostogos (kelių dienų, pvz., vasaros atostogos – žr. [Mokyklų atostogos](#mokyklų-atostogos-ir-kitos-kelių-dienų-atostogos)) |
| Pasirenkama | Neprivalomos, savo nuožiūra švenčiamos šventės |
| Pasirenkama (moterų) | Pasirenkamos šventės tik dirbančioms moterims (Indija: Himačal Pradešas – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Neoficiali | Švenčiama, bet įstatymu nenustatyta |
| De facto | Praktiškai švenčiama visoje šalyje, be oficialaus teisinio statuso (pvz., Šveicarija, Švedija) |
| Pusdienis | Pusės dienos šventė |
| Ginkluotųjų pajėgų | Su kariuomene susijusios minimos dienos |
| Darbo diena | Darbo diena, nors ir šalia šventės (atidirbama diena) |
| Katalikų / Krikščionių / Protestantų / Ortodoksų / Judėjų / Islamo / Hinduistų / Sabiečių / Jazidų | Religinės šventės |
| Albanų / Armėnų / Bosnių / Romų / Serbų / Turkų / Valachų | Etninių ir tautinių mažumų šventės (daugiausia iš daugiatautės Šiaurės Makedonijos kalendoriaus) |

Kurios kategorijos siūlomos konkrečiai šaliai, priklauso tik nuo to, ką pateikia bibliotekos `holidays` duomenys – dauguma turi tik Valstybinę (ir galbūt Bankų / Mokyklų); aukščiau išvardytos etninės ir mažumų kategorijos yra retos, tik kai kurioms šalims būdingos išimtys.

Vėliau paleidus vediklį tai pačiai šaliai (ir regionui) iš naujo, jau esantys pažymėti įvykiai atnaujinami, o dublikatai nekuriami. Nuo to laiko šalies pridėta šventė sąraše rodoma nepažymėta – pažymėkite ją, kad pridėtumėte. Rezultate nurodoma, kas yra kas, pvz., `16 holiday event(s) queued for US (7 new, 9 updated)`. Šventė atpažįstama pagal pavadinimą numatytąja bibliotekos kalba, nepaisant didžiųjų raidžių – ta biblioteka kartais pakeičia tik pavadinimo didžiąsias raides ir nieko daugiau (tarp dviejų leidimų taip pasikeitė penkios iš dešimties Nyderlandų valstybinių švenčių), todėl anksčiau pakartotinis importas pridėdavo antrą kiekvienos kopiją. Jei tokia pora jau yra, pirmą kartą paleidus po atnaujinimo į v3.2.0 paliekamas variantas su didžiosiomis raidėmis, jūsų įrašyti švenčių pavadinimai perkeliami į jį, o kitas pašalinamas; žurnale nurodomi abu.

Pasirinkus **kelias kategorijas iš karto, visada būdavo sukuriamas vienas įrašas šventei**, jei jos apima tą pačią datą – įstatymu nustatytą šventę biblioteka priskiria ir *valstybinėms*, ir *vyriausybės*, dažnai kiekvienoje kitu pavadinimu. Nuo v3.2.0 tai galioja ir tada, kai kategorijos importuojamos viena po kitos, taip pat jau importuotoms kategorijoms: **pirmenybę turi valstybinė**. Valstybinė šventė pakeičia viską, kas yra jos datoje, kitos kategorijos importas praleidžiamas ten, kur data jau užimta, o tarp dviejų nevalstybinių kategorijų lieka ta, kuri importuota pirma. Kelių dienų mokyklų atostogoms tai netaikoma, kaip ir šventės įrašui *(švenčiama)*, kuris tyčia atskirtas nuo tikrosios datos įrašo.

## Mokyklų atostogos ir kitos kelių dienų atostogos

![Kortelė, rodanti dviejų Vokietijos žemių mokyklų atostogų pradžią ir pabaigą, taip pat kelių dienų atostogų kelionės pradžią ir pabaigą](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Dauguma švenčių trunka vieną dieną. Mokyklų atostogos – ne, ir importas jas laiko tuo, kas jos yra. Trys žymimieji langeliai nustato, ką gausite, bet kokiu deriniu:

| Parinktis | Sukuria | Numatytoji |
|---|---|---|
| **Importuoti pirmą atostogų dieną** | `Summer Break (start)` | Įjungta |
| **Importuoti paskutinę atostogų dieną** | `Summer Break (end)` | Išjungta |
| **Importuoti kiekvieną atostogų dieną** | `Summer Break (day 1)` … `(day 45)`, po vieną įvykį kiekvienai | Išjungta |

Šios priesagos verčiamos į pačios Home Assistant kalbą – serveris vokiečių kalba rašo `(Beginn)`, `(Ende)`, `(Tag 3)`. Formuluotė nustatoma kuriant įrašą, todėl vėliau pakeitus serverio kalbą jau turimi įvykiai nepervadinami.

Šios parinktys rodomos tik šalims, kurių švenčių duomenyse iš tikrųjų yra tokių atostogų – praktiškai kelioms, turinčioms kategoriją **Mokyklų**. Visa kita importuojama lygiai kaip anksčiau.

**Pirma ir paskutinė diena apskaičiuojamos, o ne imamos iš duomenų.** Mokyklų kalendoriuje išvardytos tik mokslo dienos: Bavarijos 2026 m. rudens atostogos nurodytos nuo pirmadienio, lapkričio 2 d., iki penktadienio, lapkričio 6 d. Tačiau pamokos baigiasi penktadienį prieš tai ir prasideda pirmadienį po to, todėl atostogos iš tikrųjų trunka nuo šeštadienio, spalio 31 d., iki sekmadienio, lapkričio 8 d. – būtent tai ir importuojama. Pirma diena randama skaičiuojant atgal per savaitgalį ir gretimas valstybines šventes, paskutinė – lygiai taip pat skaičiuojant pirmyn. Savaitgalis imamas pagal pačią šalį, o ne laikomas šeštadieniu ir sekmadieniu, todėl ir Izraelio penktadienio / šeštadienio savaitgalis duoda teisingas datas. Įtraukiama ir šalia atostogų esanti valstybinė šventė: Berlyno atostogos, nurodytos kaip vienas penktadienis po Ascension Day, importuojamos nuo ketvirtadienio iki sekmadienio, nes ketvirtadienis ir yra Ascension Day.

**Vienas pavadinimas gali apimti kelerias atostogas.** Bavarija ir vasario, ir Velykų atostogas įrašo kaip `Oster-/Frühjahrsferien`; kiekviena Vokietijos žemė vienų Kalėdų atostogų pabaigą ir kitų pradžią įrašo kaip `Weihnachtsferien`. Todėl atostogos randamos kaip iš eilės einančių dienų sekos, o ne pagal pavadinimą, o per Naujuosius metus trunkančios atostogos lieka vienos ir nėra padalijamos sausio 1 d. Valstybinė šventė atostogų *viduje* jų taip pat nepadalija, nors ji nėra mokslo diena ir todėl nenurodyta – Badeno-Viurtembergo Velykų atostogų viduryje yra Good Friday, savaitgalis ir Easter Monday. Tik įprasta darbo diena tarp jų padaro jas dvejomis atostogomis.

**Sujungti pavadinimai išskiriami.** Kai dvejos atostogos turi vieną sudėtinį pavadinimą, kiekvienos gauna savąjį: `Oster-/Frühjahrsferien` tampa `Osterferien` ir `Frühjahrsferien`, o angliškai `Easter/Spring Break` tampa `Easter Break` ir `Spring Break`. Kuri pusė priklauso kurioms atostogoms, sprendžia valstybinės šventės, kurios į jas iš tikrųjų patenka, o ne pusių užrašymo tvarka – Bavarija pirmiau rašo Velykas, bet Velykų atostogos yra *vėlesnės*, o vasario – pavasarinės. Atostogos, kuriose nėra nė vienos valstybinės šventės, gauna tą pusę, kurios niekur nepririša jokia šventė; todėl ir Bavarijos vasario, ir Hamburgo kovo atostogos tampa `Frühjahrsferien`. Jei kalba sudėtinį pavadinimą sudaro atvirkščiai – ukrainiečių ir tajų kalbose bendras žodis eina pirmas, o pasviruoju brūkšniu skiriama pabaiga, – pavadinimas paliekamas visas, o ne neteisingai padalijamas. Atostogos, kurių taip atskirti nepavyksta, išlaiko sujungtą pavadinimą, sunumeruotą `(2)`, `(3)`.

Aukščiau esančioje ekrano kopijoje visa tai matyti vienoje kortelėje – Bavarijos ir Badeno-Viurtembergo mokyklų atostogos, importuotos pažymėjus **pirmą dieną** ir **paskutinę dieną**, taip pat kelių dienų atostogų kelionė ([Įvykiai, trunkantys kelias dienas](../one-time/#įvykiai-trunkantys-kelias-dienas)) ir, ties *Vacation*, įprastas vienos dienos vienkartinis įvykis be priesagos, nes nėra ko atskirti. Verta atkreipti dėmesį į dvi detales:

- **Dvi žemės skiriasi ten, kur iš tikrųjų skiriasi.** Jų rudens atostogos prasideda savaitės skirtumu (spalio 24 d. ir spalio 31 d.), o Kalėdų atostogos – vienos dienos skirtumu (gruodžio 23 d. ir gruodžio 24 d.), todėl jos lieka atskiromis eilutėmis. Tačiau abejos Kalėdų atostogos *baigiasi* tą patį sekmadienį, ir įjungus *Sujungti kelių šalių bendras šventes* toje vienoje eilutėje nurodomos abi vietos: `DE (Baden-Württemberg) · DE (Bayern)`. Sujungiama pagal atostogų dalį, o ne pagal visas atostogas.
- **Kiekviena data apskaičiuota, nė viena nėra iš sąrašo.** Šeštadienis, spalio 24 d., šeštadienis, spalio 31 d., sekmadienis, lapkričio 1 d., sekmadienis, lapkričio 8 d. – visos savaitgalio dienos, nė viena ne mokslo diena, nė vienos nėra švenčių duomenų bazėje. Tai dienos, kai pamokos iš tikrųjų baigiasi ir vėl prasideda.

> **Pastaba:** jei mokyklų atostogas importavote ankstesne versija, importuokite tą pačią šalį ir regioną iš naujo: tie įrašai atnaujinami vietoje ir perkeliami iš pirmosios nurodytos mokslo dienos į dieną, kai pamokos iš tikrųjų baigiasi. Niekas nedubliuojama, ir prieš tai nieko šalinti nereikia.

## Švenčių pavadinimai jūsų kalba

Kiekviena importuota šventė išlaiko pavadinimą, kuriuo buvo importuota. Jei biblioteka `holidays` neturi vertimo į jūsų kalbą – arba tiesiog norite kitokios formuluotės – spustelėkite tos šventės **Konfigūruoti** ir pasirinkite **Pavadinimas ir vertimai**: pasirinkite kalbą, įrašykite pavadinimą, ir viskas. Importuotą pavadinimą taip pat galima redaguoti, todėl `Assumption Day` gali tapti `Assumption of Mary`.

Biržos diena ten turi du laukus, po vieną kiekvienai formuluotei: **Pavadinimas** – biržos būsena (`European Central Bank closed`), iš anksto užpildyta taip, kaip Annuals ją formuluoja jūsų pasirinkta kalba, ir **Priežastis** – šventė, į kurią ji patenka (`New Year's Day`). Kortelė kiekvieną rodo žiūrinčiojo kalba, jei ją įrašėte.

Šie pavadinimai perduodami atskirame CSV, ne įvykių eksporte: **Konfigūruoti → Švenčių vertimai**. Jame yra tik tos šventės, kurioms iš tikrųjų suteikėte pavadinimą. Jo stulpeliai yra `country,subdivision,category,holiday_key,observed,language,name,status` – biržos dienai `name` yra priežastis, o `status` – jos pačios pavadinimas, šventei `status` lieka tuščias. Failas, sukurtas dar iki `status` atsiradimo, importuojamas kaip visada.

Suteikus kelių šalių tai pačiai šventei vienodą pavadinimą, kortelė gali jas sujungti į vieną eilutę – žr. [Šventės iš kelių vietų](../card-settings/#šventės-iš-kelių-vietų).
