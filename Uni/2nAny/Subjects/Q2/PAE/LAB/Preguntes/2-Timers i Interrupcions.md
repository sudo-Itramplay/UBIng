---
assignatura: PAE
tags:
  - tipus/practica
  - assignatura/PAE
---

# 2-Timers i Interrupcions

### INFO PLACA
  - Com els GPIO, els timers, són tipus de ==perifèrics==
  - **Q:** La MSP432 té (de timers)
    - 4 timers TAx
    - 5 comptadors TAx.n
  - El Timers funcionen amb uns ==limits== els quals al arribar ==salta una interrupció==
  - **Q:** Què passa al sol·licitar/generar una interrupció?
    - Desem estat programa
    - s'identifica INT
    - es salta a la ISR (Interrupt Service Routine)
    - s'executa la ISR
    - es recupera estat del programa
    - torna a executar des del punt on s'havia quedt el programa
  - Les interrupcions són ==asíncrones== (respecte rellotge)
  - Per in/habilitar una INT hem de habilitar-ho a ==3 nivells==
### Habilitació INT (General)
  - **Q:** Primer Nivell
    - cada font d'interrupció té un bit d'habilitació
    - //Equivalent a TA0CCTL0 |= CCIE 
//(Interrupt Enble)
    TIMER_Ax->CCTL[n] |= TIMER_A_CCTLN_CCIE;
    //En cas de timer
    - PxIE |= (BITn); 
//En cas de SW, n equival al pin
  - **Q:** Segon Nivell
    - A nivell Perifèric
    - Habilitem NVIC
    - Tot perifèric te la entrada NVIC per habilitar/deshabilitar TOTES les interrupcions del perifèric de cop
    - L'NVIC té "2 nivells" de 32 bits cadascun
      - NVIC[0] = del 0⇒31
      - NVIC[1] = del 32⇒63
  - **Q:** Tercer Nivell
    - A nivell global (microcontrolador)
    - En qualsevol moment podem inhabilitar totes les interrupcions amb:
      - _disable_interrupt()
      - _enable_interrupt()
    - Aquesta és la que s'habilita últim, ja que primer configurem totes les interrupcions una a una pq no saltin per tal de que no passi res abans d'hora
  - **Q:** "Quart Nivell" (No és un nivell per-se, però cal tenir en compte
    - Crear/Escriure la seva ISR
    - En cas que ens oblidessim, al saltar la interrupció, es faria el Default_Handler(), el qual és un bucle infinit del que no sortiria.
    - Es fa per evitar mals majors
### CONCRET
  - **Q:** Com habilitem una Interrupció a primer Nivell d'un **timer**?
    - Habilitant el seu respectiu TAxCCTL a 1 (A prior és només un bit)
    - **Q:** Maneres de fer-ho
      - ⇒x=número de timer
      - n⇒interrupció que volem configurar
      - TAxCCTLn |= CCIE 
 //A la practica TA0CCTL0
      - TIMER_Ax->CCTL[n] |= TIMER_A_CCTLN_CCIE;//És així
//x Equival al timer
//n És la interrupció que volem confg
  - **Q:** Com habilitem una Interrupció a primer Nivell d'un **LED**?
    - Habilitant el seu respectiu PxIE a 1
    - PxIE |= (BITn); 
//n equival al pin, x equival port
  - **Q:** A quines freqüències funcionen el ACLK i SMCLK en MSP432?
    - ACLK — 32768 Hz (Nomes dir 32.000Hz)
    - SMCLK — 24MHz
### PRÀCTICA 3
  - **Q:** Quins registres té un TIMER?
    - CTL
    - CCTL
    - CCR
  - Explica què fa cada registre
    - **Q:** CTL
      - Control Register
      - Registre de Control principal
      - Configura:
        - 1-Tipus de rellotge
          - SMCLK ⇒sub main clock
          - ACLK ⇒Auxiliar clock
        - 2-Divisor de frèquència en base n
          - ID
          - TIMER_A_CTL_ID__1
          - ID__1 ==divide por 2).==
        - 3-Mode Operació
          - MC
          - Modes:
            - ==- Stop: MC=00==
            - ==- Up: MC=01== ⇒==El contador incrementa desde 0== ==hasta el valor definido en== **==CCR[0]==**==, luego se reinicia a 0==
            - ==- Continuous: MC=10== ⇒== incrementa desde 0== ==hasta el valor FFFF (màx num en 16 bits), no té en compte CCR== més que per llençar interrupció
            - ==- Up/Down: MC=11== ⇒de 0⇒CCR i de CCR⇒0 (onada)
        - 4-Reset
          - CLR
          - Per habilitar o deshabilitar interrupcions momentaniament
    - **Q:** CCR
      - Capture/Compare Register
      - Cada timer té varis CCR, indica a quin valor hem de comparar el timer pq tiri interrupció
      - Té dos modes
        - ==En modo== ==Compare, cuando el contador del Timer alcanza el valor en== CCR==, se genera una interrupción o se cambia un pin.==
        - ==En modo== ==Capture, guardan el valor del contador cuando ocurre un evento externo.==
      - Aquí  hem de jugar amb la freqüència per saber quan hem d'habilitar el què
      - TIMER_A0->CCR[0] = 2400; // Valor de comparación para CCR0
    - **Q:** CCTL
      - Capture Compare Control Register
      - Configura el mode de comportament de cada CCR
      - Basicament Habilita Interrupcions
      - Configura
        - Modo (capture/compare)
        - Habilita Interrupcions (CCIE)
        - Configura PWM
  #### CODI
    - Per les ISR
      - TIMER_A1->CCTL[0] &= ~TIMER_A_CCTLN_CCIFG;
