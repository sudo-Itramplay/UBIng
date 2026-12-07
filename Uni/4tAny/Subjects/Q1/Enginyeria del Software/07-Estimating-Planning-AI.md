---
id: Estimating-Planning-AI
aliases: []
tags:
  - assignatura/ES
  - tipus/teoria
---
# Estimating & Planning with AI

**Referència: Diapositives 1-17** (`PDFs/4-Estimating  Planning with AI.pdf`) — extension module: només el que **canvia amb IA**; els fonaments clàssics (story points, velocitat, poker, anclatge) a [[06-Planning]].

## El cost s'ha mogut

**Referència: Diapositives 2 i 8**
- **Sense IA**: Entendre → Dissenyar → **Escriure** → Testar → Depurar: l'esforç era a **escriure**.
- **Amb IA**: **Specify** → Generate → **Review** → Fix → **Integrate**: ara és a **especificar, revisar i integrar**.
- S'estimen les **5 fases**, no només Generate: **Specify** (acceptance tests + context) · **Generate** (la IA escriu; a L0 ho fas tu) · **Review** (llegir, executar, entendre) · **Fix** (corregir o preguntar de nou) · **Integrate** (connectar, testar, des de zero). En data science, Review inclou **dades i mètrica**.

## Tres nivells d'ús d'IA

**Referència: Diapositives 3-4**

| Nivell                        | Tu                                             | La AI                                | Temps                                  |
| ----------------------------- | ---------------------------------------------- | ------------------------------------ | -------------------------------------- |
| **L0 · SE 1.0** (manual)      | Entendre, dissenyar, escriure, testar, depurar | Res                                  | Escriure i depurar                     |
| **L1 · SE 2.0** (AI-assisted) | Conduir cada pas: demanar, llegir, editar      | Suggereix codi, respon preguntes     | Demanar, llegir, arreglar suggeriments |
| **L2 · SE 3.0** (agentic)     | Escriure **l'objectiu i els tests**; revisar   | **Planifica, edita, executa, itera** | Especificar i revisar                  |


- Els noms SE 1.0/2.0/3.0 són **artefacte didàctic**, no estàndard. **Vibe coding no és un nivell**: acceptar codi que no has llegit i no pots explicar — throwaway sí, producte **mai**.
> [!quote] You are accountable for every line your team hands in.

## Què es manté i què canvia

**Referència: Diapositiva 5**
- **Es manté** (fonaments, vegeu [[06-Planning]]): story points mesuren **mida** (relativa, no absoluta) · Valor/Estimació × 1/Risc ordena el backlog · la velocitat limita l'abast del sprint.
- **Canvia**: què fa una història **risky** · **quines fases** has d'estimar · com s'apren la velocitat (**mesurant-la**).
> [!note] Els fonaments no cauen: canvia el **risc**, les **fases** a estimar i com es **mesura** la velocitat.

## Fàcil de generar, difícil de jutjar

**Referència: Diapositives 6-7**
- El codi apareix en segons i **sembla** correcte; encara cal: dades brutes o absents, edge cases, prova que és correcte, integració, seguretat/privacitat, córrer des d'un **inici net**. Els principiants se'ls perden.
- **Evidència**: Copilot (Peng et al., 2023) → **56% més ràpid** en tasca aïllada · METR (2025) → experts **19% més lents** en repositoris reals (i creien ser ~20% més ràpids).

> [!warning] Sentim anar més ràpid del que anem: la velocitat percebuda no és la real.

## El risc inclou la verificació

**Referència: Diapositiva 9**

| Fàcil de verificar                                                                               | Difícil de verificar                                                                                             |
| ------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| Funció amb entrades/sortides clares; tests unitaris diuen **pass/fail**. *Ex.: cercar per títol* | Model amb la mètrica bona però **data leakage**: corre i imprimeix un número. Ex.: recomanacions personalitzades |




> [!quote] Risk (1–5) = the highest of technical uncertainty, ambiguity and verification difficulty.
> Pregunta clau: *si això estigués malament, com ho descobriríem?*

## La user story com a spec → [[User Story]]

