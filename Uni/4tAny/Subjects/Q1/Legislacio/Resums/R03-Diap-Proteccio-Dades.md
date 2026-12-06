---
id: R03-Diap-Proteccio-Dades
aliases:
  - R03 Diap
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: 2026-11-24
---

# R03 — Protecció de dades (Diapositives, Lliçó 3)

Resum del PDF **«03. Lliçó 3.pdf»** (61 diapositives): *Protecció de dades. Especialitats per a la pràctica professional* — Dr. Tomàs Gabriel Garcia-Micó.

## Reconeixement del dret a la protecció de dades

El dret neix a la **Unió Europea**, a dos nivells:

- **Art. 16.1 TFUE**: «Tota persona té dret a la protecció de les dades de caràcter personal que li concerneixin».
- **Art. 8 CDFUE** (Carta de Drets Fonamentals de la UE): el mateix dret, però aquí ja s'hi llegeixen els **conceptes clau** de tota la lliçó:
    - **Tractament** de dades → ha de ser **lleial**.
    - **Finalitats** del tractament.
    - **Fonament (base) del tractament**: **consentiment** o un altre que la llei estableixi.
    - **Drets d'accés i rectificació**.
    - Control per una **autoritat independent**.

Altres fonts europees anteriors al RGPD: el **Conveni 108** (Estrasburg, 28-01-1981, del Consell d'Europa — anticipa el concepte de *tractament automatitzat*) i el **Protocol 108+** (2001, sobre autoritats de control i fluxos transfronterers).

> [!note] A classe
> Aquest és un **dret fonamental**: és dret fonamental a la UE, i **les empreses de fora de la Unió també l'han de complir** (vegeu l'àmbit territorial, art. 3 RGPD).

**Referència: Diapositives 1-5**

## La protecció de dades a Espanya

- Abans: **LOPD** (Llei Orgànica 15/1999).
- Ara: **LOPDGDD** (Llei Orgànica 3/2018, de protecció de dades personals i garantia dels drets digitals).
- Reconeixement constitucional: **art. 18.4 CE** — «La llei limitarà l'ús de la informàtica per a garantir l'honor i la intimitat personal i familiar dels ciutadans i el ple exercici dels seus drets».
- El **Tribunal Constitucional** en extreu el **dret fonamental a la protecció de dades** (STC 94/1998), que inclou (STC 292/2000):
    - Dret a determinar **quines dades** es proporcionen i **a qui**.
    - Dret a determinar **quines dades es cedeixen a tercers**.
    - Dret a **conèixer la finalitat** del tractament.
    - Dret a **oposar-se** a un ús per a finalitats diferents de les que motivaren la cessió, i a la possessió o ús determinat de les dades.

> [!note] A classe
> **Llei orgànica** = la via legal que protegeix un dret fonamental. Per això a Espanya la protecció de dades va per LO (3/2018), no per llei ordinària.

**Referència: Diapositives 6-7**

## Àmbit objectiu d'aplicació (art. 2 RGPD)

El RGPD s'aplica «al tractament **totalment o parcialment automatitzat** de dades personals, així com al tractament **no automatitzat** de dades personals **contingudes o destinades a ser incloses en un fitxer**» (art. 2.1).

**Què és una «dada personal» (art. 4.1 RGPD)?** **Informació** (concepte ampli) **sobre una persona física** identificada o identificable. Grau d'identificabilitat:

| Característica | Grau | Exemple | Tractament específic |
|---|---|---|---|
| **Identificada** | 100% | Tomàs Gabriel Garcia Micó | — |
| **Identificable** | 1%–99% | «Professor de dret civil de X anys de la U. Barcelona» | **Pseudonimització** |
| **Inidentificable** | 0% | «Professional del sector de l'educació» | **Anonimització** |

