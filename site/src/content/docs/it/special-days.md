---
title: "Giorni speciali"
description: "Gli anni bisestili e i giorni di persone decedute."
---

## Anni bisestili

L'integrazione tiene conto degli anni bisestili (29 febbraio) nel calcolare il numero di giorni che mancano alla prossima ricorrenza.

Se il tuo compleanno è il 29 febbraio viene calcolato correttamente, e non ripiega sul 1° marzo — negli anni non bisestili ripiega invece sul 28 febbraio.

In concreto:
- Anno bisestile (ad es. 2028): l'evento cade esattamente il 29 febbraio.
- Anno non bisestile (2025, 2026, 2027, 2029, …): l'evento cade il 28 febbraio.

È una scelta voluta: garantisce un'occorrenza ogni anno (non solo una ogni quattro anni), e `occurrence_number` (ad es. «compie 30 anni») conta comunque correttamente, perché è calcolato semplicemente come anno di destinazione - anno di nascita, indipendentemente dal giorno esatto.

## Giorni di persone decedute

Spesso un compleanno si conserva anche dopo che la persona non c'è più - per ricordare il giorno, non per sentirsi dire che qualcuno «compie 90 anni oggi». Il modulo degli eventi annuali ha per questo un interruttore **Deceduto/a**, per compleanni, onomastici, compleanni degli animali e anniversari di matrimonio. Quando si aggiunge un evento l'interruttore è mostrato qualunque sia il tipo, perché il tipo si sceglie nello stesso modulo e un modulo non può nascondere un campo in base al valore di un altro; sugli altri tipi non ha effetto, e il modulo lo dice. In modifica il tipo è noto, e l'interruttore c'è solo per quei quattro. L'evento resta, con il suo anno e il suo numero di occorrenza, e cambiano tre cose:

- Il sensore porta `deceased: true`, così un template o un'automazione può distinguere un giorno del genere senza nominare nessuno - `selectattr('attributes.deceased', 'equalto', false)` tiene i vivi.
- Il suo `reminder_message` dice *Sarebbe stato oggi* / *Sarebbe stato tra 7 giorni* invece di *Oggi* / *tra 7 giorni*, nella lingua del server - ed è ciò che dice la notifica del blueprint dei promemoria incluso.
- La scheda formula la frase della Timeline come *Il 90° compleanno di Anna sarebbe stato oggi*, e la riga è attenuata per impostazione predefinita; **Eventi di persone decedute** in Layout → Generale la imposta su attenuata, nascosta o disegnata come ogni altro evento. **Solo deceduti**, accanto ai filtri VIP e Important, restringe la scheda a quei giorni - una scheda a sé per i giorni del ricordo.

Il contrassegno non viene mai dedotto da un anniversario della morte: spesso il giorno della morte è sconosciuto, e un nome non è un'identità. L'importazione e l'esportazione CSV lo contengono come colonna `deceased`.

![La scheda nel layout Timeline: il 95° compleanno di Matthew sarebbe stato domani come frase sopra l'asse, e nell'elenco sottostante quello stesso evento e il 5° compleanno dell'animale Cooper attenuati tra gli altri eventi, ognuno formulato con sarebbe stato](../../../assets/docs/annuals-card-deceased.png)
