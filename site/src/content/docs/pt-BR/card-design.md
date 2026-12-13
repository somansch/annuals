---
title: "Cores e animações"
description: "Cores por elemento, tipo de evento e estado, e animações dos ícones."
---

## Cores das linhas

De fábrica, a cor de uma linha diz quão próximo está o evento dela: linhas comuns usam a cor **Destaque**, as linhas de hoje a cor **Hoje** e os próximos dias a cor **Em breve**. Tudo abaixo é uma cadeia em que cada passo prevalece sobre o anterior, então você pode ir até onde quiser e parar:

1. **Os padrões do próprio cartão** - como um cartão intocado é desenhado.
2. **Design** - a cor de cada elemento de uma linha (Layout → Design): o bloco Ícone, a Barra de destaque, o nome, o tipo, a contagem regressiva e assim por diante. Definida aqui, vale para todas as linhas.
3. **Tipos de evento** - ative **Formatar as linhas por tipo de evento** (Layout → Design), e cada tipo prevalece sobre o Design nas suas próprias linhas.
4. **Estado do evento** - os blocos **Eventos passados**, **Hoje** e **Em breve** (Layout → Destaque) prevalecem sobre os dois, nas linhas que estão nesse estado.

**Formatar as linhas por tipo de evento** dá a cada tipo de evento - e a cada [calendário incorporado](../card-settings/#calendários-externos), que pertence ao seu calendário e não a um tipo compartilhado - um bloco próprio, recolhido na linha que o nomeia. No layout em lista, cada bloco traz quatro configurações, cada uma atrás do seu próprio interruptor - **Ícone**, **Barra de destaque** e **Linha inteira**, que abrem o bloco, cada uma com um **i** que diz o que ela pinta e cada uma trazendo sua própria linha de cor logo abaixo - então o bloco fica tão curto quanto o que você realmente usa:

| Configuração | Pinta |
| --- | --- |
| **Cor da linha inteira** | o texto da linha, o ícone e a barra de destaque juntos |
| **Cor da barra de destaque** | só a coluna [Barra de destaque](../card-list/#colunas-da-linha) - listada enquanto essa coluna está em uso |
| **Cor do ícone** | só o ícone inicial da linha |
| **Animação do ícone** | os ícones desse tipo - Pulsar, Saltar, Tremer, Girar ou Piscar |

O layout Timeline não tem linha a tingir nem barra a colorir, então seus blocos trazem **Cor do texto da entrada** (a frase do cabeçalho e a linha do evento na lista Detalhes), **Cor do ícone** (o ponto e os símbolos no cabeçalho e na lista Detalhes) e a mesma **Animação do ícone**.

Cada campo de cor vem vazio por padrão, o que significa "a cor própria deste tipo" - aquela em que a Timeline desenha seus pontos - e a amostra de cada campo mostra essa cor, então uma linha intocada já mostra como será desenhada. Cada calendário incorporado começa com a cor que o próprio Home Assistant guarda para essa entidade de calendário, então dois calendários se distinguem antes de qualquer configuração.

**Estado do evento** (Layout → Destaque) tem a última palavra. Três blocos - **Eventos passados**, **Hoje**, **Em breve** - cada um com uma **Cor de fundo** (um tom sobre a linha inteira), uma **Cor de todo o texto**, uma **Cor da barra de destaque**, uma **Cor do ícone** e uma **Animação do ícone**. Cada uma das quatro últimas tem um interruptor simples: desativado, a configuração se recolhe e a linha assume o que valia antes dela - a cor do tipo de evento onde *Formatar as linhas por tipo de evento* está ativado, o padrão de Design onde não está. Hoje e Em breve começam com as cores substituídas, e é isso que os faz se sobressair; Passados não substitui nada, e nenhum estado começa com animação, já que toda animação começa em *Nenhuma* e um campo aberto que não muda nada é só uma linha no caminho. A Timeline tem os mesmos blocos, menos *Cor de fundo* e *Cor da barra de destaque* - ela não tem nenhuma das duas.

## Animações dos ícones

Um ícone pode ter uma animação em loop - **Pulsar**, **Saltar**, **Tremer**, **Girar** ou **Piscar** - e ela segue a mesma cadeia das cores, então você pode definir uma para o cartão inteiro e substituí-la onde importa:

1. **Layout → Design → Ícone → Animação** define uma animação para todos os ícones do cartão.
2. Cada **tipo de evento** pode substituí-la, na sua própria linha *Animação do ícone* em [Formatar as linhas por tipo de evento](#cores-das-linhas) - assim como cada [calendário incorporado](../card-settings/#calendários-externos), na mesma linha.
3. Cada **estado do evento** pode substituir as duas, na sua própria linha *Animação do ícone* em Layout → Destaque.

As três valem igualmente nos layouts em lista e Timeline. Cada passo começa em *Nenhuma*, então nada se anima até você pedir - prático para fazer os eventos de hoje ou os próximos se sobressaírem de relance:

![Animação de ícone pulsando em um feriado próximo](/annuals/docs/holiday_small_animated.gif)

## Exemplo

Tudo o que o cartão desenha pode ser definido no editor dele, elemento por elemento: as cores do nome, do tipo, do selo, da data e do ícone de uma linha, os tamanhos de fonte e os estilos negrito/itálico/sublinhado/maiúsculas, os tons para passado, hoje e em breve, o fundo do próprio cartão, de quais colunas uma linha é feita e em que ordem, e o mesmo de novo para a Timeline, a Agenda e a linha mínima. Sem YAML, sem card-mod, sem CSS - e o que um cartão não define segue o seu tema do Home Assistant, então um cartão intocado se encaixa sozinho.

![Cinco leituras totalmente reestilizadas no editor - uma lista, uma agenda, uma linha mínima, uma Timeline e uma linha Compacta, cada uma com suas próprias cores, fontes, emblemas e destaques - com os ícones dos eventos animados](/annuals/docs/annuals-card-presets-custom.gif)

Cinco leituras, os mesmos eventos, nada em comum além dos dados. Para vestir um dashboard inteiro de uma vez em vez de cartão por cartão, cada uma dessas configurações também é uma [variável CSS](../card-css/).
