---
title: "Ypatingos dienos"
description: "Keliamieji metai ir mirusių žmonių dienos."
---

## Keliamieji metai

Skaičiuodama dienas iki kitos sukakties, integracija atsižvelgia į keliamuosius metus (vasario 29 d.).

Jei jūsų gimtadienis yra vasario 29 d., jis apskaičiuojamas teisingai ir nenukeliamas į kovo 1 d. – nekeliamaisiais metais jis tenka vasario 28 d.

Konkrečiai:
- Keliamieji metai (pvz., 2028): įvykis tenka lygiai vasario 29 d.
- Nekeliamieji metai (2025, 2026, 2027, 2029, …): įvykis tenka vasario 28 d.

Tai sąmoningas sprendimas: jis užtikrina pasikartojimą kiekvienais metais (o ne tik kartą per ketverius metus), o `occurrence_number` (pvz., „sukanka 30“) vis tiek skaičiuojamas teisingai, nes tai tiesiog tiksliniai metai minus gimimo metai, nepriklausomai nuo tikslios dienos.

## Mirusių žmonių dienos

Gimtadienis dažnai paliekamas ir žmogui išėjus – kad diena būtų prisiminta, o ne kad kas nors praneštų „šiandien sukanka 90“. Tam metinio įvykio forma turi jungiklį **Miręs (-usi)** – gimtadieniams, vardadieniams, gyvūnų gimtadieniams ir vestuvių sukaktims. Pridedant įvykį jungiklis rodomas nepriklausomai nuo tipo, nes tipas pasirenkamas toje pačioje formoje, o forma negali paslėpti lauko pagal kito lauko reikšmę; kitiems tipams jis nepaisomas, ir forma tai nurodo. Redaguojant tipas jau žinomas, todėl jungiklis yra tik tų keturių tipų formoje. Įvykis lieka su savo metais ir pasikartojimo numeriu, o pasikeičia trys dalykai:

- Jutiklis turi `deceased: true`, todėl šablonas ar automatizavimas gali atskirti tokią dieną neminėdamas vardų – `selectattr('attributes.deceased', 'equalto', false)` palieka gyvuosius.
- Jo `reminder_message` skamba *Būtų šiandien* / *Būtų po 7 dienų*, o ne *Šiandien* / *po 7 dienų*, serverio kalba – būtent tai sako pridedamo priminimų brėžinio pranešimas.
- Kortelė laiko juostos sakinį formuluoja kaip *Anna: 90-asis gimtadienis būtų šiandien*, o eilutė pagal numatytuosius nustatymus prislopinta; **Mirusiųjų įvykiai** skiltyje Išdėstymas → Bendra leidžia ją prislopinti, paslėpti arba piešti kaip bet kurį kitą įvykį. **Tik mirusieji** šalia VIP ir svarbių įvykių filtrų susiaurina kortelę iki tų dienų – tai atskira kortelė atminimo dienoms.

Žyma niekada nespėjama iš atminimo įrašo: mirties diena dažnai nežinoma, o vardas nėra tapatybė. CSV importas ir eksportas ją perduoda stulpelyje `deceased`.

![Kortelė laiko juostos išdėstyme: virš ašies sakinys, kad Matthew 95-asis gimtadienis būtų rytoj, o sąraše po ja jis ir Cooper 5-asis gyvūno gimtadienis prislopinti tarp kitų įvykių, kiekvienas su formuluote „būtų“](../../../assets/docs/annuals-card-deceased.png)
