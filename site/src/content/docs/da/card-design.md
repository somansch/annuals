---
title: "Farver og animationer"
description: "Farver pr. element, begivenhedstype og status samt ikonanimationer."
---

## Rækkefarver

Fra start fortæller en rækkes farve, hvor tæt dens begivenhed er på: almindelige rækker får farven **Accent**, dagens rækker **I dag** og de nærmeste dage **Snart**. Alt nedenfor er en kæde, hvor hvert trin tilsidesætter det foregående, så du kan gå så langt, du vil, og stoppe dér:

1. **Kortets egne standarder** – det, et urørt kort tegnes med.
2. **Design** – farven på hvert element i en række (Layout → Design): blokken Ikon, accentbjælken, navnet, typen, nedtællingen og så videre. Sat her gælder den for hver række.
3. **Begivenhedstyper** – slå **Udform rækker efter begivenhedstype** til (Layout → Design), og hver type tilsidesætter Design for sine egne rækker.
4. **Begivenhedsstatus** – blokkene **Tidligere begivenheder**, **I dag** og **Snart** (Layout → Fremhævning) tilsidesætter begge dele for de rækker, der har den status.

**Udform rækker efter begivenhedstype** giver hver begivenhedstype – og hver [indlejret kalender](../card-settings/#eksterne-kalendere), som hører til sin kalender og ikke til en fælles type – sin egen blok, foldet sammen til den linje, der nævner den. I listelayoutet har hver blok fire indstillinger, hver bag sin egen kontakt – **Ikon**, **Accentbjælke** og **Hele rækken**, som står først i blokken, hver med et **i**, der siger, hvad den farver, og hver med sin egen farverække, der dukker op direkte nedenunder – så blokken forbliver så kort som det, du faktisk bruger:

| Indstilling | Farver |
| --- | --- |
| **Farve på hele rækken** | rækkens tekst, dens ikon og dens accentbjælke samlet |
| **Accentbjælkens farve** | kun kolonnen [Accentbjælke](../card-list/#rækkekolonner) – vises, mens den kolonne er i brug |
| **Ikonfarve** | kun rækkens forreste ikon |
| **Ikonanimation** | den types ikoner – Puls, Hop, Ryst, Drej eller Blink |

Timeline-layoutet har ingen række at tone og ingen bjælke at farve, så dets blokke har **Farve på postens tekst** (sætningen i overskriften og begivenhedens linje i listen Detaljer), **Ikonfarve** (punktet og tegnene i overskriften og listen Detaljer) og den samme **Ikonanimation**.

Hvert farvefelt er som standard tomt, hvilket betyder "denne types egen farve" – den, Timeline tegner sine punkter med – og hvert felts farveprøve viser den farve, så en urørt række allerede viser, hvordan den bliver tegnet. Hver indlejret kalender begynder med den farve, Home Assistant selv gemmer for den kalenderentitet, så to kalendere kan skelnes, før noget er indstillet.

**Begivenhedsstatus** (Layout → Fremhævning) har det sidste ord. Tre blokke – **Tidligere begivenheder**, **I dag**, **Snart** – hver med en **Baggrundsfarve** (en toning på tværs af hele rækken), en **Farve på hele teksten**, en **Accentbjælkens farve**, en **Ikonfarve** og en **Ikonanimation**. Hver af de sidste fire har en enkel til/fra-kontakt: slået fra foldes indstillingen væk, og rækken får det, der gjaldt før den – begivenhedstypens farve, hvor *Udform rækker efter begivenhedstype* er slået til, og standarden fra Design, hvor den ikke er. I dag og Snart begynder med deres farver tilsidesat, og det er det, der får dem til at skille sig ud; Tidligere tilsidesætter intet, og ingen status begynder med en animation, da hver animation begynder med *Ingen*, og et åbent felt, der intet ændrer, bare er en række i vejen. Timeline har de samme blokke, undtagen *Baggrundsfarve* og *Accentbjælkens farve* – den har ingen af delene.

## Ikonanimationer

Et ikon kan have en animation i løkke – **Puls**, **Hop**, **Ryst**, **Drej** eller **Blink** – og den følger den samme kæde som farverne, så du kan sætte én for hele kortet og derefter tilsidesætte den dér, hvor det betyder noget:

1. **Layout → Design → Ikon → Animation** sætter én animation for hvert ikon på kortet.
2. Hver **begivenhedstype** kan tilsidesætte den på sin egen række *Ikonanimation* under [Udform rækker efter begivenhedstype](#rækkefarver) – og det kan hver [indlejret kalender](../card-settings/#eksterne-kalendere) også, under den samme række.
3. Hver **begivenhedsstatus** kan tilsidesætte begge på sin egen række *Ikonanimation* under Layout → Fremhævning.

Alle tre gælder både i liste- og Timeline-layoutet. Hvert trin begynder med *Ingen*, så intet animeres, før du beder om det – praktisk til at få dagens eller kommende begivenheder til at skille sig ud med ét blik:

![Pulserende ikonanimation på en kommende helligdag](/annuals/docs/holiday_small_animated.gif)

## Eksempel

Alt, hvad kortet tegner, kan indstilles i dets editor, element for element: farverne på en rækkes navn, type, badge, dato og ikon, deres skriftstørrelser og deres stile som fed, kursiv, understreget og store bogstaver, toningerne for tidligere, i dag og snart, kortets egen baggrund, hvilke kolonner en række består af og i hvilken rækkefølge, og det samme igen for Timeline, agendaen og den minimale linje. Ingen YAML, ingen card-mod, ingen CSS – og det, et kort ikke indstiller, følger dit Home Assistant-tema, så et urørt kort passer ind af sig selv.

![Fem visninger, hvis udseende er ændret udelukkende i editoren – en liste, en agenda, en minimal række, en Timeline og en kompakt linje, hver med sine egne farver, skrifttyper, badges og fremhævninger – med animerede begivenhedsikoner](/annuals/docs/annuals-card-presets-custom.gif)

Fem visninger, de samme begivenheder, intet til fælles ud over dataene. Vil du klæde et helt betjeningspanel på i én omgang i stedet for kort for kort, er hver af de indstillinger også en [CSS-variabel](../card-css/).
