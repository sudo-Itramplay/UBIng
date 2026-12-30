---
data: 2026-12-24
assignatura: AA
parcial: 
tags:
  - tipus/teoria
  - assignatura/AA
---

# ML2 — Fonaments (Fitxa ràpida)
**Referència: ML2-2026.pdf (D1-56)**

> [!note] **Fitxa de repàs ràpida** de tot l'ML2 pas a pas. Resum complet i detallat: [[ML2 — Fonaments]].

---

## Tipus d'aprenentatge automàtic
**Referència: Diapositives 1-8**

- **Supervisat**: dades **etiquetades**, feedback directe, es prediu un resultat futur → **classificació** o **regressió**.
- **No supervisat**: sense etiquetes ni feedback; es busca **estructura oculta** → **clustering**.
- **Aprenentatge per reforç**: procés de decisions i **sistema de recompenses**; s'aprèn una seqüència d'accions i dels errors.

| Tasca | Pregunta | Exemples |
|---|---|---|
| **Classificació** | A quina categoria pertany aquesta dada? | diagnòstic mèdic, transacció fraudulenta, tipus d'objecte (visió) |
| **Regressió** | Quin serà el valor d'una quantitat donada l'entrada? | valor de l'acció demà, preu de l'habitatge, quan collir una maduixa |
| **Clustering** | Quins punts de dades són similars entre si? | clients d'e-commerce que es comporten igual, gèneres de vídeo |
| **Reducció de dimensionalitat** | Quines són les característiques més significatives i com resumir-les? | resumir **20.000 gens** humans en biologia molecular |
| **Semisupervisat** | Com combinar dades etiquetades i no etiquetades? | detecció d'objectes amb pocs exemples, fàrmacs dels quals només uns quants s'han provat |
| **Reforç** | Quines accions aconsegueixen millor un objectiu desitjat? | robots que es mouen en un entorn, jugades que van fer guanyar l'ordinador |

- **Taxonomia de mètodes** (D4, es repeteix a D42; D43 només la fila de regressió):
  - **Regressió**: Lineal, Lasso/Ridge/Elastic Net, KNN Regression, Bayesià, Polinòmica, Kernel Ridge, SVR, Random Forest, Xarxes, Arbres.
  - **Classificació**: KNN, Logística, Naive Bayes, Arbres, Boosting, SVM lineals i kernel, GBM, NN.
  - **Clustering**: K-Means, K-Medians/Medoids, jeràrquic, Fuzzy C-Means, Bi-Clustering, Co-Clustering.
  - **Reducció**: PCA, NMF, selecció endavant/enrere, LDA, Anàlisi de factors, MDS.
  - **Generació**: Monte Carlo, xarxes recurrents, Xarxes Generatives Adversàries.
- **Tipus de dades** (D7-D8, es repeteixen a D21-D22): valors **numèrics** (edat, salari, pressió arterial…), **categories** (grup sanguini, ciutat…), imatges, vídeos, text, gens…

---

## El projecte típic d'aprenentatge automàtic
**Referència: Diapositives 9**

- **Les 8 passes** (D9): 1) *Look at the big picture* · 2) *Get the data* · 3) *Discover and visualize the data* · 4) *Prepare the data* · 5) *Select a model and train it* · 6) *Fine-tune your model* · 7) *Present your solution* · 8) *Launch, monitor and maintain*.

---

## Pas 1 — Veure el gran panorama
**Referència: Diapositives 10-15**

Amb l'exemple de **predir el preu mitjà de l'habitatge per districte** a partir del cens de Califòrnia:

- **Emmarcar el problema**: primer de tot, l'**objectiu de negoci** — construir el model sovint **no és l'objectiu final**; com esperen fer-lo servir i treure'n profit? L'objectiu determina **quins algoritmes triar**, **quina mètrica de rendiment** i **quant esforç/precisió** gastar. **Hi ha un mètode actual?** Si no, quin ha de ser la nostra **referència**?
- **Mètriques de rendiment** (D14), típiques de la **regressió** (veure guia completa a [[Mètriques]]):

  $$\text{RMSE}(X, h) = \sqrt{\frac{1}{m}\sum_{i=1}^{m}\big(h(x^{(i)}) - y^{(i)}\big)^{2}}, \qquad \text{MAE}(X, h) = \frac{1}{m}\sum_{i=1}^{m}\big|h(x^{(i)}) - y^{(i)}\big|$$

