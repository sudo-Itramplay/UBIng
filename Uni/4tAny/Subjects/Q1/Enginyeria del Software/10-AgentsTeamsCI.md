---
id: AgentsTeamsCI
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---

# Agents, Teams and CI

**Referència: Diapositives 1-19** (`PDFs/Agents-teams-and-ci.pdf` — transcrit de les diapositives, deck només d'imatges · AI-assisted development · Part 2 — "From one coding agent to a team of agents, with a human in the loop")

Un **coding agent** és un **model en un loop** de 4 passes: **Read** (entra context: spec, fitxer de regles, codi que obre) → **Act** (el model tria una tool call: editar fitxer, run comanda, git) → **Observe** (torna el resultat: test output, error, diff) → **Decide** (girar de nou o aturar perquè la **verify command** passa).
> [!warning] **Workflow** = el codi decideix els passos, el model els omple · **Agent** = el model decideix els passos i quines tools usar. (Anthropic, *Building effective agents*)

**Referència: Diapositives 1-2**
## Cinc parts defineixen un agent
- **Rules** — *Who is it and what must it always do?* → `AGENTS.md`
- **Tools** — *What can it touch?* → editor, shell, git, test runner
- **Permissions** — *What may it do without asking?* → settings: allow, ask, deny
- **Context** — *What does it know right now?* → la spec i els fitxers que obre
- **Done** — *How does it know it is finished?* → **verify command** a la spec
- **AGENTS.md**: README per a agents, plain Markdown sense camps obligatoris · **nearest file wins** · Claude Code llegeix `CLAUDE.md`, on deixes una línia `@AGENTS.md`.
- **Subagent = fitxer de rol** (ex. `.claude/agents/coder.md`, frontmatter `name` / `description` / `tools:` / `model:`): **context propi** (comença fresc, no veu el teu xat), **tools limitades**, cos = **system prompt**.
> [!quote] The spec is the task. These five parts are the job description.

**Referència: Diapositives 3-5**
## Cinc patrons per combinar agents
- **Prompt chaining** — seqüència fixa de passos → specify, plan, tasks, implement
- **Routing** — enviar input a un especialista → cada task al coder correcte
- **Parallelization** — parts independents alhora → un coder per membre
- **Orchestrator-workers** — un lead divideix i fusiona → organizer + coders
- **Evaluator-optimizer** — un escriu, un critica → coder + QA agent
> [!tip] Start with the **simplest pattern that works**. Add agents only when they help.

**Referència: Diapositives 6-9**
**Parallelization**: un agent per membre (Cancel · My list · Availability · Waitlist), cada agent amb **una spec, una branch, una carpeta** → *four pull requests, one CI, one human review queue*. **Aillament** amb **git worktree** (un repo, sense clones extra; HEAD i index propis; **una branch cada un** — git refusa una branch ja checkeada en un altre lloc): `git worktree add ../wt-cancel -b feat/cancel` → `cd ../wt-cancel` → post-merge `git worktree remove ../wt-cancel`. **Ownership**: cada spec només escriu als seus fitxers (Member 1 → `cancel` → `app/features/cancel.py` + `tests/test_cancel.py`); el codi **shared** (`app/models.py`, `app/db.py`, `app/main.py`) té **un owner humà**, i el seu canvi va en un **PR propi, fusionat primer**.
## Del PR de l'agent al merge (CI amb humà al loop)
1. **Open PR**: l'agent puja la branch; el membre omple la plantilla.
2. **CI checks**: lint, tests, cada **REQ id té un test**.
3. **QA agent**: llegeix spec + diff, comenta cada REQ.
4. **Human review**: **una persona aprova o demana canvis**.
5. **Merge**: només quan tots els checks passen i la review és feta.
> [!quote] The agent proposes. CI and the QA agent filter. A person decides.

**Referència: Diapositives 10-11** → [[CI]] · [[05-CI_CD]] — CI a cada branch: **1 `ci.yml`** (on `pull_request`: lint, tests, cobertura REQ — **required**) · **2 `agent-review.yml`** (QA agent comenta per REQ — **advisory only**) · **3 Code owner** (aprova via `CODEOWNERS`) · **4 Merge** (**checks green, approved, branch up to date**). Branch endarrerida: **update from main, then CI runs again**.
## Gates: què comprova la màquina i què decideix un humà
- **Màquina**: *lint and tests pass* → **CI** (objective) · *every REQ id has a test* → **CI script** (traceability) · *diff matches spec and scope* → **QA agent** (second reading) · *specs and CI files untouched* → **CODEOWNERS** (rules of the game).
- **Humà**: *does it solve the right problem?* → **intent** · *merge and accept the risk* → **accountability**.
> [!quote] Automate whatever is checkable. Keep people for judgment and responsibility.

**Referència: Diapositives 12-13** — Branch principal: **require a pull request** + **require status checks to pass** + **require review from Code Owners**. `.github/CODEOWNERS` (# **last matching line wins**): `* @org/team-leads` · `/specs/ @org/product-owners` · `/.github/`, `/.claude/`, `/AGENTS.md @org/team-leads`.
> [!warning] Instructions are advice. **Branch rules and owners are enforcement.**
## Altres agents
- **QA agent** (patró *evaluator-optimizer*): input = spec + diff del PR + resultats CI (**res del xat del coder**); output = **un verdict per REQ id** (met / not met / untested) + riscos i out-of-scope; límit: només **read i run tests** — no edita, no aprova, no fa merge (`tools: Read, Glob, Grep, Bash · no Edit, no Write`).
- **Organizer agent** (patró *orchestrator-workers*): **breaks down** (spec → tasques ordenades per REQ ids), **assigns** (quin agent de membre pren cada task, per la taula d'ownership), **tracks** (feature list i progress file al dia des dels PRs), **warns** (PRs que toquen els mateixos fitxers o un contracte compartit). **Proposa; humans aproven. No escriu codi de producte ni fa merge.**

**Referència: Diapositives 14-15**
## El harness i els guardrails
**Harness = tot el que envolta el model**: loop and context (compacta quan s'omple — capability) · tools (capability) · **instructions** (system prompt, `AGENTS.md`, role files — **soft guardrail**) · **permissions, hooks** (allow/ask/block; scripts a punts fixos — guardrail) · memory files (feature list, progress, git history — capability) · **CI and people** (*the outer loop: checks, review and merge* — guardrail).
> [!note] **4 controls en fitxers**: **Instructions** (*soft*, consell cada sessió) · **Permissions** (*hard*, allow/ask/**deny** una tool call — *deny wins*) · **Hooks** (*hard*, scripts a punts fixos — **exit 2 blocks**) · **Budgets** (*hard*, cap de turns, temps i cost — max-turns i timeout a CI).
> [!quote] Rules shape what the agent tries. Settings and hooks enforce.

**Referència: Diapositives 16-17**
## Memòria fora del context (feina llarga)
- **Fallades en runs llargs → harness fix**: *tries to build everything at once* → feature list, one feature per session · *declares the project done too early* → features stay failing until verified · *leaves half-done, undocumented work* → progress file and descriptive commits · *marks features passing untested* → end-to-end test before flipping the flag · *wastes time starting the app* → documented start command or init script.
> [!tip] La memòria viu en **fitxers**, no al context: `progress/features.json` → `{ "id": "cancel", "passes": false }` · `progress/progress.md` → `Done: REQ-01. Next: REQ-02.`
> [!note] Abans del primer PR d'agent: **spec** (cada requiriment té ID i test?) · **agent** (`AGENTS.md` i role files commited?) · **isolation** (un worktree i branch per agent?) · **gates** (CI, `CODEOWNERS` i branch rules activats?) · **people** (un humà **anomenat** revisa cada PR?) · **memory** (progress file actualitzat cada sessió?). Run the whole loop once with a tiny feature before the team scales up.

**Referència: Diapositives 17-19**
## FITXA de repàs
| Element | Què és | Regla clau |
|---|---|---|
| **Agent vs Workflow** | Model en loop (Read→Act→Observe→Decide) | L'agent decideix passos i tools; el workflow els fixa |
| **5 parts** | Rules, Tools, Permissions, Context, Done | *The spec is the task*; Done = **verify command** |
| **AGENTS.md** | README per a agents, Markdown lliure | *Nearest file wins*; `CLAUDE.md` → `@AGENTS.md` |
| **Subagent** | Fitxer de rol | Context propi + tools limitades + system prompt |
| **5 patrons** | Chaining · Routing · Parallelization · Orchestrator-workers · Evaluator-optimizer | El **més simple** que funcioni |
| **Worktree** | Carpeta + branch pròpies per agent, un sol repo | Git refusa una branch ja checkeada |
| **Ownership** | Cada spec escriu només als seus fitxers | Shared: PR propi d'un owner humà, **fusionat primer** |
| **Gates** | CI (objective) · QA agent (2a lectura) · Humà (intent + merge) | *Automate what is checkable; people for judgment* |
| **CODEOWNERS** | Qui revisa cada path | *Last matching line wins*; rules = **enforcement** |
| **Harness** | Tot el que envolta el model | Guardrails limiten/comproven; CI + gent = **outer loop** |
| **Memory** | Feature list + progress file fora del context | Features **failing until verified**; E2E abans del flag |
## Dubtes / a revisar
- Diapositiva 11: nomena un "companion repository" (`ci.yml`, `agent-review.yml`, `setup_branch_protection.sh`) — revisar el repo real a classe.
- `@org/team-leads` / `@org/product-owners` del CODEOWNERS són **placeholders** (peu de diapositiva 13), no noms canònics.
## Enllaços relacionats
[[CI]] · [[05-CI_CD]] · [[GitHub Actions]] · [[Branching i mainline]] · [[Definition of Done]] · [[User Story]] · [[_Index_ES]]
