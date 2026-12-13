---
title: "Configurações do Annuals"
description: "Marcos, listas de tarefas, importação, exportação e remoção em um só lugar."
---

Algumas ferramentas que valem para todos os eventos - limites dos marcos, associação com listas de tarefas, importação/exportação em massa, traduções dos nomes de feriados e remoção em massa - ficam em um só lugar, separadas de qualquer evento individual: a **entrada do hub "Configurações do Annuals"**, criada na [configuração inicial](../setup/). Encontre-a em **Configurações → Dispositivos e serviços → Annuals** e clique em **Configurar**:

![Menu do hub Configurações do Annuals](../../../assets/docs/annuals-settings-summary.png)

## Configurações de Annual (marcos automáticos)

Além da marca manual **VIP Annual** ([Adicionar um evento](../events/)), o Annuals pode marcar automaticamente um evento como **Important** com base no número da próxima ocorrência - por exemplo, um 18º, 30º ou 50º aniversário, ou um 25º aniversário de casamento. Isso é calculado por tipo de evento a partir de uma lista de números de ocorrência que são marcos, editável em **Configurações do Annuals → Configurar → Configurações de Annual**.

Cada tipo de evento tem sua própria lista de números de ocorrência separados por vírgula (por exemplo, `18,21,30,40,50,60,65,70,75,80,85,90,95,100` para aniversários), já preenchida com padrões culturais razoáveis - números redondos mais os aniversários tradicionalmente "especiais", passos de 5 anos para aniversários de trabalho e assim por diante. Edite um campo para mudar seus marcos, ou esvazie-o por completo para desativar a detecção de "Important" para esse tipo. Os eventos de Dia do nome e Personalizado não têm convenção cultural, por isso vêm vazios (nunca automaticamente "Important"), a menos que você defina sua própria lista.

`vip` e `important` estão disponíveis como atributos do sensor (veja [Entidades criadas](../entities/)) e ambos alimentam os filtros e emblemas do [cartão de dashboard próprio](../card/) - VIP é uma marca manual e permanente em um evento; Important é automático e só vale no ano específico em que um marco é alcançado.

O mesmo formulário termina com um campo **Listas de tarefas**, que escolhe as listas `todo.*` cujas tarefas ainda em aberto devem sinalizar um evento. Cada sensor de evento traz então um atributo `todo` (veja [Entidades criadas](../entities/)) - `true` enquanto houver ao menos uma tarefa em aberto associada a ele, `false` caso contrário - para que um template, uma automação ou qualquer outro cartão possa reagir a "este evento ainda tem algo a fazer" sem passar pelo cartão do Annuals. Uma tarefa é associada da mesma forma que o [cartão de dashboard](../card-settings/#tarefas) a associa: primeiro pela data de vencimento, depois por seu próprio texto citar ou não o evento (nome completo, nome, tipo, número da ocorrência), e uma tarefa que serve igualmente bem a dois eventos fica sem associação. O atributo é atualizado sempre que uma das listas escolhidas muda, e de novo depois da meia-noite, quando a próxima data de cada evento avança; deixe o campo vazio para desativá-lo, e `todo` é simplesmente `false` em todo lugar.

Este campo é de propósito separado da opção **Tarefas** do próprio cartão de dashboard: este fica no servidor e é compartilhado por tudo o que lê o sensor, enquanto o do cartão vale por cartão e também lhe entrega as próprias tarefas, de que ele precisa para oferecer a conclusão delas. Em geral os dois são definidos com as mesmas listas, mas nenhum exige o outro.

## Importar eventos

![Seletor da fonte de importação de eventos](../../../assets/docs/annuals-settings-import.png)

Escolha uma fonte para importar - útil para trazer de uma vez uma lista de contatos inteira, um calendário ou os feriados de um país, em vez de adicionar os eventos um a um:

- **[CSV](../import-csv/)** - um arquivo de planilha simples, uma linha por evento.
- **[Calendário ICS](../import-calendar/#calendário-ics)** - um calendário de "aniversários" exportado.
- **[vCard](../import-calendar/#arquivo-vcard-vcf)** - um cartão de contato exportado, com os aniversários ou todas as outras datas do contato (datas comemorativas, ...).
- **[Feriados](../holidays/)** - os feriados de um país inteiro (e, opcionalmente, de um estado/província).
- **[Bolsas de valores](../stock-exchange/)** - os dias em que uma bolsa fica fechada e os dias em que fecha mais cedo.

## Exportar eventos para CSV

Gera um CSV de todos os eventos que você adicionou ou importou de um arquivo CSV, ICS ou vCard, pronto para ser importado de novo sem mudanças ou guardado como backup - veja [Exportar eventos](../export/).

## Remover eventos

Remove apenas os eventos que uma determinada fonte realmente criou - **Importados de ICS**, **Importados de vCard**, **Feriados** ou **Bolsas de valores** - sem tocar em eventos adicionados manualmente, em eventos importados de CSV nem em eventos de qualquer outra fonte. A página de cada importação explica a própria opção de remoção no contexto dela. Os feriados podem ser removidos em lotes por país/região, vários de uma vez ou todos de uma só vez.

## Excluir todos os dados do Annuals

Remove permanentemente todas as entradas de evento, os calendários compartilhados e o próprio hub - a integração inteira e tudo o que ela criou. Exige a confirmação de uma tela de aviso antes que algo seja excluído; isso não pode ser desfeito.
