---
title: "Importar um calendário ou contatos"
description: "Trazer eventos de um calendário ICS ou de um arquivo vCard."
---

## Calendário ICS

1. **Envie** o arquivo `.ics`. Só são lidas entradas de dia inteiro; entradas com horário (que não são do tipo aniversário) são puladas automaticamente.
2. **Configurações** - três, todas opcionais:
   - **Trocar nome por sobrenome em todas as entradas** de uma vez, para um calendário de origem que lista o sobrenome primeiro.
   - **Usar o ano encontrado na descrição de cada entrada em vez da sua data inicial.** Muitos calendários de "aniversários" exportados põem em todos os eventos um ano fixo fictício e escondem o ano de nascimento verdadeiro como texto na descrição, por exemplo "nascido em 1985". Esta opção procura ali um ano plausível e o usa sempre que encontra um; caso contrário, recorre ao ano da data inicial.
   - **Tipo de evento** com que importar - Aniversário por padrão.
3. **Revisão** - cada entrada, uma página por vez em listas de contatos grandes, com a divisão proposta de nome/sobrenome (no último espaço, por exemplo "Anna Maria Miller" → nome "Anna Maria", sobrenome "Miller") e o próprio aniversário, tudo já preenchido e editável, além de uma caixa de seleção para deixar de fora qualquer entrada que você não queira. Um campo **Voltar à página anterior** no topo retorna à página anterior, ou à etapa Configurações a partir da primeira página, sem perder nada do que já foi informado. Os rótulos dos campos desta página são mostrados apenas em inglês, seja qual for o seu idioma.

Se o dia/mês e o nome de uma entrada coincidem com os de um evento que você já tem (do mesmo tipo), ela é sinalizada como possível duplicado ali mesmo na etapa de revisão, com o nome da entrada existente - deixe a caixa "criar como nova entrada" desmarcada para atualizar essa entrada existente em vez de adicionar uma segunda, ou marque-a para manter as duas lado a lado.

Como na importação de CSV, executar isto de novo mais tarde para o mesmo calendário atualiza no lugar as entradas que correspondem exatamente (por tipo + dia/mês + nome) em vez de criar duplicados - e tudo o que a etapa de revisão não pegou sempre pode ser corrigido depois pelo próprio botão **Configurar** daquela entrada, como em qualquer evento adicionado manualmente.

## Arquivo vCard (.vcf)

Encontre a **entrada do hub "Configurações do Annuals"**, clique em **Configurar** e escolha **"Importar eventos" → "vCard"** - isso abre primeiro uma escolha entre dois caminhos:

- **Importar aniversários** - o assistente é idêntico ao da importação de ICS - envio, depois configurações (trocar nome por sobrenome, escolher o tipo de evento), depois a revisão em páginas com nome/data editáveis, detecção de duplicados, a escolha entre "criar como nova" e "atualizar a existente" e o campo **Voltar à página anterior**. Só são lidos contatos com um aniversário definido - todo o resto é pulado.
- **Importar outras datas (datas comemorativas, ...)** - lê todas as datas de um contato *exceto* o aniversário: o campo padrão "Anniversary", mais qualquer data com rótulo personalizado que o seu aplicativo de contatos permita adicionar por contato (por exemplo, "Anniversary", "Other" ou um rótulo digitado à mão). Como nem todas são o mesmo tipo de evento, não há um único tipo de evento a escolher de antemão - a etapa de configurações oferece só a troca dos nomes, e cada entrada na revisão tem seu próprio seletor de tipo de evento, que por padrão fica em Aniversário de casamento para tudo o que tem o rótulo "Anniversary" e em Personalizado para o resto (o rótulo detectado aparece ao lado de cada entrada, para que um palpite errado seja fácil de ver e corrigir).

Executar qualquer um dos caminhos de novo mais tarde para os mesmos contatos/datas atualiza no lugar as entradas que correspondem exatamente, como na importação de ICS/CSV.
