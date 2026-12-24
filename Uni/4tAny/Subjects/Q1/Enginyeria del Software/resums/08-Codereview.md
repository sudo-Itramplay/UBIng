---
id: Codereview
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---

# Code Quality Assessment Techniques

**Referència: Diapositives 1-24** (`PDFs/8-Codereview.pdf` — Eloi Puertas)

**Nivells d'anàlisi** (diapo 2): **Unit** (un programa/subrutina **aïllat**, sense context) · **Technology** (interaccions **entre** unitats) · **System** (entre unitats **sense limitar** tecnologia ni llenguatge) · **Mission/Business** (la capa de **negoci**).

## Static Code Review: dos camins (diapos 4-7)

Revisió **sense executar** el codi, de dues maneres: **Code Review** (AKA **Peer Review**) → **per humans** · **Static Code Analysis** → **per eines QA automàtiques** (ex. **lint**, o mètodes formals que **demostren matemàticament** propietats).

> [!quote] "One or several people check a program mainly by viewing and reading parts of its source code, without executing it. The reviewers are not the code's authors."
> Clau: **llegir sense executar** + **els revisors NO són els autors**.

> [!warning] Parells que es confonen
> - **Code Review** = humans llegeixen · **Static Analysis** = eina automàtica · **Static** = sense executar · **Dynamic** = **mentre s'executa** (coverage, valgrind, pentesting, races/deadlocks, profiling).

**Objectius del review** (diapo 6): millor **qualitat interna** · trobar **defects** · **transferència de coneixement** · **responsabilitat mútua** · millors solucions · complir **directrius QA** (a alguns contextos el revisor és **obligatori**).

## Taula de tècniques QA (diapos 9, 22)

| Tècnica | QUI | COM | WHEN |
|---|---|---|---|
| **Self Check** | Autor | Debugs, asserts | Quan desenvolupa |
| **Testing** | Autor | Unit tests | Quan desenvolupa |
| **Pair Programming** | Dos devs | Un escriu, l'altre revisa | Quan desenvolupa, canviant rols |
| **Code Review** | **No l'autor** | Llegint el codi | Fase de review, **després** de desenvolupar |
| **Static Analysis** | Procés automàtic | Eina QA | **Abans** d'integrar a la [[CI]]/[[CD]] |
| **Dynamic Analysis** | **Equip QA** | Eines QA | **Després** d'integrar a la CI/CD |

> [!tip] Static → **abans** d'integrar (CI) · dynamic → **després** (QA team). Coverage ≠ qualitat: un test **sense asserts** pot donar 100%. **Mutation testing** canvia el codi (`a >` → `>=`); si cap test falla, el mutant **sobreviu** → es mesura per **mutants morts**, no per cobertura.
> Files noves (diapo 22): **Self-review** (autor llegeix **tot el diff**, abans del PR) · **AI assistant** (prompts, mentre escriu) · **AI review bot** (advisory, en obrir el PR) · **Mutation testing** (eina + persona, cada nit).

> [!note] Definicions curtes (per memoritzar)
> - **Static analysis**: anàlisi **sense executar** el codi, feta per una **eina** (lint, mètodes formals que demostren propietats). S'executa **abans** d'integrar a CI.
> - **Dynamic analysis**: anàlisi **mentre el codi s'executa** (coverage, valgrind, profiling, race conditions/deadlocks). S'executa **després** d'integrar, equip QA.
> - **Mutation testing**: tècnica per mesurar la **qualitat dels tests**, no la cobertura. Es modifica el codi font (`a > b` → `a >= b`); si cap test falla, el mutant **sobreviu** → el test és feble. Es mesura per **mutants morts**. Eines: PIT (Java), Stryker (JS/.NET), mutmut (Python).

## Quadrants i proves no funcionals (diapos 10-11)
|     |     |
| --- | --- |
|     |     |

