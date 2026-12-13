---
title: "Annuals-inställningar"
description: "Milstolpar, att-göra-listor, import, export och borttagning på ett ställe."
---

En handfull verktyg som gäller flera händelser – trösklar för milstolpar, matchning mot att-göra-listor, import och export av många händelser, översättningar av helgdagsnamn och borttagning av många händelser – finns på ett ställe, skilt från varje enskild händelse: **hubbposten ”Annuals-inställningar”**, som skapas under [den första konfigurationen](../setup/). Du hittar den under **Inställningar → Enheter och tjänster → Annuals**; klicka på **Konfigurera**:

![Menyn i huben Annuals-inställningar](../../../assets/docs/annuals-settings-summary.png)

## Annual-inställningar (automatiska milstolpar)

Utöver den manuella flaggan **VIP Annual** ([Lägga till en händelse](../events/)) kan Annuals automatiskt märka en händelse som **Important** utifrån dess kommande ordningsnummer – t.ex. en 18:e, 30:e eller 50:e födelsedag eller en 25:e bröllopsdag. Det beräknas per händelsetyp från en lista med ordningsnummer som räknas som milstolpar, och den redigeras under **Annuals-inställningar → Konfigurera → Annual-inställningar**.

Varje händelsetyp har sin egen kommaseparerade lista med ordningsnummer (t.ex. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` för födelsedagar) som är ifylld från början med rimliga kulturella standardvärden – jämna tal plus de traditionellt ”särskilda” födelsedagarna, steg om 5 år för arbetsjubileer och så vidare. Redigera ett fält för att ändra dess milstolpar, eller töm det helt för att stänga av igenkänningen av ”Important” för den typen. Namnsdag och Anpassad har ingen kulturell konvention, så de är tomma som standard (aldrig automatiskt ”Important”) om du inte anger en egen lista.

Både `vip` och `important` finns som sensorattribut (se [Skapade entiteter](../entities/)), och båda används av filtren och märkena på det [egna dashboardkortet](../card/) – VIP är en manuell, bestående flagga på en enda händelse; Important är automatisk och bara sann det år då en milstolpe nås.

Samma formulär slutar med fältet **Att-göra-listor**, där du väljer vilka `todo.*`-listor vars ännu öppna uppgifter ska märka en händelse. Varje händelses sensor bär då ett attribut `todo` (se [Skapade entiteter](../entities/)) – `true` så länge minst en öppen uppgift är matchad mot den, annars `false` – så att en mall, en automation eller vilket annat kort som helst kan reagera på ”den här händelsen har fortfarande något att göra” utan att gå via Annuals-kortet. En uppgift matchas på samma sätt som [dashboardkortet](../card-settings/#uppgifter) matchar den: först efter sitt förfallodatum, sedan efter om dess egen text nämner händelsen (fullständigt namn, namn, typ, ordningsnummer), och en uppgift som passar lika bra på två händelser lämnas omatchad. Attributet uppdateras när någon av de valda listorna ändras, och igen efter midnatt när varje händelses nästa datum flyttas fram; lämna fältet tomt för att stänga av det, så är `todo` helt enkelt `false` överallt.

Det här fältet är medvetet skilt från dashboardkortets eget alternativ **Uppgifter**: det här ligger på servern och delas av allt som läser sensorn, medan kortets gäller per kort och dessutom ger det själva uppgifterna, som det behöver för att kunna erbjuda avbockning. De är oftast inställda på samma listor, men inget av dem kräver det andra.

## Importera händelser

![Valet av källa vid import av händelser](../../../assets/docs/annuals-settings-import.png)

Välj en källa att importera från – praktiskt för att ta in en hel kontaktlista, en kalender eller ett lands helgdagar på en gång i stället för att lägga till händelser en och en:

- **[CSV](../import-csv/)** – en vanlig kalkylbladsfil, en rad per händelse.
- **[ICS-kalender](../import-calendar/#ics-kalender)** – en exporterad kalender med ”Födelsedagar”.
- **[vCard](../import-calendar/#vcard-fil-vcf)** – ett exporterat kontaktkort, antingen födelsedagarna eller alla andra datum på kontakten (årsdagar, ...).
- **[Helgdagar](../holidays/)** – ett helt lands (och vid behov en delstats eller provins) allmänna helgdagar.
- **[Börser](../stock-exchange/)** – de dagar då en börs är stängd, och de dagar då den stänger tidigare.

## Exportera händelser till CSV

Skapar en CSV med varje händelse som du har lagt till eller importerat från en CSV-, ICS- eller vCard-fil, klar att importeras igen oförändrad eller att behålla som säkerhetskopia – se [Exportera händelser](../export/).

## Ta bort händelser

Tar bara bort de händelser som en viss källa faktiskt har skapat – **ICS-importerade**, **vCard-importerade**, **Helgdagar** eller **Börser** – utan att röra händelser som lagts till för hand, händelser importerade från CSV eller händelser från någon annan källa. Varje imports egen sida förklarar dess eget alternativ för borttagning i sitt sammanhang. Helgdagar kan tas bort per land/region i grupper, flera åt gången eller alla i ett svep.

## Ta bort all Annuals-data

Tar permanent bort varje händelsepost, de gemensamma kalendrarna och själva huben – hela integrationen och allt den har skapat. Kräver att en varningssida bekräftas innan något tas bort; det går inte att ångra.
