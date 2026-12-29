---
title: "Adicionar um evento"
description: "Os tipos de evento, seus campos e as datas que seguem uma regra ou um intervalo."
---

Em **Configurações → Dispositivos e serviços**, clique no bloco da integração **"Annuals"** para abrir a lista de entradas existentes e depois em **Adicionar entrada** - uma vez por evento. (Por **Adicionar integração** você passa uma única vez, na [configuração inicial](../setup/); todo evento depois disso é adicionado dentro do bloco "Annuals".)

A primeira tela pergunta **que espécie de evento é este**, porque a resposta decide o que o formulário seguinte precisa perguntar:

| | Espécie | Abrange |
|---|---|---|
| 🎂 | **Uma data anual de alguém** | Aniversário, Data comemorativa, Dia do nome, Aniversário de casamento, Aniversário de falecimento, Aniversário de animal de estimação, Aniversário de trabalho |
| ⏳ | **Um evento único** | Evento único - uma única data, excluída automaticamente depois que passa, a menos que você a mantenha |
| 🗓️ | **Um evento personalizado** | Personalizado - sua própria data anual, em um dia ou segundo uma [regra](#datas-que-são-uma-regra-não-um-dia) |

Cada espécie recebe então um formulário só com os seus próprios campos, em vez de um formulário com todos os campos e rótulos explicando a quais tipos eles não se aplicam. Ao editar um evento mais tarde, essa tela é pulada: o evento já escolheu sua espécie, então **Configurar** abre diretamente o formulário dele.

![A primeira tela ao adicionar um evento, que oferece uma data anual de alguém, um evento único ou um evento personalizado](../../../assets/docs/annuals-add-event.png)

| Campo | Descrição |
|---|---|
| **Nome** | De quem é o evento (por exemplo, "Anna"). Torna-se o título da entrada e o nome da entidade (junto com o Sobrenome, se definido). |
| **Sobrenome** | Opcional, não oferecido para feriados. Permite manter nome e sobrenome separados - por exemplo, usar só o primeiro nome em um cartão compacto e o nome completo em outro lugar. Disponível como os atributos de sensor `last_name` e `full_name` (nome + sobrenome, ou só o nome se não houver sobrenome) e como os marcadores `{last_name}`/`{full_name}` e tipos de coluna próprios no [cartão de dashboard próprio](../card/). |
| **Pessoa** | Opcional, apenas nos sete tipos anuais. Uma pessoa no Home Assistant cuja foto representa este evento: o sensor a traz como sua `entity_picture`, o [cartão de dashboard](../card/) a desenha no lugar do ícone e o [blueprint de lembretes](../blueprint/) a anexa à notificação push. Uma foto nova na pessoa é uma foto nova aqui. |
| **Tipo de evento** | Os tipos que esta espécie abrange - cada um recebe um ícone correspondente e seu próprio calendário agregado. Evento único e Personalizado abrangem um só tipo cada, então a lista suspensa deles diz qual é, em vez de oferecer uma escolha. Pelo mesmo motivo não é possível mudar um evento de uma espécie para outra; exclua-o e adicione-o de novo. |
| **Dia** / **Mês** | A data que se repete. São de propósito campos separados em vez de um seletor de data - um seletor obrigaria você a voltar mês a mês até um ano de nascimento como 1970. Um evento **Personalizado** pode receber uma regra em vez de um dia - *o primeiro domingo de setembro* - veja [Datas que são uma regra, não um dia](#datas-que-são-uma-regra-não-um-dia) abaixo. |
| **Ano** | Digite-o diretamente (basta o teclado, sem seletor). Opcional em um evento anual ou personalizado - deixe vazio quando for desconhecido, e o atributo `occurrence_number` fica oculto, já que não pode ser calculado sem um ano inicial. Obrigatório em um **evento único**, que é uma data exata e não tem um ano desconhecido a deixar vazio. |
| **Data de término** | **Apenas eventos únicos**, opcional - veja [Eventos que duram vários dias](../one-time/#eventos-que-duram-vários-dias). |
| **Hora** / **Hora de término** | **Apenas eventos únicos**, opcional - veja [Um horário](../one-time/#um-horário). |
| **Manter depois da data** / **Dias para manter** | **Apenas eventos únicos**, opcional - veja [Manter um evento depois da data](../one-time/#manter-um-evento-depois-da-data). |
| **Posição no mês** / **Dia da semana** | **Apenas eventos personalizados**, opcional, os dois juntos - veja [Datas que são uma regra, não um dia](#datas-que-são-uma-regra-não-um-dia). |
| **Repete-se a cada** / **…meses ou anos** | **Apenas eventos personalizados**, opcional, os dois juntos - veja [Datas que se repetem a cada poucos meses ou anos](#datas-que-se-repetem-a-cada-poucos-meses-ou-anos). |
| **Substituir ícone** | Opcional. O seletor de ícones nativo do Home Assistant. Deixe vazio para usar o ícone padrão do tipo. |
| **VIP Annual** | Opcional, desativado por padrão. Marca este evento como VIP - independentemente do tipo ou do número da ocorrência, por exemplo o aniversário de um parente próximo que você sempre quer ver em destaque. É apenas uma marca de exibição: o [cartão de dashboard próprio](../card/) pode filtrar só os VIP e mostrar um emblema distinto. |
| **Falecido(a)** | Opcional, desativado por padrão, para aniversários, dias do nome, aniversários de animais de estimação e aniversários de casamento: a pessoa faleceu. O dia é mantido e marcado - o sensor traz `deceased: true`, o lembrete dele diz *Teria sido hoje* e o cartão diz o que o dia teria sido. Veja [Dias de pessoas falecidas](../special-days/#dias-de-pessoas-falecidas). |

| Tipo | Ícone padrão |
|---|---|
| Aniversário | `mdi:cake-variant` |
| Data comemorativa | `mdi:calendar-star` |
| Dia do nome | `mdi:calendar-account` |
| Aniversário de casamento | `mdi:ring` |
| Aniversário de falecimento | `mdi:candle` |
| Aniversário de animal de estimação | `mdi:paw` |
| Aniversário de trabalho | `mdi:briefcase` |
| Personalizado | `mdi:calendar-heart` |
| Evento único | `mdi:timer-sand` |

O **Evento único** é diferente de todos os outros tipos: nunca se repete, por isso o Ano dele é obrigatório (não opcional), e não há número de ocorrência nem marco em Configurações de Annual para ele. Depois que a data passa, ele é excluído automaticamente na meia-noite seguinte - sem limpeza manual. Ele serve para algo com data única para o qual você quer uma contagem regressiva, por exemplo uma viagem em família já reservada, e que não tem motivo para ficar depois que acaba. Quando ele tem um motivo - uma data a partir da qual contar os dias - ative [Manter depois da data](../one-time/#manter-um-evento-depois-da-data).

Outros dois tipos, **Feriado** e **Bolsa de valores**, não são oferecidos neste formulário - um feriado não tem um dia/mês/ano único e próprio (a data de um feriado muda conforme o país e o ano), por isso ele só é criado por [Importar feriados](../holidays/), e o dia de uma bolsa, pela [sua própria importação](../stock-exchange/).

Para editar ou remover um evento depois, encontre a entrada dele em **Configurações → Dispositivos e serviços → Annuals** e use **Configurar** (editar) ou o menu "⋮" (excluir).

Para adicionar muitos eventos de uma vez em vez de um por um, veja [Configurações do Annuals](../settings/).

## Datas que são uma regra, não um dia

Algumas datas não são uma data. O Dia das Mães é o segundo domingo de maio, portanto cai em 10 de maio em um ano e em 9 de maio no seguinte; o Dia dos Pais na Austrália é o primeiro domingo de setembro. Dias assim são celebrações, não feriados, e por isso o banco de dados por trás de [Importar feriados](../holidays/) em geral não os traz - e um dia e mês fixos estariam certos em um ano e errados em todos os outros.

Por isso, um evento **Personalizado** pode receber uma regra em vez de um dia. O formulário dele tem mais dois campos para isso: **Posição no mês** (*Primeiro*, *Segundo*, *Terceiro*, *Quarto* ou *Último*) e o **Dia da semana**. Junto com o **Mês** acima deles, essa é a regra completa. Deixe os dois vazios - é assim que o formulário se abre - e o evento mantém o dia e o mês simples que você informou, exatamente como antes.

Os dois campos estão no formulário do evento personalizado e em nenhum outro, e é essa a vantagem de escolher primeiro a espécie de evento. Todos os outros tipos são a data própria de uma pessoa: um aniversário acontece no dia em que aconteceu, não no segundo domingo de coisa alguma.

| Celebração | Regra |
|---|---|
| Dia das Mães (EUA e a maioria dos países) | Segundo domingo de maio |
| Dia dos Pais (EUA, Reino Unido, Canadá) | Terceiro domingo de junho |
| Dia dos Pais (Austrália, Nova Zelândia) | Primeiro domingo de setembro |
| Dia da Amizade (EUA) | Primeiro domingo de agosto |
| Sweetest Day (EUA) | Terceiro sábado de outubro |

Algumas observações sobre os casos especiais:

- **Os dois campos andam juntos.** Definir um sem o outro é recusado em vez de aplicado pela metade, para que um evento nunca acabe em uma data que ninguém escolheu.
- **O campo Dia não é lido enquanto há uma regra** - ele fica exatamente como você o digitou, então remover a regra devolve o evento àquela data.
- **Não existe *Quinto*.** Dois em cada três meses não têm um quinto domingo, então seria uma opção que, sem avisar, não produziria nada na maioria dos anos. ***Último*** é o que quem procura por ela quer dizer, e é uma regra por si só: *a última segunda-feira de maio* é a quarta segunda-feira em alguns anos e a quinta em outros.
- **O Valentine's Day não é um candidato**, embora pareça - é 14 de fevereiro todos os anos. Adicione-o como evento Personalizado com um dia e um mês, como antes.
- **Há duas formas que uma regra deste tipo não consegue expressar**: uma data contada a partir de outra (a Black Friday é o dia seguinte ao Thanksgiving; o Election Day dos EUA é a terça-feira depois da primeira segunda-feira de novembro) e tudo o que depende da Páscoa, que se move segundo um cálculo próprio. As duas ainda precisam de uma data fixa a cada ano ou de um calendário próprio.
- **Os feriados que *estão* no banco de dados de feriados não são afetados.** Thanksgiving, Memorial Day e os demais já são resolvidos ano a ano por conta própria - importe-os como de costume, e nada daqui se aplica a eles.

O sensor informa em `next_date` onde a regra caiu, como faz com todo evento, e traz a própria regra como os atributos `weekday` (segunda-feira = 0) e `nth` (`-1` para a última). Um evento sem regra não tem nenhum dos dois e continua igual em todos os aspectos.

## Datas que se repetem a cada poucos meses ou anos

Nem tudo o que merece uma contagem regressiva acontece uma vez por ano. O dentista quer ver você a cada seis meses, a inspeção do carro é a cada dois anos, o passaporte a cada dez - e um evento no formato de aniversário, que se repete no seu dia todos os anos, não consegue dizer isso. Por isso, um evento **Personalizado** pode receber um intervalo: **Repete-se a cada** com um número e, ao lado, **…meses ou anos**. Junto com o dia, o mês e o ano acima deles, essa é a regra completa - *a partir de 10 de março de 2026, a cada 6 meses* - e o evento cai em 10 de setembro de 2026, 10 de março de 2027 e assim por diante, com o dia do mês mantido e recuado para o último dia nos meses que não têm dia 31.

O que decorre disso:

- **O ano é necessário.** Um intervalo é contado a partir da data gravada, e uma data sem ano não tem de onde contar - o formulário diz isso em vez de adivinhar.
- **O número da ocorrência conta passos**, não anos: a data gravada é 0, um intervalo depois é 1. O selo no cartão e `occurrence_number` no sensor se leem assim, e os [marcos](../settings/#configurações-de-annual-marcos-automáticos) de Personalizado se aplicam a ele como a qualquer outro número.
- **Não junto com uma regra.** *A cada 6 meses* e *o primeiro domingo do mês* são duas formas diferentes de repetição; o formulário recusa as duas ao mesmo tempo.
- **O calendário lista cada passo dentro do período** - um evento semestral duas vezes em um ano, um quinquenal quase sempre nenhuma - e a [navegação de calendário](../card-navigation/#navegação-de-calendário) do [cartão de dashboard](../card/) faz o mesmo ao folhear os meses.
- **O CSV o traz** em duas colunas, `interval` e `interval_unit` - veja [Importar eventos de um arquivo CSV](../import-csv/).

O sensor informa `interval` e `interval_unit` como atributos, ausentes em todo evento sem intervalo. Deixar os dois campos vazios mantém o evento no seu dia uma vez por ano, exatamente como antes.
