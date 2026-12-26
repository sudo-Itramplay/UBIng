---
data: 2026-12-24
assignatura: AA
parcial: 
tags:
  - tipus/teoria
  - assignatura/AA
---

# ML9 — NN
**Referència: ML9 NN.pdf (D1-54)**

---

## Què és una xarxa neuronal
**Referència: Diapositives 1-3**

- Definició: **sistema informàtic inspirat biològicament en el cervell**. L'inspiració és un punt de partida, no un plànol: de la biologia només es conserva **moltes unitats simples amb connexions adaptatives**.

### Línia temporal de la sessió

| Any | Qui | Aportació |
|---|---|---|
| 1943 | McCulloch & Pitts | Neurona llindar binària: lògica a partir de sumes ponderades |
| 1958 | Rosenblatt | Perceptró: neurona que **apren** els pesos de dades etiquetades |
| 1969 | Minsky & Papert | *Perceptrons*: una capa no pot calcular XOR; minva l'interès |
| 1986 | Rumelhart, Hinton & Williams | **Backpropagation** fa entrenables les xarxes multicapa |
| 2012 | Krizhevsky, Sutskever & Hinton | AlexNet: CNN profund a GPU guanya ImageNet |
| 2017 | Vaswani et al. | **Transformer**: xarxes amb atenció darrere dels LLM |

- Aquesta sessió cobreix **1943–1969** i les xarxes que van respondre Minsky & Papert; backprop té sessió pròpia, CNN la següent.

---

## Q1: Pot calcular una neurona?
**Referència: Diapositives 4-16**

- **Neurona biològica**: **dendrites** recullen senyals, **axó** transporta espigues i es ramifica, **sinapsis** converteixen l'activitat en efectes que **exciten o inhiben** les neurones connectades.
- El cervell, en una diapositiva: **entrades** (espigues), **pesos** (sinàptics: + excita, − inhibeix), **aprenentatge** (els pesos s'adapten), **escala** (~**86 mil milions** de neurones, fins a ~**10.000 sinapsis** cadascuna).
- **Neurona artificial**: suma ponderada + biaix → activació:
  $$z = \mathbf{w}^\top \mathbf{x} + b = \sum_{i=1}^{n} w_i x_i + b, \qquad y = g(z)$$
  - Notació: **w** pesos, **b** biaix, **z** pre-activació, **g** funció d'activació; **σ es reserva per a la sigmoid logística**. Són els **β de la regressió lineal i logística** ([[ML3 — Regressió]], [[ML4 — Classificació]]): b = intercept, w = pendents.
- Comparació biològic vs artificial: senyal **espigues vs nombre real**; aprenentatge **local per sinapsi vs gradient d'una pèrdua global**; connexions **recurrents vs capes cap endavant**; energia **~20 W vs centenars de watts per GPU**.
- **Una neurona talla el pla**: el límit **w·x + b = 0** és una línia en 2-D i un **hiperpla** en n-D; **w** és perpendicular i apunta al costat y = 1; **b** desplaça la línia. És un **classificador lineal** — com la regressió logística però amb sí/no dur.
- **Activitat**: trobar $w_1, w_2, b$ perquè $\mathrm{step}(w_1 x_1 + w_2 x_2 + b)$ calculi **AND, OR i XOR**. Solució: **AND: $w = (1,1)$, $b = -1{,}5$** · **OR: $w = (1,1)$, $b = -0{,}5$** · **XOR: cap línia serveix**.
- **Per què XOR és impossible** (contradicció): les condicions $(0,0)\!: b<0$, $(1,0)\!: w_1+b\ge 0$, $(0,1)\!: w_2+b\ge 0$, $(1,1)\!: w_1+w_2+b<0$; sumant les dues del mig s'obté $w_1+w_2+b \ge -b > 0$, **contradicció** amb l'última.
- ⚠️ **THE CATCH**: els pesos els posem **a mà** — bé per a 4 punts, impossible per a una imatge de **784 píxels**. (I XOR torna a aparèixer.)

---

## Q2: Pot aprendre sola?
**Referència: Diapositives 17-22**

- **Perceptró (Rosenblatt, 1958)**: neurona llindar **més una regla per aprendre w i b d'exemples etiquetats (x, y)**, y ∈ {0,1}.
- Predicció: $\hat{y} = 1$ si $\mathbf{w}^\top\mathbf{x} + b \ge 0$, sinó $0$.
- **Regla d'aprenentatge** (un exemple cada cop):
  $$\mathbf{w} \leftarrow \mathbf{w} + \eta\,(y - \hat{y})\,\mathbf{x}, \qquad b \leftarrow b + \eta\,(y - \hat{y})$$
  - Els pesos **només canvien quan la predicció és errònia** (y − ŷ = ±1).
- **Teorema de convergència**: si les classes són **linealment separables**, la regla troba una línia separadora en **un nombre finit d'actualitzacions**; si no, *la línia no s'estabilitza mai*.
- **Exemple pas a pas**: w=(1,1), b=−1; x=(0,2), y=0 → z=1 ≥ 0 → ŷ=1 (errada, y−ŷ=−1) → amb η=1: w←(1,−1), b←−2 → ara z=−4 < 0 → ŷ=0 correcte. *La línia mou perquè el punt mal classificat acabi al costat correcte.*
- **Una neurona, una línia**: dels conjunts A (dues gaussianes), B (patró XOR) i C (cercles concèntrics), **una sola neurona resol A**; B i C es queden al ~55%, gairebé com una moneda.

---

## Q3: Com superem el límit?
**Referència: Diapositives 23-32**

- **XOR amb dues neurones amagades**:
  $$h_1 = \mathrm{step}(x_1 + x_2 - 0{,}5)\ (\mathrm{OR}), \quad h_2 = \mathrm{step}(x_1 + x_2 - 1{,}5)\ (\mathrm{AND}), \quad \hat{y} = \mathrm{step}(h_1 - h_2 - 0{,}5)$$
  - La capa oculta **no dibuixa una corba: canvia la representació** fins que n'hi ha prou amb una línia (espai d'entrada vs espai amagat).
