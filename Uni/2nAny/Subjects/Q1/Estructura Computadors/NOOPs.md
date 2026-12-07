---
assignatura: EC
tags:
  - tipus/teoria
  - assignatura/EC
---

# NOOPs

- RETARDS DE CADA ELEMENT:
  - Lectura escriptura en dif cicle — afegeix 1 noop
  - DFP — treu de 1 a 2 noops (depen lectura /escriptura)
  - **Q:** Què passa si no es pot escriure/llegir ni hi ha DFP
    - Que s'afegeixen 3 noops, fins que WB no s'ha executat del tot
    - La dada no es pot llegir fins passat wb (3noops)
    - Amb branch no es pot llegir fins passat exe pq el branch va de x a mem directe
