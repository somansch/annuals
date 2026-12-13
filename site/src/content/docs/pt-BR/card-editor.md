---
title: "O editor visual"
description: "Como o editor está organizado e por que ele só mostra parte de si."
---

![Editor visual do cartão do Annuals](../../../assets/docs/annuals-card-editor.png)

O editor é dividido em dois painéis. **Configurações** contém o que o cartão mostra - **Geral** (título, idioma, formato de data), **Eventos** (quais tipos incluir, feriados, tarefas, calendários externos) e **Período** (dias à frente, dias no passado, o limite "em breve"). **Layout** contém a aparência - **Geral** (lista ou timeline, e os filtros de eventos), **Visualização em lista** (as colunas da linha, separadores, ações ao tocar), **Timeline**, **Design** (um bloco por elemento: cor, fonte, estilo), **Destaque** (emblemas e as cores por estado) e **Fundo do cartão**.

São muitas configurações, e um formulário que listasse todas de uma vez seria inutilizável. Por isso o editor mostra apenas o que o seu cartão realmente pode usar, e nada mais. Nas abas **Design** e **Destaque**, cada bloco também se recolhe em uma única linha: a aba lista o que pode ser definido, e clicar em uma linha a abre - a cor e a fonte de um elemento em Design, as cores de um tipo de evento ou de um calendário incorporado mais abaixo nessa mesma aba, o ícone e as cores de um emblema ou as cores próprias de um estado em Destaque. Abrir um fecha o anterior. Os interruptores que ficam em uma dessas linhas continuam funcionando como interruptores, então um emblema ainda é ativado e posicionado a partir da linha que o nomeia. Um controle aparece quando uma destas duas coisas é verdadeira:

- **Os dados existem.** As configurações de Horário, Local e Descrição esperam até que um [calendário externo](../card-settings/#calendários-externos) seja incorporado; o filtro e o emblema de tarefas esperam por uma [lista de tarefas](../card-settings/#tarefas); as configurações de feriados esperam que os feriados estejam entre os tipos de evento selecionados, e cada tipo de evento só tem seu próprio bloco enquanto esse tipo está selecionado.
- **A função está ativada.** Um campo de cor aparece quando seu próprio interruptor é ativado; o bloco da Barra de destaque aparece quando essa coluna está na linha; as três linhas do Bloco de data aparecem com a coluna Bloco de data; todas as configurações exclusivas da lista desaparecem no layout Timeline, e vice-versa; e o painel Timeline inteiro se reduz a uma nota de uma linha enquanto o cartão está no layout em lista.

Duas regras evitam que isso oculte algo de que você ainda precisa. **Tudo o que você realmente configurou continua visível**, mesmo depois que a fonte desaparece - remova uma lista de tarefas, e as configurações de tarefas que você havia definido ainda estão ali, prontas para a próxima. E um `{placeholder}` dentro de uma coluna [Texto personalizado](../card-list/#colunas-da-linha) conta como uso desse campo, então `{name} turns {occurrence}` mantém as entradas Nome e Ocorrência listadas em Design.

Cada linha traz um **"i"** com uma frase sobre o que ela faz, para que nada dependa de adivinhar só pelo rótulo.

## Onde encontrar cada coisa

| Onde no editor | Explicado em |
| --- | --- |
| Configurações → **Geral** | Título do cartão, uma seção **Botões** para [o + e o lápis e a lixeira da linha](../card-navigation/#adicionar-editar-e-excluir-pelo-cartão), depois **Texto e formato**: a [linha "sem eventos"](../card/), [Formato de data](../card-settings/#formato-de-data), Idioma e Contagem regressiva |
| Configurações → **Eventos** | [Feriados de vários lugares](../card-settings/#feriados-de-vários-lugares), [Tarefas](../card-settings/#tarefas), [Calendários externos](../card-settings/#calendários-externos) |
| Configurações → **Período** | [**O que passou some**](../card-settings/#o-que-já-passou), dias à frente, dias no passado e o limite "em breve" - um interruptor e três campos numéricos simples; com a [Navegação de calendário](../card-navigation/#navegação-de-calendário) ativada, eles definem a lista com que o cartão abre, e um período alcançado ao folhear ignora todos, menos o limite |
| Layout → **Geral** | A escolha do layout e os filtros VIP / Important / tarefas em aberto |
| Layout → **Visualização em lista** | [Navegação de calendário](../card-navigation/#navegação-de-calendário), [Colunas da linha](../card-list/#colunas-da-linha), [Separadores de dia, semana e mês](../card-list/#separadores-de-dia-semana-e-mês), [Comportamento da linha ao clique ou toque](../card-list/#comportamento-da-linha-ao-clique-ou-toque), e a dobra e o *Mínimo* em [Tamanho do cartão](../card/#tamanho-do-cartão) |
| Layout → **Timeline** | [Layout Timeline](../card-timeline/) |
| Layout → **Design** e **Destaque** | [Cores das linhas](../card-design/#cores-das-linhas), [Animações dos ícones](../card-design/#animações-dos-ícones) - e, por meio delas, a cor e a fonte próprias de cada elemento, mais um bloco **Botões** para [o tamanho, o ícone e a cor dos três botões](../card-navigation/#adicionar-editar-e-excluir-pelo-cartão) |
| Layout → **Fundo do cartão** | Uma cor, uma imagem, o ajuste dela e a opacidade, tudo atrás de um só interruptor |