- **Xarxes feed-forward (MLP)**: unitats en **capes**, el flux va d'entrada a sortida, **mai cap enrere**; connexió total entre capes consecutives = **capes denses**; les del mig són **ocultes**; més d'una → **profunda**. *Es compten capes de pesos: això és una xarxa de 2 capes.*
- **La mateixa xarxa en equacions** (4 entrades → 7 ocultes → 2 sortides):
  $$\mathbf{h} = g\!\left(\mathbf{W}^{(1)}\mathbf{x} + \mathbf{b}^{(1)}\right), \qquad \hat{\mathbf{y}} = f\!\left(\mathbf{W}^{(2)}\mathbf{h} + \mathbf{b}^{(2)}\right)$$
  - Formes: $\mathbf{W}^{(1)} \in \mathbb{R}^{7\times4}$, $\mathbf{W}^{(2)} \in \mathbb{R}^{2\times7}$ → **7·4 + 7 + 2·7 + 2 = 51 paràmetres**.
- **Per què no activació lineal?**: qualsevol pila de capes lineals es redueix a **una sola capa lineal** (W′, b′) — segueix dibuixant una línia. Les capes ocultes només ajuden amb una **activació no lineal** entremig.
- De nou A, B i C: **una capa oculta de 8 unitats separa els tres** (acc. train 100%). *Ningú va dissenyar features com $X_1^2$: la capa oculta **va aprendre les seves**.*
- **Teorema d'aproximació universal**: per a g contínua no polinòmica (sigmoid, ReLU…), qualsevol f contínua en una regió **tancada i fitada K** i tot ε > 0, hi ha xarxa d'**una sola capa oculta** amb N unitats tal que:
  $$\sup_{\mathbf{x} \in K} \left| f(\mathbf{x}) - \sum_{j=1}^{N} v_j\, g(\mathbf{w}_j^\top \mathbf{x} + b_j) \right| < \varepsilon$$
  - **Veritable/fals**: ① Una capa oculta aproxima qualsevol funció contínua → **Veritable** (en regió fitada, a qualsevol ε). ② El teorema diu quantes unitats calen → **Fals** (N pot créixer **exponencialment** amb la dimensió). ③ Si la xarxa pot representar f, en trobarem els pesos → **Fals: representar no és aprendre**.
  - Referències: **Cybenko (1989); Hornik (1991); Leshno et al. (1993)**.
- ⚠️ **THE CATCH**: sabem què pot representar… **qui troba els pesos?** La regla del perceptró només entrena una capa. I amb un llindar, moure una mica un pes no canvia res: **no hi ha pendent a seguir**.

---

## Q4: Com s'entrena una xarxa?
**Referència: Diapositives 33-42**

- **El descens del gradient necessita pendent**: el gradient porta el factor **g′(z)**; amb un llindar g′ = 0 gairebé a tot arreu → **totes les actualitzacions són 0**. La pèrdua és una **escala**: no dona pista de cap on anar.
  $$\frac{\partial L}{\partial w_i} = \frac{\partial L}{\partial \hat{y}} \cdot g'(z) \cdot x_i$$