> [!warning] On es confonen
> **Identificable ≠ inidentificable**: si amb dades de l'entorn ja pots arribar a la persona, és *identificable* i continua sent **dada personal** (segueix l'RGPD). Només quan el grau és 0% (anonimització) la dada surt de l'àmbit — una dada anonimitzada va per altres normes: **dada no personal → Reglament 2023/2854** (Data Act).
> A classe es va remarcar: **una empresa és persona jurídica → no és "interessat" per a aquest règim**; l'art. 2 parla de dades de **persona física**.

**Què és una operació de «tractament» (art. 4.2)?** **Qualsevol operació** (o conjunt d'operacions) sobre dades personals — o conjunts de dades (agregació / *big data*): recollida, registre, organització, estructuració, conservació, adaptació, modificació, extracció, consulta, utilització, comunicació per transmissió, difusió, acarament, interconnexió, limitació, supressió o destrucció.

> [!tip] Tot és tractament
> Recollir, **anonimitzar, eliminar, consultar** — qualsevol cosa que es faci amb una dada personal és tractament. Per tractar, el responsable necessita sempre una **base de legitimació** (art. 5.1.a i 6 RGPD). Les més habituals en contractes de consum: **consentiment**, **execució de contracte**, **obligació legal**, **interès legítim**.

**Referència: Diapositives 8-12**

## Les preguntes de classe (àmbit objectiu)

- **El prompt que introduïm a un LLM pot contenir dades personals?** → **Sí, quan descriu una persona física identificada o identificable** (informació sobre una persona física); en aquest cas la introducció del prompt és tractament i cal base legitimadora.
- **Si algú ens demana el telèfon d'algú per WhatsApp, cal consentiment?** → **No**: s'aplica l'**excepció domèstica** (art. 2.2.c RGPD): «El present Reglament no s'aplica al tractament de dades personals: [...] c) efectuat per una persona física en l'exercici d'activitats exclusivament personals o domèstiques».
- **I si és una empresa** que afegeix a un grup de WhatsApp algú que no és client, o dona el WhatsApp a un tercer? → **No**; és conducta **sancionable**:
    - **PS/00405/2024** — empresa sancionada per facilitar el telèfon d'una treballadora a tercers.
    - **PS/00260/2021** — club esportiu sancionat per afegir una ex-clienta a un grup de WhatsApp.
    - **PS/00746 (2009)** — club nàutic sancionat per facilitar el telèfon d'un soci a un altre.

**Referència: Diapositives 11, 13-16**

## Àmbit territorial d'aplicació (art. 3 RGPD)

### Els subjectes

- **Responsable del tractament** (art. 4.7 RGPD): «la persona física o jurídica, autoritat pública, servei o altre organisme que, sol o junt amb d'altres, **determini les finalitats i mitjans** del tractament». És el subjecte central de tota la lliçó.
- **Encarregat del tractament**: tracta dades **per compte del responsable**. Necessita **contracte o acte jurídic amb contingut mínim** (les funcions).
- **Delegat de protecció de dades (DPO/DPD)** — obligatori en tres casos:
    - Tractaments d'**autoritats o organismes públics** (excepte el poder judicial).
    - Tractaments amb **observació habitual i simultània** dels interessats **a gran escala**.
    - Tractaments de **dades sensibles a gran escala**.

> [!warning] On es confonen
> **Responsable ≠ encarregat**: el responsable **decideix finalitats i mitjans** (per a què i com); l'encarregat només **executa per compte d'altre**. Pregunta discriminadora: *qui decideix per què i com es tracten les dades?* → responsable.

### Els dos criteris territorials

- **Art. 3.1 RGPD — criteri de la territorialitat del responsable del tractament**: s'aplica al tractament «en el context de les activitats d'un **establiment** del responsable o de l'encarregat **a la Unió**», **independentment de que el tractament tingui lloc a la Unió o no**.
- **Art. 3.2 RGPD — criteri de la territorialitat del tractament**: s'aplica al tractament **d'interessats que resideixin a la Unió** per un responsable **no establert a la Unió**, quan les activitats estiguin relacionades amb:
    - **a)** l'**oferta de béns o serveis** a interessats a la Unió (amb o sense pagament), o
    - **b)** el **control del seu comportament**, en la mesura que tingui lloc a la Unió.

