---
data: 2026-12-29
assignatura: AA
tags:
  - tipus/parcial
  - assignatura/AA
---

# Estratègies per evitar l'overfitting

> [!warning] Prioritat alta d'examen
> L'usuari ha marcat aquest tema com a **molt important**. Aquí hi ha el recull transversal de totes les estratègies vistes al curs.

---

## Idea base

**Overfitting** = el model s'ajusta massa a l'entrenament (memoritza soroll) i **no generalitza**.
Símptoma: error **molt baix a train**, error **alt a test/validació**.
Causa: **massa complexitat** / **poques dades** / **massa features**.
**Underfitting** és el contrari: model massa simple, error alt a train i test.

**Bias–Variance**: $Err = Bias^2 + Variance + \sigma_e^2$. Reduir variància sol ser la clau per a l'overfitting.

---

## Estratègies generals (valen per a qualsevol model)

1. **Més dades d'entrenament** (o dades més representatives).
2. **Simplificar el model** (menys paràmetres, menys capes, menys profunditat).
3. **Regularització**:
   - **Ridge (L2)**: $\lambda\sum\beta_j^2$ → coeficients petits, mai exactament zero.
   - **Lasso (L1)**: $\lambda\sum|\beta_j|$ → **selecció de variables** (zeros exactes).
   - **Elastic Net**: L1 + L2.
   - $\lambda$ gran → més regularització; $\lambda=0$ → OLS.
4. **Feature selection** (treure features irrellevants o correlacionades).
5. **Validació creuada (k-fold CV)** per triar hiperparàmetres i detectar overfitting.
6. **Test amagat**: no fer-lo servir per decidir. Evitar **data leakage** (escalat ajustat només a train, etc.).
7. **Early stopping** (sobretot xarxes i boosting).
8. **Més dades / data augmentation** quan sigui possible.
9. **No reduir l'error de train com a objectiu**: mirar sempre validació/test.

---

## Per model

| Model | Estratègies específiques |
|---|---|
| **Regressió lineal / logística** | Regularització Ridge/Lasso/Elastic Net, treure features, reduir interaccions, més dades |
| **KNN** | $k$ més gran (frontera més suau), escalat correcte, menys features |
| **SVM** | **C petit** → marge ample, tolera errors; **γ petit** (RBF) → frontera més suau; kernels més simples |
| **Arbres de decisió** | **Poda** (cost-complexity pruning, $\alpha$): créixer i tallar; limitar profunditat, fulles mínimes; més dades |
| **Bagging / Random Forest** | No overfiten amb B gran (error pla); **RF** amb $m \approx \sqrt p$ decorrelaciona arbres; poda opcional |
| **Boosting** | **Learning rate $\lambda$ petit**, **early stopping**, triar $B$ per CV (pot overfitar si B massa gran), arbres petits (stumps) |
| **Xarxes neuronals** | **Early stopping**, **dropout**, regularització L2, menys capes/neurones, més dades, data augmentation, batch norm, inicialització adequada |

---

## Relació amb la validació

- **Train** → s'ajusta el model.
- **Validació** (split o **k-fold CV**) → es trien hiperparàmetres i es detecta overfitting.
- **Test** → només al final, per estimar el rendiment real.

Si el rendiment de **validació** és molt pitjor que el de **train** → senyal d'overfitting.
Si els dos són dolents → **underfitting**.

---

## Enllaços
- [[Examen AA — Registre]]
- [[Errors i punts febles]]
- [[ML3 — Regressió — Fitxa ràpida]]
- [[ML5 — SVM]]
- [[ML7 — Trees]]
- [[ML9 — NN]]
- [[ML2 — Fonaments — Fitxa ràpida]]
