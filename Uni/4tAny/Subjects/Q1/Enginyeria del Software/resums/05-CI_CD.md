---
id: CI_CD
aliases:
  - CI/CD
tags:
  - assignatura/ES
  - tipus/teoria
---

# CI / CD

**Referència: Diapositives 1-28** (`PDFs/6-CI_CD.pdf` — Eloi Puertas) · Cicle sencer **"Continuous..."**: Design → DEV → Testing → Integration → Delivery/Deployment.
## Continuous Design

**Referència: Diapositiva 2**
- **Crear i modificar el disseny** d'un sistema **a mesura que es desenvolupa**; implica **TDD** (Test Driven Development) + **Refactoring**.
## Continuous Testing

**Referència: Diapositiva 3**
- Executar **tests automatitzats** com a part del procés àgil (**Self-Testing Code**) → **feedback ràpid i continu**. Valida **dúes** coses: **funcionals** (unit, API, integration, system testing) + **no funcionals** (static code analysis, security, performance).
## Estratègia de repositoris

**Referència: Diapositives 4-6** → [[Mono-repo i Multi-repo]]

| | **Mono-repo** | **Multi-repo** |
|---|---|---|
| Definició | **Tot** el projecte en **un** repo | **Un repo per servei o llibreria** |
| Filosofia | Afavoreix la **consistència** | Es concentra en el **decoupling** |
| Ideal per a | Refactoring, canvis grans | **Microserveis** |

- ➖ Mono: operacions **lentes** · ➖ Multi: dependències a **sincronitzar**, cultura **siloed** (codi duplicat), tests end-to-end **difícils**.
## Branching i integració de codi

**Referència: Diapositives 7-9** → [[Branching i mainline]]

> [!warning] *"Branching is easy, merging is harder."*

- **Source Branching**: copiar i registrar-hi **tots els canvis**; **branch per persona** per evitar conflicts · **Mainline**: branch **única i compartida** = **estat actual** del producte · **Healthy Branch**: a cada commit, **checks automàtics** (build + tests).
- **Feature Branching**: feina d'una feature a la **seva branch**, s'integra quan està **completa** · integrar **sovent** → més merges però **menys complexitat i risc**.

> [!note] **Healthy branch = la base de CI**
> CI només funciona si cada commit a la mainline és un **healthy commit**: el **build i els tests automàtics passen en un entorn net** (el del CI), no només a la màquina de qui l'ha escrit. Per això cal **required status checks** + **branch protection**, i cal **buildar el resultat del merge**: dos PRs verds per separat poden fallar combinats. «A mi em passa al portàtil» **no** és un healthy branch.

## Continuous Integration (CI)

**Referència: Diapositives 10-11** → [[CI]]
- Integrar a la mainline amb **healthy commit**, normalment **menys d'un dia** de treball, amb feature **parcialment construïda** (amagada amb **feature flags**) · la diferència amb feature branching **no és** si hi ha branch, sinó **quan s'integra** a la mainline.
- **CI "guanya"**: integració més freqüent, **conflicts abans**, **merges més petits**, encoratja **refactoring**, requereix **healthy branches** (= **self-testing code**) · **evidència científica** de millor **software delivery performance**.
## Workflows de branching

**Referència: Diapositives 12-16**
- PAS A PAS (del commit a CI): **tests locals** (tots els unit) → **compile in CI** a cada commit → **tests in CI** (unit, integration, static, performance) → **ready for deploy** (artefacte llest per CD). ⚠ El PDF només en dona els diagrames GitFlow/GitHub Workflow (vegeu Dubtes).
## Continuous Delivery / Deployment (CD)

**Referència: Diapositiva 17** → [[CD]]
- **Continuous Delivery**: el software check-inat a la línia "dev" **sempre es pot desplegar** · **Continuous Deployment**: desplegament **totalment automatitzat**.
- Exemple Azure: amb **required reviewers** a l'environment de production = **Delivery**; **sense aprovació** = **Deployment**.
## Estratègies de desplegament

**Referència: Diapositiva 18** → [[Estratègies de desplegament]]

> [!warning] Es confonen: Blue/green = **entorns** · Canary = **usuaris** · A/B = **versions** · Flags = **switch runtime** (sense redeploy).

