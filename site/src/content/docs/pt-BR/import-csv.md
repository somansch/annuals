---
title: "Importar um arquivo CSV"
description: "As colunas do arquivo, importá-lo de novo e importar de forma programada."
---

Encontre a **entrada do hub "Configurações do Annuals"** em **Configurações → Dispositivos e serviços → Annuals**, clique em **Configurar** e escolha **"Importar eventos" → "CSV"**. A importação é útil para trazer uma lista de contatos inteira de uma vez, em vez de adicionar os eventos um a um.

O arquivo precisa de uma linha de cabeçalho com estas colunas:

| Coluna | Obrigatória | Descrição |
|---|---|---|
| `name` | Sim | De quem é o evento. |
| `type` | Sim | Uma das chaves internas em inglês, sem diferenciar maiúsculas de minúsculas: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Sempre em inglês, seja qual for o seu idioma - rótulos traduzidos não são aceitos aqui. |
| `day`, `month` | Sim | A data que se repete. |
| `year` | Não, mas obrigatória para `one_time` | Deixe vazio se for desconhecido - não permitido em linhas `one_time`, veja [Adicionar um evento](../events/). |
| `icon` | Não | Um nome de ícone MDI (por exemplo, `mdi:cake-variant`) para substituir o padrão do tipo. |
| `vip` | Não | Aceita `1`/`true`/`yes`/`y`/`x` (sem diferenciar maiúsculas de minúsculas) para marcar o evento como VIP. Caso contrário, deixe vazio ou omita a coluna. |
| `deceased` | Não | Os mesmos valores de `vip`, em `birthday`, `name_day`, `pet_birthday` e `wedding_anniversary`: um dia de alguém que faleceu - veja [Dias de pessoas falecidas](../special-days/#dias-de-pessoas-falecidas). Ignorada em todos os outros tipos. |
| `last_name` | Não | Mantido separado de `name` - veja [Adicionar um evento](../events/). |
| `end_date` | Não | Apenas linhas `one_time` - uma data ISO `YYYY-MM-DD` posterior à data da própria linha, que a transforma em um evento de vários dias (veja [Eventos que duram vários dias](../one-time/#eventos-que-duram-vários-dias)). |
| `nth`, `weekday` | Não | Apenas linhas `custom`, e só as duas juntas - a regra de repetição descrita em [Datas que são uma regra, não um dia](../events/#datas-que-são-uma-regra-não-um-dia). `nth` vai de `1` a `4`, ou `-1` para a última do mês; `weekday` vai de `0` para segunda-feira a `6` para domingo. O `month` da própria linha é o mês ao qual a regra se aplica, e o `day` dela então não é lido. |
| `person` | Não | Apenas os sete tipos anuais - o ID de uma entidade `person.*` cuja foto representa o evento, veja [Adicionar um evento](../events/). |
| `interval`, `interval_unit` | Não | Apenas linhas `custom`, só as duas juntas e só com um `year` - o intervalo de repetição descrito em [Datas que se repetem a cada poucos meses ou anos](../events/#datas-que-se-repetem-a-cada-poucos-meses-ou-anos). `interval` é um número inteiro, `interval_unit` é `months` ou `years`. |
| `time`, `end_time` | Não | Apenas linhas `one_time` - `HH:MM`, veja [Um horário](../one-time/#um-horário). `end_time` precisa de um `time` e, em uma linha de um só dia, tem de ser depois dele. |
| `keep_after`, `keep_days` | Não | Apenas linhas `one_time` - `keep_after`, com os mesmos valores de `vip`, mantém o evento depois que ele termina, `keep_days` é o número de dias que ele então fica (vazio: até você excluí-lo), veja [Manter um evento depois da data](../one-time/#manter-um-evento-depois-da-data). |

Mantenha todas as colunas mesmo quando um valor estiver vazio - uma linha sem uma vírgula no final desloca os valores seguintes para a esquerda. Uma linha com uma célula a mais é lida sem ela. As células podem ser separadas por vírgulas, pontos e vírgulas ou tabulações - o que a linha de cabeçalho usar - então um arquivo salvo por uma planilha que grava pontos e vírgulas é importado como está.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Importar de novo o mesmo CSV mais tarde - por exemplo, um arquivo mantido de forma centralizada e sincronizado de forma programada - não cria eventos duplicados. Cada linha é comparada com as entradas existentes por tipo + dia/mês + nome (não por ano nem last_name, então corrigir um ano de nascimento errado ou preencher um sobrenome que faltava continua correspondendo à mesma pessoa); uma correspondência atualiza os dados daquele evento no lugar, em vez de adicionar um segundo. A única exceção é uma linha cujo sobrenome difere do que a entrada correspondente já tem: Anna Miller e Anna Smith, ambas nascidas em 3 de maio, são duas pessoas e continuam sendo dois eventos. Isso só vale para eventos importados de CSV - eventos adicionados manualmente nunca são alterados nem comparados em uma importação posterior.

Para importações programadas ou automatizadas (em vez de clicar pela interface a cada vez), chame a ação **`annuals.import_csv`** em uma automação, em um script ou em Configurações → Ferramentas → Ações. As mesmas colunas e o mesmo tratamento de duplicados da importação manual. Forneça o CSV como texto embutido ou como um caminho no host do HA:

**Importar de um caminho de arquivo**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importar de conteúdo embutido**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` precisa estar dentro de um diretório listado em `homeassistant: allowlist_external_dirs` no `configuration.yaml`. Combine isso com um **gatilho de horário** para manter sincronizado, de forma programada, um CSV mantido de forma centralizada, sem nenhum reenvio manual.
