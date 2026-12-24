---
id: Resum-CI-CD
aliases: [Resum CI/CD, CI/CD per dummies]
tags:
  - assignatura/ES
  - tipus/teoria
---

# Resum: CI/CD (per dummies)

## 1. CI vs CD

| Concepte | Què és | Regla |
|---|---|---|
| **CI** (Continuous Integration) | Integrar a la mainline **sovint** (< 1 dia), amb build + tests | La diferència amb feature branching és **quan** s'integra, no si hi ha branca |
| **Continuous Delivery** | El codi **sempre es pot desplegar** (pot haver-hi aprovació humana) | Aprovació = Delivery |
| **Continuous Deployment** | Desplegament **totalment automàtic**, sense aprovació | Sense aprovació = Deployment |

## 2. Branques (GitFlow)

| Branca | Surt de | Serveix per | Va a |
|---|---|---|---|
| **`master`** | — | **Producció** + tags | — |
| **`develop`** | `master` | **Integració** de features | — |
| **`feature/*`** | `develop` | Desenvolupar una feature | `develop` (quan està acabada o amb flag) |
| **`release/*`** | `develop` | **Estabilitzar** una versió (ja hi arriben les features de `develop`) | **`master` (tag) + `develop`**, i s'esborra |
| **`hotfix/*`** | `master` | Arreglar **producció** | **`master` + `develop`** (o la release oberta) |

## 2.1 Polítiques de branching: GitFlow, GitHub Flow i trunk-based

| | **GitFlow** | **GitHub Flow** | **Trunk-based** |
|---|---|---|---|
| **Branques** | `master`, `develop`, `feature/*`, `release/*`, `hotfix/*` | `main` + branques **curtes** de feature (1–2 dies) | Pràcticament tot a `main`; branques de **poques hores** o cap |
| **Integració** | Tardana (la feature viu setmanes a la branca) | Sovint, via **PR** | **Diverses vegades al dia** a `main` |
| **Com s'amaga la feina a mitges** | A la **branca** | A la **branca curta** | Amb **feature flags** (el codi ja és a `main`) |
| **Requisits** | Equip gran, releases versionades | Disciplina + `main` sempre verda (healthy branch) + branch protection | **Tests forts i ràpids** + feature flags madurs + disciplina |
| **Risc principal** | Branques llargues → conflictes i merges complexos | Es trenca si algú no manté `main` verda | **Flag debt** si els flags no es netegen |
| **Quan usar-la** | Releases setmanals/versionades, equips grans | Equip petit/mitjà, desplegament continu (bona primera opció) | CI madur, desplegament continu |

**GitHub Flow — workflow (PDF):**
1. **Tests en local**: passar els unit tests abans de pujar.
2. **Compilar al CI**: després de **cada commit**, el servidor de build compila.
3. **Tests al CI**: unit tests, integració, anàlisi estàtica, profiling…
4. **Artefacte llest per a CD**: el resultat del CI és desplegable.

> **Regla d'or:** `main` **sempre és desplegable**; cada canvi entra per PR amb **checks obligatoris** (branch protection) i, si cal, revisió.

**Trunk-based:** cada slice de la US és una branca de poques hores → PR → CI → **merge a `main`** amb el **flag apagat**. Quan tots els slices són a `main`, s'encén el flag (interns → 5% → 100%). Si falla, s'apaga el flag o es reverteix. No calen branques `release/*` ni `develop`.

