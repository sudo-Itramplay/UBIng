---
id: SOL-04-Part2-3-Error-produccio
aliases: [Solució — 2.3 — Divendres a les 20 h: error a producció]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — 2.3 — Divendres a les 20 h: error a producció

> [!info] Solució de [[04-Part2-3-Error-produccio]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

1. **Rollback a la v1.5** (tornar a l'artefacte anterior, que ja és a staging): primer **restaurar el servei**, després diagnosticar. Com que l'artefacte està versionat, el rollback és trivial. Si el bug hagués tocat dades, caldria valorar **fix-forward** (el rollback no desfà les dades).
2. **Arranjament:**
   - La branca de **hotfix surt de la tag de producció** (v1.6), **no** de `develop`.
   - Primer s'escriu el **test que reprodueix l'error** (reserva de grup > 8 persones). Cada bug-fix amb un test.
   - El canvi passa per **tot el pipeline** (build → tests → staging → producció). **Mai** un «quick fix» directe a prod.
   - Després es fusiona també a `develop` per no perdre'l.

> [!warning] Errors típics: arreglar directament a producció, saltar-se els tests «perquè és urgent», o fer hotfix des de `develop`.

---

[[04-Part2-3-Error-produccio]] · [[Exercicis/_Index|Índex d'exercicis]]
