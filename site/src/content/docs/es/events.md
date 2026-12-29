---
title: "Añadir un evento"
description: "Los tipos de eventos, sus campos, y las fechas que siguen una regla o un intervalo."
---

**Configuración → Dispositivos y servicios**, haz clic en la ficha de la integración **«Annuals»** para abrir la lista de entradas existentes y luego en **Añadir entrada**, una vez por evento. (Por **Añadir integración** solo pasas una vez, durante la [configuración inicial](../setup/); todos los eventos posteriores se añaden desde la ficha «Annuals».)

La primera pantalla pregunta **qué tipo de evento es**, porque de la respuesta depende lo que tiene que preguntar el formulario siguiente:

| | Clase | Abarca |
|---|---|---|
| 🎂 | **Una fecha anual de alguien** | Cumpleaños, Aniversario, Onomástica, Aniversario de boda, Aniversario de fallecimiento, Cumpleaños de mascota, Aniversario laboral |
| ⏳ | **Un evento puntual** | Evento puntual: una única fecha, que se elimina automáticamente una vez pasada salvo que la conserves |
| 🗓️ | **Un evento personalizado** | Personalizado: tu propia fecha anual, en un día o según una [regla](#fechas-que-son-una-regla-no-un-día) |

Cada clase recibe después un formulario solo con sus propios campos, en lugar de un único formulario con todos los campos y etiquetas que expliquen a qué tipos no se aplican. Al editar un evento más tarde se omite esta pantalla: el evento ya ha elegido su clase, así que **Configurar** abre directamente su formulario.

![La primera pantalla al añadir un evento, que ofrece una fecha anual de alguien, un evento puntual o un evento personalizado](../../../assets/docs/annuals-add-event.png)

| Campo | Descripción |
|---|---|
| **Nombre** | De quién es el evento (p. ej. «Anna»). Pasa a ser el título de la entrada y el nombre de la entidad (junto con el Apellido, si está puesto). |
| **Apellido** | Opcional, no se ofrece para los festivos. Permite mantener separados nombre y apellido: por ejemplo, usar solo el nombre en una tarjeta compacta y el nombre completo en otro sitio. Está disponible como los atributos de sensor `last_name` y `full_name` (nombre + apellido, o solo el nombre si no hay apellido), y como los marcadores `{last_name}`/`{full_name}` y tipos de columna propios en la [tarjeta de panel personalizada](../card/). |
| **Persona** | Opcional, solo en los siete tipos anuales. Una persona de Home Assistant cuya foto representa este evento: el sensor la lleva como su `entity_picture`, la [tarjeta de panel](../card/) la dibuja en lugar del icono y el [plano de recordatorios](../blueprint/) la adjunta a la notificación push. Una foto nueva en la persona es una foto nueva aquí. |
| **Tipo de evento** | Los tipos que abarca esta clase; cada uno recibe un icono adecuado y su propio calendario conjunto. Puntual y Personalizado abarcan un solo tipo cada uno, así que su desplegable dice cuál es en lugar de dar a elegir. Por la misma razón no se puede cambiar un evento de una clase a otra; elimínalo y vuelve a añadirlo. |
| **Día** / **Mes** | La fecha que se repite. Son campos separados a propósito en lugar de un selector de fecha: un selector te obligaría a retroceder mes a mes hasta un año de nacimiento como 1970. A un evento **Personalizado** se le puede dar una regla en lugar de un día - *el primer domingo de septiembre* -; consulta más abajo [Fechas que son una regla, no un día](#fechas-que-son-una-regla-no-un-día). |
| **Año** | Escríbelo directamente (el teclado en lugar de un selector). Opcional en un evento anual o personalizado: déjalo vacío si no lo sabes y el atributo `occurrence_number` queda oculto, ya que no se puede calcular sin un año de partida. Obligatorio en un **evento puntual**, que es una fecha exacta y no tiene ningún año desconocido que dejar vacío. |
| **Fecha de fin** | **Solo eventos puntuales**, opcional; consulta [Eventos que abarcan varios días](../one-time/#eventos-que-abarcan-varios-días). |
| **Hora** / **Hora de fin** | **Solo eventos puntuales**, opcional; consulta [Una hora del día](../one-time/#una-hora-del-día). |
| **Conservar tras la fecha** / **Días de conservación** | **Solo eventos puntuales**, opcional; consulta [Conservar un evento después de su fecha](../one-time/#conservar-un-evento-después-de-su-fecha). |
| **Posición en el mes** / **Día de la semana** | **Solo eventos personalizados**, opcional, los dos juntos; consulta [Fechas que son una regla, no un día](#fechas-que-son-una-regla-no-un-día). |
| **Se repite cada** / **…meses o años** | **Solo eventos personalizados**, opcional, los dos juntos; consulta [Fechas que se repiten cada pocos meses o años](#fechas-que-se-repiten-cada-pocos-meses-o-años). |
| **Sobrescribir icono** | Opcional. El selector de iconos nativo de Home Assistant. Déjalo vacío para usar el icono predeterminado del tipo. |
| **VIP Annual** | Opcional, desactivado de forma predeterminada. Marca este evento concreto como VIP, con independencia del tipo o del número de ocurrencia, p. ej. el cumpleaños de un familiar cercano que siempre quieres que resalte. Es solo una marca de visualización: la [tarjeta de panel personalizada](../card/) puede filtrar solo los VIP y mostrar una insignia distinta. |
| **Fallecido/a** | Opcional, desactivado de forma predeterminada, para cumpleaños, onomásticas, cumpleaños de mascotas y aniversarios de boda: la persona ha fallecido. El día se conserva y se marca: el sensor lleva `deceased: true`, su recordatorio dice *Habría sido hoy* y la tarjeta dice lo que habría sido el día. Consulta [Días de personas fallecidas](../special-days/#días-de-personas-fallecidas). |

| Tipo | Icono predeterminado |
|---|---|
| Cumpleaños | `mdi:cake-variant` |
| Aniversario | `mdi:calendar-star` |
| Onomástica | `mdi:calendar-account` |
| Aniversario de boda | `mdi:ring` |
| Aniversario de fallecimiento | `mdi:candle` |
| Cumpleaños de mascota | `mdi:paw` |
| Aniversario laboral | `mdi:briefcase` |
| Personalizado | `mdi:calendar-heart` |
| Evento puntual | `mdi:timer-sand` |

El **Evento puntual** es distinto de todos los demás tipos: no se repite nunca, por lo que su año es obligatorio (no opcional) y no tiene número de ocurrencia ni hito en Ajustes de Annual. Cuando su fecha ha pasado, se elimina automáticamente la medianoche siguiente, sin limpieza manual. Está pensado para una única fecha hasta la que quieres una cuenta atrás, p. ej. unas vacaciones familiares reservadas, que no tiene motivo para quedarse una vez pasada. Cuando sí lo tiene - una fecha desde la que contar los días transcurridos -, activa [Conservar tras la fecha](../one-time/#conservar-un-evento-después-de-su-fecha).

Otros dos tipos, **Festivo** y **Bolsa**, no se ofrecen en este formulario: un festivo no tiene un día/mes/año único propio (la fecha de un festivo cambia según el país y el año), así que solo se crea mediante [Importar festivos](../holidays/), y el día de una bolsa mediante [su propia importación](../stock-exchange/).

Para editar o quitar un evento después, busca su entrada en **Configuración → Dispositivos y servicios → Annuals** y usa **Configurar** (editar) o el menú «⋮» (eliminar).

Para añadir muchos eventos de una vez en lugar de uno a uno, consulta [Ajustes de Annuals](../settings/).

## Fechas que son una regla, no un día

Algunas fechas no son una fecha. El Día de la Madre es el segundo domingo de mayo, así que un año cae el 10 de mayo y el siguiente el 9; el Día del Padre en Australia es el primer domingo de septiembre. Días como estos son celebraciones más que festivos, por lo que la base de datos que hay detrás de [Importar festivos](../holidays/) en su mayoría no los incluye, y un día y un mes fijos serían correctos un año y erróneos todos los demás.

Por eso a un evento **Personalizado** se le puede dar una regla en lugar de un día. Su formulario lleva para ello dos campos más: **Posición en el mes** (*Primero*, *Segundo*, *Tercero*, *Cuarto* o *Último*) y **Día de la semana**. Junto con el **Mes** que está encima, esa es la regla completa. Deja ambos vacíos - así se abre el formulario - y el evento conserva el día y el mes que introdujiste, exactamente igual que antes.

Los dos campos están en el formulario del evento personalizado y en ningún otro, y eso es lo que se gana al elegir primero la clase de evento. Todos los demás tipos son la fecha propia de una persona concreta: un cumpleaños es el día en que ocurrió, no el segundo domingo de nada.

| Celebración | Regla |
|---|---|
| Día de la Madre (EE. UU. y la mayoría de los países) | Segundo domingo de mayo |
| Día del Padre (EE. UU., Reino Unido, Canadá) | Tercer domingo de junio |
| Día del Padre (Australia, Nueva Zelanda) | Primer domingo de septiembre |
| Friendship Day (EE. UU.) | Primer domingo de agosto |
| Sweetest Day (EE. UU.) | Tercer sábado de octubre |

Algunas notas sobre los casos límite:

- **Los dos campos van juntos.** Rellenar uno sin el otro se rechaza en lugar de aplicarse a medias, de modo que un evento nunca acaba en una fecha que nadie eligió.
- **El campo Día no se lee mientras haya una regla**: se queda exactamente como lo escribiste, así que al borrar la regla el evento vuelve a esa fecha.
- **No hay *Quinto*.** Dos de cada tres meses no tienen un quinto domingo, así que sería una opción que la mayoría de los años no daría nada, sin avisar. ***Último*** es lo que quiere decir quien lo busca, y es una regla por derecho propio: *el último lunes de mayo* es el cuarto lunes unos años y el quinto otros.
- **San Valentín no es un candidato**, aunque lo parezca: es el 14 de febrero todos los años. Añádelo como evento Personalizado con un día y un mes, como antes.
- **Hay dos formas que una regla así no puede expresar**: una fecha contada a partir de otra (Black Friday es el día después de Thanksgiving; el día de las elecciones en EE. UU. es el martes después del primer lunes de noviembre) y todo lo ligado a la Pascua, que se mueve según su propio cálculo. Ambas siguen necesitando una fecha fija cada año o un calendario propio.
- **Los festivos que *sí* están en la base de datos de festivos no se ven afectados.** Thanksgiving, Memorial Day y los demás ya se calculan solos para cada año: impórtalos como siempre y nada de esto se les aplica.

El sensor indica dónde ha caído la regla en `next_date`, como para cualquier evento, y lleva la propia regla en los atributos `weekday` (lunes = 0) y `nth` (`-1` para el último). Un evento sin regla no tiene ninguno de los dos y no cambia en ningún aspecto.

## Fechas que se repiten cada pocos meses o años

No todo lo que merece una cuenta atrás vuelve una vez al año. El dentista quiere verte cada seis meses, la inspección del coche es cada dos años, el pasaporte cada diez, y un evento con forma de cumpleaños, que se repite en su día cada año, no puede expresarlo. Por eso a un evento **Personalizado** se le puede dar un intervalo: **Se repite cada** con un número, y **…meses o años** al lado. Junto con el día, el mes y el año de encima, esa es la regla completa - *desde el 10 de marzo de 2026, cada 6 meses* - y el evento cae el 10 de septiembre de 2026, el 10 de marzo de 2027 y así sucesivamente, conservando el día del mes y retrocediendo al último día en un mes que no tiene 31.

Lo que se deriva de ello:

- **Hace falta el año.** Un intervalo se cuenta desde la fecha guardada, y una fecha sin año no tiene desde dónde contar; el formulario lo dice en lugar de adivinar.
- **El número de ocurrencia cuenta pasos**, no años: la fecha guardada es 0, un intervalo después es 1. La insignia de la tarjeta y `occurrence_number` en el sensor se leen así, y los [hitos](../settings/#ajustes-de-annual-hitos-automáticos) de Personalizado se le aplican como a cualquier otro número.
- **No se combina con una regla.** *Cada 6 meses* y *el primer domingo del mes* son dos formas distintas de repetición; el formulario rechaza ambas a la vez.
- **El calendario muestra cada paso dentro del rango** - un evento semestral dos veces al año, uno quinquenal la mayoría de las veces ninguna - y la [navegación de calendario](../card-navigation/#navegación-de-calendario) de la [tarjeta de panel](../card/) hace lo mismo al pasar de un mes a otro.
- **El CSV lo incluye** en dos columnas, `interval` e `interval_unit`; consulta [Importar eventos desde un archivo CSV](../import-csv/).

El sensor indica `interval` e `interval_unit` como atributos, ausentes en todo evento que no tenga intervalo. Si dejas ambos campos vacíos, el evento se queda en su día una vez al año, exactamente igual que antes.
