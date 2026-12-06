---
id: R03-ResumProfe-Proteccio-Dades
aliases:
  - R03 Resum profe
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: 2026-11-24
---

# R03 — Protecció de dades (Resum del professor, Lliçó 3)

Resum del PDF **«03. Lliçó 3 (Resum profe).pdf»** (13 pàgines): la versió del professor de la mateixa lliçó que les diapositives ([[R03-Diap-Proteccio-Dades]]) — mateixos continguts, però **més desenvolupats** i amb tres afegits que no surten a les diapositives: **pseudonimització vs anonimització**, **l'edat del consentiment** i **bretxes de seguretat i sancions**.

> [!info] Marc
> Les sortides professionals del Grau en què la normativa de protecció de dades és especialment rellevant: **direcció de projectes de programari, gestió i explotació del coneixement en suport digital, anàlisi i programació d'aplicacions** — i sobretot el **disseny i desenvolupament de models d'IA**. Durant **tot el cicle de vida** d'un sistema d'IA es recullen, utilitzen, transformen, conserven i suprimeixen dades; quan són **dades personals**, aquestes operacions queden subjectes al **RGPD**. Al final de la lliçó s'aplica a cada fase.

**Referència: Resum profe, pàgina 1**

## Àmbit objectiu: dada personal i tractament

