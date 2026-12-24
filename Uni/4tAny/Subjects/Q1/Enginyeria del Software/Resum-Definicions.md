---
id: Resum-Definicions
aliases: [Definicions curtes, Xatxi examen ES]
tags:
  - assignatura/ES
  - tipus/teoria
---

# Definicions curtes (preguntes d'examen)

| Terme | Una línia |
|---|---|
| **Healthy branch** | A **cada commit**, el build i els tests automàtics passen → la mainline sempre és verda i desplegable |
| **CI** | Integrar a la mainline **sovint** (< 1 dia) amb build + tests automàtics |
| **Continuous Delivery** | El codi **sempre és desplegable**; hi ha **aprovació humana** per publicar |
| **Continuous Deployment** | Desplegament **automàtic**, sense aprovació humana |
| **Progressive delivery** | Publicar de mica en mica (canary, flags) — **no** és el mateix que CD |
| **Static analysis** | Eina que analitza **sense executar** (lint, SAST) → abans d'integrar |
| **Dynamic analysis** | Anàlisi **executant** el codi (coverage, valgrind, profiling) → després |
| **Mutation testing** | Es canvia el **codi** (`>` → `>=`); si cap test falla, el mutant **sobreviu** = test fluix |
| **Burndown** | **Què queda** per fer vs dies del sprint; **no** mostra el treball gastat |
| **Sprint Review** | **Producte**: demo + feedback amb **stakeholders** |
| **Sprint Retrospective** | **Procés**: com hem treballat; **SM + Team**, sense PO |
| **WIP** | Límit **per columna**; al 100% de capacitat el throughput **empitjora** (embús) |
| **Pull** | L'equip agafa feina **quan té lloc**; el **push** és l'error |
| **Lead time** | Des que el **client** ho demana fins que es lliura |
| **Cycle time** | Des que **comences** a treballar-hi fins que acabes |
| **ROI** | `Value / Estimate × 1/Risk` → ordena el backlog |
| **Velocity** | Punts **acabats** en un sprint (es mesura, no s'assumeix) |
| **DoD** | Checklist que diu què vol dir **«fet»** |
| **Blue/green** | **Entorns** idèntics; rollback = switch |
| **Canary** | **Usuaris** (subconjunt) |
| **A/B** | **Versions** (mètrica de negoci) |
| **Feature flags** | **Runtime**, sense redeploy |

> [!tip] Parells que cauen: **Review = producte / Retrospective = procés** · **Delivery = aprovació / Deployment = automàtic** · **Lead = client / Cycle = procés** · **Burndown = queda / no gastat**.

---

[[Registre-Examen]] · [[_Index_ES]]
