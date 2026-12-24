---
id: SOL-07-Part2-6-Build-55-min
aliases: [Solució — 2.6 — «La build triga 55 minuts»]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — 2.6 — «La build triga 55 minuts»

> [!info] Solució de [[07-Part2-6-Build-55-min]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

**No.** Va contra dos principis de CI:

- **Keep the build fast** — una build de 55 min és un símptoma, no una excusa. Cal optimitzar-la: paral·lelitzar jobs, **cache** de dependències, `strategy.matrix`, separar tests ràpids/lents, construir només el que ha canviat.
- **Tothom integra a la baseline cada dia** (i **cada merge es builda**) — si només buildes els divendres, acumules **una setmana de risc d'integració** i descobreixes els conflictes tard.

**Alternativa:** checks ràpids a cada commit/PR (lint + tests unitaris) i la suite completa abans del merge o en nightly. I **tothom ha de veure** el resultat de l'última build.

---

[[07-Part2-6-Build-55-min]] · [[Exercicis/_Index|Índex d'exercicis]]
