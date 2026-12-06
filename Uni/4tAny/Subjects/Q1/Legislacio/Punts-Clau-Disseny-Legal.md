---
id: Punts-Clau-Disseny-Legal
aliases:
  - Punts clau disseny legal
  - Checklist web legal
  - Checklist 10 punts web
  - Regla de les dades
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: 2026-11-28
---

# Checklist — 10 punts per validar una web / app

Nota de butxaca per a l'examen. **Context curt** i després **el checklist** per repassar un enunciat de disseny (web, app, formulari).

## Context: la regla bàsica

Tot depèn d'una sola pregunta: **les dades arriben a l'empresa?**

- **No arriben** (es queden al dispositiu de l'usuari) → l'empresa no tracta res → l'RGPD no li diu res.
- **Arriben** → hi ha tractament → cal base de legitimació i complir els principis.

> [!warning] La trampa del "on-device"
> El moment que l'app parla amb el servidor (tiles, analytics, logs d'errors) arriba la **IP** → dada personal → ja tractes. "On-device" de veritat = funciona **sense enviar res**.

I el model del diari: consentiment **lliure** = l'usuari que diu **no** no perd el servei bàsic (llegir sense compte + opció de pagar subscripció). La xarxa social falla aquí (art. 7.4).

---

## Checklist

### De T3 — el que pregunta el profe

1. **Transparència (arts. 13-14)**: política de privacitat amb **responsable**, **finalitat i base legitimadora per a cada tractament** (regla d'or del profe: cada tractament independent, no en paquet), **termini de conservació**, destinataris, drets i com retirar el consentiment. És exactament el que falla als dos formularis de la PAC (Kutxabank/Dojo).
2. **Drets ARSULIPO exercibles de veritat**: canal per exercir accés/supressió/limitació/portabilitat/oposició, respondre en termini, i dir que pots reclamar a l'autoritat de control (AEPD). El Dojo Tarraco falla aquí: només informa **3 de 6** drets.
3. **Minimització als formularis (art. 5.1.c)**: si el contacte només necessita email + missatge, no demanis telèfon ni data de naixement.
4. **Limitació de conservació (art. 5.1.e)**: logs, IPs i dades de newsletter amb **termini concret** i esborrat real ("el menor temps possible").
5. **Seguretat (art. 32) + protocol de bretxes**: mesures tècniques i organitzatives; bretxa amb risc → **AEPD en 72 hores**; risc alt → també als interessats. Sanció **10 M€ / 2 %** (la que el profe va marcar).
6. **Menors**: si l'audiència pot ser **<14 anys**, consentiment dels titulars de la potestat parental (art. 8 RGPD — probablement "la una cosa" espanyola).
7. **Encarregats**: hosting i proveïdor de correu tracten per compte teu → **contracte amb contingut mínim, un per tractament** (literal de classe6).
8. **Cookies**: les pròpies estrictament necessàries **no calen consentiment**; analytics i tracking **sí**, amb acció afirmativa i rebutjar tan fàcil com acceptar. (No desenvolupat al temari, però el "control de comportament (cookies)" de l'art. 3.2.b sí que surt als apunts.)

### Fora de protecció de dades, però del temari

9. **T4 — PI del contingut**: penjar imatges/textos/fonts a una web activa **reproducció + comunicació pública alhora** → cal llicència o excepció per a **cada dret**. I si fas scraping, **robots.txt obliga** (classe8).
10. **T2 — la subscripció en si**: és contractació electrònica de consum → informació precontractual, termes i condicions, dret de desistiment. I si la web és d'un intermediari, **l'etiqueta "mer intermediari" no decideix res** (cas 1 de T2).

---

> [!important] Conseqüència per a l'examen
> Un enunciat pot dir "la web és navegable sense compte" i ser **igualment no conforme** per transparència o drets. El model de negoci només resol el **lliure**; la resta s'arregla amb la política de privacitat, els formularis i la seguretat.

**Relacionat:** [[T3-Proteccio-de-Dades]] · [[T4-Propietat-Intellectual]] · [[T2-Obligacions-i-Contractes]] · [[R03-Casos-Enunciat]] · [[_Index_LG]]
