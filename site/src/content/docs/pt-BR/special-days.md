---
title: "Dias especiais"
description: "Anos bissextos e os dias de pessoas falecidas."
---

## Anos bissextos

A integração leva em conta os anos bissextos (29 de fevereiro) ao calcular o número de dias até o próximo aniversário.

Se o seu aniversário é em 29 de fevereiro, ele é calculado corretamente e não passa para 1º de março — em vez disso, nos anos não bissextos, ele recua para 28 de fevereiro.

Concretamente:
- Ano bissexto (por exemplo, 2028): o evento cai exatamente em 29 de fevereiro.
- Ano não bissexto (2025, 2026, 2027, 2029, …): o evento cai em 28 de fevereiro.

Esta é uma escolha de projeto deliberada: ela garante uma ocorrência todos os anos (não só uma vez a cada quatro), e `occurrence_number` (por exemplo, "completa 30 anos") continua contando corretamente, já que é simplesmente calculado como ano de destino - ano de nascimento, independentemente do dia exato.

## Dias de pessoas falecidas

Muitas vezes um aniversário é mantido depois que a pessoa se foi - para lembrar o dia, não para ler que alguém "completa 90 anos hoje". Para isso, o formulário do evento anual tem a opção **Falecido(a)**, em aniversários, dias do nome, aniversários de animais de estimação e aniversários de casamento. Ao adicionar um evento, a opção aparece seja qual for o tipo, já que o tipo é escolhido nesse mesmo formulário e um formulário não pode ocultar um campo conforme o valor de outro; ela é ignorada nos outros tipos, e o formulário diz isso. Ao editar, o tipo é conhecido, e a opção só existe nesses quatro. O evento permanece, com seu ano e número de ocorrência, e três coisas mudam:

- O sensor traz `deceased: true`, para que um template ou uma automação possa distinguir esse dia sem citar ninguém pelo nome - `selectattr('attributes.deceased', 'equalto', false)` mantém os vivos.
- O `reminder_message` dele diz *Teria sido hoje* / *Teria sido em 7 dias* em vez de *Hoje* / *em 7 dias*, no idioma do servidor - que é o que a notificação do blueprint de lembretes incluído diz.
- O cartão formula a frase da Timeline como *90º Aniversário de Anna teria sido hoje*, e a linha fica esmaecida por padrão; **Eventos de pessoas falecidas** em Layout → Geral a define como esmaecida, oculta ou desenhada como qualquer outro evento. **Somente falecidos**, ao lado dos filtros VIP e Important, restringe o cartão a esses dias - um cartão só para os dias de lembrança.

A marca nunca é deduzida de uma entrada de aniversário de falecimento: o dia da morte muitas vezes é desconhecido, e um nome não é uma identidade. A importação e a exportação por CSV a levam em uma coluna `deceased`.

![O cartão no layout Timeline: o 95º aniversário de Matthew teria sido amanhã como frase acima do eixo, e na lista abaixo esse evento e o 5º aniversário do animal de estimação Cooper esmaecidos entre os outros eventos, cada um com a formulação teria sido](../../../assets/docs/annuals-card-deceased.png)
