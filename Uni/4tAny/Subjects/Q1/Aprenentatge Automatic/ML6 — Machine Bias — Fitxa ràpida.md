---
data: 2026-12-24
assignatura: AA
parcial: 
tags:
  - tipus/teoria
  - assignatura/AA
---

# ML6 — Machine Bias (Fitxa ràpida)
**Referència: ML6 MachineBias.pdf (D1-50)**

> [!note] **Fitxa de repàs ràpida** de tot l'ML6 pas a pas. Resum complet i detallat: [[ML6 — Machine Bias]].

---

## Classificadors i aprenentatge
**Referència: Diapositives 1-5**

- **Classificador ML**: model que **apren de dades (històriques)**; en molts dominis supera l'exactitud d'altres enfocaments (incloses decisions humanes), però **no és infal·lible** (com els humans).
- **Tipus de tasques de classificació**:
  - **Binària**: dues classes (p. ex. *infectat / no infectat*).
  - **Multiclasse**: una sola etiqueta d'una llista (gat, gos, cavall…).
  - **Multietiqueta**: una entrada pot rebre **diverses etiquetes** a la vegada.
- **Aprenentatge a partir de dades**: les dades d'entrenament es consideren la **ground truth**; durant l'aprenentatge són la representació del món real que l'algorisme intenta aproximar.

---

## Avaluació d'un classificador
**Referència: Diapositives 6-19**

- **Exemple**: model que diagnostica **càncer de còlon** (10 casos positius, 90 negatius).
- **Errors**:
  - **FP (fals positiu)**: negatiu considerat positiu → tractament innecessari.
  - **FN (fals negatiu)**: positiu considerat negatiu → no rep una intervenció que li aniria bé.
  - Quin és pitjor? **Depèn del problema.**
- **Resultat de l'exemple (Model A)**: TP=7, FN=3, TN=81, FP=9.

### Mètriques

| Mètrica | Fórmula |
|---|---|
| **Accuracy** | $(TP+TN)/(TP+FP+TN+FN)$ |
| **Precision** | $TP/(TP+FP)$ |
| **Recall / Sensibilitat** | $TP/(TP+FN) = TP/P$ |
| **Specificity** | $TN/(TN+FP) = TN/N$ |

- **Matriu de confusió**: files = real (Pos/Neg), columnes = predit (Pos/Neg): $\begin{pmatrix} TP & FN \\ FP & TN \end{pmatrix}$ → $\begin{pmatrix} 7 & 3 \\ 9 & 81 \end{pmatrix}$.
- **Model A vs Model B** (mateixos 100 casos):

| | Model A | Model B |
|---|---|---|
| Accuracy | 88/100 = 0,88 | 0,87 |
| Precision | 7/16 = 0,44 | 0,42 |
| Recall | 7/10 = 0,70 | **0,90** |
| Specificity | 81/90 = **0,90** | 0,86 |

> [!tip] **No hi ha guanyador únic**: A guanya en accuracy/precision/specificity, B en recall.

- **Calibratge**: podem moure el **llindar de decisió** (diverses fronteres paral·leles al mateix classificador), el que canvia el balanç FP/FN → "què és més important?"

---

## Models que prenen decisions
**Referència: Diapositives 20-22**

- Aquests models **prenen decisions reals**: "no és només exactitud… **el nostre model és just?**"
- Dominis crítics: diagnòstic mèdic, admissió universitària, concessió de crèdit, predicció de reincident, selecció de personal, publicitat, reconeixement facial, traducció, recomanació, detecció de frau…
- **Dades = ground truth**: si les dades d'entrenament contenen **biaix no desitjat**, l'algorisme l'incorporarà i l'aplicarà. Sense explicacions robustes, els humans amb prou feines detectem unes prediccions esbiaixades.

---

## Biaix no desitjat
**Referència: Diapositives 23-26**

- **Problema ètic**: el biaix pot anar contra **subgrups sensibles** (gènere, ètnia, edat); distingir per una característica sobre la qual normalment no es tria és **injust**, i les lleis anti-discriminació ho prohibeixen (ex. no es pot recollir el gènere).
- "**Això no és suficient!**" → enquesta: *treure race/gender del model el fa just?*
- **Dues fonts de biaix no desitjat** en el pipeline:
  1. Les dades d'entrenament són **incorrectes o no prou representatives** en algun aspecte.
  2. Les dades **reprodueixen fidelment el món, però l'status quo no és ideal** → l'algorisme manté l'estat actual i manifesta una manca existent.
- **Exemple**: traducció anada i tornada (anglès → turc → anglès) amb **Google Translate** introdueix estereotips de gènere ("She is a doctor" → "He is a doctor").

