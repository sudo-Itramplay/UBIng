---
assignatura: PiE
tags:
  - tipus/parcial
  - assignatura/PiE
---

# Introducció

- experiment aleatori — fenòmen del qual coneixem tots elspossibles resultats, però no els podem predir
- els resultats possibles d'un exp s'anomenn ==resultats elementals == ($\omega i$)
- El conjunt de $\omega i$ s'anomena ==espai mostral== i es denota com — $\Omega$
### Esdeveniments i Operacions
  - Sigui A, B dos esdeveniments
  #### Operacions
    - **Q:** Operacions amb esdeveniments
      - Unió $A \cup B$ ‒>A o B, o els dos alhora
      - Intersecció $A \cap B$ ‒> Els dos alhora
      - Complementari $A^{c}$ ‒>esdeveniment quan $A$ NO passa
    - **Q:** Esdeveniments especials
      - Esdeveniment segur ‒> $\Omega$
      - Esdeveniment impossible ‒> $\empty$
    - Diagrames de Venn — ![](https://remnote-user-data.s3.amazonaws.com/W7WRx6B8oe_wSv7eedeuFA9VzmVEDy-NhscVb3Bvt04g13mPUdqJ6t-FneQ_kdSJtdXzQUjhWW0aMWU-Tg3lTuAkVsxGOMFIXYU7t8iF7owf3usEJgw8EMmHTIPRpD4z.png)
    - **Q:** Propietats de les operacions amb conjunts
      - Commutativa ‒> $A \cap B = B \cap A$
      - associativa ‒> $A \cup (B\cup C) = (A \cup B)  \cup C$
      - Distributiva
      - Lleis de Morgan ‒> $(A \cup B)^c = A^c \cap B^c$ (i viceversa)
    - **Q:** Particions
      - Si dins d'un espai, fas(per exemple) dues particions
      - la seva intersecció és nul·la (disjunts dos a dos)
      - la seva unió és l'espai (col·lectivament exhaustius)
      - Per tant les particions són mútuament excloents, col·lectivament exhaustives
    - Mesura de versemblança — el concepte probabilitat és una mesura numèrica de plausibilitat
  #### Definicions
    #### Definició Freqüentista
      - La probabilitat d'un esdeveniment $A$ ($P(A)$) ve donat per
        $$\frac{ \# A }{ \# repeticions \ experiment }$$
        (Llei Feble dels Grans Nombres), aquesta NO ha de dependre del #de repeticions
    #### Definició Clàssica
      - La probabilitat d'un esdeveniment $A$ ($P(A)$) ve donat per
        $$\frac{ \# A }{ \# \Omega } = \frac{ casos \ favorables }{ casos \ possibles }$$
        casos en que passa / tots els casos
    #### Definició Axiomàtica
      - Assumim casos $\Omega$
      - $P( \empty )$ — 0
      - $P( \Omega ) $ — 1
      - $P( A )$ — $i \epsilon [0,1]$
      - $P( A \cup B ) $ — $P( A ) + P( B )$
      - $P( A^c )$ = $1 - P( A )$
  ### Probabilitat Condicionada
    - Siguin A, B dos esdeveniments en els que afegim condició prèvia
    - Probabilitat que passi A suposant que passa B
    - condició es representa com $P( A | B )$
    - $P( A | B )$
      $$P(A|B)=\frac{P(A \cap B) }{P(B)}$$
      Que és equivalent a
      
      $$P( A \cap B) = P(A|B) P(B)$$
    - Quan volguem saber la probabilitat condicionada de $P(A) $ Sabent les condicions inverses aplicarem ==fòrmula de Bayes==
    - **Q:** Es a dir, aplicarem Bayes Quan
      - Volem saber $P(B|A) $
      - i coneixem:
        - $P( A )$ i $P(  B )$
        - $P( A | B )$
    - Llavors Bayes (Quan la situació és favorable) es calcula tq
      $$P( B | A ) = \frac{ P(B) \cdot P(A|B)}{P(A)}$$
    - La fòrmula Completa de Bayes és
      $$P(Ei|A) = \frac{P(A|Ei)P(Ei)}{ \sum{P(A|Ei) * P(Ei)} }$$
      .
