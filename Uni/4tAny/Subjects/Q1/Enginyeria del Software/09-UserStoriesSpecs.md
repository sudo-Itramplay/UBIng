---
id: UserStoriesSpecs
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---
# From User Stories to Specs (Spec-Driven Development)

**Referència: Diapositives 1-11** (`PDFs/From-user-stories-to-specs.pdf` — continuació de [[03-UserStories]]: la story val per a **persones que poden preguntar**; un **coding agent** no pot → cal una **spec** que llegeixi i compleixi. **Què ha d'endevinar l'agent**: language/framework/project structure · endpoint, method i response format · data model i status values · error cases més enllà dels exemples · what is out of scope · how to prove that it works.
## Story vs spec — **Referència: Diapositiva 3**
| Aspecte | User story + AC | Spec per a un coding agent |
|---|---|---|
| **Reader** | Un equip que **pot preguntar** | Un agent que **no pot preguntar → endevina** |
| **Purpose** | Iniciar la **conversa** sobre valor | **Source of truth** a partir de la qual es construeix el codi |
| **Detail** | Intent + alguns exemples | **Behaviour, edge cases, errors i constraints** |
| **Context** | **Implícit**: l'equip coneix el codi | **Explícit**: stack, conventions i fitxers a tocar |
| **Verification** | Una persona ho revisa | **Cada requisit té un ID i un test** |
## Workflow spec-driven — **Referència: Diapositiva 4**
**Fonts**: GitHub Spec Kit (open-source **Sept 2025**) · Kiro. Equivalents per fase entre parèntesis.
- **01 Specify** — què i per què: journeys, requirements, AC (`specify` / `requirements.md`)
- **02 Plan** — com: stack, arquitectura, data model, API contracts (`plan` / `design.md`)
- **03 Tasks** — unitats **petites, ordenades, testables**, lligades a un requisit (`tasks` / `tasks.md`)
- **04 Implement** — l'agent codifica task per task; els **tests** mostren si la spec es compleix (**human review at each step**)

> [!quote]
> A human approves each stage before the agent moves on.

## La mateixa story escrita com a spec — **Referència: Diapositiva 5**
La spec afegeix **IDs, API exacta, error cases, context, scope i una comanda de test**:
> [!quote]
> SPEC · Cancel a reservation — Context: Python 3.12, FastAPI, SQLAlchemy; see app/routers/reservations.py
> REQ-01 WHEN a diner sends DELETE /reservations/{id} for their own CONFIRMED reservation at least 2 hours before start, the API SHALL set status=CANCELLED and return 200.
> REQ-02 IF start is less than 2 hours away, the API SHALL return 409 and change nothing.
> REQ-03 IF the reservation is not the diner's, the API SHALL return 404.
> Out of scope: refunds, e-mail notifications · Verify: pytest tests/test_cancel.py
## Six steps from story to spec — **Referència: Diapositiva 6**
- **1 Question the story** — llista cada decisió que la story deixa oberta · **2 Model the domain** — entitats, estats i regles, com a diagrama **o codi**
- **3 Write the behaviour** — un **requisit testable per cas**, errors inclosos · **4 Add the context** — stack, conventions, fitxers a seguir, límits
- **5 Set scope and checks** — què queda fora + la **comanda que ho prova** · **6 Review the spec** — una **persona** revisa **abans de generar cap codi**
## Step 1 — sis preguntes de tota story — **Referència: Diapositiva 7**
| Pregunta | Resposta (story de cancel·lació) |
|---|---|
| **Who can do it?** | Només el diner propietari de la reserva |
| **Which states exist?** | CONFIRMED i CANCELLED |
| **What is the happy path?** | Cancel·lar ≥ 2 h abans de l'inici |
| **What can go wrong?** | Too late (409) · not the owner (404) · unknown id (404) |
| **What is out of scope?** | Refunds i e-mail notifications |
| **How do we verify it?** | Un test pytest per requisit |

> [!quote]
> Cannot answer one? Ask the product owner. Do not let the agent guess.
## Step 2 — modela amb notació que ja coneixes — **Referència: Diapositiva 8**
State model `CONFIRMED → CANCELLED` · entitat `Reservation: id, diner_id, start_at, status`. El model pot ser **codi dins la spec**:
> [!quote]
> class Status(str, Enum): CONFIRMED = "CONFIRMED"; CANCELLED = "CANCELLED"
> class CancelResult(BaseModel): id: int; status: Status
> def cancel(res_id: int, diner: Diner) → CancelResult:
>   """Pre: reservation owned by diner, status CONFIRMED
>   Post: status is CANCELLED, nothing else changes
>   Raises: NotFound (404), TooLate (409)"""

> [!tip] Code is the most precise language a developer already speaks: use it inside the spec.
## Step 3 — patrons EARS: un requisit per behaviour — **Referència: Diapositiva 9**
EARS: Mavin et al., Rolls-Royce, IEEE RE'09.

| Pattern                | Template                                               | Exemple cancel·lació                                                                |
| ---------------------- | ------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| **Event-driven**       | WHEN \<trigger\>, the \<system\> SHALL \<response\>    | WHEN a diner cancels a CONFIRMED reservation, the API SHALL set status to CANCELLED |
| **Unwanted behaviour** | IF \<trigger\>, THEN the \<system\> SHALL \<response\> | IF the start is less than 2 hours away, THEN the API SHALL return 409               |
| **State-driven**       | WHILE \<state\>, the \<system\> SHALL \<response\>     | WHILE a reservation is CANCELLED, the API SHALL reject any change to it             |
| **Optional feature**   | WHERE \<feature\>, the \<system\> SHALL \<response\>   | WHERE waiting lists are enabled, the API SHALL offer the table to the next diner    |
| **Ubiquitous**         | The \<system\> SHALL \<response\>                      | The API SHALL log every cancellation with the diner id                              |

## Steps 4-6 — context, scope i revisió — **Referència: Diapositives 10-11**
El que ja saps serveix: design patterns (repository, service layer, strategy) · UML i diagrames · contracts (**pre/postcondicions, OpenAPI, typed models**) · TDD/BDD (**Given/When/Then** com a check de cada requisit) · DDD (vocabulari compartit spec↔codi) · C4 i decision records.
> [!note] Checklist de revisió (Step 6, **abans que l'agent executi**): **Unambiguous** · **Testable** · **Complete** · **Consistent** · **Scoped** · **Traceable**
> Dos devs en construirien coses diferents? Test o comanda per requisit? Errors, buits i permisos? Cap contradicció? Diu què NO es construeix? Cada requisit: ID + task + test?

> [!tip] A Spec Kit, `clarify` pregunta pels forats de la spec i `analyze` comprova la consistència spec ↔ plan ↔ tasks.
## FITXA de repàs
| Element | Què és | Regla clau |
|---|---|---|
| **Story vs spec** | Conversa vs source of truth | L'agent **endevina**: tot explícit |
| **Workflow** | Specify → Plan → Tasks → Implement | **Aprovació humana** a cada fase |
| **6 steps** | Question → Model → Behaviour → Context → Scope → Review | Revisió per persona **abans de codi** |
| **EARS** | WHEN / IF / WHILE / WHERE / SHALL | Un **requisit testable per behaviour** |
| **Checklist** | Unambiguous · Testable · Complete · Consistent · Scoped · Traceable | Cada requisit: **ID + task + test** |
## Dubtes / a revisar
- Els exemples EARS porten el peu *"Example requirements are illustrative"*: il·lustratius, no són els REQ-01/02/03 (el 404 no hi surt com a patró).
- Steps 4 i 5 no tenen diapositives pròpies (la 10 és "background"); comprovar-ne l'abast a classe.
## Enllaços relacionats
[[03-UserStories]] · [[User Story]] · [[INVEST]] · [[Three C's]] · [[Piràmide de requisits]] · [[Product Backlog]] · [[Definition of Done]] · [[_Index_ES]]