- **La regla de la cadena, exemple complet**: $w \to z = wx + b \to \hat{y} = g(z) \to L = (\hat{y}-y)^2$:
  $$\frac{\partial L}{\partial w} = 2(\hat{y} - y)\cdot g'(z)\cdot x$$
  - Amb **x=2, y=1, w=0,1, b=−0,3, z=−0,1**:
    - **Llindar**: ŷ=0, L=1, g′(z)=0 → ∂L/∂w = **0** — *l'errada és grossa i igualment w no es mou*.
    - **Sigmoid**: ŷ=σ(−0,1)=0,475, L=0,276, g′(z)=σ(z)(1−σ(z))=0,249 → ∂L/∂w = **−0,52** → w creix; amb η=1: **w=0,62, L=0,08**.
- **De llindar a activació suau**: el llindar té pendent 0 enlloc excepte a z=0; la **sigmoid és un llindar suau** — mateixa forma S, pendent positiu a tot arreu → cada pes rep un senyal.

### Funcions d'activació

| Activació | Propietat |
|---|---|
| **Sigmoid** | Llindar suau, sortida en **(0,1)**; probabilitats a la sortida |
| **tanh** | Mateixa forma S, centrada en 0, sortida en **(−1,1)** |
| **ReLU** | 0 per sota de 0, identitat per damunt; **per defecte a les capes ocultes** |
| **Lineal** | **Només a la sortida** (regressió); a les ocultes es col·lapsa |

- **Recepta d'entrenament**: ① triar la pèrdua **L(θ)** segons la tasca; ② inicialitzar els pesos **aleatòriament, no tots iguals** (unitats idèntiques romandrien idèntiques); ③ repetir sobre **mini-batches**:
  $$\theta \leftarrow \theta - \eta \nabla_\theta L(\theta), \qquad \theta = \{\mathbf{W}^{(1)}, \mathbf{b}^{(1)}, \mathbf{W}^{(2)}, \mathbf{b}^{(2)}\}$$
  - **Backpropagation (1986)** calcula **∇L** de cada capa de manera eficient — sessió pròpia; a Keras, `compile(loss=…, optimizer=…)` + `fit(…)` ho fan tot.
