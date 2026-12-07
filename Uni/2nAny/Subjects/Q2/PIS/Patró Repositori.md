---
assignatura: PIS
tags:
  - tipus/teoria
  - assignatura/PIS
---

# Patró Repositori

- Prové del DDD (Domain- driven design)
- Patró Repositori — Patró de disseny estructuralque defineix una abstracció per aïllar:
 la llògica de negoci(domini) de la llògica de persistència(dades)
- els repositoris s'encarreguen de ==la persistència dels agregats==  per mitjà de ==l'abstracció peer part dels serveis de domini==
- **Q:** Existeixen dues variants del Patró Repositori
  - Específic
  - Genèric
#### Patró Repositori Específic
  - defineix — Abstracció(interfície) per cada entitat(arrel d'agregat) amb mètodes d'obtenció
#### Patró Repositori Generic
  - defineix — Abstracció(interfície) comuna que tot repositori ha d'implementar
#### Repositori vs DAO
  - **Q:** Repositori, propietats
    - Accesible des de la capa Domini
    - Opera directament amb els agregats
    - més allunyat de l'estructura de la base de dades
    - més flexible, en termes comportament
  - **Q:** DAO, propietats
    - No accessible des de la capa de domini
    - No opera amb unitats de persistència
    - Més proper a la BD
    - Estrictament CRUD
