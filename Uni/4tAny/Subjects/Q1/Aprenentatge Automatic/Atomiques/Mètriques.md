---
data: 2026-12-29
assignatura: AA
tags:
  - tipus/teoria
  - assignatura/AA
---

# Mètriques — regressió i classificació

> Guia per entendre **què implica cada mètrica**, **què penalitza** i **en què es centra**. Amb diagrames Mermaid per a la matriu de confusió, la tria de mètrica i la corba ROC.

---

## 1. Regressió (predim un valor numèric)

Residu: $e_i = y_i - \hat y_i$

| Mètrica | Fórmula | Què mesura | Penalitza més | Unitats | Quan es fa servir |
|---|---|---|---|---|---|
| **MAE** | $\frac1n\sum\|e_i\|$ | error absolut mitjà | tots els errors **per igual** (lineal) | les de $Y$ | error mitjà interpretable; **robusta a outliers** |
| **MSE** | $\frac1n\sum e_i^2$ | error quadràtic mitjà | **errors grans** (quadrat) | $Y^2$ | base matemàtica / optimització |
| **RMSE** | $\sqrt{\frac1n\sum e_i^2}$ | arrel del MSE | **errors grans** | les de $Y$ | mètrica estàndard de regressió; comparable amb $Y$ |
| **RSS** | $\sum e_i^2$ | suma de quadrats dels residus | errors grans | $Y^2$ | base de l'OLS i del $R^2$ |
| **TSS** | $\sum (y_i-\bar y)^2$ | variabilitat total de $Y$ | — | $Y^2$ | denominador del $R^2$ |
| **R²** | $1-\frac{RSS}{TSS}$ | proporció de variància de $Y$ explicada | — | adimensional (0–1) | bondat d'ajust **relativa a predir la mitjana** |
| **RSE** | $\sqrt{\frac{RSS}{n-2}}$ | desviació típica dels residus | errors grans | les de $Y$ | ML3, ajustat per graus de llibertat |

Claus:
- **MSE/RMSE castiguen molt més els errors grans** que MAE (un error doble compta 4 cops). MAE els tracta linealment.
- **RMSE ≥ MAE** sempre (mateixes dades). Si RMSE és molt més gran que MAE → hi ha errors grans puntuals.
- **R²**: 0 = igual que predir la mitjana; 1 = perfecte. **Pot ser negatiu** a test si el model és pitjor que la mitjana.
- **RSE**: semblant a RMSE però dividint per $n-2$ (perd 2 graus de llibertat pels paràmetres).

---

## 2. Classificació (predim una categoria) — secció completa

### 2.1 Per què no n'hi ha prou amb l'accuracy
Amb classes **desbalancejades**, predir sempre la majoritària dona accuracy alta però és useless. Cal mirar **matriu de confusió** i mètriques per classe.

### 2.2 Matriu de confusió

| | **Predit Positiu** | **Predit Negatiu** |
|---|---|---|
| **Real Positiu** | **TP** (encert) | **FN** (fals negatiu · Error Tipus II) |
| **Real Negatiu** | **FP** (fals positiu · Error Tipus I) | **TN** (encert) |

```mermaid
flowchart TD
    A[Mostra] --> B{Classe real?}
    B -->|Positiva| C{Predicció?}
    B -->|Negativa| D{Predicció?}
    C -->|Positiva| TP["TP ✓ (encert)"]
    C -->|Negativa| FN["FN ✗ (Error Tipus II)"]
    D -->|Positiva| FP["FP ✗ (Error Tipus I)"]
    D -->|Negativa| TN["TN ✓ (encert)"]
```

