---
title: "Přehled"
description: "Co Annuals dělá a k čemu je dobrý."
---

![Šest podob týchž událostí vedle sebe: seznam s vyhledávacím polem, Timeline, kompaktní jednořádková karta, minimální řádek, úkoly, které karta sleduje, a diář, jehož lišta navigace v kalendáři stojí nad jedním blokem data pro každý den](../../../assets/docs/annuals-card-summary.png)

Mít přehled o narozeninách, svátcích, výročích a dalších datech, která se každý rok opakují, obvykle znamená buď samostatnou aplikaci, kterou nesmíte zapomenout kontrolovat, nebo záznam v kalendáři, který říká jen „Anniny narozeniny“, ale už ne, že jsou letos třicáté. Annuals to přináší do Home Assistantu, takže se to může objevit na vašem ovládacím panelu, napájet vaše stávající automatizace s oznámeními a odpovídat na otázku „kolik dní zbývá do X a o kolikáté výročí jde“ bez jakékoli ruční evidence každý rok.

## K čemu je dobrý

- **Už nikdy nezapomenete na narozeniny ani výročí** – nechte si poslat oznámení ráno v daný den nebo upozornění týden před významným výročím, přes svá stávající oznámení (mobilní aplikace, Alexa, TTS, cokoli už máte) nebo přes přiloženou [šablonu připomínek](blueprint/), která to nastaví za vás bez YAML.
- **Na první pohled víte, kolikáté výročí to je** – „Anna slaví 30. narozeniny“ místo pouhého „Anniny narozeniny“, vypočítané automaticky z roku, který jste jednou zadali.
- **Sledujte víc než narozeniny** – svátky, jmeniny, výročí svatby, výročí úmrtí, narozeniny mazlíčků, pracovní výročí nebo cokoli vlastního, vždy s vlastní ikonou a souhrnným kalendářem.
- **Importujte svátky celé země** na pár kliknutí, rozdělené do kategorií (státní, bankovní, školní prázdniny, náboženské, ...) – a vyberte přesně ty, které chcete.
- **Vězte, kdy je zavřená burza** – importujte dny, kdy je New York, Londýn, Frankfurt, Tokio nebo jiný trh zavřený nebo zavírá dříve, jako [burzovní dny](stock-exchange/) s vlastním kalendářem: *New York Stock Exchange: zavřeno od 13:00* pro den po Thanksgiving.
- **Zvýrazněte to, na čem záleží nejvíc** – označte blízkou rodinu jako **VIP**, aby vždy vynikla, a nechte kulatá výročí (18., 30., 50., ...) automaticky označit se jako **Important**, na přiložené kartě i ve vašich vlastních automatizacích.
- **Přeneste celý seznam kontaktů najednou** importem CSV, kalendáře ICS nebo vCard, místo abyste přidávali položky jednu po druhé.
- **Odpočítávejte k jediné události, která se nebude opakovat** – zamluvená dovolená, schůzka, datum doručení – pomocí **jednorázové události**, která se den po svém uplynutí sama uklidí.
- **Vidíte, co ještě zbývá udělat** – nasměrujte kartu na své seznamy úkolů a každá událost s otevřenou položkou dostane na ikonu odznak se špendlíkem, kliknutím na něj položku odškrtnete ([Úkoly](card-settings/#úkoly)).
- **Vše na jednom místě** – vložte do téže karty vedle událostí Annuals i své stávající kalendáře Home Assistantu (Google, CalDAV, Místní kalendář, ...), jako seznam řádků, kompaktní jednořádkovou větu nebo vodorovnou časovou osu.

## Jak to funguje

Annuals sleduje události, které se každý rok opakují – narozeniny, svátky, výročí, jmeniny, výročí svatby, výročí úmrtí nebo cokoli vlastního – a u každé hlásí, kolik dní zbývá do jejího příštího výskytu a kolikáté výročí to bude (např. něčí 30. narozeniny).

Každá událost je vlastní položkou konfigurace, podle stejného vzoru, jaký Home Assistant používá u integrací typu „pomocník“ (Generic Thermostat, Threshold, Derivative, ...). Najít a upravit později konkrétní událost tak nevyžaduje žádný zvláštní výběr uvnitř této integrace – **Nastavení → Zařízení a služby** už vyhledávací pole má a kliknutím na **Nastavit** u položky se otevře předvyplněný formulář této jedné události, připravený k úpravám.

**Máte otázky, připomínky, nebo chcete jen vidět, co s tím dělají ostatní?** Připojte se k diskusi ve [vlákně na Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
