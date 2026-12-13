---
title: "Festivos"
description: "Importar los festivos de un país, las vacaciones escolares y los nombres en tu idioma."
---

Busca la **entrada del concentrador «Ajustes de Annuals»** en **Configuración → Dispositivos y servicios → Annuals**, haz clic en **Configurar** y elige **«Importar eventos» → «Festivos»**. Annuals usa la biblioteca de Python [`holidays`](https://pypi.org/project/holidays/) - que ya es una dependencia de esta integración, no una descarga aparte -, que abarca **más de 250 países y territorios y más de 150 idiomas** para los nombres de los festivos, así que los de la mayoría de los países están disponibles desde el principio. El selector ofrece los 249 que reconoce el propio selector de países de Home Assistant: el Reino Unido aparece como `GB` (su código ISO) en lugar del alias `UK` de la biblioteca, y Kosovo no está disponible porque no tiene ningún código oficial de dos letras.

El asistente tiene tres pasos:

1. **País** - elige de la lista completa que admite la biblioteca `holidays`.
2. **Qué importar para ese país** - cinco opciones:
   - **Qué fecha**: la **fecha real** de cada festivo, la **fecha trasladada** en que se celebra en la práctica, o ambas como eventos separados. De forma predeterminada, solo la real. Muchos países trasladan un festivo que cae en fin de semana a un día laborable cercano: un festivo federal de EE. UU. que cae en sábado se celebra el viernes anterior.
   - **Qué partes de un período de varios días**, para los países que los tienen; consulta [Vacaciones escolares](#vacaciones-escolares-y-otros-períodos-de-varios-días) más abajo.
   - **Comunidades/provincias**: déjalo vacío para importar solo los festivos nacionales; si eliges algunas, se añaden los festivos propios de esas regiones.
   - **Categorías** como `public`, `bank`, `school` o `catholic`. Cuáles se ofrecen depende por completo de lo que proporcionen los datos de festivos de ese país; consulta la tabla de abajo.
   - **Idioma** de los nombres de los festivos, que también depende del país.

   Algunas categorías solo existen para algunas regiones: *Opcional (mujeres)* de la India es exclusiva de Himachal Pradesh, y las vacaciones escolares de Alemania van por estado federado. Si la eliges sin una de esas regiones, el paso lo dice y nombra las regiones que tienen alguna, en lugar de continuar e importar nada.
3. **Qué festivos** - todos los festivos que resultan de esas opciones, cada uno con su próxima fecha (`Thanksgiving Day - 26.11.2026`), en el orden en que llegan y con una casilla para cada uno. Solo se importan los marcados. Cuando se eligen varias categorías, la categoría de cada festivo aparece detrás entre paréntesis. Desmarcar un festivo que ya está en Annuals lo deja como está; para quitarlo está **Eliminar eventos → Festivos**.

Un festivo que celebra todo el país se guarda **una sola vez**, sin región, por muchas regiones de ese país que importes; solo los festivos propios de una región se guardan por región. Así, al importar California y Utah obtienes un solo Thanksgiving, más Cesar Chavez Day para California y Pioneer Day para Utah.

| Categoría | Significado |
|---|---|
| Oficial | Festivos nacionales establecidos por ley |
| Bancario | Específicamente festivos bancarios |
| Administrativo | Oficinas públicas o administrativas cerradas |
| Vacaciones escolares | Vacaciones escolares (de varios días, p. ej. las de verano; consulta [Vacaciones escolares](#vacaciones-escolares-y-otros-períodos-de-varios-días)) |
| Opcional | Festivos opcionales o discrecionales |
| Opcional (mujeres) | Festivos opcionales solo para empleadas (India: Himachal Pradesh - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| No oficial | Se celebra, pero sin obligación legal |
| De facto | Se celebra en la práctica en todo el país, sin rango legal formal (p. ej. Suiza, Suecia) |
| Media jornada | Festivo de media jornada |
| Fuerzas armadas | Celebraciones propias del ejército |
| Día laborable | Día de trabajo pese a estar junto a un festivo (día de recuperación) |
| Católico / Cristiano / Protestante / Ortodoxo / Judío / Islámico / Hindú / Sabeo / Yazidí | Celebraciones religiosas |
| Albanés / Armenio / Bosnio / Romaní / Serbio / Turco / Valaco | Celebraciones de comunidades étnicas o minoritarias (sobre todo el calendario multiétnico de Macedonia del Norte) |

Las categorías que se ofrecen para un país concreto dependen por completo de los datos que la biblioteca `holidays` tenga de él: la mayoría solo tiene Oficial (y quizá Bancario/Vacaciones escolares); las étnicas y de minorías de arriba son excepciones poco frecuentes de países concretos.

Si repites el asistente más tarde para el mismo país (y la misma subdivisión), se actualizan los eventos marcados que ya existen en lugar de crear duplicados. Un festivo que el país haya añadido desde entonces aparece en la lista sin marcar; márcalo para añadirlo. El resultado dice cuál es cuál, p. ej. `16 holiday event(s) queued for US (7 new, 9 updated)`. Un festivo se identifica por su nombre en el idioma predeterminado de la propia biblioteca, sin distinguir mayúsculas y minúsculas: esa biblioteca cambia de vez en cuando las mayúsculas de un nombre y nada más (cinco de los diez festivos oficiales neerlandeses cambiaron así entre dos versiones), lo que antes hacía que una nueva importación añadiera una segunda copia de cada uno. Donde ya exista una pareja así, el primer arranque tras actualizar a v3.2.0 conserva la grafía con mayúscula, traslada a ella los nombres de festivo que hayas escrito y elimina la otra, nombrando ambas en el registro.

Elegir **varias categorías a la vez siempre ha producido una sola entrada por festivo** cuando cubren la misma fecha: la biblioteca clasifica un festivo legal tanto en *public* como en *government*, a menudo con un nombre distinto en cada una. Desde v3.2.0 esto también vale cuando las categorías se importan una detrás de otra, y frente a las categorías ya importadas: **gana la oficial**. Un festivo oficial sustituye a lo que haya en su fecha, una importación de otra categoría se omite donde algo ya la cubre, y entre dos categorías no oficiales se queda la importada primero. Las vacaciones escolares de varios días quedan fuera de esto, igual que la entrada *(observed)* de un festivo, que está separada a propósito de la literal.

## Vacaciones escolares y otros períodos de varios días

![Una tarjeta con el inicio y el fin de las vacaciones escolares de dos estados federados alemanes, más el inicio y el fin de un viaje de vacaciones de varios días](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

La mayoría de los festivos son de un solo día. Las vacaciones escolares no, y la importación las trata como los períodos que son. Tres casillas deciden qué obtienes, en cualquier combinación:

| Opción | Crea | Predeterminado |
|---|---|---|
| **Importar el primer día de las vacaciones** | `Summer Break (start)` | Activado |
| **Importar el último día de las vacaciones** | `Summer Break (end)` | Desactivado |
| **Importar cada día de las vacaciones** | `Summer Break (day 1)` … `(day 45)`, un evento por cada uno | Desactivado |

Estos sufijos se traducen al idioma del propio Home Assistant: un servidor en alemán escribe `(Beginn)`, `(Ende)`, `(Tag 3)`. El texto queda fijado al crear la entrada, así que cambiar después el idioma del servidor no cambia el nombre de los eventos que ya tienes.

Las opciones solo aparecen para los países cuyos datos de festivos contienen realmente esos períodos; en la práctica, los pocos que tienen la categoría **Vacaciones escolares**. Todo lo demás se importa exactamente como antes.

**El primer y el último día se calculan, no se toman de los datos.** Un calendario escolar solo incluye días lectivos: las vacaciones de otoño de 2026 de Baviera figuran como del lunes 2 al viernes 6 de noviembre. Pero el colegio termina el viernes anterior y se reanuda el lunes siguiente, así que las vacaciones van en realidad del sábado 31 de octubre al domingo 8 de noviembre, y eso es lo que se importa. El primer día se encuentra contando hacia atrás por el fin de semana y los festivos contiguos, y el último contando hacia delante de la misma forma. El fin de semana se toma del propio país en lugar de suponer que es sábado y domingo, así que el de viernes y sábado de Israel también da las fechas correctas. Un festivo junto a unas vacaciones también se incorpora: unas vacaciones de Berlín que figuran solo como el viernes después de la Ascensión se importan de jueves a domingo, porque el jueves es la Ascensión.

**Un mismo nombre puede abarcar varias vacaciones.** Baviera registra tanto sus vacaciones de febrero como las de Pascua como `Oster-/Frühjahrsferien`; todos los estados federados alemanes registran el final de unas vacaciones de Navidad y el comienzo de las siguientes como `Weihnachtsferien`. Por eso las vacaciones se detectan como series de días consecutivos y no por el nombre, y unas que pasan por Año Nuevo siguen siendo unas solas en lugar de dividirse el 1 de enero. Un festivo *dentro* de las vacaciones tampoco las divide, aunque no sea día lectivo y por tanto no figure: las de Pascua de Baden-Wurtemberg tienen en medio el Viernes Santo, un fin de semana y el Lunes de Pascua. Solo un día laborable normal entre medias las convierte en dos.

**Los nombres unidos se separan.** Cuando dos vacaciones comparten un nombre compuesto, cada una recibe el suyo: `Oster-/Frühjahrsferien` se convierte en `Osterferien` y `Frühjahrsferien`, y en inglés `Easter/Spring Break` se convierte en `Easter Break` y `Spring Break`. Qué mitad corresponde a qué vacaciones lo deciden los festivos que estas contienen realmente, nunca el orden en que están escritas las mitades: Baviera escribe primero la de Pascua, pero sus vacaciones *posteriores* son las de Pascua y las de febrero son las de primavera. Unas vacaciones sin ningún festivo reciben la mitad que ningún festivo ancla en ninguna parte; así es como las de febrero de Baviera y las de marzo de Hamburgo acaban siendo ambas `Frühjahrsferien`. Cuando un idioma forma el compuesto al revés - el ucraniano y el tailandés ponen primero la palabra común y separan el final con la barra -, el nombre se deja entero en lugar de dividirlo mal. Las vacaciones que no se pueden distinguir así conservan el nombre unido, numerado `(2)`, `(3)`.

La captura de arriba es una sola tarjeta que muestra todo esto a la vez: las vacaciones escolares de Baviera y Baden-Wurtemberg importadas con el **primer día** y el **último día** marcados, más un viaje de vacaciones de varios días ([Eventos que abarcan varios días](../one-time/#eventos-que-abarcan-varios-días)) y, en *Vacation*, un evento puntual normal de un solo día que no lleva sufijo porque no hay nada que distinguir. Dos detalles merecen mención:

- **Los dos estados difieren donde realmente difieren.** Sus vacaciones de otoño empiezan con una semana de diferencia (24 oct frente a 31 oct) y las de Navidad con un día de diferencia (23 dic frente a 24 dic), así que siguen siendo filas separadas. Pero las dos de Navidad *terminan* el mismo domingo, y con *Combinar festivos compartidos por varios países* activado, esa única fila muestra los dos lugares: `DE (Baden-Württemberg) · DE (Bayern)`. La combinación se hace por cada parte de las vacaciones, no por vacaciones.
- **Todas las fechas están calculadas, ninguna figura en los datos.** Sáb 24 oct, sáb 31 oct, dom 1 nov, dom 8 nov: todos son días de fin de semana, ninguno es día lectivo y ninguno está en la base de datos de festivos. Son los días en que el colegio termina y se reanuda de verdad.

> **Nota:** Si importaste vacaciones escolares con una versión anterior, vuelve a importar el mismo país y la misma región: esas entradas se actualizan sin crear otras nuevas y pasan del primer día lectivo registrado al día en que realmente termina el colegio. No se duplica nada y no hace falta quitar nada antes.

## Nombres de festivos en tu idioma

Cada festivo importado conserva el nombre con el que se importó. Si la biblioteca `holidays` no tiene traducción para tu idioma, o si simplemente quieres otro texto, abre **Configurar** en ese festivo y elige **Nombre y traducciones**: elige un idioma, escribe el nombre y listo. El nombre importado también se puede editar, así que `Assumption Day` puede pasar a ser `Assumption of Mary`.

Un día bursátil tiene ahí dos campos, uno por texto: su **Nombre**, el estado del mercado (`European Central Bank closed`), rellenado con la forma en que Annuals lo expresa en el idioma que has elegido, y su **Motivo**, el festivo en el que cae (`New Year's Day`). La tarjeta muestra cada uno en el idioma de quien la mira cuando has escrito uno.

Estos nombres se exportan y se vuelven a importar en su propio CSV, separado de la exportación de eventos: **Configurar → Traducciones de festivos**. Solo aparecen los festivos a los que realmente has dado un nombre. Sus columnas son `country,subdivision,category,holiday_key,observed,language,name,status`; en un día bursátil `name` es su motivo y `status` su propio nombre, en un festivo `status` queda vacío. Un archivo de antes de que existiera `status` se importa como siempre.

Dar el mismo nombre a las versiones de un festivo en varios países permite además que la tarjeta las reúna en una sola fila; consulta [Festivos de varios lugares](../card-settings/#festivos-de-varios-lugares).
