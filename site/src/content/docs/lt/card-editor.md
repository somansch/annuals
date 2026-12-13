---
title: "Vizualusis redaktorius"
description: "Kaip išdėstytas redaktorius ir kodėl jis rodo tik dalį savęs."
---

![Annuals kortelės vizualusis redaktorius](../../../assets/docs/annuals-card-editor.png)

Redaktorius padalytas į du skydelius. **Nustatymai** apima tai, ką kortelė rodo – **Bendra** (pavadinimas, kalba, datos formatas), **Įvykiai** (kokius tipus įtraukti, šventės, užduotys, išoriniai kalendoriai) ir **Laikotarpis** (dienos į priekį, dienos atgal, „netrukus“ riba). **Išdėstymas** apima tai, kaip ji atrodo – **Bendra** (sąrašas ar laiko juosta ir įvykių filtrai), **Sąrašo rodinys** (eilutės stulpeliai, skirtukai, bakstelėjimo veiksmai), **Laiko juosta**, **Dizainas** (po bloką kiekvienam elementui: jo spalva, šriftas, stilius), **Paryškinimas** (ženkleliai ir būsenų spalvos) ir **Kortelės fonas**.

Nustatymų daug, ir forma, rodanti juos visus iš karto, būtų nepatogi. Todėl redaktorius rodo tik tai, ką jūsų kortelė iš tikrųjų gali naudoti, ir nieko daugiau. Skirtukuose **Dizainas** ir **Paryškinimas** kiekvienas blokas dar susiskleidžia į vieną eilutę: skirtukas išvardija, ką galima nustatyti, o spustelėjus eilutę ji atsidaro – elemento spalva ir šriftas skirtuke Dizainas, įvykio tipo ar įterpto kalendoriaus spalvos žemiau tame pačiame skirtuke, ženklelio piktograma ir spalvos arba būsenos spalvos skirtuke Paryškinimas. Atidarius vieną, ankstesnis užsidaro. Tokioje eilutėje esantys jungikliai ir toliau veikia kaip jungikliai, todėl ženklelis įjungiamas ir jo vieta parenkama toje pačioje eilutėje, kurioje jis įvardytas. Valdiklis atsiranda, kai tenkinama bent viena iš dviejų sąlygų:

- **Duomenys yra.** Laiko, vietos ir aprašymo nustatymai laukia, kol bus įterptas [išorinis kalendorius](../card-settings/#išoriniai-kalendoriai); užduočių filtras ir ženklelis laukia [užduočių sąrašo](../card-settings/#užduotys); švenčių nustatymai laukia, kol šventės bus tarp pasirinktų įvykių tipų, o kiekvienas įvykių tipas turi savo bloką tik tol, kol yra pasirinktas.
- **Funkcija įjungta.** Spalvos laukas atsiranda, kai įjungiamas jo jungiklis; akcento juostos blokas – kai tas stulpelis yra eilutėje; trys datos bloko eilutės atsiranda kartu su datos bloko stulpeliu; laiko juostos išdėstyme dingsta visi tik sąrašui skirti nustatymai, ir atvirkščiai; o visas laiko juostos skydelis susitraukia į vienos eilutės pastabą, kol kortelė yra sąrašo išdėstymo.

Dvi taisyklės neleidžia paslėpti to, ko jums dar reikia. **Viskas, ką iš tikrųjų sukonfigūravote, lieka matoma**, net kai jos šaltinis dingsta – pašalinus užduočių sąrašą, jūsų nustatyti užduočių nustatymai lieka ir laukia kito sąrašo. O `{placeholder}` [savo teksto stulpelyje](../card-list/#eilutės-stulpeliai) laikomas to lauko naudojimu, todėl su `{name} turns {occurrence}` vardo ir pasikartojimo įrašai skirtuke Dizainas lieka.

Kiekviena eilutė turi **„i“** su sakiniu, ką ji daro, todėl niekur nereikia spėlioti vien iš užrašo.

## Kur ką rasti

| Vieta redaktoriuje | Aprašyta |
| --- | --- |
| Nustatymai → **Bendra** | Kortelės pavadinimas, skiltis **Mygtukai** – [„+“ ir eilutės pieštukas bei šiukšliadėžė](../card-navigation/#pridėjimas-redagavimas-ir-ištrynimas-iš-kortelės), tada **Tekstas ir formatas**: [eilutė, kai įvykių nėra](../card/), [Datos formatas](../card-settings/#datos-formatas), Kalba ir Atgalinė atskaita |
| Nustatymai → **Įvykiai** | [Šventės iš kelių vietų](../card-settings/#šventės-iš-kelių-vietų), [Užduotys](../card-settings/#užduotys), [Išoriniai kalendoriai](../card-settings/#išoriniai-kalendoriai) |
| Nustatymai → **Laikotarpis** | [**Slėpti tai, kas jau praėjo**](../card-settings/#tai-kas-jau-praėjo), dienos į priekį, dienos atgal ir „netrukus“ riba – vienas jungiklis ir trys paprasti skaičių laukai; įjungus [Kalendoriaus naršymą](../card-navigation/#kalendoriaus-naršymas), jie formuoja sąrašą, su kuriuo kortelė atsidaro, o perverstas laikotarpis paiso tik ribos |
| Išdėstymas → **Bendra** | Išdėstymo jungiklis ir VIP / svarbių / neatliktų užduočių filtrai |
| Išdėstymas → **Sąrašo rodinys** | [Kalendoriaus naršymas](../card-navigation/#kalendoriaus-naršymas), [Eilutės stulpeliai](../card-list/#eilutės-stulpeliai), [Dienų, savaičių ir mėnesių skirtukai](../card-list/#dienų-savaičių-ir-mėnesių-skirtukai), [Eilutės spustelėjimo / bakstelėjimo elgsena](../card-list/#eilutės-spustelėjimo--bakstelėjimo-elgsena), taip pat suskleidimas ir *Minimali* skyriuje [Kortelės dydis](../card/#kortelės-dydis) |
| Išdėstymas → **Laiko juosta** | [Laiko juostos išdėstymas](../card-timeline/) |
| Išdėstymas → **Dizainas** ir **Paryškinimas** | [Eilučių spalvos](../card-design/#eilučių-spalvos), [Piktogramų animacijos](../card-design/#piktogramų-animacijos) – o per jas kiekvieno elemento spalva ir šriftas, taip pat blokas **Mygtukai** – [trijų mygtukų dydis, piktograma ir spalva](../card-navigation/#pridėjimas-redagavimas-ir-ištrynimas-iš-kortelės) |
| Išdėstymas → **Kortelės fonas** | Spalva, paveikslėlis, jo dydis ir nepermatomumas – viskas už vieno jungiklio |
