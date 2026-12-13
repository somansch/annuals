---
title: "安裝"
description: "透過 Marketplace (HACS) 或手動安裝 Annuals。"
---

## Marketplace (HACS)

這是建議的方式。Annuals 就在 Marketplace 的預設清單中（Marketplace 是 Home Assistant 2026.11 內建的商店，較早的版本則是 HACS），因此不需要新增任何儲存庫：

[![在 My Home Assistant 上開啟 Marketplace 儲存庫](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. 點擊上方按鈕，或在 Home Assistant 中開啟 Marketplace (HACS) 並搜尋「Annuals」
2. 點擊**下載**

## 手動安裝

從[最新版本](https://github.com/somansch/annuals/releases/latest)下載 `annuals.zip`，並將內容解壓縮到 `config/custom_components/annuals` 目錄：

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

手動安裝時，[自訂儀表板卡片](../card/)不需要另外的 Lovelace 資源步驟：它就在同一個目錄樹中，整合會在每次啟動時自行提供，包括**設定 → 儀表板 → 資源**下的項目，也會由它自己寫入並保持最新。
