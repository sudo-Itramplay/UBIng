---
assignatura: DS
tags:
  - tipus/teoria
  - assignatura/DS
---

# Tema 3.1 - Introducció disseny (poc important)

- Un cop acabada la Especificació del programa, entrem al disseny
- **Q:** Perquè serveix un bon Disseny de Software?
  - Per manegar de forma fliable la complexitat del problema
  - per desenvolupament eficient, ràpid
  - Per escalar o alterar fàcilment en el futur
- Com es denominen les solucions genèriques a problemes de disseny? — Patrons
- **Q:** Com es descriu un Patró de Disseny?
  - Nom
  - Descripció
  - Solució - Descriu els elements que la constitueixen
  - Conseqüències
- **Q:** Tipus de Patrons
  - Arquitectura- ex Patro per capes (MVC)
  - Disseny - Per dissentar objectes (Façana, strategy)
  - Estils - Solucions de baix nivell orientades a la implementació (Singleton)
- Quin Patró d'Arquitectura s'ha vist a classe? — MVC model vista Controller
- Que fa la capa de Vista? — Dona la representació del model
- Que fa la capa de controlador? — Agafa l'entrada de l'usuari i li dona, traduida al model
- Que fa la capa de model? — Guarda la informació i llògica de l aplicacio
- **Q:** Quines dues parts té el model de disseny?
  - Esquemade classes de les dades(Estatic)
    - construcio de diagrames de classes que reumeixen la definició de les classes
  - Esquema de comportament(dinamic)
    - Construcció de diagrames d'interacció que respresenten com colaboren els objectes
- Què és un diagrama d'Interacció? — Diagrama amb objectes i les seves relacions, incloent-hi els missatges que s'envien entre ells![](https://remnote-user-data.s3.amazonaws.com/n_WBbwNDOITfc75RmXQwpmuA6kcAQTxTwS0KCsOtoUSc6jnU6ZuM7DzWcPHP8AKxl0FEq0DpUTxlff3vdJ4_T3cYUXwd7gFQBj5aB94x1Z0ki3A6hOoaD5JQEFB7bz9N.png)
- **Q:** De diagrames d'interacció n'hi ha de dos tipus
  - Diagrama de sequència (destaquen ordre temporal)
  - Diagrama de colaboració (destauen organització estructural)
  - ![](https://remnote-user-data.s3.amazonaws.com/QCQo8qjflvJf-1ypKj2E2FKvhmfy3YIIH_oCMRkqfOyWq1h0wrml6kpDfZ8QNaVIJBMkw6Nd1yFx4Pnkv-ozbvIJSONMnC1uk3V4ehxS4_M6gDPdzVtGTLWmEpWJfMZE.jpeg)
- Diagrama de Classes de Disseny — Ilustra les especificacions de cada classe (atribut i mètodes) i interfícies
- **Q:** Què denota un mal codi? (code smell)?
  - Rigidesa-L'impacte d'un canvi és imprevisible
  - Immobilitat-No es pot reutilitzar codi
  - Fragilitat-A cada canvi es trenca en llocs on no hi ha relacions conceptuals
  - Viscositat-Impossible canviar codi sense canviar disseny
- **Q:** Característiques del bon codi
  - Acoblament — Grau de connexió iconeixement d'altres classes
  - Cohesió — grau de relació i concentració de responsabilitats
  - Es busca acoblament baix(Idealment nomes depen d'ella mateixa), alta cohesio(Té concepte molt clar de què és el que fa amb pocs mètodes)
