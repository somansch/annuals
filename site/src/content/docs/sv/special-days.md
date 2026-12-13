---
title: "Särskilda dagar"
description: "Skottår, och dagar för personer som har avlidit."
---

## Skottår

Integrationen tar hänsyn till skottår (29 februari) när den räknar ut antalet dagar till nästa årsdag.

Är din födelsedag den 29 februari räknas den ut rätt, och den flyttas inte till den 1 mars – under år som inte är skottår flyttas den i stället till den 28 februari.

Konkret:
- Skottår (t.ex. 2028): händelsen infaller precis den 29 februari.
- Inte skottår (2025, 2026, 2027, 2029, …): händelsen infaller den 28 februari.

Det är ett medvetet val: det garanterar ett tillfälle varje år (inte bara vart fjärde år), och `occurrence_number` (t.ex. ”fyller 30”) räknas ändå rätt, eftersom det helt enkelt beräknas som målår minus födelseår, oberoende av den exakta dagen.

## Dagar för personer som har avlidit

En födelsedag behålls ofta efter att personen är borta – för att minnas dagen, inte för att få höra att någon ”fyller 90 idag”. Formuläret för årliga händelser har reglaget **Avliden** för det, för födelsedagar, namnsdagar, husdjurens födelsedagar och bröllopsdagar. När en händelse läggs till visas reglaget oavsett typ, eftersom typen väljs i samma formulär och ett formulär inte kan dölja ett fält efter ett annat fälts värde; det är utan verkan på övriga typer, och formuläret säger det. När du redigerar är typen känd, och reglaget finns bara där på de fyra. Händelsen finns kvar, med sitt år och ordningsnummer, och tre saker ändras:

- Sensorn bär `deceased: true`, så att en mall eller en automation kan urskilja en sådan dag utan att nämna någon – `selectattr('attributes.deceased', 'equalto', false)` behåller de levande.
- Dess `reminder_message` lyder *Skulle ha varit idag* / *Skulle ha varit om 7 dagar* i stället för *Idag* / *om 7 dagar*, på serverns språk – och det är vad aviseringen från den medföljande påminnelse-blueprinten säger.
- Kortet formulerar meningen i Timeline som *Annas 90:e födelsedag skulle ha varit idag*, och raden är nedtonad som standard; **Händelser för avlidna** under Layout → Allmänt ställer in om den är nedtonad, dold eller ritad som alla andra händelser. **Endast avlidna** bredvid filtren VIP och Important begränsar kortet till de dagarna – ett eget kort för minnesdagar.

Flaggan gissas aldrig utifrån en post av typen Dödsdag: dagen för dödsfallet är ofta okänd, och ett namn är ingen identitet. Import och export av CSV bär den som kolumnen `deceased`.

![Kortet i layouten Timeline: Matthews 95:e födelsedag skulle ha varit imorgon som meningen ovanför axeln, och i listan under den visas den och Coopers 5:e husdjursfödelsedag nedtonade bland de andra händelserna, båda formulerade med skulle ha varit](../../../assets/docs/annuals-card-deceased.png)
