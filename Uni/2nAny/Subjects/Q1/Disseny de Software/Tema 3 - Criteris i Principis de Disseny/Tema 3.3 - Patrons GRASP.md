---
assignatura: DS
tags:
  - tipus/teoria
  - assignatura/DS
---

# Tema 3.3 - Patrons GRASP

## Per a cada Criteri d'aceptació idetnitifcat ==es defineix un test d'acceptació==
- GRASP, Què descriu? — principios para asignar responsabilidades a las clases en el diseño de software.
- Què són les responsabilitats d'un objecte? — Quines són les seves obligacións(Què fer) per donar resposta als events
- **Q:** Quins tipus de responsabilitats pot tenir un objecte?
  - Doing — Fa alguna cosa sobre l'objecte o controla/Coordina objectes
  - Knowing — saber sobre els atributs de l'objecte o asociar, o saber què fer amb cada dada
- **Q:** Sigles GRASP
  - G — General
  - R — Responsibility
  - A — Assignment
  - S — Software
  - P — Patterns
  - És a dir: Com hem de distribuir les responsabilitats i qui tipus d'objectes fer per solventar això
- **Q:** Critersi Grasp
  - Baix acoblament / Alta cohesió — Evitar que depengui de classes o evitar que classes depenguin d'ell, amb una idea molt clara i concreta sobre què fa
  - Expert en Informació — Responsabilitat de saber de tot de una classe
  - Creador — Responsabilitatde crear, segons diferents patronss,  un tipus concret d'onjecte
  - Controlador — No és un objecte de la vista, relaciona les diferents capes i simplement gestiona, ell no sap res
  - Fabricació Pura — Element per nomes guardar informació (crea classes, però nomes amb fins de guardar info)
  - Indirecció — En comptes de comunicar molts objectes entre ells, fer un de central que els comuniqui
  - Polimorfisme — mateix mètode per varies classes o amb varis implementacions
  - Variacions Protegides
