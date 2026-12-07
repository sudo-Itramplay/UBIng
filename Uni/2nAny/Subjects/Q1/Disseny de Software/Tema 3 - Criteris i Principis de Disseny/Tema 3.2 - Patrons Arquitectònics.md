---
assignatura: DS
tags:
  - tipus/teoria
  - assignatura/DS
---

# Tema 3.2 - Patrons Arquitectònics

- LArquitectura d'un codi és ==El sistèma d'organització i estructura de components i connexions==
- **Q:** Enumera Alguns patrons Arquitectonics
  - Per capes-MVC
  - Cloud Architecture - Pensat per commandar una base de dades no centralitzada, gestiona la compartició de dades
- Quin és el principal problema de l'Arquitectura per capes? — La comunicació vista model quan tenim un usuari interaccionant amb aquesta
- **Q:** Com Solucionem El principal problema de l'Arquitectura per capes?
  - Aplicant com a solució diferents patrons (observer, strategy/Singleton, Composite)
    - ![](https://remnote-user-data.s3.amazonaws.com/wf5FbESqbXEvcjlx4j7itL8yg_ssQ2MH6SbiKCFEZSM9i1gt8Q-HN86v7x9mbsHC2H4GucKLxxSkE2lWGgT3BPFatFFcTxNVruApCcf8CxhPF1G9r3DIE1xF4nALVTfW.jpeg)
- **Q:** Com es divideix una Arquitectura per capes típica (explica què fan)
  - Capa presentació (Vista) — Es la capa que interactúa con el usuario, mostrando la información, delega tasques al controlador
  - Capa d'Objectes de domini(Model) — S'encarrega de tenir objectes amb la seva pròpia informació
  - Capa de Llògica(Controlador) — S'encarrega d'emmagatzemar la llògica del programa i de gestionar les peticions
  - Capa de persistència (DAO)→S'encarrega de gestionar l'emmagatzematge de dades i la comunicació amb la base de dades (encapsula les Operacions CRUD i sol ser poc flexible, rigid i viscos)
- Què significa DAO? — Data Acces Object
- **Q:** Quins participants té la capa de persistència?
  - DAO interface
  - DAO implementació-Defineix la implementació sobre la BASE DE DADES
  - object - Element que emmagatzema les dades estretes del DAO
  - ![](https://remnote-user-data.s3.amazonaws.com/CO5tz4lzNJ4bbVomIpKjHXUn2Vs8KeGbWBkJK72B0VjT7sukMZA3X1Zk5KFDglxMAFytTlpMGBlxelzfTqs3QzBfiIXf4rTMGrNYpv7aPy19LkYODglsavr0fXU7Gdt4.jpeg)
