---
assignatura: PAE
tags:
  - tipus/teoria
  - assignatura/PAE
---

# init_UART

- void init_uart(void)
{
    UCA2CTLW0 |= UCSWRST;                // Pone la USCI en reset
    UCA2CTLW0 |= UCSSEL__SMCLK;          // Selecciona SMCLK como fuente de reloj
    UCA2MCTLW = UCOS16;                  // Habilita oversampling
    UCA2BRW = 3;                         // Divisor para 500 kbps
    Port_UARTx_SEL0 |= BIT2 | BIT3;      // Configura P3.2 (RX) y P3.3 (TX)
    Port_UARTx_SEL1 &= ~(BIT2 | BIT3);   // Configura P3.2 y P3.3 como UART
    P3DIR |= DIR_UART;                   // Configura P3.0 como salida (dirección)
    P3SEL0 &= ~DIR_UART;                 // Configura P3.0 como I/O digital
    P3SEL1 &= ~DIR_UART;                 // Configura P3.0 como I/O digital
    P3OUT &= ~DIR_UART;                  // Modo recepción inicial (RX)
    UCA2CTLW0 &= ~UCSWRST;               // Saca la UART del reset
    EUSCI_A2->IFG &= ~EUSCI_A_IFG_RXIFG; // Limpia bandera de recepción
    EUSCI_A2->IE |= EUSCI_A_IE_RXIE;     // Habilita interrupción de recepción
    NVIC->ICPR[0] |= 1 << ((EUSCIA2_IRQn) & 31); // Limpia interrupciones pendientes
    NVIC->ISER[0] |= 1 << ((EUSCIA2_IRQn) & 31); // Habilita interrupciones de UART
}
## ***== Explicació ==***
#### Passos Configuració
  - Posar USCI reset (impedim rebre/enviar dades no desitjades)
  - Seleccionar font de Rellotge
  - Habilitar Oversampling
  - Configurar Baud Rate
  - Configurar GPIO de UART
  - Configurar Direcció
  - Treure Reset
#### Passos Interrupció
  - Netegem Bandera (nivell pin)
    - EUSCI_Ax->IFG &= ~EUSCI_A_IFG_RXIFG; //Netegem Bandera
  - **Q:** Habilitem Interrupcions  (nivell pin)
    - EUSCI_Ax->IE &= ~EUSCI_A_IE_RXIFG; //Deshabilitem I
  - NVIC
    - Netegem Interrupcions  (nivell port)
      - NVIC->ICPR[0] |= 1 << ((EUSCIA2_IRQn) & 31); // Limpia interrupciones pendientes
    - Habilitem Interrupcions (nivell port)
      - NVIC->ISER[0] |= 1 << ((EUSCIA2_IRQn) & 31); // Habilita interrupciones de UART
### Passos Configuració
  ##### Protecció Inicial
    - Posem UART mode reset per evitar rebre/enviar dades
    - UCA2CTLW0 |= UCSWRST; // Pone la USCI en reset
  - **Q:** Config UART
    - **Q:** Seleccionem font de rellotge
      - Important per despres calcular el Baud Rate
      - Reccorda que el SMCLK no ha de pq estar a 24MHz
      - UCA2CTLW0 |= UCSSEL__SMCLK; // Selecciona SMCLK como fuente de reloj
    - **Q:** Habilitem Oversampling (nº mesures per a cada bit)
      - amb UCOS16 prenem 16 mostres per cada bit ⇒Millora Tolerància al soroll
      - UCA2MCTLW = UCOS16; // Habilita oversampling
    - **Q:** Establim Baud Rate
      - Aquest registre conté el divisor exacte del Baud Rate
        - Baud Rate — indica numero de simbols per segon (canvis de simbol), quanta info s'envia per segon. Aquí Simbols segon equival a bps
      - Per saber què dividir
        - $N= \frac{24,000,000}{500,000} = 48$ Tenim SMCLK a 24MHz, volem baud de 500kbps UCAxBRW ha d'estar a 48
        - Per tenir UCAxBRW = 3 vol dir que SMCLK ha d'estar a 15.000 MHz
      - UCA2BRW = 3; // Divisor para 500 kbps
  ##### Configuració de Pins
    - Configurar Rx, Tx
      - SEL del GPIO
      - DIR del GPIO
      - Igual que un Switch
      - P3DIR |= DIR_UART; // Configura P3.0 como salida (dirección)
P3SEL0 &= ~DIR_UART; // Configura P3.0 como I/O digital
P3SEL1 &= ~DIR_UART; // Configura P3.0 como I/O digital
P3OUT &= ~DIR_UART; // Modo recepción inicial (RX)
  ##### ReActivació del Mòdul
    - Treiem el mode reset per tal que pugui funcionar correctament
    - UCA2CTLW0 &= ~UCSWRST; // Saca la UART del reset
