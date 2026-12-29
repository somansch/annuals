---
title: "Engångshändelser"
description: "En nedräkning till ett enda datum: över flera dagar, med ett klockslag och på Home Assistants egna kort."
---

En engångshändelse är ett enda datum som inte kommer tillbaka: en bokad resa, ett möte, en leverans. Den behöver ett år, har inget ordningsnummer och tas bort vid midnatt efter att den har passerat – om du inte [behåller den](#behålla-en-händelse-efter-dess-datum).

## Händelser som sträcker sig över flera dagar

En engångshändelse kan ha ett **Slutdatum** – det är det som gör ett enda datum till en semesterresa, en konferens eller en sjukhusvistelse. Lämna det tomt och inget ändras; fyll i det och händelsen varar från sitt startdatum till och med den dagen. Skärmbilden under [Skollov och andra lov på flera dagar](../holidays/#skollov-och-andra-lov-på-flera-dagar) visar en sådan: en resa som listas med sin start och sitt slut, bredvid en vanlig engångshändelse på en dag som inte får något tillägg alls.

Vad som ändras när den har ett slutdatum:

- Nedräkningen räknar fortfarande ned till **starten** och **står sedan kvar på 0** under hela tiden händelsen pågår i stället för att bli negativ. `in_progress` skiljer de två åt.
- Fler attribut följer med: `end_date`, `days_until_end`, `duration_days`, `in_progress` och `reminder_message_end` (den översatta nedräkningsfrasen för *slutet*, t.ex. ”om 3 dagar”). De saknas på händelser på en dag, så allt som läser dem kan använda deras närvaro som ”den här sträcker sig över flera dagar”.
- Händelsen **tas bort efter sin sista dag**, inte efter den första – en semester på två veckor står kvar på dashboarden i hela två veckor.
- På **kalenderentiteten** är den en enda heldagshändelse som täcker hela perioden, i stället för en enda dag vid starten.
- **[Dashboardkortet](../card/)** kan lista den som sin första dag, sin sista dag, båda eller en rad per dag – Händelser → *Flerdagshändelser*. Samma inställning styr en flerdagspost från en [inbäddad kalender](../card-settings/#externa-kalendrar), så inställningen visas så snart någon av källorna kan ge en sådan. Varje rad säger vilken del det är – `Vacation (start)`, `(end)`, `(day 3)`, på det språk kortet läses på – så att den inte kan förväxlas med en vanlig rad för en enda dag. Varje rad räknar från den dag den handlar om, så var och en lyder under kortets egna inställningar för tidigare händelser: på dag fem av två veckor börjar listan per dag på dag fem, och raden för *första dagen* är borta om kortet inte visar tidigare händelser. Ett kort inställt på *Bara första dagen* slutar därför lista en resa när den väl har börjat – *Första och sista dagen* behåller den genom raden för slutet, *Varje dag* genom den dag den är inne på.
- **[Påminnelse-blueprinten](../blueprint/)** kan räkna ned till starten, till slutet eller till båda, med samma trösklar för ”dagar före” för var och en – Flerdagshändelser (Multi-day events) → *Påminn om* (*Remind about*). Med uppföljningen av uppgifter påslagen blir avresa och hemkomst två separata uppgifter i stället för en som båda kan bocka av.

Kolumnen **end_date** följer också med i [händelsernas CSV](../export/), som ett ISO-datum `YYYY-MM-DD`. En CSV som skrevs innan detta fanns importeras oförändrad.

## Ett klockslag

En engångshändelse kan få en **Tid** – konserten kl. 20:00, flyget kl. 06:15 – och vid behov en **Sluttid**. Nedräkningen ändras inte: sensorn räknar fortfarande dagar, och `in 5 days` är fortfarande `in 5 days`. Det som ändras är var händelsen har en tid att visa:

- **Kalenderentiteten** listar den som en post med klockslag i stället för en heldagspost, från tiden till sluttiden – eller en timme lång om inget slut angavs, vilket är vad varje kalenderapp antar för ett möte. På en [flerdagshändelse](#händelser-som-sträcker-sig-över-flera-dagar) gäller tiden dess första dag och sluttiden dess sista; utan sluttid varar den till slutet av den sista dagen.
- **[Dashboardkortet](../card/)** visar den på samma sätt som det visar en [inbäddad kalenders](../card-settings/#externa-kalendrar) tid: *20:00–22:30* i cellen Typ när **Tid** är påslagen under [Radkolumner](../card-list/#radkolumner), och i platshållaren `{time}`. Händelser med klockslag sorteras efter sin tid inom en dag, efter heldagshändelserna.
- Sensorn bär `time` och `end_time` som attribut, och [CSV-filen](../import-csv/) bär dem som två kolumner med samma namn.

En sluttid behöver en starttid, och på en händelse på en dag måste den ligga efter den; på en flerdagshändelse gäller den den sista dagen, så vilken tid som helst den dagen går bra.

## Behålla en händelse efter dess datum

Slå på **Behåll efter datumet** så tas händelsen inte bort när den har passerat. Den räknar då åt andra hållet: dagarna sedan dess. Det är vad ett kort med ”dagar sedan” behöver – dagen du flyttade in, dagen du slutade röka.

![De två fälten i en engångshändelses formulär: reglaget Behåll efter datumet och Dagar att behålla](../../../assets/docs/one-time-keep-event.png)

- **Dagar att behålla** anger hur länge den finns kvar: händelsen tas bort så många dagar efter att den har passerat. Lämnas fältet tomt finns den kvar tills du själv tar bort den. Talet används bara medan reglaget är på.
- Sensorn räknar vidare förbi noll: `-1` dagen efter, `-2` dagen efter det. Samma tal utan minustecken är attributet `days_since`, som bara finns när händelsen har passerat. `reminder_message` lyder ”Igår” och ”för 12 dagar sedan”.
- En [flerdagshändelse](#händelser-som-sträcker-sig-över-flera-dagar) räknar från sin **sista** dag, och dagarna att behålla räknas också därifrån.
- **[Dashboardkortet](../card/)** listar den som en tidigare händelse – *för 12 dagar sedan* – så länge den behålls, vad kortets egen *Dagar bakåt* än säger. En flerdagshändelse är då en enda rad, på sin sista dag.
- **Kalenderentiteten** behåller den på dess datum, som vilken tidigare post som helst.
- **[Påminnelse-blueprinten](../blueprint/)** påminner inte om den: dess ”dagar före” matchar aldrig ett negativt tal.
- [CSV-filen](../import-csv/) bär båda som kolumnerna `keep_after` och `keep_days`.

![Kortet listar fyra behållna engångshändelser som tidigare rader, från igår till för 3 år sedan, ovanför de händelser som ännu ska komma](../../../assets/docs/one-time-keep-event-card.png)

Händelsen får ligga i det förflutna när du skapar den. Ett Markdown-kort som räknar upp från den:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## På Home Assistants egna kort

![Ett märke, ett Bricka-kort och ett Markdown-kort som alla visar nedräkningen för samma engångshändelse](../../../assets/docs/one-time-examples.png)

En engångshändelses sensor (`state` = dagar kvar, plus attributen `full_name` och `next_date`) fungerar med Home Assistants egna inbyggda kort – inget anpassat kort behövs. Tre sätt att visa den, från det minsta till det mest flexibla:

- **Märke** (överst i en vy eller på ett Rubrik-kort) – **Inställningar** (pennikonen) → **Lägg till märke** → välj händelsens sensor. Visar dess ikon, namn och ”X dagar” som en liten etikett.
- **Bricka** – lägg till ett kort och välj sensorn; det föreslagna kortet Bricka visar samma sak som ett litet fristående kort.
- **Markdown-kort** – för en hel mening som anpassar sig när nedräkningen når noll (t.ex. ”3 dagar kvar” → ”Börjar imorgon!” → ”Idag är dagen! 🎉”):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Byt ut `sensor.annuals_one_time_vacation` mot din egen engångshändelses entitets-ID för att använda vilket som helst av dem som det är.
