---
data: 2026-12-24
assignatura: AA
parcial: 
tags:
  - tipus/teoria
  - assignatura/AA
---

# ML7 — Trees
**Referència: ML7 Trees.pdf (D1-53)**

---

## Arbres de regressió
**Referència: Diapositives 1-8**

- **Motivació**: predir el salari de jugadors de beisbol tallant l'espai de predictors amb **talls paral·lels als eixos** (D2).
- Un **arbre pregunta sí/no**: arrel $\text{Years} < 4.5$, després $\text{Hits} < 117.5$ → 3 grups; cada fulla prediu la **mitjana** de la seva regió (5,11, 6,00, 6,74) (D3).
- Cada fulla és una **caixa** de l'espai de predictors:
  - $R_1 = \{X \mid \text{Years} < 4.5\}$
  - $R_2 = \{X \mid \text{Years} \ge 4.5,\ \text{Hits} < 117.5\}$
  - $R_3 = \{X \mid \text{Years} \ge 4.5,\ \text{Hits} \ge 117.5\}$ (D4)
- **Recursive binary splitting**: prova tots els punts de tall, es queda el que dona **menor RSS** i repeteix a cada regió (D5-6).
- Les particions són sempre **alineades amb els eixos i jeràrquiques** — hi ha particions no representables amb aquest esquema (D8).
- La superfície de predicció és una **escala** (valor constant per fulla) (D7).

---

## Més profund no és millor
**Referència: Diapositives 9-11**

- L'**error d'entrenament sempre baixa** a mesura que creix l'arbre (el model memoritza); l'**error de test** baixa, minimitza aviat (ex. profunditat 2) i torna a pujar (D9).
- **Poda (cost-complexity pruning)**: créixer gran i després tallar enrere, minimitzant:
  $$\sum_{j=1}^{|T|}\ \sum_{i \in R_j} (y_i - \hat{y}_{R_j})^2 + \alpha|T|$$
  cada fulla **costa α** → α petit = arbre gran, α gran = arbre petit (D10).
- S'escull **α per cross-validation** (dades Hitters: CV i test mínims ~3 fulles) (D11).

---

## Arbres de classificació
**Referència: Diapositives 12-19**

- Mateix esquema que la regressió però la resposta és **qualitativa**: cada fulla prediu la **classe majoritària** de les observacions de la seva regió (D13). Exemple amb dades *Heart* (D14).
- **RSS no serveix** de criteri de tall. Alternativa natural: **error de classificació** $E = 1 - \max_k(\hat{p}_{mk})$, però **no és prou sensible** per fer créixer arbres (D15).
- Tres mesures d'impuresa — totes 0 en nodes purs ($\hat{p} = 0$ o 1) i màximes al 50/50 (D16-17):
  - **Error**: $1 - \max_k \hat{p}_k$ — funció peça a peça lineal, plana entre extrems.
  - **Gini**: $G = \sum_{k=1}^{K} \hat{p}_k(1 - \hat{p}_k)$ — variància total entre les K classes; mesura de **puretat** del node.
  - **Cross-entropy / deviance**: $D = -\sum_{k=1}^{K} \hat{p}_k \log \hat{p}_k$ — numèricament molt similar al Gini.

> [!warning] **Per què no l'error de classificació**
> Concept check (D18-19): split A (300/100 i 100/300) vs split B (200/400 i 200/0) sobre 400+400 observacions: l'error és **0,250 als dos**, però Gini 0,375 vs **0,333** i entropia 0,811 vs **0,689**. Gini i entropia prefereixen B perquè crea un node **pur**; l'error no els distingeix (fills ponderats per mida).

---

## Arbres vs models lineals
**Referència: Diapositives 20-21**

