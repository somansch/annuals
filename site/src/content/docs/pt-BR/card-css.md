---
title: "Variáveis CSS"
description: "Aplicar um tema a todos os cartões do Annuals de uma vez."
---

Cada cor, tamanho de fonte e estilo de fonte que o editor do cartão pode definir também é uma propriedade personalizada de CSS, com uma cadeia de alternativas que termina nas variáveis de tema do próprio Home Assistant. Portanto:

- Deixar um campo **vazio** no editor do cartão permite que ele herde do seu **tema** (ou de qualquer CSS próprio) em vez de um valor fixo.
- Defini-lo no editor prevalece sobre o tema nesse único cartão, como qualquer outra configuração por cartão.

Para aplicar um tema a todos os cartões do Annuals de uma vez, defina-as em `styles` de um tema, ou globalmente por `card-mod`/CSS próprio dirigido a `annuals-card`.

**Nomenclatura.** Toda variável se lê `--annuals-<scope>-<element>-<property>`:

| Parte | Valores |
| --- | --- |
| **escopo** (scope) | `card` (o cartão como um todo), `row` (tudo em uma linha da lista), `timeline` (os elementos próprios do layout Timeline), `status` (as quatro cores que os dois layouts compartilham) |
| **elemento** (element) | o nome do próprio campo, por extenso - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **propriedade** (property) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referência

Onde uma linha lista juntas as propriedades de uma fonte (`-size` / `-weight` / …), cada uma é uma variável própria, por exemplo `--annuals-row-name-size` e `--annuals-row-name-weight`.

