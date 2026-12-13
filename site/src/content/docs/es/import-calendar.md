---
title: "Importar un calendario o contactos"
description: "Traer eventos desde un calendario ICS o un archivo vCard."
---

## Calendario ICS

1. **Sube** el archivo `.ics`. Solo se leen las entradas de día completo; las que tienen hora (que no son de tipo cumpleaños) se omiten automáticamente.
2. **Ajustes** - tres, todos opcionales:
   - **Intercambiar nombre/apellido en todas las entradas** a la vez, para un calendario de origen que pone primero el apellido.
   - **Usar el año encontrado en la descripción de cada entrada en lugar de su fecha de inicio.** Muchos calendarios de «Cumpleaños» exportados ponen todos los eventos en un mismo año ficticio y esconden el año de nacimiento real en la descripción como texto, p. ej. «born 1985». Esta opción busca ahí un año plausible y lo usa siempre que encuentra uno; si no, recurre al año de la fecha de inicio.
   - **Tipo de evento** con el que importar: Cumpleaños de forma predeterminada.
3. **Revisión** - todas las entradas, página a página en listas de contactos grandes, con la división propuesta de nombre y apellido (por el último espacio, p. ej. «Anna Maria Miller» → nombre «Anna Maria», apellido «Miller») y el propio cumpleaños, todo ya relleno y editable, más una casilla para dejar fuera las entradas que no quieras. Un campo **Volver a la página anterior** arriba regresa a la página anterior, o al paso de ajustes desde la primera página, sin perder nada de lo introducido. Las etiquetas de los campos de esta página se muestran solo en inglés, sea cual sea tu idioma.

Si el día/mes y el nombre de una entrada coinciden con un evento que ya tienes (del mismo tipo), se marca allí mismo, en el paso de revisión, como posible duplicado y se nombra la entrada existente: deja sin marcar la casilla «crear como entrada nueva» («create as new entry») para actualizar esa entrada existente en lugar de añadir una segunda, o márcala para tener ambas una junto a otra.

Igual que en la importación CSV, si la repites más tarde para el mismo calendario, las entradas que coinciden exactamente (por tipo + día/mes + nombre) se actualizan en lugar de duplicarse, y todo lo que el paso de revisión no haya detectado siempre se puede corregir después con el botón **Configurar** de esa entrada, igual que en cualquier evento añadido manualmente.

## Archivo vCard (.vcf)

Busca la **entrada del concentrador «Ajustes de Annuals»**, haz clic en **Configurar** y elige **«Importar eventos» → «vCard»**: primero se abre una elección entre dos ramas:

- **Importar cumpleaños** - el asistente es idéntico al de la importación ICS: subida, luego ajustes (intercambiar nombre/apellido, elegir el tipo de evento) y después la revisión por páginas con nombre y fecha editables, detección de duplicados, la elección entre «crear como nueva» y «actualizar la existente» y el campo **Volver a la página anterior**. Solo se leen los contactos con un cumpleaños establecido; todo lo demás se omite.
- **Importar otras fechas (aniversarios, ...)** - lee todas las fechas de un contacto *excepto* el cumpleaños: el campo estándar «Aniversario», más cualquier fecha con etiqueta personalizada que tu aplicación de contactos te permita añadir por contacto (p. ej. «Aniversario», «Otro» o una etiqueta escrita a mano). Como no todas son el mismo tipo de evento, no hay un único tipo que elegir al principio: el paso de ajustes solo ofrece el interruptor para intercambiar los nombres, y cada entrada de la revisión tiene su propio selector de tipo de evento, con Aniversario de boda como valor predeterminado para todo lo etiquetado como «Anniversary» y Personalizado para lo demás (la etiqueta detectada se muestra junto a cada entrada, de modo que una suposición errónea es fácil de ver y corregir).

Si repites más tarde cualquiera de las dos ramas con los mismos contactos o fechas, las entradas que coinciden exactamente se actualizan, igual que en la importación ICS/CSV.
