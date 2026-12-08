---
id: AGILE
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---

# AGILE

**Referència: Diapositives 1-18** (`PDFs/AGILE.pdf` — Eloi Puertas, basat en les diapos d'Oriol Pujol)

## Model per defecte i naixement d'agile

**Referència: Diapositives 2-5**

> [!quote] "Software development is a process based on **code and x**"

- **Poca planificació i disseny**; el disseny va canviant. Viable només per a **projectes petits**.
- Resposta: **enginyeria del software** — procés **disciplinat i estructurat**, molt èmfasi en **planificació** → menys bugs primerencs. Criticisme: **burocratitza**.
- **Agile** simplifica: **menys documentació, més codi**. Dues diferències clau:
  - **Adaptive vs predictive**: els plans per predicció són rígids davant el canvi; en agile el canvi és **mecànica central**.
  - **People-oriented vs process-oriented**: no un mètode "bon per a qualsevol equip", sinó suport **a l'equip actual**.

> [!note] Software ≠ enginyeria clàssica (D. 5)
> A enginyeria clàssica el **disseny és el 15%** del procés; al software **tot l'esforç és el disseny** (el codi) i la construcció és **barata** (el compilador). El disseny creatiu **no es planifica ni prediu fàcilment** i només es valida amb **code-review**.

## Waterfall

**Referència: Diapositives 6-8**

Seqüencial: Communication → Planning → Modeling → Construction → Deployment. Pla detallat, Gantt/MSProject, controls estrictes de desviacions, QA a part.
**STRENGTH**: lògic, metòdic, tot organitzat. **WEAKNESS**: *"Humans are involved."*

Problemes reals (examen): els projectes són **iteratius**, no seqüencials · els requisits **no es poden fixar tots al principi** · no hi ha model funcionable fins **tard** · els documents de 50 pàgines **no els llegeix ningú** · en provar el producte ja penses en **20 millores** · **els humans no prediuen el futur**.

## Predictive vs Adaptatiu i procés evolutiu

**Referència: Diapositives 9-13**

- **Problema**: sense requisits estables no hi ha pla previsible → els mètodes de gestió **fallen**. La clau és saber **on és el projecte**.
- Solució: metodologies **evolutives** → **versions funcionals** (subconjunt de features per iteració), **integrades i testejades com un lliurament final**.
- Implementació inicial que es **refina**; no cal conèixer a fons els requisits → es treballa amb **feedback del client**. Projecte dividit en **builds**; el producte es mostra al client **aviat**.
- **Prototip**: quick plan → quick design → construcció → el client l'avalua → **refinar requisits** → reajustar.

> [!warning] Prototip: **PROS** maquinària per identificar requisits + molt ràpid · **CONS** es despresa la **qualitat** i el **manteniment a llarg termini**; **algorismes ineficients**.

## Putting people first i famílies àgils

**Referència: Diapositives 14-16**

- **Tradicional (D. 14)**: la gent són **peces substituïbles**, només hi ha **rols**; s'oblida la **creativitat individual**.
- **Agile (D. 14)**: desenvolupadors **professionals responsables**, prenen **TOTES** les decisions tècniques i **estimen el temps**; managers i devs tenen **paper igual**.
- **SCRUM (D. 15)**: sprints curts centrats en features, equips **cross-functional** → [[02-SCRUM]]
- **eXtreme Programming (XP) (D. 15)**: equips **en parelles**; el testing **guia el projecte** → TDD (**Test Driven Development**)
- **Kanban (D. 16)**: **transparència total** i capacitat en temps real; el **kanban board** és la **single source of truth** → [[04-KANBAN]]
- **Lean (D. 16)**: de **Lean Manufacturing**; **qualitat, velocitat i alineament amb el client** → elimina el que **no afegeix valor**.
- **Agile vs Scrum** (filosofia vs framework): detall a [[02-SCRUM]] i [[Agile vs Scrum]].

## Manifest àgil

**Referència: Diapositives 17-18**

> [!quote]
> Individuals and interactions **over** processes and tools · Working software **over** comprehensive documentation · Customer collaboration **over** contract negotiation · Responding to change **over** following a plan. *While there is value in the items on the right, we value the items on the left more.*

Principis: software funcionant **aviat**, menys documents inicials · equips **cross-functional** amb poder de decisió · **sense jerarquies** per funció · **iteració ràpida** amb input continu del client.

## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **"code and x"** | Model per defecte sense disseny | Només projectes **petits** |
| **Waterfall** | Seqüencial, pla detallat, QA a part | Falla perquè els projectes són **iteratius** |
| **Adaptatiu/evolutiu** | Versions funcionals per iteració (builds) | Integrades i testejades **com un lliurament final** |
| **Prototip** | Identifica requisits ràpid | **Mata qualitat i mantenibilitat** |
| **XP** | Parells + testing com a motor | Dóna **TDD** |
| **Kanban** | Flux continu, board com a veritat única | **Transparència total** |
| **Lean** | Elimina el que no afegeix valor | De Lean **Manufacturing** |
| **Manifest** | 4 valors "over" | Els de l'esquerra valen **més**, no són els únics |

## Dubtes / a revisar

- El PDF no detalla els **12 principis** del manifest (només enllaça agilemanifesto.org) — comprovar si el test els demana.

## Enllaços relacionats

[[_Index_ES]] · [[02-SCRUM]] · [[04-KANBAN]] · [[Intro]]
