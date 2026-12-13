---
title: "Установка"
description: "Установка Annuals через Marketplace (HACS) или вручную."
---

## Marketplace (HACS)

Рекомендуемый способ. Annuals есть в списке по умолчанию Marketplace - магазина, который входит в Home Assistant 2026.11, а в более ранних версиях это HACS, - поэтому добавлять репозиторий не нужно:

[![Открыть репозиторий Marketplace в My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Нажмите кнопку выше или откройте Marketplace (HACS) в Home Assistant и найдите «Annuals»
2. Нажмите **Скачать**

## Вручную

Скачайте `annuals.zip` из [последнего выпуска](https://github.com/somansch/annuals/releases/latest) и распакуйте содержимое в каталог `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

При ручной установке не нужен отдельный шаг с ресурсом Lovelace для [собственной карточки](../card/): она лежит в том же дереве каталогов, и интеграция сама отдаёт её при каждом запуске - включая запись в разделе **Настройки → Панели → Ресурсы**, которую она сама создаёт и поддерживает в актуальном состоянии.
