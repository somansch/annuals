---
title: "Entidades"
description: "El sensor de cada evento, los calendarios y todos sus atributos."
---

Cada evento que añades es su propia entrada de configuración, titulada `<Type>: <Name>` (p. ej. «Cumpleaños: Anna»), para que la página de la integración agrupe y busque por tipo. La única **entrada del concentrador «Ajustes de Annuals»**, creada durante la configuración inicial, posee los calendarios compartidos por tipo (y cualquier futura entidad que abarque varios eventos). No tiene campos de evento propios más allá de las herramientas descritas en [Ajustes de Annuals](../settings/); no la elimines manualmente salvo que vayas a quitar toda la integración.

| Entidad | Descripción |
|---|---|
| `sensor.annuals_<type>_<name>` | Una por evento. El estado es el número de días hasta su próxima ocurrencia (negativo en un evento puntual [conservado después de su fecha](../one-time/#conservar-un-evento-después-de-su-fecha)); el nombre visible es el nombre del evento traducido y precedido por el tipo (p. ej. «Cumpleaños Anna»). El `<type>` en el entity_id evita que choquen dos eventos con el mismo nombre (p. ej. un cumpleaños y un aniversario de boda), y se aplica a todos los tipos, incluido «Personalizado». |
| `calendar.annuals_<type>` | Una por *tipo* de evento (once en total, con Festivo y Bolsa), con el nombre en plural (p. ej. «Cumpleaños»), que reúne todos los eventos de ese tipo de todas tus entradas; ábrela desde el panel Calendario integrado. |

Atributos del sensor de cada evento:

| Atributo | Descripción |
|---|---|
| `state` | Días hasta la próxima ocurrencia. |
| `type` | Uno de `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (consulta [Días bursátiles](../stock-exchange/)). |
| `type_label` | El tipo anterior, traducido al idioma de servidor configurado en Home Assistant (p. ej. «Birthday»/«Geburtstag»); práctico para construir frases sin fijar a mano tus propias etiquetas por tipo. |
| `name` | El nombre tal como se introdujo (p. ej. «Anna»), sin el prefijo de tipo que lleva el nombre visible de la entidad; práctico para construir frases en un panel. |
| `last_name` | El campo **Apellido** tal como se introdujo, o una cadena vacía si no está puesto. Siempre una cadena vacía en los eventos `holiday`. |
| `full_name` | `name` + `last_name` (p. ej. «Anna Miller»), o solo `name` si no se puso apellido. Siempre igual a `name` en los eventos `holiday`. |
| `next_date` | Fecha (formato ISO) de la próxima ocurrencia; en los eventos `one_time`, su fecha fija y sin repetición, práctica para construir una cuenta atrás. |
| `previous_date` | Solo eventos `holiday` y `market`: fecha (formato ISO) de la última ocurrencia anterior a hoy, `null` antes de la primera. Es desde donde cuenta hacia atrás la ventana **Días pasados** de la tarjeta, ya que un festivo que se mueve no cayó hace un año en el día de este año. |
| `occurrence_number` | Qué ocurrencia será la próxima fecha (p. ej. `30` para un 30.º cumpleaños); `null` cuando no se introdujo un año. Siempre `null` en los eventos `holiday` y `one_time`, ya que ninguno se repite de un modo al que se aplique un «número de ocurrencia». |
| `reminder_message` | Una frase de cuenta atrás lista y traducida para `state`, p. ej. «en 7 días», «Mañana» u «Hoy», en el mismo idioma que `type_label`. |
| `day`, `month`, `year` | La fecha del evento tal como se introdujo (`year` es `null` cuando no se conoce; siempre está puesto en los eventos `one_time`, consulta [Añadir un evento](../events/)). No se aplica a los eventos `holiday`: consulta `next_date`, ya que la fecha de un festivo cambia según el año. En un evento `custom` con una regla de repetición, `day` es la fecha a la que volvería y no en la que está; `next_date` es donde cae realmente. |
| `weekday`, `nth` | Solo eventos `custom` con una regla de repetición (consulta [Fechas que son una regla, no un día](../events/#fechas-que-son-una-regla-no-un-día)): `weekday` va de `0` para el lunes a `6` para el domingo, `nth` va de `1` a `4` o es `-1` para el último del mes. Ambos faltan en todo evento sin regla, así que su mera presencia significa «esta fecha es una regla». |
| `interval`, `interval_unit` | Solo eventos `custom` con un intervalo de repetición (consulta [Fechas que se repiten cada pocos meses o años](../events/#fechas-que-se-repiten-cada-pocos-meses-o-años)): el número y `months` o `years`. `occurrence_number` cuenta entonces pasos desde la fecha guardada. |
| `person`, `entity_picture` | Solo eventos a los que se les ha dado una **Persona**: el ID de la entidad `person.*` y la foto de esa persona como imagen del propio sensor. |
| `time`, `end_time` | Solo eventos `one_time` con una hora: `HH:MM`, consulta [Una hora del día](../one-time/#una-hora-del-día). |
| `todo` | `true` si una tarea aún abierta de una de las listas de tareas pendientes elegidas en [Ajustes de Annual](../settings/#ajustes-de-annual-hitos-automáticos) está asociada a este evento en este momento, `false` en caso contrario (y siempre `false` mientras no haya ninguna lista elegida). |
| `vip` | `true` si la marca **VIP Annual** está puesta en este evento, `false` en caso contrario. |
| `deceased` | `true` en un cumpleaños, una onomástica, un cumpleaños de mascota o un aniversario de boda marcado como **Fallecido/a**, `false` en todo lo demás; consulta [Días de personas fallecidas](../special-days/#días-de-personas-fallecidas). Su `reminder_message` dice entonces *Habría sido hoy*. |
| `important` | `true` si el próximo número de ocurrencia coincide con uno de los hitos de ese tipo en [Ajustes de Annual](../settings/#ajustes-de-annual-hitos-automáticos), `false` en caso contrario (siempre `false` cuando no se introdujo un año, ya que no hay número de ocurrencia que comprobar; siempre `false` en los eventos `one_time` por la misma razón). |
| `category`, `country`, `subdivision`, `holiday_key` | Solo eventos `holiday` y `market`: la categoría del festivo importado (consulta [Importar festivos](../holidays/)), el código de país (un código de mercado como `XNYS` en un evento `market`), el código de subdivisión (vacío si no se eligió ninguna) y su clave de identidad estable (p. ej. «New Year's Day»), que sirve para emparejarlo con su versión real o trasladada. `null`/ausente en todos los demás tipos. |
| `observed` | Solo eventos `holiday`: `true` si esta entidad sigue la fecha en que el festivo se celebra en la práctica (trasladada por el fin de semana) y no la literal; consulta [Importar festivos](../holidays/). `false`/ausente en todos los demás tipos. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Solo eventos puntuales de varios días (consulta [Eventos que abarcan varios días](../one-time/#eventos-que-abarcan-varios-días)): el último día como fecha ISO, la cuenta atrás hasta él, cuántos días abarca el evento, si está en curso ahora mismo y la frase traducida de la cuenta atrás hasta el fin. Todos faltan en los eventos de un solo día y en todos los demás tipos. |
| `days_since` | Solo eventos puntuales [conservados después de su fecha](../one-time/#conservar-un-evento-después-de-su-fecha), y solo una vez que han terminado: los días transcurridos desde el último día del evento. Ausente en todos los demás casos. |
| `break_part` | Solo eventos `holiday`: qué parte de un período de varios días es esta entidad, `start`, `end` o `day` (consulta [Vacaciones escolares](../holidays/#vacaciones-escolares-y-otros-períodos-de-varios-días)). `null` en los festivos de un solo día y en todos los demás tipos, lo que permite que un filtro por él no los toque. |

Atributos de cada calendario por tipo (los atributos estándar de una entidad de calendario de Home Assistant, que reflejan el evento de ese tipo que está en curso o es el siguiente):

| Atributo | Descripción |
|---|---|
| `state` | `on` cuando hoy cae dentro de uno de los eventos de este tipo (todo el día, o durante sus propias horas en un evento puntual con [hora](../one-time/#una-hora-del-día)), `off` en caso contrario. |
| `message` | El resumen del evento que muestra el calendario, p. ej. «Anna - Cumpleaños (26)» (solo el nombre en los eventos Personalizado y Evento puntual, ya que repetir el tipo o un número de ocurrencia que siempre es `null` sería redundante). |
| `all_day` | `true`, salvo en un evento puntual con hora. |
| `start_time`, `end_time` | La fecha del evento, con el formato `YYYY-MM-DD HH:MM:SS` (inicio a medianoche, fin a la medianoche siguiente, o sus propias horas en un evento puntual con hora). |
| `location`, `description` | Siempre vacíos: de momento no se rellenan. |
