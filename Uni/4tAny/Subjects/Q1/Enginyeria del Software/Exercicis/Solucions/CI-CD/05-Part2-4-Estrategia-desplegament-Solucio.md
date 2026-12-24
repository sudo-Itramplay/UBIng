---
id: SOL-05-Part2-4-Estrategia-desplegament
aliases: [Solució — 2.4 — Tria l'estratègia de desplegament]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — 2.4 — Tria l'estratègia de desplegament

> [!info] Solució de [[05-Part2-4-Estrategia-desplegament]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

| Necessitat | Estratègia | Per què |
|---|---|---|
| **a** | **Blue/green** | Dos **entorns** idèntics; es desplega a l'offline i es canvia el tràfic. L'entorn antic queda com a **backup** per tornar enrere en segons. |
| **b** | **Canary release** | Es desplega a un **subconjunt d'usuaris** (5% dels restaurants); si va bé, s'amplia el rollout. |
| **c** | **A/B testing** | Dues **versions** de la pantalla per mesurar una **mètrica de negoci** (més reserves completades). |
| **d** | **Feature flags** | **Switch en runtime** per activar Bizum només als 3 pilots, sense desplegar res de nou. |

**Què pot fallar amb la BD:** les dues versions comparteixen esquema. La vella (blue) espera la **columna antiga** i la nova (green) la **nova**. Durant el canvi hi ha un moment en què **totes dues conviuen** i una de les dues trenca. Solució: migració **compatible cap enrere** (expand/contract): afegir la columna nova, llegir/escriure les dues, migrar dades, i eliminar l'antiga quan ja ningú la fa servir. Blue/green **no** resol sol un canvi d'esquema incompatible.

> [!warning] Mnemònic: **Blue/green = entorns · Canary = usuaris · A/B = versions · Flags = switch runtime**.

---

[[05-Part2-4-Estrategia-desplegament]] · [[Exercicis/_Index|Índex d'exercicis]]
