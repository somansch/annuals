---
title: "Engangsbegivenheder"
description: "En nedtælling til en enkelt dato: over flere dage, med et tidspunkt og på Home Assistants egne kort."
---

En engangsbegivenhed er en enkelt dato, der ikke kommer igen: en bestilt rejse, en aftale, en levering. Den kræver et år, har intet jubilæumsnummer og slettes ved midnat, efter at den er forbi – medmindre du [beholder den](#behold-en-begivenhed-efter-dens-dato).

## Begivenheder, der strækker sig over flere dage

En engangsbegivenhed kan have en **Slutdato** – det er den, der gør en enkelt dato til en ferierejse, en konference eller et hospitalsophold. Lad den stå tom, og intet ændrer sig; udfyld den, og begivenheden varer fra sin startdato til og med den dag. Skærmbilledet under [Skoleferier og andre ferier over flere dage](../holidays/#skoleferier-og-andre-ferier-over-flere-dage) viser en: en rejse opført med sin start og sin slutning ved siden af en almindelig engangsbegivenhed på én dag, som slet ikke har nogen tilføjelse.

Hvad der ændrer sig, når den har en:

- Nedtællingen tæller stadig ned til **starten** og **bliver derefter på 0**, så længe begivenheden varer, i stedet for at blive negativ. `in_progress` skelner de to fra hinanden.
- Der kommer ekstra attributter med: `end_date`, `days_until_end`, `duration_days`, `in_progress` og `reminder_message_end` (den oversatte nedtællingstekst for *slutningen*, f.eks. "om 3 dage"). De mangler på begivenheder på én dag, så alt, der læser dem, kan bruge deres tilstedeværelse som "denne strækker sig over flere dage".
- Begivenheden **fjernes efter sin sidste dag**, ikke efter sin første – en ferie på to uger bliver på betjeningspanelet i alle to uger.
- I **kalenderentiteten** er den én heldagsbegivenhed, der dækker hele perioden, i stedet for en enkelt dag i starten.
- **[Kortet til betjeningspanelet](../card/)** kan vise den som dens første dag, dens sidste dag, begge dele eller én række pr. dag – Begivenheder → *Flerdagsbegivenheder*. Den samme indstilling styrer en post over flere dage fra en [indlejret kalender](../card-settings/#eksterne-kalendere), så indstillingen vises, hver gang en af de to kilder kan levere en. Hver række siger, hvilken del den er – `Vacation (start)`, `(end)`, `(day 3)`, på det sprog, kortet læses på – så den ikke kan forveksles med en almindelig række på én dag. Hver række tæller fra den dag, den handler om, så hver af dem følger kortets egne indstillinger for tidligere begivenheder: på dag fem af fjorten begynder listen pr. dag ved dag fem, og rækken med *første dag* er væk, medmindre kortet viser tidligere begivenheder. Et kort sat til *Kun den første dag* holder derfor op med at vise en rejse, når den er begyndt – *Første og sidste dag* beholder den via rækken for slutningen, *Hver dag* via den dag, den er nået til.
- **[Påmindelses-blueprintet](../blueprint/)** kan tælle ned til starten, til slutningen eller begge, hver med de samme "dage før"-grænser – Flerdagsbegivenheder (Multi-day events) → *Påmind om* (Remind about). Med sporing på huskelisten slået til bliver afrejse og hjemkomst til to separate punkter i stedet for ét, som begge kan krydse af.

Kolonnen **end_date** er også med i [begivenhedernes CSV](../export/) som en ISO-dato `YYYY-MM-DD`. En CSV, der er skrevet, før den fandtes, importeres uændret.

## Et tidspunkt på dagen

En engangsbegivenhed kan få et **Tidspunkt** – koncerten kl. 20:00, flyet kl. 06:15 – og eventuelt et **Sluttidspunkt**. Nedtællingen ændrer sig ikke: sensoren tæller stadig dage, og `in 5 days` er stadig `in 5 days`. Det, der ændrer sig, er dér, hvor begivenheden har et tidspunkt at vise:

- **Kalenderentiteten** opfører den som en post med klokkeslæt i stedet for en heldagspost, fra tidspunktet til sluttidspunktet – eller på en time, hvor der ikke er angivet nogen slutning, og det er, hvad enhver kalenderapp antager om en aftale. For en [begivenhed over flere dage](#begivenheder-der-strækker-sig-over-flere-dage) ligger tidspunktet på den første dag og sluttidspunktet på den sidste; uden et sluttidspunkt varer den til slutningen af den sidste dag.
- **[Kortet til betjeningspanelet](../card/)** viser det på samme måde, som det viser tidspunktet fra en [indlejret kalender](../card-settings/#eksterne-kalendere): *20:00–22:30* i cellen Type, når **Klokkeslæt** er slået til under [Rækkekolonner](../card-list/#rækkekolonner), og i pladsholderen `{time}`. Begivenheder med tidspunkt sorteres efter deres tidspunkt inden for dagen, efter heldagsbegivenhederne.
- Sensoren har `time` og `end_time` som attributter og [CSV'en](../import-csv/) som to kolonner med samme navne.

Et sluttidspunkt kræver et starttidspunkt og skal for en begivenhed på én dag ligge efter det; for en over flere dage ligger det på den sidste dag, så ethvert tidspunkt den dag er i orden.

## Behold en begivenhed efter dens dato

Slå **Behold efter datoen** til, og begivenheden slettes ikke, når den er forbi. Den tæller så den anden vej: dagene siden. Det er det, et "dage siden"-kort har brug for – den dag, du flyttede ind, den dag, du holdt op med at ryge.

![De to felter i formularen til en engangsbegivenhed: kontakten Behold efter datoen og Dage at beholde](../../../assets/docs/one-time-keep-event.png)

- **Dage at beholde** siger, hvor længe den bliver: begivenheden slettes så mange dage, efter at den er forbi. Står feltet tomt, bliver den, indtil du selv sletter den. Tallet bruges kun, mens kontakten er slået til.
- Sensoren tæller videre forbi nul: `-1` dagen efter, `-2` dagen efter den. Det samme tal uden minus er attributten `days_since`, som kun er der, når begivenheden er forbi. `reminder_message` lyder "I går" og "for 12 dage siden".
- En [begivenhed over flere dage](#begivenheder-der-strækker-sig-over-flere-dage) tæller fra sin **sidste** dag, og dagene at beholde tæller også derfra.
- **[Kortet til betjeningspanelet](../card/)** viser den som en tidligere begivenhed – *for 12 dage siden* – så længe den beholdes, uanset hvad kortets egen *Dage bagud* siger. En begivenhed over flere dage er så én række, på sin sidste dag.
- **Kalenderentiteten** beholder den på dens dato, som enhver tidligere post.
- **[Påmindelses-blueprintet](../blueprint/)** minder ikke om den: dets "dage før" passer aldrig på et negativt tal.
- [CSV'en](../import-csv/) har begge som kolonnerne `keep_after` og `keep_days`.

![Kortet, der viser fire beholdte engangsbegivenheder som tidligere rækker, fra i går til for 3 år siden, over de begivenheder, der stadig kommer](../../../assets/docs/one-time-keep-event-card.png)

Begivenheden kan ligge i fortiden, når du opretter den. Et Markdown-kort, der tæller op fra den:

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

![Et mærkat, et flisekort og et Markdown-kort, der alle viser nedtællingen til den samme engangsbegivenhed](../../../assets/docs/one-time-examples.png)

Sensoren for en engangsbegivenhed (`state` = dage tilbage, plus attributterne `full_name` og `next_date`) virker med Home Assistants egne indbyggede kort – intet særligt kort nødvendigt. Tre måder at vise den på, fra den mindste til den mest fleksible:

- **Mærkat/chip** (øverst i en visning eller et Overskrift-kort) – **Indstillinger** (blyantsikon) → **Tilføj mærkat** → vælg begivenhedens sensor. Viser dens ikon, navn og "X dage" som en lille pille.
- **Flisekort** – tilføj et kort, vælg sensoren; det foreslåede Flise-kort viser det samme som et lille selvstændigt kort.
- **Markdown-kort** – til en hel sætning, der tilpasser sig, når nedtællingen nærmer sig nul (f.eks. "Stadig 3 dage tilbage" → "Begynder i morgen!" → "Det er i dag! 🎉"):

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

Udskift `sensor.annuals_one_time_vacation` med entitets-id'et for din egen engangsbegivenhed for at genbruge enhver af dem, som de er.