- **Comprovar les assumpcions** del problema (D12). El diagrama D13 situa el model en un *pipeline* d'inversió immobiliària (*upstream* → **dades i preus del districte** → **district pricing** → **inversions**); D15 il·lustra un "gran panorama" de catàleg de continguts.

---

## Pas 2 — Obtenir les dades
**Referència: Diapositives 16-19**

- **Vocabulari** (D17, idèntic a D6): es prediu a partir d'un conjunt de **característiques (*features*)** (p. ex. mesures clíniques), apreses de **dades d'entrenament observades**, per a un conjunt d'**instàncies**. Inputs = **predictors / variables independents**; outputs = **responses / variables dependents**. El model predictor s'anomena **estimator**.
- **Fonts i formats** (D18): txt, csv, xls/xlsx, bases de dades **estructurades i no estructurades**, …
- **Conjunt de test** (D19): repartiment **70% train** (per crear/entrenar el model) i **30% test** (per avaluar-ne el rendiment). Amb el test **no es pren cap decisió**: **s'ha d'amagar fins que el model estigui llest**.

---

## Pas 3 — Descobrir i visualitzar les dades
**Referència: Diapositives 20-25**

- **Taxonomia de dades** (D23): **quantitatives (numèriques)** (preu, edat, …) vs **categòriques** (sovint binàries: càncer/no càncer). L'arbre: Categòriques → **Nominals** i **Ordinals**; Numèriques → **Interval** i **Ratio**.
- **MNIST** (D24): exemple d'imatges; $x \in \chi \subset \{0, 1, \dots, 255\}^{400}$, vector d'intensitats de píxels d'una imatge **20×20 = 400 dimensions**.
- **Text: Bag of Words** (D25): cada document es representa com el **vector de comptes** de les paraules del diccionari; $x_i = (x_1^i, x_2^i, \dots, x_d^i)$ on $x_i^\alpha$ és el **nombre d'ocurrències** de la paraula $\alpha$-èssima del diccionari en el document $i$.

---

## Revisió estadística
**Referència: Diapositives 26-33**

- **Mitjana** (D27): $\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$ (de vegades anomenada $\mu$).
- **Mediana** (D27): $n$ senar → $M_e = x^*_{((n+1)/2)}$; $n$ parell → $M_e = \frac{x^*_{n/2} + x^*_{(n/2+1)}}{2}$, amb $x^*$ la versió **ordenada** de $x$.
- **Variància i desviació estàndard** (D28): mesuren com d'allunyats estan els valors de la mitjana; $\text{Var}(X) = \sigma^2 = \frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2$ i $\text{std}(X) = \sigma = \sqrt{\text{Var}(X)}$.
- **Covariància** (D29): mesura com canvien **juntes** dues variables; $\text{Cov}(X, Y) = \frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})$.
- **Correlació** (D30): mesura la correlació **lineal** entre $X$ i $Y$, valor entre **+1 i −1** (1 = positiva total, 0 = cap correlació, −1 = negativa total); $\rho(X, Y) = \frac{\text{cov}(X, Y)}{\sigma_X \sigma_Y}$.

> [!warning] **$\rho = 0$ no vol dir independència**: a D30 hi ha formes **no lineals** (W, quadrat, cercle, …) amb $\rho = 0$ — la correlació només captura dependència **lineal**.

- **Distribució normal** (D31): $\mathcal{N}(\mu, \sigma^2)$ amb $f(x \mid \mu, \sigma^2) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$; el dibuix mostra corves amb $(\mu, \sigma^2) = (0, 0.2),\ (0, 1.0),\ (0, 5.0),\ (-2, 0.5)$.
- **Regla 68–95–99,7** (D32): **68%** de les dades dins d'**1 desviació estàndard** de la mitjana, **95%** dins de **2**, **99,7%** dins de **3**.
- **Mostratge** (D33): els histogrames de 100, 1000, 10.000 i 100.000 mostres **convergeixen cap a la forma gaussiana** a mesura que creix $n$.

---

## Pas 4 — Preparar les dades
**Referència: Diapositives 34-39**

- **Preprocessament** (D35), tres grups:
  - **Neteja de dades**: dades **missing** (ignorar la tupla; omplir-les a mà, per **mitjana** o amb un valor probable), dades **sorolloses** (errònies o *outliers*), **tipus de dada inconsistents**, **atributs mal escrits**.
  - **Transformació**: **normalització**, **discretització**, **creació/enginyeria de característiques**, **generació d'hierarquies de concepte**, **codificació categòrica**.
  - **Reducció**: **agregació de dades**, **selecció de subconjunt de característiques**, **reducció de mostres**, **reducció de dimensionalitat**.

