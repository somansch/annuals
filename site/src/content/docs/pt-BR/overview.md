---
title: "Visão geral"
description: "O que o Annuals faz e para que ele serve."
---

![Seis leituras dos mesmos eventos lado a lado: a lista com o campo de pesquisa, a Timeline, um cartão Compacto de uma linha, a linha do Mínimo, as tarefas que ele acompanha e uma Agenda cuja barra de navegação de calendário fica acima de um bloco de data por dia](../../../assets/docs/annuals-card-summary.png)

Acompanhar aniversários, feriados, datas comemorativas e outras datas anuais costuma significar ou um aplicativo à parte, que você precisa lembrar de abrir, ou uma entrada de calendário que só diz "Aniversário de Anna", sem contar que este ano é o 30º. O Annuals traz isso para dentro do Home Assistant, para que apareça no seu dashboard, alimente as automações de notificação que você já tem e responda a "quantos dias faltam para X, e qual ocorrência é" sem nenhum controle manual a cada ano.

## Para que ele serve

- **Nunca mais perca um aniversário ou uma data comemorativa** - receba uma notificação na manhã do dia, ou um aviso uma semana antes de um marco, usando as notificações que você já configurou (aplicativo móvel, Alexa, TTS, o que você já tiver) ou o [blueprint de lembretes](blueprint/) incluído, que prepara isso para você sem YAML.
- **Saiba de relance qual ocorrência é** - "Anna completa 30 anos" em vez de apenas "Aniversário de Anna", calculado automaticamente a partir do ano que você informou uma única vez.
- **Acompanhe mais do que aniversários** - feriados, dias do nome, aniversários de casamento, aniversários de falecimento, aniversários de animais de estimação, aniversários de trabalho ou qualquer evento personalizado, cada um com seu próprio ícone e calendário agregado.
- **Importe os feriados de um país inteiro** em poucos cliques, separados por categoria (oficiais, bancários, férias escolares, religiosos, ...) - e escolha exatamente os que você quer.
- **Saiba quando a bolsa está fechada** - importe os dias em que Nova York, Londres, Frankfurt, Tóquio ou outro mercado fecha ou encerra mais cedo, como [dias da bolsa](stock-exchange/) com calendário próprio: *New York Stock Exchange fechada a partir das 13:00*, para o dia seguinte ao Thanksgiving.
- **Destaque os que mais importam** - marque a família próxima como **VIP** para que ela sempre se sobressaia, e deixe que os marcos de números redondos (18º, 30º, 50º, ...) se marquem automaticamente como **Important**, tanto no cartão de dashboard incluído quanto nas suas próprias automações.
- **Traga uma lista de contatos inteira de uma vez** por importação de CSV, calendário ICS ou vCard, em vez de adicionar as entradas uma a uma.
- **Faça a contagem regressiva para algo com data única que não vai se repetir** - uma viagem reservada, um compromisso, uma data de entrega - com um **evento único**, que se remove sozinho no dia seguinte ao que passou.
- **Veja o que ainda falta fazer** - aponte o cartão para as suas listas de tarefas, e todo evento com uma tarefa em aberto ganha um emblema de alfinete no ícone, no qual você pode clicar para concluir a tarefa ([Tarefas](card-settings/#tarefas)).
- **Veja tudo em um só lugar** - incorpore os calendários que você já tem no Home Assistant (Google, CalDAV, Calendário local, ...) ao lado dos eventos do próprio Annuals, no mesmo cartão de dashboard, como lista de linhas, como frase compacta de uma linha ou como timeline horizontal.

## Como funciona

O Annuals acompanha eventos que se repetem todo ano - aniversários, feriados, datas comemorativas, dias do nome, aniversários de casamento, aniversários de falecimento ou qualquer evento personalizado - e informa, para cada um, quantos dias faltam para a próxima ocorrência e qual será o número dessa ocorrência (por exemplo, o 30º aniversário de alguém).

Cada evento é uma entrada de configuração própria, o mesmo modelo que o Home Assistant usa para integrações do tipo "ajudante" (Generic Thermostat, Threshold, Derivative, ...). Por isso, encontrar e editar mais tarde um evento específico não exige um seletor próprio dentro desta integração - **Configurações → Dispositivos e serviços** já tem um campo de pesquisa, e clicar em **Configurar** em uma entrada abre o formulário daquele evento já preenchido, pronto para editar.

**Dúvidas, comentários ou só quer ver o que os outros estão fazendo com ele?** Participe da discussão no [tópico da comunidade do Home Assistant](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
