---
title: "Helgdagar"
description: "Importera ett lands helgdagar och skollov, och namn på ditt språk."
---

Leta upp **hubbposten ”Annuals-inställningar”** under **Inställningar → Enheter och tjänster → Annuals**, klicka på **Konfigurera** och välj **”Importera händelser” → ”Helgdagar”**. Annuals använder Python-biblioteket [`holidays`](https://pypi.org/project/holidays/) – som redan är ett beroende för den här integrationen, inte en separat nedladdning – och det omfattar **fler än 250 länder och territorier och fler än 150 språk** för helgdagsnamnen, så de flesta länders helgdagar finns direkt. Väljaren erbjuder de 249 av dem som Home Assistants egen landsväljare känner igen – Storbritannien visas som `GB` (dess ISO-kod) i stället för bibliotekets alias `UK`, och Kosovo är inte tillgängligt eftersom det inte har någon officiell kod med två bokstäver alls.

Guiden har tre steg:

1. **Land** – välj i den fullständiga listan som biblioteket `holidays` stöder.
2. **Vad som ska importeras för det landet** – fem val:
   - **Vilket datum**: varje helgdags **faktiska datum**, dess i praktiken **flyttade datum**, eller båda som separata händelser. Bara det faktiska, som standard. Många länder flyttar en helgdag som infaller på en helg till en närliggande vardag – en federal helgdag i USA som infaller på en lördag firas fredagen före.
   - **Vilka delar av ett lov på flera dagar**, för länder som har sådana – se [Skollov](#skollov-och-andra-lov-på-flera-dagar) nedan.
   - **Delstater/provinser**: lämna tomt för bara nationella helgdagar; väljer du några läggs de regionernas egna helgdagar till.
   - **Kategorier** som `public`, `bank`, `school` eller `catholic`. Vilka som erbjuds beror helt på vad det landets helgdagsdata innehåller – se tabellen nedan.
   - **Språk** för helgdagsnamnen, också beroende på landet.

   Vissa kategorier finns bara för vissa regioner – Indiens *Valfri (kvinnor)* gäller bara Himachal Pradesh, Tysklands skollov gäller per delstat. Väljs de utan någon av de regionerna säger steget det och namnger de regioner som har några, i stället för att fortsätta och importera ingenting.
3. **Vilka helgdagar** – varje helgdag som de valen ger, var och en med sitt nästa datum (`Thanksgiving Day - 26.11.2026`), i den ordning de kommer, och en kryssruta för var och en. Bara de markerade importeras. När flera kategorier är valda följer varje helgdags kategori inom parentes. Att avmarkera en helgdag som redan finns i Annuals lämnar den som den är; för att ta bort finns **Ta bort händelser → Helgdagar**.

En helgdag som hela landet firar sparas **en gång**, utan region, oavsett hur många av landets regioner du importerar; bara helgdagar som en region är ensam om sparas per region. Importerar du Kalifornien och Utah får du alltså en enda Thanksgiving, plus Cesar Chavez Day för Kalifornien och Pioneer Day för Utah.

| Kategori | Betydelse |
|---|---|
| Allmän | Lagstadgade nationella helgdagar |
| Bankfridag | Specifikt bankernas lediga dagar |
| Myndighet | Myndigheter och förvaltningar stängda |
| Skollov | Skollov (flera dagar, t.ex. sommarlov – se [Skollov](#skollov-och-andra-lov-på-flera-dagar)) |
| Valfri | Frivilliga helgdagar |
| Valfri (kvinnor) | Frivilliga helgdagar enbart för kvinnliga anställda (Indien: Himachal Pradesh – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Inofficiell | Firas men är inte lagstadgad |
| De facto | Firas i praktiken i hela landet, utan formell rättslig status (t.ex. Schweiz, Sverige) |
| Halvdag | Helgdag på en halv dag |
| Försvarsmakten | Särskilda militära högtidsdagar |
| Arbetsdag | En arbetsdag trots att den ligger nära en helgdag (inarbetningsdag) |
| Katolsk / Kristen / Protestantisk / Ortodox / Judisk / Islamisk / Hinduisk / Sabeisk / Jazidisk | Religiösa högtider |
| Albansk / Armenisk / Bosnisk / Romsk / Serbisk / Turkisk / Vlakisk | Etniska gruppers och minoriteters högtider (mest Nordmakedoniens mångetniska kalender) |

Vilka kategorier som erbjuds för ett visst land beror helt på vad det landets data i biblioteket `holidays` innehåller – de flesta har bara Allmän (och kanske Bankfridag/Skollov); de etniska och minoritetsspecifika ovan är sällsynta undantag för enskilda länder.

Körs guiden igen senare för samma land (och delregion) uppdateras de markerade händelser som redan finns i stället för att dubbletter skapas. En helgdag som landet har lagt till sedan dess visas omarkerad i listan – markera den för att lägga till den. Resultatet säger vilket som är vilket, t.ex. `16 holiday event(s) queued for US (7 new, 9 updated)`. En helgdag matchas på sitt namn på bibliotekets eget standardspråk, utan hänsyn till versaler och gemener – biblioteket ändrar ibland ett namns versaler och inget annat (fem av de tio nederländska allmänna helgdagarna ändrades så mellan två versioner), vilket förr fick en ny import att lägga till ett andra exemplar av var och en. Där ett sådant par redan finns behåller den första starten efter uppdateringen till v3.2.0 stavningen med versal, flyttar över alla helgdagsnamn du har skrivit till den och tar bort den andra, och nämner båda i loggen.

Att välja **flera kategorier på en gång har alltid gett en enda post per helgdag** där de täcker samma datum – biblioteket för in en lagstadgad helgdag under både *public* och *government*, ofta med olika namn i de två. Sedan v3.2.0 gäller det också när kategorierna importeras en efter en, och över de kategorier som redan är importerade: **allmän vinner**. En allmän helgdag ersätter vad som än ligger på dess datum, en import av en annan kategori hoppas över där något redan täcker det, och mellan två icke-allmänna kategorier blir den som importerades först kvar. Skollov på flera dagar omfattas inte av detta, och inte heller en helgdags post *(observed)*, som medvetet är skild från den för det faktiska datumet.

## Skollov och andra lov på flera dagar

![Ett kort som listar start och slut på två tyska delstaters skollov, plus start och slut på en semesterresa på flera dagar](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

De flesta helgdagar är en enda dag. Det är inte skollov, och importen behandlar dem som de lov de är. Tre kryssrutor avgör vad du får, i valfri kombination:

| Alternativ | Skapar | Standard |
|---|---|---|
| **Importera lovets första dag** | `Summer Break (start)` | På |
| **Importera lovets sista dag** | `Summer Break (end)` | Av |
| **Importera varje lovdag** | `Summer Break (day 1)` … `(day 45)`, en händelse var | Av |

De tilläggen översätts till Home Assistants eget språk – en tysk server skriver `(Beginn)`, `(Ende)`, `(Tag 3)`. Formuleringen bestäms när posten skapas, så ett senare byte av serverns språk döper inte om händelser du redan har.

Alternativen visas bara för länder vars helgdagsdata faktiskt innehåller sådana lov – i praktiken den handfull som har kategorin **Skollov**. Allt annat importeras precis som förut.

**Den första och den sista dagen räknas ut, de hämtas inte ur data.** En skolkalender listar bara skoldagar: Bayerns höstlov 2026 anges som mån 2 nov till fre 6 nov. Men skolan slutar fredagen före och börjar igen måndagen efter, så lovet varar egentligen lör 31 okt till sön 8 nov – och det är det som importeras. Den första dagen hittas genom att räkna bakåt över helgen och eventuella angränsande allmänna helgdagar, den sista genom att räkna framåt på samma sätt. Helgen kommer från landet självt i stället för att antas vara lördag och söndag, så Israels helg på fredag/lördag ger också rätt datum. En allmän helgdag intill ett lov tas också med: ett lov i Berlin som anges som den enda fredagen efter Kristi himmelsfärdsdag importeras som tors till sön, eftersom torsdagen är Kristi himmelsfärdsdag.

**Ett namn kan omfatta flera lov.** Bayern för in både sitt februarilov och sitt påsklov som `Oster-/Frühjahrsferien`; varje tysk delstat för in slutet på ett jullov och början på nästa som `Weihnachtsferien`. Loven hittas därför som följder av sammanhängande dagar och inte efter namn, och ett lov som går över nyår förblir ett enda lov i stället för att delas vid den 1 januari. En allmän helgdag *inuti* ett lov delar det inte heller, även om den inte är en skoldag och därför inte listas – Baden-Württembergs påsklov har långfredagen, en helg och annandag påsk mitt i. Bara en vanlig arbetsdag emellan gör det till två lov.

**Sammansatta namn tas isär.** Där två lov delar ett sammansatt namn får varje lov sitt eget: `Oster-/Frühjahrsferien` blir `Osterferien` och `Frühjahrsferien`, och på engelska blir `Easter/Spring Break` till `Easter Break` och `Spring Break`. Vilken halva som hör till vilket lov avgörs av de allmänna helgdagar som lovet faktiskt innehåller, aldrig av ordningen halvorna står i – Bayern skriver påsken först, men dess *senare* lov är påsklovet och dess februarilov är vårlovet. Ett lov utan någon allmän helgdag alls får den halva som ingen helgdag förankrar någonstans; det är så Bayerns februarilov och Hamburgs marslov båda blir `Frühjahrsferien`. Där ett språk bygger sammansättningen åt andra hållet – ukrainska och thailändska sätter det gemensamma ordet först och snedstrecket i slutdelen – lämnas namnet helt i stället för att delas fel. Lov som inte kan skiljas åt på det sättet behåller det sammansatta namnet, numrerade `(2)`, `(3)`.

Skärmbilden ovan är ett enda kort som visar allt detta på en gång – Bayerns och Baden-Württembergs skollov importerade med **första dagen** och **sista dagen** markerade, plus en semesterresa på flera dagar ([Händelser som sträcker sig över flera dagar](../one-time/#händelser-som-sträcker-sig-över-flera-dagar)) och, vid *Vacation*, en vanlig engångshändelse på en dag som inte har något tillägg, eftersom det inte finns något att skilja åt. Två detaljer är värda att peka på:

- **De två delstaterna skiljer sig där de faktiskt skiljer sig.** Deras höstlov börjar med en veckas mellanrum (24 okt mot 31 okt) och deras jullov med en dags mellanrum (23 dec mot 24 dec), så de förblir separata rader. Men båda julloven *slutar* samma söndag, och med *Slå ihop helgdagar som flera länder delar* påslaget listar den enda raden båda platserna: `DE (Baden-Württemberg) · DE (Bayern)`. Sammanslagningen sker per del av ett lov, inte per lov.
- **Varje datum är uträknat, inget av dem är listat.** Lör 24 okt, lör 31 okt, sön 1 nov, sön 8 nov – alla är lördagar eller söndagar, ingen av dem en skoldag, ingen av dem i helgdagsdatabasen. Det är de dagar då skolan faktiskt slutar och börjar igen.

> **Obs!** Om du har importerat skollov med en tidigare version importerar du samma land och region igen: de posterna uppdateras på plats och flyttas från den första listade skoldagen till dagen då skolan faktiskt slutar. Inget dubbleras, och inget behöver tas bort först.

## Helgdagsnamn på ditt språk

Varje importerad helgdag behåller namnet den importerades med. Där biblioteket `holidays` inte har någon översättning till ditt språk – eller där du helt enkelt vill ha en annan formulering – klickar du på **Konfigurera** på den helgdagen och väljer **Namn och översättningar**: välj ett språk, skriv namnet, klart. Det importerade namnet går också att redigera, så `Assumption Day` kan bli `Assumption of Mary`.

En börsdag har två fält där, ett per formulering: sitt **Namn**, marknadens status (`European Central Bank closed`), ifyllt med hur Annuals formulerar den på det språk du har valt, och sin **Anledning**, helgdagen den infaller på (`New Year's Day`). Kortet visar var och en på betraktarens språk där du har skrivit en.

De här namnen har en egen CSV för export och import, skild från exporten av händelser: **Konfigurera → Översättningar av helgdagar**. Bara helgdagar som du faktiskt har gett ett namn finns med i den. Dess kolumner är `country,subdivision,category,holiday_key,observed,language,name,status` – för en börsdag är `name` dess anledning och `status` dess eget namn, för en helgdag förblir `status` tomt. En fil från tiden innan `status` fanns importeras som den alltid har gjort.

Ger du flera länders versioner av en och samma helgdag samma namn kan kortet också slå ihop dem till en enda rad – se [Helgdagar från flera platser](../card-settings/#helgdagar-från-flera-platser).
