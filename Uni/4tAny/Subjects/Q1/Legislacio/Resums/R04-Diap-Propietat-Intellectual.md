---
id: R04-Diap-Propietat-Intellectual
aliases: []
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: 2026-11-24
---

# Lliçó 4 — Propietat intel·lectual (diapositives)

Resum del PDF **«04. Lliçó 4.pdf»** (32 diapositives): *Propietat intel·lectual* — què protegeix el dret d'autor, autoria i IA, programari, bases de dades i scraping, TDM i outputs generatius.

**Referència: Diapositives 1-2**

## 1. Conceptes bàsics

**Propietat intel·lectual: tres capes.** No és una sola cosa — un mateix producte pot tenir les tres alhora:

| Capa | Què protegeix | Exemple |
|---|---|---|
| **Drets d'autor** | L'**expressió original** d'una obra: text, imatge, música, codi | El codi font d'una app |
| **Drets connexos i bases de dades** | Proteccions específiques que poden **coexistir** amb el dret d'autor | El dret *sui generis* d'una base de dades |
| **Propietat industrial** | **Marques, patents i dissenys**: objectes i requisits diferents | La marca de l'app, una patent |

> [!warning] On es confonen
> La parella fàcil de confondre és **dret d'autor ↔ propietat industrial**: tots dos són "propietat intel·lectual" en sentit ampli, però el dret d'autor protegeix **obres originals** (i **no cal registre**) mentre que **patents i marques sí que necessiten registre** i tenen requisits propis. Una aplicació pot tenir codi protegit + marca registrada + invenció patentable, tot alhora.
> *(el punt del registre ve de classe)*

**IA generativa: dues fases.**

- **INPUT (entrenament)**: rastreig, descàrrega, còpia, extracció, preparació de dades i entrenament → riscos de **reproducció, bases de dades i TDM**.
- **OUTPUT (generació)**: text, codi, imatge o música produïts pel sistema → riscos de **reproducció, transformació i comunicació pública**.

> [!note] La idea clau de tota la lliçó
> **La licitud de l'input no resol automàticament la licitud de l'output.** Analitza les dues fases per separat. De classe: en temes de llei i IA el que importa és **input i output** — i una de les nostres tasques com a enginyers és poder **explicar tot el que faci la IA** (traçabilitat).

**Referència: Diapositives 3-5**

## 2. Originalitat i expressió

**Què protegeix el dret d'autor?** La dicotòmia central:

| | **IDEA** | **EXPRESSIÓ** |
|---|---|---|
| Què és | Funcionalitat, algoritme abstracte, mètode d'operació, concepte de chatbot | La **forma original concreta**: codi font, text, gràfic, documentació, selecció creativa |
| Protegida? | **No**, per si mateixa | **Sí**, si calen **decisions lliures i creatives** |

- Base legal: **art. 10 TRLPI** i **TJUE, Cofemel (C-683/17)**.
- De classe: l'**originalitat no exigeix ser totalment trencador** — n'hi ha prou amb una obra que demostri esforç d'aturada intel·lectual. Un **selfie** no té tanta protecció com una obra, però una **fotografia amb decisions creatives** sí. I **només les persones físiques** tenen drets d'autor.
- De classe: els drets d'autor **no necessiten registre** (patents i marques sí) — originalitat + exteriorització és suficient, i gairebé tot pot ser obra. També: ens centrem en el **copyright europeu**, no l'americà (fair use).

**Referència: Diapositives 6-7**

## 3. Autoria, titularitat i IA

Tres peces que **no** són el mateix:

- **Autor**: **persona física** que crea l'obra. La IA **no és autora** en el sentit de l'**art. 5.1 TRLPI**.
- **Aportació humana**: el **prompt sol no garanteix autoria** — importen les **decisions lliures i creatives**.
- **Titular dels drets**: pot ser **diferent de l'autor** per contracte, relació laboral o règim especial.

> [!note] La pregunta correcta
> Qui ha **creat** l'obra i qui pot **autoritzar-ne l'explotació**? Són preguntes independents.

De classe (punts sense paral·lel a la diapositiva):

