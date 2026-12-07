---
assignatura: DS
tags:
  - tipus/teoria
  - assignatura/DS
---

# Tema 3.4 - Patrons SOLID

- Com evitem que el nostre codi tingui males olors? — Patrons Solid
- **Q:** Que defineixen les sigles SOLID
  - S-Single Responsability
  - O-Open/Closed Principle
  - L-Liskov Substitution
  - I-Interface Segregation
  - D-Dependency Inversion
- **Q:** Descriu El principi S
  - Single Responsability
  - Per mantenir la alta cohesió farem classes amb idees MOLT concretes i clares, nomes tindran UNA responsabilitat (Ja sigui crear, ordenar, enviar, ...)
- **Q:** Descriu El principi O
  - Open Closed
  - els mòduls(classes, funcions, operacions) haurien de ser
    - Open a noves extensions
    - Closed a modificacions
  - Ús correcte del polimorfisme
- **Q:** Descriu El principi L
  - Liskov Substitution
  - El principi L estableix que els objectes d'una classe derivada han de poder substituir els objectes de la classe base sense alterar el comportament del programa.
- **Q:** Descriu El principi I
  - Interface Segregation
    - Consta de dividir les interfícies en petites per tal que s'adeqüin al context
    - Sempre, una classe que implementi una interfície, ha de implementar TOTS els mètodes
- **Q:** Descriu El principi D
  - Dependency Inversion Principle
  - Mòduls d'alt nivell no depenen de mòduls de baix nivell
  - Ambdues depenen d'abstraccions
  - Les abstraccions no depenen dels detalls
  - Els detalls depenen de les abstraccions
