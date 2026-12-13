---
title: "安装"
description: "通过 Marketplace (HACS) 或手动安装 Annuals。"
---

## Marketplace (HACS)

推荐的方式。Annuals 已在 Marketplace 的默认列表中——Marketplace 是 Home Assistant 2026.11 自带的商店，在更早的版本上则是 HACS——因此无需添加仓库：

[![在 My Home Assistant 中打开 Marketplace 仓库](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. 点击上面的按钮，或在 Home Assistant 中打开 Marketplace (HACS) 并搜索“Annuals”
2. 点击**下载**

## 手动安装

从[最新版本](https://github.com/somansch/annuals/releases/latest)下载 `annuals.zip`，并将其内容解压到 `config/custom_components/annuals` 目录：

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

手动安装时，[自定义仪表盘卡片](../card/)不需要单独添加 Lovelace 资源：它位于同一目录树中，集成会在每次启动时自行提供它——包括**设置 → 仪表盘 → 资源**下的条目，该条目由集成自己写入并保持最新。
