---
id: T3-Proteccio-de-Dades
aliases:
  - Protecció de dades
  - Tema 3 Legislació
  - RGPD
  - Lliçó 3 Legislació
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: 2026-11-24
---

# T3 — Protecció de dades (RGPD)

Aquest és el tema on cau **la pregunta difícil de la PAC 1**. El professor ho va dir explícitament i la resta de la lliçó és el que cal tenir més collat:

> [!warning] Pes a l'examen: **el més alt** — de les 8 preguntes de T3 + T4 en surten les d'aquest tema
> - **Repartiment dit a classe:** de les **10 preguntes** de l'examen, **8 surten de T3 + T4** (les altres **2**, de T1 + T2 junts). Aquestes 8 **es reparteixen entre T3 i T4**.
> - **"Un de protecció de dades molt difícil"** → el professor va avisar que la pregunta de dades és la que costa.
> - **"Les de les xarxes socials són sempre o pràcticament tots il·legals"** ([[Classes/classe6]]).
> - **"Quant més curt millor"**: el que es demana és *enunciat → article → conseqüència*, no un assaig.
> - Format: **10 preguntes, se'n trien 5**, 60 min, sense materials (dilluns 30/11/2026).
> - **Referència: [[Guia-PAC1-Casos-Practics]] + [[Classes/classe5]] + [[Classes/classe6]]**

La lliçó té dues meitats: **la teoria** (fonament, àmbits, subjectes, bases, principis, drets) i **l'aplicació al cicle de vida d'un sistema d'IA**. El profe va dir que el desplegament i la resta de fases "han anat super mega ràpid i per sobre": **comentar-ho i poc més**. El pes real és la primera meitat.