- **Neutralitat tecnològica**: quan fas una obra amb Word no li dones autoria a Word ni a l'ordinador — mateixa lògica amb la IA.
- **Ser autor no vol dir tenir els drets d'explotació**: si treballes en una empresa, els drets d'explotació del que fas poden ser de l'empresa. Cal **connexió funcional amb el contracte**; el problema és el que fas fora de jornada.
- La propietat intel·lectual és un **dret fonamental a la Constitució**.

**Sis preguntes sobre el codi** (checklist de titularitat):

1. **Creació** — qui ha escrit o modificat el codi?
2. **Relació jurídica** — treballador, autònom, col·laborador o projecte personal?
3. **Contractes** — hi ha cessió de drets i amb quin abast?
4. **Tercers** — s'hi ha incorporat codi aliè?
5. **Llicències** — quina llicència i versió té cada dependència?
6. **IA** — s'ha documentat la intervenció d'assistents generatius?

**Referència: Diapositives 8-10**

## 4. Drets morals i drets d'explotació

**Drets morals** (vincle personals amb l'obra):

- **Paternitat**: reconèixer l'autor de l'obra.
- **Integritat**: reaccionar davant alteracions perjudicials en els termes legals.
- **Divulgació i modificació**: decidir la primera divulgació i exercir les facultats de modificació, amb límits.

> [!note] De classe
> Els **drets morals no es poden renunciar** (la renúncia és **nul·la**) i **sempre són del creador**. **No citar** la font és vulnerar el dret de **paternitat**.

**Quatre drets d'explotació** (els que s'usen per analitzar IA):

| Dret | Definició | Pregunta discriminadora | Exemple |
|---|---|---|---|
| **Reproducció** | Fixar i obtenir còpies, fins i tot en determinades operacions tècniques | Se n'ha fet una còpia? | Descarregar i guardar en un dataset |
| **Distribució** | Posar exemplars de l'obra en circulació | Es mouen exemplars? | Vendre/reutilitzar còpies |
| **Comunicació pública** | Permetre l'accés a una pluralitat de persones **sense distribuir exemplars** | Hi ha accés públic sense exemplars? | Un servei web que serveix contingut |
| **Transformació** | Traduir, adaptar o modificar fins a crear una obra diferent | Se n'ha fet una obra diferent? | Traduir o adaptar amb IA |

> [!warning] On es confonen
> **Reproducció ↔ comunicació pública** són les dues que més es barregen amb IA: reproduir és **fer la còpia**, comunicar públicament és **posar-la a l'abast** de gent sense exemplars. I **una mateixa operació pot vulnerar molts drets alhora** (alerta de classe).

> [!tip] Mètode d'anàlisi
> **Descriu primer l'operació tècnica i després identifica el dret.** Mai al revés.

**Referència: Diapositives 11-13**

## 5. Programari i dret d'autor

**Què es protegeix en un programa?**

| | Què hi va | Tractament |
|---|---|---|
| **POT ESTAR PROTEGIT** | **Codi font original** i altres formes d'expressió del programa | Es valora la **part creativa concreta** |
| **NO PER SI SOL** | Funcionalitat abstracta, **llenguatge de programació**, mètodes d'operació, **algoritmes abstractes** | La semblança funcional **no prova còpia** |

- Base: **arts. 95–104 TRLPI** · **Directiva 2009/24/CE** · **SAS Institute (C-406/10)**.
- De classe: del programari **no es protegeix la funcionalitat abstracta** (la calculadora) **ni el llenguatge** de programació; l'**algoritme abstracte** tampoc — el que pot protegir-se és **com es redacta** (el codi concret). Si la cosa creativa **resol un problema** sense solució coneguda, allò pot acabar en **patent** — no el codi.
- De classe: dos productes com **Gmail i Outlook** poden compartir finalitat i funcionalitat sense que això sigui plagi — igual que amb les obres, el que comptaria és reproduir elements d'expressió.

**Codi generat per IA** — dos riscos + resposta:

- **Risc de l'entrada**: fonts i llicències del codi emprat en l'entrenament.
- **Risc de la sortida**: reproducció potencial de **fragments protegits de tercers**.
- **Resposta prudent**: revisió humana, controls de similitud i verificació de llicències.

> [!warning] Error freqüent
> **"Generat per IA" ≠ "lliure de drets"**. No és una afirmació correcta.

**Referència: Diapositives 14-16**

## 6. Titularitat i llicències

**Open source ≠ absència de drets.**

