---
title: "Configuración inicial"
description: "De la instalación al primer evento en un panel."
---

La primera vez que vas a **Configuración → Dispositivos y servicios → Añadir integración → «Annuals»**, solo se crean la **entrada del concentrador «Ajustes de Annuals»** y sus calendarios compartidos: ningún formulario de evento, nada que rellenar todavía. Añade tus eventos después, uno a uno o todos de una vez ([Ajustes de Annuals](../settings/)).

## Inicio rápido

1. **Instala** a través del [Marketplace (HACS)](../installation/#marketplace-hacs) (o [manualmente](../installation/#manual)).
2. **Configuración → Dispositivos y servicios → Añadir integración → «Annuals»** - esto solo crea el concentrador compartido «Ajustes de Annuals», todavía sin formulario de evento.
3. Abre la nueva ficha **«Annuals»** y haz clic en **Añadir entrada** para crear tu primer evento: un nombre, un tipo (p. ej. Cumpleaños) y un día/mes (el año es opcional) ([Añadir un evento](../events/)). Repítelo con cada evento, trae una lista completa de una vez importando un [CSV](../import-csv/), un [ICS](../import-calendar/#calendario-ics) o una [vCard](../import-calendar/#archivo-vcard-vcf), o añade los [festivos](../holidays/) de un país.
4. Lleva los eventos a un panel, de una de estas dos formas:
   - Añade las entidades `calendar.annuals_*` creadas a la [tarjeta Calendario nativa](../card/#tarjeta-calendario-nativa) o a cualquier otra tarjeta existente que admita entidades de calendario.
   - O usa la [tarjeta de panel personalizada](../card/), con una vista de lista, compacta o de línea de tiempo hecha a medida, y añade ahí también, si quieres, los calendarios que ya tienes ([Calendarios externos](../card-settings/#calendarios-externos)).
5. ¿Quieres que te avisen con antelación en lugar de tener que mirarlo? Importa el [plano de recordatorios](../blueprint/) incluido y crea una automatización a partir de él, sin YAML.
