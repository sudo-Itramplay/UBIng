---
id: Registre-Examen
assignatura: ES
tags:
  - assignatura/ES
  - tipus/parcial
aliases:
  - Registre estudi ES
  - Progrés examen ES
---

# Registre d'estudi — Examen ES (15/12/2026)

> [!info] Com funciona
> Després de cada resposta meva (encert / mig / fallada) actualitzo aquest fitxer: la taula d'estat per tema, el registre de preguntes i els **patrons d'error**. L'objectiu no és la nota sinó veure **què fallen més** i repassar-ho primer.
>
> **Font de veritat: els PDFs de `PDFs/`** (no els resums, que són síntesis derivades).
>
> Estats: 🟢 domina · 🟡 fluix (sap la idea, falla el detall) · 🔴 no ho sap · ⬜ sense provar

## Estat per tema

| Tema | Nota | Preguntes | Última | Què cal repassar |
|---|---|---|---|---|
| Agile (manifest, waterfall, prototip) | 🟢 | 1 | 14/12 | bé; matisar quan waterfall és adequat (requisits estables, baixa incertesa) |
| Scrum (rols, artefactes, events) | 🟡 | 1 | 14/12 | Product Backlog vs Sprint Backlog; rols PO/SM/Team; Review vs Retrospective; durada mai s'allarga |
| User Stories (INVEST, 3 C's, piràmide) | 🟡 | 1 | 14/12 | tipus d'item del backlog vs format de story; reescriure stories dolentes |
| Kanban (WIP, pull, cues, polítiques) | 🟢 | 2 | 14/12 | consolidat; repassar expedite lane vs swap |
| CI/CD (CI, healthy branch, delivery vs deployment) | 🟡 | 4 | 14/12 | Delivery = sempre desplegable + aprovació humana; Deployment = automàtic sense aprovació. Healthy branch = build + tests a cada commit |
| Branching (GitFlow / GitHub Flow / trunk-based) | 🟢 | 2 | 14/12 | consolidat; vocabulari «tallar una release» = crear la branca |
| Desplegament (blue/green, canary, A/B, flags) | 🟡 | 1 | 14/12 | rollback trivial vs fix-forward; hotfix des de la tag; test reproductor |
| Planning (story points, poker, ROI, velocity) | 🟢 | 1 | 14/12 | ROI perfecte; burndown = queda (no gastat); repassar velocity i planning poker |
| Code Review (static/dynamic, QA, pipeline) | 🟡 | 2 | 14/12 | Mutation testing: es canvia el **codi**, no els tests; revisor ≠ autor; pair ≠ review |
| Specs / EARS | ⬜ | 2 | 14/12 | **fora d'abast** (decisió del 14/12); apunt mínim a `Resum-Specs-EARS` |
| Agents + CI (harness, gates, worktrees) | ⬜ | 0 | — | — |
| Life cycle / observabilitat | ⬜ | 0 | — | — |
| Time Management (8 tècniques) | ⬜ | 0 | — | — |

## Registre de preguntes

| # | Data | Tema | Enunciat (curt) | Resultat | Què he fallat |
|---|---|---|---|---|---|
| 1 | 14/12 | Code Review / CI | Pair programming Marta i Joan | 🟡 5/10 | Reconeix haver-se deixat pair (revisió contínua + canvi de rols) i revisor ≠ autor. Falla: local ≠ CI; formulació static/dynamic |
| 2 | 14/12 | Scrum | Sprint de na Laia amb 5 errors | 🟡 6/10 | Product Backlog vs Sprint Backlog (el PO sí que pot afegir/reprioritzar sempre); rols (PO prioritza, SM no assigna); no nomena la Retrospective |
| 3 | 14/12 | Kanban | Equip amb DEV ple i tester bloquejat | 🟡 5/10 | Encerta el swarm i el BUG a TODO. Falla: pull vs push («proper sprint»); falta ACCEPT + regla de no moure enrere; polítiques (dates); entén el WIP com «persones» |
| 4 | 14/12 | User Stories / Product Backlog | Classificar items i reescriure stories dolentes | 🟡 6/10 | 1–4 bé; falla el 5 (és feature/tasca, no millora); no va respondre b); c) correcte (Estimable → dividir o recerca) |
| 5 | 14/12 | Kanban (repàs) | Stakeholder vol push a DEV 2/2 | 🟢 8/10 | Pull/WIP/context switching bé. «Lane» es referia a l'ACCEPT del cas anterior (error meu d'interpretació). Matís: el PO prioritza, el team pulla |
| 6 | 14/12 | CI/CD + desplegament | Error a prod divendres 20h | 🟡 7/10 | Blue/green rollback, canary i A/B correctes. Confusió hotfix vs quick fix i blue/green vs branca; falta test reproductor i pipeline del hotfix |
| 7 | 14/12 | Planning | Calcular ROI i ordenar backlog | 🟢 10/10 | ROI i ordre perfectes (D 4 · B 1,5 · C 0,67 · A 0,125); raó dels story points correcta (relatiu > absolut) |
| 8 | 14/12 | Specs / EARS | Reescriure requisits en EARS | 🔴 2/10 | No coneixia EARS ni els patrons. Encerta les paraules «ambigu» i «incomplet»: el criteri de l'1 és **Unambiguous + Testable** (no Scoped); el 3 sí que és WHEN (event-driven) però falla **Complete** (canal, contingut) |
| 9 | 14/12 | Specs / EARS (repàs) | 2 requisits en EARS | 🔴 3/10 | 1) «quan» ≠ Ubiquitous → **Event-driven (WHEN)**. 2) patró correcte (IF → unwanted) però no el va nombrar. 3) permisos → **IF … THEN 403**, no és Ubiquitous |
| 10 | 14/12 | Specs / EARS | — | ⏭️ saltat | Tema descartat pel meu criteri; queda l'apunt mínim |
| 11 | 14/12 | Branching | Equip amb GitFlow, branques de 2-3 setmanes i conflictes | 🟡 4/10 | Identifica problema de CI però no la causa (branques llargues); alternatives no; «a develop només el que funciona» és l'inrevés de CI |
| 12 | 14/12 | Agile | Equip «agile» amb contracte fix i document de requisits | 🟢 8/10 | a) encerta collaboració amb el client + respondre al canvi; b) sobre-documentar, no documentar; c) «projecte clàssic» massa vague |
| 13 | 14/12 | Exercici CI/CD + GitFlow | 6 errors en 10 dies d'un equip | 🟢 8/10 | 5/6 bé. Falla vocabulari: «tallar una release» = crear la branca; el problema és ficar-hi una **feature**, que s'ha de quedar a `develop` per a la 1.5 |
| 14 | 14/12 | Exercici pipeline | Llegir i explicar un YAML de CI/CD | 🟡 6/10 | `needs: build` i `if` push a main bé. Falla: `npm ci` ≠ tests (instal·la deps del lockfile); `matrix` = diverses versions en paral·lel; `on: pull_request` hi és; `--if-present`; `environment: production` = aprovació humana; canary sense % ni rollback |
| 15 | 14/12 | Preguntes curtes (ràfega) | 4 definicions d'examen | 🟡 5/10 | Healthy branch mig; Delivery/Deployment confós amb progressive delivery; mutation testing al revés (es canvia el codi); burndown mig (queda vs gastat) |
| 16 | 14/12 | Ràfega 2 | Review vs Retro, WIP 100%, checks vs approval | 🟡 6/10 | Retro (sense PO, procés) i WIP (embús) bé; checks = tests automàtics i approval = revisió humana bé; falla: la Review és **producte**, no «com s'ha fet» |

