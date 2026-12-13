---
title: "Exportar eventos"
description: "Un archivo CSV de tus eventos, desde los ajustes o mediante una acción."
---

Busca la **entrada del concentrador «Ajustes de Annuals»** en **Configuración → Dispositivos y servicios → Annuals**, haz clic en **Configurar** y elige **«Exportar eventos a CSV»**: genera el archivo al instante, ofrece un **enlace de descarga** (un archivo real, con exactamente las mismas columnas que la importación CSV - consulta [Importar un archivo CSV](../import-csv/) -, de modo que un archivo recién exportado se puede volver a importar sin cambios) y además lo muestra ahí mismo como bloque de código copiable, como alternativa. El archivo descargado empieza con una marca de orden de bytes UTF-8, para que una hoja de cálculo lo abra con los acentos de los nombres intactos; la importación lo lee con o sin ella. Solo se incluyen los eventos añadidos manualmente y los importados por CSV/ICS/vCard; los festivos importados no, vuelve a importarlos mediante [Importar festivos](../holidays/).

**Usa Ctrl/Cmd+clic (o clic derecho → «Guardar enlace como») en el enlace de descarga, no un clic normal**: la propia interfaz de Home Assistant intercepta un clic normal en cualquier enlace de este tipo de diálogo para su propia navegación interna, y la descarga nunca llega a producirse. El propio diálogo también lo recuerda.

Para exportaciones programadas o automatizadas (p. ej. una copia de seguridad cada noche), llama en su lugar a la acción **`annuals.export_csv`**. Siempre devuelve el CSV como datos de respuesta y, si quieres, lo escribe a la vez en un archivo del equipo de HA:

**Exportar y leer la respuesta**

```yaml
action: annuals.export_csv
response_variable: export
```

**Exportar directamente a un archivo**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` tiene que estar dentro de un directorio incluido en `homeassistant: allowlist_external_dirs` en `configuration.yaml`, igual que en la importación CSV.
