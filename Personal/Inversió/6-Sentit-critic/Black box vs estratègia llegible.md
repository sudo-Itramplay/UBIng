---
tags:
  - inversio
  - inversio/sentit-critic
---

# Black box vs estratègia llegible

## El problema dels bots venuts online

La majoria de **bots de trading** que es venen per xarxes són una **black box**:

- Reps un fitxer (o un accés a un canal) i un **screenshot** de resultats.
- **Mai les regles**: no saps què compra, quan, ni per què.
- No pots auditar res — només confiar en la captura i en el testimoni del venedor.
- Si el bot **falla**, no tens manera de saber si va malament de debò o simplement **va passar** per un escenari no provat.

El punt on cal ser escèptic és exactament aquest: allò que no pots llegir no el pots avaluar.

## La diferència: una estratègia llegible

Una estratègia vàlida té una propietat senzilla però exigent: **la pots llegir de principi a fi**.

- Regles explícites: entrada, sortida, mida, costos assumits.
- La pots **provar amb les teves dades** i el teu broker (no el screenshot de ningú).
- La pots **trencar a propòsit**: canviar paràmetres, treure condicions, mirar si es desmorona. Passi el que passi — tregui diners o no — saps *per què*.
- És falsable: si falla, falla per una raó visible, no per "el mercat estava nerviós".

El scepticisme no és rebutjar-ho tot: és **exigir llegibilitat** abans de creure res.

## A on això connecta

- [[Backtesting]] — provar amb dades pròpies és l'única forma de validar la caixa negra (o descartar-la).
- [[Un senyal no és un edge]] — una captura bonica no és cap avantatge estadístic; l'edge es demostra amb hipòtesi, costos i validació fora de mostra.

**Referència:** @italian_founder — https://www.instagram.com/italian_founder/reel/DhArJgdox8I/

*Contingut educatiu, no assessorament financer.*