> **FP** = vaig dir positiu i no ho era (falsa alarma).
> **FN** = vaig dir negatiu i sí que ho era (me'l vaig deixar).

### 2.3 Mètriques: què penalitza i en què es centra cada una

| Mètrica | Fórmula | Es centra en… | Penalitza… | Quan t'interessa |
|---|---|---|---|---|
| **Accuracy** | $\frac{TP+TN}{N}$ | encerts globals | tots els errors per igual | classes **balancejades**; enganyosa si no |
| **Precision** | $\frac{TP}{TP+FP}$ | **prediccions positives** | els **FP** (falses alarmes) | quan un FP és car: spam, tractament innecessari |
| **Recall / Sensitivity / TPR** | $\frac{TP}{TP+FN}$ | **positius reals** | els **FN** (deixar-se positius) | quan un FN és car: càncer, frau |
| **Specificity / TNR** | $\frac{TN}{TN+FP}$ | **negatius reals** | els FP | quan vols protegir els negatius |
| **FPR** | $\frac{FP}{FP+TN}=1-\text{specificity}$ | negatius classificats com a positius | FP | eix X de la ROC |
| **F1-Score** | $2\frac{P\cdot R}{P+R}$ | equilibri Precision–Recall | desequilibri entre P i R; **ignora TN** | quan importen FP i FN alhora |
| **ROC / AUC** | veure 2.5 | tots els llindars alhora | — | comparar models independentment del llindar i de l'imbalance |

> **Trade-off del llindar**: si baixes el llindar $\theta$, el model diu "positiu" més sovint → **Recall ↑** però **FPR ↑** i normalment **Precision ↓**.

### 2.4 Diagrama: quina mètrica trio?

```mermaid
flowchart TD
    A{Què predim?} -->|Número| B[Regressió]
    A -->|Categoria| C[Classificació]
    B --> D{Hi ha outliers?}
    D -->|Sí| E[MAE]
    D -->|No| F[RMSE i R²]
    C --> G{Quin error em fa més mal?}
    G -->|FP car| H[Precision alta]
    G -->|FN car| I[Recall alt]
    G -->|Els dos| J[F1]
    G -->|Comparar models / llindars| K[ROC / AUC]
```

### 2.5 ROC i AUC (explicat fàcil)

**Idea**: cada llindar $\theta$ dona una parella de valors:
- **eix Y = TPR = Recall** = $\frac{TP}{TP+FN}$ (quants positius reals atrapo)
- **eix X = FPR** = $\frac{FP}{FP+TN} = 1-\text{Specificity}$ (quants negatius reals marco com a positius per error)

La corba ROC dibuixa **TPR vs FPR per a tots els llindars**.

```mermaid
flowchart LR
    T["Llindar θ alt<br/>(prediu positiu només si molt segur)"] --> A["Pocs positius predits<br/>TPR baix · FPR baix"]
    T2["Baixar θ"] --> B["Més positius predits<br/>TPR ↑ · FPR ↑"]
    A --> C["Cada punt de la corba = un llindar"]
    B --> C
```

```mermaid
xychart-beta
    title "Corba ROC conceptual (TPR vs FPR)"
    x-axis ["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7", "0.8", "0.9", "1.0"]
    y-axis "TPR (Recall)" 0 --> 1
    line [0, 0.55, 0.75, 0.85, 0.90, 0.93, 0.95, 0.97, 0.98, 0.99, 1.0]
```

Com llegir-la:
- **Punt (0,0)**: predir sempre negatiu. **Punt (1,1)**: predir sempre positiu.
- **Diagonal** = classificador **aleatori** (AUC = 0,5).
- **Cantonada superior esquerra (0,1)** = **perfecte**: TPR=1 i FPR=0.
- **Com més amunt i a l'esquerra**, millor.
- **AUC** = àrea sota la corba:
  - 0,5 = atzar
  - 1 = perfecte
  - Interpretació: probabilitat que un positiu aleatori tingui una puntuació més alta que un negatiu aleatori.
- **Avantatge**: és **independent del llindar** i **robusta a l'imbalance** (perquè TPR i FPR es normalitzen dins de cada classe).
- ⚠️ Amb **imbalance molt fort**, l'AUC pot ser optimista; de vegades es mira la corba **Precision–Recall**.

### 2.6 Multiclasse
- Matriu de confusió $k \times k$; la diagonal són els encerts.
- **Macro-average**: calcula la mètrica per classe i fa la mitjana → cada **classe** pesa igual (preferible amb desbalanceig).
- **Micro-average**: suma tots els TP/FP/FN de totes les classes → cada **mostra** pesa igual (el domina la classe majoritària).
- **F1 macro** és la mètrica típica per comparar models amb classes desbalancejades.

---

## Enllaços
- [[Avaluació de Classificadors]]
- [[ML4 — Classificació]]
- [[ML3 — Regressió — Fitxa ràpida]]
- [[ML6 — Machine Bias — Fitxa ràpida]]
- [[Examen AA — Registre]]
