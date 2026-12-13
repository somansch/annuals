---
title: "Spalvos ir animacijos"
description: "Elementų, įvykių tipų ir būsenų spalvos bei piktogramų animacijos."
---

## Eilučių spalvos

Iš pradžių eilutės spalva pasako, kiek artimas jos įvykis: įprastos eilutės ima spalvą **Akcento**, šiandienos – **Šiandien**, o artimiausių dienų – **Netrukus**. Viskas žemiau yra grandinė, kurioje kiekvienas žingsnis pakeičia ankstesnį, todėl galite eiti tiek toli, kiek norite, ir sustoti:

1. **Pačios kortelės numatytosios reikšmės** – taip atrodo nepakeista kortelė.
2. **Dizainas** – kiekvieno eilutės elemento spalva (Išdėstymas → Dizainas): piktogramos blokas, akcento juosta, vardas, tipas, atgalinė atskaita ir taip toliau. Nustatyta čia, ji galioja visoms eilutėms.
3. **Įvykių tipai** – įjunkite **Eilučių dizainas pagal įvykio tipą** (Išdėstymas → Dizainas), ir kiekvienas tipas savo eilutėms pakeis skirtuko Dizainas nustatymus.
4. **Įvykio būsena** – blokai **Praėję įvykiai**, **Šiandien** ir **Netrukus** (Išdėstymas → Paryškinimas) pakeičia abu tos būsenos eilutėms.

