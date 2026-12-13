---
title: "Jednorázové události"
description: "Odpočet k jedinému datu: přes několik dní, s časem v rámci dne a na vlastních kartách Home Assistantu."
---

Jednorázová událost je jediné datum, které se nevrátí: zamluvená cesta, schůzka, doručení. Potřebuje rok, nemá číslo výročí a smaže se o půlnoci po svém skončení.

## Události, které trvají několik dní

Jednorázová událost může mít **Datum konce** – to z jediného data udělá dovolenou, konferenci nebo pobyt v nemocnici. Nechte ho prázdné a nic se nemění; vyplňte ho a událost trvá od data začátku až do tohoto dne včetně. Snímek obrazovky v části [Školní prázdniny a další vícedenní prázdniny](../holidays/#školní-prázdniny-a-další-vícedenní-prázdniny) jednu ukazuje: cestu uvedenou svým začátkem a koncem, vedle obyčejné jednodenní jednorázové události, která nemá žádnou příponu.

Co se změní, jakmile ho má:

- Odpočet stále počítá k **začátku** a pak **zůstává na 0** po celou dobu, kdy událost probíhá, místo aby šel do záporu. Obojí rozlišuje `in_progress`.
- Přibudou další atributy: `end_date`, `days_until_end`, `duration_days`, `in_progress` a `reminder_message_end` (přeložené znění odpočtu ke *konci*, např. „za 3 dny“). U jednodenních událostí chybí, takže cokoli, co je čte, může jejich přítomnost brát jako „tato událost trvá několik dní“.
- Událost se **odstraní po svém posledním dni**, ne po prvním – dvoutýdenní dovolená zůstane na ovládacím panelu celé dva týdny.
- Na **entitě kalendáře** je to jedna celodenní událost pokrývající celý rozsah místo jediného dne na začátku.
- **[Karta ovládacího panelu](../card/)** ji může uvést jako první den, poslední den, obojí, nebo řádek na každý den – Události → *Vícedenní události*. Stejné nastavení řídí i vícedenní záznam z [vloženého kalendáře](../card-settings/#externí-kalendáře), takže se volba zobrazuje, kdykoli takovou událost může dodat některý z obou zdrojů. Každý řádek říká, která část to je – `Vacation (start)`, `(end)`, `(day 3)`, v jazyce, ve kterém se karta čte – takže ho nelze zaměnit za obyčejný jednodenní řádek. Každý řádek počítá od dne, o kterém je, takže pro každý platí vlastní nastavení karty pro minulé události: pátý den čtrnáctidenní dovolené začíná seznam po dnech pátým dnem a řádek *prvního dne* je pryč, pokud karta nezobrazuje minulé události. Karta nastavená na *Jen první den* tedy cestu přestane uvádět, jakmile začala – *První a poslední den* ji udrží díky řádku konce, *Každý den* díky dni, který právě je.
- **[Šablona připomínek](../blueprint/)** může odpočítávat k začátku, ke konci, nebo k obojímu, vždy se stejnými prahy „dní předem“ – Vícedenní události (Multi-day events) → *Připomínat (Remind about)*. Se zapnutým sledováním úkolů se z odjezdu a návratu stanou dvě samostatné položky místo jedné, kterou by odškrtl kterýkoli z nich.

Sloupec **end_date** je také součástí [CSV událostí](../export/), jako datum ISO `YYYY-MM-DD`. CSV napsané dříve, než tento sloupec existoval, se importuje beze změny.

## Čas v rámci dne

Jednorázové události lze zadat **Čas** – koncert ve 20:00, let v 06:15 – a případně **Čas konce**. Odpočet se nemění: senzor stále počítá dny a `in 5 days` je stále `in 5 days`. Mění se to, kde má událost čas, který lze ukázat:

- **Entita kalendáře** ji uvádí jako časovaný záznam, ne celodenní, od času do času konce – nebo hodinový, není-li konec zadán, což u schůzky předpokládá každá kalendářová aplikace. U [vícedenní události](#události-které-trvají-několik-dní) patří čas k prvnímu dni a čas konce k poslednímu; bez času konce trvá do konce tohoto posledního dne.
- **[Karta ovládacího panelu](../card/)** ho ukazuje stejně jako čas [vloženého kalendáře](../card-settings/#externí-kalendáře): *20:00–22:30* v buňce Typ, jakmile je ve [Sloupcích řádku](../card-list/#sloupce-řádku) zapnut **Čas**, a v zástupném symbolu `{time}`. Události s časem se v rámci dne řadí podle času, za celodenními.
- Senzor nese `time` a `end_time` jako atributy a [CSV](../import-csv/) jako dva stejnojmenné sloupce.

Čas konce potřebuje čas začátku a u jednodenní události musí být po něm; u vícedenní patří k poslednímu dni, takže vyhovuje kterýkoli čas tohoto dne.

## Na vlastních kartách Home Assistantu

![Odznak, karta Dlaždice a karta Markdown, které všechny ukazují odpočet téže jednorázové události](../../../assets/docs/one-time-examples.png)

Senzor jednorázové události (`state` = zbývající dny, plus atributy `full_name` a `next_date`) funguje s vestavěnými kartami samotného Home Assistantu – není potřeba žádná vlastní karta. Tři způsoby, jak ho ukázat, od nejmenšího po nejpružnější:

- **Odznak** (nahoře v zobrazení nebo na kartě Nadpis) – **Nastavení** (ikona tužky) → **Přidat odznak** → vyberte senzor události. Ukáže jeho ikonu, název a „X dní“ jako malou pilulku.
- **Karta Dlaždice** – přidejte kartu, vyberte senzor; navržená karta Dlaždice ukazuje totéž jako malou samostatnou kartu.
- **Karta Markdown** – pro celou větu, která se přizpůsobuje, jak se odpočet blíží k nule (např. „Ještě 3 dny“ → „Začíná zítra!“ → „Dnes je ten den! 🎉“):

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

Nahraďte `sensor.annuals_one_time_vacation` ID entity své vlastní jednorázové události a kterýkoli z těchto příkladů můžete použít tak, jak je.
