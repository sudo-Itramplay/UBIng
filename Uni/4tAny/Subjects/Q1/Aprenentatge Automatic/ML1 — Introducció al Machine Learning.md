---
data: 2026-12-24
assignatura: AA
parcial: 
tags:
  - tipus/teoria
  - assignatura/AA
---

# ML1 — Introducció al Machine Learning
**Referència: ML1-2126.pdf (D1-61)**

---

## Presentació del curs: objectius i prerequisits
**Referència: Diapositives 1-5**

- Primera sessió del curs **Aprenentatge Automàtic** (Enginyeria Informàtica, 2026-2027): **Santi Seguí** (teoria) i **Muriel Rovira** (laboratoris).
- **Objectius**: introducció descriptiva a tècniques i mètodes d'**Machine Learning**; coneixement dels **principis** en què es basen aquestes tècniques; dels principis d'**avaluació** dels mètodes d'aprenentatge; i **contacte pràctic** amb exemples representatius i diversitat de dades.
- **Prerequisits**: conceptes de **Càlcul i Àlgebra**; algunes idees de **Probabilitat i Estadística**; **curiositat per la Intel·ligència Artificial**.

---

## Organització i calendari
**Referència: Diapositives 6-11**

- **Teoria 2h/setmana** (dilluns 15.00-17.00h) introdueix els conceptes teòrics — el calendari (D10) mostra també una franja de **teoria dimecres 17.00-19.00h**; **pràctiques 2h/setmana EN PARELLES** (dimarts/dimecres 15.00-17.00h), llenguatge **Python**.
- Coordinació via **Campus Virtual** i **GitHub del curs** (github.com/ssegui/ml_ub): làmines de les sessions, guions de les pràctiques, entregues i documentació complementària.
- Assignatura: **6 crèdits**, optativa de **4t curs**, codi 365828 (Dpt. de Matemàtiques i Informàtica).
- **Mapa del curs** (teoria): Introducció → *"A typical Machine Learning project"* → [[ML3 — Regressió]] → [[ML4 — Classificació]] → **Training Models** → [[ML5 — SVM]] → [[ML7 — Trees]] → **Boosting/Bagging/Ensembles** → [[ML9 — NN]] → **Convolutional Neural Networks** → **Unsupervised Learning**.
- **4 projectes** pràctics (en parelles), cadascun un **25%**: *You First Data Science Problem* · *A Regression Problem* · *A Classification Problem* · *A Neural Network Problem*, amb **defenses** durant el curs.
- Dates: **1r parcial 5-11-2026** (18.00-21.00) · **Final 11-1-2027** (15.00-20.00) · **Reavaluació 29-1-2027** (15.00-20.00).

---

## Avaluació i recursos
**Referència: Diapositives 12-17**

- **Avaluació continuada**: participació + lliurament dels projectes **60%** + examen **40%**; els projectes **s'han de defensar** davant el professor (valida coneixements i autoria).
- **Avaluació única**: projectes **50%** + examen **50%** (la diapositiva no hi esmenta la defensa).
- Cada projecte té la seva puntuació; nota final entre **4 i 10**; **NT i NP** han de tenir com a mínim **3,5** per poder fer mitjana.
- **Recursos**: GitHub del curs + Campus Virtual; programari **Python**; bibliografia: *Hands-on Machine Learning with Scikit-Learn, Keras, and TensorFlow* (**Aurélien Géron**).

---

## Què és Machine Learning?
**Referència: Diapositives 19-20**

- Definició clàssica (**Arthur Samuel, 1959**): "la ciència i l'art" de programar ordinadors perquè **aprenguin de les dades**; el camp d'estudi que dóna als ordinadors la capacitat d'**aprendre sense ser programats explícitament**.
- Definició formal (**Tom Mitchell, 1997**): estudi d'algorismes que **millorin el seu rendiment P** en una **tasca T** amb **experiència E** → tasca ben definida = triplet **⟨P, T, E⟩**.

---

## Galeria d'exemples
**Referència: Diapositives 21-34**