**Eilučių dizainas pagal įvykio tipą** kiekvienam įvykių tipui – ir kiekvienam [įterptam kalendoriui](../card-settings/#išoriniai-kalendoriai), kurio įvykiai priklauso savo kalendoriui, o ne bendram tipui – suteikia atskirą bloką, suskleistą iki jį įvardijančios eilutės. Sąrašo išdėstyme kiekvienas blokas turi keturis nustatymus, kiekvieną už savo jungiklio – bloką pradeda **Piktograma**, **Akcento juosta** ir **Visa eilutė**, kiekvienas su savo **i**, paaiškinančiu, ką jis nuspalvina, ir su spalvos eilute, atsirandančia iš karto po juo – todėl blokas lieka tokio dydžio, kiek jo iš tikrųjų naudojate:

| Nustatymas | Nuspalvina |
| --- | --- |
| **Visos eilutės spalva** | eilutės tekstą, jos piktogramą ir akcento juostą kartu |
| **Akcento juostos spalva** | tik stulpelį [Akcento juosta](../card-list/#eilutės-stulpeliai) – rodoma, kol tas stulpelis naudojamas |
| **Piktogramos spalva** | tik eilutės pradžios piktogramą |
| **Piktogramos animacija** | to tipo piktogramas – Pulsavimas, Šokinėjimas, Drebėjimas, Sukimasis arba Mirksėjimas |

Laiko juostos išdėstymas neturi nei eilutės, kurią būtų galima nuspalvinti, nei juostos, todėl jos blokuose yra **Įrašo teksto spalva** (antraštės sakinys ir įvykio eilutė išsamiame sąraše), **Piktogramos spalva** (taškas ir simboliai antraštėje bei išsamiame sąraše) ir ta pati **Piktogramos animacija**.

Kiekvienas spalvos laukas pagal numatytuosius nustatymus tuščias, o tai reiškia „paties tipo spalva“ – ta, kuria laiko juosta piešia jo taškus, – ir kiekvieno lauko spalvos pavyzdys ją parodo, todėl jau iš nepakeistos eilutės matyti, kaip ji atrodys. Kiekvienas įterptas kalendorius prasideda spalva, kurią tam kalendoriaus subjektui saugo pati Home Assistant, todėl du kalendoriai skiriasi dar nieko nesukonfigūravus.

**Įvykio būsena** (Išdėstymas → Paryškinimas) taria paskutinį žodį. Trys blokai – **Praėję įvykiai**, **Šiandien**, **Netrukus** – kiekvienas turi **Fono spalva** (atspalvis per visą eilutę), **Viso teksto spalva**, **Akcento juostos spalva**, **Piktogramos spalva** ir **Piktogramos animacija**. Kiekvienas iš paskutinių keturių turi paprastą įjungimo jungiklį: išjungus nustatymas susiskleidžia, o eilutė ima tai, kas galiojo prieš jį – įvykio tipo spalvą, kai įjungta *Eilučių dizainas pagal įvykio tipą*, dizaino numatytąją, kai ne. Šiandien ir Netrukus prasideda su pakeistomis spalvomis, todėl ir išsiskiria; Praėję įvykiai nepakeičia nieko, ir nė viena būsena neprasideda su animacija, nes kiekviena animacija prasideda nuo *Nėra*, o atidarytas laukas, kuris nieko nekeičia, tik užimtų vietą. Laiko juosta turi tuos pačius blokus, tik be *Fono spalva* ir *Akcento juostos spalva* – ji neturi nei vieno, nei kito.

## Piktogramų animacijos

Piktograma gali turėti kartotinę animaciją – **Pulsavimas**, **Šokinėjimas**, **Drebėjimas**, **Sukimasis** arba **Mirksėjimas** – ir ji laikosi tos pačios grandinės kaip spalvos, todėl galite nustatyti vieną visai kortelei ir pakeisti ją ten, kur svarbu:

1. **Išdėstymas → Dizainas → Piktograma → Animacija** nustato vieną animaciją visoms kortelės piktogramoms.
2. Kiekvienas **įvykių tipas** gali ją pakeisti savo eilutėje *Piktogramos animacija* skiltyje [Eilučių dizainas pagal įvykio tipą](#eilučių-spalvos) – taip pat ir kiekvienas [įterptas kalendorius](../card-settings/#išoriniai-kalendoriai), toje pačioje eilutėje.
3. Kiekviena **įvykio būsena** gali pakeisti abi, savo eilutėje *Piktogramos animacija* skiltyje Išdėstymas → Paryškinimas.

Visi trys vienodai galioja ir sąrašo, ir laiko juostos išdėstymuose. Kiekvienas žingsnis prasideda nuo *Nėra*, todėl niekas nejuda, kol to nepaprašote – patogu, kai šiandienos ar artėjantys įvykiai turi išsiskirti iš pirmo žvilgsnio:

![Pulsuojanti artėjančios šventės piktogramos animacija](/annuals/docs/holiday_small_animated.gif)

## Pavyzdys

Viską, ką kortelė piešia, galima nustatyti jos redaktoriuje, po vieną elementą: eilutės vardo, tipo, ženklelio, datos ir piktogramos spalvas, jų šriftų dydžius ir stilius (pusjuodis, kursyvas, pabrauktas, didžiosios raidės), praėjusių, šiandienos ir artimiausių įvykių atspalvius, pačios kortelės foną, iš kokių stulpelių ir kokia tvarka sudaryta eilutė, ir tą patį dar kartą laiko juostai, darbotvarkei bei minimaliai eilutei. Be YAML, be card-mod, be CSS – o ko kortelė nenustato, tas seka jūsų Home Assistant temą, todėl nepakeista kortelė pritampa savaime.

![Penki vien redaktoriuje pertvarkyti vaizdai – sąrašas, darbotvarkė, minimali eilutė, laiko juosta ir kompaktiška eilutė, kiekvienas su savo spalvomis, šriftais, ženkleliais ir paryškinimais, – su animuotomis įvykių piktogramomis](/annuals/docs/annuals-card-presets-custom.gif)

Penki vaizdai, tie patys įvykiai, nieko bendro, išskyrus duomenis. Norint apipavidalinti visą prietaisų skydelį iš karto, o ne kortelę po kortelės, kiekvienas iš šių nustatymų yra ir [CSS kintamasis](../card-css/).
