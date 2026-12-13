---
title: "Colori e animazioni"
description: "Colori per elemento, tipo di evento e stato, e animazioni delle icone."
---

## Colori delle righe

Senza impostare nulla, il colore di una riga dice quanto è vicino il suo evento: le righe normali prendono il colore **Accento**, quelle di oggi **Oggi**, e i prossimi giorni **A breve**. Tutto ciò che segue è una catena in cui ogni passo sostituisce il precedente, quindi puoi andare avanti quanto vuoi e fermarti:

1. **I valori predefiniti della scheda** - ciò con cui viene disegnata una scheda non toccata.
2. **Aspetto** - il colore di ogni elemento di una riga (Layout → Aspetto): il blocco Icona, la Barra di accento, il nome, il tipo, il conto alla rovescia e così via. Impostato qui, vale per ogni riga.
3. **Tipi di evento** - attiva **Personalizza le righe per tipo di evento** (Layout → Aspetto) e ogni tipo sostituisce Aspetto per le proprie righe.
4. **Stato dell'evento** - i blocchi **Eventi passati**, **Oggi** e **A breve** (Layout → Evidenziazione) sostituiscono entrambi, per le righe in quello stato.

**Personalizza le righe per tipo di evento** dà a ogni tipo di evento - e a ogni [calendario incorporato](../card-settings/#calendari-esterni), che appartiene al proprio calendario e non a un tipo condiviso - un blocco a sé, ripiegato nella riga che lo nomina. Nel layout Lista ogni blocco porta quattro impostazioni, ognuna dietro il proprio interruttore - **Icona**, **Barra di accento** e **Riga intera**, che aprono il blocco, ciascuna con una **i** che dice cosa colora e ciascuna con la propria riga del colore che compare subito sotto - così il blocco resta corto quanto ciò che usi davvero:

| Impostazione | Colora |
| --- | --- |
| **Colore dell'intera riga** | insieme il testo della riga, la sua icona e la sua barra di accento |
| **Colore della barra di accento** | solo la colonna [Barra di accento](../card-list/#colonne-di-riga) - elencato finché quella colonna è in uso |
| **Colore dell'icona** | solo l'icona iniziale della riga |
| **Animazione dell'icona** | le icone di quel tipo - Pulsazione, Rimbalzo, Scuotimento, Rotazione o Lampeggio |

Il layout Timeline non ha righe da tingere né barre da colorare, quindi i suoi blocchi portano **Colore del testo della voce** (la frase di intestazione e la riga dell'evento nell'elenco Dettagli), **Colore dell'icona** (il punto, e i segni nell'intestazione e nell'elenco Dettagli) e la stessa **Animazione dell'icona**.

Ogni campo colore è vuoto per impostazione predefinita, cioè «il colore proprio di questo tipo» - quello con cui la Timeline disegna i suoi punti - e il campione di ogni campo mostra quel colore in anteprima, quindi una riga non toccata mostra già come verrà disegnata. Ogni calendario incorporato parte dal colore che Home Assistant stesso conserva per quell'entità calendario, quindi due calendari si distinguono prima ancora di configurare qualcosa.

**Stato dell'evento** (Layout → Evidenziazione) ha l'ultima parola. Tre blocchi - **Eventi passati**, **Oggi**, **A breve** - ognuno con un **Colore di sfondo** (una tinta su tutta la riga), un **Colore di tutto il testo**, un **Colore della barra di accento**, un **Colore dell'icona** e un'**Animazione dell'icona**. Ognuno degli ultimi quattro ha un semplice interruttore: disattivato, l'impostazione si ripiega e la riga prende ciò che valeva prima - il colore del tipo di evento dove *Personalizza le righe per tipo di evento* è attivo, il valore predefinito di Aspetto dove non lo è. Oggi e A breve partono con i colori sostituiti, ed è ciò che li fa spiccare; il passato non sostituisce nulla, e nessuno stato parte con un'animazione, perché ogni animazione parte da *Nessuna* e un campo aperto che non cambia nulla è solo una riga d'intralcio. La Timeline ha gli stessi blocchi, meno *Colore di sfondo* e *Colore della barra di accento* - non ha né l'uno né l'altra.

## Animazioni delle icone

Un'icona può avere un'animazione in loop - **Pulsazione**, **Rimbalzo**, **Scuotimento**, **Rotazione** o **Lampeggio** - e segue la stessa catena dei colori, quindi puoi impostarne una per l'intera scheda e poi sostituirla dove conta:

1. **Layout → Aspetto → Icona → Animazione** imposta un'animazione per ogni icona della scheda.
2. Ogni **tipo di evento** può sostituirla, nella propria riga *Animazione dell'icona* in [Personalizza le righe per tipo di evento](#colori-delle-righe) - e così ogni [calendario incorporato](../card-settings/#calendari-esterni), nella stessa riga.
3. Ogni **stato dell'evento** può sostituirle entrambe, nella propria riga *Animazione dell'icona* in Layout → Evidenziazione.

Tutte e tre valgono allo stesso modo nei layout Lista e Timeline. Ogni passo parte da *Nessuna*, quindi nulla si anima finché non lo chiedi - comodo per far spiccare a colpo d'occhio gli eventi di oggi o quelli in arrivo:

![Animazione a pulsazione dell'icona su una festività in arrivo](/annuals/docs/holiday_small_animated.gif)

## Esempio

Tutto ciò che la scheda disegna si può impostare nel suo editor, elemento per elemento: i colori di nome, tipo, badge, data e icona di una riga, le dimensioni del carattere e gli stili grassetto/corsivo/sottolineato/maiuscolo, le tinte per passato, oggi e a breve, lo sfondo della scheda, di quali colonne è fatta una riga e in quale ordine, e lo stesso ancora per la Timeline, l'Agenda e la riga minimale. Niente YAML, niente card-mod, niente CSS - e ciò che una scheda non imposta segue il tuo tema di Home Assistant, quindi una scheda non toccata si integra da sola.

![Cinque letture ridisegnate interamente nell'editor - un elenco, un'agenda, una riga minimale, una Timeline e una riga Compatto, ognuna con i propri colori, caratteri, badge ed evidenziazioni - con le icone degli eventi animate](/annuals/docs/annuals-card-presets-custom.gif)

Cinque letture, gli stessi eventi, nulla in comune tranne i dati. Per vestire un'intera plancia in una volta invece che scheda per scheda, ognuna di queste impostazioni è anche una [variabile CSS](../card-css/).
