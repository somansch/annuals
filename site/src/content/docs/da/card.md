---
title: "Kortet"
description: "Tilføj kortet, dets sprog, dets størrelse og Home Assistants eget kalenderkort."
---

Annuals har sit eget Lovelace-kort med (`custom:annuals-card`). Der er ingen separat frontend-pakke at installere: det følger med integrationen og registrerer sig selv automatisk.

Tilføj det til et betjeningspanel på den normale måde – søg efter "Annuals Card" i kortvælgeren – eller tilføj det **efter entitet**. Vælger du dér en begivenhedssensor fra Annuals, en af Annuals' egne kalendere eller en hvilken som helst anden kalender, tilbydes kortet blandt forslagene, allerede indstillet til det, du valgte.

Alt derefter indstilles i den visuelle editor, ingen YAML nødvendig: hvilke begivenhedstyper der vises, tidsvinduet, filtrene VIP og Important, udseendet af hvert element i en række, hvordan rækker for tidligere, i dag og snart ser ud, og et valgfrit baggrundsbillede eller en baggrundsfarve. Hvis du har importeret en helligdags faktiske *og* flyttede dato, samler **Foretræk flyttet dato** (Indstillinger → Begivenheder) parret til én post – den fjerner tilføjelsen "(observed)" og skjuler dubletten.

Kortets egne tekster (ikke integrationens entiteter og konfigurationsdialoger, som følger serverens sprogindstilling) følger **dit personlige profilsprog** – **Sprog** på din profilside (klik på dit navn nederst i sidepanelet) – og findes på de samme 18 sprog som resten af integrationen.

For at tilsidesætte det pr. kort sætter du **Sprog** (Indstillinger → Generelt) til en af de 18 sprogkoder: så læses kortet ens for alle, der ser det, uanset hvis profil der kigger – nyttigt for en vægmonteret tablet, et fælles betjeningspanel i husstanden eller simpelthen et kort, du vil have på et bestemt sprog. Det dækker både kortets egen tekst og dets formatering af dato og klokkeslæt, så de to aldrig ender på forskellige sprog. Med **Automatisk** ser hver læser fortsat sit eget sprog, præcis som før. Kortets *editor* forbliver altid på dit eget profilsprog, så et kort, der er låst til et sprog, du ikke læser, aldrig efterlader dig i en formular, du ikke kan finde ud af igen. Mangler der et sprog? Linket **"Mangler dit sprog?"** lige nedenunder åbner et forudfyldt ønske om det.

**Tekst uden begivenheder** (Indstillinger → Generelt) er det, kortet skriver i stedet for listen, når det ikke har noget at vise. Står feltet tomt, er det den indbyggede tekst, oversat til det sprog, kortet læses på – ligesom en tom **Korttitel** beholder standardtitlen. Dens eget udseende ligger under Layout → **Design**, i en blok direkte under Korttitel: en farve, en størrelse og de fire stilkontakter, som for ethvert andet element. Begge layouts falder tilbage til den samme linje, så blokken vises altid i stedet for at følge rækkekolonnerne.

Én integration, seks måder at læse de samme begivenheder på – listevisningen, Timeline, et kompakt kort på én linje, den minimale række, de opgaver, kortet holder øje med, og en liste i agenda-stil:

![Seks visninger af de samme begivenheder side om side: listen med sit søgefelt, tidslinjen, et kompakt kort på én linje, den minimale række, de opgaver, kortet holder øje med, og en agenda, hvis kalendernavigation står over én datoblok pr. dag](../../../assets/docs/annuals-card-summary.png)

## Kortets størrelse

Et kort i en visning med **sektioner** kan ændre størrelse: åbn dets editor, vælg fanen **Layout**, og én skyder sætter bredden i tolvtedele af sektionen, mens den anden sætter højden i rækker på 56px. Kortet fylder præcis det, det får. Højden følger indholdet, indtil du fastlåser et antal rækker – **Automatisk højde** – for sådan er dette kort: en liste, der er lige så lang som begivenhederne i den. Fastlåses det kortere end sine begivenheder, ruller listen inden for den højde, den har.

Mindstemålet er **én række** og **seks af tolv kolonner** i listelayoutet: under ca. 240px begynder rækkerne at løbe ud over deres egen bredde, og navnene ombrydes, til kortet er dobbelt så højt. **Timeline** beder om fire, da den er en enkelt vandret akse, der holder sammen på langt mindre plads.

![Et højt listekort foldet sammen efter fem begivenheder med en pil nedenunder, et Timeline-kort og et kort på én rækkes højde med en enkelt begivenhed](../../../assets/docs/annuals-card-flexible-sizing.png)

**Fold resten sammen** (Layout → **Listevisning**) viser kun de første begivenheder og lægger resten bag en pil, og **Synlige begivenheder** siger, hvor mange der står foran den – tre, medmindre du angiver andet. Resten bygges slet ikke, før der trykkes på pilen, så en lang liste bag foldningen koster intet. Pilen sidder under listen og ikke i den, så den bliver stående, mens listen ruller. At trykke på den er et kig, ikke en indstilling: det skrives aldrig til betjeningspanelet, så når du folder et kort ud på din telefon, foldes det ikke ud for alle andre. Kun i listelayoutet – [Timeline](../card-timeline/) har allerede sin egen **Detaljer** under aksen.

**Minimal (én række, smalle kanter)** sidder direkte under *Kompakt* på den samme fane og tilbydes, mens Kompakt er slået til. Den skærer kortets egne kanter fra 16px til 6px og rækkens egen afstand fra 6px til 2px, og det er det, der får en enkelt række til at passe i et kort på én gitterrækkes højde – de sædvanlige kanter alene fylder mere end halvdelen, og en række med et ikon skal bruge 42px af de 56. Rækken centreres i den højde, der er tilbage, i stedet for at hænge fra den øverste kant. Begge dele er til et kort, der viser **én begivenhed**: med flere skæres resten af eller må rulles frem, præcis som før.

## Det indbyggede kalenderkort

Tilføj et **Kalender-kort**, der peger på en eller flere af `calendar.annuals_<type>`-entiteterne, for en indbygget kalendervisning:

![Kalenderne pr. type](../../../assets/docs/calendars.png)

**Annuals' egne `calendar.annuals_*`-entiteter virker præcis som enhver anden Home Assistant-kalender** – sæt dem ind i det indbyggede Kalender-kort eller i et hvilket som helst andet kort, der understøtter kalenderentiteter. **Eller vend det om:** brug Annuals' eget kort, og hent dine *eksisterende* kalendere (Google, CalDAV, Lokal kalender, ...) ind ved siden af Annuals' begivenheder i det samme kort – se [Eksterne kalendere](../card-settings/#eksterne-kalendere).
