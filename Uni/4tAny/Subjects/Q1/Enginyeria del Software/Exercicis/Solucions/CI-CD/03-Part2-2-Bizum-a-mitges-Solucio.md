---
id: SOL-03-Part2-2-Bizum-a-mitges
aliases: [Solució — 2.2 — Bizum a mitges]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — 2.2 — Bizum a mitges

> [!info] Solució de [[03-Part2-2-Bizum-a-mitges]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

1. **Sí (amb condicions).** CI integra a la mainline una feature **parcialment construïda** sempre que estigui **amagada** i que `main` quedi **healthy**. La diferència amb feature branching no és *si hi ha branca*, sinó **quan s'integra**: CI integra sovint, no només quan està acabada.
2. **Feature flag**: un switch en **runtime** que amagui la pantalla de pagament (per alguns o tots els usuaris) **sense redeploy**. Alternativa: mantenir-la a la seva branca fins que estigui acabada (feature branching).
3. Si no es pot amagar:
   - **No integrar** fins que la funcionalitat estigui acabada (mantenir-la a la branca).
   - **Integrar-la assumint el risc** que es vegi incompleta (o deixar-la fora de la release).
   - *Mai* integrar a trossos sense flag.

> [!warning] «Integrar a trossos» sense feature flag és el pitjor dels móns: `main` deixa de ser desplegable.

---

[[03-Part2-2-Bizum-a-mitges]] · [[Exercicis/_Index|Índex d'exercicis]]
