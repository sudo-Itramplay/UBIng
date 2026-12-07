---
assignatura: ICC
tags:
  - tipus/teoria
  - assignatura/ICC
---

# Algebra

- **Q:** Què vol dir que es volen 4 digits significatius?
  - 3'124, ja que són 4 xifres amb significat
  - en cas que el número sigui 3'1203, amb 4 xifres farem 3'12
  - SEMPRE POSAR AMB NOTACIÓ CIENTÍFICA
- Què vol dir GE? — Gauss Elimination
- Què vol dir GEPP — Gauss Elimination per Pivotage
- **Q:** Perquè fem serir GEPP i com
  - Per disminuir l'error de les transformacios de gauss,ja que així tenim menys xifres significatives obviades
  - Agafarem, abans de fer la eliminació a una columna, el número màxim i el portarem adalt
- **Q:** Normes Vectorials?
  - ![](https://remnote-user-data.s3.amazonaws.com/2rRWKLNqJJi0XrdoB5XKnQVo1HWZiQQj1_wl8gEPUPTr1TlJeCjeSWPJEcPdpKVbc8fDZGUTSygPHWCqs9ZU7ATR1kPD1KTLvn_fXifRJIxyD6AE7hppCeEbOiE54wY0.jpeg)
- **Q:** Normes Matricials
  - ![](https://remnote-user-data.s3.amazonaws.com/47yrsPg_Cas0NThBg2r05Wlm5VeWpCxh4CGRdVnsMc3Pf7Tlxd27Hc2CRtdLnOZT95qQ1c4Q1iAWT5sRKUyTJWSkjCuQY44HjY1CKRwPIkyPCy9RNJMysTMVoAo6Gcah.jpeg)
- **Q:** Normes Matricials i vectorials
  - ![](https://remnote-user-data.s3.amazonaws.com/v_Wn2ikYaCgn3tN7064UP7oZhogeBRe_sf0XmuUFVDYU8u40bDiuRj7Aosbo9sP2cLodjG4M423QF8AhWJRSi3XL0Tt369ePj5lFhfst322EtvYa2YHTkm_Yz9aBXaJn.jpeg)
- **Q:** Com s'obte el vector residu?
  - **r = b - Ax**
  - on:
    - A= Matriu coef
    - b = vector dels tèrmes independents
    - x = vector d'incògnites
- **Q:** Com es fa la factorització L i U?
  - Triangulant la Matriu
  - L — Matriu triangular inferior en la que es posen 1 diagonal i s'emplena la diagonal inferior amb els coeficients que hem fet servir per triangular la matriu
  - U — La Matriu un cop triangulada
- **Q:** Com s'obte un determinant amb la factorització L i U?
  $$det = (-1)^s
  \sum_{i=1}^{n}a_{ii}
  $$
  - On s = #transformacions fetes a gaus
  - n= dim(A)
- Com es resol $A^{-1}c = x  $? — fent $Ax = c$ multiplicant a A als dos cantons davant
- **Q:** Com es resol $A^{-1}$ si nomes tenim A?
  - Sabent que $A*A^{-1} = Id = A*x$
  - Farem un sistema Matricial (matriu als dos cantons) tq:
    $$Ax^l = e^l$$
    - on, si $A=\begin{pmatrix} 1 & 2 & 3\\ 4 & 5 & 6 \\ 7 & 8& 9 \end{pmatrix}$ pues $e^l = \begin{pmatrix} 1&0&0\\0&1&0\\0&0&1 \end{pmatrix}$
    - Triangularem A, fent els canvis corresponents a $e^l$ i obtindrem $A^{-1}$
- Mètode de Jacobi, enúncial — Mètode iteratiu per tal de resoldre sistèmes
- **Q:** Com fem jacobi?
  - Calcularem BJ i CJ
    - BJ s'obte — d'aillar incognites diferents en diferents equacions del sistèma, és una matriu amb diagonal de 0's
    - CJ — Vector amb els termes independents dels sistèmes
  - Mirarem si convergeix — Si alguna norma Matricial < 1
  - **Q:** Si demanen calcular
    - anem substituint x amb la x anterior i solucionem:
    $$x_i = Bj * x_{i-1} + Cj$$
    - Poden dir -te que $x_1 = Cj$
