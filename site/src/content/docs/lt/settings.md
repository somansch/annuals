---
title: "Annuals nustatymai"
description: "Jubiliejai, užduočių sąrašai, importas, eksportas ir šalinimas vienoje vietoje."
---

Keli bendri visų įvykių įrankiai – jubiliejų numeriai, užduočių sąrašų susiejimas, masinis importas ir eksportas, švenčių pavadinimų vertimai ir masinis šalinimas – yra vienoje vietoje, atskirai nuo bet kurio konkretaus įvykio: tai **„Annuals nustatymai“ hub įrašas**, sukuriamas per [pirmąją sąranką](../setup/). Raskite jį skiltyje **Nustatymai → Prietaisai ir paslaugos → Annuals** ir spustelėkite **Konfigūruoti**:

![„Annuals nustatymai“ hub meniu](../../../assets/docs/annuals-settings-summary.png)

## Metiniai nustatymai (automatiniai jubiliejai)

Be ranka nustatomos žymos **VIP** ([Įvykio pridėjimas](../events/)), Annuals gali automatiškai pažymėti įvykį kaip **svarbų** pagal artėjančio pasikartojimo numerį – pvz., 18-ąjį, 30-ąjį ar 50-ąjį gimtadienį arba 25-ąją vestuvių sukaktį. Tai apskaičiuojama kiekvienam įvykių tipui pagal jubiliejinių pasikartojimo numerių sąrašą, kurį galima redaguoti skiltyje **Annuals nustatymai → Konfigūruoti → Metiniai nustatymai**.

Kiekvienas įvykių tipas turi savo kableliais skiriamą pasikartojimo numerių sąrašą (pvz., `18,21,30,40,50,60,65,70,75,80,85,90,95,100` gimtadieniams), iš anksto užpildytą prasmingomis, tradicijomis paremtomis reikšmėmis – apvaliais skaičiais ir tradiciniais „ypatingais“ gimtadieniais, 5 metų žingsniais darbo sukaktims ir taip toliau. Redaguokite lauką, kad pakeistumėte jubiliejus, arba visai jį išvalykite, kad tam tipui svarbių įvykių atpažinimas būtų išjungtas. Vardadieniai ir pasirinktiniai įvykiai neturi nusistovėjusios tradicijos, todėl jų laukai pagal numatytuosius nustatymus tušti (jie niekada automatiškai netampa svarbūs), nebent nurodysite savo sąrašą.

Ir `vip`, ir `important` pateikiami kaip jutiklio atributai (žr. [Sukuriami subjektai](../entities/)), ir abu naudojami [Annuals prietaisų skydelio kortelės](../card/) filtruose ir ženkleliuose – VIP yra ranka nustatoma nuolatinė vieno įvykio žyma, o svarbumas nustatomas automatiškai ir galioja tik tais metais, kai pasiekiamas jubiliejus.

Ta pati forma baigiasi lauku **Užduočių sąrašai**, kuriame pasirenkami `todo.*` sąrašai, kurių dar neatliktos užduotys turi žymėti įvykį. Tada kiekvieno įvykio jutiklis turi atributą `todo` (žr. [Sukuriami subjektai](../entities/)) – `true`, kol su juo susieta bent viena neatlikta užduotis, `false` kitu atveju – todėl šablonas, automatizavimas ar bet kuri kita kortelė gali reaguoti į tai, kad „šiam įvykiui dar yra ką nuveikti“, be Annuals kortelės. Užduotis susiejama taip pat, kaip ją susieja [prietaisų skydelio kortelė](../card-settings/#užduotys): pirmiausia pagal terminą, tada pagal tai, ar jos pačios tekstas mini įvykį (visas vardas, vardas, tipas, pasikartojimo numeris), o užduotis, vienodai gerai tinkanti dviem įvykiams, paliekama nesusieta. Atributas atnaujinamas kaskart pasikeitus vienam iš pasirinktų sąrašų ir dar kartą po vidurnakčio, kai pasislenka kitos įvykių datos; palikite lauką tuščią, kad tai išjungtumėte, ir `todo` visur bus tiesiog `false`.

Šis laukas tyčia atskirtas nuo prietaisų skydelio kortelės parinkties **Užduotys**: šis veikia serveryje ir yra bendras viskam, kas skaito jutiklį, o kortelės parinktis galioja tik tai kortelei ir perduoda jai pačias užduotis, kurių reikia, kad ji galėtų siūlyti jas užbaigti. Paprastai abiejuose nurodomi tie patys sąrašai, bet nė vienas nereikalauja kito.

## Importuoti įvykius

![Įvykių importo šaltinio pasirinkimas](../../../assets/docs/annuals-settings-import.png)

Pasirinkite šaltinį, iš kurio importuoti – tai praverčia, kai norite įkelti visą kontaktų sąrašą, kalendorių ar šalies šventes iš karto, o ne pridėti įvykius po vieną:

- **[CSV](../import-csv/)** – paprastas skaičiuoklės failas, po eilutę kiekvienam įvykiui.
- **[ICS kalendorius](../import-calendar/#ics-kalendorius)** – eksportuotas „Gimtadienių“ kalendorius.
- **[vCard](../import-calendar/#vcard-vcf-failas)** – eksportuota kontakto kortelė: gimtadieniai arba visos kitos kontakto datos (sukaktys, ...).
- **[Šventės](../holidays/)** – visos šalies (ir, jei norite, valstijos / provincijos) valstybinės šventės.
- **[Biržos](../stock-exchange/)** – dienos, kai birža uždaryta, ir dienos, kai ji užsidaro anksčiau.

## Eksportuoti įvykius į CSV

Sukuria visų jūsų pridėtų ir iš CSV, ICS ar vCard failo importuotų įvykių CSV, paruoštą importuoti atgal nepakeistą arba laikyti kaip atsarginę kopiją – žr. [Įvykių eksportavimas](../export/).

## Pašalinti įvykius

Pašalina tik tuos įvykius, kuriuos iš tikrųjų sukūrė konkretus šaltinis – **Importuoti per ICS**, **Importuoti per vCard**, **Šventės** arba **Biržos** – neliesdamas ranka pridėtų įvykių, iš CSV importuotų įvykių ar įvykių iš bet kurio kito šaltinio. Kiekvieno importo puslapyje paaiškinta jo šalinimo parinktis. Šventes galima šalinti partijomis pagal šalį ar regioną, kelias iš karto arba visas vienu kartu.

## Ištrinti visus Annuals duomenis

Visam laikui pašalina visus įvykių įrašus, bendrus kalendorius ir patį hub – visą integraciją ir viską, ką ji sukūrė. Prieš ką nors ištrinant reikia patvirtinti įspėjimo ekraną; to atšaukti negalima.