- **Normalització** (D36-D37): posar les característiques en una **escala similar** → millora el **rendiment i l'estabilitat de l'entrenament**; es transforma per normalització o discretització segons el tipus de dada. Tècniques:
  - **Min-Max** (a $[0,1]$ o $[-1,+1]$): $x' = \frac{x - \min}{\max - \min}$.
  - **Clipping**: limita per sobre/per sota els valors fins a un llindar fix (p. ex. *roomsPerPerson* **cap a 4,0** per als outliers; temperatures per sobre de **40** → 40).
  - **Log scaling**: comprimeix un rang ampli en un de curt; útil quan la característica segueix una **llei de potència** (p. ex. *ratings per movie* amb cua llarga).
  - **Z-score (estandardització)**: $x' = \frac{x - \text{mean}}{\text{std}}$; útil quan hi ha **pocs outliers** però no tan extrems com per requerir *clipping*.

- **Discretització** (D38): **bucketing** = transformar dades numèriques (continues) en **categòriques**. Dues estratègies: **buckets amb vores equiespaiades** (alguns bucs amb molts punts, d'altres pocs o cap) i **buckets amb vores de quantils** (**cada buc té el mateix nombre de punts**; les vores no són fixes).
- **Codificació categòrica** (D39): **Ordinal Encoding · One-Hot Encoding · Embeddings** (els *embeddings* es veuen més endavant al curs). Pipeline: categories → **index lookup** (0=red, 1=orange, 2=blue, 3=yellow) → IDs → **one-hot** → **vector de característiques**. Veure [[One-Hot Encoding]].

---

## Pas 5 — Seleccionar el model i entrenar-lo
**Referència: Diapositives 40-43**

- Es repeteixen la **taula de tasques** (D41 = D3) i la **taxonomia de mètodes** (D42 = D4); D43 destaca la fila de **regressió**: Lineal, Lasso/Ridge/Elastic Net, KNN Regression, Bayesià, Polinòmica, Kernel Ridge, Support Vector Regressor, Random Forest, Xarxes i Arbres de decisió.

---

## No Free Lunch i generalització
**Referència: Diapositives 5 i 44-48**

- **Teorema del No Free Lunch** (D5, es repeteix a D44): el nostre model és una **simplificació de la realitat**; la simplificació es basa en **assumpcions (bias)**, i les assumpcions **fallen en certes situacions** → **cap model no és el millor per a totes les situacions possibles**.
- **Generalització: underfitting i overfitting** (D45), tres panells:
  - **Underfitting**: model massa senzill (p. ex. una recta) que no captura la tendència dels punts.
  - **Bona ajust**: la corba suau segueix bé els punts sense exagerar.
  - **Overfitting**: corba que passa per **tots els punts** i memoritza el soroll → **no generalitza** a dades noves.
- D46-D48 són **diapositives només amb títol** (*Overfitting*, *Error vs. Sample Size*, *Error vs. feature set size*) — **sense gràfics al PDF**.

---

## Pas 6 — Ajustar el model (fine-tuning)
**Referència: Diapositives 49-53**

- Els models tenen **diversos paràmetres**; el *fine-tuning* consisteix a **trobar la millor configuració de paràmetres** i **avaluar quin és el millor**; **el triat és el que es posa en producció** (D50).
- **Conjunts** (D52): es manté el repartiment **70% train / 30% test**; el test s'amaga ("*hide it!!!!*") i **no es pot fer servir** per decidir.
- **Estratègies de validació** (D53), a partir del 70% de dades d'entrenament:
  - **Train–validation split**: separar una part de **validació** de les dades d'entrenament.
  - **Cross-validació**: matriu de **5 iteracions × 5 folds**; cada fold de **validació** (verd) rota pels folds d'**entrenament** (blau) → **5-fold cross-validation**.

---

## Passes 7 i 8 — Presentar, llançar i mantenir
**Referència: Diapositives 54-56**

- **Presentar la solució** (D55): agafar **només el model triat** i **avaluar-lo sobre les dades de test**; els resultats haurien de ser **similars als de la validació** — si no, és possible que hi hagi un **problema en el pipeline o la metodologia**. Els resultats es presenten al **boss/client**.
- **Llançar, monitoritzar i mantenir** (D56): darrera passa del projecte.

---

## Enllaços relacionats
- [[ML2 — Fonaments]]
- [[ML3 — Regressió]]
- [[ML4 — Classificació]]
- [[ML5 — SVM]]
- [[One-Hot Encoding]]
