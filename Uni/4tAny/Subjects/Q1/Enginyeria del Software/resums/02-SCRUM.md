---
id: SCRUM
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---

# SCRUM — **Referència: Diapositives 1-25** (`PDFs/SCRUM.pdf` — Eloi Puertas, basat en les diapos d'Oriol Pujol)
## Què és — **Referència: Diapositives 1-3**
**Scrum** = metodologia àgil: els productes es construeixen en **iteracions de durada fixa**. Quatre **pilars**: **sprint planning**, **stand ups** (dailies), **sprints**, **retrospectives**. Lliura programari **més ràpid i millor**; aproximació **creativa**; qualsevol complexitat/innovació; **escala linealment**.
- Tema central: **inspect and adapt** → pas curt de desenvolupament, inspeccionar producte i pràctiques, adaptar objectius i procés, **repetir per sempre**. Vegeu [[Inspect and Adapt]].

## Agile vs Scrum — **Referència: Diapositiva 2**
- **Agile = filosofia**: valors i principis (iterar, lliurar incrementalment, rebre feedback, respondre al canvi); diu el **per què**, mai el **com**.
- **Scrum = framework àgil concret** (rols + esdeveniments + artefactes): el **com**. N'és una **concreció** (com XP o [[04-KANBAN]]), no una alternativa: Agile sol = **bona intenció sense pràctiques**. Resum examen: *Agile = el perquè · Scrum = el com* — ampliació a [[01-AGILE]] i [[Agile vs Scrum]]. (El PDF només diu *"Scrum is an agile methodology"*; la comparació ampliada és marc general.)

## Sprints — **Referència: Diapositiva 4**
- **Curts** (màx. 1 mes), un rere l'altre **sense pauses**; **time-boxed**: acaben en data concreta, **sense extensions**.
- Se centren en requisits d'una **llista prioritzada**; l'equip **es compromet** a acabar-los i els items **no canvien** durant el sprint. Diari: reunió breu d'inspecció; final: **Sprint Review** amb stakeholders → feedback al **següent** sprint. Vegeu [[Sprint]].

> [!warning] La durada del sprint **mai s'allarga**, passi el que passi.

## Rols de Scrum — **Referència: Diapositives 5-7**
| Rol | Objectiu | Com ho fa | Observacions clau |
|---|---|---|---|
| **Product Owner** (stakeholder) | Maximitzar el **ROI** identificant features | Objectius → **llista prioritzada**; decideix el top del proper sprint; reprioritza i refineja contínuament | **Un i només una persona**; responsable del **valor** |
| **Team** | Lliurar el producte potencialment lliurable cada sprint | Decideix **què es compromet** i com ho fa millor | **Cross-functional** (anàlisi, disseny, codi, test, docs) i **self-organizing**; mida **7 ± 2** |
| **ScrumMaster** | Ajudar l'equip i la PO a tenir èxit | **Facilita el procés**; pot pressionar la PO | **No és el manager** ni un project manager: no diu què/com ni assigna tasques; **PO i ScrumMaster no poden ser la mateixa persona** |

> [!warning] Truc d'examen: el ScrumMaster **no mana, facilita**. No hi ha cap d'equip a Scrum. Vegeu [[Scrum Roles]].

## Pas 1: Product Backlog — **Referència: Diapositives 8-11**
**Product Vision** de la PO → evoluciona cap a llista refinada i prioritzada: el **Product Backlog**. **Evoluciona** tota la vida del producte (**road map**); visió **única i definitiva** de "tot el que l'equip podria fer mai, per prioritat"; **només n'existeix un**.

| Tipus d'item | Què és | Exemple del PDF |
|---|---|---|
| **Feature de client** | Capacitat **nova** per a l'usuari | "enable all users to place book in shopping cart" |
| **Millora d'enginyeria** | **Existent** que es reforça o es reescriu (escalabilitat...); cap funció nova | "rework the transaction processing module to make it scalable" |
| **Feina exploradora / recerca** | Encara **no se sap com** fer-ho: investigar abans de decidir — incertesa, no codi | "investigate solutions for speeding up credit card validation" |
| **Defecte conegut** | Existent que **no funciona com hauria** | "diagnose and fix the order processing script errors" |

> [!warning] millora = *funciona però millorable* · defecte = *trencat* · exploració = *no se sap com* · feature = *nou per a l'usuari*. Detall a [[Product Backlog]].

- **Release Backlog** = subconjunt destinat a l'alliberament actual; focus principal de la PO. Cada item porta: detalls (wiki), **prioritat**, estimació de **valor** i d'**esforç** (ex. valor 7 / esforç 5 per a "As a buyer I want to place orders").

