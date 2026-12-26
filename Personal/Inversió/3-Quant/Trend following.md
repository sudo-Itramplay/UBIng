---
tags:
  - inversio
  - inversio/quant
---

# Trend following

## La hipòtesi

- **Trend following** = capturar **moviments direccionals sostinguts** en lloc d'endevinar els girs.
- L'estratègia no prediu on comença la tendència: detecta quan ja hi és i hi **queda fins que els senyals diuen que ha acabat**.

## El senyal: creuaments de mitjanes mòbils

- Es calculen **dues mitjanes mòbils** (una ràpida, una lenta):
	- La ràpida **creua cap amunt** la lenta → senyal **llarga** (compra).
	- La ràpida **creua cap avall** la lenta → senyal **curta** (o sortida).
- El preu actua com a **filtre de soroll**: la mitjana suavitza els zigzags i només es dispara en moviments que duren.

## Punts dèbils a conèixer

- En mercats **laterals** (sense tendència) genera molts falsos creuaments — és el preu de l'estratègia.
- La mida de les mitjanes és un paràmetre: cal triar-lo amb dades, no a ull (mateix mètode que a [[Momentum]]).
- Sense costos ni validació fora de mostra, res d'això és verificable: [[Backtesting]].

## On encaixa

- Família del mapa quantitatiu: [[Estratègies quantitatives]].
- Especialment en mercats laterals, el contrapunt és la reversió: [[Mean reversion]].
- Un senyal de creuament, per si sol, no és avantatge: [[Un senyal no és un edge]].

**Referència:** @afterhoursquant — https://www.instagram.com/afterhoursquant/reel/DgWiEkGohnN/

*Contingut educatiu, no assessorament financer.*