> [!warning] **No confondre:** *feature branching* amb branques llargues **no és CI**; el que és anti-CI és la **durada** de la branca, no l'existència de la branca. El que canvia respecte de CI és **quan** s'integra a la mainline (< 1 dia). I el **flag** no és una branca: és una tècnica de **desplegament** (s'amaga la feature en runtime, no a Git).

## 3. El dubte: què canvia a `release/*`?

**Sí** que hi van **bug fixes** — però només els d'**estabilització** d'aquella versió:

| ✅ Sí | ❌ No |
|---|---|
| Bugs trobats a QA/UAT que impedeixen publicar | **Features noves** |
| Documentació / release notes | Refactors o canvis arriscats |
| Número de versió i metadades | Millores que poden esperar |
| Configuració petita de build | Qualsevol cosa que canviï l'abast |

> **Regla:** *«Aquest canvi és necessari perquè aquesta versió surti i és de baix risc?»* → sí, `release` · si és feature o pot esperar → `develop`.

> [!warning] **Matís: la release SÍ que porta features noves** — però **no les hi afegeixes tu**. La branca `release/*` surt de `develop`, que ja les té totes integrades; per tant **hereta** les features del moment en què es talla. El que està prohibit és **fusionar-hi** una `feature/*` (o tornar-hi a fer merge de `develop`) un cop la branca ja existeix.

| Pregunta | Resposta |
|---|---|
| «La v1.4 inclou features noves?» | **Sí** — les que ja eren a `develop` quan es va tallar la branca |
| «Puc afegir-hi una feature nova?» | **No** → va a `develop` i sortirà a la **v1.5** |
| «I si és imprescindible per a la v1.4?» | Es fusiona a **`develop` abans** de tallar la release (o es replanifica la release) |

## 4. `release` vs `hotfix`

| | **`release/*`** | **`hotfix/*`** |
|---|---|---|
| Quan | **Abans** de publicar | **Després** de publicar |
| Surt de | `develop` | `master` (tag de producció) |
| Arregla | Bugs de QA/UAT del release | Bugs que ja afecten producció |
| Va a | `master` (tag) + `develop` | `master` + `develop` (o release oberta) |

> **Release = estabilitzar · Hotfix = apagar el foc.**

> [!note] **«Tallar una release»** = **crear** la branca `release/X` des de `develop`. No és tirar res enrere: és congelar el que ja hi ha a `develop` per estabilitzar-ho. Un cop tallada, **no s'hi fusiona cap feature** (les noves van a `develop` i surten a la release següent).

## 5. Estratègies de desplegament

| Estratègia | Què canvia | Mnemònic |
|---|---|---|
| **Blue/green** | **Entorns** idèntics; canvi de tràfic | Entorns |
| **Canary** | **Subconjunt d'usuaris** | Usuaris |
| **A/B testing** | Dues **versions** per mesurar | Versions |
| **Feature flags** | **Switch en runtime** | Sense redeploy |

> [!note] **Abans de producció, sempre:** desplegar primer a un **staging que és un clon de producció** (mateixa configuració, mateixa versió de BD, dades semblants) — si no, els tests no proven res. I desplegar **amb estratègia amb rollback fàcil** (blue/green, canary o flags), **mai** directe a producció ni «un dijous a les 19 h».

## 6. Exemple for dummies (ReservaBCN)

1. Les features acabades entren a **`develop`**.
2. Es crea **`release/1.4`** des de `develop`.
3. A `release/1.4` **només s'arreglen bugs** de la UAT i es puja la versió.
4. Es desplega a **staging/UAT**; si passa → merge a **`master` + tag `v1.4`**.
5. Es torna a fusionar a **`develop`** i s'esborra `release/1.4`.
6. Si després de producció surt un bug → **`hotfix` des de `master`** → `master` + `develop`.

## 7. Branch protection — que el CI compti

El YAML **tot sol no obliga res**: si no hi ha protecció, es pot mergejar en **vermell**. Regles mínimes a `main` (i `develop`):

| Regla | Què garanteix |
|---|---|
| **Required status checks** | El job de CI ha de passar **abans** del merge |
| **Required approval** | Ha revisat **algú que no és l'autor** |
| **Require PR / prohibit push directe** | Ningú no salta el PR ni els checks |
| **Merge queue** | Es prova **la combinació** abans d'integrar (conflictes) |
| **SAST dins els checks** | Vulnerabilitats conegudes |

> [!warning] A més: **incloure els administradors** (que ningú tingui *bypass*) i **buildar el resultat del merge** — dos PRs verds per separat poden fallar junts.

## 8. Incident a producció — la recepta

> [!warning] Tres coses que es confonen i no són el mateix: **blue/green = on desplegues** (entorns) · **hotfix = branca de codi** · **quick fix = saltar-se el pipeline**.

### 8.1 Ordre: primer estabilitzar, després diagnosticar

| Pas | Què fas | Per què |
|---|---|---|
| **1** | **Rollback**: tornar el tràfic a l'entorn anterior | Blue/green deixa l'entorn vell **idle** → el rollback és un *switch*, en minuts. L'artefacte és **immutable** (imatge tagada amb `github.sha`) → pots tornar exactament a la versió que anava bé |
| **2** | **Observar**: logs i mètriques de l'entorn que ha fallat | L'entorn dolent queda **idle però viu** → s'investiga sense pressió i sense usuaris |
| **3** | **Decidir**: rollback definitiu o **fix-forward** | Fix-forward només si el rollback no és possible (p. ex. **migració de BD incompatible**) |

> [!tip] A l'examen: **rollback primer**, mai diagnosticar amb producció trencada.

### 8.2 Hotfix ≠ quick fix

| | **Hotfix** ✅ | **Quick fix** ❌ |
|---|---|---|
| Què és | Camí **ràpid amb salvaguardes** | Editar producció directament |
| Branca | `hotfix/*` des de `master` (la **tag de producció**) | Cap |
| Tests | Passa pel pipeline + **test que reprodueix el bug** | Se'ls salta |
| Revisió | Ràpida, però **obligatòria** (posterior) | Cap |
| Risc | — | **«Skipping QA because of the rush»** — el risc que assenyala el PDF |

### 8.3 Cicle complet del hotfix

1. Branca `hotfix/x` **des de `master` / tag de producció** (mai des de `develop` ni del HEAD).
2. **Test que reprodueix** el bug → ha de fallar → arreglar → ha de passar.
3. Pipeline: potser **menys aprovacions**, però **els mateixos tests**.
4. Merge a **`master`** + **tag** (p. ex. `v1.4.1`) i desplegar.
5. **Tornar a fusionar a `develop`** (si no, el bug reapareix a la propera release).
6. Vigilar les mètriques uns minuts.

### 8.4 I si és divendres a les 20 h?

El **procediment** no canvia; l'**abast** sí:

- **Ara**: rollback (minuts) + deixar constància de què ha passat.
- **Dilluns**: diagnòstic i hotfix, amb el sistema **estable** i l'equip descansat.
- **Mai**: tocar producció aquella nit sense test ni pipeline «perquè és urgent».

> [!note] Blue/green i hotfix **conviuen**: blue/green diu **on** va el desplegament; la tag diu **què** hi ha desplegat; el hotfix és el **codi** que arregla el bug. No es tria una estratègia «per master».

### 8.5 Resposta model

> «Faig **rollback** a l'entorn anterior (blue/green + artefacte immutable). Amb producció estable, obro un **hotfix des de la tag de producció**, amb un **test que reprodueix** el bug, i el passo pel **pipeline**; després el fusiono a `master` **i** a `develop`. Si és fora d'horari, el hotfix es fa l'endemà: primer s'estabilitza.»

## 9. Frases d'examen

- **Feature branching vs CI:** no és *si* hi ha branca, sinó **quan** s'integra a la mainline.
- **Release:** estabilitzar (fixes + versió); **no s'hi introdueixen** features noves — les que duu ja venien de `develop`.
- **Release ≠ no porta features:** la branca s'obre des de `develop`, així que **hereta** tot el que hi havia; el que no es fa és **afegir-ne** després.
- **Hotfix:** surt de **`master`**, va a **`master` + `develop`**.
- **CI/CD:** cada merge es builda · cada bug-fix amb un test · build ràpid · tothom integra cada dia.
- **Incident:** **rollback** primer (blue/green + imatge immutable) i després diagnòstic; **fix-forward** només si el rollback no és possible.
- **Hotfix:** camí ràpid **amb salvaguardes** (branca des de la tag + test reproductor + pipeline + revisió posterior). **Quick fix** = saltar-se el pipeline → prohibit.
- **Blue/green** = entorns · **canary** = usuaris · **A/B** = versions · **flags** = runtime.
- **Branching:** **GitFlow** = `develop` + `release`/`hotfix` (releases planificades) · **GitHub Flow** = `main` + PRs curts · **trunk-based** = `main` diverses vegades al dia amb **feature flags** (calen tests forts).
- **Trunk-based** amaga la feina a mitges amb **flags**, no amb branques; **feature branching** l'amaga a la **branca**.

---

[[05-CI_CD]] · [[Resum-Polítiques-Branching]] · [[Preparació Activitat CI-CD]] · [[06-Planning]] · [[Registre-Examen]] · [[_Index_ES]]
