---
title: "Importera en kalender eller kontakter"
description: "Ta in händelser från en ICS-kalender eller en vCard-fil."
---

## ICS-kalender

1. **Ladda upp** filen `.ics`. Bara heldagsposter läses; poster med klockslag (som inte liknar födelsedagar) hoppas över automatiskt.
2. **Inställningar** – tre stycken, alla valfria:
   - **Byt för- och efternamn för alla poster på en gång**, för en källkalender som anger efternamnet först.
   - **Använd året som finns i varje posts beskrivning i stället för dess startdatum.** Många exporterade kalendrar med ”Födelsedagar” ger varje händelse ett fast platshållarår och gömmer det verkliga födelseåret som text i beskrivningen, t.ex. ”född 1985”. Det här söker efter ett rimligt år där och använder det när ett hittas, och annars startdatumets år.
   - **Händelsetyp** att importera som – Födelsedag som standard.
3. **Granska** – varje post, en sida i taget för stora kontaktlistor, med den föreslagna uppdelningen i för- och efternamn (delat vid det sista mellanslaget, t.ex. ”Anna Maria Miller” → förnamn ”Anna Maria”, efternamn ”Miller”) och själva födelsedagen, allt ifyllt och redigerbart, plus en kryssruta för att utesluta poster du inte vill ha. Ett fält **Gå tillbaka till föregående sida** högst upp leder till föregående sida, eller till steget Inställningar från den första sidan, utan att något som redan är ifyllt går förlorat. Fältetiketterna på den här sidan visas bara på engelska, oavsett din språkinställning.

Om en posts dag/månad och namn sammanfaller med en händelse du redan har (av samma typ) flaggas den som en möjlig dubblett direkt i granskningen, med den befintliga postens namn – lämna rutan ”skapa som ny” omarkerad för att uppdatera den befintliga posten i stället för att lägga till en andra, eller markera den för att ta in båda sida vid sida.

Precis som vid import från CSV uppdaterar en ny körning senare för samma kalender poster som matchar exakt på plats (på typ + dag/månad + namn) i stället för att skapa dubbletter – och allt som granskningen inte fångade kan alltid rättas efteråt via den postens egen knapp **Konfigurera**, som för vilken händelse som helst som lagts till för hand.

## vCard-fil (.vcf)

Leta upp **hubbposten ”Annuals-inställningar”**, klicka på **Konfigurera** och välj **”Importera händelser” → ”vCard”** – först får du välja mellan två grenar:

- **Importera födelsedagar** – guiden är densamma som för ICS-importen – ladda upp, sedan inställningar (byt för- och efternamn, välj händelsetyp), sedan granskningen sida för sida med redigerbart namn/datum, upptäckt av dubbletter, valet mellan att skapa ny och uppdatera befintlig, och fältet **Gå tillbaka till föregående sida**. Bara kontakter med en angiven födelsedag läses – allt annat hoppas över.
- **Importera övriga datum (årsdagar, ...)** – läser varje datum på en kontakt *utom* födelsedagen: standardfältet ”Anniversary” plus alla datum med egen etikett som din kontaktapp låter dig lägga till per kontakt (t.ex. ”Anniversary”, ”Other” eller en etikett som skrivits in för hand). Eftersom de inte alla är samma sorts händelse finns det ingen enda händelsetyp att välja i förväg – inställningssteget erbjuder bara reglaget för att byta namn, och varje post i granskningen får en egen väljare för händelsetyp, med Bröllopsdag som standard för allt med etiketten ”Anniversary” och annars Anpassad (den upptäckta etiketten visas bredvid varje post, så att en felgissning är lätt att upptäcka och rätta).

Körs någon av grenarna igen senare för samma kontakter/datum uppdateras poster som matchar exakt på plats, precis som vid import från ICS/CSV.
