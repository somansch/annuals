---
title: "Nastavenie"
description: "Od inštalácie po prvú udalosť na paneli."
---

Keď prvýkrát prejdete na **Nastavenia → Zariadenia a služby → Pridať integráciu → „Annuals“**, vytvorí sa iba **centrálna položka „Nastavenia Annuals“** a jej zdieľané kalendáre - žiadny formulár udalosti, zatiaľ nie je čo vypĺňať. Udalosti pridáte potom, po jednej alebo všetky naraz ([Nastavenia Annuals](../settings/)).

## Rýchly začiatok

1. **Nainštalujte** cez [Marketplace (HACS)](../installation/#marketplace-hacs) (alebo [ručne](../installation/#ručne)).
2. **Nastavenia → Zariadenia a služby → Pridať integráciu → „Annuals“** - tým sa nastaví iba zdieľané centrum „Nastavenia Annuals“, zatiaľ žiadny formulár udalosti.
3. Otvorte novú dlaždicu **„Annuals“** a kliknutím na **Pridať položku** vytvorte svoju prvú udalosť - meno, typ (napr. Narodeniny) a deň/mesiac (rok je voliteľný) ([Pridanie udalosti](../events/)). Zopakujte pre každú udalosť, prineste naraz celý zoznam importom [CSV](../import-csv/), [ICS](../import-calendar/#kalendár-ics) alebo [vCard](../import-calendar/#súbor-vcard-vcf) alebo pridajte štátne [sviatky](../holidays/) krajiny.
4. Pridajte udalosti na panel, jedným z dvoch spôsobov:
   - Vložte vytvorené entity `calendar.annuals_*` do [natívnej karty Kalendár](../card/#natívna-karta-kalendár) alebo do ktorejkoľvek inej existujúcej karty, ktorá podporuje entity kalendára.
   - Alebo použite [vlastnú kartu panela](../card/) s účelovým zobrazením ako zoznam, kompaktný riadok alebo časová os a voliteľne tam pridajte aj svoje už existujúce kalendáre ([Externé kalendáre](../card-settings/#externé-kalendáre)).
5. Chcete dostať pripomienku vopred, nielen si dátum pozrieť? Importujte pribalený [blueprint na pripomienky](../blueprint/) a vytvorte z neho automatizáciu - bez YAML.
