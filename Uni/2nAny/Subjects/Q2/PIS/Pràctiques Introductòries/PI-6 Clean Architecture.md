---
assignatura: PIS
tags:
  - tipus/practica
  - assignatura/PIS
---

# PI-6 Clean Architecture

## Arquitectura neta
  - **Q:** Capes (moduls)
    - Domain
    - Features
    - Data
    - Presentation
  - les capes interiors tenen un nivell d'abstracció ==més alt==
  - DIP — Dependency Inversor
  - **Q:** En Clean architectur es vol permetre el flux de control ==de dins cap a fora mantenint la dependencia d'afora cap adins==
    - Per aconseguir-ho es== Defineix una abstracció (com una interfície a Java) que la capa EXTERIOR ha D'IMPLEMENTAR==
  - ![](https://remnote-user-data.s3.amazonaws.com/br0ne-M9WY4gBtXFS7Z718mOeHdBS0DNROHpdspLPbtlWE7Pkqca7RJ6udJ2velqpLSAKz8AXd_gJTQt7quzzykOXHP-wR_TQHhnaI9YnBZUpcIvXpfhNoZTfcKvkaHZ.jpeg)
  ### Capes
    #### Domain
      - **Q:** Entitat
        - id únic
        - Les referències a objectes no són vàlides, ja que cada cop escrea un nouobj
      - **Q:** Objectede valor
        - No tenen id
        - id equival al CONJUNT dels atributs
        - Són immutables
        - Price (amount, currency)
          - ‒>A price, per exemple, hauriem de crear un nou obj. si volem canviar-li el preu
      - **Q:** Agregat
        - Agrupació conceptual d'entitats i VO
        - ‒>Com que els VO són immutables si poden ser compartits per diferents agregats
      - **Q:** Serveis
        - Implementen la lògica entre agregats
    #### Features
      - **Q:** Casos d'ús
        - Serveis exposats al user
        - poden delegar en altres casos d'ús
        - E nom és MOLT descriptiu del que fa
      - **Q:** Abstraccions dels casos d'ús
        - Mini casos d'ús per ajudar a la testabilitat d'aquests
        - Poden ser MOCK simplement per això, facilitar-ne el testeig.
        - Pot trencar regla dependencia
      - **Q:** Model de petició
        - objectes tipus contenidor per encapsular el pas de paràmetres
        - Per retornar variables més complexes que les primitives, col·leccions o DO
      - **Q:** Abstraccions del gateway
        - Gateway és mecanisme de sortida (Repositoris o API)
        - pel control d'aquests
    #### Presentation
      - **Q:** Objectes de presentació
        - classes sense comportament
        - per respresentar info dels OD
        - es fan servir mappers
    #### Data
      - **Q:** Gateways
        - repositori per se
      - **Q:** DTO
        - classes contenidor per carregar-hi dades
  ### Injecció de Dependències
    - La injecció de Dependencies és — la pràctica de crearncomponents i passar-los a altres components com a paràmetres de constructor
    - el que s'injecta són ==les abstraccions==
    - **Q:** injectarem
      - repo al cas d'us
      - cas d'us a altres cas d'us
      - casd'us al model de vista
      - injectarem al controlador
