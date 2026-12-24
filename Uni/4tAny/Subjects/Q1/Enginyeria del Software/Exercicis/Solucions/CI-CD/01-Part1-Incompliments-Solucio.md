---
id: SOL-01-Part1-Incompliments
aliases: [Solució — Part 1 — Troba els 6 incompliments]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — Part 1 — Troba els 6 incompliments

> [!info] Solució de [[01-Part1-Incompliments]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

1. **`hotfix/duplicats` no s'ha fusionat a `develop`** — política 1: els hotfix van a `master` **i** a `develop`. Només consta integrada a `master` (dia 40). El pròxim release des de `develop` perdrà el fix.
2. **Falta una branca `release/*` abans de publicar la v1.4** — política 1. El registre diu «Merge de `develop` a `master` i desplegament de la v1.4» directament, sense cap `release/*`.
3. **El hotfix s'ha desplegat a producció fora del divendres a les 19 h** — política 5. El registre el posa al dia 40; com que el dia 43 és divendres, el 40 no ho és. A més, un hotfix també hauria de passar pel pipeline, no directe a prod.
4. **El hotfix no té test que el reprodueixi** — política 4 i *self-testing code*. «Provat a mà amb dues reserves» és prova manual; el «test?» del paper és exactament el dubte que cal resoldre.
5. **`develop` està en vermell i ningú no ha tornat a passar tots els tests** — política 3 + **healthy branch**. `test_dates` falla sempre i hi ha hagut **6 merges** des de llavors: la mainline no és healthy ni ningú no en veu l'estat real.
6. **`feature/bizum` (dia 1) i `feature/calendari` (dia 22) porten massa temps sense integrar** — principi de CI «tothom integra a la baseline cada dia» / branques curtes. `bizum` porta **49 dies** i `calendari` **28**.

> [!note] Extres que també es podrien defensar
> - El hotfix desplegat **directe a producció** sense `release/*` (es pot comptar amb el #2 o el #3).
> - `feature/*` que surten de `develop` està bé segons la política; el problema és **quant temps** viuen.

---

[[01-Part1-Incompliments]] · [[Exercicis/_Index|Índex d'exercicis]]
