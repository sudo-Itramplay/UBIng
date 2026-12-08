---
id: Planning
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---

# Planning (Estimating & Planning)

**Referència: Diapositives 1-25** (`PDFs/Planning.pdf` — Eloi Puertas, basat en les diapos d'Oriol Pujol)

## Story Points

**Referència: Diapositives 2-5**

Les stories porten **Bussines Value: XX** i **Story Points: X** (detall a [[User Story]] i [[02-SCRUM]]). Els punts **reflexen la mida**: *how hard · how risky · how much of it there is* — **unitless**, només compten els **valors relatius**; inclouen la **incertesa**. **Tècniques**: **expert opinion**, **analogy**, **Planning Poker**.

> [!warning] Per què punts i no temps? *"We are not good in measuring absolute values. We are good in comparing things."* A més **els story points són additius** (els estimates en temps no sempre) i eviten la **confusió d'unitats**.

## Planning Poker

**Referència: Diapositives 6-10**

Baralla: números **1 a 20 en sèrie de Fibonacci** + cartes especials: **?** (unsure), **∞** (*it can not be done*), **cafe break**.

1. Es **llegeix** l'item per a tothom → 2. **clarificacions** → 3. cada persona tria carta i la posa **boca avall** → 4. s'exposen **totes alhora** → 5. si **no coincideixen**: discussió curta i tornem al pas 3 → 6. item següent.

> [!quote] "If a number is spoken, it can sound like a suggestion and influence the other participants' sizing." — per això les cartes surten **alhora**: pensar **independentment** i simultàniament, sense influència del grup.

> [!tip] Per què funciona: *els qui fan la feina l'estimen · estimació relativa · tothom és escoltat · discussió oberta · força pensar · és divertit*.

## Business Value i ROI

**Referència: Diapositives 11-15**

**Business Value** = el **valor afegit** de la story per al negoci. Tres fonts: el que pots implementar **sosteniblement**, el que els clients **volen i compraran** (encara que no ho sàpigen), el que l'equip té **ganes de crear**. S'estima **com els story points** (relatiu, **un sol número**); actors: **stakeholders + PO** (els punts, el team). Tips: estimar **a nivell Epic** (què és la font de valor?) i **coordinar amb finances**.

> [!quote] "ROI is the ratio between the business value and the complexity of a user story. (aka. BusinessValue/StoryPoints)." · i a la taula: "ROI = Value/Estimate * 1/Risk"

## Pla tradicional vs Agile

**Referència: Diapositives 16-17**

- Pla tradicional: **no adaptatiu** · focus en **activitats**, no en **features** (mai acabes d'hora, dependències) · **no prioritzat** · creure que el client **no canviarà** · els estimates es tornen **compromisos**.

> [!note] **Agile Planning** = pla **continu** (no una fase aïllada), per **feature**, focus en prioritats de negoci, lliures alguna cosa **cada iteració**, els canvis **s'esperen** i progrés clar: *"50% means 50% of features complete"*.

## Sprint Backlog: prioritzar per ROI

**Referència: Diapositives 18-20** → nota atòmica: [[Product Backlog]]

Els **5+1 passos**: 1. fer el **Product Backlog** · 2. afegir **valor** · 3. **estimar** · 4. avaluar el **risc** · 5. **prioritzar per ROI** (més valor amb menys esforç) · 6. agafar tantes stories com la **velocity** del proper sprint.

> [!quote] Exemple del PDF (slide 19): "ROI = Value/Estimate * 1/Risk"
> | Story | Value | Estimate | Risk | ROI | Order |
> |---|---|---|---|---|---|
> | As a … | 10 | 40 | 1 Low | 0.25 | 4 |
> | As a … | 20 | 30 | 2 Medium | 0.33 | 3 |
> | As a … | 30 | 20 | 2 Medium | 0.75 | 2 |
> | As a … | 40 | 10 | 3 High | 1.33 | 1 |

## Velocity, Burndown i Task Planning

**Referència: Diapositives 20-25**

- **Velocity**: punts que l'equip completa **per iteració** · mesurable després de la 1a (la 1a s'estima al **1/3 del temps disponible**: membres × dies) · **corregeix errors d'estimació** · paràmetre **principal** del planning.
- **Burndown**: *increase visibility · easy to understand · updated immediately* → [[Burndown Chart]].
- **Task Planning**: story → **tasques** → **issues** amb hores (ex. *Task 1: Create a method… 8h · Task 2: Create a table… 2h · Task 3: Create a UnitTest suit… 4h*).

> [!tip] Tanca el PDF: falta **com trackejar el procés** → **SCRUM + KANBAN = SRUMBAN** (pont cap a Kanban, vegeu [[02-SCRUM]] § Agile vs Scrum).

## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **Story Points** | Mida relativa d'una story (unitless) | **Additius**; el temps no sempre |
| **Planning Poker** | Estimació en grup, cartes Fibonacci | Cartes exposades **alhora** = sense influència |
| **Business Value** | Valor relatiu de la story per al negoci | L'estimen **PO + stakeholders**, no el team |
| **ROI** | Relació valor / esforç (± risc) | Prioritza: **més valor, menys esforç** |
| **Velocity** | Punts que l'equip fa per iteració | 1a iteració ≈ **1/3 del temps disponible** |
| **Agile Planning** | Pla **continu, per feature** | Els canvis **s'esperen**; progrés = % features |
| **Task Planning** | Story → tasques → **issues** amb hores | mètode 8h / taula 2h / tests 4h |
| **Srumban** | SCRUM + KANBAN | Trackejar el flux sobre Scrum |

## Dubtes / a revisar

- **ROI: dues fórmules al PDF**: slide 13 → `BusinessValue/StoryPoints`; slide 19 → `Value/Estimate * 1/Risk`. La taula segueix la fórmula de la slide 19 amb **Risk 1/2/3** (ex. 40/10 × 1/3 = 1.33); confirmar quina espera l'examen.
- PDF molt **esquifit** (moltes slides només títol): detalls de burndown/sprints venen de [[Burndown Chart]] i [[02-SCRUM]], no d'aquest deck.
- El **1/3 del temps disponible** de la 1a iteració surt sense justificació — preguntar d'on ve.

## Enllaços relacionats

- [[02-SCRUM]] · [[User Story]] · [[Product Backlog]] · [[Burndown Chart]] · [[Sprint]] · [[07-Estimating-Planning-AI]] (estimació amb AI, deck 4) · [[_Index_ES]]