- El programari **continua protegit** per dret d'autor.
- La **llicència** és el que **autoritza usos** (utilització, modificació, distribució) **sota condicions**.
- Les **obligacions** (avisos, atribució, publicació de codi, compatibilitat) depenen de cada llicència.

> [!note] De classe
> Alterar una IA (o codi) **segons la llicència** pot significar **vulnerar la seva protecció**: l'acte il·legal seria **el que jo faig**, no el que fa l'eina.

> [!warning] On cauen
> **Una biblioteca publicada a Internet no és necessàriament d'ús il·limitat.**

**Bones pràctiques al repositori:**

1. **Inventari** — registrar dependències, versions i llicències.
2. **Avisos** — conservar copyright i fitxers `LICENSE` quan pertoqui.
3. **Contribucions** — documentar cessió, permisos i procedència.
4. **Separació** — distingir codi propi, de tercers i generat amb IA.
5. **Revisió** — comprovar fragments llargs o sospitosament específics.

**Referència: Diapositives 17-19**

## 7. Bases de dades i scraping

**Dues proteccions que coexisteixen** (parella que es confon):

| | Definició | Pregunta discriminadora | Base |
|---|---|---|---|
| **Dret d'autor sobre la BD** | Protegeix la **selecció o disposició** del contingut quan és **original** | La manera d'organitzar-la és creativa? | Art. 12 TRLPI |
| **Dret sui generis** | Protegeix la **inversió substancial** en **obtenció, verificació o presentació** | Hi ha hagut diners/esforç substancial recollint? | Arts. 133–137 TRLPI |

> [!warning] On es confonen
> Que les **dades individuals** no estiguin protegides **no significa** que la **base sencera** es pugui reutilitzar lliurement. De classe: qui ha **finançat el recull** té una protecció econòmica (sui generis) que **existeix però és limitada**; la quantitat extreta **no té llindar fix** — afecta la **indemnització** més que no un llindar de legalitat.

**Scraping: sis comprovacions** (el scraping no és il·lícit per si mateix; depèn):

1. **Accés** — la font és accessible legítimament?
2. **Contingut** — hi ha obres, programes o bases protegides?
3. **Còpies** — es fan reproduccions temporals o estables?
4. **Quantitat** — s'extreu una part substancial de la base?
5. **Restriccions** — hi ha mesures tècniques o condicions contractuals?
6. **Reserves** — existeix opt-out o reserva de drets aplicable?

> [!warning] On cauen
> **Ser públic a Internet no equival a tenir permís general de reutilització.**

**Referència: Diapositives 20-22**

## 8. Mineria de textos i dades (TDM)

**Què és el TDM?**

- **Tècnica**: anàlisi automatitzada de continguts digitals per detectar **patrons i correlacions**.
- **Operacions**: pot implicar **còpia, extracció, normalització i conservació** de dades.
- **Anàlisi jurídica**: accés legítim + excepció aplicable + eventual **reserva de drets per mitjans legibles per màquina**.

> [!note] La regla
> **La necessitat tècnica de dades no és una autorització jurídica universal.**

