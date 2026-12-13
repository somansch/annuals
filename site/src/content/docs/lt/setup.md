---
title: "Sąranka"
description: "Nuo diegimo iki pirmojo įvykio prietaisų skydelyje."
---

Pirmą kartą atidarius **Nustatymai → Prietaisai ir paslaugos → Pridėti integraciją → „Annuals“**, sukuriamas tik **„Annuals nustatymai“ hub įrašas** ir jo bendri kalendoriai – be įvykio formos, kol kas nieko pildyti nereikia. Savo įvykius pridėkite vėliau, po vieną arba visus iš karto ([Annuals nustatymai](../settings/)).

## Greita pradžia

1. **Įdiekite** per [Marketplace (HACS)](../installation/#marketplace-hacs) (arba [rankiniu būdu](../installation/#rankiniu-būdu)).
2. **Nustatymai → Prietaisai ir paslaugos → Pridėti integraciją → „Annuals“** – taip sukuriamas tik bendras „Annuals nustatymai“ hub, įvykio formos dar nėra.
3. Atidarykite naują plytelę **„Annuals“** ir spustelėkite **Pridėti įrašą**, kad sukurtumėte pirmąjį įvykį – vardas, tipas (pvz., Gimtadienis) ir diena / mėnuo (metai neprivalomi) ([Įvykio pridėjimas](../events/)). Pakartokite kiekvienam įvykiui, įkelkite visą sąrašą iš karto per [CSV](../import-csv/), [ICS](../import-calendar/#ics-kalendorius) arba [vCard](../import-calendar/#vcard-vcf-failas) importą arba pridėkite šalies valstybines [šventes](../holidays/).
4. Įdėkite įvykius į prietaisų skydelį vienu iš dviejų būdų:
   - Įdėkite sukurtus `calendar.annuals_*` subjektus į [integruotą kalendoriaus kortelę](../card/#integruota-kalendoriaus-kortelė) arba bet kurią kitą turimą kortelę, palaikančią kalendorių subjektus.
   - Arba naudokite [Annuals prietaisų skydelio kortelę](../card/) su specialiai tam sukurtu sąrašo / kompaktišku / laiko juostos vaizdu ir, jei norite, pridėkite ten ir jau turimus kalendorius ([Išoriniai kalendoriai](../card-settings/#išoriniai-kalendoriai)).
5. Norite, kad primintų iš anksto, o ne tik pasižiūrėti patys? Importuokite pridedamą [priminimų brėžinį](../blueprint/) ir sukurkite iš jo automatizavimą – YAML nereikia.
