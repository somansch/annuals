---
title: "Qué muestra la tarjeta"
description: "Formato de fecha, cuenta atrás, festivos de varios lugares, tareas y calendarios externos."
---

## Formato de fecha

**Formato de fecha** (Ajustes → General) decide cómo escribe la [columna Fecha](../card-list/#columnas-de-fila) la fecha de un evento. Ocho opciones, cada una mostrada en el desplegable como una fecha de verdad en lugar de un nombre, así que eliges viendo el resultado:

| Opción | en-US | de |
|---|---|---|
| Corto (predeterminado) | Aug 11 | 11. Aug. |
| Corto, con año cuando hace falta | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Corto con día de la semana | Wed, Aug 11 | Mi., 11. Aug. |
| Numérico | 8/11 | 11.8. |
| Numérico con año | 8/11/2027 | 11.8.2027 |
| Largo | August 11, 2027 | 11. August 2027 |
| Solo día de la semana | Wednesday | Mittwoch |
| Completo | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

El orden de día y mes, los separadores y la escritura de los meses vienen de los datos regionales del propio navegador, así que cada uno de los 18 idiomas tiene sus propias convenciones sin que configures nada. La segunda opción añade el año solo en las fechas fuera del año en curso: práctico en una tarjeta de eventos anuales, donde el año sobra hasta que aparece la única entrada en la que no (un [evento puntual](../one-time/#en-las-tarjetas-propias-de-home-assistant) dentro de dos años, o un evento que acaba de pasar al año nuevo).

El mismo ajuste rige el marcador `{date}` en las [columnas de texto personalizado](../card-list/#columnas-de-fila) y **Mostrar fecha** del [diseño Timeline](../card-timeline/), de modo que una tarjeta se lee de forma coherente. La fecha completa que aparece al pulsar una cuenta atrás queda fuera a propósito: su función es escribir el día sin ambigüedad, sea cual sea el ajuste de las columnas.

**Escribir «Hoy»** (justo debajo) controla si la columna Fecha escribe «Hoy» en lugar de la fecha en el propio día de un evento. Está activado de forma predeterminada; desactívalo en una tarjeta que deba leerse como una simple lista de fechas.

## Cuenta atrás en semanas y meses

**Cuenta atrás** (Ajustes → General) decide cómo se escribe una distancia en días. **Semanas, meses y años**, el valor predeterminado, mantiene los días para todo lo que esté a menos de dos semanas - *hoy*, *mañana*, *en 9 días* - y a partir de ahí redondea a la unidad que se lee con naturalidad: *en 2 semanas* a los 14 días, *en 8 semanas* a los 55, *en 2 meses* a los 60, *en 2 años* a los 730. **Días** es siempre *en 47 días* y *hace 120 días*, que es lo que decían todas las tarjetas antes de que existiera este ajuste. El texto es el del propio navegador para el idioma de la tarjeta, así que *za 3 tygodnie* cuenta las semanas como lo hace el polaco sin que la tarjeta tenga que saber cómo. Se aplica allí donde la tarjeta cuenta: la columna Cuenta atrás, el marcador `{when}` y la frase de la [Timeline](../card-timeline/).

## Festivos de varios lugares

Cuando una tarjeta tiene festivos de más de un país o región, tres ajustes de la pestaña Ajustes → Eventos deciden cómo se lee eso.

**Combinar festivos compartidos por varios países** reúne en una sola fila un festivo que se celebra en varios lugares y enumera los lugares después del nombre. **Formato de región** escribe una región como `US (California)` en lugar de `US (CA)`; el país sigue siendo un código en ambos casos.

![Festivos de cinco estados de EE. UU. en una tarjeta, con los festivos compartidos combinados en una sola fila](../../../assets/docs/annuals-card-holiday-joined-2.png)

Los festivos nacionales muestran solo el país (`US`), porque es ahí donde se aplican; una fila combinada enumera cada lugar del que procede (`US (Hawaii) · US (Illinois)`).

**Países y regiones** limita la tarjeta a una parte de lo que importaste. Todos seleccionados significa sin filtro, así que un país importado más tarde aparece sin volver a tocar el ajuste. Ten en cuenta que los festivos nacionales no llevan región, de modo que seleccionar solo `US (California)` muestra los festivos propios de California sin los federales; añade `US` para recuperarlos.

### Cuándo no se combinan

La combinación se basa en el **nombre**, así que dos lugares que llaman de forma distinta al mismo día quedan separados: `Day After Thanksgiving` y `Friday After Thanksgiving`, en la captura de arriba, son el mismo viernes. Para eso está [Nombre y traducciones](../holidays/#nombres-de-festivos-en-tu-idioma): cambia el nombre de uno para que coincida con el otro y la próxima vez que se dibuje la tarjeta se combinarán.

Entre países, este es el caso normal y no la excepción, porque la biblioteca `holidays` tiene los nombres de cada país en los idiomas propios de ese país, y no hay motivo para que un calendario español o francés esté también traducido al alemán. Importa el 15 de agosto de Baviera, Sarre, España, Francia e Italia y obtienes `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` y `Ferragosto`: un festivo, cinco entradas, cuatro nombres distintos, así que solo se combinan las dos alemanas.

Dales una vez el nombre alemán a las tres que no son alemanas, y todo el conjunto se reúne en una sola fila:

![Un festivo celebrado en cinco lugares de cuatro países, combinado en una sola fila](../../../assets/docs/annuals-card-holiday-joined.png)

El mismo truco sirve para un país cuyo idioma la biblioteca no cubre en absoluto: sea cual sea el nombre con el que se importó, puedes darle uno en cada uno de los 18 idiomas, y la tarjeta usará el que corresponda a su propio ajuste de Idioma.

## Tareas

Ajustes → Eventos → **Tareas** dirige la tarjeta a una o varias de tus listas `todo.*` existentes. Cada evento que aún tiene una tarea abierta en alguna de ellas recibe una pequeña insignia de chincheta en su icono: un recordatorio de que queda algo por hacer, justo donde ya estás mirando:

![Insignias de chincheta de las tareas en los diseños Lista y Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

No hay que vincular nada a mano. La propia tarjeta averigua qué tarea corresponde a qué evento:

- **Primero la fecha de vencimiento**, siempre. Una tarea sin fecha de vencimiento, o que vence en un día distinto al del evento, nunca se asocia, diga lo que diga su texto.
- **Después el propio texto de la tarea**, puntuando el **nombre completo**, el **nombre**, el **tipo** y el **número de ocurrencia** del evento, en ese orden. Así, «Comprar un regalo a Anna Miller» gana a un simple «Comprar un regalo» que solo comparte la fecha.
- **Un empate se deja como está.** Si una tarea encaja igual de bien en dos eventos de ese día, no se asocia a ninguno en lugar de adivinar: la insignia solo aparece donde la tarjeta está realmente segura.

Esto combina de forma natural con el seguimiento de tareas opcional del [plano de recordatorios](../blueprint/) incluido, que ya escribe la fecha y el nombre del evento en cada tarea, pero las escritas a mano funcionan exactamente igual de bien, siempre que la fecha de vencimiento sea correcta.

**Completar desde la tarjeta** (activado de forma predeterminada, en la misma sección): al hacer clic en el icono de un evento con insignia se pide confirmación y luego se marcan como completadas todas las tareas abiertas de ese evento. Funciona en el icono de la fila en el diseño Lista, y en el icono del encabezado y en la lista Detalles desplegada en el [diseño Timeline](../card-timeline/). Desactívalo para dejar la insignia como simple indicador. La insignia de un punto del eje de la Timeline es solo visual en cualquier caso, ya que un clic en un punto ya abre su descripción emergente.

![Clic en el icono de un evento con insignia para completar su tarea desde la tarjeta](/annuals/docs/annuals-card-todo-tasks.gif)

**Solo tareas pendientes** (Disposición → General → **Mostrar / Ocultar**) convierte esa misma asociación en un filtro: solo se muestran los eventos que aún tienen una tarea abierta. Restringe los interruptores vecinos **Solo VIP** / **Solo Important** en lugar de sumarse a ellos: esos dos se combinan entre sí como «cualquiera de los dos» y este se aplica después encima, así que los tres activados significan «los eventos VIP o Important en los que aún queda algo por hacer». Como los otros dos, solo restringe los eventos propios de Annuals: un evento de un [calendario externo](#calendarios-externos) incorporado nunca puede tener una tarea que la tarjeta vea, así que se queda en la lista en lugar de ser filtrado por una prueba que nunca podría superar.

El icono y los colores de la insignia están con las demás insignias en Disposición → Resaltado: un interruptor **Tareas pendientes**, el icono MDI que se usa (`mdi:pin` de forma predeterminada) y colores separados para Lista y Timeline (el rojo del tema de forma predeterminada): exactamente el mismo conjunto de controles que tienen VIP e Important.

## Calendarios externos

Ajustes → Eventos → **Calendarios externos** te permite incorporar una o varias de tus entidades `calendar.*` existentes de Home Assistant (Google, CalDAV, un ayudante de calendario local, el calendario de otra integración, ...) junto a los eventos propios de Annuals, en la misma tarjeta. A diferencia de un evento de Annuals, un evento de un calendario externo cae en su propia fecha real - no en una «próxima ocurrencia» que se repite cada año - y, dentro de un día que comparte con otros eventos, se ordena por su propia hora del día (primero los de día completo, después los que tienen hora, de más temprano a más tarde); un evento de Annuals se ordena como si fuera de día completo, salvo que sea un [evento puntual con hora](../one-time/#una-hora-del-día).

Elige tantos calendarios como quieras en el selector de entidades; los eventos de cada uno dentro de la ventana de días configurada en la tarjeta (`days_ahead`/`days_past`/`soon_days`, igual que para todo lo demás) se incorporan automáticamente: sin paso de importación, sin entrada aparte y sin efecto en los filtros `types`/`categories`/VIP/Important propios de Annuals, que simplemente no se aplican a un evento de calendario.

Una entrada que abarca varios días - unas vacaciones en un calendario familiar compartido, un congreso, unas vacaciones escolares - sigue **Eventos de varios días** (Ajustes → Eventos), el mismo ajuste que un [evento puntual con fecha de fin](../one-time/#eventos-que-abarcan-varios-días): su primer día, su último día, ambos o una fila por día. Cada fila dice qué parte es, *Ski trip (inicio)* / *(fin)* / *(día 3)*, en el idioma de la propia tarjeta. Una entrada de día completo se lee tal como la comunica Home Assistant, cuyo fin es la mañana siguiente, así que una entrada de lunes a viernes son cinco días y no seis; y una con hora que pasa de medianoche cuenta los días que toca realmente, con su hora de inicio en la primera fila y su hora de fin en la última. Una cita normal, que empieza y termina el mismo día, no cambia.

Para mostrar el intervalo horario, la ubicación o la descripción propios de un evento de calendario:

- **Diseño Lista**: añade una columna **Hora**, **Ubicación** y/o **Descripción** ([Columnas de fila](../card-list/#columnas-de-fila)), o usa los mismos tres interruptores dentro del propio campo Tipo (el grupo **Solo calendarios externos** en [Columnas de fila](../card-list/#columnas-de-fila)); de cualquiera de las dos formas quedan vacíos en un evento que no tenga ninguno de ellos.
- **Diseño Timeline**: activa **Mostrar hora** / **Mostrar ubicación** / **Mostrar descripción** (Disposición → Timeline → Opciones); cada uno se añade al mismo paréntesis final que ya usa **Mostrar fecha**, p. ej. «... es en 3 días (15:00–16:00 · Home · Weekly sync)». Los cuatro son interruptores independientes; puede estar activada a la vez cualquier combinación (o ninguna).

El icono de un evento de calendario es el del calendario de origen. El color de su punto y de su texto sigue el **Color del calendario** propio de ese calendario concreto: cada calendario incorporado conserva su propio color en lugar de compartir uno. Su texto de «tipo», allí donde una fila o la frase de la Timeline mostrarían uno, es de forma predeterminada el nombre del propio calendario de origen, p. ej. «Team meeting - Family», igual que un evento de Annuals muestra «Anna - Cumpleaños» (desactívalo con el interruptor **Nombre del calendario** cuando Hora/Ubicación/Descripción ya digan suficiente).

Hora, Ubicación y Descripción tienen cada una su propia fila en **Campos de calendario externo**, en la pestaña Diseño, tanto si el campo está en una columna propia como dentro de una columna Tipo, de modo que una descripción larga se puede hacer más pequeña sin reducir la hora de encima. Las tres usan de forma predeterminada el color de texto secundario del tema. Distinguirlas de los campos de Annuals que las rodean suele bastar para diferenciar de un vistazo una entrada de un calendario incorporado de un evento de Annuals, sin añadir una columna que lo diga. El grupo solo aparece cuando hay realmente un calendario incorporado.

## Lo que ya ha pasado

**Lo pasado desaparece** (Ajustes → Período) quita de la tarjeta un evento de hoy cuando ha pasado su hora de fin. Una cita de 14 a 15 desaparece a las 15, y una con inicio pero sin fin, en el momento en que empieza. La fila se va sola: la tarjeta pone un temporizador para ese minuto en lugar de esperar a que otra cosa la vuelva a dibujar, así que un panel que se deja abierto se mantiene al día.

Solo afecta a los eventos con una hora del día: las citas de un [calendario externo](#calendarios-externos) y un evento de Annuals al que se le ha dado una **Hora**. Un evento de día completo se queda hasta que termina el día, como siempre, igual que todo lo de cualquier otro día. Mientras haya un período en pantalla mediante la [navegación de calendario](../card-navigation/#navegación-de-calendario), se muestra el período entero en cualquier caso, con sus días pasados incluidos.

Está activado desde el principio. Desactivado, los eventos de hoy se quedan hasta medianoche.
