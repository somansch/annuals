---
title: "Vienkartiniai įvykiai"
description: "Atgalinė atskaita iki vienos datos: per kelias dienas, su paros laiku ir pačios Home Assistant kortelėse."
---

Vienkartinis įvykis yra viena data, kuri nepasikartoja: užsakyta kelionė, susitikimas, pristatymas. Jam reikia metų, jis neturi pasikartojimo numerio ir ištrinamas vidurnaktį po to, kai baigiasi – nebent jį [paliekate](#įvykio-palikimas-po-datos).

## Įvykiai, trunkantys kelias dienas

Vienkartinis įvykis gali turėti lauką **Pabaigos data** – būtent jis vieną datą paverčia atostogų kelione, konferencija ar buvimu ligoninėje. Palikite jį tuščią, ir niekas nesikeis; užpildykite, ir įvykis truks nuo pradžios datos iki tos dienos imtinai. Ekrano kopijoje skyriuje [Mokyklų atostogos ir kitos kelių dienų atostogos](../holidays/#mokyklų-atostogos-ir-kitos-kelių-dienų-atostogos) matyti toks įvykis: kelionė, rodoma kaip jos pradžia ir pabaiga, greta paprasto vienos dienos vienkartinio įvykio be jokios priesagos.

Kas pasikeičia, kai ji nurodyta:

- Atgalinė atskaita ir toliau skaičiuoja iki **pradžios**, o paskui visą įvykio laiką **lieka 0**, užuot tapusi neigiama. Šiuos du atvejus atskiria `in_progress`.
- Atsiranda papildomi atributai: `end_date`, `days_until_end`, `duration_days`, `in_progress` ir `reminder_message_end` (išversta atgalinės atskaitos frazė *pabaigai*, pvz., „po 3 dienų“). Vienos dienos įvykiai jų neturi, todėl viskas, kas juos skaito, jų buvimą gali suprasti kaip „šis trunka kelias dienas“.
- Įvykis **pašalinamas po paskutinės dienos**, o ne po pirmosios – dviejų savaičių atostogos prietaisų skydelyje lieka visas dvi savaites.
- **Kalendoriaus subjekte** tai vienas visos dienos įvykis, apimantis visą laikotarpį, o ne viena diena pradžioje.
- **[Prietaisų skydelio kortelė](../card/)** gali jį rodyti kaip pirmą dieną, paskutinę dieną, abi arba po eilutę kiekvienai dienai – Įvykiai → *Kelių dienų įvykiai*. Tas pats nustatymas galioja ir kelių dienų įrašui iš [įterpto kalendoriaus](../card-settings/#išoriniai-kalendoriai), todėl nustatymas rodomas, kai tokį įrašą gali pateikti bent vienas šaltinis. Kiekviena eilutė nurodo, kuri tai dalis – `Vacation (start)`, `(end)`, `(day 3)`, kalba, kuria skaitoma kortelė, – todėl jos nesupainiosite su įprasta vienos dienos eilute. Kiekviena eilutė skaičiuoja nuo savo dienos, todėl kiekvienai galioja pačios kortelės praėjusių įvykių nustatymai: penktą dviejų savaičių dieną kiekvienos dienos sąrašas prasideda nuo penktosios dienos, o *pirmos dienos* eilutės nebėra, nebent kortelė rodo praėjusius įvykius. Todėl kortelė su nustatymu *Tik pirma diena* nustoja rodyti kelionę, kai ši prasideda – *Pirma ir paskutinė diena* ją išlaiko iki pabaigos eilutės, *Kiekviena diena* – per tą dieną, kuri tuo metu yra.
- **[Priminimų brėžinys](../blueprint/)** gali skaičiuoti iki pradžios, iki pabaigos arba iki abiejų, kiekvienai naudodamas tas pačias „dienų prieš“ ribas – Kelių dienų įvykiai (Multi-day events) → *Apie ką priminti (Remind about)*. Įjungus užduočių sekimą, išvykimas ir grįžimas tampa dviem atskiromis užduotimis, o ne viena, kurią galėtų užbaigti bet kuris iš jų.

Stulpelis **end_date** perduodamas ir [įvykių CSV](../export/) kaip ISO data `YYYY-MM-DD`. Anksčiau, kol jo dar nebuvo, sukurtas CSV importuojamas be pakeitimų.

## Paros laikas

Vienkartiniam įvykiui galima nurodyti **Laikas** – koncertas 20:00, skrydis 06:15 – ir, jei norite, **Pabaigos laikas**. Atgalinė atskaita nesikeičia: jutiklis ir toliau skaičiuoja dienas, o `in 5 days` lieka `in 5 days`. Pasikeičia tai, kur įvykis turi rodyti laiką:

- **Kalendoriaus subjektas** jį rodo kaip įrašą su laiku, o ne visos dienos įrašą, nuo pradžios iki pabaigos laiko – arba valandos trukmės, jei pabaiga nenurodyta, kaip susitikimams įprasta kiekvienoje kalendoriaus programoje. [Kelių dienų įvykio](#įvykiai-trunkantys-kelias-dienas) laikas taikomas pirmajai dienai, o pabaigos laikas – paskutinei; be pabaigos laiko jis tęsiasi iki tos paskutinės dienos pabaigos.
- **[Prietaisų skydelio kortelė](../card/)** jį rodo taip pat, kaip ir [įterpto kalendoriaus](../card-settings/#išoriniai-kalendoriai) laiką: *20:00–22:30* tipo langelyje, kai skiltyje [Eilutės stulpeliai](../card-list/#eilutės-stulpeliai) įjungtas **Laikas**, ir vietos žymeklyje `{time}`. Įvykiai su laiku per dieną rikiuojami pagal laiką, po visos dienos įvykių.
- Jutiklis turi atributus `time` ir `end_time`, o [CSV](../import-csv/) – du stulpelius tais pačiais pavadinimais.

Pabaigos laikui reikia pradžios laiko, ir vienos dienos įvykyje jis turi būti vėlesnis; kelių dienų įvykyje jis priklauso paskutinei dienai, todėl tinka bet kuris tos dienos laikas.

## Įvykio palikimas po datos

Įjunkite **Palikti po datos**, ir pasibaigęs įvykis neištrinamas. Tada jis skaičiuoja į kitą pusę: praėjusias dienas. Būtent to reikia kortelei „dienų nuo“ – diena, kai įsikraustėte, diena, kai metėte rūkyti.

![Du laukai vienkartinio įvykio formoje: jungiklis „Palikti po datos“ ir „Kiek dienų palikti“](../../../assets/docs/one-time-keep-event.png)

- **Kiek dienų palikti** nurodo, kiek laiko jis lieka: įvykis ištrinamas praėjus tiek dienų po pabaigos. Palikus tuščią, jis lieka, kol jį ištrinsite patys. Skaičius naudojamas tik tada, kai jungiklis įjungtas.
- Jutiklis skaičiuoja toliau už nulio: `-1` kitą dieną, `-2` dar kitą. Tas pats skaičius be minuso yra atributas `days_since`, kuris atsiranda tik įvykiui pasibaigus. `reminder_message` skamba „Vakar“ ir „prieš 12 d.“.
- [Kelių dienų įvykis](#įvykiai-trunkantys-kelias-dienas) skaičiuoja nuo **paskutinės** dienos, ir palikimo dienos skaičiuojamos taip pat nuo jos.
- **[Prietaisų skydelio kortelė](../card/)** rodo jį kaip praėjusį įvykį – *prieš 12 dienų* – tol, kol jis paliktas, kad ir ką sakytų pačios kortelės *Dienų atgal*. Kelių dienų įvykis tada yra viena eilutė, paskutinę jo dieną.
- **Kalendoriaus subjektas** palieka jį jo datoje, kaip bet kurį praėjusį įrašą.
- **[Priminimų brėžinys](../blueprint/)** apie jį neprimena: jo „dienų prieš“ niekada nesutampa su neigiamu skaičiumi.
- [CSV](../import-csv/) abu perduoda kaip stulpelius `keep_after` ir `keep_days`.

![Kortelė, rodanti keturis paliktus vienkartinius įvykius kaip praėjusias eilutes, nuo vakar iki prieš 3 metus, virš dar laukiančių įvykių](../../../assets/docs/one-time-keep-event-card.png)

Kuriant įvykį, jo data gali būti jau praėjusi. Markdown kortelė, skaičiuojanti nuo jo į priekį:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Pačios Home Assistant kortelėse

![Ženklelis, plytelės kortelė ir Markdown kortelė, rodančios to paties vienkartinio įvykio atgalinę atskaitą](../../../assets/docs/one-time-examples.png)

Vienkartinio įvykio jutiklis (`state` = likusios dienos, taip pat atributai `full_name` ir `next_date`) veikia su pačios Home Assistant integruotomis kortelėmis – jokios papildomos kortelės nereikia. Trys būdai jį parodyti, nuo mažiausio iki lanksčiausio:

- **Ženklelis** (rodinio viršuje arba antraštės kortelėje) – **Nustatymai** (pieštuko piktograma) → **Pridėti ženklelį** → pasirinkite įvykio jutiklį. Rodo jo piktogramą, pavadinimą ir „X dienų“ kaip mažą kapsulę.
- **Plytelės kortelė** – pridėkite kortelę, pasirinkite jutiklį; siūloma plytelės kortelė rodo tą patį kaip mažą atskirą kortelę.
- **Markdown kortelė** – visam sakiniui, kuris keičiasi atskaitai artėjant prie nulio (pvz., „Dar 3 dienos“ → „Prasideda rytoj!“ → „Šiandien ta diena! 🎉“):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Pakeiskite `sensor.annuals_one_time_vacation` savo vienkartinio įvykio subjekto ID, ir galėsite naudoti bet kurį iš jų tokį, koks yra.
