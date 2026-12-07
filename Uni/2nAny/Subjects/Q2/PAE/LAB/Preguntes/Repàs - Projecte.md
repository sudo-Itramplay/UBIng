---
assignatura: PAE
tags:
  - tipus/parcial
  - assignatura/PAE
---

# Repàs - Projecte

### Algorisme
  - Mirem Sensors
  - **Q:** Hi ha paret frontal? — valor < 40
    - (NO HI HA)
    - calculem error (hi ha uns valors de distància a la paret dreta admesos)
    - si error > 3 — girar dreta
    - Si error < -3 — gira esquerra
    - avancem
  - Si si hi ha
    - Hi ha paret dreta?
      - En cas que si rotem 90º (Esquerra)
      - Busquem paret Dreta (while !paretDetectada())
        - ‒>Anem llegint
        - Davant i dreta? ⇒ Gir tancat esuqerra
          - Gir gradual esquerra sinò
  - Un cop fet això ⇒ Busquem paret a la dreta
### Algorisme Buscar Paret
  - Mentres no hi hagi paret dreta (Ha d estar entre certs valors)
    - avancem, girem dreta
      - En cas que frontal estigui molt aprop
      - 180
- Establecer distancia com,paracion
  - El que fem és establir una distància de 150 unitats, per augmentar la precisió
  - command⇒Obstacle detected compare
- MOURE motors
  - roda moure command⇒MovingSpeed
  - init_motors() -->CW Angle Limit (Posem tot a 0 pq no tingui limit⇒Rotacion continua)
