---
title: "Días bursátiles"
description: "Los días en que una bolsa está cerrada o cierra antes."
---

Una bolsa no cierra en los festivos de un país, sino que tiene su propio calendario. La New York Stock Exchange opera en Columbus Day y Veterans Day, pero cierra el Viernes Santo, y cierra antes - a las 13:00 - el día después de Thanksgiving y en Nochebuena. Annuals importa esos días como un tipo de evento propio, **Bolsa**: no son festivos, así que tienen su propio calendario (`calendar.annuals_market`), su propia entrada en el filtro de tipos de la tarjeta y sus propios textos.

![Días bursátiles en la tarjeta: Nueva York cerrada en Thanksgiving Day y con cierre a las 13:00 el día después y en Nochebuena, Sídney con cierre anticipado y Londres a las 12:30 en Nochebuena, y el Banco Central Europeo cerrado en Navidad y en Año Nuevo](../../../assets/docs/annuals-stock-exchange.png)

Elige **«Importar eventos» → «Bolsas»** y selecciona uno de los mercados para los que la biblioteca `holidays` tiene un calendario: Nueva York, Nasdaq, Chicago, Toronto, Londres, Fráncfort, Zúrich, Tokio, Hong Kong, Sídney y más, listados por nombre con su código de mercado (`New York Stock Exchange (XNYS)`). Si el mercado permite elegir, el siguiente paso pregunta qué tipos de días importar y en qué idioma van sus nombres. Solo se ofrecen los tipos de los que el mercado tiene días este año: Sídney sigue teniendo en sus datos días sin liquidación, pero no ha habido ninguno desde 2017, así que solo ofrece *Cerrada* y *Sesión reducida*:

| Tipo | Significado |
|---|---|
| Cerrada | El mercado no opera. |
| Sesión reducida | El mercado opera, pero cierra antes; sus datos dicen cuándo, p. ej. `Christmas Eve (markets close at 1:00pm)`. |
| Sin liquidación | El mercado opera, pero ese día no se liquida nada (Buenos Aires). |

Un mercado con un solo tipo de día y un solo idioma - el calendario TARGET del Banco Central Europeo - se salta ese paso. El último paso es la misma lista que para los festivos: cada día con su próxima fecha y una casilla para cada uno.

Cada día recibe su nombre por lo que significa para el mercado - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` cuando sus datos no dan ninguna hora -, en el idioma en que funciona Home Assistant al importar el mercado. El festivo en el que cae es su **motivo**, y eso es lo que la tarjeta muestra donde va un tipo: *Thanksgiving Day*, *Christmas Eve*. Así, una fila dice lo que pasa incluso cuando la tarjeta solo muestra el nombre, y el día del mercado nunca se lee como el festivo de al lado. El código del mercado está donde un festivo tiene su país (`XNYS`). Los sensores son `sensor.annuals_market_<code>_<reason>` - `name` es el estado, `reason` el festivo, `category` es `public`, `half_day` o `restricted_settlement`, y `country` contiene el código del mercado -, y el calendario muestra un día como `New York Stock Exchange closed (Thanksgiving Day)`. **Eliminar eventos → Bolsas** los vuelve a quitar, un mercado cada vez o todos a la vez.
