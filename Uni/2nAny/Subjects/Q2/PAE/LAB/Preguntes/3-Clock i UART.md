---
assignatura: PAE
tags:
  - tipus/practica
  - assignatura/PAE
---

# 3-Clock i UART

- UART  (Sigles) — Universal Asincronous Reciever Transmiter
- Quí s'encarrega de processar en protocol asíncron entre codi i placa és la — USCI
- USCI (Sigles) — Universal Serial Communication Interface
- Les UART estàn programades com a ==USCI==
- La placa té ==4== USCI que poden funcionar com a UART
- UCAx és la nomenclatura de les USCI
- Què és una UCS? — Unified Clock System
- **Q:** Quines 3 fonts de rellotge hem de configurar mitjançant la UCS?
  - MCLK — Master Clock (Per a CPU)
  - SMCLK — Secondary Master Clock
  - ACLK — Auxiliary Clock
- Amb quin mètode inicialitzem la UCS a la pràctica? — Amb init_ucs_24MHz, i intenta unificar tots els clocks⇒Serveix per garantitzar que tot funciona de manera unificada, i per tant síncrona
- **Q:** COm configuraries un Timer pq vagi a 1ms?
  - ![](https://remnote-user-data.s3.amazonaws.com/edoy3HyqVoCPfQGk6Cck-36XGJ9GaygCB6g7sVtV3yYclQqvudqj1VgCa79FLTD8nK92bsGIJ24rxDPsQQBe9VSUud6Mm6P4Li_B_9XVykE1sEKkf71Ce7sEylxj4k05.png)
  - - // Divisor de reloj (/8)
- TIMER_A0->CTL = TIMER_A_CTL_ID__8 | ... // ID__8 divide SMCLK entre 8
- TIMER_A0->CCR[0] = (3000000 / 1000) - 1; // SMCLK efectivo = 3 MHz→1 ms
