---
title: "Osobitné dni"
description: "Priestupné roky a dni ľudí, ktorí zomreli."
---

## Priestupné roky

Integrácia pri výpočte počtu dní do najbližšieho výročia zohľadňuje priestupné roky (29. februára).

Ak máte narodeniny 29. februára, počítajú sa správne a neposúvajú sa na 1. marca — v nepriestupných rokoch namiesto toho pripadnú na 28. februára.

Konkrétne:
- Priestupný rok (napr. 2028): udalosť pripadne presne na 29. februára.
- Nepriestupný rok (2025, 2026, 2027, 2029, …): udalosť pripadne na 28. februára.

Je to zámerné rozhodnutie: zaručuje výskyt každý rok (nielen raz za štyri roky) a `occurrence_number` (napr. „má 30 rokov“) sa stále počíta správne, pretože je to jednoducho cieľový rok - rok narodenia, nezávisle od presného dňa.

## Dni ľudí, ktorí zomreli

Narodeniny si často ponechávame aj potom, keď človek odíde - aby sme si ten deň pripomenuli, nie aby nám niečo hlásilo, že niekto „má dnes 90 rokov“. Formulár ročnej udalosti má na to prepínač **Zomrel(a)**, a to pri narodeninách, meninách, narodeninách domáceho maznáčika a výročiach svadby. Pri pridávaní udalosti sa prepínač zobrazuje bez ohľadu na typ, pretože typ sa vyberá v tom istom formulári a formulár nedokáže skryť pole podľa hodnoty iného poľa; pri ostatných typoch sa ignoruje a formulár to uvádza. Pri úprave je typ známy a prepínač je len pri týchto štyroch. Udalosť zostáva aj s rokom a poradovým číslom a menia sa tri veci:

- Senzor nesie `deceased: true`, takže šablóna alebo automatizácia dokáže taký deň odlíšiť bez toho, aby niekoho menovala - `selectattr('attributes.deceased', 'equalto', false)` ponechá žijúcich.
- Jeho `reminder_message` znie *Bolo by to dnes* / *Bolo by to o 7 dní* namiesto *Dnes* / *o 7 dní*, v jazyku servera - a to je aj text oznámenia z pribaleného blueprintu na pripomienky.
- Karta formuluje vetu na časovej osi ako *Anna: 90. narodeniny — bolo by to dnes* a riadok je predvolene stlmený; **Udalosti zosnulých** v časti Rozloženie → Všeobecné ho nastaví na stlmený, skrytý alebo vykreslený ako každá iná udalosť. **Len zosnulí** vedľa filtrov VIP a Dôležité zúži kartu na tieto dni - samostatná karta pre pamätné dni.

Príznak sa nikdy neodhaduje zo záznamu typu Spomienka: deň úmrtia je často neznámy a meno neurčuje totožnosť. Import a export CSV ho prenášajú ako stĺpec `deceased`.

![Karta v rozložení Časová os: veta nad osou hovorí, že zajtra by mal Matthew 95. narodeniny, a v zozname pod ňou sú tieto narodeniny aj 5. narodeniny maznáčika Cooper stlmené medzi ostatnými udalosťami, obe so znením bolo by to](../../../assets/docs/annuals-card-deceased.png)