- **4 quadrants** (Marick, Crispin/Gregory): Q1 tech·guia (unit, cada commit) · Q2 business·guia (acceptació, BDD) · Q3 business·critica (exploratori, UAT, humà) · Q4 tech·critica (rendiment, seguretat, **amb eines**). No és una única piràmide.
- **No funcionals**: cada característica té el seu test — performance (**k6**, JMeter) · security (**SAST/DAST**, CodeQL, OWASP ZAP) · interacció (axe, Lighthouse) · compatibilitat (Playwright) · fiabilitat (chaos) · mantenibilitat (**SonarQube**, linters).

## Quins tests, quan (pipeline) + branching (diapos 13-16)
| Moment | Què s'hi executa | Pressupost |
|---|---|---|
| **Commit/PR** | Lint, unit, SAST, secrets, deps | ~**10 min** |
| **Merge a main** | Integració, contractes, smoke | Minuts |
| **Cada nit** | Load, mutation, DAST, browsers | Hores |
| **Pre-release** | Endurance, seguretat completa, UAT | Dies |
| **Producció** | Monitoring, canary, flags, chaos | Continu |

> [!quote] "Rule: the later the stage, the more expensive the test and the less often it runs. A slow test on the PR breaks Fowler's Healthy Branch."

- Regles de branca que fan QA pràctica: **required approval**, **required checks**, **CODEOWNERS**, **merge queue**, **resolved comments** → detall a [[Branching i mainline]] i [[05-CI_CD]].

## QA en l'era de la IA (diapos 17-21)

- **Problema**: es genera més codi del que es pot llegir → menys comprensió, **dependències inventades** (~20%, *slopsquatting*), tests **tautològics** amb 100% coverage. El review humà és el **coll d'ampolla**.
- **Famílies d'eines** (cap substitueix les anteriors): assistents (Copilot) · **PR review bots** (advisory, **no bloquegen**) · seguretat amb IA (proposen, una persona verifica) · test generation + mutation testing.
- **Riscos nous**: no-determinisme, falsos positius/soroll, **falsa seguretat** ("la IA ja ho ha mirat"), **prompt injection** al diff, fuita de dades.
- **7 bones pràctiques**: self-review + tests · PRs petits · **CI determinista** · bot advisory · **revisor humà independent** · regles a main · progressive rollout.

## Remarca final: indecidibilitat (diapos 23-24)

> [!quote] "Finding all possible run-time errors in an arbitrary program (or more generally any kind of violation of a specification on the final result of a program) is undecidable: there is no mechanical method that can always answer truthfully whether an arbitrary program may or may not exhibit runtime errors." — Church, Gödel and Turing (1936)
> → Cap mètode mecànic (ni tests, ni anàlisi estàtica, **ni un LLM**) pot dir sempre si un programa fa el que toca: la IA **afegeix una capa més**, no substitueix les altres.

## FITXA de repàs

| Concepte | Idea clau |
|---|---|
| **Code Review** | Humans llegeixen el codi **sense executar-lo**; revisor ≠ autor |
| **Static Analysis** | Eina automàtica sense executar (lint, mètodes formals); **abans** d'integrar |
| **Dynamic Analysis** | Eina mentre s'executa (coverage, valgrind, profiling); **després**, equip QA |
| **Pair Programming** | Dos devs, rols que s'alternen; review **continu** mentre s'escriu |
| **Pipeline** | Com més tard l'etapa, més car el test i menys sovint s'executa |
| **Mutation testing** | Mutant que **sobreviu** = test dèbil; mesura qualitat, no cobertura |
| **AI review bot** | **Advisory**, no bloqueja; bloquegen els tests deterministes |
| **Indecidibilitat** | Cap mètode mecànic garanteix detectar tots els errors d'execució |

## Dubtes / a revisar

- Diapositives **12** (web app testing) i **16** (branching + pipeline DevSecOps): gairebé tot imatge — comprovar-les al PDF. La taula actualitzada (diapo 22) marca files "shaded" indistingibles del text extret: confirmar quines són les noves.

## Enllaços relacionats

- [[05-CI_CD]] · [[CI]] · [[CD]] · [[GitHub Actions]] · [[Branching i mainline]] · [[Definition of Done]] · [[_Index_ES]]

