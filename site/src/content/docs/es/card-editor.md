---
title: "El editor visual"
description: "Cómo está organizado el editor y por qué solo muestra una parte de sí mismo."
---

![Editor visual de la tarjeta de Annuals](../../../assets/docs/annuals-card-editor.png)

El editor se divide en dos paneles. **Ajustes** contiene lo que muestra la tarjeta: **General** (título, idioma, formato de fecha), **Eventos** (qué tipos incluir, festivos, tareas, calendarios externos) y **Período** (días de antelación, días pasados, el umbral «pronto»). **Disposición** contiene el aspecto: **General** (lista o línea de tiempo, y los filtros de eventos), **Vista de lista** (las columnas de fila, los separadores, las acciones al tocar), **Timeline**, **Diseño** (un bloque por elemento: su color, su fuente, su estilo), **Resaltado** (insignias y los colores por estado) y **Fondo de la tarjeta**.

Son muchos ajustes, y un formulario que los mostrara todos a la vez sería inservible. Por eso el editor muestra solo lo que tu tarjeta puede usar realmente, y nada más. En las pestañas **Diseño** y **Resaltado**, cada bloque se pliega además en una sola línea: la pestaña enumera lo que se puede ajustar y al hacer clic en una línea se abre: en Diseño, el color y la fuente de un elemento, y más abajo en esa misma pestaña, los colores de un tipo de evento o de un calendario incorporado; en Resaltado, el icono y los colores de una insignia o los colores propios de un estado. Al abrir uno se cierra el anterior. Los interruptores que están en esa línea siguen funcionando como interruptores, así que una insignia se sigue activando y colocando desde la línea que la nombra. Un control aparece cuando se cumple una de estas dos cosas:

- **Los datos existen.** Los ajustes de Hora, Ubicación y Descripción esperan a que haya un [calendario externo](../card-settings/#calendarios-externos) incorporado; el filtro y la insignia de tareas esperan a una [lista de tareas pendientes](../card-settings/#tareas); los ajustes de festivos esperan a que los festivos estén entre los tipos de evento seleccionados, y cada tipo de evento tiene su propio bloque solo mientras está seleccionado.
- **La función está activada.** Un campo de color aparece cuando su propio interruptor está activado; el bloque de la Barra de acento aparece cuando esa columna está en la fila; las tres líneas del Bloque de fecha aparecen con la columna Bloque de fecha; todos los ajustes exclusivos de la lista desaparecen en el diseño Timeline, y viceversa; y el panel Timeline entero se reduce a una nota de una línea mientras la tarjeta está en el diseño de lista.

Dos reglas evitan que eso oculte algo que aún necesitas. **Todo lo que has configurado realmente sigue visible**, incluso cuando desaparece su fuente: quita una lista de tareas y los ajustes de tareas que habías puesto siguen ahí, listos para la siguiente. Y un `{placeholder}` dentro de una [columna de texto personalizado](../card-list/#columnas-de-fila) cuenta como uso de ese campo, así que `{name} turns {occurrence}` mantiene las entradas Nombre y Ocurrencia en Diseño.

Cada fila lleva una **«i»** con una frase sobre lo que hace, así que no hay que adivinar nada solo por la etiqueta.

## Dónde encontrar cada cosa

| Dónde en el editor | Explicado en |
| --- | --- |
| Ajustes → **General** | Título de la tarjeta, una sección **Botones** para el [+ y el lápiz y la papelera de la fila](../card-navigation/#añadir-editar-y-eliminar-desde-la-tarjeta), y después **Texto y formato**: la [línea «sin eventos»](../card/), [Formato de fecha](../card-settings/#formato-de-fecha), Idioma y Cuenta atrás |
| Ajustes → **Eventos** | [Festivos de varios lugares](../card-settings/#festivos-de-varios-lugares), [Tareas](../card-settings/#tareas), [Calendarios externos](../card-settings/#calendarios-externos) |
| Ajustes → **Período** | [**Lo pasado desaparece**](../card-settings/#lo-que-ya-ha-pasado), días de antelación, días pasados y el umbral «pronto»: un interruptor y tres campos numéricos sencillos; con la [navegación de calendario](../card-navigation/#navegación-de-calendario) activada, dan forma a la lista con la que se abre la tarjeta, y un período al que se ha pasado los ignora todos menos el umbral |
| Disposición → **General** | El cambio de diseño y los filtros VIP / Important / tareas pendientes |
| Disposición → **Vista de lista** | [Navegación de calendario](../card-navigation/#navegación-de-calendario), [Columnas de fila](../card-list/#columnas-de-fila), [Separadores de día, semana y mes](../card-list/#separadores-de-día-semana-y-mes), [Qué hace un clic o toque en una fila](../card-list/#qué-hace-un-clic-o-toque-en-una-fila), y el pliegue y *Mínima* en [Tamaño de la tarjeta](../card/#tamaño-de-la-tarjeta) |
| Disposición → **Timeline** | [Diseño Timeline](../card-timeline/) |
| Disposición → **Diseño** y **Resaltado** | [Colores de las filas](../card-design/#colores-de-las-filas), [Animaciones de los iconos](../card-design/#animaciones-de-los-iconos) y, a través de ellos, el color y la fuente propios de cada elemento, más un bloque **Botones** para el [tamaño, el icono y el color de los tres botones](../card-navigation/#añadir-editar-y-eliminar-desde-la-tarjeta) |
| Disposición → **Fondo de la tarjeta** | Un color, una imagen, su ajuste de tamaño y su opacidad, todo tras un solo interruptor |