- Un **stage de desplegament** abans del **release**, amb **entorn de testing realista**.
- **Blue/green**: **dos entorns idèntics**, un live; es desplega a l'**offline** i es canvia → l'original és **backup** per **tornar enrere**.
- **Canary Release**: a un **subconjunt d'usuaris** en entorn real **limitat**; èxit → **rollout**, no → **rollback**.
- **A/B testing**: **dues versions** per verificar **performance, usabilitat i reacció del mercat**.
- **Feature Flags**: **enable/disable en runtime**, per alguns o tots els usuaris.
## Millors pràctiques CI/CD

**Referència: Diapositiva 19**
- **Automate the build** + **make the build self-testing**.
- **Tothom integra a la baseline cada dia** · cada **merge** es builda · cada **bug-fix** amb un test.
- **Keep the build fast** · test en un **clon de production** · **fàcil obtenir** els deliverables · **tothom veu** el resultat de l'últim build · **implementar CD primer**, després **progressive delivery** (feature flags).
## Serveis cloud per a CI/CD

| Model | Què és | Exemples |
|---|---|---|
| **SaaS** | Web application | — |
| **PaaS** | Web app per **deployment** | Heroku (dyn) · **Netlify**, Vercel (static) |
| **IaaS** | Web app per **infra management** | **AWS, Azure, GCloud, DigitalOcean** |

**Referència: Diapositives 20-21** · CI: **GitHub Actions** / CD: **Azure**.
## GitHub Actions

**Referència: Diapositives 22-28** → [[GitHub Actions]]

> [!quote] **push/PR → CI (lint, build, test) → merge to main → Docker image (SHA) → registry → staging (slot) → optional approval → production**

- **Workflow** (YAML a `.github/workflows/`) · **event** (disparador) · **job** (steps en un **runner**; paral·lel per defecte, seqüencial amb `needs`) · **action** (step reutilitzable) — plataforma CI/CD **integrada a GitHub**.
- CI: **status check required** amb **branch protection** = **healthy branch** · `strategy.matrix` = versions en **paral·lel** · `cache: npm` = build ràpid.
- CD a Azure: **dockerize** → **registry** (`*.azurecr.io` / `ghcr.io`) → **App Service**; autenticació **OIDC** (recomanada); tag **`github.sha`** = immutable → **rollback trivial**.
- Tauler: **GitHub Projects** amb automatitzacions **sense YAML**; fluxos personalitzats amb **Actions + Projects GraphQL API** (`actions/add-to-project`).
## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **Continuous Design** | Disseny mentre es desenvolupa | Implica **TDD + Refactoring** |
| **Continuous Testing** | Tests automatitzats (self-testing code) | Funcionals **+ no funcionals** |
| **Mono vs Multi repo** | Consistència vs decoupling | Mono = refactoring · Multi = microserveis |
| **Healthy Branch** | Commit amb **checks automàtics** | *"Branching is easy, merging is harder"* |
| **CI** | Integrar a la mainline **< 1 dia** | La diferència és **quan**, no si hi ha branch |
| **CD** | Delivery = **sempre desplegable** · Deployment = **automàtic** | Aprovació = Delivery · Sense = Deployment |
| **Estratègies** | Blue/green · Canary · A/B · Flags | Entorns / usuaris / versions / switch |
| **GitHub Actions** | Workflow · Event · Job · Action | YAML a `.github/workflows/` |
## Dubtes / a revisar

- **GitFlow vs GitHub Workflow**: el PDF només en dona els **diagrames** sense text — repassar a classe o mirar la font (martinfowler.com).
- "meta: A tool for managing multi-project" — nota solta a la pàgina de Multi-Repo, **no es defineix**.
- La taula **Feature Branching vs CI** (→ [[CI]]) té files CI **sense contrapartida** — sembla intencionat (CI "guanya"), confirmar.

## Enllaços relacionats

- [[10-AgentsTeamsCI]] — agents que executen tasques al pipeline de CI
- [[11-LifeCycleAgents]] — agents al llarg del cicle de vida del software
- [[08-Codereview]] — revisió de codi abans d'integrar a la mainline
- [[Mono-repo i Multi-repo]] — estratègia de repositoris on viu la integració
- [[02-SCRUM]] · [[04-KANBAN]] — marcs àgils on s'insereix el CI/CD
- [[_Index_ES]] — índex de l'assignatura
