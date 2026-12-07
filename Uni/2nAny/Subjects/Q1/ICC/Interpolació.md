---
assignatura: ICC
tags:
  - tipus/teoria
  - assignatura/ICC
---

# Interpolació

- Què és la interpolació Polinomial? — És la creació d'un polinomi a partir de les dades d'una funció molt costosa (computacionalment) en el que es donin valors aproximats segons certes demandes
- **Q:** De quines maneres podem solucionar un problema d'interpolació?
  - Lagrange/Newton — Mètode ordinari
  - Hermite — Adaptació de Lagrange/Newton fent ús de derivades
  - Splines — Mètode per a funcions partides, on fem un polinomi diferent per a cada interval
- **Q:** Com es soluciona un problema ambel polinomi interpolador de Newton
  - Amb base de newton $(x - x_i)$ fins que $i=n$
  - **Q:** apliquem diferències dividides (digues com s'aplica)
    - Fet a mà — ![](https://remnote-user-data.s3.amazonaws.com/9Cr2PzmRBISzgiaxYCS86nF4Ghc8fPyKH3bbsSi57IZ8M3BJFSIM7yW_wdmaMIEYgM8f19-lu675mDl-NAnI2ROeH4GGntSVJz8BIZWk5_FMJv3BVh3pOGtKITouQJNo.jpeg)
    - Fòrmula — ![](https://remnote-user-data.s3.amazonaws.com/aRE10VBqD8nfC7gaBl0_LlUA9BNMb__rcU0NfVmv6DetgbG3h7TeIM-N8gXVff_iFU1w3rRPdWMdnptOfg3AOhaQBUIhKaDg9N0U_D7GciIod4WdLL1oHZF3SCEeTWGF.jpeg)
- Quina diferència hi ha entre Newton i Hermit? — Que Hermit també considera les derivades
- **Q:** Com es soluciona amb Hermit?
  - Si agafem dos cops $x_0, f[x_0,x_0] = f'(x_0)$
  - En el cas general continuem amb la fòrmula anterior
  - ![](https://remnote-user-data.s3.amazonaws.com/uh4yD2bHp3KRag8pMxxZXNk8JAzqNVvvcNp5iyEJk5HAwoTRjVkkHcdYReQH2TrtBbkW0UBVGOcbfULMMtr3xGpO5uR2RhDv6gPxYWvB6atsBBIAuXwxBMhiZw1WfQiJ.jpeg)
- **Q:** Un cop obtingut el Polinomi Interpolador, com obtenim la imatge per un valor en concret?
  - Amb el mètode de Horner si treballem en ordinador aplicant la iteració — $val =  val * (z-xi) + ci$ on z és el valor a avaluar
  - substituint la x i calculant
- Error d'Interpolació — $\lvert f(x) - p(x) \lvert$
