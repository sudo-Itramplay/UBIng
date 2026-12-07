---
assignatura: DS
tags:
  - tipus/teoria
  - assignatura/DS
---

# Strategy

- Tipus de Patró? — de Comportament
- **Q:** En què consta Strategy?
  - En crear mètodes que puguin ser dnàmics a base de crear Estratègies
    - Permet canviar el comportament d'un objecte en temps d'execució.
    - Permet encapsular algorismes i fer-los intercanviables.
    - Proporciona una interfície comuna per a diferents estratègies.
  - Hi ha una classe context, que és amb la que ens comuniquem, que crea el tipus d'estratègia que vulguem quan vulguem i té un mètode comú a les strategys per fer el mateix, però diferent (Calcula ruta TMB, metro, avio)