---

## Cas COMPAS
**Referència: Diapositives 27-35**

- **Maig 2016, ProPublica** publica *"Machine Bias"*: l'eina de predicció de reincident **COMPAS** (Northpointe) és **esbiaixada contra afroamericans**.
- **Dades**: >10.000 acusats de **Broward County (Florida)**, reincident en **2 anys**:

| Real \ Predit | Low | High |
|---|---|---|
| No reincident | 2681 | 1282 |
| Reincident | 1216 | 2035 |

- **Accuracy global** = (2681+2035)/7214 = **65,37%** → Northpointe diu que és *més exacte que els jutges*.
- **Exemple Prater vs Borden**: Prater (robatoris armats) → risc **LOW 3**; Borden (4 delictes menors juvenils; detinguda per una bici i un patinet, no va reincidir) → risc **HIGH 8**.

### Matrius per grup (activitat *The trial of COMPAS*)

| | White | Black |
|---|---|---|
| No reincident → Low/High | 1139 / 349 | 990 / 805 |
| Reincident → Low/High | 461 / 505 | 532 / 1369 |

- **TEAM ProPublica**: mètrica que mostra biaix contra els acusats negres. **TEAM Northpointe**: mètrica que mostra que tracta igual els dos grups.
- **ProPublica**: etiquetats d'alt risc i **no** van reincidir → **23,5% blancs vs 44,9% negres**; etiquetats baix risc i **sí** van reincidir → **47,7% vs 28,0%**.
- **Northpointe**: la prova és racialment neutral; **accuracy ~60% igual per a blancs i negres** → *"un test que és correcte en proporcions iguals per a tots els grups no pot ser esbiaixat"*.
- **La carrera no és input de COMPAS** (~137 preguntes), però $P(High|Black) = 59\%$ vs $P(High|White) = 35\%$:
  - **Proxy features**: altres atributs correlacionen amb el grup (detencions prèvies, antecedents familiars, amics amb drogues…) → el model **reconstrueix $A$ (atribut sensible: el grup racial) sense veure'l**.
  - **Label bias**: $Y$ = *"tornat a detindre en 2 anys"*, no *"ha comés un delicte"*; les detencions depèn de **on i a qui patrulla la policia**.

> [!important] **Treure $A$ no elimina el biaix** (*fairness through unawareness*); per **mesurar** el biaix necessitem $A$.

---

## Tres lectures de la matriu de confusió
**Referència: Diapositives 36-40**

