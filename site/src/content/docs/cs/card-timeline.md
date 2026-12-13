---
title: "Timeline"
description: "Události jako vodorovná osa."
---

**Styl rozvržení** (Rozvržení → Obecné) přepíná celou kartu z klasického seznamu řádků na **Timeline**: kompaktní vodorovnou osu s bodem pro každou viditelnou událost (velikost a poloha podle toho, jak blízko je dnešku), větou v záhlaví pro nejbližší/nejnedávnější den a přepínačem „Podrobnosti“, který rozbalí úplný chronologický seznam. Hodí se do úzkého sloupce v zobrazení sekce, kam se celý seznam řádků nevejde.

![Rozvržení Timeline, sbalené](../../../assets/docs/annuals-card-timeline-example-1.png)

Klepnutí na **Podrobnosti** rozbalí tutéž osu do úplného chronologického seznamu, od nejstarší po nejvzdálenější:

![Rozvržení Timeline, rozbalený seznam Podrobnosti](../../../assets/docs/annuals-card-timeline-example-2.png)

- **Záhlaví** (Rozvržení → Timeline): ve výchozím stavu ukazuje záhlaví jednu větu pro každou událost, která připadá na úplně nejbližší (nebo nejnedávnější) den, bez omezení a bez přibírání čehokoli z pozdějších dnů. **Max. počet událostí za den** omezuje, kolika řádky záhlaví přispěje jeden den s více událostmi – vše nad tento limit dostane pro daný den stále vlastní bod na ose, jen bez řádku v záhlaví. **Vždy zobrazit N nadcházejících** ukáže vždy celkem alespoň tolik řádků záhlaví a v případě potřeby přibere další dny za tím nejbližším (pro každý stále platí limit výše). Obojí je volitelné; nechte prázdné, chcete-li původní chování s jediným dnem bez omezení.
- **Možnosti** (Rozvržení → Timeline): **Zobrazit celé jméno** ukáže u každé události celé jméno (jméno + příjmení) místo pouhého jména všude, kde rozvržení jméno používá – v záhlaví, v bublině nápovědy bodu i v rozbalovacím seznamu. **Zobrazit příponu svátku** připojí za název svátku importovanou zemi (+ region), např. „Pioneer Day (US-UT)“. **Zobrazit datum** připojí úplně na konec krátké datum v závorce, např. „... — za 3 dny (6. 8.)“ – v den samotné události se vynechá, protože věta tam už končí slovem „dnes“. **Zobrazit místo** / **Zobrazit čas** / **Zobrazit popis** připojí do téže koncové závorky vlastní místo/časové rozmezí/popis [vložené události externího kalendáře](../card-settings/#externí-kalendáře) – podrobnosti viz tam; **Zobrazit čas** ukazuje také [vlastní čas jednorázové události](../one-time/#čas-v-rámci-dne). **Datum po kliknutí na odpočet** (ve výchozím stavu vypnuto) umožní klepnout jen na odpočet na konci věty a vyměnit „... — za 2 dny“ za „... — po 3. 8. 2026“ a zpět – v záhlaví, v bublině nápovědy bodu i v rozbaleném seznamu, vždy s vlastním stavem. Na rozdíl od **Zobrazit datum** to funguje i v den samotné události, protože „který den je ‚dnes‘?“ je přesně to, co byste klepnutím chtěli zjistit.
- **Tlačítko „Více“** (Rozvržení → Timeline): tlačítko v patičce vedle „Podrobnosti“ spouští vlastní nastavitelnou akci – obvykle akci Navigace na ovládací panel, který používá plné rozvržení Seznam – a dokud je ponecháno na „Nic“, je zcela skryté.
- Záložka **Vzhled** (Rozvržení → Vzhled) uvádí vlastní prvky tohoto rozvržení, a to jen tehdy, když je aktivním stylem rozvržení Timeline. **Záhlaví**, **Bublina nápovědy**, **Seznam (Podrobnosti)** a **Tlačítko Podrobnosti / Více** mají každé barvu a písmo. **Čára osy** a **Oddělovací čára** mají každá tloušťku, styl (plná, čárkovaná nebo tečkovaná) a barvu – druhá je pro svislou čáru vyznačující hranici mezi minulými a budoucími událostmi, která se kreslí, až když jsou vidět minulé události. Pod nimi určuje [Formátovat řádky podle typu události](../card-design/#barvy-řádků) barvu bodu a ikony každého typu na ose, v záhlaví i v seznamu a nahrazuje vestavěnou výchozí paletu.

Odznaky VIP, Important a [úkolů](../card-settings/#úkoly) mají každý vlastní barvu pro Timeline (Rozvržení → Zvýraznění), nezávislou na barvě v rozvržení Seznam, protože je obě rozvržení vykreslují různě: zde hvězda VIP nahrazuje samotný bod, zatímco vykřičník Important stojí hned vlevo od něj a špendlík úkolu hned vpravo – oproti odznaku v rohu ikony řádku v Seznamu. Zobrazuje se jen pole s barvou pro aktivní rozvržení, protože každé obarvuje právě jedno rozvržení.

Vše výše – barvy bodů podle typu události, písma a barvy záhlaví/bubliny nápovědy/seznamu, ikony – lze přizpůsobit stejně jako klasické rozvržení Seznam:

![Rozvržení Timeline s vlastními písmy, barvami a barvami typů událostí](/annuals/docs/annuals-card-timeline-example-3.gif)
