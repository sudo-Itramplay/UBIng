---
id: Prep_Activitat_CI_CD
assignatura: ES
tags:
  - assignatura/ES
  - tipus/parcial
aliases:
  - Preparació CI-CD
  - Activitat CI/CD ReservaBCN
---

# Preparació Activitat CI-CD

> [!note] Notes de preparació per a l'examen a partir de l'**Activitat CI/CD – Full de l'alumne** (cas **ReservaBCN**, 13/10/2026 · Parts 1–3 a classe ~35 min · Parts 4–5 deures). Les fotos de l'enunciat són a `PDFs/Examen/` (referència en text, no es toquen). Teoria de base: [[05-CI_CD]].

## 1. Taula resum — 9 tipus d'exercici

| Tipus | Enunciat | Part de l'activitat | Nota teòrica clau |
|---|---|---|---|
| **1** | Trobar incompliments en una grafa de branques + polítiques escrites | Part 1 | **Healthy Branch** + polítiques explícites |
| **2** | Ordenar opcions davant un **build vermell al main** | 2.1 | CI: tothom integra cada dia, cada merge es builda |
| **3** | Feature a mig fer: **integrar o no** | 2.2 | CI integra amb feature **parcialment construïda** (flags) |
| **4** | **Incidència en producció** post-desplegament | 2.3 | Hotfix, revert vs fix-forward, rollback trivial |
| **5** | Triar **estratègia de desplegament** + mode de fallada | 2.4 | Blue/green · Canary · A/B · Flags |
| **6** | Comparar **polítiques de branching** i triar | 2.5 | GitFlow vs GitHub Flow vs trunk-based |
| **7** | **Rebatre** una mala decisió de CI | 2.6 + Part 3 | Principis de CI + millors pràctiques |
| **8** | **Conceptes curts** (Delivery vs Deployment, mono/multi-repo, mapeig) | Part 4 | [[CD]] · [[Mono-repo i Multi-repo]] · Diapositiva 19 |
| **9** | Disseny de **pipeline** + skeleton GitHub Actions | Part 5 | [[GitHub Actions]] |

## 2. Tipus 1 — Trobar incompliments en una grafa de branques + polítiques escrites

**Referència: Diapositives 7-11** · Part 1 de l'original: grafa **GitFlow** del dia 50, **README de polítiques**, taula d'estat de branques, registre de publicacions; **6 incompliments** a localitzar.

**Competències**: llegir la grafa · contrastar amb les **polítiques escrites** · principis de **CI**.

### Variants (estructurals, no canvis de paraula)

- (a) Mateixa grafa **GitFlow** però amb **6 errors plantats diferents**: `release/*` creat des de **master** en lloc de **develop** · hotfix fusionat **només a develop** (no a master) · feature integrada **a trossos** abans d'estar acabada · saltar-se els **tests locals** "perquè el build triga" · bugfix de producció **sense test reproductor** · branca feature **oberta 60 dies** sense integrar.
- (b) Grafa **GitHub Flow** treballada malament (PR sense checks, merge amb tests en vermell).
- (c) Grafa **trunk-based** amb **branques llargues** (>1 dia sense integrar).
- (d) **README amb polítiques canviades** (ex. deploy només dimarts) → cal **re-lectura**, no memòria.

### Checklist de resposta

- [ ] **Localització exacta**: branca/zona de la grafa (ex. `release/1.2` creada el dia 45).
- [ ] **Principi o política violada**: quin text del README o quin principi de CI es trenca.
- [ ] **Best practice de la lliçó** que ho hauria evitat (Diapositiva 19: automate the build, self-testing, integra cada dia, keep the build fast...).

## 3. Tipus 2 — Ordenar opcions davant un build vermell al main

**Referència: Diapositives 10-11, 19** · Part 2.1 de l'original.

### Variants

- **Trunk-based** amb el **main vermell**.
- Dos **PRs verds** que fallen **només combinats** (interacció entre canvis — ningú va buildar el merge conjunt).
- **Merge forçat** saltant-se la revisió.
- **Test flaky** vs **test determinista** (és el test que falla o el codi?).
- **Revert vs fix-forward** quan ja hi ha un **desplegament a prod**.

### Checklist de resposta

