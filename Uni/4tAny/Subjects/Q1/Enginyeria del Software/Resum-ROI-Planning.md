---
id: Resum-ROI-Planning
aliases: [ROI i Planning]
tags:
  - assignatura/ES
  - tipus/teoria
---

# Resum: ROI i Planning (per dummies)

## 3 entrades → ROI

Cada story rep **3 números**; el **ROI és el resultat**:

| # | Entrada | Què és | Qui la posa |
|---|---|---|---|
| 1 | **Value** | Valor de negoci de la story | PO + stakeholders |
| 2 | **Estimate** (Story Points) | Mida **relativa** (unitless): complexitat + risc + quantitat | L'equip (poker) |
| 3 | **Risk** | Incertesa: tècnica + ambigüitat + dificultat de verificar | L'equip |

→ `ROI` **es calcula** a partir de les 3 i dona l'**Order** (prioritat).

## Vocabulari: qui és qui

| Terme | Què és | Exemple |
|---|---|---|
| **User story** | Format de requisit: rol + objectiu + benefici | «Com a client vull cancel·lar la reserva perquè el restaurant alliberi la taula» |
| **Story point (SP)** | Mida **relativa** i **sense unitat** d'una story: quant costa (complexitat + risc + quantitat). **No és temps** | Aquesta story = 3 |
| **Story de referència (anchor)** | Story coneguda per tothom a qui es dona un valor fix | «Cancel·lar = 3; la resta es compara amb aquesta» |
| **Estimar** | Assignar SP. **No és posar hores** | 1–2 més petita que la ref · 5–8 més gran · **13+ → dividir** |
| **Planning poker** | Tècnica d'estimació en grup: cartes Fibonacci, **vot simultani**, discussió si no coincideixen, es torna a votar | Evita que el primer número parlat arrossegui la resta |
| **Capacity (capacitat)** | Quant de temps **hi ha** al sprint: persones × dies (sense reunions, vacances, cafè) | 4 pers × 6 dies = 24 dies-persona |
| **Velocity (velocitat)** | Quants **punts acaba** l'equip en **un sprint** | Si tanca 21 punts per sprint → velocity = 21 |
| **Burndown** | Gràfic de **què QUEDA** per fer (no de què s'ha gastat) | Baixa fins a zero l'últim dia |
| **Business value (BV)** | Valor de negoci, **també relatiu** | 30 = èpica mitjana |
| **Risk** | Incertesa: tècnica + ambigüitat + dificultat de verificar | 1 Low · 2 Medium · 3 High |
| **ROI** | `Value / Estimate × 1/Risk` → **ordena el backlog** | El més alt, primer |

> [!tip] **Capacity vs Velocity**: la capacitat és el que **puc** fer (es calcula abans); la velocity és el que **acabo** fent (es mesura després). La velocity és el **paràmetre principal** del planning perquè **corregeix els errors d'estimació**.

> [!warning] **Velocity no és una mètrica de productivitat** ni serveix per comparar equips: cada equip té la seva escala de punts. Serveix per **planificar** (quants punts agafo el sprint vinent).

### Com neix la velocity

- **Sprint 1**: no la pots mesurar → arrenca amb ≈ **1/3** de la capacitat. Exemple del PDF: 4 persones × 6 dies = 24 → **8 punts**.
- **A partir del Sprint 2**: la **mesurada** (punts realment acabats) mana.
- No hi ha «descompte fix» per la IA: depèn de la story i de l'equip.

### Per què punts i no hores

1. Som **dolents** en valors absoluts i **bons comparant**.
2. Els punts són **additius**; les hores no (una reunió de 2 h no suma com 2 h de codi).
3. **Sense unitat** → s'evita la confusió d'unitats i la pressió del «ja ho faràs en 3 h».
4. **Inclouen la incertesa**: si no ho sé bé, la story és més gran.
5. ⚠️ L'error clàssic del planning tradicional: **les estimacions esdevenen compromisos**.

## Com s'estima cada cosa

- **Story Points** → Planning Poker Fibonacci (**1, 2, 3, 5, 8, 13, 20** + `?` + `∞`). Referència = **3**; **13+ → dividir**.
- **Value** → un número relatiu (com els punts), millor a nivell d'**epic**.
- **Risk** → **1 Low · 2 Medium · 3 High** (clàssic) o **1–5** (amb IA). Pregunta clau: *si això estigués malament, com ho descobriríem?*

## La referència (ancoratge)

- **SP** → una story **clara i mitjana** = **3** (1–2 més petita, 5–8 més gran, 13+ dividir). Després del Sprint 1, canvia-la per una d'esforç **real mesurat**.
- **BV** → una èpica **clara i de valor mig** = **30**; compara la resta amb ella.
- Ha de ser **clara, mitjana, estable i acceptada per tothom**; no la canviïs a mitges.

## Risk ≠ Value (es troben al ROI)

- **Value** = què guanya el negoci → el decideixen **PO + stakeholders**.
- **Risk** = incertesa (tècnica + ambigüitat + dificultat de verificar) → el decideix **l'equip**.
- La **incertesa ja va dins dels story points** (*"how risky it is"*, *"point values includes uncertainty"*); el camp `Risk` és un **factor extra** que penalitza al ROI.
- ⚠️ Pot semblar doble comptatge: la slide 13 diu `Value/StoryPoints` i la 19 afegeix `× 1/Risk`. Confirmar quina vol l'examen.

## ROI

```
ROI = Value / StoryPoints × 1/Risk
```

Ordre: **més ROI primer** → més valor, menys esforç, menys risc.

| Story | Value | SP | Risk | ROI | Ordre |
|---|---|---|---|---|---|
| A | 10 | 40 | 1 | 0.25 | 4 |
| B | 20 | 30 | 2 | 0.33 | 3 |
| C | 30 | 20 | 2 | 0.75 | 2 |
| D | 40 | 10 | 3 | **1.33** | **1** |

> D té risc alt, però molt valor i poc esforç → guanya igualment.

## Planning en 5 passos

1. **Backlog** prioritzat.
2. **Estimar** els story points.
3. Posar **Value + Risk**.
4. **Ordenar per ROI**.
5. Agafar de dalt **fins omplir la velocity**.

- **Capacitat** = dies × hores disponibles (sense reunions, cafè, vacances).
- **Velocity** = punts acabats per sprint. Sprint 1 ≈ **1/3 del temps**; després, la **mesurada**.

## Exemple for dummies

Sprint de 2 setmanes. Backlog ja ordenat per ROI:

| Ordre | Story | Punts |
|---|---|---|
| 1 | A | 5 |
| 2 | B | 3 |
| 3 | C | 8 |
| 4 | D | 13 |

**Velocity estimada (Sprint 1) = 8 punts.**

1. Agafem A (5) + B (3) = **8 punts** → ple.
2. C i D queden pel següent sprint.
3. Descomponem A i B en **tasques amb hores** → *Sprint Backlog* (tasca → voluntari → hores).
4. Cada dia: **Daily** (3 preguntes) + **Burndown** (hores que queden).
5. Final: **Review** (producte) + **Retrospective** (procés). La durada **no s'allarga mai**.

---

[[06-Planning]] · [[07-Estimating-Planning-AI]] · [[02-SCRUM]]
