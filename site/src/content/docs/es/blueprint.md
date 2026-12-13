---
title: "Plano de recordatorios"
description: "Recordatorios con antelación, sin escribir YAML."
---

Un [plano](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) de automatización listo para usar cubre el caso habitual de «avísame con antelación» sin que tengas que escribir YAML:

[![Abrir tu instancia de Home Assistant y mostrar el diálogo de importación de planos con un plano concreto ya rellenado.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Elige** una lista de eventos seleccionados a mano o todos los eventos de uno o varios tipos (p. ej. todos los cumpleaños y aniversarios de boda): no hace falta enumerar las entidades una a una ni actualizar la automatización al añadir un evento nuevo.
- **Filtra** por VIP y/o Important, cada uno ajustado de forma independiente a «debe serlo» («must be») o «NO debe serlo» («must NOT be»); y cuando ambos están activos, elige si tienen que cumplirse juntos (AND) o basta con uno (OR).
- **Eventos de varios días (Multi-day events)**: en un evento puntual con fecha de fin (un viaje, un congreso), cuenta hasta el día en que empieza, el día en que termina o ambos, cada uno con los mismos umbrales de «días antes». El recordatorio del fin tiene su propia tarea, de modo que completar «hacer las maletas» no se traga el recordatorio de la vuelta.
- **Filtra los festivos** por **categoría (Holiday categories)** (Oficial, Vacaciones escolares, Bancario, …) y por la **parte de un período de varios días (Parts of multi-day breaks)** que puede avisar: inicio, fin o los días sueltos. Lo que no está afectado por el filtro lo pasa, así que *Oficial + Vacaciones escolares* (*Public + School*) con *Inicio de las vacaciones* (*Start of the break*) avisa de todos los festivos oficiales, y de las vacaciones escolares solo el día en que empiezan y no los cuarenta y cinco días. Ambos son simples filtros que restringen y quedan fuera de la lógica AND-OR de VIP/Important.
- **Varias antelaciones** de una vez, p. ej. `7,1,0` para una semana antes, el día anterior y el mismo día; cada una es un aviso único, no una insistencia repetida.
- **Notifica donde quieras**, cada opción en su propia sección plegable; combínalas libremente:
  - **Notificación de la aplicación móvil (Mobile App Notify)**: push a uno o varios dispositivos mediante la Companion App, cada uno con un botón «Hecho» («Done») que se puede pulsar, y con la foto de la persona cuando el evento la tiene (consulta **Persona** en [Añadir un evento](../events/)).
  - **Notificaciones (Notifications)**: aparecen en la campana de notificaciones del propio Home Assistant y/o mantienen actualizado un ayudante de estado del panel (`input_text`) para una tarjeta Markdown/Entidad.
  - **Anuncio por voz (Text-to-Speech Announcement)**: lee el recordatorio en uno o varios reproductores multimedia con cualquier motor TTS; si el mismo día tocan varios recordatorios, se anuncian uno tras otro, nunca solapados.
  - **Acciones personalizadas (Custom Actions)**: cualquier otra cosa con el editor de acciones normal: correo/SMTP, WhatsApp/Telegram/Signal/ntfy, lo que sea.
- **Texto personalizable**: el título y el mensaje de la notificación son plantillas que puedes editar, con variables para el nombre del evento, el tipo, el número de ocurrencia, los días que faltan y más; el tipo de evento y la frase de la cuenta atrás (`{{ ev_type }}`, `{{ reminder_message }}`) ya vienen traducidos al idioma configurado en Home Assistant.
- **Seguimiento opcional en una lista de tareas**: cada recordatorio que toca se convierte en una tarea de la lista que elijas, con el título ya generado de la notificación como texto; la fecha/hora de vencimiento y la descripción se ponen automáticamente a partir de la fecha del evento y del mensaje de la notificación, así que no hay nada más que rellenar. Completarla (desde la lista, con el botón «Done» de la notificación móvil o directamente en la [tarjeta de panel](../card-settings/#tareas)) cierra el recordatorio definitivamente: una vez completada, ese evento también lo omiten todos los canales de arriba, y no lo vuelve a crear ni una antelación posterior ni una nueva ejecución manual.

Consulta las descripciones de los campos del propio plano (visibles al crear una automatización a partir de él) para conocer todos los detalles de cada opción.
