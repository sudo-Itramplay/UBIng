---
assignatura: DS
tags:
  - tipus/teoria
  - assignatura/DS
---

# State

- Tipus de Patró? — de Comportament
- **Q:** En què consta el Patró State?
  - Permet a un objecte alterar el seu comportament segons sigui el seu estat
    - Encapsulació de l'estat d'un objecte
    - Transició entre estats
    - Comportament dinàmic segons l'estat
    - Interfície per a diferents estats
    - Separació de la lògica de l'estat del context
- **Q:** Diferències entre State i Strategy?
  - Strategy
    - Diferents mètodes per a diferents classes
    - Normalment nomes hi ha una strategia per context
    - La estratègia la canvia el client
  - State
    - Conjunt de comportaments encapsulats
    - El client coneix poc o gens dels estats del objecte
    - L'estat canvia al llarg del temps per reflexar el seu estat intern
