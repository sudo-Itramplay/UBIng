---
assignatura: PAE
tags:
  - tipus/parcial
  - assignatura/PAE
---

# Fallos

- Com es diu la rutina per a un timer? — TAn_Bitpin_IRQHabdler. TA1_0_IRQHandler
- Com es diu la rutina d'interrupció d'un GPIO — PORTn_IRQHandler
- **Q:** Què 3 coses has de configurar en un Timer?
  - Timer_A0->CTL
  - Timer_A0->CCR[0]
  - Timer_A0->CCTL[0]
- **Q:** Com es configura CTL?
  - TIMER_A_CTL_"option"
    - ID_ _1
    - SSEL_ _ACLK
    - CLR
    - MC_ _UP
- Com es configura CCTL — TIMER_A_CCTLN_CCIE
- PxIN -> nomes lectura
- PxOUT -> nomes escriptura
- stop_watchdog_timer();
- NVIC_EnableIRQ(TA0_0_IRQn);
- volatile -> es guarda en tot el codi
- Static-> s inicia un cop, dsps es guarda. Nomes en aquella funció
