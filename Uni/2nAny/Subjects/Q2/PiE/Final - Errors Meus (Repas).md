---
assignatura: PiE
tags:
  - tipus/parcial
  - assignatura/PiE
---

# Final - Errors Meus (Repas)

- Per calcular Sn
  - 1r - Calculem Sn² : $S_n^2 = \frac{\sum_{i=1}^{n} (Xi)^2}{n}  - \overline{X} ^2$
  - 2n - Fem Arrel cuadrada : $Sn=\sqrt{Sn^2}$
## Contrast
  #### Lateralitats del Contrast
    - si és cap a la dreta (com que les integrals calculen cap a l'esquerra) $→1-pnorm()$
    #### bilateral
      - serà quan $_{H_1 : u _1 \neq x} ^{H_0 : u_0=x}$ . Com que hem de calcular els dos cantons del $\ne \to 2 \cdot pnorm()$
      - Pot ser que et toqui calcular (en cas que el número (EC) sigui negatiu) $\to 2 \cdot (1-pnorm())$
    #### unilateral
      - Per decidir si és cap a la dreta o Esquerra mirem $H1$
  #### Proporcions
    - Les hipotessis ja no seràn $_{H_1 : u _1 \neq x} ^{H_0 : u_0=x} \to _{H_1 : p_1 \neq x} ^{H_0 : p_0=x} $
    - Si hem de calcular una proporcio de "nou estudi" ⇒ és la "real"
      - Això ja que estem fent contrast de la antiga real
  #### Parells
    - A la hora de fer Contrast amb parells, suposa que $_{H_1 : u _1 \neq 0} ^{H_0 : u_0=0} \ on \ H_1 \epsilon \{ <,>, \ge , \le \}$
## Intervals
  - Per calcular Longitud d'interval
    - Resta el interval, i opera des d'allà.
    - Compte que $EC = \frac{L_{interval}}{2}$
