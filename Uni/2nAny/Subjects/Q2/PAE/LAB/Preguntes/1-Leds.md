---
assignatura: PAE
tags:
  - tipus/practica
  - assignatura/PAE
---

# 1-Leds

- Els Pins del GPIO( ==General Prupose input output== )estan agrupats en Ports, de ==8 pins cadascú==
- **Q:** Com es configura un GPIO?
  - Switch
    - Amb PxDIR (Direction)Indica si aquests seràn entrada o sortida
    - Amb PxSEL0 i PxSEL1 decidim el mode de funcionament
    - Amb PxREN decidim si el controlador anirà amb pullup o pulldown
  - LED
    - PxDIR
  - Final (pels 2)
    - LED PxOUT = 0 (apagat)
    - SWITCH PxOUT = 1(no activat, anem amb pullup a la MSP)
    - Extra
      - //Configuramos botones i LED vermell
    //***************************

    //LED vermell = P1.0
    P1DIR |= LED_V_BIT;      //El LED es una sortida (1)
    P1OUT &= ~LED_V_BIT;     //El estat inicial del LED es apagat

    //BOTONS
    P1SEL0 &= ~(BIT0 + BIT1 + BIT4 );    //Els polsadors son GPIOs
    P1SEL1 &= ~(BIT0 + BIT1 + BIT4 );    //Els polsadors son GPIOs

    //Bot  S1 = P1.1 i S2 = P1.4
    P1DIR &= ~(SW1_BIT + SW2_BIT );    
//Un polsador es una entrada
    P1REN |= (SW1_BIT + SW2_BIT );    
//Els posem a 1, seleccionant pullup (0 == polsat)
    P1OUT |= (SW1_BIT + SW2_BIT ); 
//Els posem com a "No apretats" == 1
    
    //AIxò per habilitar interrupcions de switch
    P1IE |= (SW1_BIT + SW2_BIT );      //Interrupcions activades
    P1IES &= ~(SW1_BIT + SW2_BIT );    // amb transicio L->H
    P1IFG = 0;                  // Netegem les interrupcions anteriors
- **Q:** Què fa PxDIR? Quines opcions tenen?
  - És un Registre que Cada port, Del Port 1 ⇒10
  - DIR⇒Direction
  - Diu si el pin és d'entrada o sortida
  - 0 — Entrada (switch)
  - 1 — Sortida (LED)
- **Q:** Què fa PxREN? Quines opcions tenen?
  - És un Registre que Cada port, Del Port 1 ⇒10
  - REN⇒Resistor Enable
  - Determina si el SWITCH estarà en pullup o pull down
  - pulldown — (0) quan NO hi ha corrent es llegeix 0 . Es conecta a GND (ground)
  - pullup — (1) quan NO hi ha corrent es llegeix 1 (Es conecta a VCC)
- **Q:** Què fa PxIE? Quines opcions tenen?
  - És un Registre que Cada port, Del Port 1 ⇒10
  - IE⇒Interrupt Enable
  - Diu si el pin pot llençar o no interrupcions
  - 0 — No pot
  - 1 — Pot
- **Q:** Què fa PxIES? Quines opcions tenen?
  - És un Registre que Cada port, Del Port 1 ⇒10
  - IES⇒Interrupt Edge Select
  - Diu quan es llença la interrupció si de 1⇒0 o al passar de 0⇒1
  - 0 — Es dispara quan és 0
  - 1 — Salta quan és 1
- **Q:** Què fa PxIFG? Quines opcions tenen?
  - És un Registre que Cada port, Del Port 1 ⇒10
  - IFG⇒Interrupt Flag G?
  - És el registre que conte TOTS els vector d'interrupcions, té enregistrades les interrupcions per les que ha de passar
  - Si ho deixem a 0 (P1IFG = 0) Netegem totes les interrupcions que hi ha
- **Q:** Què fa PxIV?
  - És un Registre que Cada port, Del Port 1 ⇒10
  - IV⇒Interrupt Vector
  - És el vector d'interrupcions, Indica d'on ve la interrupció
  - **Q:** Normalment se l'indica amb un flag:
    - uint8_t flag = P1IV;
- Per a què serveix el pullup/Pulldown — Per a habilitar una resitència que permet eliminar les fluctuacions degut al soroll electromagnètic
- A la placa fem servir pullup o pulldow? — Pullup
- Per la placa, quin voltatge és el seu llindar per definir que la entrada és 1 digital? — 3,3V
- **Q:** Com habilitar Interrupcions del switch?
  - P1IE |= (SW1_BIT + SW2_BIT );      
//Interrupcions activades

    P1IES &= ~(SW1_BIT + SW2_BIT );    
// Defineix quan es tira Interrupció, si quan == 1 o 0
//En aquest cas (P1IES == 0 ----> Low->High) es dispara quan és 0, en flanc de BAIXADA

    P1IFG = 0;   
//Netegem flags (Interrupcions pasades)
- Quin Registre de Port hem de fer servir per saber quin pin està llençant una interrupció? — PxIV (Interrupt Vector)
- **Q:** Com ha d'estar distribuit un Interrupt Handler per a un Switch?
  - void PORT1_IRQHandler(void)
{
    uint8_t flag = P1IV;
    P1IE &= ~(SW1_BIT + SW2_BIT );

    switch (flag)
    {
    case SW1_INT:
        break;
    default:
        break;
    }

    P1IE |= (SW1_BIT + SW2_BIT );
}
