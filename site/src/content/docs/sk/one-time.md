---
title: "Jednorazové udalosti"
description: "Odpočet k jedinému dátumu: na viac dní, s časom dňa a na vlastných kartách Home Assistant."
---

Jednorazová udalosť je jediný dátum, ktorý sa nevráti: zarezervovaná cesta, termín, doručenie. Potrebuje rok, nemá poradové číslo a odstráni sa o polnoci po tom, čo sa skončí.

## Udalosti na viac dní

Jednorazová udalosť môže mať **Dátum ukončenia** - ten z jediného dátumu urobí dovolenku, konferenciu alebo pobyt v nemocnici. Nechajte ho prázdny a nič sa nemení; vyplňte ho a udalosť trvá od dátumu začiatku po tento deň vrátane. Snímka obrazovky v časti [Školské prázdniny a iné viacdňové prázdniny](../holidays/#školské-prázdniny-a-iné-viacdňové-prázdniny) jednu ukazuje: cestu uvedenú svojím začiatkom a koncom vedľa obyčajnej jednodňovej jednorazovej udalosti, ktorá nemá vôbec žiadnu príponu.

Čo sa zmení, keď ho má:

- Odpočet stále odpočítava do **začiatku** a potom **zostáva na 0** po celý čas trvania udalosti, namiesto toho, aby šiel do záporných čísel. Tieto dva stavy rozlišuje `in_progress`.
- Pribudnú ďalšie atribúty: `end_date`, `days_until_end`, `duration_days`, `in_progress` a `reminder_message_end` (preložená fráza odpočtu pre *koniec*, napr. „o 3 dni“). Pri jednodňových udalostiach chýbajú, takže čokoľvek, čo ich číta, môže ich prítomnosť chápať ako „táto trvá viac dní“.
- Udalosť sa **odstráni po svojom poslednom dni**, nie po prvom - dvojtýždňová dovolenka zostane na paneli celé dva týždne.
- V **entite kalendára** je to jedna celodenná udalosť pokrývajúca celý rozsah namiesto jedného dňa na začiatku.
- **[Karta panela](../card/)** ju môže uvádzať jej prvým dňom, posledným dňom, oboma alebo jedným riadkom na deň - Udalosti → *Viacdňové udalosti*. To isté nastavenie riadi aj viacdňový záznam z [vloženého kalendára](../card-settings/#externé-kalendáre), takže sa zobrazuje vždy, keď ho môže priniesť ktorýkoľvek z týchto zdrojov. Každý riadok povie, ktorá časť to je - `Vacation (start)`, `(end)`, `(day 3)`, v jazyku, v ktorom sa karta číta - takže si ho nemožno pomýliť s obyčajným jednodňovým riadkom. Každý riadok počíta odo dňa, ktorého sa týka, takže pre každý platia vlastné nastavenia karty pre minulé udalosti: piaty deň z dvoch týždňov sa denný zoznam začína piatym dňom a riadok *prvý deň* je preč, pokiaľ karta nezobrazuje minulé udalosti. Karta nastavená na *Iba prvý deň* preto cestu prestane uvádzať, len čo sa začne - *Prvý a posledný deň* ju ponechá cez jej koncový riadok, *Každý deň* cez deň, ktorý práve prebieha.
- **[Blueprint na pripomienky](../blueprint/)** môže odpočítavať do začiatku, do konca alebo do oboch, vždy s rovnakými prahmi „dní vopred“ - Viacdňové udalosti (Multi-day events) → *Pripomínať (Remind about)*. So zapnutým sledovaním úloh sa odchod a návrat stanú dvoma samostatnými položkami namiesto jednej, ktorú by mohol odškrtnúť ktorýkoľvek z nich.

Stĺpec **end_date** sa prenáša aj v [CSV udalostí](../export/) ako dátum ISO `YYYY-MM-DD`. CSV napísané skôr, než existoval, sa importuje bez zmeny.

## Čas dňa

Jednorazová udalosť môže dostať **Čas** - koncert o 20:00, let o 06:15 - a voliteľne **Čas konca**. Odpočet sa nemení: senzor stále počíta dni a `in 5 days` je stále `in 5 days`. Mení sa to, kde má udalosť aký čas zobraziť:

- **Entita kalendára** ju uvádza ako záznam s časom namiesto celodenného, od času po čas konca - alebo s dĺžkou jednej hodiny, ak koniec nebol zadaný, čo pri termíne predpokladá každá kalendárová aplikácia. Pri [viacdňovej udalosti](#udalosti-na-viac-dní) je čas v jej prvý deň a čas konca v posledný; bez času konca trvá do konca tohto posledného dňa.
- **[Karta panela](../card/)** ho zobrazuje tak, ako zobrazuje čas [vloženého kalendára](../card-settings/#externé-kalendáre): *20:00–22:30* v bunke Typ, keď je v časti [Stĺpce riadku](../card-list/#stĺpce-riadku) zapnutý **Čas**, a v zástupnom znaku `{time}`. Udalosti s časom sa v rámci dňa radia podľa času, za celodennými.
- Senzor nesie `time` a `end_time` ako atribúty a [CSV](../import-csv/) ako dva stĺpce s rovnakými názvami.

Čas konca potrebuje čas začiatku a pri jednodňovej udalosti musí byť po ňom; pri viacdňovej patrí k poslednému dňu, takže vyhovuje ktorýkoľvek čas tohto dňa.

## Na vlastných kartách Home Assistant

![Odznak, karta Dlaždica a karta Markdown, všetky zobrazujú odpočet tej istej jednorazovej udalosti](../../../assets/docs/one-time-examples.png)

Senzor jednorazovej udalosti (`state` = zostávajúce dni, plus atribúty `full_name` a `next_date`) funguje s vlastnými vstavanými kartami Home Assistant - vlastnú kartu netreba. Tri spôsoby zobrazenia, od najmenšieho po najflexibilnejší:

- **Odznak/čip** (navrchu zobrazenia alebo na karte Nadpis) - **Nastavenia** (ikona ceruzky) → **Pridať odznak** → vyberte senzor udalosti. Zobrazí jej ikonu, meno a „X dní“ ako malú pilulku.
- **Karta Dlaždica** - pridajte kartu, vyberte senzor; navrhnutá karta Dlaždica zobrazí to isté ako malú samostatnú kartu.
- **Karta Markdown** - pre celú vetu, ktorá sa prispôsobuje, ako sa odpočet blíži k nule (napr. „Ešte 3 dni“ → „Začína sa zajtra!“ → „Dnes je ten deň! 🎉“):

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

Nahraďte `sensor.annuals_one_time_vacation` ID entity svojej vlastnej jednorazovej udalosti a ktorýkoľvek z príkladov môžete použiť tak, ako je.