A coluna **Desde** se lê assim: **3.0.0** - este nome exato funciona desde a 3.0.0; **3.0.0 · renomeada** - a variável já existia com outro nome, veja as tabelas em [Vindo da 3.0.0](#vindo-da-300); **3.1.0** - nova, antes não havia nada a definir. Uma linha que mostra duas versões tem duas metades que chegaram em momentos diferentes, e as linhas dos emblemas são as que convém ler com atenção.

### Cartão

| Variável | Afeta | Recorre a | Desde |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Cor do texto do título do cartão | herdado | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Fonte do título do cartão | `1.2em` / normal | 3.0.0 · renomeada |
| `--annuals-card-no-events-color` | A [linha "sem eventos"](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | A fonte dessa linha | herdado / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Fundo do cartão | transparente / nenhum | 3.0.0 · renomeada |
| `--annuals-card-nav-label-color` | O período na barra da [navegação de calendário](../card-navigation/#navegação-de-calendário) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | A fonte desse período | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | As setas, os botões de modo e o botão de calendário da barra | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Altura, e largura mínima, de cada botão da barra | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | A letra nos botões Dia, Semana, Mês e Ano | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | O modo selecionado, e o botão de calendário enquanto o seletor dele tem o foco | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | O **+** ao lado do título e o lápis e a lixeira de uma linha ([Adicionar, editar e excluir pelo cartão](../card-navigation/#adicionar-editar-e-excluir-pelo-cartão)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Os mesmos três enquanto o ponteiro está sobre eles ou o teclado está neles | `--primary-color`, `--error-color` para a lixeira | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | A largura e a altura desses três; o símbolo acompanha | `28px` para o **+**, `26px` para os dois de uma linha (`22px` no compacto ou mínimo, `18px` na lista da timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | O [campo de pesquisa](../card-navigation/#campo-de-pesquisa) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Estado - compartilhado pelos dois layouts

| Variável | Afeta | Recorre a | Desde |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Eventos sem estado especial | `--primary-text-color` | 3.0.0 · renomeada |
| `--annuals-status-today-color` | Eventos de hoje | `--error-color` | 3.0.0 · renomeada |
| `--annuals-status-soon-color` | Eventos dentro do limite "em breve" | `--warning-color` | 3.0.0 · renomeada |
| `--annuals-status-past-color` | Eventos passados | `--secondary-text-color` | 3.1.0 |

### Linha - o layout em lista

| Variável | Afeta | Recorre a | Desde |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Uma cor fixa para todos os ícones de linha | a cor de estado da própria linha | 3.1.0 |
| `--annuals-row-name-color` + fonte | [Coluna Nome](../card-list/#colunas-da-linha) | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-last-name-color` + fonte | Coluna Sobrenome | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-full-name-color` + fonte | Coluna Nome completo | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-type-color` + fonte | Coluna Tipo | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + fontes | As duas linhas dentro de **Nome + tipo** | herdado / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + fontes | As duas linhas dentro de **Nome completo + tipo** | herdado / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + fonte | Selo da ocorrência, texto e pílula | herdado / `rgba(128, 128, 128, 0.25)` | 3.0.0 · renomeada |
| `--annuals-row-when-color` + fonte | Coluna Contagem regressiva | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-date-color` + fonte | [Coluna Data](../card-settings/#formato-de-data) | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-custom-text-color` + fonte | [Coluna Texto personalizado](../card-list/#colunas-da-linha) | herdado / normal | 3.0.0 · renomeada |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + fontes | As três linhas do [Bloco de data](../card-list/#colunas-da-linha) | cor de texto secundária / primária / secundária | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | A coluna [Barra de destaque](../card-list/#colunas-da-linha) | a cor da própria linha / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + fonte | Alternativa comum para os campos próprios de um [evento de calendário externo](../card-settings/#calendários-externos) | `--secondary-text-color` | 3.0.0 · renomeada |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + fontes | Esses três campos, cada um por si | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Tom da linha por estado | `--secondary-text-color` / a cor de estado correspondente | 3.0.0 · renomeada |
| `--annuals-row-vip-badge-color` / `-background-color` | Emblema VIP - a estrela e o disco atrás dela | branco / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Emblema Important - símbolo e disco | branco / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Alfinete de [tarefa](../card-settings/#tarefas) - símbolo e disco | `--error-color` / transparente | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | A linha do [separador de dia](../card-list/#separadores-de-dia-semana-e-mês) | `--primary-text-color` / `1px` / pontilhada | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Os mesmos três, por escala | tracejada / sólida | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + fonte | O [rótulo](../card-list/#separadores-de-dia-semana-e-mês) dessa linha e a placa dele | `--primary-text-color` / o fundo do cartão / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | O mesmo, por escala | como acima | 3.1.0 |

Outras três são escritas pelo cartão em cada linha em vez de lidas de um tema, e só são listadas para que uma regra de `card-mod` possa lê-las: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` e `--annuals-row-resolved-text-color` contêm aquilo a que essa linha de fato chegou depois de [toda a cadeia](../card-design/#cores-das-linhas). Defini-las em um tema não tem efeito.

### Timeline

| Variável | Afeta | Recorre a | Desde |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + fonte | Frase do cabeçalho | herdado / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + fonte | Dica de ferramenta de um ponto | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + fonte | A lista Detalhes expansível | herdado / normal | 3.0.0 |
| `--annuals-timeline-button-color` + fonte | Botão Detalhes / Mais | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | O eixo horizontal | `--divider-color` / `4px` / sólida | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | A divisória vertical entre passado e futuro | `--divider-color` / `4px` / sólida | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Estrela VIP / símbolo Important / alfinete de [tarefa](../card-settings/#tarefas), nos pontos, no cabeçalho e na lista Detalhes | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · renomeada |

## Vindo da 3.0.0

Todas as variáveis passaram para o esquema de nomes, então um tema escrito para a 3.0.0 precisa ter seus nomes do Annuals atualizados. Nada mudou na configuração dos próprios cartões, e nenhum cartão tem outra aparência - só os nomes a que um tema ou uma regra de `card-mod` se dirige. Esta é a sua situação:

| | |
| --- | --- |
| **83 nomes não mudaram** | todos os `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, mais `--annuals-card-title-color` e as quatro variáveis de texto e de linha da Timeline. Nada a fazer. |
| **40 nomes mudaram** | listados abaixo. |
| **125 nomes são novos** | marcados com *3.1.0* na [referência](#referência). |

> **Dois deles mudaram de significado, não só de grafia.** Na 3.0.0, `--annuals-vip-badge-color` e `--annuals-important-badge-color` pintavam o **disco** atrás do emblema, e o símbolo sobre ele era sempre branco. Na 3.1.0, as duas metades são separadas, e o nome sem `background` é o **símbolo**. Portanto, esses dois precisam se tornar `--annuals-row-vip-badge-background-color` e `--annuals-row-important-badge-background-color` - repare no **background** no meio. Só acrescentar o escopo `row` deixaria você colorindo a outra metade sem perceber. O emblema de tarefa não é afetado: o `-color` dele sempre significou o símbolo, e continua assim.

**Todas as 40 renomeações**

**As cores de estado ganham um escopo `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**O título e o fundo do próprio cartão ganham um escopo `card`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Os campos da linha ganham o escopo `row` que suas propriedades de fonte já tinham**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**Os emblemas da Timeline põem o layout na frente, como todas as outras variáveis da timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**As duas metades de um emblema agora têm o nome do que pintam**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
