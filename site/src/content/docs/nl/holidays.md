---
title: "Feestdagen"
description: "De feestdagen van een land, schoolvakanties en namen in jouw taal importeren."
---

Zoek het **hub-item "Annuals-instellingen"** onder **Instellingen → Apparaten en diensten → Annuals**, klik op **Configureer** en kies **"Evenementen importeren" → "Feestdagen"**. Annuals gebruikt de Python-bibliotheek [`holidays`](https://pypi.org/project/holidays/) - al een afhankelijkheid van deze integratie, geen aparte download - die **meer dan 250 landen en gebieden en meer dan 150 talen** voor feestdagnamen omvat, zodat de feestdagen van de meeste landen direct beschikbaar zijn. De kiezer biedt de 249 ervan die de eigen landenkiezer van Home Assistant herkent - het Verenigd Koninkrijk verschijnt als `GB` (zijn ISO-code) in plaats van als de alias `UK` van de bibliotheek, en Kosovo is niet beschikbaar omdat het helemaal geen officiële tweelettercode heeft.

De wizard bestaat uit drie stappen:

1. **Land** - kies uit de volledige lijst die de bibliotheek `holidays` ondersteunt.
2. **Wat er voor dat land wordt geïmporteerd** - vijf keuzes:
   - **Welke datum**: de **werkelijke datum** van elke feestdag, de **vervangende datum** waarop hij in de praktijk wordt gevierd, of beide als aparte evenementen. Standaard alleen de werkelijke. Veel landen verschuiven een feestdag die in het weekend valt naar een nabije doordeweekse dag - een Amerikaanse federale feestdag op zaterdag wordt op de vrijdag ervoor gevierd.
   - **Welke delen van een meerdaagse vakantie**, voor landen die ze hebben - zie [Schoolvakanties](#schoolvakanties-en-andere-meerdaagse-vakanties) hieronder.
   - **Deelstaten/provincies**: laat leeg voor alleen landelijke feestdagen; kies je er een paar, dan komen de eigen feestdagen van die regio's erbij.
   - **Categorieën** zoals `public`, `bank`, `school` of `catholic`. Welke worden aangeboden, hangt volledig af van wat de feestdaggegevens van dat land bieden - zie de tabel hieronder.
   - **Taal** voor de feestdagnamen, ook afhankelijk van het land.

   Sommige categorieën bestaan maar voor sommige regio's - *Optioneel (vrouwen)* van India hoort alleen bij Himachal Pradesh, de Duitse schoolvakanties zijn per deelstaat. Kies je ze zonder een van die regio's, dan zegt de stap dat en noemt hij de regio's die ze wel hebben, in plaats van door te gaan en niets te importeren.
3. **Welke feestdagen** - elke feestdag die uit die keuzes volgt, met de eerstvolgende datum (`Thanksgiving Day - 26.11.2026`), in de volgorde waarin ze eraan komen, en een selectievakje bij elk. Alleen de aangevinkte worden geïmporteerd. Zijn er meerdere categorieën gekozen, dan staat de categorie van elke feestdag erachter tussen haakjes. Een feestdag uitvinken die al in Annuals staat, laat die zoals hij is; verwijderen doe je met **Evenementen verwijderen → Feestdagen**.

Een feestdag die het hele land viert, wordt **één keer** opgeslagen, zonder regio, hoeveel regio's van dat land je ook importeert; alleen feestdagen die een regio voor zichzelf heeft, worden per regio bewaard. Importeer je Californië en Utah, dan krijg je dus één Thanksgiving, plus Cesar Chavez Day voor Californië en Pioneer Day voor Utah.

| Categorie | Betekenis |
|---|---|
| Officieel | Wettelijke nationale feestdagen |
| Bankfeestdag | Specifiek dagen waarop de banken gesloten zijn |
| Overheid | Overheids- en administratieve kantoren gesloten |
| Schoolvakantie | Schoolvakanties (meerdaags, bijv. zomervakantie - zie [Schoolvakanties](#schoolvakanties-en-andere-meerdaagse-vakanties)) |
| Optioneel | Optionele/vrij te kiezen feestdagen |
| Optioneel (vrouwen) | Optionele feestdagen alleen voor vrouwelijke werknemers (India: Himachal Pradesh - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Onofficieel | Gevierd, maar niet wettelijk voorgeschreven |
| De facto | In de praktijk landelijk gevierd, zonder formele wettelijke status (bijv. Zwitserland, Zweden) |
| Halve dag | Feestdag van een halve dag |
| Krijgsmacht | Militaire gedenkdagen |
| Werkdag | Een werkdag ondanks de nabijheid van een feestdag (inhaaldag) |
| Katholiek / Christelijk / Protestants / Orthodox / Joods / Islamitisch / Hindoeïstisch / Sabisch / Jezidisch | Religieuze feestdagen |
| Albanees / Armeens / Bosnisch / Roma / Servisch / Turks / Vlachs | Feestdagen van etnische groepen/minderheden (vooral uit de multi-etnische kalender van Noord-Macedonië) |

Welke categorieën voor een bepaald land worden aangeboden, hangt volledig af van wat de gegevens van de bibliotheek `holidays` voor dat land bieden - de meeste kennen alleen Officieel (en misschien Bankfeestdag/Schoolvakantie); de etnische en minderheidscategorieën hierboven zijn zeldzame, landspecifieke uitzonderingen.

De wizard later opnieuw uitvoeren voor hetzelfde land (en dezelfde regio) werkt de aangevinkte evenementen bij die er al zijn, in plaats van duplicaten aan te maken. Een feestdag die het land sindsdien heeft toegevoegd, staat niet aangevinkt in de lijst - vink hem aan om hem toe te voegen. Het resultaat zegt wat wat is, bijv. `16 holiday event(s) queued for US (7 new, 9 updated)`. Een feestdag wordt herkend aan zijn naam in de eigen standaardtaal van de bibliotheek, waarbij hoofdletters geen rol spelen - die bibliotheek herschrijft af en toe alleen de hoofdletters van een naam (vijf van de tien Nederlandse feestdagen veranderden zo tussen twee releases), waardoor een nieuwe import vroeger van elk een tweede exemplaar toevoegde. Waar zo'n paar al bestaat, behoudt de eerste start na het bijwerken naar v3.2.0 de spelling met hoofdletters, verplaatst de feestdagnamen die je hebt getypt daarnaartoe en verwijdert de andere, waarbij beide in het logboek worden genoemd.

Kies je **meerdere categorieën tegelijk, dan heeft dat altijd al één item per feestdag opgeleverd** waar ze dezelfde datum beslaan - de bibliotheek plaatst een wettelijke feestdag zowel onder *public* als onder *government*, vaak onder een andere naam in elk. Sinds v3.2.0 geldt dat ook als de categorieën na elkaar worden geïmporteerd, en voor alle categorieën die al geïmporteerd zijn: **officieel wint**. Een officiële feestdag vervangt al het andere op zijn datum, een import van een andere categorie wordt overgeslagen waar er al iets staat, en tussen twee niet-officiële categorieën blijft de eerst geïmporteerde. Meerdaagse schoolvakanties vallen hierbuiten, net als het *(observed)*-item van een feestdag, dat bewust losstaat van het item met de werkelijke datum.

## Schoolvakanties en andere meerdaagse vakanties

![Een kaart met het begin en einde van de schoolvakanties van twee Duitse deelstaten, plus het begin en einde van een meerdaagse vakantiereis](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

De meeste feestdagen duren één dag. Schoolvakanties niet, en de import behandelt ze als de vakanties die ze zijn. Drie selectievakjes bepalen wat je krijgt, in elke combinatie:

| Optie | Maakt aan | Standaard |
|---|---|---|
| **Eerste vakantiedag importeren** | `Summer Break (start)` | Aan |
| **Laatste vakantiedag importeren** | `Summer Break (end)` | Uit |
| **Elke vakantiedag importeren** | `Summer Break (day 1)` … `(day 45)`, elk een eigen evenement | Uit |

Die achtervoegsels worden vertaald naar de eigen taal van Home Assistant - een Duitse server schrijft `(Beginn)`, `(Ende)`, `(Tag 3)`. De tekst ligt vast zodra het item wordt aangemaakt, dus als je later de taal van de server wijzigt, krijgen evenementen die je al hebt geen nieuwe naam.

De opties verschijnen alleen voor landen waarvan de feestdaggegevens zulke vakanties echt bevatten - in de praktijk de paar met een categorie **Schoolvakantie**. Al het andere wordt precies zo geïmporteerd als voorheen.

**De eerste en de laatste dag worden berekend, niet uit de gegevens overgenomen.** Een schoolkalender bevat alleen schooldagen: de herfstvakantie van 2026 in Beieren staat vermeld als ma 2 nov tot vr 6 nov. Maar de school stopt op de vrijdag ervoor en begint weer op de maandag erna, dus de vakantie loopt in werkelijkheid van za 31 okt tot zo 8 nov - en dat is wat er wordt geïmporteerd. De eerste dag wordt gevonden door terug te tellen over het weekend en eventuele aangrenzende feestdagen, de laatste dag door op dezelfde manier vooruit te tellen. Het weekend komt van het land zelf en wordt niet zomaar als zaterdag en zondag aangenomen, dus ook het weekend van Israël op vrijdag/zaterdag levert de juiste datums op. Een feestdag naast een vakantie wordt er ook bij getrokken: een Berlijnse vakantie die als alleen de vrijdag na Hemelvaartsdag staat vermeld, wordt geïmporteerd als do tot zo, omdat de donderdag Hemelvaartsdag is.

**Eén naam kan meerdere vakanties omvatten.** Beieren noemt zowel zijn vakantie in februari als zijn paasvakantie `Oster-/Frühjahrsferien`; elke Duitse deelstaat noemt het einde van de ene kerstvakantie en het begin van de volgende `Weihnachtsferien`. Vakanties worden daarom gevonden als reeksen van opeenvolgende dagen en niet op naam, en een vakantie over de jaarwisseling blijft één vakantie in plaats van op 1 januari te worden gesplitst. Een feestdag *binnen* een vakantie splitst haar ook niet, al is het geen schooldag en staat hij dus niet vermeld - de paasvakantie van Baden-Württemberg heeft Goede Vrijdag, een weekend en tweede paasdag in het midden. Alleen een gewone werkdag ertussen maakt er twee vakanties van.

**Samengevoegde namen worden uit elkaar gehaald.** Waar twee vakanties één samengestelde naam delen, krijgt elke vakantie haar eigen naam: `Oster-/Frühjahrsferien` wordt `Osterferien` en `Frühjahrsferien`, en in het Engels wordt `Easter/Spring Break` opgedeeld in `Easter Break` en `Spring Break`. Welke helft bij welke vakantie hoort, wordt bepaald door de feestdagen die de vakantie werkelijk bevat, nooit door de volgorde waarin de helften staan geschreven - Beieren schrijft Pasen eerst, maar zijn *latere* vakantie is die van Pasen en zijn vakantie in februari is die van het voorjaar. Een vakantie zonder enige feestdag krijgt de helft die nergens aan een feestdag vastzit; zo heten de vakantie van Beieren in februari en die van Hamburg in maart allebei `Frühjahrsferien`. Waar een taal de samenstelling andersom opbouwt - Oekraïens en Thai zetten het gedeelde woord voorop en de schuine streep in het vervolg - blijft de naam heel in plaats van verkeerd te worden gesplitst. Vakanties die zo niet te onderscheiden zijn, houden de samengevoegde naam, genummerd `(2)`, `(3)`.

De schermafbeelding hierboven is één kaart die dit allemaal tegelijk toont - de schoolvakanties van Beieren en Baden-Württemberg, geïmporteerd met **eerste dag** en **laatste dag** aangevinkt, plus een meerdaagse vakantiereis ([Evenementen van meerdere dagen](../one-time/#evenementen-van-meerdere-dagen)) en, bij *Vacation*, een gewoon eendaags eenmalig evenement zonder achtervoegsel, omdat er niets te onderscheiden valt. Twee details zijn het vermelden waard:

- **De twee deelstaten verschillen waar ze echt verschillen.** Hun herfstvakanties beginnen een week na elkaar (24 okt tegenover 31 okt) en hun kerstvakanties een dag na elkaar (23 dec tegenover 24 dec), dus dat blijven aparte rijen. Maar beide kerstvakanties *eindigen* op dezelfde zondag, en met *Feestdagen samenvoegen die meerdere landen delen* aan noemt die ene rij beide plaatsen: `DE (Baden-Württemberg) · DE (Bayern)`. Samenvoegen gebeurt per deel van een vakantie, niet per vakantie.
- **Elke datum is berekend, geen ervan staat vermeld.** Za 24 okt, za 31 okt, zo 1 nov, zo 8 nov - allemaal weekenddagen, geen ervan een schooldag, geen ervan in de feestdagendatabase. Het zijn de dagen waarop de school echt stopt en weer begint.

> **Let op:** als je met een eerdere versie schoolvakanties hebt geïmporteerd, importeer dan hetzelfde land en dezelfde regio opnieuw: die items worden ter plekke bijgewerkt en verschuiven van de eerst vermelde schooldag naar de dag waarop de school echt stopt. Er wordt niets gedupliceerd, en er hoeft vooraf niets te worden verwijderd.

## Feestdagnamen in jouw taal

Elke geïmporteerde feestdag houdt de naam waaronder hij is geïmporteerd. Waar de bibliotheek `holidays` geen vertaling voor jouw taal heeft - of waar je gewoon een andere formulering wilt - klik je bij die feestdag op **Configureer** en kies je **Naam en vertalingen**: kies een taal, typ de naam, klaar. Ook de geïmporteerde naam is te bewerken, dus `Assumption Day` kan `Assumption of Mary` worden.

Een beursdag heeft daar twee velden, één per formulering: de **Naam**, de status van de beurs (`European Central Bank closed`), vooraf ingevuld met hoe Annuals dat verwoordt in de taal die je hebt gekozen, en de **Reden**, de feestdag waarop hij valt (`New Year's Day`). De kaart toont elk in de taal van de kijker waar je er een hebt geschreven.

Deze namen gaan heen en terug via een eigen CSV, los van de export van evenementen: **Configureer → Vertalingen van feestdagen**. Alleen feestdagen die je echt een naam hebt gegeven, staan erin. De kolommen zijn `country,subdivision,category,holiday_key,observed,language,name,status` - bij een beursdag is `name` de reden en `status` de eigen naam, bij een feestdag blijft `status` leeg. Een bestand van voordat `status` bestond, wordt geïmporteerd zoals altijd.

Geef je de versies van één feestdag uit meerdere landen dezelfde naam, dan kan de kaart ze ook tot één rij samenvoegen - zie [Feestdagen uit meerdere plaatsen](../card-settings/#feestdagen-uit-meerdere-plaatsen).
