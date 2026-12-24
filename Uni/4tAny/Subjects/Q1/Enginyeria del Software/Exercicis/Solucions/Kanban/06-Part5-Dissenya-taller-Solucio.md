---
id: SOL-06-Part5-Dissenya-taller
aliases: [Solució — Part 5 — Dissenya el teu tauler (en grup de pràctiques)]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — Part 5 — Dissenya el teu tauler (en grup de pràctiques)

> [!info] Solució de [[06-Part5-Dissenya-taller]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

### 1. Columnes i cues

Flux segons les accions reals:

```
TO DO | ANALYZE | (cua) | DEV | (cua) | TEST | (cua) | ACCEPT | (cua) | DEPLOY | DONE
```

- `ANALYZE`: l'analista aclareix el requisit.
- `DEV`: els 2 desenvolupadors.
- `TEST`: el tester.
- `ACCEPT`: el PO valida.
- `DEPLOY`: operacions desplega.
- **Cues** abans de `DEV`, `TEST`, `ACCEPT` i `DEPLOY` per absorbir variabilitat sense sobrecarregar l'etapa.

### 2. Límits de WIP (exemple)

| Etapa | WIP | Per què |
|---|---|---|
| `ANALYZE` | 1 | Només hi ha 1 analista. |
| `DEV` | 2 | Només hi ha 2 desenvolupadors. |
| `TEST` | 1 | Només hi ha 1 tester. |
| `ACCEPT` | 1 | Només hi ha 1 PO. |
| `DEPLOY` | 1 | Només hi ha 1 persona d'operacions. |
| Cues | 2–3 | Absorbeixen pics sense ofegar l'etapa següent. |

### 3. Tres polítiques explícites

- **En entrar a `ANALYZE`**: s'escriu la **data de creació** i el **solicitant**.
- **Per passar de `DEV` a `TEST`**: els **tests del desenvolupador passen** i les **acceptance criteria** estan escrites.
- **Per passar de `ACCEPT` a `DEPLOY`**: el **PO ha validat** els criteris i l'artefacte està **versionat**.

### 4. Error detectat a l'acceptació

**No es mou la targeta enrere a `DEV`.** Es crea una targeta **`BUG`** a `TO DO` (enllaçada a l'original) o es fa **swarm** damunt del bug, i la targeta original **no es considera `DONE`** fins que el bug es resol. La columna `ACCEPT` existeix precisament perquè els errors surtin **abans** de `DONE`.

### 5. Dates per mesurar lead time i cycle time

- **Data de creació** (entrada a `TO DO`).
- **Data de pull a cada etapa** (`ANALYZE`, `DEV`, `TEST`, `ACCEPT`, `DEPLOY`).
- **Data de `DONE`**.

- **Lead time** = creació → lliurament (el que veu el client).
- **Cycle time** = inici (primer pull) → completió.
- **Throughput** = items / temps.

---

[[06-Part5-Dissenya-taller]] · [[Exercicis/_Index|Índex d'exercicis]]
