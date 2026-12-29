---
title: "Eventos puntuales"
description: "Una cuenta atrás hasta una única fecha: de varios días, con una hora del día y en las tarjetas propias de Home Assistant."
---

Un evento puntual es una única fecha que no vuelve: un viaje reservado, una cita, una entrega. Necesita un año, no tiene número de ocurrencia y se elimina la medianoche después de terminar, salvo que lo [conserves](#conservar-un-evento-después-de-su-fecha).

## Eventos que abarcan varios días

Un evento puntual puede tener una **Fecha de fin**: es lo que convierte una única fecha en un viaje de vacaciones, un congreso o una estancia en el hospital. Déjala vacía y no cambia nada; rellénala y el evento va desde su fecha de inicio hasta ese día incluido. La captura de [Vacaciones escolares y otros períodos de varios días](../holidays/#vacaciones-escolares-y-otros-períodos-de-varios-días) muestra uno: un viaje que aparece con su inicio y su fin, junto a un evento puntual normal de un solo día que no lleva ningún sufijo.

Lo que cambia cuando la tiene:

- La cuenta atrás sigue contando hasta el **inicio** y después **se queda en 0** durante todo el tiempo que dura el evento, en lugar de pasar a negativo. `in_progress` distingue ambos casos.
- Se añaden más atributos: `end_date`, `days_until_end`, `duration_days`, `in_progress` y `reminder_message_end` (la frase traducida de la cuenta atrás hasta el *fin*, p. ej. «en 3 días»). No existen en los eventos de un solo día, así que quien los lea puede usar su presencia como «este abarca varios días».
- El evento **se elimina después de su último día**, no después del primero: unas vacaciones de dos semanas permanecen en el panel las dos semanas enteras.
- En la **entidad de calendario** es un único evento de día completo que cubre todo el rango, en lugar de un solo día al principio.
- La **[tarjeta de panel](../card/)** puede mostrarlo con su primer día, con el último, con ambos o con una fila por día: Eventos → *Eventos de varios días*. El mismo ajuste rige para una entrada de varios días de un [calendario incorporado](../card-settings/#calendarios-externos), así que el ajuste aparece siempre que alguna de las dos fuentes pueda producir una. Cada fila dice qué parte es - `Vacation (start)`, `(end)`, `(day 3)`, en el idioma en que se lee la tarjeta -, de modo que no se confunde con una fila normal de un solo día. Cada fila cuenta desde el día al que se refiere, así que cada una está sujeta a los ajustes de eventos pasados de la propia tarjeta: en el quinto día de dos semanas, la lista por días empieza en el quinto día, y la fila del *primer día* ha desaparecido salvo que la tarjeta muestre eventos pasados. Por eso una tarjeta con *Solo el primer día* deja de mostrar un viaje en cuanto ha empezado; *Primer y último día* lo mantiene hasta su fila de fin y *Cada día*, durante el día en curso.
- El **[plano de recordatorios](../blueprint/)** puede contar hasta el inicio, hasta el fin o ambos, cada uno con los mismos umbrales de «días antes»: Eventos de varios días (Multi-day events) → *Recordar* (*Remind about*). Con el seguimiento en la lista de tareas activado, la ida y la vuelta son dos tareas distintas en lugar de una que cualquiera de las dos pueda completar.

La columna **end_date** también va incluida en el [CSV de eventos](../export/), como fecha ISO `YYYY-MM-DD`. Un CSV escrito antes de que esto existiera se importa sin cambios.

## Una hora del día

A un evento puntual se le puede dar una **Hora** - el concierto a las 20:00, el vuelo a las 06:15 - y, si quieres, una **Hora de fin**. La cuenta atrás no cambia: el sensor sigue contando días, e `in 5 days` sigue siendo `in 5 days`. Lo que cambia es dónde el evento tiene una hora que mostrar:

- La **entidad de calendario** lo muestra como entrada con hora en lugar de como entrada de día completo, desde la hora hasta la hora de fin, o de una hora de duración si no se indicó ninguna, que es lo que cualquier aplicación de calendario supone para una cita. En un [evento de varios días](#eventos-que-abarcan-varios-días), la hora está en el primer día y la hora de fin en el último; sin hora de fin, llega hasta el final de ese último día.
- La **[tarjeta de panel](../card/)** la muestra igual que la hora de un [calendario incorporado](../card-settings/#calendarios-externos): *20:00–22:30* en la celda Tipo cuando **Hora** está activada en [Columnas de fila](../card-list/#columnas-de-fila), y en el marcador `{time}`. Los eventos con hora se ordenan por su hora dentro del día, después de los de día completo.
- El sensor lleva `time` y `end_time` como atributos, y el [CSV](../import-csv/) como dos columnas con el mismo nombre.

Una hora de fin necesita una hora de inicio, y en un evento de un solo día tiene que ser posterior a ella; en uno de varios días corresponde al último día, así que vale cualquier hora de ese día.

## Conservar un evento después de su fecha

Activa **Conservar tras la fecha** y el evento no se elimina cuando termina. A partir de entonces cuenta en el otro sentido: los días transcurridos desde entonces. Es lo que necesita una tarjeta de «días desde»: el día en que te mudaste, el día en que dejaste de fumar.

![Los dos campos del formulario de un evento puntual: el interruptor Conservar tras la fecha y Días de conservación](../../../assets/docs/one-time-keep-event.png)

- **Días de conservación** dice cuánto tiempo se queda: el evento se elimina ese número de días después de terminar. Si lo dejas vacío, se queda hasta que lo elimines tú. El número solo se usa mientras el interruptor está activado.
- El sensor sigue contando más allá de cero: `-1` el día siguiente, `-2` el día después. El mismo número sin el signo menos es el atributo `days_since`, que solo existe una vez que el evento ha terminado. `reminder_message` dice «Ayer» y «hace 12 días».
- Un [evento de varios días](#eventos-que-abarcan-varios-días) cuenta desde su **último** día, y los días de conservación también se cuentan desde ahí.
- La **[tarjeta de panel](../card/)** lo muestra como evento pasado - *hace 12 días* - mientras se conserve, diga lo que diga el ajuste *Días pasados* de la propia tarjeta. Un evento de varios días es entonces una sola fila, en su último día.
- La **entidad de calendario** lo mantiene en su fecha, como cualquier entrada pasada.
- El **[plano de recordatorios](../blueprint/)** no recuerda este evento: sus «días antes» nunca coinciden con una cuenta negativa.
- El [CSV](../import-csv/) lleva ambos como las columnas `keep_after` y `keep_days`.

![La tarjeta, que muestra cuatro eventos puntuales conservados como filas pasadas, desde ayer hasta hace 3 años, encima de los eventos que aún están por venir](../../../assets/docs/one-time-keep-event-card.png)

El evento puede estar en el pasado cuando lo creas. Una tarjeta Markdown que cuenta hacia delante desde él:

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

## En las tarjetas propias de Home Assistant

![Una insignia, una tarjeta Mosaico y una tarjeta Markdown que muestran la cuenta atrás del mismo evento puntual](../../../assets/docs/one-time-examples.png)

El sensor de un evento puntual (`state` = días que faltan, más los atributos `full_name` y `next_date`) funciona con las tarjetas integradas en Home Assistant, sin necesidad de una tarjeta personalizada. Tres formas de mostrarlo, de la más pequeña a la más flexible:

- **Insignia** (arriba en una vista o en una tarjeta Encabezado) - **Configuración** (icono del lápiz) → **Añadir insignia** → elige el sensor del evento. Muestra su icono, su nombre y «X días» en una pequeña píldora.
- **Tarjeta Mosaico** - añade una tarjeta y elige el sensor; la tarjeta Mosaico sugerida muestra lo mismo como una pequeña tarjeta independiente.
- **Tarjeta Markdown** - para una frase completa que se adapta a medida que la cuenta atrás llega a cero (p. ej. «Todavía faltan 3 días» → «¡Empieza mañana!» → «¡Hoy es el día! 🎉»):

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

Cambia `sensor.annuals_one_time_vacation` por el ID de entidad de tu propio evento puntual para reutilizar cualquiera de estos ejemplos tal cual.
