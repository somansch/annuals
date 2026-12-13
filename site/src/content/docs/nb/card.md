---
title: "Kortet"
description: "Legg til kortet, språket og størrelsen, og Home Assistants eget Kalender-kort."
---

Annuals har med sitt eget Lovelace-kort (`custom:annuals-card`). Det er ingen egen frontend-pakke å installere: Det følger med integrasjonen og registrerer seg selv automatisk.

Legg det til på et dashbord på vanlig måte – søk etter «Annuals Card» i kortvelgeren – eller legg det til **Etter entitet**. Velger du en Annuals-hendelsessensor, en av Annuals' egne kalendere eller en hvilken som helst annen kalender der, er kortet blant forslagene, allerede konfigurert for det du valgte.

Alt etter det stilles inn i den visuelle editoren, uten YAML: hvilke hendelsestyper som vises, tidsvinduet, filtrene VIP og Important, utseendet til hvert element i en rad, hvordan rader for tidligere hendelser, i dag og snart ser ut, og eventuelt et bakgrunnsbilde eller en bakgrunnsfarge. Hvis du har importert både den faktiske *og* den flyttede datoen til en helligdag, slår **Foretrekk flyttet dato** (Innstillinger → Hendelser) paret sammen til én oppføring – den fjerner suffikset «(observed)» og skjuler duplikatet.

Kortets egne tekster (ikke integrasjonens entiteter og konfigurasjonsdialoger, som følger språkinnstillingen på serveren) følger **språket i din personlige profil** – **Språk** på profilsiden din (klikk på navnet ditt nederst i sidepanelet) – og finnes på de samme 18 språkene som resten av integrasjonen.

For å overstyre det per kort setter du **Språk** (Innstillinger → Generelt) til en av disse 18 språkkodene: Kortet leses da likt for alle som ser det, uansett hvem sin profil det ses med – nyttig for et nettbrett på veggen, et felles dashbord i husholdningen, eller ganske enkelt et kort du vil ha på et bestemt språk. Det gjelder kortets egne tekster og formateringen av dato og klokkeslett samlet, så de to ender aldri på ulike språk. Står det på **Automatisk**, ser hver leser fortsatt sitt eget språk, akkurat som før. *Redigereren* til kortet holder seg alltid til ditt eget profilspråk, så du blir aldri sittende fast i et skjema du ikke finner ut av fordi du har låst et kort til et språk du ikke leser. Mangler et språk? Lenken **«Mangler språket ditt?»** rett under åpner et forhåndsutfylt ønske om det.

**Tekst uten hendelser** (Innstillinger → Generelt) er det kortet skriver i stedet for listen når det ikke har noe å vise. Står den tom, er det den innebygde frasen, oversatt til språket kortet leses på – på samme måte som en tom **Korttittel** beholder standardtittelen. Utseendet ligger i Layout → **Design**, i en blokk rett under Korttittel: en farge, en størrelse og de fire stilbryterne, som for alle andre elementer. Begge oppsettene bruker den samme linjen, så blokken er alltid med i listen i stedet for å følge radkolonnene.

Én integrasjon, seks måter å lese de samme hendelsene på – listevisningen, Timeline, et kompakt kort på én linje, den minimale raden, gjøremålene det følger med på, og en liste i agendastil:

![Seks måter å lese de samme hendelsene på, side om side: listen med søkefeltet, Timeline, et kompakt kort på én linje, den minimale raden, gjøremålene det følger med på, og en agenda der kalendernavigeringen står over én datoblokk per dag](../../../assets/docs/annuals-card-summary.png)

## Kortstørrelse

Et kort i en visning med **seksjoner** kan endre størrelse: Åpne editoren, velg fanen **Layout**, så setter den ene glidebryteren bredden i tolvdeler av seksjonen og den andre høyden i rader på 56px. Kortet tar nøyaktig det det får. Høyden følger innholdet til du låser et antall rader – **Automatisk høyde** – for det er det dette kortet er: en liste så lang som hendelsene i den. Låses det lavere enn hendelsene krever, ruller listen innenfor høyden den har.

Minstemålet er **én rad**, og **seks av tolv kolonner** i listeoppsettet: Under omtrent 240px begynner radene å gå ut over sin egen bredde, og navnene brytes til kortet er dobbelt så høyt. **Timeline** ber om fire, siden det er én vannrett akse som holder sammen på langt mindre bredde.

![Et høyt listekort foldet etter fem hendelser med en pil under dem, et Timeline-kort og et kort på én rad som viser én hendelse](../../../assets/docs/annuals-card-flexible-sizing.png)

**Fold sammen resten** (Layout → **Listevisning**) viser bare de første hendelsene og legger resten bak en pil, der **Synlige hendelser** sier hvor mange som står før den – tre hvis du ikke sier noe annet. Resten bygges ikke i det hele tatt før pilen trykkes, så en lang liste bak folden koster ingenting. Pilen står under listen og ikke i den, og blir stående mens listen ruller under den. Å trykke på den er en visning, ikke en innstilling: Det skrives aldri til dashbordet, så når du folder ut et kort på telefonen din, foldes det ikke ut for alle andre. Bare i listeoppsettet – [Timeline](../card-timeline/) har allerede sine egne **Detaljer** under aksen.

**Minimal (én rad, smale kanter)** ligger rett under *Kompakt* i den samme fanen, og tilbys mens Kompakt er på. Den reduserer kortets egne kanter fra 16px til 6px og radens egen avstand fra 6px til 2px, og det er det som gjør at én enkelt rad får plass i et kort som er én rutenettsrad høyt – de vanlige kantene alene tar mer enn halvparten av det, og en rad med ikon trenger 42px av de 56. Raden sentreres i den høyden som er igjen, i stedet for å henge fra overkanten. Begge reduksjonene er for et kort som viser **én hendelse**: Med flere blir resten klippet eller må rulles, akkurat som før.

## Det innebygde Kalender-kortet

Legg til et **Kalender-kort** som peker på én eller flere av `calendar.annuals_<type>`-entitetene for en innebygd kalendervisning:

![Kalenderne per type](../../../assets/docs/calendars.png)

**Annuals' egne `calendar.annuals_*`-entiteter virker akkurat som alle andre Home Assistant-kalendere** – sett dem inn i det innebygde Kalender-kortet eller i et hvilket som helst annet kort som støtter kalenderentiteter. **Eller snu på det:** Bruk Annuals' eget dashbordkort, og hent inn de *eksisterende* kalenderne dine (Google, CalDAV, Local Calendar, ...) ved siden av Annuals-hendelsene i samme kort – se [Eksterne kalendere](../card-settings/#eksterne-kalendere).
