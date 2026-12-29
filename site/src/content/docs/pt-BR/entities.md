---
title: "Entidades"
description: "O sensor de cada evento, os calendários e todos os seus atributos."
---

Cada evento que você adiciona é uma entrada de configuração própria, com o título `<Type>: <Name>` (por exemplo, "Aniversário: Anna"), para que a página da integração agrupe e pesquise por tipo. A única **entrada do hub "Configurações do Annuals"**, criada na configuração inicial, é dona dos calendários compartilhados por tipo (e de futuras entidades que abranjam vários eventos). Ela não tem campos de evento próprios além das ferramentas listadas em [Configurações do Annuals](../settings/); não a exclua manualmente, a menos que esteja removendo a integração inteira.

| Entidade | Descrição |
|---|---|
| `sensor.annuals_<type>_<name>` | Um por evento. O estado é o número de dias até a próxima ocorrência (negativo em um evento único [mantido depois da data](../one-time/#manter-um-evento-depois-da-data)); o nome de exibição é o nome do evento traduzido e precedido do tipo (por exemplo, "Aniversário Anna"). O `<type>` no entity_id evita que dois eventos com o mesmo nome (por exemplo, um aniversário e um aniversário de casamento) colidam, e vale para todos os tipos, inclusive "Personalizado". |
| `calendar.annuals_<type>` | Um por *tipo* de evento (onze ao todo, com Feriado e Bolsa de valores), com o nome no plural (por exemplo, "Aniversários"), que reúne todos os eventos desse tipo de todas as suas entradas - abra-o no dashboard Calendário já incluído. |

Atributos do sensor de cada evento:

| Atributo | Descrição |
|---|---|
| `state` | Dias até a próxima ocorrência. |
| `type` | Um destes: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (veja [Dias da bolsa](../stock-exchange/)). |
| `type_label` | O tipo acima, traduzido para o idioma de servidor configurado no Home Assistant (por exemplo, "Birthday"/"Geburtstag") - prático para montar frases sem fixar seus próprios rótulos por tipo. |
| `name` | O nome simples como foi informado (por exemplo, "Anna"), sem o prefixo do tipo embutido no nome de exibição da entidade - prático para montar frases em um dashboard. |
| `last_name` | O campo **Sobrenome** como foi informado, ou um texto vazio se não definido. Sempre um texto vazio em eventos `holiday`. |
| `full_name` | `name` + `last_name` (por exemplo, "Anna Miller"), ou só `name` se nenhum sobrenome foi definido. Sempre igual a `name` em eventos `holiday`. |
| `next_date` | Data (formato ISO) da próxima ocorrência - em eventos `one_time`, sua data fixa, que não se repete, prática para montar uma contagem regressiva. |
| `previous_date` | Apenas eventos `holiday` e `market` - data (formato ISO) da última ocorrência antes de hoje, `null` antes da primeira. É a partir dela que a janela **Dias no passado** do cartão conta para trás, já que um feriado móvel não caiu, um ano atrás, no dia deste ano. |
| `occurrence_number` | Qual ocorrência será a próxima data (por exemplo, `30` para um 30º aniversário) - `null` quando nenhum ano foi informado. Sempre `null` em eventos `holiday` e `one_time`, já que nenhum dos dois se repete de um modo a que um "número da ocorrência" se aplique. |
| `reminder_message` | Uma frase de contagem regressiva pronta e traduzida para `state`, por exemplo "em 7 dias", "Amanhã" ou "Hoje" - no mesmo idioma de `type_label`. |
| `day`, `month`, `year` | A data do evento como foi informada (`year` é `null` quando desconhecido - sempre definido em eventos `one_time`, veja [Adicionar um evento](../events/)). Não se aplica a eventos `holiday` - veja `next_date`, já que a data de um feriado muda de ano para ano. Em um evento `custom` com regra de repetição, `day` é a data à qual ele voltaria, não aquela em que está - `next_date` é onde ele realmente cai. |
| `weekday`, `nth` | Apenas eventos `custom` com regra de repetição (veja [Datas que são uma regra, não um dia](../events/#datas-que-são-uma-regra-não-um-dia)) - `weekday` vai de `0` para segunda-feira a `6` para domingo, `nth` vai de `1` a `4` ou é `-1` para a última do mês. Ambos ausentes em todo evento sem regra, de modo que a simples presença deles significa "esta data é uma regra". |
| `interval`, `interval_unit` | Apenas eventos `custom` com intervalo de repetição (veja [Datas que se repetem a cada poucos meses ou anos](../events/#datas-que-se-repetem-a-cada-poucos-meses-ou-anos)) - o número e `months` ou `years`. `occurrence_number` conta então passos a partir da data gravada. |
| `person`, `entity_picture` | Apenas eventos com uma **Pessoa** definida - o ID da entidade `person.*` e a foto dessa pessoa como imagem do próprio sensor. |
| `time`, `end_time` | Apenas eventos `one_time` com horário - `HH:MM`, veja [Um horário](../one-time/#um-horário). |
| `todo` | `true` se uma tarefa ainda em aberto de uma das listas de tarefas escolhidas em [Configurações de Annual](../settings/#configurações-de-annual-marcos-automáticos) está associada a este evento no momento, `false` caso contrário (e sempre `false` enquanto nenhuma lista estiver escolhida). |
| `vip` | `true` se a marca **VIP Annual** está definida neste evento, `false` caso contrário. |
| `deceased` | `true` em um aniversário, dia do nome, aniversário de animal de estimação ou aniversário de casamento marcado como **Falecido(a)**, `false` em todo o resto - veja [Dias de pessoas falecidas](../special-days/#dias-de-pessoas-falecidas). O `reminder_message` dele diz então *Teria sido hoje*. |
| `important` | `true` se o número da próxima ocorrência corresponde a um dos marcos desse tipo em [Configurações de Annual](../settings/#configurações-de-annual-marcos-automáticos), `false` caso contrário (sempre `false` quando nenhum ano foi informado, já que não há número de ocorrência a verificar - sempre `false` em eventos `one_time` pelo mesmo motivo). |
| `category`, `country`, `subdivision`, `holiday_key` | Apenas eventos `holiday` e `market` - a categoria do feriado importado (veja [Importar feriados](../holidays/)), o código do país (um código de mercado como `XNYS` em um evento `market`), o código da subdivisão (vazio se nenhuma foi escolhida) e sua chave de identidade estável (por exemplo, "New Year's Day"), usada para associá-lo ao seu correspondente real/observado. `null`/ausente em todos os outros tipos. |
| `observed` | Apenas eventos `holiday` - `true` se esta entidade acompanha a data observada na prática (deslocada do fim de semana) em vez da data literal, veja [Importar feriados](../holidays/). `false`/ausente em todos os outros tipos. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Apenas eventos únicos de vários dias (veja [Eventos que duram vários dias](../one-time/#eventos-que-duram-vários-dias)) - o último dia como data ISO, a contagem regressiva até ele, quantos dias o evento abrange, se está acontecendo agora e a frase traduzida da contagem regressiva para o fim. Todos ausentes em eventos de um só dia e em todos os outros tipos. |
| `days_since` | Apenas eventos únicos [mantidos depois da data](../one-time/#manter-um-evento-depois-da-data), e só depois que terminam - os dias desde o último dia do evento. Ausente em todos os outros casos. |
| `break_part` | Apenas eventos `holiday` - que parte de um período de vários dias esta entidade é: `start`, `end` ou `day` (veja [Férias escolares](../holidays/#férias-escolares-e-outros-períodos-de-vários-dias)). `null` em feriados de um só dia e em todos os outros tipos, e é isso que permite a um filtro por ele deixá-los em paz. |

Atributos de cada calendário por tipo (atributos padrão de entidades de calendário do Home Assistant, que refletem o evento atual ou o próximo desse tipo):

| Atributo | Descrição |
|---|---|
| `state` | `on` quando hoje cai dentro de um dos eventos desse tipo (o dia todo ou, em um evento único com [horário](../one-time/#um-horário), durante as horas dele), `off` caso contrário. |
| `message` | O resumo do evento mostrado no calendário, por exemplo "Anna - Aniversário (26)" (só o nome em eventos Personalizado e Evento único, já que repetir o tipo ou um número de ocorrência sempre `null` seria redundante). |
| `all_day` | `true`, exceto em um evento único com horário. |
| `start_time`, `end_time` | A data do evento, no formato `YYYY-MM-DD HH:MM:SS` (início à meia-noite, fim na meia-noite seguinte - ou os horários próprios em um evento único com horário). |
| `location`, `description` | Sempre vazios - não são preenchidos no momento. |
