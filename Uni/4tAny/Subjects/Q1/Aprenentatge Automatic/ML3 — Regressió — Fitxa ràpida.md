---
data: 2026-12-24
assignatura: AA
parcial: 
tags:
  - tipus/teoria
  - assignatura/AA
---

# ML3 — Regressió (Fitxa ràpida)
**Referència: ML3-2026_1.pdf (D1-65)**

> [!note] **Fitxa de repàs ràpida** de tot l'ML3 pas a pas. Resum complet i detallat: [[ML3 — Regressió]].

---

## Introducció i regressió lineal simple
**Referència: Diapositives 1-9**

- La **regressió lineal** és un mètode senzill de ML **supervisat**: assumeix **dependència lineal** de $Y$ en $X_1, \dots, X_p$.
- La funció real de regressió **mai és lineal** — i tot i així el model és molt útil, tant conceptualment com a la pràctica.
- Exemple **Advertising** (pressupost → vendes), sis preguntes: hi ha relació? Quina força? Quins mitjans contribueixen? Com de precises són les prediccions? És lineal? Hi ha **synergy** entre mitjans?
- Amb features **correlacionades** la variància dels coeficients puja i les interpretacions es tornen **hazardoses**; en dades **observacionals**, res de declarar **causalitat**.
- Model simple ($\beta_0$ **intercept**, $\beta_1$ **pendent**, $\epsilon$ terme d'error) i la seva predicció:
  $$Y = \beta_0 + \beta_1 X + \epsilon, \qquad \hat y = \hat\beta_0 + \hat\beta_1 x$$
- Ajust **least squares** de Sales vs TV; amb dades **sintètiques** es veu la línia poblacional $f(X) = 2 + 3X$ vs les rectes d'ajust de mostres diferents.

---

## Inferència: errors estàndard, intervals i tests
**Referència: Diapositives 10-15**

- L'**error estàndard** reflecteix com varia l'estimador amb **mostreigs repetits** (amb $\sigma^2 = Var(\epsilon)$):
  $$SE(\hat\beta_1)^2 = \frac{\sigma^2}{\sum_{i=1}^{n}(x_i-\bar x)^2}, \qquad SE(\hat\beta_0)^2 = \sigma^2\left[\frac{1}{n} + \frac{\bar x^2}{\sum_{i=1}^{n}(x_i-\bar x)^2}\right]$$
- **Interval de confiança 95%**: $\hat\beta_1 \pm 2 \cdot SE(\hat\beta_1)$ → amb ~95% de probabilitat conté el valor real de $\beta_1$. Exemple Advertising: **[0,042 i 0,053]**.
- **Test d'hipòtesi**: $H_0: \beta_1 = 0$ (X i Y sense relació; el model es redueix a $Y = \beta_0 + \epsilon$) vs $H_A: \beta_1 \neq 0$.
- **Estadístic t**: $t = \frac{\hat\beta_1 - 0}{SE(\hat\beta_1)}$, amb $n-2$ **graus de llibertat** (distribució **t de Student**; com més gl, més s'assembla a la normal).
- **p-value**: probabilitat d'observar $|t|$ o més gran si $H_0$ fos certa. **p petit** → associació poc probable per atzar; llindars de rebuig habituals: **5% o 1%**.

---

## Estimació dels paràmetres
**Referència: Diapositives 16-18**

- Busquem $\hat\beta_0, \dots, \hat\beta_p$ que **minimitzen la suma de quadrats dels residus**:
  $$RSS = \sum_{i=1}^{n} (y_i - \hat y_i)^2$$
- Dues vies: **Equació Normal** (àlgebra lineal) o un algoritme d'optimització com el **Gradient Descent** (propera classe).
- Resultats (Sales ~ TV): intercept **7,0325** (SE 0,4578, t 15,36) · TV **0,0475** (SE 0,0027, t 17,67), tots **p < 0,0001**:
  $$\widehat{sales} = 7{,}0325 + 0{,}0475 \times TV$$

---

## Ajust del model: RSE i R²
**Referència: Diapositives 19-21**

- **Residual Standard Error** — mesura **absoluta** de la falta d'ajust, en les **mateixes unitats que Y** (no sempre clar què és "bo"):
  $$RSE = \sqrt{\frac{1}{n-2} RSS}$$
- **R-squared** — **proporció de la variància de Y explicada** per X:
  $$R^2 = \frac{TSS - RSS}{TSS} = 1 - \frac{RSS}{TSS}, \qquad TSS = \sum_{i=1}^{n}(y_i - \bar y)^2$$
- En regressió simple $R^2 = r^2$, amb $r$ = **correlació de Pearson** entre X i Y.
- Advertising (simple): **RSE 3,26 · R² 0,612 · F 312,1** → TV sol explica el 61% de la variància de les vendes.

---

## Regressió lineal múltiple
**Referència: Diapositives 22-26**

- Model:
  $$Y = \beta_0 + \beta_1 X_1 + \dots + \beta_p X_p + \epsilon$$
- $\beta_j$ = **efecte mitjà** de pujar una unitat de $X_j$ **mantingudes fixades la resta** de variables. Exemple: $sales = \beta_0 + \beta_1 TV + \beta_2 radio + \beta_3 newspaper + \epsilon$.
- Estimació: minimitzar $RSS = \sum_i (y_i - \hat y_i)^2$ amb $\hat y_i = \hat\beta_0 + \hat\beta_1 x_{i1} + \dots + \hat\beta_p x_{ip}$ → la solució és un **pla** en 3-D (els residus, distàncies verticals al pla).
- **Predictors no correlacionats** → cada coeficient es testa per separat; **correlacionats** → variància dels coeficients puja i les interpretacions es tornen hazardoses. Res de **causalitat** en dades observacionals.
- Resultats: intercept 2,939 · TV 0,046 (t 32,81) · radio 0,189 (t 21,89) · newspaper **−0,001 (p 0,8599, no significatiu)**. Correlacions: TV–sales 0,782 · radio–sales 0,576 · newspaper–sales 0,228 · TV–radio 0,055.
- Ajust: **RSE 1,69 · R² 0,897 · F 570**.

---

## Les 4 preguntes del model (Q1–Q4)
**Referència: Diapositives 27-34**

- **Q1** Almenys un predictor és útil? · **Q2** Quins predictors importen? · **Q3** Com s'ajusta el model? · **Q4** Donats uns predictors, quin Y predirem i com de precís serà?
- **Q1 — Test F**: $H_0: \beta_1 = \dots = \beta_p = 0$ (model nul) vs $H_A$: almenys un $\beta_j \neq 0$; **F gran → rebutgem $H_0$**:
  $$F = \frac{(TSS - RSS)/p}{RSS/(n - p - 1)} \sim F_{p,\, n-p-1}$$
- **Q2 — Selecció**: *best subsets* ho prova tot ($2^p$ models; amb $p = 40$, més de mil milions). **Forward**: del model nul, afegir el que més redueix RSS fins a una regla de parada.
- **Backward**: de tots els predictors, treure el de **p-value més gran** fins que tots siguin significatius.
- **Q3 — Ajust**: amb newspaper **RSE 1,686 / R² 0,8972** vs sense newspaper **1,681 / 0,89719** → gairebé idèntics, el diari no aporta.
- Els residus en 3-D (Sales ~ TV × radio) mostren que el model **sobrestima** les vendes quan el pressupost va tot a TV **o** tot a ràdio, i les **subestima** quan es reparteix entre els dos → motiva les **interaccions**.

---

## Predictors categòrics (dummies)
**Referència: Diapositives 35-43**

- Dades **qualitatives** (gènere, ètnia, estat...) → es codifiquen amb **dummy variables**. Exemple **Credit**: 7 variables quantitatives + 3 qualitatives (`student`, `status`, `ethnicity`).
- **Gènere** (2 nivells): $x_i = 1$ si dona, $0$ si home → $\beta_0$ = balanç mitjà dels homes, $\beta_0 + \beta_1$ el de les dones. Resultats: intercept 509,80 · gender[Female] 46,08 (**p 0,6690** → cap diferència significativa).
- **Ètnia** (>2 nivells): $k$ nivells → **$k-1$ dummies**; el nivell **sense dummy** és el **baseline**. Amb Asian $x_{i1}$ i Caucasian $x_{i2}$: $\beta_0$ (AA = baseline), $\beta_0+\beta_1$ (Asian), $\beta_0+\beta_2$ (Caucasian). Resultats: intercept 531,00 · Asian −18,69 (p 0,774) · Caucasian −12,50 (p 0,826) → res significatiu.

---

## Interaccions (synergy effects)
**Referència: Diapositives 44-51**

- El model **additiu** assumeix que l'efecte d'un mitjà és **independent** dels altres. Però gastar en ràdio pot fer més efectiu el TV → en marketing **synergy effect**, en estadística **interaction effect**; amb pressupost fix (p. ex. 100.000 \$), repartir **meitat TV / meitat ràdio** pot vendre més que tot en un sol canal.
- Model amb interacció:
  $$sales = \beta_0 + \beta_1 TV + \beta_2 radio + \beta_3 (TV \times radio) + e$$
- Resultats: TV 0,0191 · radio 0,0289 · TV×radio **0,0011 (t 20,73, p < 0,0001)** → evidència forta per $H_A: \beta_3 \neq 0$; **R² 96,8%** amb interacció vs **89,7%** sense.
- **Principi de jerarquia**: si incloem una interacció, **també calen els efectes principals**, encara que no siguin significatius.
- **Qualitativa × quantitativa** (balance ~ income + student): sense interacció les rectes són **paral·leles** (mateixa pendent); amb interacció, student: $(\beta_0+\beta_2) + (\beta_1+\beta_3)\times income$ i no-student: $\beta_0 + \beta_1 \times income$ → **pendents i intercepts diferents** (fig. D51).

---

## Exemple: Patient cost estimation
**Referència: Diapositives 52-59**

- Dataset Kaggle **Insurance**: **1338 exemples**; features `age`, `sex`, `bmi`, `children`, `smoker`, `region` → target `charges`. **3 categòriques** (`sex`, `smoker`, `region`) i **cap missing value**.
- Preparació i EDA: com són les distribucions? cal encoding? `charges` molt **asimètrica a la dreta**; els **smokers** paguen molt més (mediana ≈35k vs ≈7–8k); per `sex` i `region`, semblants.
- `describe()`: charges mitjana **13270,42** (sd 12110,01 · mín 1121,87 · màx 63770,43) · age 39,21 · bmi 30,66 · children 1,09.
- Correlacions amb charges: **`smoker_yes` 0,787** · age 0,299 · bmi 0,198 · children 0,068 · `sex_male` −0,057.
- Coeficients (D58): `smoker_yes` **23770,07** · children 586,35 · `sex_male` 392,43 · bmi 325,53 · age 255,77.
- Divisió **train 75% / test 25%** → model final: age 252,28 · bmi 308,93 · children 359,00 · `sex_male` 257,25 · `smoker_yes` **24069,02**; **R² = 0,7314 · RMSE = 6009,79**.

---

## Regularització
**Referència: Diapositives 60-64**

- **Regularitzar** = fer el model **menys complex** per generalitzar millor i evitar **overfitting**: **trade-off** entre ajustar bé el train i mantenir petits els paràmetres.
- Tres objectius: **OLS** (sense penalització), **Ridge** (L2) i **Lasso** (L1):
  $$\text{OLS: } \text{minimize}\left(\sum_{i=1}^{n}\left(y_i - \beta_0 - \sum_{j=1}^{p}\beta_j x_{ij}\right)^2\right)$$
  $$\text{Ridge (L2): } \text{minimize}\left(\sum_{i=1}^{n}\left(y_i - \beta_0 - \sum_{j=1}^{p}\beta_j x_{ij}\right)^2 + \lambda \sum_{j=1}^{p} \beta_j^2\right)$$
  $$\text{Lasso (L1): } \text{minimize}\left(\sum_{i=1}^{n}\left(y_i - \beta_0 - \sum_{j=1}^{p}\beta_j x_{ij}\right)^2 + \lambda \sum_{j=1}^{p} |\beta_j|\right)$$
- $\lambda = 0$ → OLS; $\lambda$ gran → coeficients cap a zero. Geometria (D62): la **pilota L2** del Ridge toca l'el·lipse de pèrdua en un punt **suau** → coeficients petits però **mai zero**; el **rombe L1** del Lasso toca **en un eix** → **zeros exactes**.
- Camins de coeficients (D63): Ridge decau **suau** cap a 0; Lasso és **peces a peces** i els predictors s'anul·len un a un a λ creixent.
- **Elastic Net** supera els límits del Lasso: en dades **poc n, molta p** selecciona com a **màxim n variables**; amb grups **molt correlacionats** n'escull **una** i ignora la resta → afegeix una **part quadràtica (ridge)** a la penalització L1.

---

## Tancament
**Referència: Diapositiva 65**

- L'última diapositiva tanca amb la pregunta **"Any Idea of non Linear Methods?"** → els models **no lineals** seran el següent pas.

---

## Enllaços relacionats
- [[ML3 — Regressió]]
- [[ML3 — Resum per PPT]]
- [[Descens del Gradient Estocàstic]]
