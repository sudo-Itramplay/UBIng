---
id: KANBAN
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---
# KANBAN
**Referència: Diapositives 1-37** (`PDFs/KANBAN.pdf` — Eloi Puertas, basat en les diapos d'Oriol Pujol)
## Què és i per a què (Diapositives 2-5)
- Tècnica **industrial** de **"pulling"** del treball a través del **cicle de vida** → flueix més **suau** i a **ritme més alt**. **Il·lumina activitats ocultes** (visibilitat a 2 nivells: individual + cicle de vida com a tot). **"Kanban"** = japonès = **"Visual Card"**.
- **Rol**: millorar l'**agilitat de negoci** — quant sovint es discuteix amb el client? quant triga un compromís? quant sovint es desplega una feature? Eines: **replenishment cadence**, **lead time**, **delivery cadence** *(esmentades, no definides al PDF)*.
- **Objectius**: minimitzar **retards** (waste) · millorar **qualitat** · lliurar **aviat i sovint** · equilibrar **demanda i throughput** · **predicibilitat** · prioritzar per **outcome**.
- **4 principis**: **Visualize Work** · **Limit WIP** · **Make Policies Explicit** · **Measure and Manage workflow**.
## Tauler: lanes i cards (Diapositives 6-12)

- Neix d'entendre el **procés actual** amb 3 preguntes: **on és ara? · on anirà? · on era abans?** → lanes: `Ready for development → In development → In test → Ready for integration`.
- Bàsic: `TO DO → Work in Progress → Done` · Ampliat: `TO DO → Analyze → DEV → TEST → DONE`.
- **Lanes** = **accions** · **Cards** = **coses amb valor que l'equip lliura** (US, tasques).

> [!tip] Exercici "Do your kanban wall!": per a cada tasca — **quin tipus de feina és? on és ara? on era abans? on anirà un cop acabi?**
## Límits de WIP (Diapositives 13-17)

- Àgil = **lliurament continu i freqüent**; limitar el **WIP** n'és el camí: límits **per columna** on es fa la feina. Trobar-los és **dur**: bona estimació + **fine-tune**. Objectiu: **throughput constant alt**. Vegeu [[WIP]] · [[Pull system]].

> [!warning] **100% de capacitat a totes les lanes = throughput mínim**: com un **embús de tràfic** — el flux segueix els elements del davant i **s'atura fàcilment**. **Congestió** → **blocking**.
## Pull, cues i assignació (Diapositives 18-25)

- **Push** → **fricció** entre equips (un empeny més feina de la que l'altre aguanta). **Pull**: l'equip **pulla quan està llest**; cada pull identifica l'**ownership**.
- **Equips interdependents**: el més **lent** bloqueja tot → amb pull, una lane bloquejada no pot pullar feina nova → afegir **cues (queues)** al tauler, amb **capacitat màxima** també. Ex.: `TO DO | DEV [WIP 2] [cua "fet" 3] | TEST [WIP 2] | DONE`
- Tester acaba: (1) **assistir** l'altre · (2) **pullar** feina nova.

> [!warning] **REGLA: centra't des de l'ítem més a la dreta (rightmost)**. Després de completar, pulla feina nova.

- **Starvation** (equip sense feina, la resta plens) → **swarm with the dev team!** Vegeu [[Swarm]].
## Bugs al final del procés (Diapositives 26-30)

- Bug a la lane DONE → l'item **no pot ser "done"**. **Primer: adapta el procés** — es detecta durant l'**acceptació** → afegeix lane **ACCEPT**.
- **Moure enrere a DEV? NO**: *"DISALLOWING MOVING BACK INCENTIVES FINISHING THE TASKS"* — no permetre tornar enrere **incentiva acabar** les tasques.
- Solucions: **(A)** redefineix **QA = testing + bug fixing** → **SWARM ON THE BUG** · **(B)** l'item **NO es mou**: nou item **"BUG"** a TODO.
## Polítiques explícites (Diapositives 31-33)

- Definir-les = definir el **QA Process**; mostrant-les explícites es **verifiquen a cada stage**: descripció de **política de qualitat** a cada **transició** de stage. Vegeu [[Polítiques explícites]].

| Quan... | Política |
|---|---|
| Tasca **s'introdueix** | Escriu la **data** |
| Item **pullat a WIP** | Escriu la **data del pull** |
| Item **pullat a DONE** | Escriu la **data del pull** |
## Mesurar i gestionar el flux (Diapositives 34-36)

- Eina: **Cumulative Flow Chart** — cada dia, **quantes tasques a cada columna**. **Vertical**: treball en progrés (new arrivals / currently working on / departures). **Horizontal**: durada:

| Concepte | Definició |
|---|---|
| **Lead time** | Temps **inici → lliurament** — **el que el client veu** |
| **Cycle time** | Temps **inici → completió** — **capacitat real del procés** |
| **Throughput** | **Items / temps** |
→ [[Cumulative Flow Chart]] · [[Lead Time i Cycle Time]]
## Conclusió: Scrumban (Diapositiva 37)

**Què triar, SCRUM o KANBAN? SCRUMBAN!** — de **SCRUM**: **iteracions i artefactes** (Backlogs, Sprint, Daily meetings, Revision, Retrospective); del **tauler KANBAN**: **visualitzar/fer seguiment** durant els sprints + **limitar el WIP**. Vegeu [[02-SCRUM]] · [[Agile vs Scrum]]
## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **Kanban** | Tècnica de **pull**; "Visual Card" (japonès) | Flux suau + **visibilitat** (2 nivells) |
| **4 principis** | Visualize · Limit WIP · Explicit policies · Measure & Manage | Estructura del tema |
| **Lanes vs cards** | Lanes = **accions** · Cards = **coses amb valor** | Tauler neix de les **3 preguntes** |
| **WIP** | Límit **per columna** | 100% capacitat = **embús** |
| **Pull** | L'equip pulla **quan està llest** | Mai push; identifica **ownership**; **cues** amb capacitat màxima |
| **Task assignment** | Assistir / pullar | **Rightmost first**; starvation → **swarm** |
| **Bug a DONE** | Lane **ACCEPT** | **Mai cap enrere**; (A) swarm / (B) item BUG a TODO |
| **Lead vs Cycle** | Lead = **client** · Cycle = **capacitat real** | Throughput = items/temps |
| **Scrumban** | Scrum (iteracions+artefactes) + tauler Kanban | Tauler viu **dins** els sprints |
## Dubtes / a revisar
- Frase *"DISALLOWING MOVING BACK..."*: phrasing estrany — confirmar sentit exacte a classe.
- Diapos 20-30 (cues, task assignment i bugs) són **esquemes visuals** sense text; taulers reconstruïts del text — comprovar si el layout exacte compta per a l'examen.
## Enllaços relacionats

- [[02-SCRUM]] — marc iteratiu complementari (Scrumban)
- [[Agile vs Scrum]] — comparativa de marcs àgils
- [[WIP]] — límits de treball en curs per columna
- [[_Index_ES]] — índex de l'assignatura
