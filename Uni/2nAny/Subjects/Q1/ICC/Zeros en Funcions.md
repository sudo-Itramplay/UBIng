---
assignatura: ICC
tags:
  - tipus/teoria
  - assignatura/ICC
---

# Zeros en Funcions

- **Q:** Per què ens interessen els 0s?
  - Localització
  - Separació- de dominis amb 1n únic 0
  - Aproximació
- Quin és el mètode en que basem el càlcul de trobada de 0's? — Mètode de Bisecció, en el que unim Th de Bolzano i el Th de Rolle
- **Q:** Esmenta el Mètode de Bisecció
  - Sigui $f:[a,b] \rightarrow \real $ derivable en $(a,b)$ i continua en $[a,b] $ amb $f(a),f(b) < 0$ i amb $f'(x) \neq 0$
  - Llavors, $\alpha \epsilon (a,b) $ tq $f(\alpha) = 0$
  - Aquest és sempre convergent si és un interval tq  $[a,b] $ amb $f(a),f(b) < 0$
- **Q:** Mètodes per trobar 0's
  - Newton
  - Secant
  - -regulafalsi
- **Q:** Metode de Newton per trobar 0s
  - És un fòrmula iterativa amb base d'un Taylor de grau 1
  - Es necessita derivar, molt costòs, tot i que és molt convergent
  $$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)};k\ge0$$
- **Q:** Mètode de la Secant
  - Fòrmula iterativa fent ús d'un polinomi
  - No cal derivar, però no és tant convergent com Newton
  $$x_{k+1} = x_k - \frac{(x_k-x_{k-1})f(x_k)}{f(x_k)- f(x_{k-1})};k\ge1$$
