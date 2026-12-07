---
assignatura: PAE
tags:
  - tipus/moc
  - assignatura/PAE
---

# PAE — MOC

Índex de les notes importades de RemNote (2n any, 2n quadrimestre · microcontroladors MSP430). Una línia per nota, agrupades per bloc temàtic. Quan creïs una nota nova, afegeix-la a la secció que toqui.

## Teoria

- [[Temporizador A]] — Q&A sobre les línies `TIMER_A0->CTL` i `TIMER_A0->CCR[0]`

## Laboratori (preguntes)

- [[1-Leds]] — GPIO, interrupcions de switch i LEDs (LAB)
- [[2-Timers i Interrupcions]] — timers TAx, habilitació d'INT a 3 nivells, CTL/CCTL/CCR
- [[3-Clock i UART]] — ACLK/SMCLK, divisors de rellotge i UART
- [[Repàs - Projecte]] — repàs del projecte: sensors i comandaments de motors

## Registres i codi

- [[init_UART]] — configuració completa de la UART (UCA2CTLW0, baud rate, NVIC) + passos d'interrupció
- [[Fallos]] — errors i records freqüents (PxIN/PxOUT, `volatile`, `static`, watchdog)

## Pendents

- [ ] Revisar la imatge remota de `3-Clock i UART` (allotjada a S3 de RemNote) i baixar-la localment si cal
- [ ] `Temporizador A` s'ha creat a mà: l'arrel de RemNote no és un document i el conversor la rebutja (`--root "Temporizador A"` → error)