## Patrons d'error (recurrents)

*(s'omple quan el mateix error surt 2+ vegades)*

1. **Confusió entre tècniques veïnes** (1/2): barrejar Pair Programming amb Code Review, i Static/Dynamic Analysis amb "qualitat dels tests". → repassar la taula QA (WHO/HOW/WHEN) i la diferència executar / no executar.
2. **Confusió d'artefactes i rols de Scrum** (1/2): Product Backlog vs Sprint Backlog; qui prioritza (PO) i qui assigna (ningú: el Team s'autoorganitza).
3. **WIP entès com a persones** (1/2): el límit és **per columna** i es fine-tune, no 1 per persona. Més paral·lelisme ≠ més throughput; **100% capacitat = throughput mínim** (embús).
4. **Tipus d'item vs format de story** (1/2): el Product Backlog té 4 tipus d'item (feature, millora, exploració, defecte); una **user story** és un **format** de redacció, no un tipus. Un item pot ser feature i estar mal escrit com a story.
5. **Hotfix vs quick fix / desplegament vs branching** (1/2): el **hotfix** és el camí ràpid **amb salvaguardes** (branca des de la tag de producció + test + pipeline). El **quick fix** és tocar producció saltant-se el pipeline. I **blue/green** és una estratègia de **desplegament** (entorns), no una branca.