> [!note] Idees de l'apunt de classe sobre el PPT
> - **Blau** al PPT = la **base** del tractament (per què es pot tractar).
> - La resta de colors = els **principis** ("sentiments" a l'apunt): han d'estar per llei.
> - **Rosa** = **2 dels 7 drets** de la protecció de dades.

---

## 1. Reconeixement i fonament

És un **dret fonamental**, no una simple regla administrativa. Això té tres conseqüències que es pregunten:

- Per protegir-lo cal una **llei orgànica** (és el que fa que la norma espanyola sigui LOPD, no una llei ordinària).
- **Les empreses de fora també l'han de complir** (no és un dret només "d'Espanya" ni "d'Europa"): es projecta més enllà de la UE.
- El que es protegeix és que les dades **no estiguin públiques**: el dret és sobre informació que no és de domini públic.

### Normes europees

- **Art. 16 TFUE**: "Tota persona té dret a la protecció de les dades de caràcter personal que li concerneixin".
- **Art. 8 CDFUE** (Carta de Drets Fonamentals de la UE): el dret + com s'ha de tractar (lleial, finalitats concretes, consentiment o altre fonament legítim) + **dret d'accés i rectificació** + **control per una autoritat independent**.
  - La Carta **ja anticipa** el vocabulari de tota la lliçó: tractament, finalitats, base del tractament (consentiment o altres), accés i rectificació.

### Altres fonaments internacionals

- **Conveni 108** (Estrasburg, 28 de gener de 1981): anticipa el concepte de **tractament automatitzat**.
- **Protocol 108+** (8 de novembre de 2001): afegeix **autoritats de control** i **fluxos transfronterers** de dades.

### A Espanya

- **Llei Orgànica 15/1999**, de 13 de desembre, de Protecció de Dades de Caràcter Personal (l'antiga).
- **Actualment: Llei Orgànica 3/2018**, de 5 de desembre, de Protecció de Dades Personals i garantia dels drets digitals (**LOPDGDD**).
- **Art. 18.4 CE**: "La llei limitarà l'ús de la informàtica per a garantir l'honor i la intimitat personal i familiar dels ciutadans i el ple exercici dels seus drets".

> [!important] Què conté realment l'art. 18.4 CE (jurisprudència del TC)
> Segons el TC, l'art. 18.4 CE conté el **dret fonamental a la protecció de dades** (**STC 94/1998**), que inclou (**STC 292/2000**):
> - Dret a determinar **quines dades** es proporcionen.
> - Dret a determinar **a qui** es proporcionen.
> - Dret a determinar **quines dades es poden cedir** a terceres persones.
> - Dret a **conèixer la finalitat** del tractament.
> - Dret a **oposar-se a un ús** per a finalitats distintes de les que van motivar la cessió.
> - Dret a **oposar-se a la possessió o ús** determinat de les dades.

> [!tip] Reglament vs Directiva (ho va preguntar a classe)
> - **Reglament** (el RGPD ho és): **norma d'aplicació directa** a tots els Estats membres, sense transposició. Entra en vigor i s'aplica igual a tothom.
> - **Directiva**: quan entra en vigor, els Estats tenen un **marge** — tant de **temps** per integrar-la com **llibertat d'aplicació** (mínims, opcions).
> Conseqüència pràctica: el RGPD **no** s'ha de transposar; la LOPDGDD no "converteix" el RGPD, només hi afegeix les especialitats espanyoles.

**Referència: Diapositives 2-7**

---

## 2. Àmbit objectiu: a què s'aplica

### Les tres paraules de l'art. 2 RGPD

L'art. 2.1 diu que el Reglament s'aplica al **tractament** totalment o parcial **automatitzat** de **dades personals**, així com al tractament **no automatitzat** de dades personals **contingudes o destinades a ser incloses en un fitxer**.

- **Tractament** (art. 4.2): *qualsevol* operació sobre dades personals — recollir, registrar, organitzar, estructurar, conservar, adaptar o modificar, extreure, consultar, utilitzar, comunicar per transmissió, difondre, acarar o interconnectar, limitar, suprimir o destruir.
  - **Inclòs recollir, anonimitzar o eliminar**: qualsevol cosa que es faci amb una dada és tractament. **Fins i tot destruir-la.**
  - També un **conjunt** de dades → **agregació de dades (big data)**.
- **Dada personal** (art. 4.1): informació sobre una **persona física** identificada o identificable. El concepte és **ampli**.
  - **Una empresa és una persona jurídica → aquí no aplica.** Les dades d'una societat no són dades personals.
- **Fitxer**: conjunt estructurat de dades que permeti el seu accés i consulta.
- **Automatitzat o no**: és igual el mitjà.

### Dada personal → dada no personal

| Categoria | Què és | Pregunta discriminadora | Exemple del PPT |
|---|---|---|---|
| **Identificada** | Ja se sap exactament qui és | "Surt el nom i cognoms?" | *Tomàs Gabriel Garcia Micó* |
| **Identificable** (1 %-99 %) | No surt el nom, però amb informació addicional es pot arribar a la persona | "Amb una dada més (o una altra base de dades) el podries identificar?" | *Professor de dret civil de X anys de la U. Barcelona* → **pseudonimització** |
| **Inidentificable** (0 %) | No hi ha manera raonable d'arribar a la persona | "Ni amb esforç raonable, ni amb mitjans actuals ni futurs?" | *Professional del sector de l'educació* → **anonimització** |

> [!warning] On es confonen les tres
> - **Identificable vs inidentificable**: la frontera **no** és "surt el nom o no", és la **probabilitat raonable** de reidentificació, tenint en compte **costos, temps i mitjans tecnològics** (actuals i futurs).
> - **Pseudonimització vs anonimització**: la pseudonimització **segueix sent dada personal** (perquè existeix la informació addicional que permet revertir-ho). L'anonimització **ja no és dada personal** i cau fora del RGPD.
> - **Identificada vs identificable**: identificada és un cas límit de la identificable (100 %).

> [!important] Anonimització vs pseudonimització (mecànica exacta)
> - **Anonimització** → genera **un sol** conjunt de dades nou (el conjunt anònim).
> - **Pseudonimització** (art. 4.5) → genera **dos** conjunts: les dades pseudonimitzades **i** la informació addicional que permet revertir-ho. Aquesta informació addicional ha de constar **per separat** i amb **mesures tècniques i organitzatives** perquè no s'atribueixi a la persona.
> - **Transformar** dades personals en anònimes o pseudònimes **és, en si mateix, un tractament** de dades personals.
> - **Dada no personal** → queda fora del RGPD i passa al **Reglament 2023/2854** (dades).

> [!tip] Per a l'examen
> Abans d'entrenar un model d'IA cal distingir **dades realment anonimitzades de dades només pseudonimitzades**. Si només estan pseudonimitzades, el RGPD s'aplica sencer.

### L'excepció domèstica (art. 2.2.c)

El RGPD **no s'aplica** al tractament "efectuat per una **persona física** en l'exercici d'activitats **exclusivament personals o domèstiques**".

| Pregunta del PPT | Resposta |
|---|---|
| "El prompt que introduïm a un LLM pot contenir dades personals? Quan i en quin cas?" | **Sí** — si el prompt porta informació d'una persona física identificada o identificable, allò és tractament (i el LLM és un tercer que les rep). |
| "Si algú ens demana el telèfon d'algú per WhatsApp, li hem de demanar consentiment abans de donar-lo?" | **No** — **excepció domèstica** (art. 2.2.c): és un particular en activitat personal. |
| "Si som una empresa, podem afegir en un grup de WhatsApp algú que no és client? I donar el WhatsApp a un tercer?" | **No** — i és **sancionable** (l'excepció domèstica no cobreix l'empresa). |

> [!important] Les tres sancions reals que va posar (memoritza'n una)
> - **PS/00405/2024**: sanció a una empresa per **facilitar el telèfon d'una treballadora a tercers**.
> - **PS/00260/2021**: sanció a un **club esportiu** per **afegir una ex-clienta a un grup de WhatsApp**.
> - **PS/00746 (2009)**: sanció a un **club nàutic** per facilitar el telèfon d'un soci a un altre.
>
> Patró: el telèfon és dada personal; cedir-lo fora de la finalitat és il·lícit encara que "surti gratis" fer-ho.

**Referència: Diapositives 8-16**

---

## 3. Àmbit territorial (art. 3 RGPD)

> [!important] La frase que va remarcar a classe
> **"RESIDEIXIN"** — està mal escrit a la diapositiva en castellà (*residan*), però és el concepte clau: l'art. 3.2 es fixa en els interessats que **resideixin** a la Unió, no en la seva nacionalitat. L'error tipogràfic no canvia el criteri.

Dos criteris **independents** (n'hi ha prou amb un):

| Criteri | Article | Què mira | Pregunta discriminadora | Resultat |
|---|---|---|---|---|
| **Criteri 1 — territorialitat del responsable** | art. 3.1 | El responsable o l'encarregat té un **establiment a la UE** | "El que decideix el tractament està establert a la UE?" | S'aplica, **encara que el tractament es produeixi fora** |
| **Criteri 2 — territorialitat de l'activitat de tractament** | art. 3.2 | El responsable **no** és a la UE, però tracta dades d'interessats que **resideixen** a la UE | "Ofereix béns/serveis a la Unió o controla el comportament de persones a la Unió?" | S'aplica per **a)** oferta de béns o serveis (encara que siguin gratuïts) o **b)** control del comportament (galetes/cookies) |

> [!warning] On es confonen els criteris
> - **Criteri 1 vs criteri 2**: no es poden confondre mai perquè miren subjectes diferents — el 1 mira **on és l'establiment**, el 2 mira **on són els interessats**. Si el responsable és a la UE, guanya el criteri 1 i l'art. 3.2 és irrellevant.
> - L'art. 3.2 **no** exigeix que el tractament es faci a la UE: exigeix que **l'activitat** estigui dirigida a la Unió.

### Els 4 escenaris de la diapositiva (banderes)

| Escenari | Responsable | Lloc de producció | Criteri | S'aplica? |
|---|---|---|---|---|
| **1** | Estònia (UE) | Alemanya (UE) | Criteri 1 | **Sí** |
| **2** | Estònia (UE) | **Turquia** (fora) | Criteri 1 | **Sí** |
| **3** | **Turquia** (fora) | Alemanya (UE) | **Criteri 2** | **Sí** |
| **4** | Turquia (fora) | Sud-àfrica (fora) | Cap | **No** — *extraterritorialitat pura* |

> [!warning] On es confonen els escenaris (és la pregunta típica)
> - **2 vs 3**: és la **mateixa parella de països invertida**. La diferència és **qui** és a la UE: a l'escenari 2 és el **responsable** (criteri 1); a l'escenari 3 és el **lloc de producció** (criteri 2, perquè el responsable no hi és).
> - **1 vs 2**: tots dos s'apliquen pel criteri 1 i **el lloc de producció és irrellevant**. Si en un cas et donen només "responsable a la UE", ja has acabat.
> - **3 vs 4**: a l'escenari 3 hi ha **interessats o activitat a la UE**; a l'escenari 4 **no hi ha cap connexió** amb la Unió.
> - **Escenari 4 és "extraterritorialitat pura"**: el RGPD **no** s'aplica. El requadre de la diapositiva és **vermell** en lloc de verd, justament perquè el resultat és negatiu.

> [!warning] Cura amb "amb VPN això deixa d'aplicar"
> Ho va dir a classe, però **no ho facis servir com a regla general**: l'aplicació territorial de l'art. 3 **no depèn de la geolocalització del client** ni de la tècnica que faci servir. Si el supòsit de classe era un cas concret, no el generalitzis a l'examen.
> **Referència: [[Guia-PAC1-Casos-Practics]]**

**Referència: Diapositives 17-26**

---

## 4. Els subjectes

| Subjecte | Definició | Pregunta discriminadora | Exemple |
|---|---|---|---|
| **Responsable del tractament** (art. 4.7) | La persona física o jurídica, autoritat pública, servei o altre organisme que, sol o amb d'altres, **determina les finalitats i els mitjans** del tractament | "Qui decideix **per a què** i **com**?" | El banc que decideix fer perfilatge comercial dels clients |
| **Encarregat del tractament** | Qui tracta les dades **per compte del responsable**, sota les seves ordres i instruccions | "Tracta dades **perquè algú altre li ho ha encarregat**?" | L'empresa de cloud que allotja la base de dades |
| **Delegat de protecció de dades (DPO / DPD)** | Subjecte **obligatori** en 3 supòsits alternatius | "Es dona algun dels 3 supòsits?" | Un hospital públic, una xarxa social a gran escala |

> [!warning] On es confonen
> - **Responsable vs encarregat**: la clau no és **qui toca la dada** sinó **qui decideix la finalitat**. L'encarregat pot fer-ho tot materialment i seguir sense ser responsable.
> - **Encarregat vs DPO**: l'encarregat **tracta**; el DPO **no tracta**, **supervisa** (és un òrgan de control intern). No és el mateix subjecte ni les mateixes obligacions.

> [!important] L'encarregat necessita contracte
> Cal un **contracte o acte jurídic** amb un **contingut mínim** (les funcions concretes de què respon l'encarregat). L'**AEPD publica models de clàusules contractuals**.
> A classe: **cada tractament ha de tenir el seu contracte independent**; fer-ho "en paquet" (un sol document per a tot) **no és vàlid**.

### Quan el DPO és obligatori (3 supòsits alternatius)

- Tractaments fets per **autoritats o organismes públics** (excepte el **poder judicial** — el PPT diu "excepte PJ").
- Activitats que requereixin **observació habitual i simultània** dels interessats **a gran escala**.
- Tractaments de **dades sensibles a gran escala**.

**Referència: Diapositives 18-19**

---

## 5. Bases de legitimació (art. 5.1.a i 6 RGPD)

Per tractar dades personals alienes cal una **base de legitimació**: la que **justifica** el tractament. Les sis de l'art. 6:

- **Consentiment de l'interessat** — la primera i primordial.
- **Execució d'un contracte** del qual l'interessat sigui part.
- **Compliment d'una obligació legal** imposada al responsable o encarregat.
- **Protecció d'interessos vitals** de l'interessat o d'un tercer (urgència mèdica, perill de mort).
- **Missió d'interès públic**.
- **Interessos legítims** del responsable, l'encarregat o un tercer.

> [!note] Matís de classe sobre licitud
> - **Lícit** = hi ha un **"perquè"** que el justifica (**base de legitimació**).
> - **Legítim** = està **informat/consentit**.
> - **Diferenciar-ho bé**: una pregunta trampa pot jugar amb aquests dos mots.

> [!important] Les més habituals en contractes de consum
> Consentiment · compliment d'obligacions contractuals · compliment d'obligacions legals · interès legítim.

> [!warning] Exemples de classe on la base falla
> - **Meta** i la clàusula "**el dret de compartir-la amb socis**" → és una **cessió a tercers** empaquetada dins del consentiment. Els destinataris no es poden amagar així.
> - **Les xarxes socials són sempre o pràcticament totes il·legals** (frase del profe): el model de negoci es basa en consentiments no lliures.

---

## 6. El consentiment: les 6 condicions

> [!tip] La definició que has de saber de memòria (art. 4.11 RGPD)
> "Manifestació de voluntat **lliure, específica, informada i inequívoca** per la qual l'interessat accepta, ja sigui mitjançant una **declaració** ja sigui mitjançant una **acció afirmativa clara**, el tractament de les dades personals que el concerneixen."

**Totes sis són necessàries**: si en falla una, el consentiment **no és vàlid** i el tractament queda **sense base** (il·lícit).

| Condició | Què exigeix | Pregunta discriminadora | Exemple on falla |
|---|---|---|---|
| **Lliure** | Sense pressions ni coaccions; elecció real entre consentir o no, **i poder retirar-ho després** sense perjudici | "Si diu NO, perd el servei o paga més?" | Servei que només funciona si acceptes el perfilatge |
| **Específic** | Finalitats **definides**; **no** usos futurs ni "tot en un" | "Es pot acceptar una finalitat i rebutjar les altres?" | 4 finalitats amb un sol "accepto" |
| **Informat** | L'interessat coneix **quines categories de dades** i **per a què** | "Sap quines dades dona i per a què?" | Formulari sense responsable, ni base, ni terminis |
| **Inequívoc** | Clar, sense dubtes ni ambigüitats | "Hi ha alguna lectura possible en què no hagi consentit?" | Casella premarcada |
| **Afirmatiu** | Un **"sí"** o una **acció clara i explícita** | "Ha fet alguna acció positiva per acceptar-ho?" | Silenci, inacció, casella ja marcada |
| **Revocable** | Es pot **retirar en qualsevol moment** | "Com ho retiro? Em costa diners o el servei?" | Només pots "cancel·lar el compte" |

> [!warning] On es confonen (les tres que es barregen a l'examen)
> - **Específic vs inequívoc**: *específic* mira les **finalitats** (una per una); *inequívoc* mira la **manifestació** (que no hi hagi dubte que has acceptat).
> - **Lliure vs revocable**: la llibertat es juga **a l'inici** (puc dir no?) i **al final** (puc sortir?). Un consentiment pot ser lliure d'entrada i no ser-ho de sortida.
> - **Afirmatiu vs inequívoc**: l'afirmatiu és **com** es manifesta (acció positiva); l'inequívoc és **que** no quedi ambigu.

> [!important] Materialització del consentiment (les dues vies)
> El consentiment es pot donar per:
> - **Declaració**: un **escrit** en què ho accepta o la **signatura** del document.
> - **Acció afirmativa clara**: clicar el **requadre d'acceptar la política de protecció de dades** amb caràcter **previ al registre** en un lloc web.
>
> I en tots dos casos ha de ser **inequívoc** —sense dubtes ni imprecisions en la manifestació— i **revocable en tot cas i en tot moment**.

> [!important] Casella premarcada = no és consentiment
> **Una casella ja marcada no és afirmatiu: s'ha de fer.** L'acció afirmativa exclou els **consentiments tàcits** (silenci o inacció) i els **presumptes** (caselles premarcades) → **STJUE Planet49**.
> A més, cal **coneixement de causa**: l'usuari ha de tenir **veritable consciència** que està acceptant el tractament de dades (no només el contracte del servei). Es va preguntar a classe: *"poden fàcilment conèixer que estan consentint, d'una banda, concloure el contracte de prestació d'un servei digital i, a més a més, prestant el consentiment al tractament de dades?"*
> Si no: **potencial clàusula abusiva** (art. 89.1 TR-LGDCU / art. 82.1 TR-LGDCU).
> I segons les conclusions de l'AG (**§§ 62, 88-89, Szpunar, Planet49**), **no constitueixen consentiment vàlid ex RGPD**.

### Llibertat: com es retira, en la pràctica

La retirada, en la pràctica, només es pot fer de dues maneres:
- **Cancel·lant el compte** — és lícit? **Sí** (art. 621-78 CC Cat).
- **Pagant una versió sense anuncis.**

### Consentiments condicionats (art. 7.4)

"L'execució d'un contracte, inclosa la prestació d'un servei, se supedita al consentiment de les dades personals que **no són necessàries** per a l'execució del contracte" →

> [!important] No és una prohibició, és una presumpció
> - **No hi ha prohibició**, sinó **presumpció de falta de llibertat** del consentiment i, per tant, **d'il·licitud del tractament** (Atès 43 + art. 7.4 RGPD).
> - **Com es refuta?** L'operador ha de provar que existia:
>   - una **alternativa efectiva i real** a consentir, i
>   - **sense costos substancials**.
> - **Gratuïta?** El **CEPD (2024)** diu que sí; la **STJUE Meta Platforms** diu que no: l'alternativa equivalent es pot oferir "a canvi d'una **remuneració adequada**" (§ 150).
> - **N'hi ha prou amb altres alternatives al mercat?** **No** (CEPD, 2020).
> - **A Espanya hi ha prohibició legal**: **art. 6.3 LOPDGDD** — "No podrà supeditar-se l'execució del contracte a què l'afectat consenti el tractament de les dades personals per a **finalitats que no guardin relació** amb el manteniment, desenvolupament o control de la relació contractual".

### Consentiments en paquet

Acceptació **en bloc** de totes les operacions, sense poder elegir cadascuna individualment → **no vàlids** (**Atès 43 RGPD + art. 6.2 LOPDGDD**).

> [!tip] Regla d'or de classe
> **Cada tractament necessita el seu propi consentiment/contracte independent.** Fer-ho en un sol paquet **no és vàlid**: no es pot acceptar un sí i un no alhora.

### Edat (Espanya)

- **A partir de 14 anys**: el menor pot consentir per si mateix, **excepte** si la llei o el contracte exigeixen complementar-ho amb la potestat parental o tutela.
- **Menys de 14 anys**: **sempre** a través dels titulars de la potestat parental o tutela.

**Referència: Diapositives 29-36**

---

## 7. Els 9 principis

El PPT en numera **nou**; el resum del profe en desenvolupa **set**. A l'examen, digues quina versió uses i no barregis els recomptes (vegeu Dubtes).

### 1. Exactitud de les dades

- Les dades han de ser **iguals a les proporcionades per l'afectat**, sense **incorreccions ni desviacions**.
- **Drets correlatius: accés** (per veure-les) i **rectificació** (per corregir-les).
- **Qui les tracta no ha de sortir a buscar l'actualització pel seu compte**: el deure s'activa quan l'afectat demana la rectificació (canvi de domicili, de gènere, de nom, d'estat civil...).
- A classe: **si algú descobreix que no són correctes, no tenim necessitat de mantenir-les actualitzades** — el que no pot passar és que, demanada la rectificació, no es faci.
- **Dret d'accés i rectificació**: em poden demanar les dades **i les he de facilitar**.

### 2. Licitud, lleialtat i transparència

- El tractament ha de ser **conforme a la llei** i **lleial**.
- **Quan és lícit?** Quan hi ha **base que legitimi** el tractament:
  - consentiment a **finalitats ben delimitades**,
  - necessitat per a l'**execució d'un contracte**,
  - necessitat per al **compliment d'una obligació legal**,
  - necessitat per a la **protecció d'interessos vitals, interès públic o interessos legítims**.
- **Tot tractament ha de tenir sempre una base legitimadora que el justifiqui.**

### 3. Consentiment de l'afectat

- És la **primera i primordial** base legitimadora.
- Cal **llistar quines dades** es tracten **i amb quina finalitat**.
- Un consentiment ha de ser **lliure, específic, informat, inequívoc, afirmatiu i revocable** (les 6 condicions de la secció anterior).

### 4. Obligatorietat del tractament

- **Un altre principi que atorga base legitimadora.**
- Si una **norma amb rang de llei** imposa la necessitat del tractament, aquest serà **obligatori**, **existeixi o no** consentiment de l'afectat.
- Són els **tractaments obligatoris aliens al consentiment**: la base és d'abans, no ve del consentiment.
- **Això no ho pot decidir l'app**: està definit per la **llei pròpia**. Una app no es pot auto-declarar "tractament obligatori" per saltar-se el consentiment.

### 5. Prohibició de tractar dades sensibles

Vegeu la secció següent (és el principi 5, sense número a la diapositiva 37).

### 6. Limitació de la finalitat

- La recollida ha de ser amb una finalitat **ben determinada**, **explícita** i **legítima**.
- El tractament posterior ha de ser **compatible** amb les finalitats manifestades.
- La finalitat ha d'estar **MOLT ben definida** i el tractament ha de ser **compatible**.

### 7. Minimització

- La quantitat de dades recollides ha de ser **proporcional** a les finalitats.
- **Quant menys, millor.** Tot es redueix a la mínima.

### 8. Limitació del termini de conservació

- Les dades s'han de mantenir el **menor temps possible**, i sempre de manera **proporcional** per assolir la finalitat.
- **Quant menys temps, millor.**

### 9. Confidencialitat de les dades

- Cal assegurar la **seguretat**: mesures **tècniques o organitzatives** adequades per evitar l'**accés a tercers no autoritzats**.
- Inclou la **integritat**: evitar
  - **tractaments no autoritzats o il·lícits**,
  - **pèrdua, destrucció o danys** (accidentals o no) de les dades.
- **Aquest deure es manté tot i que la base legitimadora decaigui**: acabat el contracte, el deure de confidencialitat **sobreviu**.

> [!tip] Regla de tres que ho resumeix
> **Menys dades** (minimització) + **menys temps** (conservació) + **ben tancades** (confidencialitat). I tot això **des del develop**, no com una revisió final.

**Referència: Diapositives 27-41**

---

## 8. Dades sensibles (categories especials)

> [!important] Regla general
> **Tractament PROHIBIT.** Són dades amb **protecció reforçada**: només es poden tractar si concorre un **supòsit legal** dels taxats. **En aquestes dades les mesures de seguretat són majors.**

### Els 8 tipus

| Tipus | Què és | Pregunta discriminadora | Exemple |
|---|---|---|---|
| **Origen ètnic o racial** | Pertinença ètnica o racial | "Serveix per classificar la persona per ètnia o raça?" | Cens per ètnia |
| **Opinions polítiques** | Ideologia, militància | "Revela què vota o què pensa políticament?" | Llistat de militants |
| **Religió o creences** | Conviccions religioses o filosòfiques | "Revela una confessió o una creença?" | Fitxa d'un alumne amb "religió: X" |
| **Afiliació sindical** | Pertinença a un sindicat | "Revela si està sindicat?" | Butlletí de quotes sindicals |
| **Dades genètiques (ADN)** | Informació genètica hereditària | "Surt d'una mostra biològica / anàlisi d'ADN?" | Test d'ancestres |
| **Biometria identificativa** | Dades biomètriques dirigides a **identificar unívocament** | "Serveix per **reconèixer** la persona (no només mesurar-la)?" | Reconèixer cares, empremta |
| **Dades de salut** | Estat físic o mental | "És informació mèdica o de salut?" | Història clínica, baixa |
| **Vida o orientació sexual** | Vida sexual, orientació | "Revela la vida o orientació sexual?" | Perfil de cites |

> [!warning] On es confonen els 8 tipus
> - **Genètiques vs biomètriques**: les genètiques són **ADN** (herència); les biomètriques són **trets físics per identificar** (cara, empremta, iris). No tota dada biomètrica és sensible: **només si és identificativa** (un mesurament biomètric sense identificar ningú no entra aquí).
> - **Salut vs vida/orientació sexual**: la salut és **estat mèdic**; la vida/orientació sexual és **conducta o orientació**. Una malaltia de transmissió sexual toca **les dues**.
> - **Religió vs origen ètnic**: poden coincidir de fet, però són categories **diferents** i es tracten per separat.

### Els 7 casos en què sí que es poden tractar

| Cas legal | Què exigeix | Exemple del resum |
|---|---|---|
| **Consentiment explícit** | Consentiment **explícit** (no n'hi ha prou amb el normal) | — |
| **Fetes públiques per l'interessat** | Que **ell mateix** les hagi posat a disposició del públic | Penjar-ho a xarxes socials |
| **Interès públic essencial** | **Norma amb rang de llei** que ho emparí (pot exigir requisits addicionals de seguretat i confidencialitat) | — |
| **Protecció d'interessos vitals** | Perill actual per a la vida | Entra a urgències amb hemorràgia massiva → cal saber el grup sanguini per transfondre |
| **Reclamacions i tutela judicial** | Necessari per exercir la tutela judicial efectiva | Presentar una demanda davant els tribunals |
| **Medicina preventiva o laboral** | **Norma amb rang de llei** que ho emparí | Avaluació de la capacitat laboral, diagnòstic mèdic, assistència sanitària |
| **Salut pública** | **Norma amb rang de llei** que ho emparí | — |

> [!warning] ESPANYA — la trampa del consentiment
> A Espanya, el **consentiment, per si sol, NO és suficient** si la finalitat principal és identificar **ideologia, afiliació sindical, religió, orientació sexual, creences o origen racial/ètnic**.
> És a dir: en aquests sis casos, ni tan sols el consentiment explícit ho salva — cal una altra base.

**Referència: Diapositiva 37**

---

## 9. Els drets: d'ARCO a ARSULIPO

**ARCO** ve de l'antiga LOPD 15/1999: **A**ccés, **R**ectificació, **C**ancel·lació, **O**posició.
**ARSULIPO** és el règim vigent (RGPD): **A**ccés, **R**ectificació, **SU**pressió, **LI**mitació, **P**ortabilitat, **O**posició.

| Dret | Què és | Pregunta discriminadora | Exemple |
|---|---|---|---|
| **A — Accés** | Obtenir **confirmació** que s'estan tractant dades teves i, si sí, accedir a finalitats, categories, destinataris i termini | "Vull **veure** què tenen de mi" | Demanar l'informe de dades |
| **R — Rectificació** | Corregir dades **inexactes o incompletes**; i comunicar-ho als altres responsables a qui s'hagi cedit | "Les dades són **falses o estan incompletes**" | Canviar el domicili |
| **SU — Supressió (oblit)** | Requerir que **s'eliminin** les dades | "Vull que **esborrin**" | Esborrar un compte |
| **LI — Limitació** | Que el responsable **no tracti** les dades (només conservar-les) fins que es resolgui alguna cosa | "No vull que **les facin servir** mentre es discuteix" | Rectificació en pendència |
| **P — Portabilitat** | Rebre les dades en **format estructurat, d'ús comú i lectura mecànica** i **transmetre-les** a un altre responsable | "Vull **emportar-me-les** a un altre" | Movistar → Vodafone |
| **O — Oposició** | Oposar-se al tractament per **circumstàncies personals** | "No vull que em tractin **per a això**" | Sortir de publicitat |
| **7è — No ser objecte d'una decisió automatitzada** | Dret a una **decisió humana** quan la decisió es basa únicament o principal en tractament automatitzat i té efectes jurídics rellevants | "Em deneguen el préstec **per un algoritme**" | Scoring de crèdit automàtic |

> [!warning] On es confonen els drets (la parella que més cau)
> - **SU vs LI**: si el tractament és **il·lícit**, pots triar **suprimir o limitar**, però **no les dues alhora**. La diferència: SU **esborra**; LI **deixa les dades quietes** sense fer-les servir.
> - **LI vs O**: O diu "**no em tractis** per a aquesta finalitat"; LI diu "**atura't** mentre es discuteix alguna cosa" (una rectificació en curs, una il·licitud, una oposició sense resoldre).
> - **P vs A**: accés és **veure**; portabilitat és **endur-se les dades en un format que una altra empresa pugui llegir** (no un PDF).
> - **C (ARCO) vs SU (ARSULIPO)**: és el **mateix dret rebatejat** — "cancel·lació" passa a dir-se "supressió" o "oblit".

> [!important] Detalls que es pregunten
> - **SU — quan procedeix**: les dades ja no són necessàries · s'ha retirat el consentiment i no hi ha altra base · exercici del dret d'oposició sense motius legítims · el tractament és il·lícit · una norma amb rang de llei imposa l'eliminació.
> - **SU — quan el responsable s'hi pot oposar**: quan el tractament és necessari per a la **llibertat d'expressió i informació**, quan la base és el **compliment d'una obligació legal**, o per **salut pública**.
> - **P — quan procedeix** (les dues condicions alhora): la base va ser el **consentiment** **i** el tractament s'ha fet per **mitjans automatitzats**.
> - **LI — què obliga**: des de l'exercici, el responsable ha d'obtenir el **consentiment exprés per a cada tractament** que vulgui fer.
> - **7è — quan NO procedeix**: quan la decisió és **necessària per celebrar o executar un contracte**, quan està **autoritzada pel DUE o pel dret dels Estats membres**, o quan l'interessat **ha consentit expressament**. En el 1r i 3r cas, el responsable ha d'adoptar mesures per salvaguardar els drets i, com a mínim, el dret a **obtenir intervenció humana**, a **expressar el punt de vista** i a **oposar-se a la decisió**.

> [!warning] El "7è dret": què va dir exactament el profe
> A [[Classes/classe6]] hi ha literalment: **"el 7è molt important"**, i a la mateixa línia de la Guia, sobre la limitació: **"EL de limitacio és dificil pq lia i no té res a veure, fer especialmetn important aques"**.
> **La font no concreta a quin dret correspon** el "7è". Al PPT el 7è dret és el de **no ser objecte d'una decisió automatitzada** (diapositiva 51). No ho afirmis com un fet: a l'examen, si surt, explica el dret i, si vols cobrir-te, esmenta que el profe va marcar **limitació** com a "difícil perquè lia".
> *(Text exacte de la Guia: "el 7è molt important" i "difícil... fer-lo especialment important" — **la font no concreta a quin dret correspon**.)*

> [!tip] Portabilitat explicada com la va explicar
> **És poder empaquetar les dades per passar-les entre empreses** (passar de Movistar a Vodafone i que ells s'ho passin). No és "descarregar-me un PDF": és un **format llegible per màquina** que l'altra empresa pugui importar.

> [!note] Qui pot exercir els drets
> Directament l'interessat, o un **representant legal** (potestat parental / tutela dels menors de 14 anys) o **voluntari** (poder especial, poder preventiu...).

> [!note] ASNEF vs CIRBE (exemple de classe)
> Tots dos són **registres de morositat**, però no són el mateix:
> - **CIRBE**: registre **nacional** (públic, del banc central) i **no registra impagaments**.
> - **ASNEF**: **empresa privada** (fitxer de solvència patrimonial).
> Serveixen per il·lustrar que hi ha **tractaments obligatoris per llei** (base = obligació legal) i d'altres que depenen d'una altra base.

> [!note] Què no cal memoritzar
> Segons l'apunt de classe, **el llistat de clàusules no ens ho demanarà**, i de les **sigles** probablement tampoc ("crec que ha dit que està a la clàusula"). Tot i així, les sigles **ARSULIPO sí**: són el nom dels drets i surten a qualsevol pregunta teòrica.

**Referència: Diapositives 42-51 (ARCO vs ARSULIPO: diapositiva 43)**

---

## 10. Mesures de seguretat, bretxes i sancions

Aquesta part **no és a les diapositives**: ve del resum del profe (§6). Entra igual, perquè és on viu la xifra de la sanció.

- El RGPD imposa als responsables i encarregats l'obligació d'adoptar mesures **organitzatives i tècniques** suficients per evitar incidents o **bretxes de seguretat**.
- **Bretxa de seguretat** = violació dels sistemes de seguretat que resulta en **destrucció, pèrdua o alteració** (accidental o il·lícita) de dades, o en **comunicació o accés no autoritzats**.

> [!important] Protocol davant d'una bretxa (escalat per risc)
> Cal fer una **avaluació de risc** per als drets fonamentals dels interessats:
> 1. **Sense risc** → només **documentar-la** al registre de violacions de seguretat.
> 2. **Amb risc** → a més, **mesures de mitigació** + **notificar a l'autoritat de control** (AEPD/ACPD) en **no més de 72 hores** des que se'n té constància.
> 3. **Risc alt** → a més de tot l'anterior, **comunicar-ho als interessats afectats**.

### Sancions (art. 83 RGPD)

| Infracció | Article | Sanció màxima |
|---|---|---|
| No aplicar mesures tècniques i organitzatives de seguretat adequades | **art. 32** | **10 M€ o el 2 %** de la facturació anual mundial |
| No notificar una bretxa a l'autoritat de control quan és obligatori | **art. 33** | **10 M€ o el 2 %** |
| No comunicar una bretxa a les persones afectades quan és obligatori | **art. 34** | **10 M€ o el 2 %** |
| Incomplir una ordre de l'autoritat de control | **art. 58 i 83** | **20 M€ o el 4 %** |

> [!warning] La xifra que va remarcar: "10M i 2 %"
> A classe: **"si dissenyem una IA fàcilment hackejable, la sanció màxima està en 10 M i el 2 % de la mundial"** → **correcte**: és el tram de l'**art. 83.4** (mesures de seguretat, art. 32; bretxes, arts. 33-34).
> **No la confonguis amb l'AI Act**: allà els trams de l'**art. 99** — **tots fora del temari del curs** (llei, no surt dels materials) — són **35 M€/7 %** (pràctiques prohibides), **15 M€/3 %** (altres obligacions) i **7,5 M€/1 %** (IA de risc limitat). Mira de quin règim parla l'enunciat.

**Referència: Resum del profe §6 (no hi és al PPT)**

---

## 11. Protecció de dades en les 7 fases de la IA

> [!note] Pes a l'examen: baix-mig
> El profe ho va passar **"super mega ràpid i per sobre"**: *comentar-ho i poc més*. La idea que cal tenir és que **cada fase toca dades personals** i que la protecció de dades **no és una revisió final, sinó una condició de disseny**.

Les 7 fases: **1** Concepció · **2** Disseny i entrenament · **3** Verificació · **4** Desplegament · **5** Operació · **6** Reavaluació · **7** Retirada.

### 1. Concepció

- **Categories de dades**: quines dades personals necessita *realment* el sistema?
- **Fonts i finalitats**: d'on s'obtindran i per a què es tractaran?
- **Viabilitat i responsabilitat**: una **recollida exploratòria també és tractament**. Cal identificar el responsable.
- **El responsable determina les finalitats i els mitjans.**

### 2. Disseny i entrenament

- **Obtenció**: fonts públiques, tercers o bases pròpies; possible **web scraping**.
- **Preparació**: neteja, filtratge, deduplicació i transformació.
- **Entrenament**: **pre-training** i ajustament posterior (**fine-tuning**).
- **Protecció**: **anonimització o pseudonimització**, quan escaigui.

> [!important] Ús primari vs ús secundari (la distinció que es pregunta)
> - **Ús primari**: les dades es recullen **per entrenar o ajustar el model** → cal **informar les persones** i aplicar la **minimització**. No es pot fer recollida indiscriminada.
> - **Ús secundari**: les dades es van recollir **per a una altra finalitat** → cal **avaluar la compatibilitat** del nou ús amb la finalitat inicial.

> [!warning] L'excepció de la recerca científica (molt preguntable)
> - La reutilització per a **recerca científica** requereix valorar les **salvaguardes de l'art. 89 RGPD**.
> - Per a **arxiu en interès públic, recerca científica i històrica i finalitats estadístiques**, el RGPD **no considera incompatible** la reutilització → **és automàticament compatible**.
> - Però **si fem un article (recerca), hem de demostrar els 6 criteris** del CEPD:
>   1. **Mètode** — pla de recerca sistemàtic amb un objectiu concret (no merament hipotètic).
>   2. **Ètica** — compliment d'estàndards ètics.
>   3. **Transparència** — mètode i resultats verificables i revisables (publicitat present o futura, o reserva justificada).
>   4. **Independència** — equip competent, autonomia i gestió dels conflictes d'interès (no importa si és universitat, ONG o empresa).
>   5. **Bé comú** — contribució al coneixement i al benestar social.
>   6. **Aportació** — coneixement nou o aplicació innovadora del coneixement.
> - **Si concorren tots sis, és recerca científica; si no, el responsable ha de justificar molt i molt bé** per què ho és.
> - L'**Atès 159 RGPD** dona una definició **extensiva** de recerca (inclou desenvolupament tecnològic, demostració, recerca aplicada, recerca finançada pel sector privat...).

### 3. Verificació i validació

- **Proves amb dades**: conjunts de test i dades de referència (**benchmarks**).
- **Resistència i seguretat**: **casos adversaris** per detectar vulnerabilitats.
- **Resultats**: analitzar sortides i comparar-les amb les esperades.
- **Objectiu**: comprovar **fiabilitat, seguretat i adequació** abans del desplegament.

### 4. Desplegament: tres escenaris de responsabilitat

- **A · Desenvolupa i explota**: la mateixa empresa manté el tractament i les obligacions en les fases posteriors.
- **B · Ven o llicencia**: un tercer adquireix el sistema i el posa en funcionament.
- **C · Model integrat**: un desenvolupador proporciona el model i un tercer construeix el sistema final.

**Dades que hi intervenen**: configuració i integració; proves; comptes, rols i permisos; bases de coneixement i **RAG**; registres tècnics.

> [!important] Qui és responsable al desplegament
> - **Habitualment, el tercer** que decideix la finalitat i els mitjans de l'ús amb dades dels usuaris → **responsable**.
> - **Possible doble funció**: el desenvolupador pot ser **responsable** per a finalitats pròpies (millora del model) i **encarregat** quan tracta dades per compte del tercer (allotjament, accés per donar servei).
> - **No importa qui l'hagi desenvolupat en primer lloc**: importa qui decideix.

### 5. Operació i monitoratge

- **Identificació**: autenticació, perfils i comptes d'usuari.
- **Interaccions**: historial de converses, **prompts** i consultes.
- **Funcionament**: logs d'ús, telemetria, IP, sessions i errors.
- **Resultats**: dades de sortida, analítica i patrons d'utilització.
- **Els usuaris que publiquen dades personals** són **responsables conjunts** amb el tercer/desenvolupador que posa el sistema a la seva disposició.

### 6. Reavaluació · 7. Retirada

- **Reavaluació**: corregir errors o reentrenar amb dades addicionals — datasets de reentrenament, monitoratge, feedback i conjunts d'avaluació.
- **Retirada**: decidir què es **conserva, arxiva o suprimeix** — dades d'entrenament, registres operatius i dades d'usuaris. **Respectar la limitació de conservació i el dret de supressió.**

> [!note] La reflexió que tanca el tema
> Les decisions sobre obtenció, preparació, reutilització, accés, conservació i supressió **s'han de prendre des de la concepció** i **revisar-se durant tota la vida útil**. La protecció de dades **no és una comprovació jurídica afegida després del desenvolupament, sinó una condició del disseny i de l'operació**.

**Referència: Diapositives 52-61**

---

## 12. Casos pràctics — els dos formularis de consentiment

> [!quote] Enunciat (literal, PDF "03. Lliçó 3 (Casos enunciat)")
> Analitzeu els dos formularis de consentiment informat al tractament de dades personals i indiqueu si són conformes o no a l'RGPD i justifiqueu-ho.

**Veredicte: cap dels dos és conforme.** Tot el treball és aplicar el checklist del consentiment, formulari per formulari. Enunciat complet i nota per PDF: **[[R03-Casos-Enunciat]]**.

### Formulari 1 — Kutxabank

> [!quote] Document de consentiment informat de Kutxabank — reproducció literal
> **KUTXABANK**
> DOCUMENTACIÓ DEL CLIENT / PRIVACITAT
>
> **Tractament de dades personals**
> Document d'informació i consentiment
>
> *Referència: DOCUMENT IL·LUSTRATIU · Data: 22/03/2024*
>
> **Benvolgut/uda client/a:**
> A continuació es mostren les opcions de consentiment relatives a determinats tractaments de dades personals amb finalitats comercials. Reviseu-ne el contingut abans de signar.
>
> **CONSENTIMENTS PER AL TRACTAMENT DE DADES**
>
> | # | Tractament | Opcions |
> |---|---|---|
> | 01 | Enviament de comunicacions comercials sobre productes i serveis de l'entitat. | ☑ **SÍ** ☐ NO |
> | 02 | Recepció d'ofertes comercials de tercers col·laboradors. | ☑ **SÍ** ☐ NO |
> | 03 | Comunicació de dades a empreses del Grup i entitats col·laboradores per a accions comercials. | ☑ **SÍ** ☐ NO |
> | 04 | Elaboració de perfils comercials i ofertes personalitzades amb dades de navegació i altres fonts. | ☑ **SÍ** ☐ NO |
>
> **DOCUMENT PDF NO EDITABLE**
> Les opcions anteriors no es poden modificar en aquest document.
>
> ☐ He llegit el document i el signo.
>
> [ Botó: **SIGNAR DOCUMENT** ]

**Què has de mirar en aquest formulari:**

1. **Les quatre caselles estan premarcades en "SÍ"** → no hi ha **acció afirmativa**. Consentiment **presumpte** → **no vàlid** (art. 4.11 i 7 RGPD; **STJUE Planet49**).
2. **"DOCUMENT PDF NO EDITABLE"** → ni tan sols pots desmarcar. No pots dir sí a una finalitat i no a una altra → **no és específic** i **no és lliure**.
3. **Quatre finalitats empaquetades** en un sol document → **consentiments en paquet** → **Atès 43 RGPD + art. 6.2 LOPDGDD**.
4. **Només cobreix finalitats comercials** (màrqueting, tercers, grup, perfilatge): no informa de la resta de tractaments del banc → **no és informat**.
5. **No hi ha cap informació de transparència** (arts. 13-14 RGPD): responsable, finalitats, **base jurídica de cada tractament**, termini de conservació, destinataris, drets, com retirar el consentiment.
6. **Casella 04 (perfilatge amb dades de navegació i "altres fonts")** → no s'explica quines fonts ni què implica. Xoca amb **limitació de la finalitat** i **minimització**.
7. **La casella "He llegit el document i el signo" està desmarcada** → el document ni tan sols acredita la lectura.
8. **No hi ha manera de retirar-ho** → no és **revocable** en la pràctica.

**Articles que mosseguen:** art. 4.11 (definició) · art. 7 (condicions) · art. 7.4 (condicionat) · art. 6.1 i 6.2 LOPDGDD (paquet) · arts. 13-14 (transparència) · art. 5.1 (licitud, limitació de la finalitat, minimització).

### Formulari 2 — Dojo Tarraco

> [!quote] Document de consentiment informat de Dojo Tarraco — reproducció literal
> **JUDO DOJO TARRACO**
> INSCRIPCIÓ EN ACTIVITAT ESPORTIVA
>
> **FORMULARI D'INSCRIPCIÓ**
> Temporada esportiva · Dades de la persona participant
>
> | Camp | Camp |
> |---|---|
> | NOM I COGNOMS DE L'ESPORTISTA | DATA DE NAIXEMENT |
> | NOM I COGNOMS DEL PARE, MARE O TUTOR/A | |
> | TELÈFON DE CONTACTE | CORREU ELECTRÒNIC |
> | ACTIVITAT / GRUP | NÚM. DE COMPTE (SI ESCAU) |
>
> **INFORMACIÓ SOBRE PRIVACITAT I PROTECCIÓ DE DADES**
>
> D'acord amb el que estableix el REGLAMENT GENERAL DE PROTECCIÓ DE DADES 679/2016 DE LA UNIÓ EUROPEA (RGPD), vostè consent que JUDO DOJO TARRACO reculli i tracti les seves dades per prestar-li els serveis acordats i gestionar les tasques associades de contacte, administratives i fiscals i comptables que se'n derivin, tal com s'indica a la informació sobre protecció de dades.
>
> | | |
> |---|---|
> | **RESPONSABLE** | JUDO DOJO TARRACO |
> | **FINALITAT** | Gestió de les dades necessàries per prestar els serveis acordats i les tasques de contacte, administratives, fiscals i comptables. |
> | **LEGITIMACIÓ** | Consentiment de la persona interessada; execució d'un contracte; compliment d'una obligació legal. |
> | **DESTINATARIS** | Les dades es poden compartir amb altres professionals per a la supervisió de la teràpia. No es cediran a altres tercers, excepte per obligació legal. |
> | **DRETS** | Pot exercir els drets d'accés, rectificació i supressió, així com altres drets reconeguts; pot sol·licitar informació addicional al club. |
>
> **AUTORITZACIÓ PER A COMUNICACIONS ELECTRÒNIQUES**
> En compliment de la Llei 34/2002, vostè ens autoritza a enviar per mitjans electrònics publicitat i comunicacions que puguin ser del seu interès i/o documents per a l'execució correcta de la relació establerta.
>
> ☐ He llegit, entès i accepto la recollida de dades.
>
> _____________________________  _____________________________
> Signatura de la persona interessada / representant · Data

**Què has de mirar en aquest formulari:**

1. **La fila LEGITIMACIÓ barreja tres bases alhora** (consentiment + execució de contracte + obligació legal) **sense dir quina correspon a cada tractament** → el consentiment **no és específic** i, com que es fon amb l'execució del contracte, **no és lliure** (**art. 7.4 RGPD** → presumpció de falta de llibertat; **art. 6.3 LOPDGDD** → no es pot supeditar el contracte a consentiments aliens a la relació).
2. **Una sola casella "he llegit, entès i accepto"** ho cobreix tot, **inclosa la publicitat electrònica** → **en paquet** (Atès 43 + art. 6.2 LOPDGDD). L'autorització de comunicacions electròniques **es presenta com un bloc separat** (això sí que és correcte) però queda **dins el mateix formulari de recollida**.
3. **Drets incomplets**: només **accés, rectificació i supressió**. Falten **oposició, limitació, portabilitat**, el **dret a retirar el consentiment** i el **dret a reclamar davant l'AEPD** → vulnera els **arts. 12-15 RGPD** (informació) i el dret a la informació dels drets.
4. **"Altres professionals per a la supervisió de la teràpia"** → destinataris **vagues**, i a més és una **plantilla copiada d'un entorn clínic** en un formulari de judo → **no és informat** (principi de transparència).
5. **No hi ha termini de conservació** ni **dades de contacte del DPO**.
6. **Dades de menors**: el formulari demana **nom i data de naixement de l'esportista** i **nom del pare/mare/tutor**, però **no diu res del règim de menors** → si és menor de **14 anys**, cal consentiment dels titulars de la potestat parental (**art. 8 RGPD + art. 7 LOPDGDD**).
7. **Indici de plantilla**: "supervisió de la **teràpia**" en un club de judo → l'empresa **no ha adaptat** la informació al seu tractament real.

**Articles que mosseguen:** art. 7.4 · art. 6.3 LOPDGDD · art. 6.2 LOPDGDD + Atès 43 · arts. 12-15 (informació i drets) · art. 8 RGPD + art. 7 LOPDGDD (menors) · art. 5.1.a (transparència).

### Comparació ràpida (per no confondre els dos casos)

| | **Kutxabank** | **Dojo Tarraco** |
|---|---|---|
| **Defecte principal** | Caselles **premarcades** i **no editables** | **Tres bases** en un mateix bloc |
| **Què falla del consentiment** | **Afirmatiu**, **específic**, **lliure** | **Lliure** (barreja amb el contracte), **específic** |
| **Paquet** | 4 finalitats comercials amb un sol "SÍ" | 1 casella que cobreix servei + publicitat |
| **Transparència** | Gairebé nul·la (només finalitats comercials) | Parcial (té taula, però incompleta) |
| **Drets** | No n'informa cap | Només n'informa 3 de 6 |
| **Article estrella** | art. 4.11 + 7 + Planet49 | art. 7.4 + 6.3 LOPDGDD |

> [!warning] On es confonen els dos formularis
> - **Kutxabank falla d'entrada**: ni tan sols pots expressar una voluntat (casella marcada i bloquejada). El vici és de **manifestació**.
> - **Dojo Tarraco falla de fons**: pots signar lliurement, però el document **confon la base jurídica** i **amaga drets**. El vici és d'**informació i de barreja de bases**.
> - Si l'examen et dona **un sol** formulari, no escriguis els defectes de l'altre: aplica el checklist i para.

### Com estructurar la resposta (6 passos, 3-5 línies)

> [!tip] Plantilla
> 1. **Veredicte** — "No és conforme a l'RGPD."
> 2. **Article + condició del consentiment** — quin dels sis falla i per què.
> 3. **Base jurídica** — quina base diu el formulari i si és correcta/barrejada.
> 4. **Transparència** — què falta de la informació obligatòria (arts. 13-14).
> 5. **Drets** — quins no s'informen.
> 6. **Conseqüència** — consentiment **invàlid** → tractament **sense base** → **il·lícit** → possible **sanció** i **nul·litat** de la clàusula; el tractament pot continuar només si té una altra base de l'art. 6.

**Referència: PDF "03. Lliçó 3 (Casos enunciat)" + [[Guia-PAC1-Casos-Practics]]**

---

## Resum ràpid — Fitxa de repàs

| Concepte | El que has de dir en una línia | Article |
|---|---|---|
| **Fonament** | Dret fonamental; art. 16 TFUE, art. 8 CDFUE, art. 18.4 CE (STC 94/1998 i 292/2000) | CE 18.4 |
| **Llei espanyola** | LOPD 15/1999 → ara **LOPDGDD 3/2018**; cal **llei orgànica** perquè és dret fonamental | LO 3/2018 |
| **Dada personal** | Informació sobre persona **física** identificada o identificable (una empresa **no**) | art. 4.1 |
| **Tractament** | Qualsevol operació sobre dades personals, automatitzada o no, inclòs esborrar-les | art. 4.2 |
| **Àmbit objectiu** | Tractament automatitzat (total/parcial) + no automatitzat en **fitxer** | art. 2.1 |
| **Excepció domèstica** | Particular en activitat **exclusivament personal o domèstica** | art. 2.2.c |
| **Pseudonimització** | 2 conjunts (dades + info addicional); **segueix sent dada personal** | art. 4.5 |
| **Anonimització** | 1 conjunt; **fora del RGPD** (dada no personal) | Atès 26 |
| **Territorial 1** | Establiment del **responsable** a la UE → s'aplica sempre | art. 3.1 |
| **Territorial 2** | Responsable fora, interessats que **resideixin** a la UE + oferta o control | art. 3.2 |
| **Escenari 4** | Tot fora → **extraterritorialitat pura**, no s'aplica | art. 3 |
| **Responsable** | Qui decideix **finalitats i mitjans** | art. 4.7 |
| **Encarregat** | Qui tracta **per compte** del responsable, amb **contracte** | — |
| **DPO** | Obligatori: poders públics (no PJ), observació a gran escala, sensibles a gran escala | — |
| **Bases (6)** | Consentiment, contracte, obligació legal, interessos vitals, interès públic, interès legítim | art. 6 |
| **Consentiment (6)** | **Lliure, específic, informat, inequívoc, afirmatiu, revocable** | art. 4.11 + 7 |
| **Casella premarcada** | **No** és consentiment (no afirmatiu) | Planet49 |
| **Paquet** | Un consentiment per tractament, no en bloc | Atès 43 + 6.2 LOPDGDD |
| **Condicionat** | Supeditar el contracte a consentiments innecessaris = presumpció d'il·licitud | art. 7.4 + 6.3 LOPDGDD |
| **Menors** | ≥14 anys sols; <14 amb potestat parental | art. 8 + 7 LOPDGDD |
| **9 principis** | Exactitud · licitud/lleialtat/transparència · consentiment · obligatorietat · sensibles · limitació finalitat · minimització · conservació · confidencialitat | art. 5 |
| **Sensibles** | **Prohibit** per regla general; 8 tipus; 7 excepcions; a Espanya el consentiment **no basta** per a ideologia/sindicat/religió/orientació/creences/raça | art. 9 |
| **ARSULIPO** | Accés, Rectificació, Supressió, Limitació, Portabilitat, Oposició (+7è automatitzat) | arts. 15-22 |
| **Portabilitat** | Consentiment **+** mitjans automatitzats; format llegible per màquina | art. 20 |
| **Bretxa** | Risc: 72 h a l'autoritat; risc alt: també als afectats | arts. 33-34 |
| **Sanció** | 10 M€/2 % (mesures i bretxes: 32-34); 20 M€/4 % (desobeir l'autoritat) | art. 83 |
| **Cas Kutxabank** | Premarcat + no editable → no afirmatiu, no específic, no lliure | 4.11 + 7 |
| **Cas Dojo** | 3 bases en un bloc + drets incomplets + menors | 7.4 + 6.3 LOPDGDD |

---

## Dubtes / a revisar

- **Classe 4 i classe 7: no hi ha apunt** (a `Classes/` hi ha 2, 3, 5, 6 i 8). La lliçó 3 es cobreix amb el PDF (diapositives + resum + casos), però **si el profe va dir alguna cosa aquests dies que no és al PPT, no hi és aquí**.
- **Recompte de principis: 7 vs 9.** El **resum del profe** en desenvolupa **7** (§5.1.1-5.1.7: exactitud, confidencialitat, sensibles, licitud, limitació finalitat, minimització, conservació). El **PPT** en numera **9** (hi afegeix **consentiment** com a 3 i **obligatorietat** com a 4, i deixa les dades sensibles com a "5" **sense número** a la diapositiva 37). La Guia avisa de no barrejar els recomptes. **Cal preguntar al profe quin és el canònic.**
- **Diapositiva 37 — "7 CASOS" vs 8 requadres.** El títol diu **7 casos** però la columna en mostra **8** (l'últim és "**Emparada legalment**"). El resum en llista **7** i tracta "emparada legalment" com el **requisit** de tres dels casos (interès públic, medicina laboral, salut pública), no com un cas a part. He seguit el resum (7). **Discrepància figura-vs-text a la diapositiva 37.**
- **El "7è dret" — què volia dir el profe.** A [[Classes/classe6]]: *"el 7è molt important"*, i sobre la limitació *"és dificil pq lia i no té res a veure, fer especialmetn important aques"*. **La font no concreta a quin dret correspon** el "7è" (al PPT el 7è és el de **decisió automatitzada**; la Guia el lliga a **limitació**). **No ho afirmis com a fet.**
- **"NO AFEGIR RES DE COSES D'ESPANYA, vull dir, hi ha una cosa"** ([[Classes/classe6]], literal): anotació inacabada, no se sap a quin contingut es referia (les especialitats espanyoles de la LOPDGDD sí que són al PPT i a la Guia, així que **no s'ha suprimit res** d'aquest bloc).
- **"El llistat de clàusules no ens ho demanarà... les sigles probablement l'altre no"** ([[Classes/classe6]]): transcripció dubtosa — no se sap si parla de les **sigles ARCO/ARSULIPO** o d'una altra llista. **Assumeixo que les sigles sí que calen** (són el nom dels drets) i que el que no cau és una llista de clàusules contractuals.
- **Els colors del PPT** ([[Classes/classe5]]): "blau = base", "rosa = 2 dels 7 drets". **No s'ha pogut verificar al PDF** quines són exactament les dues diapositives en rosa (el text extret no porta color). És intel·ligència de classe, no contingut.
- **Identificable vs inidentificable a l'apunt de classe.** [[Classes/classe5]] diu: *"quan una dada no està identificable directament però amb alguna dada al voltant sí → inidentificable"*, i el propi apunt marca *"aquí ha anat ràpid, em puc haver equivocat"*. Això **xoca** amb la diapositiva 10, on **identificable = 1-99 %** (amb informació addicional **sí** que s'arriba a la persona) i **inidentificable = 0 %**. He seguit la diapositiva (font primària).
- **Exactitud "mantenir actualitzades" vs "no tenim necessitat".** El resum (§5.1.1) diu que el principi "protegeix la substitució de dades a fi d'**mantenir-les actualitzades**"; l'apunt de classe diu que *"no tenim necessitat de mantenir-les actualitzades"*. **No és contradicció si s'entén bé** (no hi ha deure d'actualització **proactiva**; sí deure de rectificar quan es demana), però **convé confirmar-ho** amb el profe.
- **"Amb VPN això deixa d'aplicar"** ([[Classes/classe5]]): no es pot sostenir com a regla general (ho avisa la Guia). Falta saber **quin supòsit concret** era. **Pendent de preguntar.**
- **Bretxes i sancions (§6) no són a les diapositives**: només al resum del profe. Si l'examen es basa "en el que s'ha vist a classe", aquest bloc pot no entrar — però la xifra **10 M€/2 %** sí que la va dir.
- **La Llei 34/2002 (LSSI)** només apareix **al formulari del Dojo**, no es va donar a teoria → cita-la amb cautela.

---

## Enllaços relacionats

- [[R03-Diap-Proteccio-Dades]] — resum diapositiva per diapositiva de la Lliçó 3
- [[R03-ResumProfe-Proteccio-Dades]] — resum del professor (13 pàgines, 7 seccions)
- [[R03-Casos-Enunciat]] — els dos formularis, PDF per PDF
- [[Guia-PAC1-Casos-Practics]] — format de la PAC 1, mètode de resposta i banc de vertader/fals
- [[Classes/classe5]] — apunt de classe (fonament, àmbits, consentiment)
- [[Classes/classe6]] — apunt de classe (principis, sensibles, drets, IA)
- [[_Index_LG]] — índex de l'assignatura