## Pas 2: Sprint Planning — **Referència: Diapositives 12-16**
### Part 1 (PO + Team + ScrumMaster)
1. Revisar els elements d'**alta prioritat** que la PO vol implementar.
2. Discutir objectius i revisar la **Definition of Done** (codi als estàndards, revisat, **TDD**, **100% test automation**, documentat). Vegeu [[Definition of Done]].
### Part 2 (només Team)
- L'equip **selecciona** items començant **per dalt** de la llista, planifica les tasques i decideix **quant treball es compromet** (no se li assigna).
- **Capacitat** = durada del sprint × hores disponibles; **no inclou** reunions, cafè, vacances. Ex. (2 setmanes = 8 dies laborables): Isabel 8d×4h=32 · Hind 6×6=36 · Alex 10×3=30 · Mustafa 4×8=32.
- **Quants items caben**: discussió de disseny a la pissarra → **descomposar** items en tasques al **Sprint Backlog** (item → tasques → voluntari → hores estimades).
- Seguiment amb post-its: **"Not Yet Started"** · **"In progress"** · **"Completed"**.

## Durant el Sprint
### Daily Scrum — **Referència: Diapositives 17-18**
- **5-15 min** cada dia a hora fixa, **dempeus**; **tothom assisteix**, sense excepcions. Cada membre informa de **3 coses** (només tres): 1) què s'ha fet des de l'última reunió · 2) què planeja fer fins a la propera · 3) quin impediment hi ha.

> [!note] Sense cap d'equip no és reporting sinó **sincronització**: a la daily **no es discuteix**. El que cal resoldre → reunió posterior **no obligatòria** per a la resta de l'equip. Vegeu [[Daily Scrum]].

### Sprint Backlog i burndown — **Referència: Diapositives 19-20**
- Cada dia s'actualitza el Sprint Backlog amb les **hores restants** per tasca (columnes Day 1, Day 2...); plotjat per dia → **Sprint Burndown Chart**: graf **descendent** cap a "zero esforç restant"; **mostra quant queda, no quant s'ha gastat**; es fa amb paper i bolígraf. Vegeu [[Burndown Chart]].

## Finalització del Sprint — **Referència: Diapositives 21-23**
**REGLA: la durada mai s'allarga** → els primers sprints l'equip falla els compromisos; després **sobre-compensa** agafant molts menys items (i llavors sí pot demanar-ne més a la PO).
- **Sprint Review** (PO + ScrumMaster + team): semblant a una "demo" però **inspect and adapt**; conversa PO ↔ equip; el ScrumMaster assegura que tothom coneix la **Definition of Done**; els items **no fets correctament tornen al Product Backlog**.
- **Sprint Retrospective** (ScrumMaster + team): inspeccionar i adaptar el **procés**; documenta què funciona bé i què podria funcionar millor; acorden **causes** i proposen **canvis**.

> [!tip] **Review = producte** · **Retrospective = procés**. El parell que més es confon a l'examen.

> [!note] **Sprint Retrospective — què és exactament**
> És la reunió de **tancament del sprint centrada en el PROCÉS**, no en el producte. Es fa **després** de la Sprint Review.
> - **Qui hi és:** només **ScrumMaster + Team**. La **Product Owner NO hi participa**.
> - **Què s'hi fa:** mirar què ha funcionat bé i què es pot millorar, acordar les **causes** i proposar **canvis concrets** per al sprint següent.
> - **Per a què:** és l'«inspect and adapt» del **com treballem** (la Review és el del **què hem construït**).
> - **Exemple:** «els PRs arriben massa grans per revisar → a partir de dilluns, PRs de menys de 400 línies».

## La nova Sprint — **Referència: Diapositives 24-25**
- L'agregació de tot l'esforç del **Release Backlog** permet crear el **Release Burndown Chart**. "Everything is completely **finished** every Sprint": codi, tests, documentació... tot.

## FITXA de repàs
| Element | Què és | Regla clau |
|---|---|---|
| **Sprint** | Iteració ≤ 1 mes, time-boxed | La durada **mai s'allarga** |
| **Product Backlog** | Llista única prioritzada de tot el que es pot fer | En existeix **un de sol**; la PO el reprioritza |
| **Sprint Backlog** | Descomposició en tasques dels items del sprint | L'equip decideix quant agafa, **no se li assigna** |
| **Daily Scrum** | Reunió diària 5-15 min, dempeus | **3 preguntes**; sincronització, no debat |
| **Definition of Done** | Criteris per donar un element per acabat | Es revisa a Planning 1, es vigila a la Review |
| **Sprint Review** | Demo + inspect&adapt amb la PO | Els mal fets **tornen al backlog** |
| **Sprint Retrospective** | Inspect&adapt del **procés** | Sense la PO: només ScrumMaster + team |
| **Burndown** | Graf de l'esforç **restant** per dia | Mostra quant **queda**, no quant s'ha gastat |
| **ScrumMaster** | Facilita el procés | **No és manager**; no pot ser també la PO |

## Dubtes / a revisar
- Taula de capacitat: **Alex té 10 dies disponibles** en un sprint de **8 dies laborables** — incoherent; preguntar a classe.
- El PDF diu **"four pillars"** però treballa també la **Sprint Review** — comprovar si l'examen compta 4 o 5 pilars.
- Connectar amb l'**avaluació** de la [[Intro]] (0,25 × Sessions de Planning): què s'espera en una sessió de planning real.

## Enllaços relacionats
[[_Index_ES]] · [[Intro]] · [[01-AGILE]] · [[04-KANBAN]]