- **Per què ReLU va substituir la sigmoid**: la sigmoid **satura** — pendent mai per damunt de **0,25** i per sota de **0,007 per |z| > 5**; la saturació s'acumula entre capes. ReLU té **pendent 1 per a tot z > 0** i és barata; el preu: unitats amb z < 0 sempre surten 0 i deixen d'aprendre (**unitat morta**).
- **2012: per què va funcionar**: dades (**ImageNet**, ~**1,2 milions** d'imatges, **1.000 classes**), comput (**GPU**) i millor entrenament (**ReLU, dropout, inicialització acurada**). **AlexNet: 15,3% d'error top-5 vs 26,2% del següent.**
- ⚠️ **THE CATCH**: la xarxa s'entrena… però **quina ha de ser l'última capa?** Preu d'habitatge, probabilitat de spam i 10 classes de roba necessiten **sortides i pèrdues diferents**.

---

## Q5: Què surt de la xarxa?
**Referència: Diapositives 43-49**

### La tasca decideix la capa de sortida i la pèrdua

| Tasca | Capa de sortida (Keras) | Pèrdua |
|---|---|---|
| Regressió | 1 unitat lineal · `Dense(1)` | MSE · `"mse"` |
| Classificació binària | 1 sigmoid · `Dense(1, activation="sigmoid")` | `"binary_crossentropy"` |
| K classes | K softmax · `Dense(K, activation="softmax")` | `"sparse_categorical_crossentropy"` |

- ⚠️ Error comú: sigmoid a la sortida d'una regressió, o una pèrdua que no casa amb la sortida. *Si els objectius són nombres reals, la unitat és lineal.*
- **Les tres pèrdues**:
  - **MSE**: $L = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2$
  - **Binary cross-entropy**: $L = -\frac{1}{n}\sum_{i=1}^{n}\left[y_i \log p_i + (1-y_i)\log(1-p_i)\right]$, $p_i = \sigma(z_i)$; equivalentment $\frac{1}{n}\sum_{i=1}^{n}\log(1 + e^{-\tilde{y}_i z_i})$ amb $\tilde{y}_i = 2y_i - 1$ — *la **logistic loss de ML4** escrita sobre la puntuació z* → veure [[ML4 — Classificació]].
  - **Cross-entropy (K classes)**: $L = -\frac{1}{n}\sum_{i=1}^{n}\log p_{i,\,y_i}$ — *menys el logaritme de la probabilitat donada a la classe correcta*.

### Activitat — comptar paràmetres
Fashion-MNIST (`Flatten` + 300 + 100 + 10):

| Capa | Paràmetres |
|---|---|
| Dense(300) | 784·300 + 300 = **235.500** |
| Dense(100) | 300·100 + 100 = **30.100** |
| Dense(10) | 100·10 + 10 = **1.010** |
| **Total** | **266.610** |

- **De Keras a equacions**:
  - `Input+Flatten` → $\mathbf{x} \in \mathbb{R}^{784}$.
  - `Dense(300, relu)` → $\mathbf{h}^{(1)} = \mathrm{ReLU}(\mathbf{W}^{(1)}\mathbf{x} + \mathbf{b}^{(1)})$, $\mathbf{W}^{(1)} \in \mathbb{R}^{300\times784}$.
  - `Dense(100, relu)` → $\mathbf{W}^{(2)} \in \mathbb{R}^{100\times300}$.
  - `Dense(10, softmax)` → $\mathbf{p} = \mathrm{softmax}(\mathbf{W}^{(3)}\mathbf{h}^{(2)} + \mathbf{b}^{(3)})$, $\mathbf{W}^{(3)} \in \mathbb{R}^{10\times100}$.
  - `compile(loss=…)` → l'equació de la pèrdua; `fit` → $\theta \leftarrow \theta - \eta\nabla_\theta L$ sobre mini-batches.

---

## Resum: famílies i respostes
**Referència: Diapositives 50-54**

### Famílies de xarxes neurals
*Es diferencien segons com es connecten les unitats.*

| Família | Model | Idea |
|---|---|---|
| **Totalment connectada** | MLP · *avui* | Tota unitat veu tota entrada; vectors de features |
| **Convolucional** | CNN · *propera sessió* | Connexions locals amb pesos compartits; imatges |
| **Recurrent** | RNN | Connexions que tornen enrere; estat ocult que viatja; seqüències |
| **Atenció** | Transformer | Cada element pesa la resta; els models de llenguatge actuals |

- **MLP, CNN i Transformer calculen cada sortida en un sol passe cap endavant; les RNN són les úniques amb cicles.**
- **Les cinc preguntes, respostes**:
  1. *Pot calcular una neurona?* → **Sí**: suma ponderada + llindar dibuixa una línia. **AND i OR, però no XOR.**
  2. *Pot aprendre sola?* → **Sí, amb la regla del perceptró, si les classes són linealment separables.**
  3. *Com superem el límit?* → **Capes ocultes amb activació no lineal.** Una capa oculta aproxima qualsevol funció contínua — *però representar no és aprendre: no assegura ni que el descens del gradient trobi els pesos, ni que la xarxa generalitzarà.*
  4. *Com s'entrena?* → **Descens del gradient sobre una pèrdua, amb activacions suaus (ReLU) i backpropagation.**
  5. *Què surt de la xarxa?* → **Lineal, sigmoid o softmax amb MSE o cross-entropy: els models que ja coneixies, sobre features apreses.**
- **Mans a l'obra (Session8.ipynb, Keras/Colab)**: neurona sola en NumPy; classificador Fashion-MNIST; regressió California housing; desar/restaurar models i early stopping; exercici — millorar l'accuracy de validació **avaluant al test només un cop, al final**.
- **Juguem (playground.tensorflow.org, 10 min)**: cercle sense capa oculta — per què falla? i amb features $X_1^2$, $X_2^2$; XOR amb el mínim de neurones ocultes que el resol; espiral amb ≤2 capes ocultes — arquitectura i pèrdua al taulell; xarxa igual amb **ReLU, tanh i sigmoid** — quina s'entrena més ràpid?
- **Exit ticket**: per què una xarxa amb activacions lineals no és més expressiva que una capa? · 5 carpetes de correu → quina sortida i quina pèrdua? · què queda clar? *La propera sessió comença amb les dues respostes més comunes a la 3a.*

---

## Enllaços relacionats
- [[ML3 — Regressió]]
- [[ML4 — Classificació]]
- [[ML5 — SVM]]
- [[ML6 — Machine Bias]]
- [[Regressió Logística]]

---

## Dubtes / a revisar
- Rang de diapositives (D1-54) verificat contra el text del PDF; les fórmules són imatges al PDF — comprovar-les amb les diapositives originals.
- L'activitat de dissenyar pesos (D12-13) i els conjunts A/B/C (D15) són figures sense text; resumides a partir dels gràfics.
