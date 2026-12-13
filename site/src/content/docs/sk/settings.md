---
title: "Nastavenia Annuals"
description: "Míľniky, zoznamy úloh, import, export a odstraňovanie na jednom mieste."
---

Niekoľko nástrojov, ktoré sa týkajú všetkých udalostí - prahy míľnikov, priraďovanie zoznamov úloh, hromadný import/export, preklady názvov sviatkov a hromadné odstraňovanie - je na jednom mieste, oddelene od jednotlivých udalostí: v **centrálnej položke „Nastavenia Annuals“**, ktorá sa vytvorí počas [prvého nastavenia](../setup/). Nájdite ju v časti **Nastavenia → Zariadenia a služby → Annuals** a kliknite na **Konfigurovať**:

![Ponuka centra Nastavenia Annuals](../../../assets/docs/annuals-settings-summary.png)

## Nastavenia výročí (automatické míľniky)

Okrem ručného príznaku **VIP Annual** ([Pridanie udalosti](../events/)) dokáže Annuals automaticky označiť udalosť ako **dôležitú** podľa jej najbližšieho poradového čísla - napr. 18., 30. alebo 50. narodeniny alebo 25. výročie svadby. Počíta sa to pre každý typ udalosti zo zoznamu poradových čísel míľnikov, ktorý sa upravuje v časti **Nastavenia Annuals → Konfigurovať → Nastavenia výročí**.

Každý typ udalosti má vlastný zoznam poradových čísel oddelených čiarkami (napr. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` pre narodeniny), predvyplnený rozumnými kultúrnymi hodnotami - okrúhle čísla plus tradičné „významné“ narodeniny, pri pracovných výročiach kroky po 5 rokoch a podobne. Úpravou poľa zmeníte jeho míľniky, jeho úplným vymazaním vypnete rozpoznávanie „dôležité“ pre daný typ. Meniny a vlastné udalosti nemajú kultúrnu zvyklosť, preto sú predvolene prázdne (nikdy nie sú automaticky „dôležité“), pokiaľ nenastavíte vlastný zoznam.

`vip` aj `important` sú dostupné ako atribúty senzora (pozri [Vytvorené entity](../entities/)) a oba vstupujú do filtrov a odznakov [vlastnej karty panela](../card/) - VIP je ručný, trvalý príznak jednej udalosti; dôležitosť je automatická a platí iba v konkrétnom roku, keď sa míľnik dosiahne.

Ten istý formulár sa končí poľom **Zoznamy úloh**, v ktorom sa vyberajú zoznamy `todo.*`, ktorých ešte otvorené položky majú označiť udalosť. Každý senzor udalosti potom nesie atribút `todo` (pozri [Vytvorené entity](../entities/)) - `true`, kým je k nej priradená aspoň jedna otvorená položka, inak `false` - takže šablóna, automatizácia alebo ktorákoľvek iná karta môže reagovať na „pri tejto udalosti ešte treba niečo urobiť“ bez karty Annuals. Položka sa priraďuje rovnako, ako ju priraďuje [karta panela](../card-settings/#úlohy): najprv podľa termínu, potom podľa toho, či jej vlastný text pomenúva udalosť (celé meno, meno, typ, poradové číslo), pričom položka, ktorá rovnako dobre zodpovedá dvom udalostiam, zostane nepriradená. Atribút sa aktualizuje pri každej zmene niektorého z vybraných zoznamov a znova po polnoci, keď sa posunie najbližší dátum udalostí; ak pole necháte prázdne, funkcia je vypnutá a `todo` je všade jednoducho `false`.

Toto pole je zámerne oddelené od vlastnej možnosti **Úlohy** na karte panela: toto je na strane servera a zdieľa ho všetko, čo číta senzor, kým to na karte platí pre jednu kartu a odovzdáva jej aj samotné položky, ktoré potrebuje, aby mohla ponúknuť ich odškrtnutie. Zvyčajne sa nastavia na tie isté zoznamy, ale ani jedno nevyžaduje druhé.

## Importovať udalosti

![Výber zdroja pre import udalostí](../../../assets/docs/annuals-settings-import.png)

Vyberte zdroj, z ktorého chcete importovať - užitočné na prenesenie celého zoznamu kontaktov, kalendára alebo sviatkov krajiny naraz namiesto pridávania udalostí po jednej:

- **[CSV](../import-csv/)** - obyčajný tabuľkový súbor, jeden riadok na udalosť.
- **[Kalendár ICS](../import-calendar/#kalendár-ics)** - exportovaný kalendár „Narodeniny“.
- **[vCard](../import-calendar/#súbor-vcard-vcf)** - exportovaná vizitka kontaktu, buď narodeniny, alebo každý iný dátum kontaktu (výročia, ...).
- **[Sviatky](../holidays/)** - štátne sviatky celej krajiny (a voliteľne kraja/štátu).
- **[Burzy](../stock-exchange/)** - dni, keď je burza zatvorená, a dni, keď zatvára skôr.

## Exportovať udalosti do CSV

Vytvorí CSV so všetkými udalosťami, ktoré ste pridali alebo importovali zo súboru CSV, ICS alebo vCard, pripravené na opätovný import bez zmeny alebo ako záloha - pozri [Export udalostí](../export/).

## Odstrániť udalosti

Odstráni iba udalosti, ktoré naozaj vytvoril konkrétny zdroj - **Importované z ICS**, **Importované z vCard**, **Sviatky** alebo **Burzy** - bez toho, aby sa dotkol ručne pridaných udalostí, udalostí importovaných z CSV alebo udalostí z iného zdroja. Vlastná stránka každého importu vysvetľuje jeho možnosť odstránenia v súvislostiach. Sviatky sa dajú odstrániť po dávkach podľa krajiny/regiónu, viac naraz alebo všetky jedným krokom.

## Odstrániť všetky údaje Annuals

Natrvalo odstráni každú položku udalosti, zdieľané kalendáre a samotné centrum - celú integráciu a všetko, čo vytvorila. Pred akýmkoľvek odstránením treba potvrdiť obrazovku s upozornením; nedá sa to vrátiť späť.
