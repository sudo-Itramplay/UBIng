---
assignatura: PIS
tags:
  - tipus/teoria
  - assignatura/PIS
---

# DDD

- DDD — Domain Driven Design
- **Q:** DDD distingeix els objectes del domi entre
  - Entitat — Productes amb identitat definits amb un atribut identificador únic (té sentit si l'identifiquem nomes amb el UUID (universal, unique, identifier. valor de 128bits)
  - Objecte de valor — Objecte sense identitat única, necessiten ser definits per més d'un element (Preu té quantitat i Divisa)
### Agregats
  - Un agregat és — Conjunt d'objectes que tractem com a unitat, establint l'agregat com a frontera de consistència
  - L'arrel d'un agregat és ==El punt d'entrada del agregat, fent aquest les comunicacions necessaries==
  #### Regles per a la definició d'un agregat
    - Ha de tenir una ==entitat arrel==  per encapsular-ne el comportament
    - poden incloure  ==diferents objectes de valor i entitats==
    - Diferents agregats poden compartir diferents ==objectes de valor==  però no ==entitats==
    - cap dels seus elements pot tenir ==referència(atribut) a una entitat==
    - si una entitat NO arrel necessita ser accessible des de fora — Aquesta passarà a ser arrel d'un nou agregat, per mentenur l'enllaç farem ús del ==objecte de valor (ProducteID)==
    - Intentar fer-los ==tant petitscom sigui possible==
### Serveis de Domini
  - **Q:** Els serveis de Domini són
    - objectes que implementent comportaments que dins dels agregats no tenen un sentit clau
    - S'encarreguen de fer persistir els agregats
    - No tenen estat
- ![](https://remnote-user-data.s3.amazonaws.com/dznIKv4TAaAbdfjmYYpFk1X8Ok65P6IE9X_Ypi1zhvMj7UGf4wOv4hdX531bjo_WTm4k4GP5Rj6-tCLVd62x_OEqir8ya_2g9dsVf24ETWuLO9YGeVGbSUYmUOkjv11O.jpeg)mira que company té compID i JobID i viceversa
