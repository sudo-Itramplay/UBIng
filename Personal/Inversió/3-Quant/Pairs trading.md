---
tags:
  - inversio
  - inversio/quant
---

# Pairs trading

## La hipòtesi

- Es trien **dues companyies relacionades** (mates del sector, per exemple) que històricament es mouen juntes.
- La **relació estadística** entre les dues (el *spread* entre els seus preus) té una banda normal de variació.
- Quan el **spread es desvia** d'aquesta banda, s'aposta a la **convergència**: tornarà a la relació habitual.

## Com funciona

- Detecció: mesurem la relació estadística entre els dos actius i el seu rang històric normal.
- Disparador: el **spread surt del rang** — una està "cara" respecte de l'altra.
- Posició: **llarga en la barata** i **curta en la cara**, alhora.
- Sortida: quan el **spread convergeix** de nou (o quan el stop diu que la relació s'ha trencat).

## Per què és interessant

- La posició és **neutral al mercat**: no aposta per pujades o baixades generals, només per la relació entre les dues.
- És un cas especial de la lògica de reversió a la mitjana aplicada a un parell, no a un actiu sol: [[Mean reversion]].

## On encaixa

- Família del mapa quantitatiu: [[Estratègies quantitatives]].
- La "relació" entre dues accions pot trencar-se de debò (fusionar-se, divergir estructuralment) — el risc no és teòric.
- Sense provar-ho amb costos reals i fora de mostra, no és un avantatge: [[Backtesting]] i [[Un senyal no és un edge]].

**Referència:** @afterhoursquant — https://www.instagram.com/afterhoursquant/reel/DgWiEkGohnN/

*Contingut educatiu, no assessorament financer.*
