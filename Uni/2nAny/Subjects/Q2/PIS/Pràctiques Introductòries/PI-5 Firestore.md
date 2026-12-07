---
assignatura: PIS
tags:
  - tipus/practica
  - assignatura/PIS
---

# PI-5 Firestore

## Firestore (firebase)
  - És una DB de tipus — No relacional
  - Les dades estàn estructurades — segons col·leccions, documents i camps
  - Les bases de dades no relacionals s'estructuren segons — Taules d'identitat i de relació
  - Els camps d'un document a FB és com — Atributs d'una classe
  - **Q:** Els camps que pot contenir un document a FB són
    - Simples (str, int,...)
    - estructures (llistes, mapes i a vegades subcol·leccions)
  - FB es basa en la definició de tasques — CRUD asíncornes (Create, Read, Update, Delete) (Fa ús d'observes)
  - Que NO es pot guardar a FB — imatges
  - **Q:** Per pujar imatges a FB e spot fer
    - url a algun lloc
    - Storage
### Patró Repositori
  - Un repositori actua com — mediador entre Objectes de domini i la capa de persistència
  - Els objectes clients de la DB interactuen amb — interfície repositori
  - Els repositoris operen en nivel — Agregat‒> seguim patró agregat de DDD
### DTO
  - **Q:** DTO
    - Data transfer Object
    - objecte contenidor, nomes té dades
  - **Q:** Pq es farien servir?
    - lleuger i sense comportament (nomes getter)
    - Aplicació de GRASP, ja que per molt que variï la DB no causarà directaments canvis al DTO
  #### Conversió de Tipus
    - per passar de DTO⇒DomainObj — Crearem la classe DTOToDomainMapper d'una llibreria externa ON ES REQUISIT QUE ELS NOMS D'ATRIBUTS COINCIDEIXIN