**La doble excepció TDM** (la taula d'examen — art. 3 vs art. 4 de la Directiva 2019/790):

| | **Art. 3 (recerca)** | **Art. 4 (qualsevol finalitat)** |
|---|---|---|
| **Finalitat** | Recerca científica | Qualsevol, **inclosa la comercial** |
| **Beneficiaris** | Organismes de recerca i institucions de patrimoni cultural | Qualsevol |
| **Accés lícit** | Obligatori | Obligatori |
| **Oposició del titular (opt-out)** | **No es pot excloure** | **Sí es pot excloure** |
| **Conservació de còpies** | Recerca i verificació | Durant el temps necessari (evitar còpies permanents estables) |

> [!warning] On es confonen
> L'única diferència decisiva és l'**opt-out**: la recerca científica (art. 3) **no pot ser exclosa** pels titulars; l'ús comercial (art. 4) **sí**. De classe: si ho fa un **organisme de recerca**, el titular no pot excloure l'accés (finalitat legítima); la **comercial** es pot fer, però si fa servir una obra protegida amb reserva de drets, aquell ús concret ja és il·lícit.

**Reserva de drets i robots.txt:**

- **Senyals tècnics**: `robots.txt`, metadades o altres senyals **llegibles per màquina** — cal interpretar contingut i context.
- **Conseqüència operativa**: el **crawler** ha de **detectar, registrar i tractar** les reserves aplicables → **traçabilitat** de les operacions TDM. No tot `Disallow` té el mateix valor jurídic.
- Base: **Directiva (UE) 2019/790, art. 4.3**.

> [!note] De classe
> **El tema robots s'ha de fer cas** — és un requisit real del crawler, no un formalisme.

**Referència: Diapositives 23-26**

## 9. Entrenament i dades

**Cadena d'anàlisi del dataset** (7 passos):

1. **Origen** — identificar font i procedència.
2. **Accés** — verificar accés legítim.
3. **Protecció** — classificar els tipus de contingut.
4. **Operacions** — mapar reproduccions i extraccions.
5. **Cobertura** — comprovar llicència o excepció aplicable.
6. **Reserva** — respectar opt-outs quan pertoqui.
7. **Traçabilitat** — documentar la decisió d'inclusió.

> [!tip] El criteri
> **Una decisió ha de deixar evidència tècnica verificable.**

**AI Act: implicacions per a models d'ús general** (art. 53.1 del **Reglament (UE) 2024/1689**):

- **Política de PI**: mesures per complir el dret de la UE, **incloent reserves de drets**.
- **Resum d'entrenament**: publicació d'un resum **suficientment detallat** del contingut utilitzat.
- **Disseny del sistema**: metadades, registre de fonts, gestió de reserves i documentació.

> [!note] De classe
> L'AI Act **obliga a mantenir el registre de totes les dades** — de classe també se n'exclouria l'ús domèstic (vegeu Dubtes).

**Referència: Diapositives 27-29**

## 10. Outputs generatius

**Tres riscos jurídics del resultat** (amb els exemples del professor):

- **Reproducció**: un chatbot retorna **passatges substancials** d'una obra protegida.
- **Transformació**: el sistema **tradueix o adapta** una obra que l'usuari facilita.
- **Comunicació pública**: un servei **posa a disposició d'usuaris** resultats amb contingut protegit.

**Generalització vs memorització** (parella clau):

| | Comportament | Problema jurídic |
|---|---|---|
| **Aprendre patrons** | El model identifica regularitats i produeix resultats **sense recuperar literalment** les obres | Baix: coincideix el tema, no elements expressius |
| **Regurgitar contingut** | El model **reconstrueix fragments o obres** d'entrenament de forma **recognoscible** | Alt: elements expressius protegits |

> [!tip] La pregunta d'anàlisi
> **Coincideixen només el tema o elements expressius protegits?** Això decideix si hi ha problema.

> [!warning] De classe
> Si l'output **aprofita frases d'obres protegides**, el fet de generar-lo és il·legal **independentment de l'ús que se n'en faci**. I en el moment que la imatge **surt per la pantalla, ja es publica**.

**Referència: Diapositives 30-32**

## Dubtes / a revisar

- **Reglament d'IA: pendent de material del professor · fora de la PAC 1**. (Les diapositives mencionen l'art. 53.1 del Reglament (UE) 2024/1689 a la diapositiva 29, però no hi ha material específic sobre el Reglament d'IA més enllà d'això — no s'ha fabricat res.)
- Apunt de classe *"nosaltres no protegim el corpus mecànic (el llibre en si), protegim la idea"*: no quadra literalment amb la diapositiva 7 (la idea **no** es protegeix; l'expressió sí). Interpretació probable: no es protegeix l'objecte físic/llibre, sinó l'obra — **aclarir a classe**.
- De classe: *"en ús domèstic no cal"* (registre de l'AI Act) — context incert, confirmar.
- De classe: *"no hi ha límit amb el tema de quantitat, només afecta a la indemnització"* — contrasta amb la comprovació 4 del scraping ("part substancial"); caldria matisar.
- De classe: *"les llicències és forma de sessió pública"* — frase confusa de l'apunt, sense contrapartida clara a les diapositives.

## Enllaços relacionats

- [[T4-Propietat-Intellectual]] — nota consolidada del tema
- [[_Index_LG]] — índex de l'assignatura
- [[Classes/classe8]] — apunt de classe d'aquesta lliçó
- Resum del professor: [[R04-ResumProfe-Propietat-Intellectual]]
