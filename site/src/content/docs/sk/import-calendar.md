---
title: "Import kalendára alebo kontaktov"
description: "Prenesenie udalostí z kalendára ICS alebo súboru vCard."
---

## Kalendár ICS

1. **Nahratie** súboru `.ics`. Čítajú sa iba celodenné záznamy; záznamy s časom (ktoré nie sú typu narodeniny) sa automaticky preskočia.
2. **Nastavenia** - tri, všetky voliteľné:
   - **Zameniť krstné meno a priezvisko pre všetky záznamy** naraz, ak zdrojový kalendár uvádza najprv priezvisko.
   - **Použiť rok nájdený v popise záznamu namiesto jeho dátumu začiatku.** Mnohé exportované kalendáre „Narodeniny“ nastavia každej udalosti pevný zástupný rok a skutočný rok narodenia ukryjú ako text do popisu, napr. „born 1985“. Toto tam vyhľadá pravdepodobný rok a použije ho, kedykoľvek sa nájde, inak sa vráti k roku dátumu začiatku.
   - **Typ udalosti**, pod ktorým sa má importovať - predvolene Narodeniny.
3. **Kontrola** - každý záznam, pri veľkých zoznamoch kontaktov po jednotlivých stranách, s navrhovaným rozdelením na krstné meno a priezvisko (delí sa pri poslednej medzere, napr. „Anna Maria Miller“ → krstné meno „Anna Maria“, priezvisko „Miller“) a so samotnými narodeninami, všetko predvyplnené a upraviteľné, plus začiarkavacie políčko na vynechanie záznamu, ktorý nechcete. Pole **Späť na predchádzajúcu stranu** navrchu sa vráti na predchádzajúcu stranu alebo z prvej strany na krok Nastavenia bez straty toho, čo už bolo zadané. Názvy polí na tejto strane sa zobrazujú iba v angličtine bez ohľadu na vaše nastavenie jazyka.

Ak sa deň/mesiac a meno záznamu prekrývajú s udalosťou, ktorú už máte (rovnakého typu), označí sa priamo v kroku kontroly ako možný duplikát s uvedením existujúceho záznamu - ak necháte políčko „vytvoriť ako nový“ nezačiarknuté, aktualizuje sa existujúci záznam namiesto pridania druhého, ak ho začiarknete, budete mať oba vedľa seba.

Rovnako ako pri importe CSV, neskoršie opätovné spustenie pre ten istý kalendár aktualizuje presne zodpovedajúce záznamy na mieste (podľa typu + dňa/mesiaca + mena) namiesto vytvárania duplikátov - a čokoľvek, čo krok kontroly nezachytil, sa dá vždy opraviť dodatočne cez vlastné tlačidlo **Konfigurovať** daného záznamu, rovnako ako pri každej ručne pridanej udalosti.

## Súbor vCard (.vcf)

Nájdite **centrálnu položku „Nastavenia Annuals“**, kliknite na **Konfigurovať** a vyberte **„Importovať udalosti“ → „vCard“** - najprv sa otvorí voľba medzi dvoma vetvami:

- **Importovať narodeniny** - sprievodca je totožný s importom ICS - nahratie, potom nastavenia (zámena krstného mena a priezviska, výber typu udalosti), potom stránkovaná kontrola s upraviteľným menom/dátumom, rozpoznávaním duplikátov, voľbou „vytvoriť ako nový alebo aktualizovať existujúci“ a poľom **Späť na predchádzajúcu stranu**. Čítajú sa iba kontakty s nastavenými narodeninami - všetko ostatné sa preskočí.
- **Importovať ostatné dátumy (výročia, ...)** - prečíta každý dátum kontaktu *okrem* narodenín: štandardné pole „Anniversary“ a každý dátum s vlastným označením, ktorý vám vaša aplikácia na kontakty umožňuje pri kontakte pridať (napr. „Anniversary“, „Other“ alebo ručne napísané označenie). Keďže nejde vždy o ten istý druh udalosti, nevyberá sa vopred jeden typ udalosti - krok nastavení ponúka iba prepínač zámeny mien a každý záznam v kontrole má vlastný výber typu udalosti, predvolene Výročie svadby pre všetko označené „Anniversary“ a inak Vlastná udalosť (rozpoznané označenie sa zobrazuje pri každom zázname, takže nesprávny odhad sa ľahko nájde a opraví).

Neskoršie opätovné spustenie ktorejkoľvek vetvy pre tie isté kontakty/dátumy aktualizuje presne zodpovedajúce záznamy na mieste, rovnako ako pri importe ICS/CSV.
