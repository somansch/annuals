---
title: "Instalación"
description: "Instalar Annuals a través del Marketplace (HACS) o a mano."
---

## Marketplace (HACS)

La forma recomendada. Annuals está en la lista predeterminada del Marketplace - la tienda que incluye Home Assistant 2026.11, HACS en versiones anteriores -, así que no hay que añadir ningún repositorio:

[![Abrir el repositorio del Marketplace en My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Haz clic en el botón de arriba, o abre Marketplace (HACS) en Home Assistant y busca «Annuals»
2. Haz clic en **Descargar**

## Manual

Descarga `annuals.zip` de la [última versión](https://github.com/somansch/annuals/releases/latest) y extrae su contenido en el directorio `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Una instalación manual no necesita ningún paso aparte de recurso de Lovelace para la [tarjeta de panel personalizada](../card/): está en el mismo árbol de carpetas, y la propia integración la sirve en cada arranque, incluida la entrada en **Configuración → Paneles de control → Recursos**, que escribe y mantiene al día por sí sola.
