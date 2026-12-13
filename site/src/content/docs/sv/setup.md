---
title: "Konfiguration"
description: "Från installationen till den första händelsen på en dashboard."
---

Första gången du går till **Inställningar → Enheter och tjänster → Lägg till integration → ”Annuals”** skapas bara **hubbposten ”Annuals-inställningar”** och dess gemensamma kalendrar – inget händelseformulär och inget att fylla i ännu. Lägg till dina händelser efteråt, antingen en i taget eller alla på en gång ([Annuals-inställningar](../settings/)).

## Snabbstart

1. **Installera** via [Marketplace (HACS)](../installation/#marketplace-hacs) (eller [manuellt](../installation/#manuellt)).
2. **Inställningar → Enheter och tjänster → Lägg till integration → ”Annuals”** – det skapar bara den gemensamma huben ”Annuals-inställningar”, inget händelseformulär ännu.
3. Öppna den nya rutan **”Annuals”** och klicka på **Lägg till post** för att skapa din första händelse – ett namn, en typ (t.ex. Födelsedag) och en dag/månad (året är valfritt) ([Lägga till en händelse](../events/)). Upprepa för varje händelse, ta in en hel lista på en gång genom import från [CSV](../import-csv/), [ICS](../import-calendar/#ics-kalender) eller [vCard](../import-calendar/#vcard-fil-vcf), eller lägg till ett lands allmänna [helgdagar](../holidays/).
4. Lägg till händelserna på en dashboard, på endera sättet:
   - Lägg in de skapade entiteterna `calendar.annuals_*` i [Home Assistants eget kalenderkort](../card/#home-assistants-eget-kalenderkort) eller i något annat befintligt kort som stöder kalenderentiteter.
   - Eller använd det [egna dashboardkortet](../card/) för en lista, en kompakt vy eller en tidslinje gjord för ändamålet, och lägg vid behov till dina befintliga kalendrar där också ([Externa kalendrar](../card-settings/#externa-kalendrar)).
5. Vill du bli påmind i förväg i stället för att bara titta efter? Importera den medföljande [påminnelse-blueprinten](../blueprint/) och skapa en automation från den – ingen YAML behövs.
