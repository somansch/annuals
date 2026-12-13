---
title: "Días especiales"
description: "Los años bisiestos y los días de personas fallecidas."
---

## Años bisiestos

La integración tiene en cuenta los años bisiestos (29 de febrero) al calcular los días que faltan hasta el próximo aniversario.

Si tu cumpleaños es el 29 de febrero, se calcula correctamente y no pasa al 1 de marzo: en los años no bisiestos cae el 28 de febrero.

En concreto:
- Año bisiesto (p. ej. 2028): el evento cae exactamente el 29 de febrero.
- Año no bisiesto (2025, 2026, 2027, 2029, …): el evento cae el 28 de febrero.

Es una decisión de diseño deliberada: garantiza una ocurrencia cada año (no solo una cada cuatro), y `occurrence_number` (p. ej. «cumple 30») sigue contando bien, porque se calcula simplemente como año de destino - año de nacimiento, con independencia del día exacto.

## Días de personas fallecidas

Un cumpleaños se conserva a menudo después de que la persona haya fallecido: para recordar el día, no para que te digan que alguien «cumple 90 hoy». El formulario de evento anual tiene para ello un interruptor **Fallecido/a**, en cumpleaños, onomásticas, cumpleaños de mascotas y aniversarios de boda. Al añadir un evento, el interruptor se muestra sea cual sea el tipo, ya que el tipo se elige en ese mismo formulario y un formulario no puede ocultar un campo según el valor de otro; en los demás tipos se ignora, y el formulario lo dice. Al editar, el tipo ya se conoce y el interruptor solo está en esos cuatro. El evento se queda, con su año y su número de ocurrencia, y cambian tres cosas:

- El sensor lleva `deceased: true`, de modo que una plantilla o una automatización puede distinguir ese día sin nombrar a nadie: `selectattr('attributes.deceased', 'equalto', false)` se queda con los vivos.
- Su `reminder_message` dice *Habría sido hoy* / *Habría sido en 7 días* en lugar de *Hoy* / *en 7 días*, en el idioma del servidor, y eso es lo que dice la notificación del plano de recordatorios incluido.
- La tarjeta redacta la frase de la Timeline como *90.º cumpleaños de Anna habría sido hoy*, y la fila aparece atenuada de forma predeterminada; **Eventos de personas fallecidas**, en Disposición → General, la pone atenuada, oculta o dibujada como cualquier otro evento. **Solo fallecidos**, junto a los filtros VIP e Important, limita la tarjeta a esos días: una tarjeta propia para los días de recuerdo.

La marca nunca se deduce de una entrada de aniversario de fallecimiento: el día de la muerte a menudo se desconoce, y un nombre no es una identidad. La importación y la exportación CSV la incluyen como columna `deceased`.

![La tarjeta en el diseño Timeline: el 95.º cumpleaños de Matthew habría sido mañana como frase sobre el eje y, en la lista de debajo, ese evento y el 5.º cumpleaños de mascota de Cooper atenuados entre los demás, ambos redactados con habría sido](../../../assets/docs/annuals-card-deceased.png)