## Cues de repàs prioritari

1. **Taula QA** (`8-Codereview.pdf`): Self Check · Testing · Pair Programming · Code Review · Static · Dynamic (WHO / HOW / WHEN).
2. **Static vs Dynamic**: static = sense executar (lint, mètodes formals), abans d'integrar; dynamic = executant (coverage, valgrind, profiling), després. **Mutation testing** mesura si els tests detecten canvis (mutants morts); coverage ≠ qualitat.
3. **Healthy branch + CI**: cada commit build + tests automàtics; merge a main amb required checks + branch protection; **buildar el resultat del merge**.
4. **Scrum — artefactes**: Product Backlog (únic, viu, el PO el reprioritza **sempre**) ≠ Sprint Backlog (items triats, **no canvien** durant el sprint) ≠ Release Backlog.
5. **Scrum — rols**: PO prioritza el valor; Team s'autoorganitza i decideix quant agafa; SM facilita, **no assigna ni mana**.
6. **Kanban — pull i final del flux**: ningú no «push»; el stakeholder no pot forçar WIP. Bug a DONE → **primer adapta el procés** (lane **ACCEPT**), **no es mou enrere**; solució (A) swarm al bug o (B) nova card **BUG** a TO DO. Polítiques: data d'entrada, data de pull a WIP, data de pull a DONE.
7. **Incident a producció** (`Resum-CI-CD` §8): rollback primer → hotfix des de la **tag** amb **test reproductor** → pipeline → merge a `master` **i** `develop`. Divendres 20 h: s'estabilitza, el fix dilluns. **Branch protection** (`§7`): required checks + required approval + prohibit push directe + merge queue + SAST.
8. **Vocabulari de planning** (`Resum-ROI-Planning` → «Vocabulari»): capacity (el que puc) ≠ velocity (el que acabo); punts relatius, no hores; poker = vot simultani; burndown = què queda.
9. **EARS** (`Resum-Specs-EARS`): WHEN esdeveniment · IF error · WHILE estat · WHERE feature opcional · sense paraula = sempre; verb **SHALL**; un requisit per comportament; checklist Unambiguous · Testable · Complete · Consistent · Scoped · Traceable. *(tema descartat: només l'apunt mínim)*
10. **NO PRIORITARI (decisió 14/12)** — `8-TimeManagement`, `The Software Life Cycle in the Age of Agents`, `Agents-teams-and-ci` i la part d'AI de `4-Estimating` entren poc a l'examen. Només si sobra temps.

## Cobertura dels PDFs

| PDF | Preguntat | On |
|---|---|---|
| `AGILE.pdf` | ✅ | P12 |
| `SCRUM.pdf` | ✅ | P2 |
| `UserStories.pdf` | ✅ | P4 |
| `KANBAN.pdf` | ✅ | P3, P5 |
| `Planning.pdf` | ✅ | P7 |
| `4-Estimating  Planning with AI.pdf` | 🟡 parcial | velocity/poker fets; falta **L0/L1/L2**, 5 preguntes, timebox de l'agent |
| `6-CI_CD.pdf` | ✅ | P1, P6 |
| `8-Codereview.pdf` | ✅ | P1 |
| `8-TimeManagement.pdf` | ⬜ | — |
| `The Software Life Cycle in the Age of Agents.pdf` | ⬜ | — |
| `From-user-stories-to-specs.pdf` | ⏭️ descartat | `Resum-Specs-EARS` |
| `Agents-teams-and-ci.pdf` | ⬜ | — |

## Enllaços

[[_Index_ES]] · [[Exercicis/_Index|Exercicis]] · [[Preparació Activitat CI-CD]]
