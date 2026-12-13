---
title: "Spesielle dager"
description: "Skuddår, og dagene til mennesker som er døde."
---

## Skuddår

Integrasjonen tar hensyn til skuddår (29. februar) når den regner ut antall dager til neste årsdag.

Hvis bursdagen din er 29. februar, regnes den riktig ut, og den flyttes ikke til 1. mars – i år som ikke er skuddår, flyttes den i stedet til 28. februar.

Helt konkret:
- Skuddår (f.eks. 2028): hendelsen faller nøyaktig på 29. februar.
- Ikke skuddår (2025, 2026, 2027, 2029, …): hendelsen faller på 28. februar.

Dette er et bevisst valg: Det sikrer at hendelsen kommer hvert år (ikke bare hvert fjerde), og `occurrence_number` (f.eks. «fyller 30») teller fortsatt riktig, siden det ganske enkelt regnes ut som målår minus fødselsår, uavhengig av den nøyaktige dagen.

## Dagene til mennesker som er døde

En bursdag beholdes ofte etter at personen er borte – for å minnes dagen, ikke for å få beskjed om at noen «fyller 90 i dag». Skjemaet for årlige hendelser har en bryter **Avdød** for det, for bursdager, navnedager, kjæledyrbursdager og bryllupsdager. Når du legger til en hendelse, vises bryteren uansett type, siden typen velges i det samme skjemaet og et skjema ikke kan skjule et felt ut fra verdien i et annet; på de andre typene er den uten virkning, og skjemaet sier det. Når du redigerer, er typen kjent, og bryteren finnes bare på de fire. Hendelsen blir værende, med året og jubileumsnummeret, og tre ting endrer seg:

- Sensoren har `deceased: true`, så en mal eller en automasjon kan skille ut en slik dag uten å nevne noen ved navn – `selectattr('attributes.deceased', 'equalto', false)` beholder de levende.
- `reminder_message` lyder *Ville ha vært i dag* / *Ville ha vært om 7 dager* i stedet for *I dag* / *om 7 dager*, på serverens språk – og det er det varselet fra den medfølgende påminnelsesblåkopien sier.
- Kortet formulerer setningen i Timeline som *Annas 90. bursdag ville ha vært i dag*, og raden er dempet som standard; **Hendelser for avdøde** under Layout → Generelt setter den til dempet, skjult eller tegnet som alle andre hendelser. **Bare avdøde** ved siden av filtrene VIP og Important snevrer kortet inn til disse dagene – et eget kort for minnedager.

Merket gjettes aldri ut fra en minnedag: Dødsdagen er ofte ukjent, og et navn er ingen identitet. Import og eksport av CSV har det med som kolonnen `deceased`.

![Kortet i Timeline-oppsettet: Matthews 95. bursdag ville ha vært i morgen som setning over aksen, og i listen under den både denne og Coopers 5. kjæledyrbursdag dempet blant de andre hendelsene, begge med formuleringen ville ha vært](../../../assets/docs/annuals-card-deceased.png)
