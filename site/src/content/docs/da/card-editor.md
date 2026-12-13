---
title: "Den visuelle editor"
description: "Hvordan editoren er bygget op, og hvorfor den kun viser en del af sig selv."
---

![Annuals-kortets visuelle editor](../../../assets/docs/annuals-card-editor.png)

Editoren er delt i to paneler. **Indstillinger** rummer, hvad kortet viser – **Generelt** (titel, sprog, datoformat), **Begivenheder** (hvilke typer der er med, helligdage, opgaver, eksterne kalendere) og **Periode** (dage frem, dage bagud, tærsklen for "snart"). **Layout** rummer, hvordan det ser ud – **Generelt** (liste eller Timeline og begivenhedsfiltrene), **Listevisning** (rækkekolonner, skillelinjer, handlinger ved tryk), **Timeline**, **Design** (én blok pr. element: dets farve, dets skrifttype, dets stil), **Fremhævning** (badges og farver pr. status) og **Kortbaggrund**.

Det er mange indstillinger, og en formular med dem alle på én gang ville være ubrugelig. Derfor viser editoren kun det, dit kort faktisk kan bruge, og intet andet. På fanerne **Design** og **Fremhævning** foldes hver blok desuden sammen til en enkelt linje: fanen viser, hvad der kan indstilles, og et klik på en linje åbner den – et elements farve og skrifttype på Design, en begivenhedstypes eller en indlejret kalenders farver længere nede på den samme fane, et badges ikon og farver eller en status' egne farver på Fremhævning. Når en åbnes, lukkes den forrige. De kontakter, der sidder på en sådan linje, virker stadig som kontakter, så et badge slås til og placeres fra den linje, der nævner det. Et felt vises, når en af to ting er sand:

- **Dataene findes.** Indstillingerne for klokkeslæt, sted og beskrivelse venter, til en [ekstern kalender](../card-settings/#eksterne-kalendere) er indlejret; filteret og badget for opgaver venter på en [huskeliste](../card-settings/#opgaver); helligdagsindstillingerne venter på, at helligdage er blandt de valgte begivenhedstyper, og hver begivenhedstype får kun sin egen blok, så længe den type er valgt.
- **Funktionen er slået til.** Et farvefelt vises, når dets egen kontakt er slået til; accentbjælkens blok vises, når den kolonne er i rækken; datoblokkens tre linjer vises sammen med kolonnen Datoblok; hver indstilling, der kun gælder listen, forsvinder i Timeline-layoutet og omvendt; og hele panelet Timeline skrumper til en note på én linje, mens kortet er i listelayout.

To regler forhindrer, at det skjuler noget, du stadig har brug for. **Alt, hvad du faktisk har indstillet, forbliver synligt**, også efter at dets kilde er væk – fjern en huskeliste, og de indstillinger for opgaver, du havde lavet, er der stadig, klar til den næste. Og en `{placeholder}` i en [kolonne med brugerdefineret tekst](../card-list/#rækkekolonner) tæller som brug af det felt, så `{name} turns {occurrence}` beholder posterne Navn og Jubilæum i Design.

Hver række har et **"i"** med en sætning om, hvad den gør, så intet afhænger af at gætte ud fra etiketten alene.

## Hvor du finder hvad

| Sted i editoren | Beskrevet i |
| --- | --- |
| Indstillinger → **Generelt** | Korttitel, et afsnit **Knapper** til [+ og rækkens blyant og papirkurv](../card-navigation/#tilføj-rediger-og-slet-fra-kortet), derefter **Tekst og format**: [linjen "ingen begivenheder"](../card/), [Datoformat](../card-settings/#datoformat), Sprog og Nedtælling |
| Indstillinger → **Begivenheder** | [Helligdage fra flere steder](../card-settings/#helligdage-fra-flere-steder), [Opgaver](../card-settings/#opgaver), [Eksterne kalendere](../card-settings/#eksterne-kalendere) |
| Indstillinger → **Periode** | [**Det, der er forbi, forsvinder**](../card-settings/#hvad-der-er-forbi), dage frem, dage bagud og tærsklen for "snart" – én kontakt og tre almindelige talfelter; med [Kalendernavigation](../card-navigation/#kalendernavigation) slået til former de den liste, kortet åbner med, og en periode, du har bladret til, ser bort fra alt undtagen tærsklen |
| Layout → **Generelt** | Skiftet af layout og filtrene for VIP / Important / åbne opgaver |
| Layout → **Listevisning** | [Kalendernavigation](../card-navigation/#kalendernavigation), [Rækkekolonner](../card-list/#rækkekolonner), [Dags-, uge- og månedsskillelinjer](../card-list/#dags--uge--og-månedsskillelinjer), [Klik og tryk på en række](../card-list/#klik-og-tryk-på-en-række) samt foldningen og *Minimal* under [Kortets størrelse](../card/#kortets-størrelse) |
| Layout → **Timeline** | [Timeline-layout](../card-timeline/) |
| Layout → **Design** og **Fremhævning** | [Rækkefarver](../card-design/#rækkefarver), [Ikonanimationer](../card-design/#ikonanimationer) – og gennem dem hvert elements egen farve og skrifttype, plus en blok **Knapper** til [de tre knappers størrelse, ikon og farve](../card-navigation/#tilføj-rediger-og-slet-fra-kortet) |
| Layout → **Kortbaggrund** | En farve, et billede, dets skalering og dets uigennemsigtighed, alt bag én kontakt |
