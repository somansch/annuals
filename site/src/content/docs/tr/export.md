---
title: "Etkinlikleri dışa aktarma"
description: "Ayarlardan veya bir eylemle, etkinliklerinizin CSV dosyası."
---

**Ayarlar → Cihazlar ve hizmetler → Annuals** altında **"Annuals Ayarları" merkez girişini** bulun, **Yapılandır**'a tıklayın ve **"Etkinlikleri CSV olarak dışa aktar"** seçin – dosya hemen oluşturulur, bir **indirme bağlantısı** sunulur (CSV içe aktarımıyla tam olarak aynı sütunları kullanan gerçek bir dosya – [CSV dosyası içe aktarma](../import-csv/) bölümüne bakın – böylece yeni dışa aktarılmış bir dosya değişmeden yeniden içe aktarılabilir) ve yedek olarak kopyalanabilir bir kod bloğu halinde yerinde de gösterilir. İndirilen dosya bir UTF-8 bayt sırası işaretiyle başlar; böylece bir hesap tablosu onu aksanlı adlar bozulmadan açar; içe aktarma her iki durumda da okur. Yalnızca elle eklenen ve CSV/ICS/vCard ile içe aktarılan etkinlikler dahildir; içe aktarılan tatiller dahil değildir, onları bunun yerine [Resmi tatilleri içe aktarma](../holidays/) yoluyla yeniden içe aktarın.

**İndirme bağlantısında düz tıklama değil, Ctrl/Cmd+tıklama (veya sağ tıklama → "Bağlantıyı farklı kaydet") kullanın** – Home Assistant'ın arayüzü, bu tür bir iletişim kutusundaki herhangi bir bağlantıya yapılan düz tıklamayı uygulama içi gezinmesi için yakalar ve indirme hiç gerçekleşmez. Bu, hatırlatma olarak iletişim kutusunda da yazılıdır.

Zamanlanmış/otomatik dışa aktarmalar için (örn. gecelik yedek) bunun yerine **`annuals.export_csv`** eylemini çağırın. CSV'yi her zaman yanıt verisi olarak döndürür ve isteğe bağlı olarak aynı anda HA ana makinesindeki bir dosyaya yazar:

**Dışa aktarma ve yanıtı okuma**

```yaml
action: annuals.export_csv
response_variable: export
```

**Doğrudan bir dosyaya dışa aktarma**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path`, CSV içe aktarımında olduğu gibi `configuration.yaml` içinde `homeassistant: allowlist_external_dirs` altında listelenen bir dizinin içinde olmalıdır.
