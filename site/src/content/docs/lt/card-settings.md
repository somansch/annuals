---
title: "Ką rodo kortelė"
description: "Datos formatas, atgalinė atskaita, šventės iš kelių vietų, užduotys ir išoriniai kalendoriai."
---

## Datos formatas

**Datos formatas** (Nustatymai → Bendra) nustato, kaip [datos stulpelis](../card-list/#eilutės-stulpeliai) rašo įvykio datą. Aštuonios parinktys, kiekviena išskleidžiamajame sąraše rodoma kaip tikra data, o ne pavadinimas, todėl renkatės matydami rezultatą:

| Parinktis | en-US | de |
|---|---|---|
| Trumpas (numatytasis) | Aug 11 | 11. Aug. |
| Trumpas, metai, kai reikia | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Trumpas su savaitės diena | Wed, Aug 11 | Mi., 11. Aug. |
| Skaitinis | 8/11 | 11.8. |
| Skaitinis su metais | 8/11/2027 | 11.8.2027 |
| Ilgas | August 11, 2027 | 11. August 2027 |
| Tik savaitės diena | Wednesday | Mittwoch |
| Visas | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Dienos ir mėnesio tvarka, skyrikliai ir mėnesių rašyba imami iš pačios naršyklės lokalės duomenų, todėl kiekviena iš 18 kalbų laikosi savo tvarkos, ir jums nieko konfigūruoti nereikia. Antroji parinktis metus prideda tik ne einamųjų metų datoms – patogu kasmet pasikartojančių įvykių kortelėje, kur metai yra tik triukšmas, kol neatsiranda vienas įrašas, kuriam jie svarbūs ([vienkartinis įvykis](../one-time/#pačios-home-assistant-kortelėse) po dvejų metų arba įvykis, ką tik peržengęs Naujuosius metus).

Tas pats nustatymas valdo vietos žymeklį `{date}` [savo teksto stulpeliuose](../card-list/#eilutės-stulpeliai) ir [laiko juostos išdėstymo](../card-timeline/) parinktį **Rodyti datą**, todėl visa kortelė skaitoma vienodai. Visa data, parodoma bakstelėjus atgalinę atskaitą, tyčia paliekama nuošalyje: jos užduotis – nedviprasmiškai nurodyti dieną, kad ir kas būtų nustatyta stulpeliams.

**Rašyti „Šiandien“** (iš karto žemiau) nustato, ar datos stulpelis pačią įvykio dieną vietoj datos rašo „Šiandien“. Pagal numatytuosius nustatymus įjungta; išjunkite kortelei, kuri turi būti paprastas datų sąrašas.

## Atgalinė atskaita savaitėmis ir mėnesiais

**Atgalinė atskaita** (Nustatymai → Bendra) nustato, kaip rašomas atstumas dienomis. **Savaitėmis, mėnesiais ir metais** – numatytoji – palieka dienas viskam, kas arčiau nei dvi savaitės – *šiandien*, *rytoj*, *po 9 dienų*, – o toliau apvalina iki vieneto, kuris skamba natūraliai: *po 2 savaičių* likus 14 dienų, *po 8 savaičių* likus 55, *po 2 mėnesių* likus 60, *po 2 metų* likus 730. **Dienomis** visur rašo *po 47 dienų* ir *prieš 120 dienų*, kaip kiekviena kortelė rašė iki šio nustatymo atsiradimo. Formuluotė yra pačios naršyklės, pagal kortelės kalbą, todėl *za 3 tygodnie* skaičiuoja savaites taip, kaip įprasta lenkų kalboje, ir kortelei to žinoti nereikia. Tai taikoma visur, kur kortelė skaičiuoja: atgalinės atskaitos stulpelyje, vietos žymeklyje `{when}` ir [laiko juostos](../card-timeline/) sakinyje.

## Šventės iš kelių vietų

Kai kortelėje yra šventės iš daugiau nei vienos šalies ar regiono, kaip tai atrodo, nulemia trys nustatymai skirtuke Nustatymai → Įvykiai.

**Sujungti kelių šalių bendras šventes** sutraukia vieną keliose vietose minimą šventę į vieną eilutę ir po pavadinimo išvardija vietas. **Regiono formatas** regioną rašo kaip `US (California)`, o ne `US (CA)`; šalis bet kuriuo atveju lieka kodu.

![Penkių JAV valstijų šventės vienoje kortelėje, bendros šventės sujungtos į vieną eilutę](../../../assets/docs/annuals-card-holiday-joined-2.png)

Visoje šalyje švenčiamos šventės rodo vien šalį (`US`), nes būtent ten jos galioja; sujungta eilutė išvardija kiekvieną vietą, iš kurios jos atkeliavo (`US (Hawaii) · US (Illinois)`).

**Šalys ir regionai** apriboja kortelę dalimi to, ką importavote. Pasirinkus visus, filtro nėra, todėl vėliau importuota šalis atsiranda nekeičiant nustatymo. Atkreipkite dėmesį, kad visoje šalyje švenčiamos šventės neturi regiono, todėl pasirinkus tik `US (California)` rodomos vien Kalifornijos šventės be federalinių – pridėkite `US`, kad jos grįžtų.

### Kada nesujungiama

Sujungiama pagal **pavadinimą**, todėl dvi vietos, tą pačią dieną vadinančios skirtingai, lieka atskiros – `Day After Thanksgiving` ir `Friday After Thanksgiving` aukščiau esančioje ekrano kopijoje yra tas pats penktadienis. Tam ir skirtas [**Pavadinimas ir vertimai**](../holidays/#švenčių-pavadinimai-jūsų-kalba): pervadinkite vieną, kad sutaptų su kitu, ir kitą kartą piešdama kortelė jas sujungs.

Tarp skirtingų šalių tai įprastas atvejis, o ne išimtis, nes biblioteka `holidays` kiekvienos šalies pavadinimus pateikia tos šalies kalbomis – ir nėra priežasties ispanišką ar prancūzišką kalendorių dar versti į vokiečių kalbą. Importavus rugpjūčio 15 d. iš Bavarijos, Saro krašto, Ispanijos, Prancūzijos ir Italijos, gaunama `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` ir `Ferragosto`: viena šventė, penki įrašai, keturi skirtingi pavadinimai, todėl sujungiami tik du vokiški.

Vieną kartą suteikite trims nevokiškiems įrašams vokišką pavadinimą, ir visas rinkinys susitraukia į vieną eilutę:

![Viena šventė, minima penkiose keturių šalių vietose, sujungta į vieną eilutę](../../../assets/docs/annuals-card-holiday-joined.png)

Tas pats būdas tinka ir šaliai, kurios kalbos biblioteka visai neturi: kad ir kokiu pavadinimu šventė būtų importuota, galite jai suteikti pavadinimą kiekviena iš 18 kalbų, ir kortelė naudos tą, kuris atitinka jos pačios kalbos nustatymą.

## Užduotys

Nustatymai → Įvykiai → **Užduotys** nukreipia kortelę į vieną ar kelis jūsų turimus `todo.*` sąrašus. Kiekvienas įvykis, kuriam kuriame nors iš jų dar yra neatlikta užduotis, gauna mažą smeigtuko ženklelį ant piktogramos – priminimą, kad dar yra ką nuveikti, ten, kur ir taip žiūrite:

![Užduočių smeigtukų ženkleliai sąrašo ir laiko juostos išdėstymuose](../../../assets/docs/annuals-card-todo-tasks.png)

Ranka nieko susieti nereikia. Kortelė pati nustato, kuri užduotis priklauso kuriam įvykiui:

- **Pirmiausia terminas**, visada. Užduotis be termino arba su kitos dienos nei įvykis terminu niekada nesusiejama, kad ir kas parašyta jos tekste.
- **Tada pačios užduoties tekstas**, vertinant įvykio **visą vardą**, **vardą**, **tipą** ir **pasikartojimo numerį** šia tvarka. Todėl „Nupirkti dovaną: Anna Miller“ laimi prieš paprastą „Nupirkti dovaną“, kurios sutampa tik data.
- **Lygiosios paliekamos ramybėje.** Jei užduotis vienodai gerai tinka dviem tos dienos įvykiams, ji nesusiejama nė su vienu, o ne spėjama – ženklelis atsiranda tik ten, kur kortelė tikrai žino.

Tai puikiai dera su pridedamo [priminimų brėžinio](../blueprint/) neprivalomu užduočių sekimu, kuris į kiekvieną užduotį jau įrašo įvykio datą ir vardą, – bet ranka parašytos užduotys veikia lygiai taip pat gerai, jei tik terminas teisingas.

**Užbaigti iš kortelės** (pagal numatytuosius nustatymus įjungta, ta pati skiltis): spustelėjus įvykio su ženkleliu piktogramą, paprašoma patvirtinti ir visos to įvykio neatliktos užduotys pažymimos kaip atliktos. Veikia ant eilutės piktogramos sąrašo išdėstyme ir ant antraštės piktogramos bei išskleistame išsamiame sąraše [laiko juostos išdėstyme](../card-timeline/). Išjunkite, kad ženklelis liktų tik indikatoriumi. Ženklelis ant laiko juostos ašies taško bet kuriuo atveju tik rodomas, nes spustelėjus tašką jau atsidaro jo patarimas.

![Spustelėjus įvykio su ženkleliu piktogramą, jo užduotis užbaigiama iš kortelės](/annuals/docs/annuals-card-todo-tasks.gif)

**Tik su neatliktomis užduotimis** (Išdėstymas → Bendra → **Rodyti / slėpti**) tą patį susiejimą paverčia filtru: rodomi tik įvykiai, turintys dar neatliktą užduotį. Jis susiaurina šalia esančius jungiklius **Tik VIP** / **Tik svarbūs**, o ne prisijungia prie jų – tie du tarpusavyje veikia kaip „bent vienas iš jų“, o šis taikomas papildomai, todėl įjungus visus tris rodomi „VIP arba svarbūs įvykiai, kuriems dar yra ką nuveikti“. Kaip ir kiti du, jis susiaurina tik pačios Annuals įvykius: įterpto [išorinio kalendoriaus](#išoriniai-kalendoriai) įvykis niekada negali turėti užduoties, kurią kortelė matytų, todėl jis lieka sąraše, o ne atmetamas pagal sąlygą, kurios niekada negalėtų atitikti.

Ženklelio piktograma ir spalvos yra kartu su kitais ženkleliais skiltyje Išdėstymas → Paryškinimas: jungiklis **Užduotys**, naudojama MDI piktograma (pagal numatytuosius nustatymus `mdi:pin`) ir atskiros spalvos sąrašui bei laiko juostai (pagal numatytuosius nustatymus temos raudona) – lygiai tas pats valdiklių rinkinys, kurį turi VIP ir svarbūs įvykiai.

## Išoriniai kalendoriai

Nustatymai → Įvykiai → **Išoriniai kalendoriai** leidžia įterpti vieną ar kelis jau turimus Home Assistant `calendar.*` subjektus (Google, CalDAV, vietinio kalendoriaus pagalbininką, kitos integracijos kalendorių, ...) greta pačios Annuals įvykių toje pačioje kortelėje. Kitaip nei Annuals įvykis, išorinio kalendoriaus įvykis patenka į savo tikrąją datą – ne į kasmet pasikartojantį „kitą pasikartojimą“ – ir dieną, kurią dalijasi su kitais įvykiais, rikiuojamas pagal savo paros laiką (pirmiausia visos dienos įvykiai, tada įvykiai su laiku nuo anksčiausio); Annuals įvykis rikiuojamas kaip visos dienos, nebent tai [vienkartinis įvykis su laiku](../one-time/#paros-laikas).

Subjektų parinkiklyje pasirinkite bet kiek kalendorių; kiekvieno įvykiai, patenkantys į kortelės nustatytą dienų langą (`days_ahead`/`days_past`/`soon_days`, kaip ir visa kita), įtraukiami automatiškai – be importo žingsnio, be atskiro įrašo ir be poveikio pačios Annuals `types`/`categories`/VIP / svarbių įvykių filtrams, kurie kalendoriaus įvykiui tiesiog netaikomi.

Kelias dienas apimantis įrašas – atostogos bendrame šeimos kalendoriuje, konferencija, mokyklų atostogos – paklūsta nustatymui **Kelių dienų įvykiai** (Nustatymai → Įvykiai), tam pačiam kaip ir [vienkartinis įvykis su pabaigos data](../one-time/#įvykiai-trunkantys-kelias-dienas): jo pirma diena, paskutinė diena, abi arba po eilutę kiekvienai dienai. Kiekviena eilutė nurodo, kuri tai dalis, *Slidinėjimo kelionė (pradžia)* / *(pabaiga)* / *(diena 3)*, pačios kortelės kalba. Visos dienos įrašas skaitomas taip, kaip jį praneša Home Assistant – jo pabaiga yra kitas rytas, – todėl įrašas nuo pirmadienio iki penktadienio yra penkios dienos, o ne šešios; o įrašas su laiku, trunkantis po vidurnakčio, skaičiuoja dienas, kurias iš tikrųjų apima, pirmoje eilutėje išlaikydamas pradžios laiką, o paskutinėje – pabaigos. Įprastas susitikimas, prasidedantis ir pasibaigiantis tą pačią dieną, nesikeičia.

Norėdami rodyti kalendoriaus įvykio laiko intervalą, vietą ar aprašymą:

- **Sąrašo išdėstymas**: pridėkite stulpelį **Laikas**, **Vieta** ir (arba) **Aprašymas** ([Eilutės stulpeliai](../card-list/#eilutės-stulpeliai)) arba naudokite tuos pačius tris jungiklius pačiame tipo lauke (grupė **Tik išoriniams kalendoriams** skyriuje [Eilutės stulpeliai](../card-list/#eilutės-stulpeliai)) – bet kuriuo atveju įvykiui, neturinčiam nė vieno iš jų, jie lieka tušti.
- **Laiko juostos išdėstymas**: įjunkite **Rodyti laiką** / **Rodyti vietą** / **Rodyti aprašymą** (Išdėstymas → Laiko juosta → Parinktys) – kiekvienas prideda savo dalį į tuos pačius pabaigos skliaustus, kuriuos jau naudoja **Rodyti datą**, pvz., „...po 3 dienų (15:00–16:00 · Namai · Savaitinis susitikimas)“. Visi keturi yra nepriklausomi jungikliai; vienu metu gali būti įjungtas bet koks jų derinys (arba nė vienas).

Kalendoriaus įvykio piktograma imama iš paties šaltinio kalendoriaus. Jo taško ir teksto spalva atitinka to konkretaus kalendoriaus **kalendoriaus spalvą** – kiekvienas įterptas kalendorius turi savo spalvą, o ne vieną bendrą. Jo „tipo“ tekstas – visur, kur eilutė ar laiko juostos sakinys jį rodytų – pagal numatytuosius nustatymus yra šaltinio kalendoriaus pavadinimas, pvz., „Komandos susitikimas - Šeima“, taip pat, kaip Annuals įvykis rodo „Anna - Gimtadienis“ (išjunkite tai jungikliu **Kalendoriaus pavadinimas**, kai laikas, vieta ir aprašymas jau pasako pakankamai).

Laikas, vieta ir aprašymas skirtuke Dizainas turi po atskirą eilutę skiltyje **Išorinio kalendoriaus laukai**, nesvarbu, ar laukas yra atskirame stulpelyje, ar tipo stulpelyje, todėl ilgą aprašymą galima sumažinti nemažinant virš jo esančio laiko. Visi trys pagal numatytuosius nustatymus naudoja temos antrinę teksto spalvą. Paprastai pakanka juos išskirti iš aplinkinių Annuals laukų, kad įterpto kalendoriaus įrašas iš karto skirtųsi nuo Annuals įvykio be papildomo tai nurodančio stulpelio. Ši grupė atsiranda tik tada, kai kalendorius iš tikrųjų įterptas.

## Tai, kas jau praėjo

**Slėpti tai, kas jau praėjo** (Nustatymai → Laikotarpis) pašalina šiandienos įvykį iš kortelės, kai praeina jo pabaigos laikas. Susitikimas nuo 14 iki 15 val. dingsta 15 val., o turintis pradžią, bet ne pabaigą – vos prasidėjęs. Eilutė dingsta pati: kortelė nustato tos minutės laikmatį, o nelaukia, kol ją perpieš kas nors kitas, todėl ir atidarytas paliktas prietaisų skydelis neatsilieka.

Tai veikia tik įvykius su paros laiku – [išorinio kalendoriaus](#išoriniai-kalendoriai) susitikimus ir Annuals įvykį, kuriam nurodytas **Laikas**. Visos dienos įvykis, kaip ir visada, lieka iki dienos pabaigos, taip pat ir viskas kitomis dienomis. Kol ekrane yra per [Kalendoriaus naršymą](../card-navigation/#kalendoriaus-naršymas) pasirinktas laikotarpis, bet kuriuo atveju rodomas visas laikotarpis su praėjusiomis dienomis.

Įjungta nuo pat pradžių. Išjungus šiandienos įvykiai lieka iki vidurnakčio.
