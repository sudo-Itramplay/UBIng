---
tags:
  - inversio
  - inversio/quant
---

# Un senyal no és un edge

## La nota clau

- Un **senyal** (un creuament, un Z-score extrem, un breakout, un indicador) **no és un edge estadístic per si sol**.
- Qualsevol pot trobar un senyal que "va bé" al gràfic: el senyal és la part fàcil.

## On és la feina real

La diferència entre una curiositat i un avantatge estadístic és el procés:

- **Hypothesis testing**: convertir la intuïció en una hipòtesi que es pot **refutar** amb dades.
- **Integritat de dades**: assegurar que les dades no tenen forats ni biaixos (sinó el test no val res).
- **Costos de transacció**: spread, comissió, swap, slippage — moltes "estratègies" moren allà. Veure [[Backtesting]].
- **Validació out-of-sample**: entrenar amb una part de les dades i provar amb la resta, **un sol cop**.
- **Risk management**: sense control de pèrdues, ni el millor edge et fa fallir.

## Contraexemples que ho demostren

- Una estratègia publicada en paper (IBS) que va **fallar fora de mostra** en mercats reals: [[Internal Bar Strength]].
- Una estratègia amb lookback seleccionat amb dades que encara així falla en un altre índex: [[Momentum]].
- Per què molts bots venuts no passen aquest procés (i no el pots fer tu): [[Black box vs estratègia llegible]].

## On encaixa

- El mapa complet de famílies de senyals, i el recordatori que cap és avantatge per si sola: [[Estratègies quantitatives]].

**Referència:** @afterhoursquant — https://www.instagram.com/afterhoursquant/reel/DgWiEkGohnN/ · @italian_founder — https://www.instagram.com/italian_founder/reel/DhU4xWHBbu-/

*Contingut educatiu, no assessorament financer.*
