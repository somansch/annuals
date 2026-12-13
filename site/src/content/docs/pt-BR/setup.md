---
title: "Configuração inicial"
description: "Da instalação ao primeiro evento em um dashboard."
---

Na primeira vez em que você vai a **Configurações → Dispositivos e serviços → Adicionar integração → "Annuals"**, é criada apenas a **entrada do hub "Configurações do Annuals"** com seus calendários compartilhados - sem formulário de evento, ainda sem nada a preencher. Adicione seus eventos depois, um de cada vez ou todos de uma vez ([Configurações do Annuals](../settings/)).

## Início rápido

1. **Instale** pelo [Marketplace (HACS)](../installation/#marketplace-hacs) (ou [manualmente](../installation/#manual)).
2. **Configurações → Dispositivos e serviços → Adicionar integração → "Annuals"** - isso só cria o hub compartilhado "Configurações do Annuals", ainda sem formulário de evento.
3. Abra o novo bloco **"Annuals"** e clique em **Adicionar entrada** para criar seu primeiro evento - um nome, um tipo (por exemplo, Aniversário) e um dia/mês (o ano é opcional) ([Adicionar um evento](../events/)). Repita para cada evento, traga uma lista inteira de uma vez pela importação de [CSV](../import-csv/), [ICS](../import-calendar/#calendário-ics) ou [vCard](../import-calendar/#arquivo-vcard-vcf), ou adicione os [feriados](../holidays/) de um país.
4. Adicione os eventos a um dashboard, de uma destas formas:
   - Coloque as entidades `calendar.annuals_*` criadas no [cartão Calendário nativo](../card/#cartão-calendário-nativo) ou em qualquer outro cartão existente que aceite entidades de calendário.
   - Ou use o [cartão de dashboard próprio](../card/), com uma visualização em lista, compacta ou em timeline feita para isso, e, se quiser, adicione ali também os calendários que você já tem ([Calendários externos](../card-settings/#calendários-externos)).
5. Quer ser lembrado com antecedência em vez de só consultar? Importe o [blueprint de lembretes](../blueprint/) incluído e crie uma automação a partir dele - sem precisar de YAML.
