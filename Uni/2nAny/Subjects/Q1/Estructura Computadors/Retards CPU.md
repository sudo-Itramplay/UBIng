---
assignatura: EC
tags:
  - tipus/teoria
  - assignatura/EC
---

# Retards CPU

- RETARDS
  - **Q:** Reg Clk-to Q
    - t per estabilitzar una sortida un cop arriba clk
    - Sempre lectura
  - **Q:** Reg Setup
    - t per a que una entrada s'estabilitzi abans d'activar un  registre
    - Per escriptura
  - **Q:** Reg File Setup
    - t per a que una entrada s'estabilitzi abans d'activar TOT EL BANC de registre
    - Escriptura
  - Què limita el clk en singleCycle — Pel camí complet de la instrucció més lenta (Texe)
  - Què limita el clk en Pipeline — Per la ETAPA més lenta
