---
title: "O que o cartão mostra"
description: "Formato de data, contagem regressiva, feriados de vários lugares, tarefas e calendários externos."
---

## Formato de data

**Formato de data** (Configurações → Geral) decide como a [coluna Data](../card-list/#colunas-da-linha) escreve a data de um evento. Oito opções, cada uma listada na lista suspensa como uma data de verdade em vez de um nome, para que você escolha olhando o resultado:

| Opção | en-US | de |
|---|---|---|
| Curto (padrão) | Aug 11 | 11. Aug. |
| Curto, com ano quando necessário | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Curto com dia da semana | Wed, Aug 11 | Mi., 11. Aug. |
| Numérico | 8/11 | 11.8. |
| Numérico com ano | 8/11/2027 | 11.8.2027 |
| Longo | August 11, 2027 | 11. August 2027 |
| Só o dia da semana | Wednesday | Mittwoch |
| Completo | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

A ordem de dia e mês, os separadores e a grafia dos meses vêm dos dados regionais do próprio navegador, então cada um dos 18 idiomas tem suas próprias convenções sem que você configure nada. A segunda opção só acrescenta o ano em datas fora do ano atual - prático em um cartão de eventos que se repetem todo ano, em que o ano é ruído até a única entrada em que não é (um [evento único](../one-time/#nos-cartões-do-próprio-home-assistant) daqui a dois anos, ou um evento que acabou de passar da virada do ano).

A mesma configuração controla o marcador `{date}` em [colunas de Texto personalizado](../card-list/#colunas-da-linha) e **Mostrar data** do [layout Timeline](../card-timeline/), então um cartão se lê de forma uniforme. A data completa revelada ao tocar em uma contagem regressiva fica de fora de propósito: a função dela é escrever o dia sem ambiguidade, seja qual for o formato das colunas.

**Escrever "Hoje"** (logo abaixo) controla se a coluna Data escreve "Hoje" em vez da data no próprio dia de um evento. Ativado por padrão; desative-o para um cartão que deva se ler como uma simples lista de datas.

## Contagem regressiva em semanas e meses

**Contagem regressiva** (Configurações → Geral) decide como uma distância em dias é escrita. **Semanas, meses e anos**, o padrão, mantém os dias para tudo o que está a menos de duas semanas - *hoje*, *amanhã*, *em 9 dias* - e, a partir daí, arredonda para a unidade que se lê naturalmente: *em 2 semanas* com 14 dias, *em 8 semanas* com 55, *em 2 meses* com 60, *em 2 anos* com 730. **Dias** é *em 47 dias* e *há 120 dias* sempre, que é o que todo cartão dizia antes de esta configuração existir. A formulação é a do próprio navegador para o idioma do cartão, então *za 3 tygodnie* conta as semanas como o polonês faz, sem que o cartão precise saber como. Vale em todo lugar em que o cartão conta: na coluna Contagem regressiva, no marcador `{when}` e na frase da [Timeline](../card-timeline/).

## Feriados de vários lugares

Quando um cartão tem feriados de mais de um país ou região, três configurações na aba Configurações → Eventos decidem como isso se lê.

**Mesclar feriados compartilhados por vários países** reúne um feriado observado em vários lugares em uma só linha, listando os lugares depois do nome. **Formato de região** escreve uma região como `US (California)` em vez de `US (CA)`; o país continua sendo um código nos dois casos.

![Feriados de cinco estados dos EUA em um cartão, com os feriados compartilhados mesclados em uma só linha](../../../assets/docs/annuals-card-holiday-joined-2.png)

Feriados nacionais mostram só o país (`US`), porque é ali que eles valem; uma linha mesclada lista cada lugar de onde veio (`US (Hawaii) · US (Illinois)`).

**Países e regiões** limita o cartão a uma parte do que você importou. Todos selecionados significa sem filtro, então um país importado mais tarde aparece sem que você precise voltar à configuração. Observe que os feriados nacionais não têm região, então selecionar apenas `US (California)` mostra os feriados próprios da Califórnia sem os federais - acrescente `US` para trazê-los de volta.

### Quando a mesclagem não acontece

A mesclagem compara o **nome**, então dois lugares que chamam o mesmo dia de coisas diferentes ficam separados - `Day After Thanksgiving` e `Friday After Thanksgiving` na captura de tela acima são a mesma sexta-feira. É para isso que servem os [Nomes de feriados](../holidays/#nomes-de-feriados-no-seu-idioma): renomeie um para coincidir com o outro, e a próxima renderização os mescla.

Entre países, este é o caso normal e não a exceção, porque a biblioteca `holidays` traz os nomes de cada país nos idiomas do próprio país - e não há motivo para que um calendário espanhol ou francês também seja traduzido para o alemão. Importe o 15 de agosto da Baviera, do Sarre, da Espanha, da França e da Itália e você recebe `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` e `Ferragosto`: um feriado, cinco entradas, quatro nomes diferentes, então só as duas alemãs se mesclam.

Dê uma vez aos três não alemães o nome alemão, e o conjunto inteiro se reúne em uma só linha:

![Um feriado observado em cinco lugares de quatro países, mesclado em uma só linha](../../../assets/docs/annuals-card-holiday-joined.png)

O mesmo truque resolve um país cujo idioma a biblioteca não cobre: seja qual for o nome com que foi importado, você pode lhe dar um nome em cada um dos 18 idiomas, e o cartão usa aquele que corresponde à própria configuração Idioma.

## Tarefas

Configurações → Eventos → **Tarefas** aponta o cartão para uma ou mais das suas listas `todo.*` existentes. Todo evento que ainda tem uma tarefa em aberto em uma delas recebe um pequeno emblema de alfinete no ícone - um lembrete de que ainda falta fazer algo a respeito, bem onde você já está olhando:

![Emblemas de alfinete de tarefas nos layouts em lista e Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

Nada precisa ser vinculado manualmente. O próprio cartão descobre qual tarefa pertence a qual evento:

- **Primeiro a data de vencimento**, sempre. Uma tarefa sem data de vencimento, ou com vencimento em um dia diferente do evento, nunca é associada - não importa o que diga o texto dela.
- **Depois o texto da própria tarefa**, avaliando o **nome completo**, o **nome**, o **tipo** e o **número da ocorrência** do evento, nessa ordem. Assim, "Comprar um presente para Anna Miller" vence um simples "Comprar um presente" que só por acaso tem a mesma data.
- **Um empate fica como está.** Se uma tarefa serve igualmente bem a dois eventos daquele dia, ela não é associada a nenhum, em vez de se adivinhar - o emblema só aparece onde o cartão realmente tem certeza.

Isso combina naturalmente com o acompanhamento opcional de tarefas do [blueprint de lembretes](../blueprint/) incluído, que já escreve a data e o nome do evento em cada tarefa - mas tarefas escritas à mão funcionam exatamente tão bem, desde que a data de vencimento esteja certa.

**Concluir pelo cartão** (ativado por padrão, mesma seção): clicar no ícone de um evento com emblema pede confirmação e depois marca todas as tarefas em aberto desse evento como concluídas. Funciona no ícone da linha no layout em lista e no ícone do cabeçalho e na lista Detalhes expandida no [layout Timeline](../card-timeline/). Desative-o para deixar o emblema como simples indicador. O emblema em um ponto do eixo da Timeline é só para exibição em qualquer caso, já que clicar em um ponto já abre a dica de ferramenta dele.

![Clicar no ícone de um evento com emblema para concluir a tarefa dele pelo cartão](/annuals/docs/annuals-card-todo-tasks.gif)

**Apenas tarefas em aberto** (Layout → Geral → **Mostrar / Ocultar**) transforma a mesma associação em um filtro: só são mostrados eventos que ainda têm uma tarefa em aberto. Ele restringe as opções vizinhas **Apenas VIP** / **Apenas Important** em vez de se somar a elas - essas duas se combinam entre si como "uma ou outra", e esta se aplica por cima, então as três ativadas significam "os eventos VIP ou Important que ainda têm algo a fazer". Como as outras duas, só restringe os eventos do próprio Annuals: um evento de [calendário externo](#calendários-externos) incorporado nunca pode ter uma tarefa que o cartão veja, então ele fica na lista em vez de ser filtrado por um teste em que jamais poderia passar.

O ícone e as cores do emblema ficam junto dos outros emblemas em Layout → Destaque: um interruptor **Tarefas em aberto**, o ícone MDI a usar (`mdi:pin` por padrão) e cores separadas para Lista/Timeline (o vermelho do tema por padrão) - exatamente o mesmo conjunto de controles que VIP e Important têm.

## Calendários externos

Configurações → Eventos → **Calendários externos** permite incorporar uma ou mais das suas entidades `calendar.*` existentes do Home Assistant (Google, CalDAV, um ajudante Calendário local, o calendário de outra integração, ...) ao lado dos eventos do próprio Annuals, no mesmo cartão. Ao contrário de um evento do Annuals, um evento de calendário externo cai na sua própria data real - não em uma "próxima ocorrência" anual - e, dentro de um dia que divide com outros eventos, é ordenado pelo seu próprio horário (primeiro os eventos de dia inteiro, depois os com horário, do mais cedo ao mais tarde); um evento do Annuals é ordenado como se fosse de dia inteiro, a menos que seja um [evento único com horário](../one-time/#um-horário).

Escolha quantos calendários quiser no seletor de entidades; os eventos de cada um dentro da janela de dias configurada no cartão (`days_ahead`/`days_past`/`soon_days`, como em todo o resto) são trazidos automaticamente - sem etapa de importação, sem entrada separada e sem efeito sobre os filtros `types`/`categories`/VIP/Important do próprio Annuals, que simplesmente não se aplicam a um evento de calendário.

Uma entrada que abrange vários dias - férias em um calendário familiar compartilhado, uma conferência, um recesso escolar - segue **Eventos de vários dias** (Configurações → Eventos), a mesma configuração que um [evento único com data de término](../one-time/#eventos-que-duram-vários-dias): o primeiro dia, o último dia, os dois ou uma linha por dia. Cada linha diz que parte é, *Viagem de esqui (início)* / *(fim)* / *(dia 3)*, no idioma do próprio cartão. Uma entrada de dia inteiro é lida como o Home Assistant a informa, com o fim na manhã seguinte - então uma entrada de segunda a sexta são cinco dias, não seis - e uma com horário que passa da meia-noite conta os dias que de fato toca, mantendo a hora de início na primeira linha e a hora de término na última. Um compromisso comum, que começa e termina no mesmo dia, não é afetado.

Para mostrar o intervalo de horário, o local ou a descrição de um evento de calendário:

- **Layout em lista**: adicione uma coluna **Horário**, **Local** e/ou **Descrição** ([Colunas da linha](../card-list/#colunas-da-linha)), ou use as mesmas três opções dentro do próprio campo Tipo (o grupo **Somente calendários externos** em [Colunas da linha](../card-list/#colunas-da-linha)) - nos dois casos, ficam vazias para um evento que não tenha nenhum deles.
- **Layout Timeline**: ative **Mostrar horário** / **Mostrar local** / **Mostrar descrição** (Layout → Timeline → Opções) - cada um é acrescentado aos mesmos parênteses finais que **Mostrar data** já usa, por exemplo "...é em 3 dias (15:00–16:00 · Casa · Reunião semanal)". Os quatro são opções independentes; qualquer combinação (ou nenhuma) pode estar ativada ao mesmo tempo.

O ícone de um evento de calendário vem do ícone do próprio calendário de origem. A cor do ponto/do texto segue a **Cor do calendário** desse calendário específico - cada calendário incorporado mantém sua própria cor em vez de compartilhar uma. O texto do "tipo" - onde uma linha ou frase da Timeline normalmente mostraria um - é por padrão o nome do próprio calendário de origem, por exemplo "Reunião da equipe - Família", da mesma forma que um evento do Annuals mostra "Anna - Aniversário" (desative isso com a opção **Nome do calendário** quando Horário/Local/Descrição já disserem o suficiente).

Horário, Local e Descrição têm cada um sua própria linha em **Campos de calendário externo** na aba Design, esteja o campo em uma coluna própria ou dentro de uma coluna Tipo, então uma descrição longa pode ser reduzida sem encolher o horário acima dela. Os três usam por padrão a cor de texto secundária do tema. Diferenciá-los dos campos do Annuals ao redor costuma bastar para distinguir de relance uma entrada de calendário incorporado de um evento do Annuals, sem adicionar uma coluna que diga isso. O grupo só aparece quando há de fato um calendário incorporado.

## O que já passou

**O que passou some** (Configurações → Período) tira do cartão um evento de hoje assim que a hora de término dele passa. Um compromisso das 14 às 15 some às 15, e um com início mas sem fim, no momento em que começa. A linha sai sozinha: o cartão programa um temporizador para esse minuto em vez de esperar que outra coisa o redesenhe, então um dashboard deixado aberto se mantém em dia.

Só são afetados eventos com horário - os compromissos de um [calendário externo](#calendários-externos) e um evento do Annuals ao qual foi dada uma **Hora**. Um evento de dia inteiro fica até o dia acabar, como sempre, e o mesmo vale para tudo em outro dia. Enquanto um período está na tela pela [Navegação de calendário](../card-navigation/#navegação-de-calendário), o período inteiro é mostrado de qualquer forma, com os dias passados e tudo.

Ativado desde o início. Desativado, os eventos de hoje ficam até a meia-noite.
