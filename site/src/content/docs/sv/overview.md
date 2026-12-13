---
title: "Översikt"
description: "Vad Annuals gör och vad det är bra till."
---

![Sex läsarter av samma händelser sida vid sida: listan med sitt sökfält, Timeline, ett kompakt enradskort, Minimal-raden, uppgifterna som kortet följer och en agenda vars kalendernavigering står ovanför ett datumblock per dag](../../../assets/docs/annuals-card-summary.png)

Att hålla reda på födelsedagar, helgdagar, årsdagar och andra årliga datum betyder oftast antingen en separat app som du måste komma ihåg att titta i, eller en kalenderpost som bara säger ”Annas födelsedag” utan att berätta att hon fyller 30 i år. Annuals tar in det i Home Assistant i stället, så att det kan synas på din dashboard, mata dina befintliga aviseringsautomationer och svara på ”hur många dagar är det till X, och vilken i ordningen är det” utan något manuellt bokförande varje år.

## Vad det är bra till

- **Missa aldrig en födelsedag eller årsdag igen** – få en avisering samma morgon, eller en förvarning en vecka före en milstolpe, med de aviseringar du redan har (mobilapp, Alexa, TTS, vad du än använder) eller med den medföljande [påminnelse-blueprinten](blueprint/), som ordnar det åt dig utan YAML.
- **Se direkt vilken i ordningen det är** – ”Anna fyller 30” i stället för bara ”Annas födelsedag”, automatiskt beräknat från året som du angav en gång.
- **Håll reda på mer än födelsedagar** – helgdagar, namnsdagar, bröllopsdagar, dödsdagar, husdjurens födelsedagar, arbetsjubileer eller vad som helst eget, var och en med sin egen ikon och samlade kalender.
- **Importera ett helt lands allmänna helgdagar** med några få klick, indelade i kategorier (allmänna, bankfridagar, skollov, religiösa, ...) – och välj precis de du vill ha.
- **Vet när börsen är stängd** – importera de dagar då New York, London, Frankfurt, Tokyo eller en annan marknad är stängd eller stänger tidigare, som [börsdagar](stock-exchange/) med en egen kalender: *New York Stock Exchange stängd från 13:00*, för dagen efter Thanksgiving.
- **Lyft fram dem som betyder mest** – märk den närmaste familjen som **VIP** så att de alltid syns tydligt, och låt milstolpar med jämna tal (18:e, 30:e, 50:e, ...) automatiskt märka sig själva som **Important**, både på det medföljande dashboardkortet och i dina egna automationer.
- **Ta in en hel kontaktlista på en gång** via import från CSV, ICS-kalender eller vCard, i stället för att lägga till poster en och en.
- **Räkna ned till ett enda datum som inte återkommer** – en bokad semester, ett möte, ett leveransdatum – med en **engångshändelse**, som städar bort sig själv automatiskt dagen efter att den har passerat.
- **Se vad som återstår att göra** – peka kortet mot dina att-göra-listor, så får varje händelse med en öppen uppgift ett märke med en nål på sin ikon, som du kan klicka på för att bocka av uppgiften ([Uppgifter](card-settings/#uppgifter)).
- **Se allt på ett ställe** – bädda in dina befintliga kalendrar i Home Assistant (Google, CalDAV, lokal kalender, ...) bredvid Annuals egna händelser på samma dashboardkort, som en lista med rader, en kompakt mening på en rad eller en vågrät tidslinje.

## Så fungerar det

Annuals håller reda på händelser som återkommer varje år – födelsedagar, helgdagar, årsdagar, namnsdagar, bröllopsdagar, dödsdagar eller vad som helst eget – och anger för var och en hur många dagar det är till nästa gång och vilket ordningsnummer den gången får (t.ex. någons 30:e födelsedag).

Varje händelse är en egen konfigurationspost, samma mönster som Home Assistant använder för integrationer av typen ”hjälpare” (Generic Thermostat, Threshold, Derivative, ...). Det innebär att det inte behövs någon egen väljare i den här integrationen för att hitta och redigera en viss händelse senare – **Inställningar → Enheter och tjänster** har redan en sökruta, och ett klick på **Konfigurera** på en post öppnar just den händelsens formulär, ifyllt och klart att redigera.

**Frågor, synpunkter eller bara nyfiken på vad andra gör med det?** Delta i diskussionen i [tråden i Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
