---
id: Resum-Kanban
aliases: [Kanban resum, Pull i WIP]
tags:
  - assignatura/ES
  - tipus/teoria
---

# Resum Kanban — pull, WIP i final del flux

**Font:** `PDFs/KANBAN.pdf` (diapos 13-33). Aquest resum existeix perquè els errors de Kanban només van al [[Registre-Examen]]; aquí hi ha la teoria, no les errades.

## La idea en una frase

Kanban és **pull**: la feina **no s'empeny** cap endins; l'equip **agafa** (pulla) feina **quan té un forat**.

## Pull vs push

| | **Push** (el que NO es fa) | **Pull** (el que SÍ) |
|---|---|---|
| Qui decideix | Un agent extern (stakeholder, cap, altre equip) | L'equip, quan té capacitat |
| Quan | «Ara mateix, que és urgent» | Quan hi ha lloc respecte del WIP |
| Efecte | Cua, multitasking, **embús** | Flux suau, throughput estable |
| Ownership | Es dilueix | Cada pull identifica **qui** la fa |

**Per què el push és dolent:** si una columna ja és plena i hi fiques una targeta més, no avances més de pressa: **aturem tot el flux**. És com un embús de trànsit: posar-hi més cotxes no fa que vagi més ràpid.

> [!warning] A l'examen, si et pregunten «el stakeholder vol posar-ho ja»: **la resposta correcta sempre és pull**. El push és l'error que has de rebutjar.

## WIP (Work In Progress)

- El límit és **per columna**, no per persona.
- **100% de capacitat a totes les columnes = throughput mínim** (embús).
- Com es troba el límit: **mesurar** (Cumulative Flow Chart) i **fine-tune**; no es posa «1 per persona».
- **3 devs amb WIP 2 no és ineficient**: és una restricció deliberada. Més paral·lelisme no dona més throughput.

## Com adaptar el tauler (cas: dev sense feina + bug a l'acceptació)

Tauler inicial:

```
TO DO | DEV (WIP 2) | TEST (WIP 2) | DONE
```

Problemes: (1) el bug s'ha detectat **quan s'acceptava**, però no hi ha cap columna d'acceptació; (2) un dev està **sense feina** (starvation) mentre TEST està encallat.

### Pas 1 — El dev no pulla res

`DEV` està a 2/2. No pot saltar-se el límit ni agafar una targeta de `TO DO`. Regla: **rightmost first** → va a **ajudar** la columna bloquejada (**swarm** amb el tester).

### Pas 2 — El stakeholder no fa push

No es pot posar «ja» a `DEV`. Tres sortides vàlides:
1. **Cua**: posar-la a dalt de `TO DO` i que es pulli quan hi hagi lloc.
2. **Swap**: el PO reprioritza i en treu una de `DEV` per posar-hi l'urgent.
3. **Expedite lane**: via ràpida per a emergències reals, amb **swarm** de l'equip.

> [!warning] Kanban **no té sprints**. Dir «ho deixem pel pròxim sprint» és barrejar Scrum. A Kanban es parla de **pull**, **cua** i **capacitat**.

### Pas 3 — Primer adaptar el procés

El bug s'ha detectat a l'**acceptació** → falta una etapa real. S'afegeix la columna:

```
TO DO | DEV (WIP 2) | TEST (WIP 2) | ACCEPT | DONE
```

Per què: **fer visible el que ja passava**. Així el bug es detecta **abans** de `DONE`, i no després.

### Pas 4 — Què fem amb el bug

L'item **no es pot quedar a DONE** (no compleix la definició de fet). Dues opcions:

- **(A) Swarm on the bug:** redefinir QA = testing **+ bug fixing** i que tot l'equip hi vagi.
- **(B) Targeta nova `BUG` a `TO DO`:** l'item original no es mou; el bug queda explícit i prioritzable.

> [!warning] **NO tornar l'item enrere a `DEV`.** El PDF: *«disallowing moving back incentives finishing the tasks»*. Si es pot tornar enrere, l'equip s'acostuma a declarar «fet» abans d'hora.

### Pas 5 — Escriure les polítiques

Vegeu la secció següent.

## Polítiques explícites (Make Policies Explicit)

**Què són:** les **regles escrites al tauler** que diuen **què ha de passar perquè una targeta pugui passar d'una columna a la següent**. Són el QA del procés, visibles i verificables a cada etapa.

**Mínim que demana el PDF (dates):**

| Quan… | Política |
|---|---|
| La tasca **entra** al tauler | Escriure la **data d'entrada** |
| L'item es **pulla a WIP** | Escriure la **data del pull** |
| L'item es **pulla a DONE** | Escriure la **data del pull** |

**Exemples útils (a més de les dates):**
- `TEST → ACCEPT`: només si **tots els acceptance tests passen** i no hi ha cap bug obert.
- `ACCEPT → DONE`: només si **el PO o el client accepta** l'item.
- `DEV → TEST`: només si **el build i els tests automàtics passen**.

**Per què serveixen:** fan el procés **explicit** (no depèn de la memòria de ningú), permeten **mesurar** lead/cycle time i eviten que un item «sembli fet» sense ser-ho.

## Com respondre a l'examen (recepta de 3 passos)

1. **Principi**: identifica si el problema és **pull/push** o **WIP**.
2. **Acció**: digues què fas (cua / swap / expedite / swarm / `ACCEPT` / `BUG`).
3. **Per què**: protegeix el flux, evita l'embús, fa visible el coll d'ampolla.

## Fitxa

| Concepte | Idea clau |
|---|---|
| **Pull** | L'equip agafa feina quan té lloc; el push és l'error |
| **WIP** | Límit **per columna**, fine-tune; 100% = embús |
| **Starvation** | Sense feina → **swarm** amb la columna bloquejada |
| **Bug a DONE** | **ACCEPT** primer; **no** moure enrere; swarm o `BUG` a TO DO |
| **Polítiques** | Regles escrites de transició; mínim: dates d'entrada/pull |
| **Scrumban** | Scrum (iteracions) + tauler Kanban (visualitzar i limitar WIP) |

---

[[_Index_ES]] · [[04-KANBAN]] · [[Registre-Examen]]
