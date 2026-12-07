---
assignatura: PIS
tags:
  - tipus/teoria
  - assignatura/PIS
---

# Arquitectura Neta

- Arquitectura — Manera d'organitzar el codi
- **Q:** Característiques de la Arquitectura Neta?
  - Estructura per capes
  - Identificació de nivells d'abstracció i estabilitat
  - Regla de dependència
  - Testabilitat millorada
  - Expressivitat del propòsit
- Estructura per capes — Separació de responsabilitats (al centre lo important)
- Identificació de nivells d'abstracció i estabilitat — Al centre el nivell d'abstracció major i menys proper a canvis
- Regla de dependència — Les interiors no depenen de les exteriors
- Testabilitat millorada — Les capes interiors es poden testejar sense les exteriors
- Expressivitat del propòsit — mitjançant definició de classes que representen casos d'ús
- **Q:** Capa interior (Entitat/Negoci)
  - No és específica de l'aplicació sinó del negoci
  - el que aporta valor al negoci
  - Objectes de domini
- **Q:** Capa 2a (Casos d'ús)
  - Coordina i deleguen en els objectes del domini
  - deleguen en altres casos d'ús
  - Segueixen patró façana/comanda
  - orientats al user
- **Q:** Capa 3a (Adaptadors)
  - Traductors de crides
  - transformadors de dades
- **Q:** Capa 4a(Infraestructura)
  - Implementen mecanismes per passar info per el GUI al de codi i viceversa
  - Depen de tecnologies externes (Bases de dades/API)
- ![](https://remnote-user-data.s3.amazonaws.com/zE1Ei-4nffNqiOFQxv837-QsfF-iIquTW9qrIjoDj-yI8_nDCZ5_9pEEFNUu3_NgXxPO41W5wZPSgacAgLWEQUUSyRie5ZChRQpoGd4HPDIt7Hh00DGrQecIPN8y-qS8.jpeg)
### Conceptes clau
  - Frontera — Separació entre capes
  - Regla de dependència — La dependènciaha d'anar cap adins, una capa interior no pot dependre de la exterior
  - Flux de control — Delimita què demana a qui (Paralel i = sentit i el nivel d'abstracció (ha d'apuntar cap adins)
  - DIP — Principi inversió de dependències(per mantenir la estabilitat)
