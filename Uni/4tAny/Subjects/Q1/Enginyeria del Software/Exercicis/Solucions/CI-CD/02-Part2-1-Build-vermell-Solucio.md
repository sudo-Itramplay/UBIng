---
id: SOL-02-Part2-1-Build-vermell
aliases: [Solució — 2.1 — Build vermella al `main`]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — 2.1 — Build vermella al `main`

> [!info] Solució de [[02-Part2-1-Build-vermell]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

**Ordre: a > b > c > d**

- **a (millor)**: revertir el merge de Pau **restaura `main` verd immediatament**. Després, Pau ho arregla a la seva branca amb calma. Primer s'atura l'hemorràgia; després es diagnostica.
- **b (acceptable)**: si és literalment un parell de minuts, arreglar-ho directament també restaura el verd, però mentrestant `main` continua trencada i el fix no passa per PR/revisió.
- **c (dolent)**: afegir un altre merge sobre una `main` vermella **empitjora** la situació: més canvis barrejats i menys clar què ha trencat què.
- **d (pitjor)**: desactivar el test **amaga** el defecte; el codi trencat pot arribar a producció i el test deixa de protegir.

**Per què dos PR verds poden deixar `main` vermella:**
- Cada PR es va provar **contra la seva base**, no contra el **resultat del merge** dels dos.
- Dues branques poden ser correctes per separat i **interaccionar malament** en combinarse (conflicte semàntic, ordre d'integració, divergència).
- Els tests locals/CI de cada branca no són el mateix que el **merge build**. Cal **buildar sempre el resultat del merge**, no cada branca per separat.

> [!tip] Idea d'examen: *green PR ≠ green merge*. CI ha de construir el merge resultant.

---

[[02-Part2-1-Build-vermell]] · [[Exercicis/_Index|Índex d'exercicis]]
