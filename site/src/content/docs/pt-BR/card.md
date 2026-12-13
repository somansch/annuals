---
title: "O cartão"
description: "Adicionar o cartão, seu idioma, seu tamanho e o cartão Calendário do próprio Home Assistant."
---

O Annuals traz seu próprio cartão Lovelace (`custom:annuals-card`). Não há nenhum pacote de frontend separado a instalar: ele vem com a integração e se registra automaticamente.

Adicione-o a um dashboard da forma habitual - procure por "Annuals Card" no seletor de cartões - ou adicione-o **por entidade**. Ao escolher ali um sensor de evento do Annuals, um dos calendários do próprio Annuals ou qualquer outro calendário, o cartão aparece entre as sugestões, já configurado para o que você escolheu.

Tudo depois disso é definido no editor visual, sem precisar de YAML: quais tipos de evento mostrar, a janela de tempo, os filtros VIP e Important, a aparência de cada elemento de uma linha, como ficam as linhas passadas, de hoje e em breve, e uma imagem ou cor de fundo opcional. Se você importou a data real *e* a observada de um feriado, **Preferir data observada** (Configurações → Eventos) reúne o par em uma só entrada - remove o sufixo "(observed)" e oculta o duplicado.

O texto da interface do próprio cartão (não as entidades/o fluxo de configuração da integração, que seguem o idioma do seu servidor) segue **o idioma do seu perfil pessoal** - o **Idioma** na sua página de perfil (clique no seu nome na parte inferior da barra lateral) - e está disponível nos mesmos 18 idiomas que o resto da integração.

Para substituir isso em um cartão, defina **Idioma** (Configurações → Geral) como um desses 18 códigos de idioma: o cartão passa a se ler igual para todos que o veem, não importa de quem seja o perfil - útil para um tablet na parede, um dashboard compartilhado da casa ou simplesmente um cartão que você quer em um idioma específico. Isso abrange juntos o texto do próprio cartão e a formatação de data/hora, então os dois nunca acabam em idiomas diferentes. Em **Automático**, cada pessoa continua vendo seu próprio idioma, exatamente como antes. O *editor* do cartão fica sempre no idioma do seu próprio perfil, então fixar um cartão em um idioma que você não lê nunca deixa você preso em um formulário do qual não encontra a saída. Falta um idioma? O link **"Falta o seu idioma?"** logo abaixo abre uma solicitação de funcionalidade já preenchida.

**Texto sem eventos** (Configurações → Geral) é o que o cartão escreve no lugar da lista quando não tem nada a mostrar. Vazio, fica a frase original, traduzida para o idioma em que o cartão é lido - da mesma forma que um **Título do cartão** vazio mantém o padrão. A aparência dele fica em Layout → **Design**, em um bloco logo abaixo de Título do cartão: uma cor, um tamanho e as quatro opções de estilo, como em qualquer outro elemento. Os dois layouts recorrem à mesma linha, por isso o bloco está sempre listado, em vez de depender das colunas da linha.

Uma integração, seis formas de ler os mesmos eventos - a visualização em lista, a Timeline, um cartão Compacto de uma linha, a linha do Mínimo, as tarefas que ele acompanha e uma lista no estilo Agenda:

![Seis leituras dos mesmos eventos lado a lado: a lista com o campo de pesquisa, a Timeline, um cartão Compacto de uma linha, a linha do Mínimo, as tarefas que ele acompanha e uma Agenda cuja barra de navegação de calendário fica acima de um bloco de data por dia](../../../assets/docs/annuals-card-summary.png)

## Tamanho do cartão

Um cartão em uma visualização de **seções** pode ser redimensionado: abra o editor dele, escolha a aba **Layout**, e um controle deslizante define a largura em doze avos da seção, enquanto o outro define a altura em linhas de 56px. O cartão ocupa exatamente o que recebe. A altura segue o conteúdo até você fixar um número de linhas - **altura automática** - porque é isso que este cartão é: uma lista tão longa quanto os eventos que contém. Fixado mais baixo do que seus eventos, a lista rola dentro da altura que tem.

O mínimo é **uma linha** e **seis de doze colunas** no layout em lista: abaixo de cerca de 240px, as linhas começam a ultrapassar a própria largura e os nomes quebram até o cartão ficar com o dobro da altura. A **Timeline** pede quatro, já que é um único eixo horizontal que se mantém bem em larguras muito menores.

![Um cartão de lista alto recolhido depois de cinco eventos, com uma seta abaixo deles, um cartão Timeline e um cartão de uma linha de altura mostrando um único evento](../../../assets/docs/annuals-card-flexible-sizing.png)

**Recolher o restante** (Layout → **Visualização em lista**) mostra apenas os primeiros eventos e põe o restante atrás de uma seta, com **Eventos visíveis** dizendo quantos ficam antes dela - três, a menos que você diga outra coisa. Os demais nem são construídos até que a seta seja tocada, então uma lista longa atrás da dobra não custa nada. A seta fica abaixo da lista e não dentro dela, e permanece no lugar enquanto a lista rola acima. Tocá-la é só um modo de olhar, não uma configuração: nunca é gravado no dashboard, então expandir um cartão no seu celular não o expande para os outros. Só no layout em lista - a [Timeline](../card-timeline/) já tem seus próprios **Detalhes** sob o eixo.

**Mínimo (uma linha, bordas estreitas)** fica logo abaixo de *Compacto* nessa mesma aba e é oferecido enquanto Compacto está ativado. Ele reduz as bordas do próprio cartão de 16px para 6px e o espaçamento da linha de 6px para 2px, e é isso que faz uma única linha caber em um cartão com uma linha de grade de altura - só as bordas habituais ocupam mais da metade dela, e uma linha com ícone precisa de 42px dos 56. A linha é centralizada na altura que sobra, em vez de ficar pendurada na borda superior. As duas reduções são para um cartão que mostra **um evento**: com mais, o restante é cortado ou precisa ser rolado, exatamente como antes.

## Cartão Calendário nativo

Adicione um **cartão Calendário** apontado para uma ou mais das entidades `calendar.annuals_<type>` para ter uma visualização de calendário nativa:

![Os calendários por tipo](../../../assets/docs/calendars.png)

**As entidades `calendar.annuals_*` do próprio Annuals funcionam exatamente como qualquer outro calendário do Home Assistant** - coloque-as no cartão Calendário nativo ou em qualquer outro cartão personalizado que aceite entidades de calendário. **Ou faça o contrário:** use o cartão de dashboard do próprio Annuals e traga seus calendários *existentes* (Google, CalDAV, Calendário local, ...) para o lado dos eventos do Annuals no mesmo cartão - veja [Calendários externos](../card-settings/#calendários-externos).
