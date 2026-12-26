---
tags:
  - inversio
  - inversio/quant
---

# Market making

## La hipòtesi

- **Market making** = guanyar diners **proporcionant liquiditat**, no aposta en direcció.
- El market maker posa **ordres de compra i venda alhora** i cobra la diferència a qui necessita executar ara; no aposta en direcció.

## Les peces de l'equació

- **Spread bid-ask**: la diferència entre el millor preu de compra (bid) i el de venda (ask) és el marge brut per operació.
- **Volatilitat**:
	- Amunt → el spread es pot ampliar (més risc, més marge potencial).
	- Cap amunt també **hi ha** el risc que el preu et passi per damunt entre que cotitizes i ajustes.
- **Risc d'inventari**: cada vegada que omples una ordre, acumules posició que pot moure's en contra.
	- Si només et compran, t'acumules una cartera que no havies escollit.
- Amb aquests tres ingredients es calculen les **quotes òptimes**: a quin preu i quina mida publicar a cada costat.

## Per què és diferent de la resta

- No és un senyal direccional (com [[Momentum]] o [[Breakout]]): el profit ve del **flux d'ordres**, no de predir on va el preu.
- Demanda infraestructura: latència baixa, gestió d'inventari en temps real, gestió de risc.

## On encaixa

- Família del mapa quantitatiu: [[Estratègies quantitatives]].
- Les seves decisions també cal validar-les amb costos i dades reals: [[Backtesting]] i [[Un senyal no és un edge]].

**Referència:** @afterhoursquant — https://www.instagram.com/afterhoursquant/reel/DgWiEkGohnN/

*Contingut educatiu, no assessorament financer.*