- [ ] Criteri d'ordre de les opcions: **risc × temps de recuperació** (primer estabilitzar, després diagnosticar).
- [ ] Explicar per què **dos PRs verds poden deixar el main vermell**: ordre d'integració, divergència entre branques, **tests locals ≠ test del merge** → sempre buildar el resultat del merge.

## 4. Tipus 3 — Feature a mig fer: integrar o no

**Referència: Diapositives 10-11** · Part 2.2 de l'original.

### Variants

- Mateixa situació amb **desplegament continu** (no hi ha release que "tapi" res).
- Feature **mig acabada ja visible a prod per error**.
- **Demo demà** amb la feature incompleta.
- **Trunk-based + feature flags** com a única opció d'amagament.

### Checklist de resposta

- [ ] Resposta **"no (encara)"** ben justificada: la feature no és **completa** ni passa la DoD.
- [ ] **Com amagar-la**: **feature flag** (switch en runtime) o mantenir-la a la **seva branca**.
- [ ] Si no es pot amagar → **quines 2 opcions resten**: acabar-la abans d'integrar vs integrar-la assumint el risc (o deixar-la fora de la release); mai integrar a trossos sense flag.

> [!tip] La diferència entre feature branching i CI **no és** si hi ha branch, sinó **quan s'integra** a la mainline — i CI integra amb la feature **parcialment construïda** gràcies als flags.

## 5. Tipus 4 — Incidència en producció post-desplegament

**Referència: Diapositives 17-19** · Part 2.3 de l'original: divendres **20h**, error detectat després del desplegament.

### Variants

