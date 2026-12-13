---
title: "Vista general"
description: "Qué hace Annuals y para qué sirve."
---

![Seis lecturas de los mismos eventos, una junto a otra: la lista con su campo de búsqueda, la Timeline, una tarjeta compacta de una línea, la fila mínima, las tareas que sigue y una Agenda cuya barra de navegación de calendario está sobre un bloque de fecha por día](../../../assets/docs/annuals-card-summary.png)

Llevar la cuenta de cumpleaños, festivos, aniversarios y otras fechas anuales suele significar o bien una aplicación aparte que hay que acordarse de mirar, o bien una entrada de calendario que solo dice «Cumpleaños de Anna», sin decirte que este año cumple 30. Annuals lo lleva a Home Assistant, de modo que puede aparecer en tu panel, alimentar las automatizaciones de notificación que ya tienes y responder a «cuántos días faltan para X, y cuál es» sin ninguna gestión manual cada año.

## Para qué sirve

- **No volver a olvidar un cumpleaños o un aniversario** - recibe una notificación esa misma mañana, o un aviso una semana antes de un hito, con el sistema de notificaciones que ya usas (aplicación móvil, Alexa, TTS, lo que tengas) o con el [plano de recordatorios](blueprint/) incluido, que lo configura por ti sin YAML.
- **Saber de un vistazo qué ocurrencia es** - «Anna cumple 30» en lugar de solo «Cumpleaños de Anna», calculado automáticamente a partir del año que introdujiste una vez.
- **Seguir más que cumpleaños** - festivos, onomásticas, aniversarios de boda, aniversarios de fallecimiento, cumpleaños de mascotas, aniversarios laborales o cualquier cosa personalizada, cada tipo con su propio icono y su calendario conjunto.
- **Importar los festivos de un país entero** en unos clics, por categorías (oficiales, bancarios, vacaciones escolares, religiosos, ...), y elegir exactamente los que quieres.
- **Saber cuándo está cerrada la bolsa** - importa los días en que Nueva York, Londres, Fráncfort, Tokio u otro mercado está cerrado o cierra antes, como [días bursátiles](stock-exchange/) con su propio calendario: *New York Stock Exchange cerrada desde las 13:00*, para el día después de Thanksgiving.
- **Destacar los que más importan** - marca a la familia cercana como **VIP** para que siempre resalte, y deja que los hitos de número redondo (18, 30, 50, ...) se marquen solos como **Important**, tanto en la tarjeta de panel incluida como en tus propias automatizaciones.
- **Traer una lista de contactos completa de una vez** importando un CSV, un calendario ICS o una vCard, en lugar de añadir las entradas una a una.
- **Hacer una cuenta atrás hasta una única fecha que no se repetirá** - unas vacaciones reservadas, una cita, una fecha de entrega - con un **evento puntual**, que se elimina solo el día después de pasar.
- **Ver lo que queda por hacer** - indica a la tarjeta tus listas de tareas pendientes y cada evento con una tarea abierta recibe una insignia de chincheta en su icono, en la que puedes hacer clic para completar la tarea ([Tareas](card-settings/#tareas)).
- **Verlo todo en un solo sitio** - incorpora tus calendarios existentes de Home Assistant (Google, CalDAV, calendario local, ...) junto a los eventos propios de Annuals en la misma tarjeta de panel, como lista de filas, como frase compacta de una línea o como línea de tiempo horizontal.

## Cómo funciona

Annuals sigue eventos que se repiten cada año - cumpleaños, festivos, aniversarios, onomásticas, aniversarios de boda, aniversarios de fallecimiento o cualquier cosa personalizada - e indica, para cada uno, cuántos días faltan hasta su próxima ocurrencia y qué número de ocurrencia será (p. ej. el 30.º cumpleaños de alguien).

Cada evento es su propia entrada de configuración, el mismo patrón que Home Assistant usa para las integraciones de tipo «ayudante» (termostato genérico, umbral, derivada, ...). Así, para encontrar y editar más tarde un evento concreto no hace falta un selector propio dentro de esta integración: **Configuración → Dispositivos y servicios** ya tiene un campo de búsqueda, y al hacer clic en **Configurar** en una entrada se abre el formulario de ese evento ya relleno, listo para editar.

**¿Preguntas, comentarios o simplemente quieres ver qué hacen otros con ella?** Únete a la conversación en el [hilo de la comunidad de Home Assistant](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
