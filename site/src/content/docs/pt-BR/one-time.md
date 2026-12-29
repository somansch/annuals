---
title: "Eventos únicos"
description: "Uma contagem regressiva para uma única data: por vários dias, com horário e nos cartões do próprio Home Assistant."
---

Um evento único é uma única data que não volta: uma viagem reservada, um compromisso, uma entrega. Ele precisa de um ano, não tem número de ocorrência e é excluído na meia-noite depois que termina - a menos que você o [mantenha](#manter-um-evento-depois-da-data).

## Eventos que duram vários dias

Um evento único pode ter uma **Data de término** - é ela que transforma uma única data em uma viagem de férias, uma conferência ou uma internação. Deixe-a vazia e nada muda; preencha-a e o evento vai da data de início até esse dia, inclusive. A captura de tela em [Férias escolares e outros períodos de vários dias](../holidays/#férias-escolares-e-outros-períodos-de-vários-dias) mostra um: uma viagem listada com seu início e seu fim, ao lado de um evento único simples, de um só dia, que não recebe sufixo nenhum.

O que muda quando há uma:

- A contagem regressiva continua indo até o **início** e depois **permanece em 0** durante todo o tempo em que o evento acontece, em vez de ficar negativa. `in_progress` distingue os dois casos.
- Surgem atributos extras: `end_date`, `days_until_end`, `duration_days`, `in_progress` e `reminder_message_end` (a frase traduzida da contagem regressiva para o *fim*, por exemplo "em 3 dias"). Eles não existem em eventos de um só dia, então quem os lê pode usar a presença deles como "este dura vários dias".
- O evento é **removido depois do último dia**, não depois do primeiro - duas semanas de férias ficam no dashboard durante as duas semanas inteiras.
- Na **entidade de calendário**, é um único evento de dia inteiro que cobre todo o período, em vez de um só dia no início.
- O **[cartão de dashboard](../card/)** pode listá-lo com o primeiro dia, o último dia, os dois ou uma linha por dia - Eventos → *Eventos de vários dias*. A mesma configuração vale para uma entrada de vários dias de um [calendário incorporado](../card-settings/#calendários-externos), por isso ela é mostrada sempre que uma das duas fontes possa produzir uma. Cada linha diz que parte é - `Vacation (start)`, `(end)`, `(day 3)`, no idioma em que o cartão é lido - para que não possa ser confundida com uma linha comum de um só dia. Cada linha conta a partir do dia a que se refere, e assim cada uma está sujeita às configurações de eventos passados do próprio cartão: no quinto dia de uma quinzena, a lista por dia começa no quinto dia, e a linha do *primeiro dia* já saiu, a menos que o cartão mostre eventos passados. Um cartão definido como *Apenas o primeiro dia* deixa, portanto, de listar uma viagem depois que ela começa - *Primeiro e último dia* a mantém por meio da linha do fim, *Todos os dias* por meio do dia em que ela está.
- O **[blueprint de lembretes](../blueprint/)** pode contar até o início, até o fim ou os dois, cada um com os mesmos limites de "dias antes" - Eventos de vários dias (Multi-day events) → *Lembrar sobre* (*Remind about*). Com o acompanhamento de tarefas ativado, a partida e a volta se tornam duas tarefas separadas, em vez de uma só que qualquer das duas possa concluir.

A coluna **end_date** também vai junto no [CSV de eventos](../export/), como data ISO `YYYY-MM-DD`. Um CSV gravado antes de isso existir é importado sem mudanças.

## Um horário

Um evento único pode receber uma **Hora** - o show às 20:00, o voo às 06:15 - e, se quiser, uma **Hora de término**. A contagem regressiva não muda: o sensor continua contando dias, e `in 5 days` continua sendo `in 5 days`. O que muda são os lugares em que o evento tem um horário a mostrar:

- A **entidade de calendário** o lista como entrada com horário em vez de dia inteiro, da hora de início à hora de término - ou com uma hora de duração quando nenhum fim foi informado, que é o que todo aplicativo de calendário supõe para um compromisso. Em um [evento de vários dias](#eventos-que-duram-vários-dias), a hora de início fica no primeiro dia e a de término no último; sem hora de término, ele vai até o fim desse último dia.
- O **[cartão de dashboard](../card/)** o mostra como mostra o horário de um [calendário incorporado](../card-settings/#calendários-externos): *20:00–22:30* na célula Tipo quando **Horário** está ativado em [Colunas da linha](../card-list/#colunas-da-linha), e no marcador `{time}`. Dentro de um dia, os eventos com horário são ordenados pelo horário, depois dos de dia inteiro.
- O sensor traz `time` e `end_time` como atributos, e o [CSV](../import-csv/) como duas colunas com os mesmos nomes.

Uma hora de término precisa de uma hora de início e, em um evento de um só dia, tem de ser depois dela; em um de vários dias ela fica no último dia, então qualquer hora desse dia serve.

## Manter um evento depois da data

Ative **Manter depois da data** e o evento não é excluído quando termina. Ele passa então a contar no outro sentido: os dias desde então. É disso que um cartão de "dias desde" precisa - o dia em que você se mudou, o dia em que parou de fumar.

![Os dois campos no formulário de um evento único: o interruptor Manter depois da data e Dias para manter](../../../assets/docs/one-time-keep-event.png)

- **Dias para manter** diz por quanto tempo ele fica: o evento é excluído esse número de dias depois que termina. Vazio, ele fica até você mesmo excluí-lo. O número só é usado enquanto o interruptor está ativado.
- O sensor continua contando depois do zero: `-1` no dia seguinte, `-2` no dia depois desse. O mesmo número sem o sinal de menos é o atributo `days_since`, que só existe depois que o evento termina. `reminder_message` diz "Ontem" e "12 dias atrás".
- Um [evento de vários dias](#eventos-que-duram-vários-dias) conta a partir do seu **último** dia, e os dias para manter também contam a partir dele.
- O **[cartão de dashboard](../card/)** o lista como evento passado - *12 dias atrás* - enquanto ele for mantido, seja qual for o valor de *Dias no passado* do próprio cartão. Um evento de vários dias é então uma só linha, no seu último dia.
- A **entidade de calendário** o mantém na sua data, como qualquer entrada passada.
- O **[blueprint de lembretes](../blueprint/)** não lembra dele: os "dias antes" do blueprint nunca correspondem a uma contagem negativa.
- O [CSV](../import-csv/) traz os dois como as colunas `keep_after` e `keep_days`.

![O cartão listando quatro eventos únicos mantidos como linhas passadas, de ontem a 3 anos atrás, acima dos eventos que ainda estão por vir](../../../assets/docs/one-time-keep-event-card.png)

O evento pode estar no passado quando você o cria. Um cartão Markdown que conta a partir dele:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Nos cartões do próprio Home Assistant

![Um emblema, um cartão Bloco e um cartão Markdown mostrando a contagem regressiva do mesmo evento único](../../../assets/docs/one-time-examples.png)

O sensor de um evento único (`state` = dias restantes, mais os atributos `full_name` e `next_date`) funciona com os cartões que já vêm no Home Assistant - sem precisar de um cartão personalizado. Três formas de mostrá-lo, da menor à mais flexível:

- **Emblema** (no topo de uma visualização ou em um cartão Cabeçalho) - **Configurações** (ícone de lápis) → **Adicionar emblema** → escolha o sensor do evento. Mostra o ícone, o nome e "X dias" em uma pequena pílula.
- **Cartão Bloco** - adicione um cartão, escolha o sensor; o cartão Bloco sugerido mostra o mesmo como um pequeno cartão independente.
- **Cartão Markdown** - para uma frase completa que se adapta conforme a contagem chega a zero (por exemplo, "Ainda faltam 3 dias" → "Começa amanhã!" → "O dia chegou! 🎉"):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Troque `sensor.annuals_one_time_vacation` pelo ID de entidade do seu próprio evento único para reutilizar qualquer um destes exemplos como está.
