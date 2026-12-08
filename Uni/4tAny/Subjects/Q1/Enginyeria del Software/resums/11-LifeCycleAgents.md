---
id: LifeCycleAgents
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---
# Life Cycle in the Age of Agents

**Referència: Diapositives 1-13** (`PDFs/The Software Life Cycle in the Age of Agents.pdf` — darrera sessió: repàs de tot el curs + què canvien els agents + observabilitat)

## Recap: tot el curs és una fase del cicle

8 fases, **7 practicades** al curs; la 8a és on **tanca el bucle**:

| # | Fase | Què hi vam fer | # | Fase | Què hi vam fer |
|---|---|---|---|---|---|
| 01 | **Requirements** | [[User Story]], acceptance criteria | 05 | **Verification** | Code review, QA agent, tests |
| 02 | **Planning** | [[04-KANBAN]], [[Sprint]] planning, estimació amb AI | 06 | **Integration** | [[CI]], branches, required checks |
| 03 | **Specification** | Spec-driven dev, specs llegibles per un agent | 07 | **Delivery** | [[CD]], [[GitHub Actions]], deploy guardrails |
| 04 | **Implementation** | Coding agents, AGENTS.md, worktrees | 08 | **Operate and observe** | Què passa **després** del deploy — avui |

**Referència: Diapositives 1-2**

## Evolució: 50 anys de cicles

Les **fases es mantenen**; el que canvia és **quant dura un bucle i d'on ve el feedback**:

- **1970 · Waterfall** — una passada, feedback al final; el propi Royce la va veure arriscada i demanà iterar.
- **1986-88 · Spiral** (Boehm) — iterar i deixar que el **risc** decideixi el següent pas.
- **2001 · Agile** — iteracions curtes, software funcionant, feedback del client cada sprint.
- **2009 · DevOps** — Dev i Ops en **un** equip, continuous delivery, feedback de **producció**.
- **2025→ · Agentic** — agents executen bucles **dins del bucle**, en minuts; humans especifiquen, verifiquen, decideixen.

**Referència: Diapositives 3-4**

## Què canvien els agents

**Quan el codi és barat, el coll d'ampolla es mou**: abans del codi (**specify**: escriure-ho perquè un agent no ho malinterpreti → la habilitat escassa ara), el codi mateix (minuts, variants barates → ja no on s'encalla un projecte), després del codi (**verify**: més codi a revisar). Faros AI (jul 2025, 10.000+ devs): **+98%** PRs fusions a equips d'alta adopció, **+91%** temps de review. **Bucles dins de bucles**, cada un amb el seu senyal: **Sprint** (setmanes; review, usuaris, producció) · **CI** (minuts; required checks) · **Agent** (segons; *read → act → observe → decide*; senyal: tests, output d'eines, errors). Bucles més ràpids → **millors senyals**: més canvis/dia = més opcions de trencar-ho i menys temps humà per notar-ho a mà.

> [!quote] Each loop is only as good as what it observes
> "An agent with no tests to run cannot tell it broke something. A CI with no checks lets anything through. A team with no production signals finds out from its users."

**Agents a cada fase; la decisió és humana**:

| Fase | L'agent | L'humà manté |
|---|---|---|
| Requirements | Redacta stories, pregunta dubtes | Decideix el **valor** (product owner) |
| Specification | Story → spec amb IDs de requisit | Propietari de la spec, la rellegeix |
| Implementation | Codi i tests, en worktrees paral·lels | Posa les **guardrails**, llegeix el diff |
| Verification | QA agent revisa el PR i marca problemes | **Aprova el merge** (CODEOWNERS) |
| Operations | Investiga incidents amb logs/mètriques/traces | Decideix l'arranjament, té l'incident |

> [!quote] Take-away (diapo 12)
> "Agents propose; people decide and answer for it. In every phase, including operations."

Exemple: AWS DevOps Agent (GA 31 març 2026) investiga incidents amb telemetria.

**Referència: Diapositives 5-7 i 12**

## Observabilitat

**Monitoring** = *known unknowns*: dashboards i alertes per a preguntes que ja havies predit (CPU alta, web en peu?). **Observability** = *unknown unknowns*: entendre problemes complexos **analitzant el comportament** del sistema. Distingida per Charity Majors (2020). Les 3 fonts, recollides amb **OpenTelemetry** (OTLP): **Logs** (esdeveniments amb context — què ha passat) · **Metrics** (xifres en el temps — quant, quin ritme, quant falla) · **Traces** (una petició pas a pas entre serveis — on van el temps i els errors).

**Per què ara**: 1) agents **escriuen** el codi → *provenance* (quin agent, quina spec, quin PR); 2) agents **corren al producte** → *non-determinism* (un LLM respon diferent al mateix input; tests no cobreixen tot → mesurar a producció: tool calls, tokens, cost, latència, qualitat); 3) agents **operen el sistema** → la telemetria és el **seu input**: mala telemetria = agent cec, com un humà cec.

Una **trace d'agent** = spans (`invoke_agent` → `chat plan` → `execute_tool` → `chat answer`), cada un amb durada, tokens i errors. Atributs GenAI d'OpenTelemetry: `gen_ai.agent.name`, `gen_ai.tool.name`, `gen_ai.usage.input_tokens`, `error.type`... (encara en Development; repo propi des de juny 2026). **També s'observa l'agent que escriu el codi**: p. ex. Claude Code exporta mètriques i esdeveniments (`CLAUDE_CODE_ENABLE_TELEMETRY=1`, desactivat per defecte); al repo: IDs de requisit a specs/tests/commits/PRs, trailer `Co-authored-by`, CI logs i trail de review.

> [!quote] Observability closes the loop · Provenance
> "Observability closes the loop: what production shows becomes the next spec."
> "If you cannot tell which agent changed what, from which spec, you cannot debug it."

**Referència: Diapositives 8-11**

## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **Cicle (8 fases)** | Requirements → ... → Operate and observe | 7 practicades; la 8a tanca el bucle |
| **Evolució** | Waterfall → Spiral → Agile → DevOps → Agentic | Canvia **durada del bucle** + **font del feedback** |
| **Coll d'ampolla** | Amb codi barat | Es mou a **specify** i **verify** |
| **3 bucles** | Sprint (setmanes) · CI (minuts) · Agent (segons) | Cadascun val el que **observa** |
| **Agent vs humà** | L'agent fa; l'humà decideix | Merge, valor, incidents: **decisió humana** |
| **Monitoring vs Observability** | Predites vs analitzar el **comportament** | Logs/Metrics/Traces amb **OpenTelemetry** |
| **Provenance** | Quin agent, quina spec, quin PR | Sense això **no es debuga** |

## Dubtes / a revisar

- Diapositiva 4 (DevOps loop, "Production feeds the next plan") és pràcticament tota imatge: no se n'ha extret el detall.
- La portada anuncia **Part 2 · Time management** + "Two activities" que no surten a aquest PDF (Part 1): demanar a classe (relacionat amb «Time Management» de Puertas, citat a Sources).
- Trace d'exemple: la llista "each span carries" pot no ser completa — comprovar tots els atributs GenAI.

## Enllaços relacionats

[[_Index_ES]] · [[Intro]] · [[05-CI_CD]] · [[User Story]] · [[Sprint]] · [[CI]] · [[CD]] · [[GitHub Actions]] · [[04-KANBAN]] · [[Branching i mainline]]
