---
title: "Dias da bolsa"
description: "Os dias em que uma bolsa fica fechada ou fecha mais cedo."
---

Uma bolsa não fecha nos feriados de um país, ela tem seu próprio calendário. A New York Stock Exchange negocia no Columbus Day e no Veterans Day, mas fecha na Sexta-feira Santa, e fecha mais cedo - às 13h - no dia seguinte ao Thanksgiving e na véspera de Natal. O Annuals importa esses dias como um tipo de evento próprio, **Bolsa de valores**: eles não são feriados, por isso têm seu próprio calendário (`calendar.annuals_market`), sua própria entrada no filtro de tipos do cartão e sua própria formulação.

![Dias da bolsa no cartão: Nova York fechada no Thanksgiving Day e fechando às 13:00 no dia seguinte e na véspera de Natal, Sydney fechando mais cedo e Londres às 12:30 na véspera de Natal, e o Banco Central Europeu fechado no Natal e no dia de Ano-Novo](../../../assets/docs/annuals-stock-exchange.png)

Escolha **"Importar eventos" → "Bolsas de valores"** e selecione um dos mercados para os quais a biblioteca `holidays` tem um calendário - Nova York, Nasdaq, Chicago, Toronto, Londres, Frankfurt, Zurique, Tóquio, Hong Kong, Sydney e outros, listados por nome com o código do mercado (`New York Stock Exchange (XNYS)`). Quando o mercado oferece uma escolha, a etapa seguinte pergunta quais espécies de dias importar e o idioma dos nomes deles. São oferecidas apenas as espécies das quais o mercado tem dias neste ano - Sydney ainda lista dias sem liquidação, mas não teve nenhum desde 2017, então oferece só *Fechada* e *Pregão reduzido*:

| Espécie | Significado |
|---|---|
| Fechada | O mercado não negocia. |
| Pregão reduzido | O mercado negocia, mas fecha mais cedo - os dados dele dizem quando, por exemplo `Christmas Eve (markets close at 1:00pm)`. |
| Sem liquidação | O mercado negocia, mas nada é liquidado nesse dia (Buenos Aires). |

Um mercado com uma só espécie de dia e um só idioma - o calendário TARGET do Banco Central Europeu - pula essa etapa. A última etapa é a mesma lista dos feriados: todos os dias com a próxima data e uma caixa de seleção para cada um.

Cada dia recebe o nome do que ele é para o mercado - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` quando os dados não trazem horário - no idioma em que o Home Assistant funciona quando o mercado é importado. O feriado em que ele cai é o seu **motivo**, e é isso que o cartão mostra no lugar de um tipo: *Thanksgiving Day*, *Christmas Eve*. Assim, uma linha diz o que acontece mesmo quando o cartão só mostra o nome, e o dia do mercado nunca se lê como o feriado ao lado. O código do mercado fica onde um feriado tem o país (`XNYS`). Os sensores são `sensor.annuals_market_<code>_<reason>` - `name` é o estado, `reason` o feriado, `category` é `public`, `half_day` ou `restricted_settlement`, e `country` contém o código do mercado - e o calendário lista um dia como `New York Stock Exchange closed (Thanksgiving Day)`. **Remover eventos → Bolsas de valores** os remove de novo, um mercado por vez ou todos de uma vez.
