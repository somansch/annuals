---
title: "Colores y animaciones"
description: "Colores por elemento, tipo de evento y estado, y animaciones de los iconos."
---

## Colores de las filas

De fábrica, el color de una fila dice lo cerca que está su evento: las filas normales toman el color **Acento**, las de hoy **Hoy** y las de los próximos días **Pronto**. Todo lo que sigue es una cadena en la que cada paso sustituye al anterior, así que puedes llegar hasta donde quieras y parar ahí:

1. **Los valores predeterminados de la propia tarjeta** - con lo que se dibuja una tarjeta sin tocar.
2. **Diseño** - el color de cada elemento de una fila (Disposición → Diseño): el bloque Icono, la Barra de acento, el nombre, el tipo, la cuenta atrás, etc. Puesto aquí, se aplica a todas las filas.
3. **Tipos de evento** - activa **Diseñar las filas por tipo de evento** (Disposición → Diseño) y cada tipo sustituye a Diseño en sus propias filas.
4. **Estado del evento** - los bloques **Eventos pasados**, **Hoy** y **Pronto** (Disposición → Resaltado) sustituyen a ambos en las filas que están en ese estado.

**Diseñar las filas por tipo de evento** da a cada tipo de evento - y a cada [calendario incorporado](../card-settings/#calendarios-externos), que pertenece a su calendario y no a un tipo compartido - un bloque propio, plegado en la línea que lo nombra. En el diseño Lista, cada bloque lleva cuatro ajustes, cada uno tras su propio interruptor - **Icono**, **Barra de acento** y **Fila completa**, que encabezan el bloque, cada uno con una **i** que dice qué colorea y cada uno con su propia fila de color justo debajo -, de modo que el bloque es tan corto como lo que realmente usas:

| Ajuste | Colorea |
| --- | --- |
| **Color de toda la fila** | el texto de la fila, su icono y su barra de acento a la vez |
| **Color de la barra de acento** | solo la columna [Barra de acento](../card-list/#columnas-de-fila); aparece mientras esa columna está en uso |
| **Color del icono** | solo el icono inicial de la fila |
| **Animación del icono** | los iconos de ese tipo: Pulso, Rebote, Vibración, Giro o Parpadeo |

El diseño Timeline no tiene fila que teñir ni barra que colorear, así que sus bloques llevan **Color del texto de la entrada** (la frase del encabezado y la línea del evento en la lista Detalles), **Color del icono** (el punto y los símbolos del encabezado y de la lista Detalles) y la misma **Animación del icono**.

Cada campo de color está vacío de forma predeterminada, lo que significa «el color propio de este tipo» - el mismo con el que la Timeline dibuja sus puntos -, y la muestra de cada campo anticipa ese color, de modo que una fila sin tocar ya enseña cómo se dibujará. Cada calendario incorporado empieza con el color que el propio Home Assistant guarda para esa entidad de calendario, así que dos calendarios se distinguen antes de configurar nada.

**Estado del evento** (Disposición → Resaltado) tiene la última palabra. Tres bloques - **Eventos pasados**, **Hoy**, **Pronto** -, cada uno con un **Color de fondo** (un tinte en toda la fila), un **Color de todo el texto**, un **Color de la barra de acento**, un **Color del icono** y una **Animación del icono**. Cada uno de los cuatro últimos lleva un simple interruptor: desactivado, el ajuste se pliega y la fila toma lo que se aplicaba antes: el color del tipo de evento donde *Diseñar las filas por tipo de evento* está activado, el valor predeterminado de Diseño donde no. Hoy y Pronto empiezan con sus colores sustituidos, que es lo que los hace resaltar; Eventos pasados no sustituye nada, y ningún estado empieza con una animación, ya que todas las animaciones empiezan en *Ninguna* y un campo abierto que no cambia nada es solo una fila que estorba. La Timeline tiene los mismos bloques, sin *Color de fondo* ni *Color de la barra de acento*, porque no tiene ninguna de las dos cosas.

## Animaciones de los iconos

Un icono puede llevar una animación en bucle - **Pulso**, **Rebote**, **Vibración**, **Giro** o **Parpadeo** - y sigue la misma cadena que los colores, así que puedes poner una para toda la tarjeta y sustituirla donde importe:

1. **Disposición → Diseño → Icono → Animación** pone una animación para todos los iconos de la tarjeta.
2. Cada **tipo de evento** puede sustituirla en su propia fila *Animación del icono*, en [Diseñar las filas por tipo de evento](#colores-de-las-filas), y también cada [calendario incorporado](../card-settings/#calendarios-externos), en la misma fila.
3. Cada **estado del evento** puede sustituir ambas en su propia fila *Animación del icono*, en Disposición → Resaltado.

Las tres se aplican por igual en los diseños Lista y Timeline. Cada paso empieza en *Ninguna*, así que nada se anima hasta que lo pides: práctico para que los eventos de hoy o los próximos resalten de un vistazo:

![Animación de pulso del icono en un próximo festivo](/annuals/docs/holiday_small_animated.gif)

## Ejemplo

Todo lo que dibuja la tarjeta se puede ajustar en su editor, elemento por elemento: los colores del nombre, el tipo, la insignia, la fecha y el icono de una fila, sus tamaños de fuente y sus estilos negrita/cursiva/subrayado/mayúsculas, los tintes para pasado, hoy y pronto, el fondo de la propia tarjeta, de qué columnas se compone una fila y en qué orden, y lo mismo otra vez para la Timeline, la Agenda y la línea mínima. Sin YAML, sin card-mod, sin CSS, y lo que una tarjeta no ajusta sigue tu tema de Home Assistant, así que una tarjeta sin tocar encaja por sí sola.

![Cinco lecturas con el estilo rehecho por completo en el editor - una lista, una agenda, una fila mínima, una Timeline y una línea compacta, cada una con sus propios colores, fuentes, insignias y resaltados - con los iconos de los eventos animados](/annuals/docs/annuals-card-presets-custom.gif)

Cinco lecturas, los mismos eventos, nada en común salvo los datos. Para vestir un panel entero de una vez en lugar de tarjeta por tarjeta, cada uno de esos ajustes es también una [variable CSS](../card-css/).
