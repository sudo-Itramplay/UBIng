---
assignatura: PAE
tags:
  - tipus/teoria
  - assignatura/PAE
---

# Temporizador A

- **Q:** TIMER_A0->CTL = TIMER_A_CTL_ID_3 | TIMER_A_CTL_SSEL__SMCLK | TIMER_A_CTL_CLR | TIMER_A_CTL_MC__UP; Explica què fa aquesta linia
  - Configura del timer A0
    - Id_3, que es fa una divisió entre 2³ a la freqüència del timer configurar
    - Es selecciona el SMCLK com a timer
    - Es  neteja qualsevol flag(?)
    - especifiquem que el mode del timer serà UP
- **Q:** Què fa: TIMER_A0->CCR[0] = 2400; (Suposa SMCLK)
  - Posa nvell comparació
  - Si va a 24MHZ, i necessitem que vagi a 10 KHz (1ms)
