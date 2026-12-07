---
assignatura: EC
tags:
  - tipus/practica
  - assignatura/EC
---

# Problemes Optimització

## Caché
  - TAG — identificador únic de la linia de la Caché
  - INDEX — Identificador de en quina linia de la caché es troba la informació
  - Offset — Dins del Bloc, ubicació del byte que necessitem
  - Què significa Byte adreçable — Que, per accedir a una quantitat d'informació, nomes puc anar byte a byte
  - Què passa si és dos bytes adreçable — Que tinguent igual mida de bloc necessitaré menys bits peradreçarme a tots els bytes del bloc
  - Sigui byte adreçable, i el bloc mida de 512bytes com calculo els bits per accesdir a cada byte? — Se necesitan 9 bits para acceder a cada byte (512 bytes = 2<sup>9</sup> bytes).
  - En cas que no sigui byte adreçable, com es calculen els bits per accedir a cada byte? — mida bloc / minim valor adreçable; i aixó log<sub>2 de X
  - **Q:** Sigui byte adreçable, i el bloc mida de 512bytes com calculo els bits per accesdir a cada byte? amb  B + W = offset?
    - B=bits per referirnos al byte
    - W=bits per referirnos al word
    - ![](https://remnote-user-data.s3.amazonaws.com/0h2g_K07Mx7y9k5q4vekt75JpfrZLDoj9m8YYhnyma2WZEz8qoHm_2eq6zzIgYVSuwWxdFpuGEJQ-pwnLseZ1CQPFJ0r4viQYfyEEPnSk8t5AKWIm1FXZjkv1wtCHtQa.jpeg)
- **Q:** Com es calcula el número total de linies d'una cché?
  - mida caché/ mida bloc = Linies
- **Q:** Les Linies de la caché, com es distribueixen segons el # de ways?
  - S, que són els sets
  - S= linies / ways
- **Q:** Com obtens l'index?
  - O bé per la formula:
bits bus adreces = TAG + Index+ offset
  - O bé per :
    - C= #linies
    - K = ways
    - S= num sets
    - C=K*S ‒> i això en log_2 de S
