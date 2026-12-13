---
title: "Časová os"
description: "Udalosti ako vodorovná os."
---

**Štýl rozloženia** (Rozloženie → Všeobecné) prepne celú kartu z klasického zoznamu riadkov na **Časovú os**: kompaktnú vodorovnú os s bodom pre každú viditeľnú udalosť (s veľkosťou a polohou podľa toho, ako blízko je k dnešku), vetou v hlavičke pre deň, ktorý je najbližšie/naposledy, a prepínačom „Podrobnosti“, ktorý rozbalí celý chronologický zoznam. Hodí sa do úzkeho stĺpca v zobrazení Sekcie, kam sa celý zoznam riadkov nezmestí.

![Rozloženie Časová os, zbalené](../../../assets/docs/annuals-card-timeline-example-1.png)

Ťuknutie na **Podrobnosti** rozbalí tú istú os do celého chronologického zoznamu, od najstaršej po najvzdialenejšiu udalosť:

![Rozloženie Časová os, rozbalený zoznam Podrobnosti](../../../assets/docs/annuals-card-timeline-example-2.png)

- **Hlavička** (Rozloženie → Časová os): predvolene hlavička zobrazuje jednu vetu na každú udalosť, ktorá pripadá na úplne najbližší (alebo posledný) deň, bez obmedzenia a bez toho, aby sa čokoľvek priťahovalo z neskorších dní. **Max. udalostí na deň** obmedzuje, koľko riadkov hlavičky prispeje jeden deň s viacerými udalosťami - čokoľvek nad toto obmedzenie má stále vlastný bod na osi, len bez riadka v hlavičke. **Vždy zobraziť N nadchádzajúcich** vždy zobrazí spolu aspoň toľko riadkov hlavičky a v prípade potreby pritiahne ďalšie dni za tým úplne najbližším (pre každý stále platí obmedzenie vyššie). Obe sú voliteľné; ak niektoré necháte prázdne, platí pôvodné, neobmedzené správanie pre jeden deň.
- **Možnosti** (Rozloženie → Časová os): **Zobraziť celé meno** zobrazí celé meno každej udalosti (krstné meno + priezvisko) namiesto samotného krstného mena všade, kde rozloženie používa meno - v hlavičke, v bubline bodu a v rozbaliteľnom zozname. **Zobraziť príponu sviatku** pripojí za názov sviatku importovanú krajinu (+ územnú jednotku), napr. „Pioneer Day (US-UT)“. **Zobraziť dátum** pripojí úplne na koniec krátky kalendárny dátum v zátvorke, napr. „... o 3 dni (6. 8.)“ - vo vlastný deň udalosti sa vynecháva, pretože veta sa tam už končí na „... dnes“. **Zobraziť miesto** / **Zobraziť čas** / **Zobraziť popis** pripoja do tej istej záverečnej zátvorky vlastné miesto/časový rozsah/popis [udalosti z vloženého externého kalendára](../card-settings/#externé-kalendáre) - podrobnosti sú tam; **Zobraziť čas** zobrazí aj [vlastný čas jednorazovej udalosti](../one-time/#čas-dňa). **Ťuknutím na odpočet zobraziť dátum** (predvolene vypnuté) umožní ťuknúť iba na odpočet na konci vety, ktorý sa vymení z „... o 2 dni“ na „... po 3. aug 2026“ a späť - v hlavičke, v bubline bodu aj v rozbalenom zozname, každé s vlastným stavom. Na rozdiel od **Zobraziť dátum** to funguje aj vo vlastný deň udalosti, pretože „ktorý deň je ‚dnes‘?“ je presne to, čo chcete ťuknutím zistiť.
- **Tlačidlo „Viac“** (Rozloženie → Časová os): tlačidlo v pätičke vedľa „Podrobnosti“ spustí vlastnú konfigurovateľnú akciu - zvyčajne akciu Navigovať smerujúcu na panel s plným rozložením Zoznam - a je úplne skryté, kým zostáva na „Nič“.
- Záložka **Vzhľad** (Rozloženie → Vzhľad) uvádza vlastné prvky tohto rozloženia, a to iba dovtedy, kým je Časová os aktívnym štýlom rozloženia. **Hlavička**, **Bublina**, **Zoznam (Podrobnosti)** a **Tlačidlo Podrobnosti / Viac** majú každý farbu a písmo. **Čiara časovej osi** a **Deliaca čiara** majú každá hrúbku, štýl (plná, čiarkovaná alebo bodkovaná) a farbu – druhá je pre zvislú čiaru, ktorá označuje hranicu medzi minulými a budúcimi udalosťami a kreslí sa iba vtedy, keď sú viditeľné minulé udalosti. Pod nimi [Vzhľad riadkov podľa typu udalosti](../card-design/#farby-riadkov) určuje farbu bodu a ikony každého typu na osi, v hlavičke a v zozname a nahrádza vstavanú predvolenú paletu.

Odznaky VIP, Dôležité a [úloh](../card-settings/#úlohy) majú každý vlastnú farbu odznaku pre Časovú os (Rozloženie → Zvýraznenie), nezávislú od farby v rozložení Zoznam, pretože obe rozloženia ich kreslia inak: tu hviezda VIP nahrádza samotný bod, výkričník dôležitej udalosti stojí hneď vľavo od neho a špendlík úlohy hneď vpravo - v Zozname je to odznak v rohu ikony riadka. Zobrazuje sa iba pole farby aktívneho rozloženia, pretože každé farbí práve jedno rozloženie.

Všetko uvedené vyššie - farby bodov podľa typu udalosti, písma a farby hlavičky/bubliny/zoznamu, ikony - sa dá prispôsobiť rovnako ako klasické rozloženie Zoznam:

![Rozloženie Časová os s vlastnými písmami, farbami a farbami typov udalostí](/annuals/docs/annuals-card-timeline-example-3.gif)
