---
title: "Zvláštní dny"
description: "Přestupné roky a dny lidí, kteří zemřeli."
---

## Přestupné roky

Integrace při výpočtu počtu dní do dalšího výročí zohledňuje přestupné roky (29. února).

Pokud máte narozeniny 29. února, počítají se správně a nepřesouvají se na 1. března – v nepřestupných letech místo toho připadnou na 28. února.

Konkrétně:
- Přestupný rok (např. 2028): událost připadne přesně na 29. února.
- Nepřestupný rok (2025, 2026, 2027, 2029, …): událost připadne na 28. února.

Je to záměrné rozhodnutí: zaručuje výskyt každý rok (ne jen jednou za čtyři roky) a `occurrence_number` (např. „slaví 30. narozeniny“) se stále počítá správně, protože je to prostě cílový rok - rok narození, nezávisle na přesném dni.

## Dny lidí, kteří zemřeli

Narozeniny se často připomínají i poté, co člověk odejde – aby se na ten den vzpomnělo, ne aby vám někdo oznámil, že „dnes slaví 90. narozeniny“. Formulář roční události má pro to přepínač **Zemřel(a)**, u narozenin, jmenin, narozenin mazlíčka a výročí svatby. Při přidávání události se přepínač zobrazuje u každého typu, protože typ se vybírá na témže formuláři a formulář neumí skrýt pole podle hodnoty jiného pole; u ostatních typů se ignoruje a formulář to říká. Při úpravách je typ znám a přepínač je jen u těchto čtyř. Událost zůstává, se svým rokem i číslem výročí, a mění se tři věci:

- Senzor nese `deceased: true`, takže šablona nebo automatizace takový den rozliší, aniž by kohokoli jmenovala – `selectattr('attributes.deceased', 'equalto', false)` ponechá živé.
- Jeho `reminder_message` zní *Bylo by to dnes* / *Bylo by to za 7 dní* místo *Dnes* / *za 7 dní*, v jazyce serveru – a to také říká oznámení z přiložené šablony připomínek.
- Karta formuluje větu na časové ose jako *Anna: 90. narozeniny — bylo by to dnes* a řádek je ve výchozím stavu ztlumený; volba **Události zesnulých** v Rozvržení → Obecné ho nastaví na ztlumený, skrytý, nebo vykreslený jako každá jiná událost. **Pouze zesnulí** vedle filtrů VIP a Important zúží kartu na tyto dny – samostatná karta pro vzpomínkové dny.

Příznak se nikdy neodhaduje z položky výročí úmrtí: den úmrtí je často neznámý a jméno není totožnost. Import a export CSV ho nese jako sloupec `deceased`.

![Karta v rozvržení Timeline: Matthewovy 95. narozeniny, které by byly zítra, jako věta nad osou a v seznamu pod ní tyto narozeniny a Cooperovy 5. narozeniny mazlíčka, ztlumené mezi ostatními událostmi, vždy se slovy bylo by to](../../../assets/docs/annuals-card-deceased.png)
