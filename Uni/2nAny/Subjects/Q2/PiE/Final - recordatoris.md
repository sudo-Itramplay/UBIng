---
assignatura: PiE
tags:
  - tipus/parcial
  - assignatura/PiE
---

# Final - recordatoris

## Resum Errors-Dubtes
  #### Confusió entre pnorm() i qnorm()
    - Aquest és el punt més important de confusió.
      - **L'error:** Utilitzar pnorm(0.95) per obtenir el valor crític $zα/2​$ per a un IC del 90%. El resultat (0.8289439) és la **probabilitat acumulada** fins a $z=0.95$, no el valor de $z$ que deixa una probabilitat acumulada de $0.95$.
      - **La solució:** Per trobar el valor de $z$ que deixa una certa probabilitat acumulada a la seva esquerra, s'ha d'utilitzar la funció **qnorm()**.
    - pnorm(valor) — Retorna la **probabilitat acumulada** (àrea sota la corba) a l'esquerra d'un valor donat.
    - qnorm(probabilitat) — Retorna el **quantil** (el valor a l'eix X) que deixa una probabilitat acumulada a la seva esquerra.
    - ¿Quina funció utilitzaries per trobar el valor de $z$ que deixa un 95% de l'àrea a la seva esquerra? — qnorm(0.95)
  #### 2. Aplicació Incorrecta de la Fórmula per a la Mida de la Mostra ($n$)
  - Un altre punt clau va ser l'aplicació de la fórmula per calcular la nova mida de la mostra ($n$).
    - **L'error:** Vas multiplicar $(zα/2​⋅σ)$ pel marge d'error desitjat ($Enou​$).
    - **La solució:** En la fórmula de la mida de la mostra, el **marge d'error desitjat (**$Enou​$**)** ha d'anar al **denominador** de la fracció abans d'elevar-la al quadrat. $n=(Enou​zα/2​⋅σ​)^2$ Aquesta fórmula assegura que, per reduir el marge d'error, la mida de la mostra $n$ augmenti correctament.
    $$Longitud IntervalActual=L \\ \frac{L}{i}=novaLongitud=l \\ ME=\frac{l} {2} \\ [ ME = qnorm()* \frac{ \sigma }{ \sqrt{n}}] \ \equiv  \ [n= ( \frac{qnorm * \sigma}{ME})^2]$$
- ¿Cuántos grados de libertad tiene una muestra de $n=10$ para calcular la varianza o una prueba t de una muestra? — 9
- Flashcards: Fórmula incorrecta utilitzada per a $n$ — $(z_{\alpha/2} \cdot \sigma \cdot E_{nou})^2$ Fórmula correcta per a la mida de la mostra $n$ donat un $E_{nou}$  $n=(Enou​zα/2​⋅σ​)^2$
#### 3. Discrepància en el Marge d'Error Desitjat ($Enou​$)
- També hi va haver una petita diferència numèrica en el valor del marge d'error desitjat.
  - **El teu valor utilitzat:** tmp = 7.5 / 2 = 3.75.
  - **El valor correcte per reduir a la meitat:** El marge d'error original era $7.319$. Per tant, per reduir la longitud (i el marge d'error) a la meitat, el nou $Enou​$ havia de ser $7.319/2=3.6595$.
- Flashcards: ¿Com es calcula el nou marge d'error si es vol reduir la longitud de l'interval a la meitat? — = Es calcula la meitat del marge d'error original. Marge d'error original  $E=zα/2​⋅n​σ​$
### Resum d'Errors i Dubtes
- Aquí tens un resum dels errors i dubtes que has tingut, amb el format que prefereixes per RemNote:
#### Errors de càlcul o concepte
  - **Error en el valor crític de la distribució t**
    - Pregunta — Per a un interval de confiança del **95% bilateral**, quina probabilitat acumulada s'ha d'utilitzar amb qnorm o qt?
    - Resposta — = $1−α/2=1−0.05/2=1−0.025=0.975$.
    - Explicació: Quan es calcula un interval de confiança bilateral, la probabilitat $α$ (nivell de significació) es divideix en dues cues ($α/2$ a cada costat). La funció qnorm o qt retorna el valor fins a una probabilitat acumulada des de l'esquerra. Per obtenir el límit superior de l'interval, hem d'incloure el 95% central més la cua inferior del 2.5%, sumant un total de 97.5%. Si uses qnorm(0.95) o qt(0.95), obtindràs el valor crític per a un interval unilateral del 95% o un bilateral del 90%, resultant en un interval més estret del que correspon al 95% bilateral.
    $$ \text{Probabilitat acumulada per a } t_{\alpha/2} = 1 - \frac{\alpha}{2}$$
