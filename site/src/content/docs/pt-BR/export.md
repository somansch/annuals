---
title: "Exportar eventos"
description: "Um arquivo CSV dos seus eventos, pelas configurações ou por uma ação."
---

Encontre a **entrada do hub "Configurações do Annuals"** em **Configurações → Dispositivos e serviços → Annuals**, clique em **Configurar** e escolha **"Exportar eventos para CSV"** - o arquivo é gerado imediatamente, é oferecido um **link de download** (um arquivo de verdade, com exatamente as mesmas colunas da importação de CSV - veja [Importar um arquivo CSV](../import-csv/) - de modo que um arquivo recém-exportado pode ser importado de novo sem mudanças), e ele também é mostrado ali mesmo como bloco de código copiável, como alternativa. O arquivo baixado começa com uma marca de ordem de bytes UTF-8, para que uma planilha o abra com os nomes acentuados intactos; a importação o lê de qualquer forma. São incluídos apenas os eventos adicionados manualmente e os importados de CSV/ICS/vCard; os feriados importados não, importe-os de novo por [Importar feriados](../holidays/).

**Use Ctrl/Cmd+clique (ou clique com o botão direito → "Salvar link como") no link de download, não um clique simples** - a interface do próprio Home Assistant intercepta um clique simples em qualquer link dentro desse tipo de diálogo para sua navegação interna, o que nunca deixa o download acontecer. Isso também está escrito no próprio diálogo, como lembrete.

Para exportações programadas/automatizadas (por exemplo, um backup noturno), chame a ação **`annuals.export_csv`**. Ela sempre devolve o CSV como dados de resposta e, opcionalmente, o grava ao mesmo tempo em um arquivo no host do HA:

**Exportar e ler a resposta**

```yaml
action: annuals.export_csv
response_variable: export
```

**Exportar diretamente para um arquivo**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` precisa estar dentro de um diretório listado em `homeassistant: allowlist_external_dirs` no `configuration.yaml`, como na importação de CSV.
