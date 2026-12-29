---
title: "Engangshendelser"
description: "En nedtelling til én enkelt dato: over flere dager, med klokkeslett, og på Home Assistants egne kort."
---

En engangshendelse er én enkelt dato som ikke kommer tilbake: en bestilt reise, en avtale, en levering. Den trenger et år, har ikke noe jubileumsnummer, og slettes ved midnatt etter at den er over – med mindre du [beholder den](#beholde-en-hendelse-etter-datoen).

## Hendelser som strekker seg over flere dager

En engangshendelse kan ha en **Sluttdato** – det er det som gjør en enkelt dato til en ferietur, en konferanse eller et sykehusopphold. La den stå tom, og ingenting endrer seg; fyll den ut, og hendelsen varer fra startdatoen til og med den dagen. Skjermbildet under [Skoleferier og andre flerdagers ferier](../holidays/#skoleferier-og-andre-flerdagers-ferier) viser en: en reise oppført med sin start og sin slutt, ved siden av en vanlig engangshendelse på én dag, som ikke har noe suffiks i det hele tatt.

Det som endrer seg når den har en sluttdato:

- Nedtellingen teller fortsatt ned til **starten**, og **blir så stående på 0** hele tiden hendelsen varer, i stedet for å bli negativ. `in_progress` skiller de to fra hverandre.
- Det kommer ekstra attributter: `end_date`, `days_until_end`, `duration_days`, `in_progress` og `reminder_message_end` (den oversatte nedtellingsfrasen for *slutten*, f.eks. «om 3 dager»). De mangler på éndagshendelser, så alt som leser dem, kan ta det at de finnes, som tegn på at «denne strekker seg over flere dager».
- Hendelsen **fjernes etter sin siste dag**, ikke etter den første – en to ukers ferie blir stående på dashbordet i hele de to ukene.
- På **kalenderentiteten** er den én heldagshendelse som dekker hele tidsrommet, i stedet for én enkelt dag ved starten.
- **[Dashbordkortet](../card/)** kan vise den med sin første dag, sin siste dag, begge, eller én rad per dag – Hendelser → *Flerdagshendelser*. Den samme innstillingen styrer en flerdagsoppføring fra en [innebygd kalender](../card-settings/#eksterne-kalendere), så innstillingen vises så snart en av kildene kan gi en slik. Hver rad sier hvilken del den er – `Vacation (start)`, `(end)`, `(day 3)`, på språket kortet leses på – så den ikke kan forveksles med en vanlig éndagsrad. Hver rad teller fra dagen den handler om, så hver av dem følger kortets egne innstillinger for tidligere hendelser: På dag fem av en to ukers ferie begynner listen per dag på dag fem, og raden for *første dag* er borte med mindre kortet viser tidligere hendelser. Et kort satt til *Bare første dag* slutter derfor å vise en reise når den har begynt – *Første og siste dag* beholder den gjennom sluttraden, *Hver dag* gjennom dagen den er på.
- **[Påminnelsesblåkopien](../blueprint/)** kan telle ned til starten, til slutten eller til begge, hver med de samme «dager før»-grensene – Flerdagshendelser (Multi-day events) → *Minn om (Remind about)*. Med gjøremålssporing på blir avreise og hjemkomst to egne gjøremål i stedet for ett som begge kan krysse av.

Kolonnen **end_date** følger også med i [CSV-filen med hendelser](../export/), som en ISO-dato `YYYY-MM-DD`. En CSV skrevet før dette fantes, importeres uendret.

## Et klokkeslett

En engangshendelse kan få et **Klokkeslett** – konserten klokken 20:00, flyet klokken 06:15 – og eventuelt en **Sluttid**. Nedtellingen endrer seg ikke: Sensoren teller fortsatt dager, og `in 5 days` er fortsatt `in 5 days`. Det som endrer seg, er stedene der hendelsen har et klokkeslett å vise:

- **Kalenderentiteten** viser den som en oppføring med klokkeslett i stedet for en heldagsoppføring, fra klokkeslettet til sluttiden – eller en time lang når ingen slutt er oppgitt, slik alle kalenderapper antar for en avtale. På en [flerdagshendelse](#hendelser-som-strekker-seg-over-flere-dager) gjelder klokkeslettet den første dagen og sluttiden den siste; uten sluttid varer den til slutten av den siste dagen.
- **[Dashbordkortet](../card/)** viser det på samme måte som klokkeslettet fra en [innebygd kalender](../card-settings/#eksterne-kalendere): *20:00–22:30* i Type-cellen når **Klokkeslett** er på under [Radkolonner](../card-list/#radkolonner), og i plassholderen `{time}`. Hendelser med klokkeslett sorteres etter klokkeslettet innenfor en dag, etter heldagshendelsene.
- Sensoren har `time` og `end_time` som attributter, og [CSV-filen](../import-csv/) har dem som to kolonner med samme navn.

En sluttid trenger en starttid, og på en éndagshendelse må den være etter den; på en flerdagshendelse ligger den på den siste dagen, så ethvert klokkeslett den dagen går bra.

## Beholde en hendelse etter datoen

Slå på **Behold etter datoen**, så slettes ikke hendelsen når den er over. Den teller da den andre veien: dagene siden. Det er det et «dager siden»-kort trenger – dagen du flyttet inn, dagen du sluttet å røyke.

![De to feltene i skjemaet for en engangshendelse: bryteren Behold etter datoen og Dager den beholdes](../../../assets/docs/one-time-keep-event.png)

- **Dager den beholdes** sier hvor lenge den blir stående: Hendelsen slettes så mange dager etter at den er over. Står feltet tomt, blir den stående til du sletter den selv. Tallet brukes bare så lenge bryteren er på.
- Sensoren teller videre forbi null: `-1` dagen etter, `-2` dagen etter det. Det samme tallet uten minus er attributtet `days_since`, som bare finnes når hendelsen er over. `reminder_message` lyder «I går» og «for 12 dager siden».
- En [flerdagshendelse](#hendelser-som-strekker-seg-over-flere-dager) teller fra sin **siste** dag, og dagene den beholdes, telles også derfra.
- **[Dashbordkortet](../card/)** viser den som en tidligere hendelse – *for 12 dager siden* – så lenge den beholdes, uansett hva kortets egen innstilling *Dager tilbake* sier. En flerdagshendelse er da én rad, på sin siste dag.
- **Kalenderentiteten** beholder den på datoen sin, som enhver tidligere oppføring.
- **[Påminnelsesblåkopien](../blueprint/)** minner ikke om den: «dager før»-grensene treffer aldri et negativt tall.
- [CSV-filen](../import-csv/) har begge med som kolonnene `keep_after` og `keep_days`.

![Kortet viser fire beholdte engangshendelser som tidligere rader, fra i går til for 3 år siden, over hendelsene som ennå kommer](../../../assets/docs/one-time-keep-event-card.png)

Hendelsen kan ligge i fortiden når du oppretter den. Et Markdown-kort som teller opp fra den:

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

## På Home Assistants egne kort

![Et merke, et Flis-kort og et Markdown-kort som alle viser nedtellingen til den samme engangshendelsen](../../../assets/docs/one-time-examples.png)

Sensoren til en engangshendelse (`state` = dager igjen, pluss attributtene `full_name` og `next_date`) virker med Home Assistants egne innebygde kort – uten noe eget kort. Tre måter å vise den på, fra minst til mest fleksibel:

- **Merke** (øverst i en visning eller i et Overskrift-kort) – **Innstillinger** (blyantikonet) → **Legg til merke** → velg hendelsens sensor. Viser ikonet, navnet og «X dager» som en liten pille.
- **Flis-kort** – legg til et kort og velg sensoren; det foreslåtte Flis-kortet viser det samme som et lite, frittstående kort.
- **Markdown-kort** – for en hel setning som tilpasser seg når nedtellingen nærmer seg null (f.eks. «Fortsatt 3 dager igjen» → «Begynner i morgen!» → «I dag er dagen! 🎉»):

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

Bytt ut `sensor.annuals_one_time_vacation` med entitets-ID-en til din egen engangshendelse for å bruke hvilken som helst av disse som de er.
