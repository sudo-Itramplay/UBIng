---
assignatura: PiE
tags:
  - tipus/parcial
  - assignatura/PiE
---

# Fòrmules

## Estadística
  - variància — $\sigma ^2 = $
  - desviació típica — $\sigma = $
  - Coeficent de variació — $CV=\frac{\sigma}{\bar{x}}$
  - Com tipifiquem dada — $x=\frac{xi - \bar{x}}{\sigma}$
  - Dades multiplicades per parametre
    - mitjana — $\bar{Y} = b \cdot \bar{X}$
    - variancia — $\sigma ^2_ x = b^2 \cdot \sigma ^2 _y$
## Variables
  ### Discretes P(X)
    - NORMALMENT "k" ES DONA PER SUPOSAT
    - **Q:** Binomial
      - n — #intents
      - p — probabilitat de èxit (de treure el que vull)
      - k — èxits desitjats
      $$B(n,p) = \binom{n}{k}
       p^k \cdot (1-p)^{n-k}$$
      - E(X) — n*p
      - Var(x) — n*p(1-p)
    - **Q:** Poisson
      - $\land$ — mitjana (si una fàbrica fa de mitjana de producció (o lo k sea))
      - k èxits desitjats
      $$Pois(X=k, \land)=\frac{ (e)^{ - \land } \cdot \land ^k  }{k!}$$
      - E(x) — var(x) = $\land$
      - var(x) — E(X) = $\land$
    - **Q:** Geomètrica
      - #intents fins 1r èxit
      - k  èxits desitjats
      - p probabilitat de èxit (de treure el que vull)
      $$ G(X=k, p) = (1-p)^{k-1} \cdot p$$
    - $\binom{n}{k}$ — $\frac{n!}{k! * (n-k)!}$ a la calculadora amb shift + divisio (nCr)
    - **Q:** HiperGeomètrica
      - M — total població favorable, el que vull treure
      - N — total població
      - n #intents
      - k  èxits desitjats
        
        $$ P(X=k) = \frac{\binom{M}{k}  \cdot \binom{N-M}{n-k}}{\binom{N}{n}}$$
    - E(X) fòrmula General
      $$E(X)= \sum{xi * P(X=x)}$$
    - Var(X) fòrmula General
      $$Var(X)=E(X^2)-(E(X))^2$$
  ### Continues
    - **Uniforme**
      - *Què* — Valors equiprobables en un interval .
      - *PDF* — $f(x) = \frac{1}{b-a}, \quad a \leq x \leq b $
      - *Esperança* — $E(X) = \frac{a+b}{2} $
      - *Variància* — $Var(X) = \frac{(b-a)^2}{12} $
      - *Exemple* — Temps d'espera en un semàfor (0-30s)
      - *Aplicacions* — Fenòmens equiprobables com processos de selecció aleatòria.
    - E(X) fòrmula General
      $$E(X)= \int{x \cdot f(x)} ; de \ \infty \ a \ -\infty$$
    - Var(X) fòrmula General
      $$Var(X)= \int{x^2 \cdot f(x) - E(X)^2} \ \ ; \ \ de \ \infty \ a \ -\infty$$
  - BAIES — $P(E|X) = \frac{P(x|E) \cdot P(E)}{P(X)}$
- Per condició, el que sé segur és  lo que hi ha darrera P(E\**==P==**) ‒> això sé
- sigui x ‒> no ho saps
- Probabilitat de lo que sé, no se lo k no sé.
- NO ENTREN:
  - exc11
  - Donarà sempre funció de densitat, per obtenir distribució s'integra (f(x) ⇒ és densitat. F(x) ⇒és distr )
  - No farà lo contrari
  - Per treure probabilitat
  - per integrals demanarà nomes polinomis
- Calculadora ⇒ DP = Distribució probabilitat Tenim Binom Poison i Normal
- Suma de normals és una normal pel TCL
