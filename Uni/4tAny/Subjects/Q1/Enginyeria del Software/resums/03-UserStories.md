---
id: UserStories
aliases: [User Stories]
tags: [assignatura/ES, tipus/teoria]
---

# User Stories
**Referència: Diapositives 1-19** (`PDFs/UserStories.pdf` — Eloi Puertas, basat en les diapos d'Oriol Pujol)

## Product Backlog (context)

- Llista **prioritzada** de tot el que el projecte requerirà — features, **bug fixes** i **recerca**; **evoluciona** amb el temps. Respon **"què estem construint i per què?"**. A l'inici: una pila de **story note cards** i potser alguna especificació funcional. **Referència: Diapositives 2-3** · [[Product Backlog]]

## Stories, no tasks · Three C's

- El consell nº1: **write stories, not tasks** — la story serveix per **iniciar la conversa**, no és una **especificació final** a implementar.

| C | Què és |
|---|---|
| **Card** | Note card (post-it) amb estimacions/notes; propòsit: iniciar la conversa entre tècnics i negoci des d'un **punt comú** |
| **Conversation** | Els **detalls** surten parlant amb el **Product Owner** |
| **Confirmation** | Els **acceptance tests confirmen** que la story és correcta — expectatives del PO |

**Referència: Diapositives 4-6** → [[User Story]] · [[Three C's]]

## INVEST

- **Independent** — pensa-hi com **"order independent"**: es poden fer en qualsevol ordre → **priorització real**; amb dependències has d'implementar stories **molt menys valuoses**.
- **Negotiable** — **no és un contracte**, és una **invitació a la conversa** (client + dev + tester). Pregunta màgica: *"How will I know I've done that?"*
- **Valuable** — sense valor **discernible**, no es fa. La clàusula **"so that \<value\>"** és exactament el valor a lliurar.
- **Estimable** — per poder prioritzar; si **no es pot estimar** → **divideix** o fes **recerca** primer.
- **Small** — iteracions de **2 setmanes** → stories de **3-4 dies de mitjana, TOTAL** (tot el treball fins "done"). Fes **la cosa més senzilla que funciona — i para!**
- **Testable** — **testable = acceptance criteria escrivibles immediatament** → col·laboració primerenca, QA amunt, facilita **acceptance TDD**.

**Referència: Diapositives 7-13** → nota atòmica: [[INVEST]]

## Piràmide de requisits

![[Piramide Requisits.png]]

| Nivell | Què és |
|---|---|
| **Vision** | **Objectius de negoci** |
| **Theme** | **Capacitats** que el producte ha de proveir per valer la pena |
| **Epic** | Permet a un **usuari** aconseguir un **objectiu de negoci identificat** |
| **User Story** | **Requisit d'usuari** a implementar |
| **Acceptance Criteria** | Criteris per **validar** la story |

**Referència: Diapositiva 19** · construcció ("Starting Product Backlog"): tria un **Theme** → comença pels **Epics** → **descompon** en User Stories → GOTO 1 · imatge de classe → [[Piràmide de requisits]]

## No tot és una story · bad user stories

Certes necessitats **no es poden expressar** com a story → escriu-les en **text pla**: **change requests**, **constraints** (rendiment, stack, BD) i **requisits tècnics** (protocols, estàndards de seguretat). Les stories per a sistemes **backend** són tema difícil en qualsevol projecte.

- *"Auto-save every few minutes"*, *"Add tips and reminders of UI functionality"* (són **tasques**), *"Fix bug #127"* (no diu **per a qui** ni el valor), *"Decrease loading time"* (**vagu**, sense rol ni benefici). Correccions del PDF:
  > [!quote]
  > As a player, I want auto-save the current game after key events, so that one does not have to repeat the whole stage.
  > As a novice player, I want UI tips so that I can get familiar with controls and icons

## TIPS per escriure bones stories

- Identificar stories pels **objectius de cada rol d'usuari**; en dividir, stories que **cappen totes les capes**; **petites** per al proper, **àmplies** per al llunyà; **curtes**; **UI fora** el màxim temps possible; escriu-les el **client**, per a un **sol usuari**.

## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **Format story** | As a \<rol\> · I want \<objectiu\> · So that \<benefici\> · Acceptance criteria | El "so that" és el **valor** |
| **Three C's** | Card · Conversation · Confirmation | La card només **inicia** la conversa; els detalls surten parlant |
| **INVEST** | Independent · Negotiable · Valuable · Estimable · Small · Testable | 6 qualitats d'una bona story |
| **Piràmide** | Vision → Theme → Epic → User Story → Acceptance Criteria | D'objectius de negoci a criteris de validació |
| **No tot és story** | Change requests, constraints, requisits tècnics | **Text pla**, no format story |
| **Qui escriu** | El **client** | La story **no és** una especificació |

## Dubtes / a revisar

- "Types of user stories" és **només un separador** — confirmar a classe si les bad stories es reescriuen en format "As a..." (sembla que sí). La piràmide **no surt definida al PDF** — ve de la imatge de classe; comprovar si es pot avaluar.

## Enllaços relacionats
[[_Index_ES]] · [[02-SCRUM]] · [[Product Backlog]] · [[09-UserStoriesSpecs]] (spec-driven development)
