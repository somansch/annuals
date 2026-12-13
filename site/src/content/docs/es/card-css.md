---
title: "Variables CSS"
description: "Dar estilo a todas las tarjetas de Annuals a la vez."
---

Cada color, tamaño de fuente y estilo de fuente que se puede ajustar en el editor de la tarjeta es también una propiedad CSS personalizada, con una cadena de valores de respaldo que termina en las variables de tema del propio Home Assistant. Por tanto:

- Si dejas un campo **vacío** en el editor de la tarjeta, hereda de tu **tema** (o de cualquier CSS personalizado) en lugar de un valor fijo.
- Si lo pones en el editor, sustituye al tema en esa tarjeta concreta, como cualquier otro ajuste propio de una tarjeta.

Para dar estilo a todas las tarjetas de Annuals a la vez, pon estas variables en los `styles` de un tema, o de forma global mediante `card-mod`/CSS personalizado dirigido a `annuals-card`.

**Nombres.** Cada variable tiene la forma `--annuals-<scope>-<element>-<property>`:

| Parte | Valores |
| --- | --- |
| **scope** | `card` (la tarjeta en su conjunto), `row` (todo lo que hay en una fila de la lista), `timeline` (los elementos propios del diseño Timeline), `status` (los cuatro colores que comparten los dos diseños) |
| **element** | el nombre del propio campo, escrito completo: `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referencia

Cuando una fila reúne las propiedades de una fuente (`-size` / `-weight` / …), cada una es una variable propia, p. ej. `--annuals-row-name-size` y `--annuals-row-name-weight`.

La columna **Desde** se lee así: **3.0.0** - este mismo nombre funciona desde 3.0.0; **3.0.0 · renombrada** - la variable existía entonces con otro nombre, consulta las tablas de [Si vienes de 3.0.0](#si-vienes-de-300); **3.1.0** - nueva, antes no había nada que ajustar. Una fila que muestra dos versiones tiene dos mitades que llegaron en momentos distintos, y las filas de las insignias son las que hay que leer con atención.

### Tarjeta

| Variable | Afecta a | Valor de respaldo | Desde |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Color del texto del título de la tarjeta | hereda | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Fuente del título de la tarjeta | `1.2em` / normal | 3.0.0 · renombrada |
| `--annuals-card-no-events-color` | La [línea «sin eventos»](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La fuente de esa línea | hereda / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Fondo de la tarjeta | transparente / ninguno | 3.0.0 · renombrada |
| `--annuals-card-nav-label-color` | El período en la barra de [navegación de calendario](../card-navigation/#navegación-de-calendario) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La fuente de ese período | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Las flechas, los botones de modo y el botón de calendario de la barra | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Altura, y ancho mínimo, de cada botón de la barra | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La letra de los botones Día, Semana, Mes y Año | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | El modo seleccionado, y el botón de calendario mientras su selector tiene el foco | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | El **+** junto al título y el lápiz y la papelera de una fila ([Añadir, editar y eliminar desde la tarjeta](../card-navigation/#añadir-editar-y-eliminar-desde-la-tarjeta)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Los mismos tres mientras el puntero está encima o el teclado está en ellos | `--primary-color`, `--error-color` para la papelera | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | El ancho y el alto de esos tres; el símbolo los sigue | `28px` para el **+**, `26px` para los dos de una fila (`22px` en compacta o mínima, `18px` en la lista de la Timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | El [campo de búsqueda](../card-navigation/#campo-de-búsqueda) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Estado: compartido por los dos diseños

| Variable | Afecta a | Valor de respaldo | Desde |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Eventos sin un estado especial | `--primary-text-color` | 3.0.0 · renombrada |
| `--annuals-status-today-color` | Eventos de hoy | `--error-color` | 3.0.0 · renombrada |
| `--annuals-status-soon-color` | Eventos dentro del umbral «pronto» | `--warning-color` | 3.0.0 · renombrada |
| `--annuals-status-past-color` | Eventos pasados | `--secondary-text-color` | 3.1.0 |

### Fila: el diseño Lista

| Variable | Afecta a | Valor de respaldo | Desde |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Un color fijo para todos los iconos de fila | el color de estado propio de la fila | 3.1.0 |
| `--annuals-row-name-color` + fuente | [Columna Nombre](../card-list/#columnas-de-fila) | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-last-name-color` + fuente | Columna Apellido | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-full-name-color` + fuente | Columna Nombre completo | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-type-color` + fuente | Columna Tipo | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + fuentes | Las dos líneas dentro de **Nombre + tipo** | hereda / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + fuentes | Las dos líneas dentro de **Nombre completo + tipo** | hereda / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + fuente | Insignia de ocurrencia, texto y píldora | hereda / `rgba(128, 128, 128, 0.25)` | 3.0.0 · renombrada |
| `--annuals-row-when-color` + fuente | Columna Cuenta atrás | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-date-color` + fuente | [Columna Fecha](../card-settings/#formato-de-fecha) | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-custom-text-color` + fuente | [Columna de texto personalizado](../card-list/#columnas-de-fila) | hereda / normal | 3.0.0 · renombrada |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + fuentes | Las tres líneas del [Bloque de fecha](../card-list/#columnas-de-fila) | color de texto secundario / principal / secundario | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | La columna [Barra de acento](../card-list/#columnas-de-fila) | el color propio de la fila / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + fuente | Valor de respaldo común para los campos propios de un [evento de un calendario externo](../card-settings/#calendarios-externos) | `--secondary-text-color` | 3.0.0 · renombrada |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + fuentes | Esos tres campos, cada uno por separado | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Tinte de la fila por estado | `--secondary-text-color` / el color de estado correspondiente | 3.0.0 · renombrada |
| `--annuals-row-vip-badge-color` / `-background-color` | Insignia VIP: la estrella y el disco de detrás | blanco / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Insignia Important: símbolo y disco | blanco / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Chincheta de [tarea](../card-settings/#tareas): símbolo y disco | `--error-color` / transparente | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | La línea del [separador de día](../card-list/#separadores-de-día-semana-y-mes) | `--primary-text-color` / `1px` / punteada | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Las mismas tres, por nivel | discontinua / sólida | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + fuente | La [etiqueta](../card-list/#separadores-de-día-semana-y-mes) de esa línea y su placa | `--primary-text-color` / el fondo de la tarjeta / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Lo mismo, por nivel | como arriba | 3.1.0 |

Otras tres las escribe la tarjeta en cada fila en lugar de leerlas de un tema, y solo figuran aquí para que una regla de `card-mod` pueda leerlas: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` y `--annuals-row-resolved-text-color` contienen lo que resultó realmente para esa fila después de [toda la cadena](../card-design/#colores-de-las-filas). Ponerlas desde un tema no tiene ningún efecto.

### Timeline

| Variable | Afecta a | Valor de respaldo | Desde |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + fuente | Frase del encabezado | hereda / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + fuente | La descripción emergente de un punto | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + fuente | La lista Detalles desplegable | hereda / normal | 3.0.0 |
| `--annuals-timeline-button-color` + fuente | Botón Detalles / Más | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | El eje horizontal | `--divider-color` / `4px` / sólida | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | El divisor vertical entre pasado y futuro | `--divider-color` / `4px` / sólida | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Estrella VIP / símbolo Important / chincheta de [tarea](../card-settings/#tareas), en los puntos, en el encabezado y en la lista Detalles | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · renombrada |

## Si vienes de 3.0.0

Todas las variables han pasado al esquema de nombres, así que en un tema escrito para 3.0.0 hay que actualizar los nombres de Annuals. Nada de la configuración propia de una tarjeta ha cambiado y ninguna tarjeta se ve distinta: solo cambian los nombres a los que apunta un tema o una regla de `card-mod`. Esta es la situación:

| | |
| --- | --- |
| **83 nombres no cambian** | todos los `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, más `--annuals-card-title-color` y las cuatro variables de texto y de línea de la Timeline. No hay nada que hacer. |
| **40 nombres han cambiado** | enumerados más abajo. |
| **125 nombres son nuevos** | marcados con *3.1.0* en la [referencia](#referencia). |

> **Dos de ellas han cambiado de significado, no solo de escritura.** En 3.0.0, `--annuals-vip-badge-color` y `--annuals-important-badge-color` pintaban el **disco** de detrás de la insignia, y el símbolo que llevaba encima era siempre blanco. En 3.1.0 las dos mitades están separadas, y el nombre sin `background` es el **símbolo**. Por eso estas dos tienen que pasar a ser `--annuals-row-vip-badge-background-color` y `--annuals-row-important-badge-background-color`; fíjate en el **background** del medio. Si solo añadieras el ámbito `row`, colorearías la otra mitad sin darte cuenta. La insignia de tareas no se ve afectada: su `-color` siempre ha significado el símbolo, y así sigue.

**Los 40 cambios de nombre**

**Los colores de estado reciben el ámbito `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**El título y el fondo de la propia tarjeta reciben el ámbito `card`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Los campos de la fila reciben el ámbito `row`, que sus propiedades de fuente ya tenían**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**Las insignias de la Timeline ponen el diseño delante, como todas las demás variables timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Las dos mitades de una insignia se llaman ahora según lo que pintan**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
