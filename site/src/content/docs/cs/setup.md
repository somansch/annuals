---
title: "Nastavení integrace"
description: "Od instalace k první události na ovládacím panelu."
---

Když poprvé přejdete do **Nastavení → Zařízení a služby → Přidat integraci → „Annuals“**, založí se jen **položka hubu „Nastavení Annuals“** a její sdílené kalendáře – žádný formulář události, zatím není co vyplňovat. Své události přidáte poté, buď jednu po druhé, nebo všechny najednou ([Nastavení Annuals](../settings/)).

## Rychlý start

1. **Nainstalujte** přes [Marketplace (HACS)](../installation/#marketplace-hacs) (nebo [ručně](../installation/#ručně)).
2. **Nastavení → Zařízení a služby → Přidat integraci → „Annuals“** – tím se založí jen sdílený hub „Nastavení Annuals“, zatím žádný formulář události.
3. Otevřete novou dlaždici **„Annuals“** a kliknutím na **Přidat položku** vytvořte svou první událost – jméno, typ (např. Narozeniny) a den/měsíc (rok je volitelný) ([Přidání události](../events/)). Zopakujte pro každou událost, přeneste celý seznam najednou importem [CSV](../import-csv/), [ICS](../import-calendar/#kalendář-ics) nebo [vCard](../import-calendar/#soubor-vcard-vcf), nebo přidejte [svátky](../holidays/) některé země.
4. Přidejte události na ovládací panel, jedním ze dvou způsobů:
   - Vložte vytvořené entity `calendar.annuals_*` do [vestavěné karty Kalendář](../card/#vestavěná-karta-kalendář) nebo do jakékoli jiné stávající karty, která podporuje entity kalendáře.
   - Nebo použijte [vlastní kartu ovládacího panelu](../card/) pro zobrazení seznamu, kompaktní podobu nebo časovou osu vytvořenou k tomuto účelu a případně do ní přidejte i své již existující kalendáře ([Externí kalendáře](../card-settings/#externí-kalendáře)).
5. Chcete být upozorněni předem, místo abyste se museli dívat sami? Importujte přiloženou [šablonu připomínek](../blueprint/) a vytvořte z ní automatizaci – bez YAML.
