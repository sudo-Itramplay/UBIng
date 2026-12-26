---
tags:
  - inversio
  - inversio/quant
---

# Internal Bar Strength

## El cas d'estudi

- El paper **"151 Trading Strategies"** (Zura Kakushadze i Juan Andrés Serur) descriu **151 estratègies amb les seves fórmules**.
- Dada clau: el paper **no inclou backtests** — **els autors ho diuen ells mateixos**. Donen la recepta, no el resultat.
- L'autor dels backtests va agafar diverses d'aquestes estratègies, **les va construir ell mateix** i les va provar sobre dades reals.

## Resultats d'IBS (Internal Bar Strength)

- IBS es va provar sobre **sis índexs** i **va fallar en dos**: el **DAX** i el **FTSE 100**.
- Detall dur: fins i tot **el millor dels 12 settings** provats (l'escollit justament perquè havia funcionat) **encara perdia diners** en aquells índexs.
- Al **Japó** va guanyar, però amb **pèrdues en 4 de 11 anys** — massa irregular per considerar-lo robust.

## La lliçó

- **Fins i tot estratègies publicades en papers acadèmics poden fallar fora de mostra** — i això és normal.
- Una fórmula en un paper no és cap garantia: és una **hipòtesi sense provar**.
- El mètode és el que salva: tria els settings només amb la mostra d'entrenament, i després fes la validació fora de mostra — [[Backtesting]].
- Això és exactament el que significa dir [[Un senyal no és un edge]].

## On encaixa

- El mapa de famílies quantitatives d'on surt aquest tipus de senyals: [[Estratègies quantitatives]].

**Referència:** @italian_founder — https://www.instagram.com/italian_founder/reel/DhU4xWHBbu-/

*Contingut educatiu, no assessorament financer.*
