---
title: "Importar un archivo CSV"
description: "Las columnas del archivo, volver a importarlo e importar de forma programada."
---

Busca la **entrada del concentrador «Ajustes de Annuals»** en **Configuración → Dispositivos y servicios → Annuals**, haz clic en **Configurar** y elige **«Importar eventos» → «CSV»**. La importación es útil para traer una lista de contactos completa de una vez en lugar de añadir los eventos uno a uno.

El archivo necesita una fila de encabezado con estas columnas:

| Columna | Obligatoria | Descripción |
|---|---|---|
| `name` | Sí | De quién es el evento. |
| `type` | Sí | Una de las claves internas en inglés, sin distinguir mayúsculas y minúsculas: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Siempre en inglés, sea cual sea tu idioma; aquí no se aceptan etiquetas traducidas. |
| `day`, `month` | Sí | La fecha que se repite. |
| `year` | No, salvo obligatoria para `one_time` | Déjala vacía si no se conoce; no se permite en filas `one_time`, consulta [Añadir un evento](../events/). |
| `icon` | No | Un nombre de icono MDI (p. ej. `mdi:cake-variant`) para sustituir el predeterminado del tipo. |
| `vip` | No | Acepta `1`/`true`/`yes`/`y`/`x` (sin distinguir mayúsculas y minúsculas) para marcar el evento como VIP. En caso contrario, déjala vacía u omite la columna. |
| `deceased` | No | Los mismos valores que `vip`, en `birthday`, `name_day`, `pet_birthday` y `wedding_anniversary`: un día de alguien que ha fallecido; consulta [Días de personas fallecidas](../special-days/#días-de-personas-fallecidas). Se ignora en todos los demás tipos. |
| `last_name` | No | Se guarda separado de `name`; consulta [Añadir un evento](../events/). |
| `end_date` | No | Solo filas `one_time`: una fecha ISO `YYYY-MM-DD` posterior a la de la propia fila, que lo convierte en un evento de varios días (consulta [Eventos que abarcan varios días](../one-time/#eventos-que-abarcan-varios-días)). |
| `nth`, `weekday` | No | Solo filas `custom`, y solo las dos juntas: la regla de repetición descrita en [Fechas que son una regla, no un día](../events/#fechas-que-son-una-regla-no-un-día). `nth` va de `1` a `4`, o es `-1` para el último del mes; `weekday` va de `0` para el lunes a `6` para el domingo. El `month` de la propia fila es el mes al que se aplica la regla, y entonces su `day` no se lee. |
| `person` | No | Solo los siete tipos anuales: el ID de una entidad `person.*` cuya foto representa el evento; consulta [Añadir un evento](../events/). |
| `interval`, `interval_unit` | No | Solo filas `custom`, solo las dos juntas y solo con un `year`: el intervalo de repetición descrito en [Fechas que se repiten cada pocos meses o años](../events/#fechas-que-se-repiten-cada-pocos-meses-o-años). `interval` es un número entero, `interval_unit` es `months` o `years`. |
| `time`, `end_time` | No | Solo filas `one_time`: `HH:MM`, consulta [Una hora del día](../one-time/#una-hora-del-día). `end_time` necesita un `time`, y en una fila de un solo día tiene que ser posterior. |
| `keep_after`, `keep_days` | No | Solo filas `one_time`: `keep_after`, con los mismos valores que `vip`, conserva el evento después de terminar; `keep_days` es el número de días que se queda entonces (vacía: hasta que lo elimines); consulta [Conservar un evento después de su fecha](../one-time/#conservar-un-evento-después-de-su-fecha). |

Conserva todas las columnas aunque un valor esté vacío: una fila a la que le falte una coma final desplaza los valores siguientes a la izquierda. Una fila con una celda de más se lee sin ella. Las celdas pueden estar separadas por comas, puntos y coma o tabuladores - lo que use la fila de encabezado -, así que un archivo guardado por una hoja de cálculo que escribe puntos y coma se importa tal cual.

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

Volver a importar el mismo CSV más tarde - p. ej. un archivo mantenido en un sitio central y sincronizado de forma programada - no crea eventos duplicados. Cada fila se compara con las entradas existentes por tipo + día/mes + nombre (no por año ni last_name, de modo que corregir un año de nacimiento erróneo o completar un apellido que faltaba sigue identificando a la misma persona); una coincidencia actualiza los datos de ese evento en lugar de añadir un segundo. La única excepción es una fila cuyo apellido difiere del que ya tiene la entrada coincidente: Anna Miller y Anna Smith, ambas nacidas el 3 de mayo, son dos personas y siguen siendo dos eventos. Esto solo se aplica a los eventos importados por CSV; una importación posterior nunca toca ni compara los eventos añadidos manualmente.

Para importaciones programadas o automatizadas (en lugar de hacer clic en la interfaz cada vez), llama a la acción **`annuals.import_csv`** desde una automatización, un script o Configuración → Herramientas → Acciones. Las mismas columnas y el mismo tratamiento de duplicados que en la importación a mano. Proporciona el CSV como texto directo o como una ruta en el equipo de HA:

**Importar desde una ruta de archivo**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importar desde contenido directo**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` tiene que estar dentro de un directorio incluido en `homeassistant: allowlist_external_dirs` en `configuration.yaml`. Combínalo con un **desencadenante de hora** para mantener sincronizado de forma programada un CSV central, sin volver a subirlo a mano.
