---
tags:
  - inversio
  - inversio/quant
---

# Backtesting

## Per què cal

- Un backtest és l'única manera de saber si una regla funciona **abans d'arriscar diners**.
- Però un backtest mal fet és **més perillós que cap backtest**: dona falsa confiança.

## Com provar una estratègia honestament

### Costos reals

- **Spread** (diferència bid-ask): pagues el cost de l'altra banda.
- **Comissió** del broker.
- **Swap**: cost de mantenir posicions obertes durant la nit.
- **Slippage**: executes al preu que hi ha, no al que volies — cal simular-ho també.

### Dades

- Provar sobre **dades tick a tick** (cada cotització individual), no només amb vel·les diàries o horàries — els senyals intradia desapareixen si s'agreugen les dades.

### Validació out-of-sample

- Divideix les dades: **entrena (tuneja) amb el primer 80%**.
- Prova amb l'últim **20%** que **no** has vist mai — i **només un cop**.
- Si t'ajustes fins que el 20% també queda bé, ja no és fora de mostra: és trampa.
- Exemple real: backtests de 2016 a 2026 construïts sobre el 80% inicial, l'últim 20% (~2 anys) reservat per una sola passada.

## La línia vermella

- **Backtest ≠ live trading**: el passat no garanteix res; el mercat real té soroll, latència i incidents.
- Veure el contraexemple publicat que va fallar fora de mostra: [[Internal Bar Strength]].
- I el missatge de fons: [[Un senyal no és un edge]].

## On encaixa

- Un bot comprat en caixa negra no et deixa fer cap d'això: [[Black box vs estratègia llegible]].

**Referència:** @italian_founder — https://www.instagram.com/italian_founder/reel/DhArJgdox8I/ · @italian_founder — https://www.instagram.com/italian_founder/reel/DhU4xWHBbu-/

*Contingut educatiu, no assessorament financer.*