//NEtegem bandera INterrupcions
//Pot haver saltat algun cop mentres feiem el codi, així reiniciem a 0
    - void init_timers(void)
{
    //TODO
    //Timer A0, used for red LED PWM
    //TIMER_A_CTL_ID__1 ==========> Fa una divisi� per 2 (si es canvies per 2 es faria per 4)
    //TIMER_A_CTL_SSEL__ACLK =====> ACLK -- TASSEL_1 -- Reloj de baja frecuencia (32.768 kHz)
    //TIMER_A_CTL_CLR ============> Mode compare
    //TIMER_A_CTL_MC__UP =========> Posem mode up, que va de 0-->TAxCCR0(variable) i es reinicia a 0


    TIMER_A0->CTL = TIMER_A_CTL_ID__1 | TIMER_A_CTL_SSEL__SMCLK | TIMER_A_CTL_CLR
            | TIMER_A_CTL_MC__UP;



    //
    //Equivalent a TA0CCR0 (Crec) ===> �s el valor de comparaci�
    TIMER_A0->CCR[0] = 2400; //Si va a 24MHZ, i necessitem que vagi a 10 KHz (1ms)
    //Ha de contar 24 vegades per tenir un

    //Equivalent a TA0CCTL0 |= CCIE (Interrupt Enble)
    TIMER_A0->CCTL[0] |= TIMER_A_CCTLN_CCIE; //Interrupciones activadas en CCR0
- Què fa : TIMER_A0->CCTL[0] |= TIMER_A_CCTLN_CCIE; — Habilita Interrupcions al timer A0
- **Q:** El timer contarà de 0 ⇒CCR[0], sent aquest ==inclusive==
  - Per això,a la hora de configurar un timer, es sol fer $f - 1$
## COM CONFIGURAR FREQÜÈNCIES
  #### **Freqüència de SMCLK**
    - Suposem que **SMCLK = 3 MHz** (valor típic per defecte en MSP432).
    #### 2. **Calcul del valor de CCR0 (cada 1ms, suposem SMCLK = 3MHz)**
      - **Q:** Volem una interrupció cada 1ms — és a dir, cada **0.001 s**.
        - $\text{Nombre de cicles} = \text{Freqüència SMCLK} \times \text{Temps desitjat}$ $\text{CCR0} = 3 \times 10^6 \times 0.001 = 3000$
  - Això vol dir que si el timer comença a comptar des de 0, i parem a 3000, això són 3000 cicles = 1 ms.
  ### 🧾 Codi bàsic (en C)
    - #include "msp.h"

void setup_timerA0_1ms() {
    // Configurar SMCLK com a font de rellotge del timer
    TIMER_A0->CTL = TIMER_A_CTL_SSEL__SMCLK | // SMCLK
                    TIMER_A_CTL_MC__UP |      // Mode up (de 0 fins a CCR0)
                    TIMER_A_CTL_CLR;          // Netejar el contador

    // Valor per a generar 1 ms (amb SMCLK = 3 MHz)
    TIMER_A0->CCR[0] = 3000 - 1; // el comptador va de 0 a CCR0

    // Activar interrupcions per CCR0
    TIMER_A0->CCTL[0] = TIMER_A_CCTLN_CCIE;

    // Activar interrupcions globals
    NVIC_EnableIRQ(TA0_0_IRQn);
}

void TA0_0_IRQHandler(void) {
    TIMER_A0->CCTL[0] &= ~TIMER_A_CCTLN_CCIFG; // Esborrar flag
    // Codi que s'executa cada 1 ms
}