### Els 4 escenaris (diapositives de banderes)

| Escenari | Responsable | Lloc del tractament | S'aplica l'RGPD? | Criteri |
|---|---|---|---|---|
| **1** | Estònia | Alemanya | **Sí** | Criteri 1: territorialitat del responsable |
| **2** | Estònia | Turquia | **Sí** | Criteri 1: territorialitat del responsable |
| **3** | Turquia | Alemanya | **Sí** | Criteri 2: territorialitat de l'activitat de tractament |
| **4** | Turquia | Sud-àfrica | **No** | Extraterritorialitat pura |

> [!tip] Regla d'examen
> Basta que **un** dels dos (responsable o tractament) connecti amb la UE perquè s'apliqui la norma. El lloc *material* de producció del tractament és **irrellevant** quan el responsable té establiment a la Unió (escenari 2: responsable a Estònia, tractament a Turquia → igualment s'aplica).

> [!warning] A classe
> «Si qualsevol dels dos implicats (tractat/tractador) és de la Unió, s'aplica la Unió» — és la regla dels escenaris 1-3. Sobre el comentari de classe «**amb VPN això deixa d'aplicar**»: no el facis servir com a regla general a l'examen — l'àmbit territorial no depèn de la geolocalització del client (vegeu també [[Guia-PAC1-Casos-Practics]]).

**Referència: Diapositives 17-26**

## Principis de protecció de dades

Les diapositives enumeren **9** principis (numeració pròpia de la font):

- **1. Exactitud de les dades**: les dades han de tractar-se **sense incorreccions ni desviacions**. Drets correlatius: **accés** (per veure-les) i **rectificació** (per corregir-les).
- **2. Licitud, lleialtat i transparència**: el tractament ha de ser **conforme a la llei** — és lícit quan hi ha **base legitimadora**: consentiment a finalitats ben delimitades, necessitat d'execució d'un contracte, compliment d'una obligació legal, protecció d'interessos vitals, interès públic o interessos legítims.
- **3. Principi del consentiment de l'afectat**: el consentiment és la **primera i primordial** base legitimadora.
- **4. Obligatorietat del tractament**: si una **norma amb rang de llei** imposa el tractament, aquest és obligatori **existeixi o no consentiment** (un altre principi que atorga base legitimadora).
- **6. Limitació de la finalitat**: recollida amb finalitat **ben determinada, explícita i legítima**; el tractament ha de ser **compatible** amb les finalitats manifestades.
- **7. Minimització del tractament**: quantitat de dades **proporcional a la finalitat** — quant menys, millor.
- **8. Limitació del termini de conservació**: mantenir les dades el **menor temps possible** — quant menys temps, millor.
- **9. Confidencialitat de les dades**: seguretat adequada amb **mesures tècniques o organitzatives** contra accés de tercers no autoritzats; inclou la **integritat** (evitar tractaments no autoritzats/il·lícits i pèrdua, destrucció o danys). **Perviu**: es manté **encara que la base legitimadora decaigui**.

**Referència: Diapositives 27-41 (1 exactitud: 28; 2 licitud: 29; 3 consentiment: 30-35; 4 obligatorietat: 36; sensibles: 37; 6-9: 38-41)**

### El consentiment en detall (diapositives 30-35)

El consentiment és vàlid quan un «SÍ» és: **lliure** (sense pressions ni coaccions), **específic** (finalitats definides, no usos futurs), **informat** (categories de dades i finalitats conegudes), **inequívoc** (clar, sense ambigüitats), **afirmatiu** (un «sí» o una acció clara i explícita) i **revocable** (es pot retirar en qualsevol moment). **Totes les condicions són necessàries.**

