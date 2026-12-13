---
title: "Blueprint de lembretes"
description: "Lembretes com antecedência, sem escrever nenhum YAML."
---

Um [blueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) de automação pronto para usar cobre o caso comum de "lembre-me com antecedência" sem que você precise escrever YAML:

[![Abrir sua instância do Home Assistant e mostrar o diálogo de importação de blueprint com um blueprint específico já preenchido.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Escolha** uma lista de eventos selecionada a dedo ou todos os eventos de um ou mais tipos (por exemplo, todos os aniversários e aniversários de casamento) - sem precisar listar entidades uma a uma nem atualizar a automação quando você adiciona um novo evento.
- **Filtre** por VIP e/ou Important, cada um definido de forma independente como "precisa ser" (must be) ou "NÃO pode ser" (must NOT be) - e, quando os dois estão ativos, escolha se precisam valer juntos (AND) ou se basta um deles (OR).
- **Eventos de vários dias** (Multi-day events): para um evento único com data de término (uma viagem de férias, uma conferência), conte até o dia em que começa, o dia em que termina ou os dois - cada um com os mesmos limites de "dias antes". O lembrete do fim recebe sua própria tarefa, para que concluir "fazer as malas" não engula o lembrete sobre a volta para casa.
- **Filtre feriados** por **categoria** (Oficial, Férias escolares, Bancário, …) (Public, School, Bank) e por qual **parte de um período de vários dias** pode lembrar - início, fim ou os dias individuais. Tudo aquilo a que o filtro não se aplica passa por ele, então *Oficial + Férias escolares* (Public + School) com *Início das férias* (Start of the break) lembra de todos os feriados oficiais e, das férias escolares, só no dia em que começam, e não em todos os quarenta e cinco dias. Os dois são simples filtros de restrição e ficam fora da lógica AND-OR de VIP/Important.
- **Várias antecedências** de uma vez, por exemplo `7,1,0` para uma semana antes, a véspera e o próprio dia - cada uma é um aviso único, não uma insistência repetida.
- **Notifique em qualquer lugar**, cada um em sua própria seção recolhível - combine à vontade:
  - **Notificação do aplicativo móvel** (Mobile App Notify): push para um ou mais dispositivos pelo Companion App, cada um com um botão "Done" para tocar - e com a foto da pessoa, quando o evento tem uma (veja **Pessoa** em [Adicionar um evento](../events/)).
  - **Notificações** (Notifications): aparecem no sino de notificações do próprio Home Assistant e/ou mantêm atualizado um ajudante de status para o dashboard (`input_text`), para um cartão Markdown/Entidade.
  - **Anúncio por texto para fala** (Text-to-Speech Announcement): fala o lembrete em um ou mais reprodutores de mídia por qualquer mecanismo de TTS - vários lembretes do mesmo dia são anunciados um depois do outro, nunca sobrepostos.
  - **Ações personalizadas** (Custom Actions): qualquer outra coisa com o editor de ações normal - e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, o que for.
- **Texto personalizável**: o título e a mensagem da notificação são templates que você pode editar, com variáveis para o nome do evento, o tipo, o número da ocorrência, os dias restantes e mais - o tipo de evento e a frase da contagem regressiva (`{{ ev_type }}`, `{{ reminder_message }}`) já vêm traduzidos para o idioma configurado no Home Assistant.
- **Acompanhamento opcional em uma lista de tarefas**: cada lembrete vencido vira uma tarefa em uma lista à sua escolha, com o título da notificação já montado como texto - a data/hora de vencimento e a descrição são definidas automaticamente a partir da data do próprio evento e da mensagem da notificação, então não há nada mais a preencher. Concluí-la (na lista, pelo botão "Done" da notificação no celular ou diretamente no [cartão de dashboard](../card-settings/#tarefas)) resolve o lembrete de vez: uma vez marcada, esse evento também é pulado por todos os canais acima e não é criado de novo por uma antecedência posterior nem por uma nova execução manual.

Veja as descrições dos campos do próprio blueprint (visíveis ao criar uma automação a partir dele) para os detalhes completos de cada opção.
