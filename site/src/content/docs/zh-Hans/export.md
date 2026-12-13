---
title: "导出事件"
description: "将你的事件导出为 CSV 文件，通过设置或动作完成。"
---

在**设置 → 设备与服务 → Annuals** 下找到 **“Annuals 设置”中心条目**，点击**配置**，然后选择**将事件导出为 CSV**——它会立即生成文件，提供一个**下载链接**（真正的文件，使用与 CSV 导入完全相同的列——参见[导入 CSV 文件](../import-csv/)——因此刚导出的文件可以原样重新导入），并以可复制的代码块形式直接显示内容，作为备用方式。下载的文件以 UTF-8 字节顺序标记开头，因此电子表格打开时带重音的名称能正确显示；导入时有无该标记都能读取。只包含手动添加以及通过 CSV/ICS/vCard 导入的事件；不包含导入的节假日，请改为通过[导入法定节假日](../holidays/)重新导入。

**对下载链接请使用 Ctrl/Cmd + 点击（或右键 →“链接另存为”），不要普通点击** - Home Assistant 自身的界面会拦截此类对话框中任何链接上的普通点击，用于应用内导航，这样下载永远不会发生。对话框本身也写有这一提醒。

对于按计划/自动化的导出（例如每晚备份），请改为调用 **`annuals.export_csv`** 动作。它始终将 CSV 作为响应数据返回，并可选择同时写入 HA 主机上的文件：

**导出并读取响应**

```yaml
action: annuals.export_csv
response_variable: export
```

**直接导出到文件**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

与 CSV 导入一样，`file_path` 必须位于 `configuration.yaml` 中 `homeassistant: allowlist_external_dirs` 所列的目录内。
