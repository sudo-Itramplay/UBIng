---
id: SOL-03-Part2-5-Bug-a-DONE
aliases: [Solució — Kanban 2.5 — Bug a `DONE`]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — Kanban 2.5 — Bug a `DONE`

> [!info] Solució de [[03-Part2-5-Bug-a-DONE]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

| Política | Avantatge | Inconvenient |
|---|---|---|
| **A. Tornar a `DEV`** | Simple: l'item es repara on és. | **Moure enrere desincentiva acabar** les tasques; trenca les mètriques de flux i amaga el forat real del procés (l'acceptació). La lliçó ho **desaconsella**. |
| **B. Nova targeta `BUG`** | L'item «done» no es mou; el bug queda **explicit** i prioritzable. | Pot duplicar/confondre; la targeta original continua «done» tot i ser defectuosa; cal enllaçar-les bé. |
| **C. Columna `ACCEPT`** | **Reflecteix la realitat**: acceptar és una etapa; els bugs es detecten **abans** de `DONE` i l'equip hi pot fer **swarm**. | Afegeix una columna i WIP nou; pot alentir el flux si no es limita. |

**Tria:** **C com a millora del procés** (és la causa arrel: faltava l'etapa d'acceptació) i, per trackejar el bug concret, **B** (targeta `BUG` a `TO DO`) o **swarm** damunt del bug. **A no**: la lliçó diu que no s'ha de moure enrere.

> [!tip] Ordre de la lliçó: **primer adapta el procés** (afegeix `ACCEPT`), **després** decideix com tractar el bug (nou `BUG` o swarm).

---

[[03-Part2-5-Bug-a-DONE]] · [[Exercicis/_Index|Índex d'exercicis]]
