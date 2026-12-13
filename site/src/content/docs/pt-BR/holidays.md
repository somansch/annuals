---
title: "Feriados"
description: "Importar os feriados de um país, as férias escolares e os nomes no seu idioma."
---

Encontre a **entrada do hub "Configurações do Annuals"** em **Configurações → Dispositivos e serviços → Annuals**, clique em **Configurar** e escolha **"Importar eventos" → "Feriados"**. O Annuals usa a biblioteca Python [`holidays`](https://pypi.org/project/holidays/) - que já é uma dependência desta integração, não um download à parte - e que cobre **mais de 250 países e territórios e mais de 150 idiomas** para os nomes dos feriados, de modo que os feriados da maioria dos países estão disponíveis de imediato. O seletor oferece os 249 deles que o seletor de países do próprio Home Assistant reconhece - o Reino Unido aparece como `GB` (seu código ISO) em vez do alias `UK` da biblioteca, e o Kosovo não está disponível porque não tem nenhum código oficial de duas letras.

O assistente tem três etapas:

1. **País** - escolha na lista completa que a biblioteca `holidays` suporta.
2. **O que importar para esse país** - cinco escolhas:
   - **Qual data**: a **data real** de cada feriado, a **data observada** na prática ou as duas como eventos separados. Por padrão, só a real. Muitos países deslocam um feriado que cai em um fim de semana para um dia útil próximo - um feriado federal dos EUA que cai no sábado é observado na sexta-feira anterior.
   - **Quais partes de um período de vários dias**, para os países que os têm - veja [Férias escolares](#férias-escolares-e-outros-períodos-de-vários-dias) abaixo.
   - **Estados/províncias**: deixe vazio para ter apenas os feriados nacionais; escolher alguns acrescenta os feriados próprios dessas regiões.
   - **Categorias** como `public`, `bank`, `school` ou `catholic`. Quais são oferecidas depende inteiramente do que os dados de feriados daquele país fornecem - veja a tabela abaixo.
   - **Idioma** dos nomes dos feriados, que também depende do país.

   Algumas categorias só existem para algumas regiões - *Opcional (mulheres)*, da Índia, é só de Himachal Pradesh, e as férias escolares da Alemanha são por estado. Quando escolhidas sem uma dessas regiões, a etapa diz isso e cita as regiões que têm alguma, em vez de seguir adiante e não importar nada.
3. **Quais feriados** - todos os feriados que essas escolhas produzem, cada um com sua próxima data (`Thanksgiving Day - 26.11.2026`), na ordem em que acontecem, e uma caixa de seleção para cada um. Só os marcados são importados. Quando várias categorias são escolhidas, a categoria de cada feriado vem entre parênteses. Desmarcar um feriado que já está no Annuals o deixa como está; para remover existe **Remover eventos → Feriados**.

Um feriado que o país inteiro observa é gravado **uma vez**, sem região, não importa quantas regiões desse país você importe; só os feriados que são exclusivos de uma região são mantidos por região. Assim, importar California e Utah dá a você um só Thanksgiving, mais o Cesar Chavez Day para California e o Pioneer Day para Utah.

| Categoria | Significado |
|---|---|
| Oficial | Feriados nacionais estabelecidos por lei |
| Bancário | Especificamente feriados bancários |
| Administração pública | Repartições públicas/administrativas fechadas |
| Férias escolares | Férias/recessos escolares (vários dias, por exemplo férias de verão - veja [Férias escolares](#férias-escolares-e-outros-períodos-de-vários-dias)) |
| Opcional | Feriados opcionais/facultativos |
| Opcional (mulheres) | Feriados opcionais apenas para funcionárias (Índia: Himachal Pradesh - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Não oficial | Observado, mas não exigido por lei |
| De facto | Observado na prática em todo o país, sem status legal formal (por exemplo, Suíça, Suécia) |
| Meio período | Feriado de meio período |
| Forças armadas | Datas específicas dos militares |
| Dia útil | Um dia de trabalho apesar de cair perto de um feriado (dia de compensação) |
| Católico / Cristão / Protestante / Ortodoxo / Judaico / Islâmico / Hindu / Sabeu / Yazidi | Celebrações religiosas |
| Albanês / Armênio / Bósnio / Romani / Sérvio / Turco / Valaco | Celebrações de comunidades étnicas/minoritárias (principalmente do calendário multiétnico da Macedônia do Norte) |

Quais categorias são oferecidas para um determinado país depende inteiramente do que os dados desse país na biblioteca `holidays` fornecem - a maioria só traz Oficial (e talvez Bancário/Férias escolares); as étnicas e as específicas de minorias acima são exceções raras, próprias de alguns países.

Executar o assistente de novo mais tarde para o mesmo país (e subdivisão) atualiza os eventos marcados que já existem, em vez de criar duplicados. Um feriado que o país acrescentou desde então aparece na lista desmarcado - marque-o para adicioná-lo. O resultado diz qual é qual, por exemplo `16 holiday event(s) queued for US (7 new, 9 updated)`. Um feriado é reconhecido pelo nome no idioma padrão da própria biblioteca, sem diferenciar maiúsculas de minúsculas - essa biblioteca às vezes reescreve as maiúsculas de um nome e nada mais (cinco dos dez feriados oficiais holandeses mudaram assim entre duas versões), o que antes fazia uma nova importação adicionar uma segunda cópia de cada um. Onde um par desses já existe, a primeira inicialização depois da atualização para a v3.2.0 mantém a grafia com maiúsculas, passa para ela os nomes de feriado que você digitou e remove a outra, citando as duas no log.

Escolher **várias categorias de uma vez sempre produziu uma entrada por feriado** quando elas cobrem a mesma data - a biblioteca registra um feriado legal tanto em *public* quanto em *government*, muitas vezes com um nome diferente em cada uma. Desde a v3.2.0, isso também vale quando as categorias são importadas uma depois da outra e em relação às categorias já importadas: **public tem prioridade**. Um feriado oficial substitui o que mais houver na sua data, a importação de outra categoria é pulada onde algo já a cobre e, entre duas categorias que não sejam public, fica a importada primeiro. As férias escolares de vários dias ficam fora disso, assim como a entrada *(observed)* de um feriado, que é de propósito separada da entrada literal.

## Férias escolares e outros períodos de vários dias

![Um cartão que lista o início e o fim das férias escolares de dois estados alemães, além do início e do fim de uma viagem de férias de vários dias](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

A maioria dos feriados dura um só dia. As férias escolares não, e a importação as trata como os períodos que são. Três caixas de seleção decidem o que você recebe, em qualquer combinação:

| Opção | Cria | Padrão |
|---|---|---|
| **Importar o primeiro dia das férias** | `Summer Break (start)` | Ativado |
| **Importar o último dia das férias** | `Summer Break (end)` | Desativado |
| **Importar cada dia das férias** | `Summer Break (day 1)` … `(day 45)`, um evento cada | Desativado |

Esses sufixos são traduzidos para o idioma do próprio Home Assistant - um servidor em alemão escreve `(Beginn)`, `(Ende)`, `(Tag 3)`. O texto é fixado quando a entrada é criada, então trocar o idioma do servidor depois não renomeia os eventos que você já tem.

As opções só aparecem para países cujos dados de feriados realmente contêm esses períodos - na prática, os poucos que têm a categoria **Férias escolares**. Todo o resto é importado exatamente como antes.

**O primeiro e o último dia são calculados, não tirados dos dados.** Um calendário escolar lista apenas dias letivos: as férias de outono de 2026 da Baviera aparecem como de segunda, 2 de novembro, a sexta, 6 de novembro. Mas as aulas terminam na sexta-feira anterior e recomeçam na segunda-feira seguinte, então as férias vão de fato de sábado, 31 de outubro, a domingo, 8 de novembro - e é isso que é importado. O primeiro dia é encontrado contando para trás pelo fim de semana e pelos feriados adjacentes, e o último dia contando para a frente da mesma maneira. O fim de semana vem do próprio país em vez de se supor que seja sábado e domingo, de modo que o fim de semana de Israel, sexta-feira e sábado, também produz as datas certas. Um feriado ao lado das férias também é incluído: um recesso de Berlim listado como apenas a sexta-feira depois do Dia da Ascensão é importado de quinta a domingo, porque a quinta-feira é o Dia da Ascensão.

**Um nome pode abranger vários períodos.** A Baviera registra tanto suas férias de fevereiro quanto as de Páscoa como `Oster-/Frühjahrsferien`; todos os estados alemães registram o fim das férias de Natal de um ano e o início das seguintes como `Weihnachtsferien`. Por isso, os períodos são encontrados como sequências de dias consecutivos e não pelo nome, e férias que atravessam o Ano-Novo continuam sendo um só período em vez de serem divididas em 1º de janeiro. Um feriado *dentro* das férias também não as divide, mesmo não sendo um dia letivo e, por isso, não estando listado - as férias de Páscoa de Baden-Württemberg têm no meio a Sexta-feira Santa, um fim de semana e a segunda-feira de Páscoa. Só um dia útil comum entre eles os transforma em dois períodos.

**Nomes compostos são separados.** Quando dois períodos dividem um nome composto, cada um recebe o seu: `Oster-/Frühjahrsferien` se torna `Osterferien` e `Frühjahrsferien`, e em inglês `Easter/Spring Break` se torna `Easter Break` e `Spring Break`. Qual metade pertence a qual período é decidido pelos feriados que o período realmente contém, nunca pela ordem em que as metades são escritas - a Baviera escreve a Páscoa primeiro, mas o seu período *posterior* é o de Páscoa, e o de fevereiro é o de primavera. Um período sem nenhum feriado recebe a metade que nenhum feriado ancora; é assim que tanto as férias de fevereiro da Baviera quanto as de março de Hamburgo saem como `Frühjahrsferien`. Quando um idioma constrói o composto ao contrário - o ucraniano e o tailandês põem a palavra comum primeiro e separam o final com barra - o nome fica inteiro em vez de ser dividido de forma errada. Períodos que não podem ser distinguidos assim mantêm o nome composto, numerados `(2)`, `(3)`.

A captura de tela acima é um só cartão mostrando tudo isso de uma vez - as férias escolares da Baviera e de Baden-Württemberg importadas com **primeiro dia** e **último dia** marcados, mais uma viagem de férias de vários dias ([Eventos que duram vários dias](../one-time/#eventos-que-duram-vários-dias)) e, em *Vacation*, um evento único comum, de um só dia, que não traz sufixo porque não há nada a distinguir. Dois detalhes merecem atenção:

- **Os dois estados diferem onde realmente diferem.** As férias de outono deles começam com uma semana de diferença (24 de out. e 31 de out.) e as de Natal com um dia (23 de dez. e 24 de dez.), então essas continuam em linhas separadas. Mas as duas férias de Natal *terminam* no mesmo domingo e, com *Mesclar feriados compartilhados por vários países* ativado, essa única linha lista os dois lugares: `DE (Baden-Württemberg) · DE (Bayern)`. A mesclagem acontece por parte do período, não por período.
- **Cada data é calculada, nenhuma está listada.** Sáb., 24 de out., sáb., 31 de out., dom., 1º de nov., dom., 8 de nov. - todos dias de fim de semana, nenhum deles um dia letivo, nenhum deles no banco de dados de feriados. São os dias em que as aulas de fato terminam e recomeçam.

> **Observação:** Se você importou férias escolares com uma versão anterior, importe de novo o mesmo país e região: essas entradas são atualizadas no lugar e passam do primeiro dia letivo listado para o dia em que as aulas de fato terminam. Nada é duplicado, e nada precisa ser removido antes.

## Nomes de feriados no seu idioma

Cada feriado importado mantém o nome com que foi importado. Quando a biblioteca `holidays` não tem tradução para o seu idioma - ou quando você simplesmente quer outra formulação - use **Configurar** nesse feriado e escolha **Nome e traduções**: escolha um idioma, digite o nome, pronto. O nome importado também pode ser editado, então `Assumption Day` pode virar `Assumption of Mary`.

Um dia da bolsa tem ali dois campos, um para cada texto: o **Nome**, o estado do mercado (`European Central Bank closed`), já preenchido com a formulação do Annuals no idioma que você escolheu, e o **Motivo**, o feriado em que ele cai (`New Year's Day`). O cartão mostra cada um no idioma de quem o vê, onde você tiver escrito um.

Esses nomes vão e voltam por um CSV próprio, separado da exportação de eventos: **Configurar → Traduções de feriados**. Só aparecem nele os feriados aos quais você realmente deu um nome. As colunas são `country,subdivision,category,holiday_key,observed,language,name,status` - para um dia da bolsa, `name` é o motivo e `status` o próprio nome; para um feriado, `status` fica vazio. Um arquivo de antes de `status` existir é importado como sempre foi.

Dar o mesmo nome às versões de um feriado de vários países também permite que o cartão as reúna em uma só linha - veja [Feriados de vários lugares](../card-settings/#feriados-de-vários-lugares).
