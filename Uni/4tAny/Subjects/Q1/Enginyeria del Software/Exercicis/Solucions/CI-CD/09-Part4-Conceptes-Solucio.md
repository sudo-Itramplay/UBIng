---
id: SOL-09-Part4-Conceptes
aliases: [Solució — Part 4 — Conceptes (per a casa)]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — Part 4 — Conceptes (per a casa)

> [!info] Solució de [[09-Part4-Conceptes]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

### 1. Delivery vs Deployment
- **Continuous Delivery**: el software check-inat a la línia «dev» **sempre es pot desplegar**; pot haver-hi **aprovació humana**.
- **Continuous Deployment**: el desplegament és **totalment automatitzat**, sense aprovació.

Desplegar cada divendres **no és** Continuous Deployment: és un desplegament **programat**. A ReservaBCN li convé **implementar primer Continuous Delivery** (aconseguir que `main` sempre sigui desplegable, amb control), i després **progressive delivery** (feature flags) i, quan hi hagi confiança, automatitzar del tot.

### 2. Mono-repo vs multi-repo
El símptoma «el front crida endpoints que l'API encara no té» és un **indicador d'acoblament** entre repos. Per a `front` + `api`, un **mono-repo** afavoreix la **consistència** i permet canvis **atòmics** (front i API junts en un mateix commit/PR). Inconvenient: operacions **lentes**. El **multi-repo** afavoreix el **decoupling** (microserveis), però obliga a **sincronitzar contractes** i crea cultura **siloed**. `reserva-infra` pot quedar-se separat. Recomanació: **mono-repo per a front+api** (o, si no, contractes versionats i tests de contracte).

### 3. Incompliment → bona pràctica

| Incompliment | Bona pràctica |
|---|---|
| Hotfix no fusionat a `develop` | **Cada bug-fix amb un test** + fusionar a totes les línies necessàries |
| Falta `release/*` | **Automate the build** + procés de release definit |
| Hotfix fora de divendres / directe a prod | Desplegar **només artefactes versionats** pel pipeline |
| Hotfix sense test | **Make the build self-testing** / cada bug-fix amb un test |
| `develop` amb test fallant | **Healthy branch**: tothom veu l'últim build |
| Features de 49/28 dies | **Tothom integra a la baseline cada dia** |

---

[[09-Part4-Conceptes]] · [[Exercicis/_Index|Índex d'exercicis]]