**Referència: Diapositiva 10**
`As a <role> / I want <goal> / So that <benefit>` + camps nous: **Acceptance criteria** (testables, escrites **primer**; si no les pots escriure, la story no és ready) · **Out of scope** (què **no tocar**) · **Business Value · Story Points · Risk · AI mode (L0/L1/L2)**: risc i mode els decideix **l'equip**, no l'eina.

## Poker, anclatge i velocitat

**Referència: Diapositives 11-15**
- **Abans de votar**: interrogar amb les **5 preguntes** i escriure les respostes · **Ronda 1**: story points, reveal silenciós, **sense IA** · **Ronda 2**: puntuar **Risk (1–5)** i triar **L0/L1/L2**.
- **5 preguntes**: **Inputs** (quines dades? faltants, duplicats, etiquetes brutes) · **Edge cases** (què podria anar malament? nomena'n 3) · **Proof** (com ho comprovem? ≥ 1 acceptance test) · **Connections** (què més toca? stories, taules, notebooks, APIs) · **Unknowns** (què no sabem? molt → votar **?** i investigar primer).
- **Story de referència** = **3**: 1-2 menor · 3 referència · 5-8 major · **13+ → dividir**. Després del Sprint 1, canviar-la per una d'esforç **real mesurat**.
- **Velocitat**: Sprint 1 = **1/3 × (membres × dies)** sense bonus d'IA (ex. 4 × 6 = 24 → **8 punts**) · durant el sprint, hores per **fase i mode** · Sprint 2 = usar la **mesurada**, per mode si les dades ho permeten. Vegeu [[06-Planning]].
- **Timebox a L2**: límit fixat **abans** (ex. 3 intents o 30 min); si no convergit → **reescriure el spec** (poc clar) · **dividir la story** (més gran del que semblava) · **baixar a L1/L0** i aprendre-ho.

> [!quote] A story is the same size whether you type it or an agent generates it.
> There is no fixed AI discount: the effect depends on the story and on the team.

## Definition of Done amb IA → [[Definition of Done]]

**Referència: Diapositiva 16**
1. Algú de l'equip **pot explicar cada línia**. 2. Els tests d'acceptació passen, i **has llegit els tests**. 3. **Sense llibreries, funcions o columnes de dades inventades**. 4. Corre des d'un **inici net** (reinicia el notebook, mateixa seed). 5. Sense **secrets, dades personals ni codi sense llicència** al repo. 6. La targeta diu **com s'ha usat la IA**.
> [!tip] Diapositiva 17 — "AI makes code cheap to produce. Understanding it, checking it and owning it are still yours to estimate." Estima la mida, tria el mode, mesura què passa.

## FITXA de repàs

| Element               | Què és                                              | Regla clau                                       |
| --------------------- | --------------------------------------------------- | ------------------------------------------------ |
| **Cost mogut**        | Cicle Specify→Generate→Review→Fix→Integrate         | S'estimen les **5 fases**, no només Generate     |
| **L0/L1/L2**          | Manual / AI-assisted / Agentic                      | **Vibe coding no és un nivell**                  |
| **Mida vs velocitat** | Els punts mesuren mida; la velocitat es mesura      | Es vota **mida, no velocitat**                   |
| **Risc (1–5)**        | Màxim d'incertesa tècnica, ambigüitat i verificació | Inclou **verificar** (data leakage)              |
| **Story com a spec**  | Criteria testables + out of scope + Risk + mode     | Sense criteria escrites → **no ready**           |
| **Velocitat**         | Sprint 1: 1/3 × membres × dies, sense bonus IA      | **Mesurada**, mai assumida                       |
| **Timebox L2**        | Límit fixat abans (3 intents / 30 min)              | Reescriure spec · dividir · **baixar de nivell** |
| **DoD amb IA**        | 6 criteris (explicar cada línia, inici net...)      | La targeta diu **com s'ha usat la IA**           |

## Dubtes / a revisar

- Duplicació amb [[06-Planning]] **confirmada**: els fonaments clàssics (story points = mida, velocitat, poker/anclatge) viuen a [[06-Planning]]; aquí només es repeteixen les regles que el deck d'IA modifica.
- Els noms **SE 1.0 / 2.0 / 3.0** són d'aquest PDF ("teaching device"); comprovar si l'examen els fa servir.

## Enllaços relacionats

[[_Index_ES]] · [[06-Planning]] · [[Intro]] · [[Product Backlog]] · [[Sprint]]
