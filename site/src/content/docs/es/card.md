---
title: "La tarjeta"
description: "Añadir la tarjeta, su idioma, su tamaño y la tarjeta Calendario propia de Home Assistant."
---

Annuals incluye su propia tarjeta de Lovelace (`custom:annuals-card`). No hay ningún paquete de frontend aparte que instalar: viene con la integración y se registra automáticamente.

Añádela a un panel de la forma habitual - busca «Annuals Card» en el selector de tarjetas - o añádela **por entidad**. Si ahí eliges un sensor de evento de Annuals, uno de los calendarios propios de Annuals o cualquier otro calendario, la tarjeta aparece entre las sugerencias, ya configurada para lo que has elegido.

Todo lo demás se ajusta en el editor visual, sin YAML: qué tipos de eventos mostrar, la ventana de tiempo, los filtros VIP e Important, el aspecto de cada elemento de una fila, cómo se ven las filas pasadas, de hoy y próximas, y una imagen o un color de fondo opcionales. Si importaste la fecha real *y* la trasladada de un festivo, **Preferir fecha trasladada** (Ajustes → Eventos) reúne las dos en una sola entrada: quita el sufijo «(observed)» y oculta el duplicado.

El texto de la interfaz de la propia tarjeta (no el de las entidades ni el flujo de configuración de la integración, que siguen el idioma del servidor) sigue el **idioma de tu perfil personal** - el **Idioma** de tu página de perfil (haz clic en tu nombre en la parte inferior de la barra lateral) - y está disponible en los mismos 18 idiomas que el resto de la integración.

Para cambiarlo en una tarjeta concreta, pon **Idioma** (Ajustes → General) en uno de esos 18 códigos de idioma: la tarjeta se lee entonces igual para todos los que la ven, sea quien sea el dueño del perfil que la mira. Es útil para una tableta en la pared, un panel compartido del hogar o simplemente una tarjeta que quieres en un idioma concreto. Abarca a la vez el texto propio de la tarjeta y el formato de sus fechas y horas, de modo que nunca acaban en idiomas distintos. Si lo dejas en **Automático**, cada persona sigue viendo su propio idioma, exactamente como antes. El *editor* de la tarjeta se queda siempre en el idioma de tu perfil, así que fijar una tarjeta en un idioma que no lees nunca te deja atrapado en un formulario del que no sabes salir. ¿Echas en falta un idioma? El enlace **«¿Falta tu idioma?»**, justo debajo, abre una solicitud de función ya rellenada para pedirlo.

**Texto sin eventos** (Ajustes → General) es lo que la tarjeta escribe en lugar de la lista cuando no tiene nada que mostrar. Si lo dejas vacío, se mantiene la frase integrada, traducida al idioma en que se lee la tarjeta, igual que un **Título de la tarjeta** vacío conserva el predeterminado. Su aspecto propio está en Disposición → **Diseño**, en un bloque justo debajo de Título de la tarjeta: un color, un tamaño y los cuatro interruptores de estilo, como cualquier otro elemento. Los dos diseños recurren a la misma línea, por lo que el bloque aparece siempre en lugar de depender de las columnas de fila.

Una integración, seis maneras de leer los mismos eventos: la vista de lista, la Timeline, una tarjeta compacta de una línea, la fila mínima, las tareas que sigue y una lista de estilo agenda:

![Seis lecturas de los mismos eventos, una junto a otra: la lista con su campo de búsqueda, la Timeline, una tarjeta compacta de una línea, la fila mínima, las tareas que sigue y una Agenda cuya barra de navegación de calendario está sobre un bloque de fecha por día](../../../assets/docs/annuals-card-summary.png)

## Tamaño de la tarjeta

Una tarjeta en una vista de **secciones** se puede redimensionar: abre su editor, elige la pestaña **Diseño** y un control deslizante fija el ancho en doceavos de la sección, y el otro la altura en filas de 56px. La tarjeta ocupa exactamente lo que se le da. La altura sigue al contenido hasta que fijas un número de filas - **altura automática** -, porque eso es esta tarjeta: una lista tan larga como los eventos que contiene. Si la fijas más baja que sus eventos, la lista se desplaza dentro de la altura que tiene.

El mínimo es **una fila**, y **seis de doce columnas** en el diseño Lista: por debajo de unos 240px las filas empiezan a desbordar su propio ancho y los nombres se parten en varias líneas hasta que la tarjeta es el doble de alta. La **Timeline** pide cuatro, ya que es un único eje horizontal que aguanta mucho más estrecha.

![Una tarjeta de lista alta plegada tras cinco eventos con una flecha debajo, una tarjeta Timeline y una tarjeta de una fila de alto que muestra un solo evento](../../../assets/docs/annuals-card-flexible-sizing.png)

**Plegar el resto** (Disposición → **Vista de lista**) muestra solo los primeros eventos y deja el resto tras una flecha; **Eventos visibles** dice cuántos quedan delante: tres, si no indicas otra cosa. El resto ni siquiera se genera hasta que se pulsa la flecha, así que una lista larga tras el pliegue no cuesta nada. La flecha está debajo de la lista y no dentro de ella, y se queda en su sitio mientras la lista se desplaza. Pulsarla es solo una forma de mirar, no un ajuste: nunca se escribe en el panel, así que desplegar una tarjeta en tu móvil no la despliega para todos los demás. Solo en el diseño de lista: la [Timeline](../card-timeline/) ya tiene su propio botón **Detalles** bajo el eje.

**Mínima (una fila, bordes ajustados)** está justo debajo de *Compacto*, en esa misma pestaña, y se ofrece mientras Compacto está activado. Reduce los bordes de la propia tarjeta de 16px a 6px y el espacio de la propia fila de 6px a 2px, que es lo que hace que una sola fila quepa en una tarjeta de una fila de rejilla de alto: los bordes habituales ocupan por sí solos más de la mitad, y una fila con icono necesita 42px de los 56. La fila se centra en la altura que quede en lugar de colgar del borde superior. Ambos recortes son para una tarjeta que muestra **un solo evento**: con más, el resto se corta o hay que desplazarlo, exactamente como antes.

## Tarjeta Calendario nativa

Añade una **tarjeta Calendario** que apunte a una o varias de las entidades `calendar.annuals_<type>` para tener una vista de calendario nativa:

![Los calendarios por tipo](../../../assets/docs/calendars.png)

**Las entidades `calendar.annuals_*` propias de Annuals funcionan exactamente igual que cualquier otro calendario de Home Assistant**: ponlas en la tarjeta Calendario nativa o en cualquier otra tarjeta personalizada que admita entidades de calendario. **O hazlo al revés:** usa la tarjeta de panel propia de Annuals e incorpora tus calendarios *existentes* (Google, CalDAV, calendario local, ...) junto a los eventos de Annuals en la misma tarjeta; consulta [Calendarios externos](../card-settings/#calendarios-externos).