| | **Independence** (demographic parity) | **Separation** (taxes d'error iguals) | **Sufficiency** (predictive parity) |
|---|---|---|---|
| Pregunta | Tothom es etiqueta High al mateix ritme? | Donat el que va passar, els dos grups es tracten igual? | Donat el que diu el model, vol dir el mateix per a tots? |
| Mètrica | $P(\hat{Y}=1 \mid A)$ | $FPR = P(\hat{Y}=1 \mid Y=0, A)$ | $PPV = P(Y=1 \mid \hat{Y}=1, A)$ |
| Perspectiva | ignora el que realment va passar | **la persona jutjada** (ProPublica) | **el decisor** (Northpointe) |

- **Independence** (paritat demogràfica): $P(\hat{Y} \mid A{=}0) = P(\hat{Y} \mid A{=}1)$.
- **Separation** (3 variants):
  - **Equal opportunity** (FN més sensible): $P(\hat{Y}{=}1 \mid Y{=}1, A{=}0) = P(\hat{Y}{=}1 \mid Y{=}1, A{=}1)$
  - **Predictive equality** (FP més sensible): $P(\hat{Y}{=}1 \mid Y{=}0, A{=}0) = P(\hat{Y}{=}1 \mid Y{=}0, A{=}1)$
  - **Equalized odds** (FP i FN): $P(\hat{Y}{=}y \mid Y{=}y, A{=}0) = P(\hat{Y}{=}y \mid Y{=}y, A{=}1), \forall y$
- **Sufficiency** (**predictive parity**, precision més important): $P(Y{=}1 \mid \hat{Y}{=}1, A{=}0) = P(Y{=}1 \mid \hat{Y}{=}1, A{=}1)$.

### Exemple: admissió a un màster (UB vs altres)

- **Independence**: admetre el **mateix percentatge** de cada grup (p. ex. 30%) → si un grup està millor preparat, has de rebutjar bons o admetre dolents.
- **Separation**: dels que **passarien**, admetre el mateix % als dos grups → vista de l'**aspirant** ("si soc bo, tinc les mateixes oportunitats").
- **Sufficiency**: dels **admesos**, el mateix % aprova a cada grup → vista de la **universitat** ("una admissió garanteix el mateix sigui d'on siguis").

---

## COMPAS sota els tres criteris
**Referència: Diapositives 41-43**

| Criteri | Mètrica | White | Black | Es compleix? |
|---|---|---|---|---|
| Independence | $P(\hat{Y}{=}High)$ | 35% | 59% | ✗ |
| Separation | TPR/FPR | 52%/23% | 72%/45% | ✗ |
| Sufficiency | PPV | 59% | 63% | ≈✓ |

- **Context**: accuracy 67%/64%, base rate 39%/51%.

> [!note] **Mateixes dues matrius**: ProPublica argumenta amb **separation**, Northpointe amb **sufficiency**.

### Lab: fer COMPAS just

- Notebook `ML_MachineBias_COMPAS_lab.ipynb` (Part B): moure **un llindar per grup** i aconseguir que els dos gaps siguin **< 2 punts**:
  - **A** — FPR (predictive equality) → aconseguit (p. ex. 4/6, tal com surt a D45).
  - **B** — FPR i TPR (equalized odds) → aconseguit (4/6; accuracy 64,3% vs 65,1%).
  - **C** — FPR i PPV (ProPublica *i* Northpointe contents) → **ningú ho aconsegueix**.

### Per què no ho podem tenir tot

- Identitat directa de les definicions, amb $p = P(Y{=}1)$:
  $$FPR = \frac{p}{1-p} \cdot \frac{1-PPV}{PPV} \cdot TPR$$

| | $p/(1-p)$ | $(1-PPV)/PPV$ | TPR | → FPR |
|---|---|---|---|---|
| White | 0,65 | 0,69 | 0,52 | 0,23 |
| Black | 1,06 | 0,59 | 0,72 | 0,45 |

> [!warning] **Impossibilitat**: si les base rates difereixen i el PPV és igual, **FPR i TPR no poden ser iguals tots dos** — llevat que el classificador sigui perfecte. Referències: **Chouldechova (2017)**; **Kleinberg, Mullainathan & Raghavan (2017)**.

---

## Qui té raó? Què podem fer?
**Referència: Diapositives 44-47**

- **Tots dos tenen raó**:
  - **Separation** → perspectiva de la **persona jutjada**: els innocents han de tenir la mateixa possibilitat de ser marcats erròniament, sigui del grup que sigui.
  - **Sufficiency** → perspectiva del **decisor**: una puntuació "alt risc" ha de significar el mateix per a tothom.
- **Palanques tècniques**:
  1. **Pre-processing**: arreglar les dades.
  2. **In-processing**: afegir restriccions a la pèrdua.
  3. **Post-processing**: llindars específics per grup.

> [!important] **Triar un criteri de fairness és un judici de valor, no tècnic.**

---

## Model precís vs model just
**Referència: Diapositives 48-50**

- **Experiment mental**: epidèmia + tractament nou; tractar un **infectat** el cura, tractar un **no infectat** pot matar-lo. El model prediu infecció (no és 100% exacte) i salva vides:

| | Vides salvades | Dones | Homes |
|---|---|---|---|
| **Model exacte** | **85%** | 95% | 75% |
| **Model just** | **80%** | 80% | 80% |

- Quin preferim, un **model exacte o un model just**? → pregunta de reflexió/examen.
- **Lectura addicional**: *"Towards the Right Kind of Fairness in AI"* (Ruf & Detyniecki, AXA GO, 2021) + eina **Fairness Compass** per triar la mètrica adequada al projecte.

---

## Enllaços relacionats

- Versió completa: [[ML6 — Machine Bias]]
- [[Criteris de Fairness]]
- [[CAS COMPAS]]
- [[Avaluació de Classificadors]]
- [[ML4 — Classificació]] · [[ML5 — SVM]]

---

## Dubtes / a revisar

- Slide 29 (matriu global, n=7214) i slide 32 (matrius per grup, n=6150) són **dos subconjunts diferents** de ProPublica; no reconciliar-los.
- Xifres d'accuracy una mica divergents: 65,37% (D29), ~61% (D33), ~60% (D34), 67%/64% (D42) → citar cada una amb la seva diapositiva.
- Precision: D12 dona 7/16 = **0,4375**, la taula A/B de D16 escriu **0,43** (arrodoniment cap avall); en aquesta fitxa es fa servir **0,44**.
- Les diapositives 17-19 són d'imatges (scatter + fronteres de decisió); D37 és un frame d'animació de D38.