- Detectada **dilluns al matí** (menys pressió, mateix procediment).
- Detectada per **canary a l'1%** (encara no afecta tothom → aturar el rollout).
- **Staging idèntic a prod** (la paritat d'entorns hauria d'haver atrapat l'abans de desplegar; la paritat **no cobreix**: volum de dades, configuració de prod, timing).
- **Migració de BD incompatible** (el **revert no és trivial**: cal migració inversa).
- **Hotfix en trunk-based**: crear la branca de hotfix des de la **tag de producció**, no de develop.

### Checklist de resposta

- [ ] **Primera acció**: rollback (si és trivial) o **fix-forward** (si ja hi ha dades tocades).
- [ ] La branca de hotfix es crea **des de la tag de producció**.
- [ ] Primer el **test que reprodueix l'error** (cada **bug-fix amb un test**, Diapositiva 19).
- [ ] El canvi passa per **tot el pipeline** — mai un "quick fix" directe a prod.

## 6. Tipus 5 — Triar estratègia de desplegament + mode de fallada

**Referència: Diapositiva 18** · Part 2.4 de l'original.

> [!warning] Mnemònic: **Blue/green = entorns · Canary = usuaris · A/B = versions · Flags = switch runtime** (sense redeploy).

### Variants

- **Canary** amb **mètriques concretes** (error rate, latència p95).
- **Feature flag** amb **rollout progressiu** (5% → 50% → 100%).
- **A/B** amb **mètrica de negoci** (conversió, no només tècnica).
- **Blue/green** sense BD compartida.
- **Fallades**: flag desactivat **massa tard** (els usuaris ja s'hi han acostumat) · **columna reanomenada de BD** amb blue/green (els dos entorns "idèntics" deixen de ser-ho) i amb canary (dos percentils de tràfic contra esquemes diferents).

### Checklist de resposta

- [ ] **Definició breu** de l'estratègia triada.
- [ ] **Encaix amb la necessitat** (per què aquesta i no una altra).
- [ ] **Fallada concreta**: com falla si la BD, el flag o les mètriques no acompanyen.

## 7. Tipus 6 — Comparar polítiques de branching i triar

**Referència: Diapositives 12-16** · Part 2.5 de l'original.

### Variants

- Triar per a un **equip de 12** (vs els 4 de l'original).
- Equip **distribuït en fusos**.
- **Release setmanal** vs **desplegament continu**.
- **Trunk-based amb normes estrictes** (branques <1 dia, merge diari, tests al main).

### GitFlow vs GitHub Flow vs trunk-based: pros i contres

*(Aquesta subsecció omple el buit dels Dubtes de [[05-CI_CD]] — el PDF només en dona els diagrames. Pendents de migrar a `05-CI_CD.md` o a una atòmica.)*

| Workflow | Pros | Contres | Encaixa amb |
|---|---|---|---|
| **GitFlow** | Estructura granular (develop, release, hotfix) per a **releases planificades** i versions mantingudes | Moltes branques llargues → **merges complexos**, lent per a CI | Release setmanal / versionat semàntic, equips grans |
| **GitHub Flow** | **Simple**: branca → PR → checks → merge a main; fàcil per a revisió | Main **sempre desplegable** obligat; poc control de versions múltiples | Equip petit/mitjà, desplegament continu |
| **Trunk-based** | Integració **molt freqüent** (<1 dia), merges **petits**, màxim feedback | Requereix **self-testing code** + **feature flags** + disciplina estricta | Maduresa alta de CI, desplegament continu |

**Criteris d'elecció**: mida d'**equip** · freqüència de **release** · tolerància al **risc** · maduresa dels **tests automàtics**.

### Checklist de resposta

- [ ] Identificar el workflow de la grafa donada.
- [ ] Justificar amb **criteris**, no per gust.
- [ ] Conseqüència del que es tria sobre el pipeline (ex. trunk-based exigeix healthy branch).

## 8. Tipus 7 — Rebatre una mala decisió de CI

**Referència: Diapositives 10-11, 19** · Part 2.6 + Part 3 de l'original.

### Variants

- *"Farem els tests només abans del release"*.
- *"Desactivem el test que falla"*.
- *"Merge directe a master estalvia temps"*.
- *"CI un cop al dia n'hi ha prou"*.

### Checklist de resposta

- [ ] **Principi afectat**: integració **freqüent** · tests automàtics (**self-testing code**) · **build ràpid**.
- [ ] **Conseqüència** concreta (conflicts grans, regresions, prod trencada).
- [ ] **Alternativa millor** (ex. en lloc de desactivar el test: arreglar-lo o marcar-lo flaky i priorititzar l'arranjament).

> [!question] Pregunta d'1 frase que cau: **quina és la diferència entre feature branching i integració contínua?** → *no és* si hi ha branch, sinó **quan s'integra** a la mainline.

## 9. Tipus 8 — Conceptes curts

**Referència: Diapositives 4-6, 17, 19** · Part 4 de l'original (deures).

### (a) Continuous Delivery vs Continuous Deployment

- **Delivery**: el software check-inat a la línia "dev" **sempre es pot desplegar** (hi pot haver **aprovació humana**).
- **Deployment**: desplegament **totalment automatitzat**, sense aprovació.

Variants:

- Equip amb **desplegament setmanal amb aprovació manual** = **Delivery**.
- Equip amb **tot flaggejat i auto-desplegat** = **Deployment**.
- Què fa **ReservaBCN** de debò, i què hauria de fer **primer** → *implementa Continuous Delivery primer*, després **progressive delivery** (flags).

### (b) Mono-repo vs Multi-repo

| | Mono-repo | Multi-repo |
|---|---|---|
| Filosofia | **Consistència** | **Decoupling** |
| Ideal per a | Refactoring, canvis grans | **Microserveis** |
| ➖ | Operacions **lentes** | Dependències a **sincronitzar**, cultura **siloed** |

Variants:

- **2 repos fortament acoblats** (front i API que canvien sempre plegats) → mono-repo.
- **Infra compartida** que serveix a molts → mono-repo per reutilitzar.
- Símptoma *"el front crida endpoints que l'API no té"* = **indicador d'acoblament** entre repos → falta sincronització de contractes (o mono-repo).

### (c) Mapeig incompliment → best practice

Amb els incompliments **nous** del Tipus 1:

| Incompliment | Best practice (Diapositiva 19) |
|---|---|
| Saltar-se els tests locals "perquè el build triga" | **Keep the build fast** + automate the build |
| Bugfix sense test reproductor | **Cada bug-fix amb un test** |
| Feature 60 dies sense integrar | **Tothom integra a la baseline cada dia** |
| Merge no buildat | **Cada merge es builda** |
| Tests en un entorn exòtic | **Test en un clon de production** |
| Build vermell ignorat | **Tothom veu el resultat de l'últim build** |

## 10. Tipus 9 — Disseny de pipeline + skeleton GitHub Actions

**Referència: Diapositives 22-28** · Part 5 de l'original.

### Variants

- Pipeline per a un **hotfix urgent** (camí ràpid **amb salvaguardes**: mateixos tests, sense aprovació llarga).
- `on: pull_request` (verificar el canvi) vs `on: push` a main (artefacte/desplegament).
- Pipeline que **falla al pas de l'artefacte** o al **test de pre-producció** → on para i què no arriba a córrer.
- **Afegir pas de migració de BD** (on: després del build, abans del deploy a l'entorn).

### Skeleton

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]
jobs:
  build-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4        # action reutilitzable
      - name: Lint                        # step
        run: npm run lint
      - name: Build
        run: npm run build
      - name: Tests
        run: npm test
      - name: Artefacte versionat
        run: docker build -t ghcr.io/org/app:${{ github.sha }} .
  deploy:
    needs: build-test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy a producció
        run: echo "desplegar l'artefacte versionat"
```

### Checklist de resposta

- [ ] **5–6 passos** (checkout → lint → build → tests → artefacte → deploy).
- [ ] **On para si alguna cosa falla** (un step vermell atura el job; els següents no corren).
- [ ] **Artefacte versionat** (tag `github.sha` = immutable → **rollback trivial**).
- [ ] Estructura **on / jobs / steps** del workflow (YAML a `.github/workflows/`).

## 11. Mapa teoria ↔ exercicis

| Tipus | Nota / secció | Referència |
|---|---|---|
| 1 — Incompliments | [[Polítiques explícites]] · [[Branching i mainline]] · [[CI]] | Diapositives 7-11 |
| 2 — Build vermell | [[CI]] · Diapositiva 19 | Diapositives 10-11, 19 |
| 3 — Feature a mig fer | [[CI]] · [[Definition of Done]] | Diapositives 10-11 |
| 4 — Incidència prod | [[CD]] · [[Estratègies de desplegament]] | Diapositives 17-19 |
| 5 — Estratègia desplegament | [[Estratègies de desplegament]] | Diapositiva 18 |
| 6 — Branching | [[Branching i mainline]] · subsecció pros/contres aquí (→ migrar) | Diapositives 12-16 |
| 7 — Rebatre CI | [[CI]] · Diapositiva 19 | Diapositives 10-11, 19 |
| 8 — Conceptes curts | [[CD]] · [[Mono-repo i Multi-repo]] | Diapositives 4-6, 17, 19 |
| 9 — Pipeline | [[GitHub Actions]] | Diapositives 22-28 |

## FITXA de repàs

| Element | Què és | Regla clau |
|---|---|---|
| **Healthy Branch** | A cada commit, **checks automàtics** (build + tests) | *"Branching is easy, merging is harder"* |
| **CI** | Integrar a la mainline amb **healthy commit**, <1 dia | La diferència amb feature branching és **quan** |
| **Feature Flags** | Amagar features **parcials** en **runtime** | Switch sense redeploy |
| **Delivery vs Deployment** | Sempre desplegable vs **automàtic** | Aprovació = Delivery · Sense = Deployment |
| **Blue/green** | Dos **entorns** idèntics, un live | Entorn offline = backup per tornar enrere |
| **Canary** | Subconjunt d'**usuaris** | Èxit → rollout · no → rollback |
| **A/B** | Dues **versions** | Mesurar reacció del mercat |
| **Mono/Multi-repo** | Consistència vs decoupling | Mono = refactoring · Multi = microserveis |
| **Bug-fix** | Sempre amb **test reproductor** | Cada bug-fix amb un test |
| **Rollback trivial** | Artefacte **versionat** per SHA | Tag `github.sha` immutable |

## Dubtes / a revisar

- Els **pros i contres** GitFlow/GitHub Flow/trunk-based estan **resolts aquí** (subsecció del Tipus 6) → pendents de **migrar a `05-CI_CD.md`** o a una atòmica futura de branching workflows.
- Confirmar a classe el cas de **migració de BD incompatible** amb blue/green/canary (el PDF no el cobreix).

## Enllaços relacionats

- [[05-CI_CD]] — teoria completa del tema
- [[CI]] · [[CD]] · [[Branching i mainline]] · [[Estratègies de desplegament]] · [[GitHub Actions]] · [[Mono-repo i Multi-repo]]
- [[Polítiques explícites]] · [[Definition of Done]]
- [[08-Codereview]] — la revisió de codi que salta el merge forçat del Tipus 2
- [[_Index_ES]] — índex de l'assignatura