- Cada model guanya quan la veritat encaixa amb ell: **lineal** a la frontera lineal, **arbre** a la regió caixa (D20).
- **Forces**: ✔ **fàcils d'interpretar** (un arbre petit es llegeix com un conjunt de regles) · ✔ **no cal escalar** (només importa l'ordre dels valors) · ✔ **interaccions de franc** (cada camí combina varis predictors) (D21).
- **Febleses**: ✘ **alta variància** (petits canvis de dades → arbre molt diferent) · ✘ **talls alineats als eixos** (fronteres obliques necessiten molts splits) · ✘ **no extrapola** (constant fora del rang d'entrenament) (D21).

---

## Bias/Variance i ensembles
**Referència: Diapositives 22-29**

- Un sol arbre és **inestable**: amb dades remostrejades surten arbres molt diferents → **alta variància** (D22-23).
- **Decomposició de biaix/variància** (D24-26):
  - **Bias**: $E_D[\hat{f}_D(x)] - f(x)$ — quant s'allunya la predicció mitjana de la veritat.
  - **Variance**: $E_D[(\hat{f}_D(x) - E_D[\hat{f}_D(x)])^2]$ — quant canvia la predicció entre conjunts d'entrenament.
  - $Err(x) = Bias^2 + Variance + \sigma_e^2$ (**error irreductible**).
  - Es vol minimitzar els dos, però hi ha **trade-off**: no es poden reduir independentment.
- **Fer la mitjana redueix variància** amb el mateix biaix: $Var(\bar{Z}) = \sigma^2/n$ per a n observacions independents (D27, D29).
- **Idea**: els arbres profunds tenen **biaix baix i variància alta** → ideals per fer-hi mitjana. Problema: només hi ha **un conjunt d'entrenament** → **bootstrap** (D28-29).
- Dues estratègies: **(a) paral·lela — bagging / random forest** → redueix **variància**; **(b) seqüencial — boosting** → redueix **biaix** (D28).

---

## Bagging i OOB
**Referència: Diapositives 30-35**

- **Bagging**: crear B conjunts **bootstrapped** (mostra amb substitució), entrenar un arbre per cadascun i fer-ne la mitjana:
  $$\hat{f}_{bag}(x) = \frac{1}{B} \sum_{b=1}^{B} \hat{f}^{*b}(x)$$
  (classificació: vot majoritari) (D30-32).
- Fent mitjana d'arbres profunds es manté el **biaix baix** i es redueix la **variància** (D32).
- **Out-of-Bag (OOB)** — test gratis (D33-35):
  - Cada arbre bagged veu de mitjana **~2/3 de les dades**; l'**1/3 restant és OOB**.
  - Predir cada observació amb els arbres on va quedar OOB → mitjana de **~B/3 prediccions**.
  - Amb B gran, equival a una **cross-validation LOO** de l'ensemble.

---

## Random Forest
**Referència: Diapositives 36-39**

- Millora del bagging: **decorrelacionar els arbres** → en mitjana, menys variància (D37).
- Igual que bagging (mostratges bootstrap), però a **cada split** es selecciona un subconjunt **aleatori de m predictors** dels p, i el split només pot fer servir un d'aquests m — selecció nova a cada split (D37-38).
- Regla típica: **m ≈ √p** (D38).
- Comparació bagging (m = p) vs RF (m = p/2, m = √p) amb p = 500 gens: **m = √p guanya** — arbres menys correlacionats compensen en mitjana (D39).

---

## Boosting
**Referència: Diapositives 40-47**

- **Seqüencial**: cada arbre petit encaixa el que l'ensemble **encara erra** (residus) — encaix acumulatiu, cada pas corregeix l'anterior (D41-42). Ex.: RSS 100 → 31 → 4 amb 1/10/100 arbres (D41).
- **AdaBoost** (classificació, weak learners) (D43-44):
  - Pesos inicials iguals; es **ponderen més els errors**; cada aprenent es resol en un problema on l'anterior queda a l'atzar.
  - (a) vot: $\alpha_t = \tfrac{1}{2}\ln\!\left(\frac{1-\varepsilon_t}{\varepsilon_t}\right)$ (ε = error ponderat; **α > 0 només si ε < 0,5**)
  - (b) re-pesat: $D_{t+1}(i) = D_t(i)\,e^{-\alpha_t y_i h_t(x_i)} / Z_t$
  - (c) classificador final: $H(x) = \mathrm{sign}\!\left(\sum_t \alpha_t h_t(x)\right)$ — combinació **no lineal** de weak learners lineals.
- **Gradient Boosting = descens del gradient** (D45-46):
  - Residus = **gradient negatiu** de la pèrdua: $r_{ib} = -\partial L(y_i, F(x_i))/\partial F(x_i)$ a $F = F_{b-1}$ (amb squared loss = residual).
  - Actualització: $F_b(x) = F_{b-1}(x) + \lambda\cdot f_b(x)$ (arbre petit encaixat als residus).
  - **Learning rate λ**: λ = 1,0 fa overfitting ràpid (~10 arbres); λ petit (0,1, 0,01) necessita **més arbres B** però arriba a **menor error de test** → **triar B per CV** (D46).
  - **Profunditat d**: sovint **d = 1 (stump)** → l'ensemble encaixa un **model additiu** (cada terme, una variable); en general d és la **profunditat d'interacció** — d splits involucren com a màxim d variables (D51).
- Dades *gene expression*: **boosting amb stumps (d = 1) supera el random forest** (D47).

---

## Importància de variables
**Referència: Diapositives 48-49**

- **Bagging/RF regressió**: suma de la **reducció de RSS** dels splits d'un predictor, **de mitjana sobre els B arbres** → gran valor = predictor important.
- **Classificació**: idem sumant la **reducció de l'índex de Gini** (**MDI** — mean decrease impurity). Exemple Heart: Thal > Ca > ChestPain > ... > Fbs (D48).

> [!warning] **MDI es pot enganyar**
> Una variable de **soroll pur** pot quedar 2a en MDI i ~0 en **importància per permutació** (D49) — la permutació és robusta.

---

## Comparació final
**Referència: Diapositives 50-53**

| | Bagging | Random forest | Boosting |
|---|---|---|---|
| Construcció | Independents, bootstrap | Independents, bootstrap + **m predictors** aleatoris per split | **Seqüencial**: cada arbre encaixa el que encara falla |
| Arbres base | Profunds, sense poda | Profunds, sense poda | Petits (d splits, sovint **stumps**) |
| Redueix sobretot | **Variància** | Variància (menor correlació ρ) | **Biaix** |
| B gran | No overfitja (error plana) | No overfitja (error plana) | Pot overfitjar → **B per CV** o *early stopping* |
| Hiperparàmetres | B | B, m (`max_features`) | B, λ (`learning_rate`), d (`max_depth`) |
| Estimació d'error | **OOB** | **OOB** | CV o validació |
| scikit-learn | `BaggingClassifier` | `RandomForestClassifier` | `AdaBoostClassifier`, `GradientBoostingClassifier`, `HistGradientBoostingClassifier` |

- **Resum** (D50-53): els arbres són **simples i interpretables** però sovint **no competitius** en precisió sols; **bagging, RF i boosting** el milloren combinant molts arbres.
- **Qui millora què**: **bagging i RF combaten la variància**, el **boosting combat el biaix**; RF i boosting estan *state-of-the-art* però són **difícils d'interpretar**.
- **Mètode a batre**: en **dades tabulars**, el **gradient boosting** (XGBoost, LightGBM, HistGradientBoosting); les **xarxes neuronals guanyen en imatges, àudio i text** (proper tema).

---

## Enllaços relacionats
- [[ML3 — Regressió]]
- [[ML4 — Classificació]]
- [[ML5 — SVM]]
- [[ML6 — Machine Bias]]
- [[ML9 — NN]]

---

## Dubtes / a revisar
- Rangs de diapositives D1-53 verificats un per un; les figures sense text s'han revisat visualment.
- D33 planteja la probabilitat que un punt mai es triï al bootstrap però **no en mostra la resposta** a les diapositives; no l'he afegida al resum.
