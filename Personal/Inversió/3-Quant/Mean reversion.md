---
tags:
  - inversio
  - inversio/quant
---

# Mean reversion

## La hipòtesi

- **Mean reversion** = el preu, quan es desvia molt de la seva **mitjana històrica**, tendeix a **tornar-hi**.
- El senyal clau és la desviació estadística: quant d'extrem és el preu respecte de la seva pròpia història.

## La eina: Z-scores

- El **Z-score** mesura quantes **desviacions típiques** està el preu per sobre o per sota de la mitjana.
	- Z molt alt (per sobre de +2, per exemple) → preu **estadísticament car** relativament a si mateix.
	- Z molt baix (per sota de −2) → preu **estadísticament barat**.
- La regla quantitativa: apostar a la **reversió cap a la mitjana històrica** quan la desviació és extrema.
- El llindar (quant d'extrem és "extrem") és un paràmetre més que cal validar, no decidir a ull.

## On encaixa

- Família del mapa quantitatiu: [[Estratègies quantitatives]].
- Cas particular de dues sèries lligades: [[Pairs trading]].
- El contrapunt direccional: [[Breakout]].
- Sense validació fora de mostra, aquest llindar és una il·lusió: [[Backtesting]] i [[Un senyal no és un edge]].

**Referència:** @afterhoursquant — https://www.instagram.com/afterhoursquant/reel/DgWiEkGohnN/

*Contingut educatiu, no assessorament financer.*
