---
title: "Ajustes de Annuals"
description: "Hitos, listas de tareas pendientes, importación, exportación y eliminación, en un solo sitio."
---

Un puñado de herramientas que afectan a varios eventos - umbrales de los hitos, asociación con listas de tareas pendientes, importación/exportación en bloque, traducciones de los nombres de los festivos y eliminación en bloque - están en un solo sitio, separadas de cualquier evento concreto: la **entrada del concentrador «Ajustes de Annuals»**, creada durante la [configuración inicial](../setup/). Búscala en **Configuración → Dispositivos y servicios → Annuals** y haz clic en **Configurar**:

![Menú del concentrador Ajustes de Annuals](../../../assets/docs/annuals-settings-summary.png)

## Ajustes de Annual (hitos automáticos)

Además de la marca manual **VIP Annual** ([Añadir un evento](../events/)), Annuals puede marcar automáticamente un evento como **Important** según su próximo número de ocurrencia, p. ej. un cumpleaños número 18, 30 o 50, o un 25.º aniversario de boda. Se calcula por tipo de evento a partir de una lista de números de ocurrencia que son hitos, editable en **Ajustes de Annuals → Configurar → Ajustes de Annual**.

Cada tipo de evento tiene su propia lista de números de ocurrencia separados por comas (p. ej. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` para los cumpleaños), ya rellena con valores culturales razonables: números redondos más los cumpleaños tradicionalmente «especiales», pasos de 5 años para los aniversarios laborales, etc. Edita un campo para cambiar sus hitos, o vacíalo por completo para desactivar la detección de «Important» en ese tipo. Los eventos Onomástica y Personalizado no tienen ninguna convención cultural, así que vienen vacíos (nunca «Important» automáticamente) salvo que pongas tu propia lista.

Tanto `vip` como `important` están disponibles como atributos del sensor (consulta [Entidades creadas](../entities/)) y ambos alimentan los filtros y las insignias de la [tarjeta de panel personalizada](../card/): VIP es una marca manual y permanente en un evento; Important es automática y solo se cumple en el año concreto en que se alcanza un hito.

El mismo formulario termina con un campo **Listas de tareas pendientes**, que elige las listas `todo.*` cuyas tareas aún abiertas deben marcar un evento. Cada sensor de evento lleva entonces un atributo `todo` (consulta [Entidades creadas](../entities/)) - `true` mientras tenga asociada al menos una tarea abierta, `false` en caso contrario -, de modo que una plantilla, una automatización o cualquier otra tarjeta puede reaccionar a «en este evento aún queda algo por hacer» sin pasar por la tarjeta de Annuals. Una tarea se asocia igual que lo hace la [tarjeta de panel](../card-settings/#tareas): primero por su fecha de vencimiento y después por si su propio texto nombra el evento (nombre completo, nombre, tipo, número de ocurrencia); una tarea que encaja igual de bien en dos eventos queda sin asociar. El atributo se actualiza cada vez que cambia una de las listas elegidas y, de nuevo, después de medianoche, cuando avanza la próxima fecha de cada evento; deja el campo vacío para desactivarlo, y `todo` será simplemente `false` en todas partes.

Este campo está separado a propósito de la opción **Tareas** de la tarjeta de panel: este es del servidor y lo comparte todo lo que lee el sensor, mientras que el de la tarjeta es propio de cada tarjeta y además le entrega las tareas mismas, que necesita para poder completarlas. Normalmente se ponen las mismas listas en ambos, pero ninguno exige el otro.

## Importar eventos

![Selector de fuente de Importar eventos](../../../assets/docs/annuals-settings-import.png)

Elige una fuente desde la que importar; es útil para traer de una vez una lista de contactos, un calendario o los festivos de un país enteros en lugar de añadir los eventos uno a uno:

- **[CSV](../import-csv/)** - un simple archivo de hoja de cálculo, una fila por evento.
- **[Calendario ICS](../import-calendar/#calendario-ics)** - un calendario de «Cumpleaños» exportado.
- **[vCard](../import-calendar/#archivo-vcard-vcf)** - una tarjeta de contacto exportada, ya sean los cumpleaños o todas las demás fechas del contacto (aniversarios, ...).
- **[Festivos](../holidays/)** - los festivos de un país entero (y, si quieres, de una comunidad/provincia).
- **[Bolsas](../stock-exchange/)** - los días en que una bolsa está cerrada y los días en que cierra antes.

## Exportar eventos a CSV

Genera un CSV con todos los eventos que hayas añadido o importado desde un archivo CSV, ICS o vCard, listo para volver a importarlo sin cambios o guardarlo como copia de seguridad; consulta [Exportar eventos](../export/).

## Eliminar eventos

Elimina solo los eventos que creó realmente una fuente concreta - **Importados por ICS**, **Importados por vCard**, **Festivos** o **Bolsas** -, sin tocar los eventos añadidos manualmente, los importados por CSV ni los de ninguna otra fuente. La página de cada importación explica su propia opción de eliminación en contexto. Los festivos se pueden eliminar por lotes de país/región, varios a la vez, o todos de golpe.

## Eliminar todos los datos de Annuals

Elimina de forma permanente todas las entradas de eventos, los calendarios compartidos y el propio concentrador: toda la integración y todo lo que ha creado. Antes de borrar nada hay que confirmar una pantalla de advertencia; no se puede deshacer.
