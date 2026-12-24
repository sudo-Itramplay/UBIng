---
id: EX-CICD-01
aliases: [CI-CD Part 1 — Incompliments]
tags:
  - assignatura/ES
  - tipus/practica
---

# Part 1 — Troba els 6 incompliments

> [!info] Activitat CI/CD · ReservaBCN · Part 1 (10 min)
> Llegeix el repositori i troba els errors. Cal **justificar** cada incompliment: **on és** i **quin principi de CI/CD o quina política** no es compleix.

## Context: com treballem (README de l'equip)

1. Fem servir **GitFlow**: les branques `feature/*` surten de `develop`; abans de publicar es crea una branca `release/*`; les branques `hotfix/*` surten de `master` i es fusionen a `master` **i a `develop`**.
2. Una funcionalitat s'integra a `develop` quan està **acabada del tot**.
3. Abans de fer merge, cadascú passa els **tests al seu ordinador**.
4. Cada correcció d'un error porta un **test que el reprodueix**.
5. Despleguem a producció els **divendres a les 19 h**.

## Estat de les branques (dia 50)

| Branca | Surt de | Creada | Integrada | Comentari |
|---|---|---|---|---|
| `master` | — | — | — | v1.4 a producció des del dia 43 |
| `develop` | `master` | — | — | Laia, dia 38: «Passen tots els tests menys `test_dates`, que falla sempre.» Ningú no els ha tornat a passar tots; des d'aleshores hi ha hagut **6 merges**. |
| `feature/bizum` (Marc) | `develop` | dia 1 | no | «Encara no està acabada.» |
| `feature/calendari` (Núria) | `develop` | dia 22 | no | «Quan l'acabi, la integro.» |
| `feature/login-google` (Pau) | `develop` | dia 46 | `develop`, dia 48 | — |
| `hotfix/duplicats` (Marc) | `master` | dia 40 | `master`, dia 40 | «Arreglat. Provat a mà amb dues reserves. Funciona.» + un «test?» escrit a mà |

## Registre de publicacions

| Dia | Què | Qui |
|---|---|---|
| 43 (divendres) | Merge de `develop` a `master` i desplegament de la v1.4 | Laia |
| 40 | `hotfix/duplicats` a producció (es duplicaven reserves) | Marc |

## Pregunta

Troba els **6 incompliments**. Per a cadascun, digues **on és** i **quin principi de CI/CD o quina política** no es compleix.

## La meva resposta

| # | Branca o zona | Què falla | Principi o política |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |

## Solució

→ [[01-Part1-Incompliments-Solucio|Obre la solució]]

## Per saber-ne més

- [[Preparació Activitat CI-CD#2. Tipus 1 — Trobar incompliments en una grafa de branques + polítiques escrites]]
- [[05-CI_CD]] · [[CI]] · [[Branching i mainline]] · [[Polítiques explícites]]