- **Dada personal** (art. 4.1 RGPD): tota **informació sobre una persona física identificada o identificable**. *Identificable* = no identificada amb exactitud, però determinable **directa o indirectament** mitjançant un identificador (nom, número d'identificació, dades de localització, **identificador en línia (IP)**, o elements de la identitat física, fisiològica, genètica, psíquica, econòmica, cultural o social).
- **Tractament** (art. 4.2): **qualsevol operació** o conjunt d'operacions sobre dades personals, **automatitzats o no**: recollida, registre, organització, estructuració, conservació, adaptació/modificació, extracció, consulta, utilització, comunicació per transmissió, difusió, acarament/interconnexió, limitació, supressió, destrucció.
- **Pregunta del PDF**: *el prompt que introduïm a un LLM pot contenir dades personals? Quan i en quin cas?*

> [!note] A classe
> Aquesta pregunta va quedar oberta a classe: **sí, quan el prompt descriu una persona física identificada o identificable** — llavors escriure'l ja és tractament i cal base legitimadora. Qualsevol cosa que es faci amb una dada personal (inclosa anonimitzar-la o eliminar-la) és tractament; **una empresa és persona jurídica → no és el "interessat" d'aquest règim**.

**Referència: Resum profe, pàgines 2-3**

## Pseudonimització vs anonimització

Bloc **exclusiu del resum del professor**:

- **Informació anònima** (Atès 26 RGPD): dades **sense relació** amb una persona física identificada o identificable.
- **Informació pseudonimitzada** (art. 4.5 RGPD): dades que **no es poden atribuir** a una persona **sense informació addicional**, que ha de constar **per separat** i sota **mesures tècniques i organitzatives** que impedeixin la reatribució.
- Transformar dades personals en anònimes/pseudonimitzades **és un tractament**:
    - **Anonimització** genera **un** conjunt nou de dades.
    - **Pseudonimització** genera **dos** conjunts nous: les dades pseudonimitzades + la **informació addicional** que permet revertir-les.
- La dada és **anonimitzada** quan **no hi ha probabilitat raonable** que cap persona pugui reidentificar — avaluació que pondera **costos, temps i mitjans tecnològics** (actuals i futurs).

> [!warning] On es confonen
> **Pseudonimitzada ≠ anonimitzada**: si existeix (o podrà existir) la informació addicional per revertir-ho, la dada **continua sent personal** i l'RGPD s'hi aplica.

> [!tip] A classe
> «Abans d'entrenar un model d'IA amb un conjunt de dades, cal **distingir entre dades realment anonimitzades i dades només pseudonimitzades**» — la pseudonimització té **dos grups de dades separats** (les dades + la informació addicional).

**Referència: Resum profe, pàgina 3**

## Àmbit territorial (art. 3 RGPD)

**Dos criteris** perquè s'apliqui la normativa europea:

- **Territorialitat del responsable** (art. 3.1): el responsable té **establiment a la UE** — s'aplica amb independència d'on es faci materialment el tractament i d'origen de les dades.
- **Territorialitat del tractament** (art. 3.2): responsable **fora de la UE**, però tractament sobre **interessats que resideixin a la Unió** quan:
    - s'**ofereixen béns o serveis** a persones al territori de la Unió, o
    - l'activitat **controla el comportament** de persones a la Unió (ex. **cookies**).

> [!note] A classe
> «Si el del tractament està dins la Unió, encara que rebi dades de fora ha de fer el tractament que toca»; i «si **qualsevol dels dos implicats** (tractat/tractador) és de la Unió, s'aplica la Unió». Vegeu els 4 escenaris de banderes a les diapositives ([[R03-Diap-Proteccio-Dades]]) i el matís del **VPN** als Dubtes d'aquella nota.

**Referència: Resum profe, pàgina 4**

## Els subjectes rellevants

- **Responsable del tractament**: persona física o jurídica (o autoritat pública) que **determina les finalitats** (per a què?) **i els mitjans** (com?) i estableix relacions amb els interessats.
- **Encarregat del tractament**: tracta dades **per compte del responsable, sota les seves ordres i instruccions**; nomenat pel responsable; formalització per **contracte o acte jurídic amb contingut mínim** (entre el qual, les **funcions concretes** de què respon l'encarregat). L'**AEPD** publica **models de clàusules contractuals**.
- **Delegat de protecció de dades (DPO/DPD)** — obligatori en **tres casos alternatius**: autoritats/organismes públics (excepte poder judicial); **observació habitual i simultània** d'interessats **a gran escala**; tractament de **dades sensibles a gran escala**.

> [!warning] On es confonen
> **Responsable = decideix** (finalitats + mitjans); **encarregat = executa per compte d'altre**; **DPO = vigila el compliment** (funció de control, no de decisió).

> [!tip] Reflexió del PDF
> L'empresa que **desenvolupa** un model i la que el **desplega** per prestar el servei poden assumir funcions diferents segons **qui determini finalitats i mitjans**. **No importa qui l'hagi desenvolupat en primer lloc.**

**Referència: Resum profe, pàgina 5**

## Quan podem tractar dades personals? Les bases de legitimació

En compliment del **principi de licitud** (arts. 5.1.a i 6 RGPD), cal una **base de legitimació** que justifiqui el tractament. Sis:

- **Consentiment** de l'interessat.
- **Execució d'un contracte** del qual l'interessat sigui part.
- **Compliment d'una obligació legal** imposada al responsable o encarregat.
- **Protecció dels interessos vitals** de l'interessat o d'un tercer.
- **Compliment d'una missió d'interès públic**.
- **Interessos legítims** del responsable, l'encarregat o un tercer.

> [!tip] Reflexió del PDF
> Per **reutilitzar** dades personals en l'entrenament d'un model: cal identificar la **base jurídica** aplicable i valorar la **finalitat** del tractament.

> [!note] A classe
> «El **consentiment és la base de la licitimitat**» (la més habitual, però no l'única). Exemples de tractament **sense consentiment** (per llei o interès legítim): els registres de morosos — **CIRBE** (Banc d'Espanya, nacional) i **ASNEF** (empresa privada).

**Referència: Resum profe, pàgina 6**

## El consentiment: contingut i límits

**Definició** (art. 4.11 RGPD): «manifestació de voluntat **lliure, específica, informada i inequívoca** per la qual l'interessat accepta —ja sigui mitjançant una **declaració**, ja sigui mitjançant una **acció afirmativa clara**» el tractament per a les finalitats comunicades.

**Condicions de validesa**:
- **Lliure**: sense coaccions, violència, intimidació, error o dol de cap mena.
- **Específic**: per a un conjunt **determinat** de finalitats.
- **Informat**: el responsable ha comunicat **quines categories de dades** necessita i **per a què**.
- **Inequívoc**: sense dubtes ni imprecisions.
- **Materialització**: per **declaració** (escrit acceptat o signat) o per **acció afirmativa clara** (marcar el requadre de la política de protecció de dades abans del registre).
- **Revocable**: en tot cas i en tot moment.

**L'edat** (legislació espanyola, dues franges):
- **A partir de 14 anys**: els menors poden consentir **per si mateixos**, excepte si la llei (o el contracte) exigeix el vist-i-plau dels titulars de la **potestat parental o de la tutela**.
- **Menors de 14 anys**: sempre **a través** dels titulars de la potestat parental o de la tutela.

> [!warning] A classe
> «**Una casella ja marcada no és afirmatiu** — s'ha de marcar» (STJUE Planet49). I: «**les de les xarxes socials són sempre o pràcticament tots il·legals**» — per caselles premarcades, consentiments tàcits («si et registres, acceptes...») i consentiments en paquet. **Cada tractament ha de tenir un consentiment independent**; els tractaments obligatoris aliens al consentiment els defineix **la llei pròpia**, no l'app.
> I pel to d'examen: «**no afegir res de coses d'Espanya**» — amb el RGPD en castellà/català en basta; només l'essencial espanyol (vegeu Dubtes).

**Referència: Resum profe, pàgines 6-7**

## Els 7 principis del tractament (versió resum profe)

- **1. Exactitud de les dades**: les dades tractades han de ser **iguals a les proporcionades per l'afectat**, sense incorreccions ni desviacions. Drets correlatius: **accés** (conèixer el contingut exacte) i **rectificació**. Inclou mantenir-les **actualitzades** (canvis de domicili, gènere, nom/cognom, estat civil...).
- **2. Confidencialitat de les dades**: seguretat **adequada**, amb mesures tècniques i organitzatives; inclou la **integritat** (evitar tractament no autoritzat/il·lícit i pèrdua, destrucció o dany accidental). **Perviu**: el deure sobreviu a la fi de la relació (comercial/contractual) que motivà l'entrega de les dades.
- **3. Prohibició general de tractar «categories especials de dades» (dades sensibles)**: origen ètnic o racial, opinions polítiques, conviccions religioses o filosòfiques, afiliació sindical, dades genètiques (ADN), dades biomètriques d'identificació unívoca, dades de salut, vida sexual o orientació sexual. **Excepcions**: consentiment **explícit** (a Espanya, **no suficient** per a ideologia, afiliació sindical, religió, orientació sexual, creences o origen racial/ètnic); **interessos vitals** (ex. transfusió urgent en entrar a un hospital); dades **fetes públiques per l'interessat** (ex. xarxes socials); **tutela judicial efectiva** (presentar una demanda); **interès públic essencial** (emparat per norma amb rang de llei); **medicina preventiva o laboral**, diagnòstic mèdic, assistència sanitària (emparat per llei); **salut pública** (emparat per llei).
- **4. Licitud, lleialtat i transparència**: tractament conforme a la llei → **quan existeix una base de legitimació**.
- **5. Limitació de la finalitat**: finalitats **determinades, explícites i legítimes**; tractament **compatible** amb les finalitats manifestades.
- **6. Minimització**: dades **adequades, pertinents i limitades al necessari** per a la finalitat — les mínimes possibles.
- **7. Limitació del termini de conservació**: mantenir les dades el **menor temps possible**, proporcional a la finalitat.

> [!warning] Discrepància de numeració
> Les **diapositives** numeren **9 principis** (hi entren «consentiment de l'afectat» i «obligatorietat del tractament» com a principis); aquest resum n'assenyala **7**. **No barregis els recomptes a l'examen** — i a la resposta, cita els principis amb el **nom**, no amb el número.

> [!tip] Reflexió del PDF
> «Les dades obtingudes per prestar un servei **no es poden destinar automàticament a entrenar nous models**: cal examinar-ne la **compatibilitat** amb la finalitat inicial.»

> [!note] A classe
> «La **finalitat ha d'estar MOLT ben definida** i el tractament ha de ser **compatible**» — és el nucli del principi de limitació de la finalitat.

**Referència: Resum profe, pàgines 7-9**

## Els drets dels interessats (ARSULIPO)

- **Origen**: **ARCO** (accés, rectificació, cancel·lació, oposició — LOPD antiga). **Ara**: **ARSULIPO** = **A**ccés, **R**ectificació, **SU**pressió (antiga cancel·lació, "dret a l'oblit"), **LI**mitació del tractament, **P**ortabilitat, **O**posició — més el dret a **no ser objecte d'una decisió basada únicament en el tractament automatitzat**.
- **Qui els exerceix**: l'interessat **directament**, o un **representant legal** (titulars de la potestat parental/tutela dels **menors de 14 anys**) o **voluntari** (poder especial, poder preventiu...).

### Els drets, un per un

- **Accés**: confirmació de si es tracten dades que l'afecten; en cas afirmatiu: **finalitats, categories de dades, destinataris** (altres responsables), **termini de conservació**.
- **Rectificació**: corregir dades **inexactes o incompletes**; el responsable **comunica el resultat** als tercers responsables a qui va comunicar les dades inexactes.
- **Supressió / oblit**: eliminar les dades si: ja no són **necessàries**; es **retira el consentiment** (sense altres finalitats lícites); **oposició** sense motius legítims que justifiquin continuar; tractament **il·lícit**; una **norma amb rang de llei** ho obliga. **El responsable pot oposar-se** si el tractament és necessari per a la **llibertat d'expressió i informació**, es basa en **obligació legal** o en **interès públic de salut pública**. També comunicació del resultat a tercers.
- **Limitació del tractament**: des de l'exercici, el responsable **necessita el consentiment exprés per a cada tractament nou**. Procedeix quan: s'**impugna l'exactitud** (rectificació en curs); tractament **il·lícit**; **oposició** sense motius legítims.
- **Portabilitat**: rebre les dades **facilitades pel mateix interessat** en **format estructurat, d'ús comú i lectura mecànica** + transmissió **sense obstacles** a un nou responsable (i, si és possible, que l'antic la comuniqui directament). **Condicions**: base = **consentiment** + tractament per **mitjans automatitzats**.
- **Oposició**: oposar-se **en qualsevol moment** al tractament, per **motius relacionats amb la situació personal**.
- **No ser objecte d'una decisió basada únicament en el tractament automatitzat**: sense intervenció humana, que «produeixi efectes jurídics en ell o l'afecti significativament de manera similar». **No procedeix** si: la decisió és necessària per **subscriure o executar un contracte**; està **autoritzada** pel dret de la UE o dels Estats membres; hi ha **consentiment exprés**. En el primer i tercer cas, mesures mínimes de salvaguarda: **intervenció humana**, expressar el **punt de vista** i **oposar-se** a la decisió.

> [!warning] On es confonen
> **Supressió i limitació són alternatives, no acumulables**: quan el tractament és **il·lícit** o quan hi ha **oposició sense motius legítims**, l'interessat tria **un dels dos drets, no ambdós**. També el responsable pot oposar-se vàlidament a la limitació per circumstàncies taxades; i comunicació del resultat a tercers, com als altres drets.

> [!note] A classe
> El professor va marcar com a especialment importants el **dret de limitació** («difícil... fer-lo especialment important») i **el 7è** («molt important»). La portabilitat: «**empaquetar les dades per passar-les entre empreses**» (Movistar → Vodafone, art. 20 RGPD).
> I el comentari cryptic: «el llistat de clàusules no ens ho demanarà» — probablement referit als **models de clàusules contractuals de l'AEPD** per a encarregats (no cal memoritzar el text de les clàusules). Vegeu Dubtes.

**Referència: Resum profe, pàgines 9-11**

## Bretxes de seguretat i sanció

Bloc **exclusiu del resum del professor**:

- **Deure**: el responsable i l'encarregat han d'adoptar **mesures organitzatives i tècniques suficients** per evitar incidents o **bretxes de seguretat** — que ningú no autoritzat accedeixi a les dades.
- **Bretxa de seguretat** = violació dels sistemes de seguretat que resulti en **destrucció, pèrdua o alteració** (accidental o il·lícita) de dades personals, o **comunicació o accés no autoritzats**.
- **Règim en 3 passos** segons el risc (avaluació de risc per als drets fonamentals):
    1. **Sense risc** → documentar la bretxa al **registre de violacions de seguretat**.
    2. **Amb risc** → a més, mesures de mitigació + **notificar a l'autoritat de control (AEPD/ACPD) en no més de 72 hores** des que se'n té constància.
    3. **Risc alt** → a més de tot l'anterior, **comunicar la bretxa als interessats afectats**.

**Sancions (art. 83 RGPD)**:

| Infracció | Article RGPD | Sanció màxima |
|---|---|---|
| No aplicar **mesures tècniques i organitzatives de seguretat** adequades | Art. 32 | 10 M€ o el **2%** de la facturació anual mundial |
| **No notificar** una bretxa a l'autoritat de control quan sigui obligatori | Art. 33 | 10 M€ o el **2%** |
| **No comunicar** una bretxa a les persones afectades quan sigui obligatori | Art. 34 | 10 M€ o el **2%** |
| **Incomplir una ordre** de l'autoritat de control | Art. 58 i 83 | **20 M€ o el 4%** |

> [!note] A classe
> «Si dissenyem IA fàcilment hackejable, la sanció màxima està en **10 M€ i 2% de la mundial**» — coherent amb l'art. 83.4 RGPD (mesures de seguretat del 32 / notificació del 33 / comunicació del 34). També l'interessat pot **reclamar a l'autoritat de control** si la bretxa vulnera els seus drets.

**Referència: Resum profe, pàgina 12**

## Aplicació al cicle de vida d'un sistema d'IA (7 fases)

> [!note] A classe
> Bloc «mig important»: **unir-ho amb els principis, fer-ho curt** (cada fase, ~3 seccions). El desplegament es va explicar «super mega ràpid» — comentar-ho i poc més.

- **1. Concepció**: identificar **categories de dades** necessàries, **fonts** d'obtenció i **finalitats**; eventual **recollida exploratòria** per estudiar la viabilitat. Aquí emergeix el **responsable del tractament** — el subjecte al qui s'imposen la majoria d'obligacions.
- **2. Disseny i desenvolupament**: recollida de dades d'entrenament (fonts públiques, tercers, bases pròpies), **web scraping**, neteja/filtratge/deduplicació/transformació, **pre-training**, **fine-tuning**, eventual anonimització/pseudonimització.
    - **Ús primari** (dades recollides per entrenar): informar les persones + aplicar la **minimització** — recopilació **no indiscriminada**.
    - **Ús secundari** (reutilització): avaluar **compatibilitat** amb la recollida inicial. Per **arxiu d'interès públic, recerca científica i història, i finalitats estadístiques**, l'RGPD considera la reutilització **compatible**, subjecta a les **salvaguardes de l'art. 89 RGPD**.
    - **«Recerca científica»**: l'**Atès 159 RGPD** opta per una **definició extensiva** — «el tractament de dades personals amb finalitats científiques ha d'interpretar-se [...] de manera àmplia, que inclogui, per exemple, el desenvolupament tecnològic i la demostració, la investigació aplicada i la investigació finançada pel sector privat [...] també els estudis realitzats en interès públic en l'àmbit de la salut pública».
    - Com és tan ampli, l'**EDPB** fixa **sis criteris indicatius** de quan la recerca gaudeix de la presumpció de compatibilitat: (1) **enfocament metodològic i sistemàtic** (pla de recerca amb objectiu concret, no merament hipotètic); (2) **estàndards ètics**; (3) **verificabilitat i transparència** (resultats i mètode subjectes a crítica pública o revisió per parells — publicitat present o futura justificada); (4) **autonomia i independència** (equips preparats; no importa si és acadèmia, ONG, institució pública o empresa — sempre sense **conflictes d'interès**); (5) **acréixer el coneixement general de la societat i el seu benestar**; (6) **potencial de contribuir** al coneixement científic existent o aplicar-lo de manera innovadora. **Si no concorren tots sis**, el responsable ha de justificar-ho molt bé.
- **3. Verificació i validació** (prèvia a la posada en funcionament): **test datasets**, proves de rendiment amb **benchmark datasets**, **casos adversaris** per detectar vulnerabilitats, anàlisi de resultats, comparació de sortides amb resultats esperats.
- **4. Desplegament** — **tres escenaris**: el desenvolupador **també desplega i explota** (conserva les obligacions de responsable); el desenvolupador **ven o llicencia** el sistema a un tercer (qui l'explota); el desenvolupador **proveeix el model** i el tercer crea el sistema en què s'integra. Dades de la fase: configuració i integració, proves de desplegament, configuració d'usuaris (identificadors, perfils, rols, permisos), **bases de coneixement (RAG)** i dades tècniques (registres de configuració, identificadors d'administradors, seguretat de la infraestructura).
    - **Rols**: el **tercer que compra o llicencia** serà, habitualment, **responsable del tractament** (decideix finalitats de les dades dels usuaris en operació). El **desenvolupador** pot seguir sent **responsable** (si usa dades per a finalitats pròpies, ex. millora contínua) i, a més, **encarregat** per delegació del tercer, si allotja el sistema o hi accedeix per prestar el servei.
- **5. Operació i monitoratge**: dades d'**identificació i autenticació** d'usuaris, **historial de converses** (LLM), **usage logs**, **user queries** (prompts), **telemetria** (identificadors tècnics, IP, dates, hores, sessions, errors), **analytics** (patrons d'utilització), **output data**. Els **usuaris que publiquen dades personals** tenen la consideració de **responsables conjunts** del tractament, amb el tercer (o desenvolupador) que els posa el sistema a disposició.
- **6. Reavaluació**: corregir errors o **reentrenar** amb dades addicionals (*retraining datasets*, monitoratge, *user feedback*, *evaluation sets*).
- **7. Retirada**: què es **conserva, arxiva o elimina** (dades d'entrenament, registres operatius, dades d'usuaris) — observant la **limitació del termini de conservació** i el **dret de supressió**.

> [!tip] Reflexió final del PDF
> «Les decisions sobre l'obtenció, la preparació, la reutilització, l'accés, la conservació i la supressió de dades s'han de prendre **des de la concepció** del sistema i **revisar-se durant tota la seva vida útil**. La protecció de dades **no és una comprovació jurídica afegida després del desenvolupament**, sinó una **condició del disseny i de l'operació** del sistema.»

> [!note] A classe
> «S'ha de tenir en compte **tot al develop**» — és exactament aquesta idea: la PD va des de la fase 1, no s'afegeix al final.

**Referència: Resum profe, pàgina 13**

## Dubtes / a revisar

- [ ] **Recompte de principis: 7 (resum profe) vs 9 (diapositives)** — el resum numera exactitud, confidencialitat, sensibles, licitud, finalitat, minimització, conservació; les diapositives hi afegeixen «consentiment de l'afectat» i «obligatorietat». Citar per **nom** a l'examen.
- [ ] **«NO AFEGIR RES DE COSES D'ESPANYA, vull dir, hi ha una cosa»** (classe 6) — interpretació: no omplir la resposta de referències espanyoles; quina és «la una cosa» espanyola que sí cal? (art. 7 LOPDGDD sobre menors? art. 6.3?) Confirmar.
- [ ] **«El llistat de clàusules no ens ho demanarà»** (classe 6) — referit als **models de clàusules contractuals de l'AEPD** (pàgina 5 del resum)? Confirmar.
- [ ] **CIRBE i "no registra impagaments"** (classe 6): el CIRBE (Banc d'Espanya) centralitza riscos de crèdit; ASNEF és privat. La frase de classe és imprecisa — no citar-la literalment a l'examen sense haver-la confirmat.
- [ ] **Amb VPN deixa d'aplicar** (classe 5): vegeu [[R03-Diap-Proteccio-Dades#Dubtes / a revisar]] — probable context específic de classe.
- [ ] El resum no desplega la **resposta** a la pregunta del prompt/LLM (pàgina 2) — només la pregunta.
- [ ] La **il·lustració del cicle d'IA** (pàgina 1, d'Isabel Barberá, EDPB) és només imatge: no s'ha transcrit; els continguts de les fases consten al text de la pàgina 13.

## Enllaços relacionats

- [[T3-Proteccio-de-Dades]] — nota consolidada del tema
- [[R03-Diap-Proteccio-Dades]] — diapositives de la mateixa lliçó (4 escenaris territorials, ARCO/ARSULIPO, detall del consentiment)
- [[R03-Casos-Enunciat]] — casos pràctics d'aquesta lliçó (formularis Kutxabank i Dojo Tarraco)
- [[_Index_LG]] — índex de l'assignatura
- [[Classes/classe5]] · [[Classes/classe6]] — apunts de classe d'aquesta lliçó
- [[Guia-PAC1-Casos-Practics]] — mètode i preparació de la PAC 1