- **Classificació i detecció**: filtre de **spam** (classificador → safata d'entrada vs carpeta SPAM), detecció de **cara** amb *bounding boxes*, detecció de **frau de targeta** (model predictiu → *fraud score* → investigadors → **bucle de feedback** al model).
- **Recomanació i opinió**: recomanador de **Netflix** ("Because you watched..."), **sentiment analysis** de tuits de companyies aèries (febrer 2015: **63% negatiu**; pic durant una tempesta hivernal — servei al client i vols retardats).
- **Conducció autònoma**: **Tesla** — detecció d'objectes i carrils amb càmeres; "1.300 milions de milla de dades".
- **Salut**: **càmera-càpsula** i imatges d'**endoscòpia** de l'aparell digestiu (reconeixement d'imatge mèdica).
- **Teledetecció i clima**: classificació **satel·lital del cobert del sòl** (imatge → mapa de cobert per colors) i visualització del **canvi climàtic**.
- **Llenguatge i coneixement**: **Skype Translator** (traducció en temps real) i **IBM Watson**, superordinador que va guanyar *Jeopardy!* (2011).
- ⚠️ **Cas de fracàs**: una IA de Microsoft va publicar a Twitter contingut **racista, antisemita i homòfoba** en menys d'un dia → la van **desactivar**.
- Tancament de la galeria: diapositiva *"Science Fiction or Future?"*.

---

## Exemple: preu d'habitatges (regressió)
**Referència: Diapositives 35-39**

- **Tasca**: predir el **preu de venda** d'un habitatge a partir dels **metres quadrats** (8 observacions; ex. 50 m² → 250.000, 120 m² → 800.000).
- **Model lineal simple** (predicció $\hat{Y}$):
  $$\hat{Y} = bX + a \qquad \text{price} = w_0 + w_1 \cdot \text{meters}$$
- **Ajust** sobre les dades (cada m² extra afegeix **7.341**; prediccions D38: 50 m² → 232.015, 120 m² → 745.885):
  $$\text{price} = -135035 + 7341 \cdot \text{meters}$$
- L'**objectiu és minimitzar l'error** entre cada punt i la recta → **funció de cost** (error quadràtic mitjà):
  $$\text{cost} = \frac{1}{N}\sum_{i=1}^{N} (y_i - \hat{y}_i)^2$$
- Es minimitza el cost sobre les **dades d'entrenament** (superfície **convexa**) → introducció de l'**optimització** de models; veure [[Descens del Gradient Estocàstic]] i [[ML3 — Regressió]].

---

## Tipus de ML i workflow
**Referència: Diapositives 40-42**

- **Tipus d'aprenentatge**:
  - **Supervised Learning** → **Classificació** i **Regressió** ([[ML4 — Classificació]], [[ML3 — Regressió]]).
  - **Unsupervised Learning** → **Clustering**.
  - **Reinforcement Learning** → **aprendre dels errors**.
- **Workflow típic** (5 passos): **1. Obtenir dades → 2. Netejar, preparar i manipular → 3. Entrenar el model → 4. Test → 5. Millorar**.
- **Mapa de paraules** (D42): **Data Science** al centre, amb **Machine Learning** i **Artificial Intelligence**, i termes associats: *Dirty/Big/Fat Data*, *Data Mining*, *Clustering*, *Reinforcement Learning*, *Deep Learning*.

---

## IA, ML, Deep Learning i Data Science
**Referència: Diapositives 43-54**

- **IA**: disciplina dels sistemes capaços de tasques que requereixen **intel·ligència humana** (percepció visual, llenguatge, decisió, planificació, raonament); es divideix en **General IA** (raonament transversal) i **Narrow AI** (una tasca molt concreta).
- **ML** = **subconjunt de la IA**: algorismes que **aprenen de les dades** i milloren amb l'experiència (**comportament inductiu**).
- **Deep Learning** = ML que fa servir una classe particular d'algorismes: **xarxes neuronals**.
- **Evolució**: IA (anys 50-70) → ML (anys 80-2000) → **DL** (anys 10: el *boom* de la IA).
- **Data Science**: **metodologia multidisciplinària** per definir què volem fer amb les dades, com avaluar els algorismes, quines decisions es poden fonamentar en dades i com combinar evidències de diverses fonts (HBR 2012: *"Data Scientist: The Sexiest Job of the 21st Century"*, Davenport & Patil).
- **Venn de Drew Conway**: **domini** + **matemàtiques/estadística** + **computer science**; interseccions → recerca tradicional (mat+domini) i **ML** (mat+CS); centre → **Data Science**; *danger zone* → domini+CS **sense** matemàtiques.
- **Data Science Hierarchy of Needs** (de baix a dalt): **Collect → Move/Store → Explore/Transform → Aggregate/Label → Learn/Optimize → AI/Deep Learning**.
- **Mètode científic** (l'observació científica des de Galileu): pregunta → recerca → hipòtesi → experiment → anàlisi i conclusions → comunicar; les dades experimentals es converteixen en **recerca de fons** del següent experiment.
- **Data Science Path**: **Question → Acquire → Describe → Discover → Analyze → Predict → Evaluate** (quin vull? fonts i fiabilitat → entendre el contingut → relacions clau → resultats futurs → es compleixen les expectatives?).

---

## Reptes principals del ML
**Referència: Diapositives 55-60**

- **Quantitat insuficient de dades**: amb prou dades, algorismes molt diferents **renden gairebé igual** (**Peter Norvig**, *The Unreasonable Effectiveness of Data*); però les dades són **caras** i els conjunts petits són habituals.
- **Dades d'entrenament no representatives**: la mostra ha de **representar els nous casos** → perill de **sampling bias**.
- **Dades de mala qualitat**: errors, *outliers*, soroll → es poden **descartar els outliers**; valors **absents** → **treure les instàncies**, **treure les features** o **imputar-les**.
- **Features irrellevants**: calen prou **rellevants** i poques **irrellevants** → **feature engineering** = *feature selection* + *feature extraction* + crear features noves amb dades noves.
- **Overfitting**: el model s'ajusta **massa bé** a l'entrenament ("*too good to be true*"), frontera massa flexible → **no generalitza**.
- **Underfitting**: model **massa senzill** per explicar la **variància** de les dades.
- Veure també [[ML6 — Machine Bias]] i [[Avaluació de Classificadors]].

---

## Propera sessió i primer projecte
**Referència: Diapositiva 61**

- Notebook de la sessió: **Session1.ipynb** al GitHub del curs.
- **Primer projecte**: competició Kaggle [ml-ub-2026-project-1](https://www.kaggle.com/competitions/ml-ub-2026-project-1) → **1 punt** + **0,25 extra** per al guanyador.

---

## Enllaços relacionats
- [[ML2 — Fonaments]]
- [[ML3 — Regressió]]
- [[ML4 — Classificació]]
- [[ML5 — SVM]]
- [[ML6 — Machine Bias]]
- [[ML7 — Trees]]
- [[ML9 — NN]]
- [[Descens del Gradient Estocàstic]]
- [[Avaluació de Classificadors]]

---

## Dubtes / a revisar
- La galeria d'exemples (D21-34) són diapositives només d'imatges: resum fent servir títols i descripcions de les figures.
- Dates i horaris d'examen, codi i crèdits provenen de la captura de la web UB (D9); els percentatges d'avaluació són text dels slides (D13-14); confirmar a classe.
- El pes exacte de la "participació" dins del 60% de l'avaluació continuada no es detalla al PDF.