> [!warning] A classe
> «**Una casella ja marcada no és afirmatiu**» — s'ha de marcar. És el punt més repetit de la lliçó (STJUE Planet49): **consentiments tàcits (silenci/inacció) i presumptes (caselles premarcades) NO valen**.

- **Acció afirmativa**: exclou els consentiments tàcits i presumptes (**STJUE Planet49**). No constitueixen consentiment vàlid els §§ 62, 88-89 de les conclusions de l'AG Szpunar a Planet49; pot ser **clàusula abusiva** (art. 89.1 i 82.1 TR-LGDCU).
- **Amb coneixement de causa**: l'interessat ha de tenir veritable consciència que consent el tractament de dades — no basta acceptar "el contracte del servei digital" de passada.
- **Lliure**: elecció real de consentir o no **a l'inici**, i llibertat de **retirar-lo** després **sense patir una limitació total o parcial del servei ni pagar un cost**. En la pràctica, la retirada només es fa de dues maneres: **cancel·lant el compte** (lícit: art. 621-78 CC Cat) o **pagant una versió sense anuncis**.
- **Consentiments condicionats** (art. 7.4 RGPD): supeditar l'execució d'un contracte a consentir tractaments **no necessaris** per al contracte → **no és prohibició sinó presumpció de falta de llibertat** (i d'il·licitud del tractament). El responsable la refuta provant que existia una **alternativa efectiva i real**, sense costos substancials. Sobre si l'alternativa ha de ser gratuïta: **CEPD (2024) sí**, però la **STJUE Meta Platforms** no exigeix gratuïtat: «sense veure's per això obligats a renunciar íntegrament a la utilització del servei [...] en el seu cas a canvi d'una remuneració adequada una alternativa equivalent» (§ 150). Al·legar que «hi ha altres alternatives al mercat» **no basta** (CEPD, 2020). A Espanya hi ha **prohibició legal** (art. 6.3 LOPDGDD): no es pot supeditar el contracte a consentiments que no guardin relació amb la relació contractual.
- **Consentiments en paquet**: l'acceptació **en bloc** de totes les operacions sense poder triar cada una → **tampoc no són vàlids** (Atès 43 RGPD, art. 6.2 LOPDGDD).

> [!note] A classe
> «**Cada tractament ha de tenir un consentiment independent**; fer-ho en paquet no és vàlid». I: «**les de les xarxes socials són sempre o pràcticament tots il·legals**» — per caselles premarcades, consentiments tàcits i paquets. I sobre el nivell normatiu: «tractaments obligatoris aliens al consentiment» els defineix **la llei pròpia**, no ho pot decidir l'app.

**Referència: Diapositives 30-35**

### Dades sensibles (categories especials) — diapositiva 37

**Regla general: tractament PROHIBIT** (protecció reforçada). **8 tipus** de dades: origen ètnic o racial, opinions polítiques, religió o creences, afiliació sindical, dades genètiques (ADN), biometria identificativa (identificació unívoca), dades de salut, vida o orientació sexual.

**Es poden tractar només quan concorre un supòsit legal** (la diapositiva parla de «7 casos»): consentiment **explícit**, fetes públiques per l'interessat, interès públic essencial, salut pública, protecció d'interessos vitals, reclamacions i tutela judicial, medicina preventiva o laboral (i "emparada legalment" com a condició genèrica dels supòsits d'interès públic / medicina).

> [!warning] Espanya · atenció
> El **consentiment, per si sol, NO és suficient** si la finalitat principal és identificar **ideologia, afiliació sindical, religió, orientació sexual, creences o origen racial/ètnic**.

> [!note] A classe
> Amb dades sensibles, les **mesures de seguretat són majors**. Per al recompte de casos, mireu també el resum del professor ([[R03-ResumProfe-Proteccio-Dades]]) — hi ha una diferència de recompte entre fonts (vegeu Dubtes).

**Referència: Diapositiva 37**

## Drets — ARSULIPO (diapositives 42-43)

La diapositiva de secció contraposa el règim antic i el vigent:

| Règim antic (ARCO, LOPD 15/1999) | Règim vigent (ARSULIPO, RGPD) |
|---|---|
| **A**cceder · **R**ectificar · **C**ancelar · **O**poner | **A**cceder · **R**ectificar · **SU**primir · **LI**mitar · **P**ortabilitat · **O**poner |

La diferència: la **cancel·lació** es converteix en **supressió** ("dret a l'oblit"), i s'afegeixen **limitació** i **portabilitat**.

> [!note] A classe
> La classe va remarcar dos drets com a **especialment importants**: el **dret de limitació** («difícil, fer-lo especialment important») i **el 7è** («molt important»). I la portabilitat en una frase: «**empaquetar les dades per passar-les entre empreses**» (passar de Movistar a Vodafone i que ells se les passin).
> ⚠️ Sobre el «7è»: **la font no concreta a quin dret correspon** la frase de classe. Al PPT el 7è dret és el de **no ser objecte d'una decisió automatitzada** (diapo 51), però la nota de classe no ho diu explícitament — no ho afirmis com un fet (vegeu Dubtes).

**Referència: Diapositives 42-43**

### Els 7 drets en detall

- **1. Accés (A)**: obtenir **confirmació** de si s'estan tractant dades que l'afecten; si és afirmatiu, accés a: **finalitats**, **categories de dades recopilades**, **destinataris** a qui s'han comunicat, **termini de conservació**.
- **2. Rectificació (R)**: corregir dades **inexactes o incompletes**; el responsable ha de **comunicar les correccions** als altres responsables a qui hagi cedit les dades.
- **3. Supressió / oblit (SU)**: requerir l'**eliminació** de les dades. Només si: ja no són necessàries; l'interessat **retira el consentiment** (si el tractament no es fonamenta en altres bases); exercici del **dret d'oposició** sense altres motius legítims; el tractament és **il·lícit**; una **norma amb rang de llei** imposa l'eliminació. El responsable **pot oposar-se** quan el tractament sigui necessari per a la **llibertat d'expressió/informació** o tingui per base el **compliment d'una obligació legal** o la **salut pública**.
- **4. Limitació del tractament (LI)**: requerir que el responsable **soliciti el consentiment de l'interessat per a cada tractament nou** des de l'exercici del dret. Procedeix: si s'exerceix el dret de **rectificació i la correcció està en pendència**; si el tractament és **il·lícit**; si s'ha exercit el **dret d'oposició** sense motius que justifiquin continuar.
- **5. Portabilitat (P)**: rebre les dades facilitades en un **format estructurat, d'ús comú i lectura mecànica**, i transmetre-les **sense obstacles** a un nou responsable (o requerir que el responsable ho faci). Procedeix quan la base ha estat el **consentiment** i el tractament s'ha fet per **mitjans automatitzats**.
- **6. Oposició (O)**: oposar-se a tractaments de les pròpies dades per **circumstàncies personals** que ho motivin.
- **7. No ser objecte d'una decisió basada únicament en el tractament automatitzat de dades**: dret a ser objecte d'una **decisió humana** quan la decisió li afecti **significativament** (efectes jurídicament rellevants: ex. concessió d'un préstec). **No procedeix** quan: la decisió és necessària per a la celebració o execució d'un **contracte**; està **expressament autoritzada** pel DUE o pel dret dels Estats membres; l'interessat ha **consentit expressament**.

> [!tip] On es confonen: supressió vs limitació vs oposició
> | Dret | Què fa | Pregunta discriminadora | Exemple |
> |---|---|---|---|
> | **Supressió (SU)** | Eliminar les dades | «Vull que desapareguin» | Dedar-se de baixa d'una xarxa i esborrar-ho tot |
> | **Limitació (LI)** | Congelar: cada tractament nou requerirà consentiment | «Deixeu de tractar-les sense demanar-me'ls» | Tractament impugnat mentre es verifica l'exactitud |
> | **Oposició (O)** | Parar un tractament per circumstàncies personals | «Per la meva situació, no vull aquest ús» | Oposar-se a perfils per màrqueting |

**Referència: Diapositives 44-51**

## Protecció de dades en les 7 fases de la IA

> [!note] A classe
> Aquest bloc és de **mig pes**: «unir-ho amb l'anterior, fer-ho curt» — cada fase amb aprox. 3 seccions (o més, mínim 3). El **desplegament el va explicar "super mega ràpid"**: comentar-ho i poc més.

- **1. Concepció**: **categories de dades** — quines dades personals necessita realment el sistema?; **fonts i finalitats** — d'on s'obtenen i per a què; **viabilitat i responsabilitat** — una recollida exploratòria **també és tractament**: cal identificar el responsable. El **responsable determina finalitats i mitjans**.
- **2. Disseny i desenvolupament (dades i entrenament)**: **obtenció** (fonts públiques, tercers o bases pròpies; possible *web scraping*), **preparació** (neteja, filtratge, deduplicació, transformació), **entrenament** (*pre-training* i *fine-tuning*), **protecció** (anonimització o pseudonimització quan escaigui).
    - **Ús primari vs secundari**: primari = dades recollides **per entrenar** el model (informar les persones + aplicar la minimització); secundari = dades recollides per **una altra finalitat** i reutilitzades (avaluar la **compatibilitat** del nou ús).
    - **Recerca científica i reutilització** (6 criteris, al marge de l'art. 89 RGPD): **mètode** (pla sistemàtic amb objectiu concret), **ètica**, **transparència** (mètode i resultats verificables/revisables), **independència** (equip competent, autonomia, gestió de conflictes d'interès), **bé comú** (contribució al coneixement i al benestar social), **aportació** (coneixement nou o aplicació innovadora).
- **3. Verificació i validació**: proves amb **dades** (test, *benchmarks*), **resistència i seguretat** (casos adversaris per detectar vulnerabilitats), **resultats** (analitzar sortides vs resultats esperats). Objectiu: comprovar fiabilitat, seguretat i adequació abans del desplegament.
- **4. Desplegament — tres escenaris de responsabilitat**: **A. Desenvolupa i explota** (la mateixa empresa manté les obligacions); **B. Ven o llicencia** (un tercer adquireix i posa en funcionament); **C. Model integrat** (un desenvolupador dona el model i un tercer construeix el sistema final). Dades que hi intervenen: configuració i integració, proves, comptes/rols/permisos, bases de coneixement i RAG, registres tècnics. **Qui és responsable?** Habitualment el tercer que decideix finalitats i mitjans de l'ús amb dades dels usuaris. **Doble funció possible**: el desenvolupador pot ser **responsable** per a finalitats pròpies i **encarregat** quan tracta per compte del tercer.
- **5. Operació i monitoratge**: **identificació** (autenticació, perfils, comptes), **interaccions** (historial de converses, prompts, consultes), **funcionament** (logs d'ús, telemetria, IP, sessions, errors), **resultats** (dades de sortida, analítica, patrons d'utilització).
- **6. Reavaluació**: corregir errors o **reentrenar** amb dades addicionals (*retraining datasets*, monitoratge, *feedback*, conjunts d'avaluació).
- **7. Retirada**: decidir què **conservar, arxivar o suprimir** (dades d'entrenament, registres operatius, dades d'usuaris). Respectar la **limitació de conservació** i el **dret de supressió**.

> [!note] A classe
> Sobre l'ús compatible: la **recerca científica és una excepció de compatibilitat automàtica** — però cal **demonstrar els 6 criteris** (si fem un article, hem de demostrar-los tots).

**Referència: Diapositives 52-61 (fases: 53 concepció · 54-56 disseny i entrenament · 57 verificació · 58-59 desplegament · 60 operació · 61 reavaluació i retirada)**

## Del quadern de classe (sense homòleg directe al PDF)

- **Reglament vs directiva** (classe 5): el RGPD és un **reglament** → **aplicació directa** a tots els Estats membres; una **directiva** dóna marge d'integració (temps i llibertat d'aplicació) als Estats.
- **ASNEF i CIRBE** (classe 6): registres de morosos. El **CIRBE** és del Banc d'Espanya (nacional) i no registra impagaments com els d'ASNEF; **ASNEF és empresa privada**. Cas d'exemple de tractaments amb base legal / interès legítim.
- Sobre els colors del PPT de classe («blau és la base», «en rosa són 2 dels 7 drets»): no es pot reconstruir el significat des de la font; vegeu Dubtes.

## Dubtes / a revisar

- [ ] **El «7è dret» esmentat a classe** (diapositives 42-51): a [[Classes/classe6]] hi ha literalment «el 7è molt important», i sobre la limitació «difícil... fer-lo especialment important» — **la font no concreta a quin dret correspon** el «7è». Al PPT el 7è dret és el de **no ser objecte d'una decisió automatitzada** (diapo 51), però la nota de classe no ho diu; a l'examen, no ho afirmis com un fet — explica el dret i, si cal cobrir-se, esmenta que el profe va marcar la **limitació** com a «difícil perquè lia». (Mateixa matisació a [[T3-Proteccio-de-Dades]].)
- [ ] **Recompte de principis**: les diapositives numeren **9 principis** (incloent-hi "consentiment de l'afectat" i "obligatorietat", i saltant-se el 5), mentre el resum del professor en dona **7**. No barrejar els recomptes a l'examen — verificar amb el profe quina numeració usa. A classe es numerava «1 exactitud, 3 consentiment» (esquema de diapositives).
- [ ] **Recompte de casos de dades sensibles**: la diapositiva 37 diu «7 CASOS» però llista **8** elements (consentiment explícit, fetes públiques, interès públic essencial, salut pública, interessos vitals, tutela judicial, medicina preventiva o laboral, "emparada legalment"). El resum del professor en dona 7.
- [ ] **Colors del PPT** (classe 5): «blau és com la base», «en rosa són 2 dels 7 drets de la protecció», i els "Sentiments" que «han d'estar per llei» — sense el PPT a la vista no es pot reconstruir a què es refereix. Confirmar a classe.
- [ ] **Classe 6: «NO AFEGIR RES DE COSES D'ESPANYA, vull dir, hi ha una cosa»** — interpretació probable: a l'examen, no omplir la resposta de referències espanyoles (LOPDGDD) llevat de l'essencial. Confirmar quina és «la una cosa» (potser l'art. 6.3 LOPDGDD sobre menors de 14 anys, o sobre contractes condicionats).
- [ ] **Amb VPN deixa d'aplicar l'RGPD?** (classe 5) — contradit pel funcionament de l'art. 3 RGPD; preguntar el context exacte de la frase.
- [ ] La pregunta «el prompt d'un LLM pot contenir dades personals?» apareix a la diapositiva 11 però la **resposta** no consta al PDF de diapositives (consta implícita al resum del professor); confirmar la formulació donada a classe.
- [ ] Sancions (10 M€/2%, art. 83 RGPD): consten al **resum del professor** ([[R03-ResumProfe-Proteccio-Dades]]), no a les diapositives.

## Enllaços relacionats

- [[T3-Proteccio-de-Dades]] — nota consolidada del tema
- [[R03-ResumProfe-Proteccio-Dades]] — resum del professor de la mateixa lliçó
- [[R03-Casos-Enunciat]] — casos pràctics (formularis Kutxabank i Dojo Tarraco)
- [[_Index_LG]] — índex de l'assignatura
- [[Classes/classe5]] · [[Classes/classe6]] — apunts de classe d'aquesta lliçó
- [[Guia-PAC1-Casos-Practics]] — mètode i preparació de la PAC 1
