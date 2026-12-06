---
id: Notes
aliases:
  - Notes personals
  - Dubtes Legislació
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: "2026-11-28"
---

# Notes — dubtes i coses a recordar

Nota personal: el que hem anat resolent i el que sé que se m'oblidarà. No és teoria nova: és repàs.

## Com respondre a l'examen

- Format: **enunciat → article → conseqüència**, en 3-5 línies. "Quant més curt millor".
- **8 de 10** preguntes són de T3 + T4; només **2** de T1 + T2.
- **No omplir amb coses d'Espanya**: només l'essencial (art. 8 RGPD i art. 9 LOPDGDD).
- Citar els principis **pel nom**, no pel número (7 vs 9).

## Minimització i alternatives

- **Minimització ≠ demanar menys en absolut**: és el mínim **necessari per a la finalitat**. Si la finalitat necessita la ubicació, demanar-la és el mínim.
- L'alternativa ha de complir la finalitat **i ser transparent**. La **triangulació de routers** no val: és oculta, processa MACs de tercers i és més intrusiva → pitjor que demanar la ubicació.
- **La IP és dada personal** (identificador en línia). Si la geo per IP compleix la finalitat (botigues properes), **el GPS no es justifica**; si cal precisió, només la **precisió necessària**.
- **Precisió mínima**: si només cal "quin barri", no cal GPS fi.

## Disseny per defecte i consentiment lliure

- **Adreça manual per defecte + GPS opt-in** = disseny correcte: l'alternativa real fa que el consentiment sigui **lliure** (art. 7.4, presumpció refutada).
- El model del **diari**: es pot llegir **sense compte ni acceptar res**; si cal negoci, **opció de pagar subscripció**. És l'"alternativa equivalent a canvi d'una remuneració adequada" (STJUE Meta Platforms §150).
- **Per defecte no vol dir sense base**: l'adreça manual també és dada personal → cal base (normalment **execució del contracte**, art. 6.1.b).

## On-device

- Si la dada **no surt del dispositiu**, l'empresa **no tracta res** → l'RGPD no li diu res.
- **La trampa**: qualsevol petició al servidor (tiles, analytics, logs) fa arribar la **IP** → ja tractes.
- "On-device" de veritat = funciona **sense enviar res**.

## Dades sensibles

**Els 8 tipus**: origen ètnic/racial · opinions polítiques · religió/creences · afiliació sindical · genètiques (ADN) · biometria identificativa · salut · vida/orientació sexual.

**La prohibició no s'aplica quan** (supòsits taxats, art. 9.2):

- **Consentiment explícit** (no n'hi ha prou amb el normal).
- **Dades fetes manifestament públiques per l'interessat** (les penja ell a xarxes socials).
- **Interès públic essencial** emparat per **norma amb rang de llei**.
- **Interessos vitals**: urgència mèdica (transfusió, cal saber el grup sanguini).
- **Reclamacions i tutela judicial**: presentar una demanda.
- **Medicina preventiva o laboral**: diagnòstic, avaluació de la capacitat laboral.
- **Salut pública** emparada per **norma amb rang de llei**.

> [!warning] Les trampes
> - **Espanya**: el consentiment explícit **no basta** per als 6 discriminadors (ideologia, sindicat, religió, orientació sexual, creences, origen racial/ètnic). **La salut NO hi és** → per salut, el consentiment explícit sí que val.
> - **Foto**: la malaltia que es veu → **salut**; la cara → **biomètrica només si identifica unívocament**.
> - **Xat amb un LLM**: si l'usuari envia la foto **perquè li responguis**, hi ha **consentiment explícit per tractar-la per respondre**. **Entrenar** és una altra finalitat → base i informació pròpies. **No s'aplica "fet públic"**: un xat no és Instagram (privat ≠ public).

## Delegació: "és Google, jo no tracto res"

- **Fals**. Qui decideix **finalitat i mitjans** és el **responsable** (art. 4.7) → si decideixes mostrar botigues properes amb l'API de Google, **tu ets el responsable**.
- **Google és encarregat** (art. 4.8) només si tracta **exclusivament** per compte teu → cal **contracte d'encarregat** (art. 28).
- Si Google usa les dades **per a finalitats pròpies** (millorar el servei, frau, facturació) → per a això és **responsable** (o corresponsable).
- **L'etiqueta no decideix**: igual que a T2 ("mer intermediari" no et fa intermediari), "només una API" no et fa no-responsable. Es mira **què fa realment**.

## Consentiment: les 3 coses que se m'obliden

- **Inequívoc**: sense dubtes ni imprecisions en la manifestació.
- **Materialització** (dues vies):
  - **Declaració**: escrit on ho accepta o **signatura** del document.
  - **Acció afirmativa clara**: clicar el **requadre d'acceptar la política** **abans del registre**.
- **Revocable en tot cas i en tot moment**.

## Exactitud (5.1.1)

> [!note] Resumit
> Les dades han de ser **iguals a les proporcionades per l'afectat**, **sense incorreccions ni desviacions**. Si l'afectat considera que són incorrectes → **accés** (veure el contingut exacte) i **rectificació** (corregir-les).
> **Com a empresa no tens el deure de sortir a comprovar que estiguin actualitzades**: el deure s'activa quan l'afectat ho **notifica**. Si et canvies de domicili, ho has de notificar; igual amb el gènere, el nom o l'estat civil.

## T3 — Els 7 drets (ARSULIPO)

- **Accés (A)**: saber si tracten dades teves i veure quines, per a què, a qui es donen i quant temps es guarden.
- **Rectificació (R)**: corregir dades inexactes o incompletes i que ho comuniquin a qui les hagin cedit.
- **Supressió / oblit (SU)**: demanar que s'esborrin (ja no calen, retires el consentiment, t'hi oposes, tractament il·lícit o norma que ho imposa).
- **Limitació (LI)**: que no tractin les dades (només conservar-les) mentre es resol alguna cosa.
- **Portabilitat (P)**: rebre les dades en format estructurat i llegible per màquina i passar-les a un altre responsable (base consentiment + mitjans automatitzats).
- **Oposició (O)**: "no em tractis per a això" per circumstàncies personals.
- **7è — decisió automatitzada**: dret a una decisió humana si la decisió es basa únicament en tractament automatitzat i té efectes jurídics rellevants.

> [!warning] Trampes
> SU esborra / LI congela (alternatius, no acumulables). Portabilitat ≠ descarregar un PDF. El 7è no procedeix si és necessari per a un contracte, autoritzat per llei o amb consentiment exprés.

## T4 — Dret d'autor vs propietat industrial

**La propietat intel·lectual és el paraigua; el dret d'autor i la propietat industrial són les dues branques:**

```
Propietat intel·lectual (sentit ampli)
├── Dret d'autor → obres originals (codi, text, imatge, música...)
├── Drets connexos + bases de dades → prestacions i inversió
└── Propietat industrial → marques, patents, dissenys (necessiten registre)
```

> [!note] Dos sentits de "propietat intel·lectual"
> - **Ampli**: el paraigua (dret d'autor + propietat industrial) — el del títol del tema.
> - **Estricte**: sinònim de **dret d'autor** — el del TRLPI i la frase de la diapositiva ("PI ≠ propietat industrial").

- **Dret d'autor**: protegeix **obres originals** (l'expressió, no la idea) — **no cal registre**, neix amb la creació.
- **Propietat industrial**: protegeix **patents, marques i dissenys** — **sí que necessiten registre**.
- **Una mateixa solució tecnològica pot tenir diverses capes**:
  - **Codi** → dret d'autor.
  - **Denominació comercial** → marca.
  - **Invenció tècnica** → patent.

> [!tip] Claus T4 (les que cauen)
> - **Originalitat + exteriorització** = obra protegida (no cal ser totalment trencador).
> - **Només les persones físiques** són autores (la IA no).
> - **Drets morals**: irrenunciables i sempre del creador.
> - **4 drets d'explotació**: reproducció, distribució, comunicació pública i transformació — una mateixa operació en pot vulnerar diversos.

## T4 — TDM: quan es pot minar / entrenar

**Entrenar una IA és minar.** L'excepció cobreix les **reproduccions** (fer còpies) i les **extraccions** (treure contingut d'una base de dades) fetes **per minar**, no per publicar.

### Les dues excepcions

| | **Art. 3 — Recerca** | **Art. 4 — General** |
|---|---|---|
| **Qui** | Organismes de recerca i patrimoni cultural | **Qualsevol** |
| **Finalitat** | Recerca científica | **Qualsevol, inclosa la comercial** |
| **Accés lícit** | Obligatori | Obligatori |
| **Opt-out** | **No pot excloure** (el veto no val) | **Sí pot excloure** (robots.txt, metadades) |
| **Còpies** | Per a recerca i verificació | Només el temps necessari |
| **NO cobreix** | Publicar/vendre l'obra · output · dades personals | Igual |

> [!note] Opt-out = reserva de drets
> És el titular dient "no facis servir la meva obra per minar", amb un senyal llegible per màquina (`robots.txt`, metadades, termes). **És un veto, no un permís**: que no n'hi hagi **no vol dir** que puguis.

### Quan és lícit sense llicència (han de passar totes)

1. **Accés lícit**: res de paywall saltat, contrasenyes ni pirateria.
2. **Finalitat de mineria**: entrenar/analitzar, no publicar/vendre.
3. **Via correcta**: art. 3 (recerca) o art. 4 (comercial o altres).
4. **Que el titular no hagi reservat drets** (només art. 4): si no hi ha robots/metadades, **aquest obstacle desapareix, però els altres segueixen**.
5. **Tres passos**: cas especial + no afectar l'explotació normal + sense perjudici injustificat.
6. **Capes a part**: dades personals → RGPD; output que regurgita → problema separat.

### Quan NO (cal llicència o és infracció)

- **Accés il·lícit** → l'excepció no et salva.
- **Publicar, vendre o servir** el contingut → fora de TDM.
- **Comercial amb opt-out ignorat** → l'excepció cau.
- **Extreure part substancial d'una base de dades** fora de la mineria → dret sui generis.
- **Output que reprodueix elements expressius** → reproducció/transformació/comunicació.
- **Dades personals sense base** → RGPD.
- **Incomplir els termes d'ús** → capa contractual.

### Diagrama

```
Vols usar contingut aliè?
│
├─ 1. Accés lícit?  NO → ❌ infracció (l'excepció no et salva)
│         SÍ ↓
├─ 2. Per a què?  PUBLICAR/VENDRE → ⚠️ fora de TDM → cal llicència
│         MINAR/ENTRENAR ↓
├─ 3. Qui?  RECERCA → art. 3 → ✅ cobert (opt-out no val)
│         COMERCIAL/ALTRES ↓
├─ 4. Reserva llegible?  SÍ → ⚠️ l'excepció cau → cal llicència
│         NO ↓
├─ 5. Tres passos?  NO → ⚠️ fora de l'excepció
│         SÍ → ✅ cobert (només per minar)
│
├─ 6. Output regurgita?  SÍ → ❌ infracció
│
└─ 7. Dades personals?  SÍ → base RGPD (capa a part)
```

> [!important] En una frase
> **Lícit sense llicència** = accés lícit + només minar + via correcta (art. 3, o art. 4 sense reserva) + tres passos. **Fora d'això** = llicència o infracció. **Absència de veto ≠ permís.**

## T1 — Civil / mercantil / laboral (30 segons)

**Els tres són dret privat.** El que canvia és **qui** i **quina relació**:

| Branca | Parts | Què regula | Norma |
|---|---|---|---|
| **Civil** | Particulars **no empresaris** | Persona, família, successions, contractes civils, danys | CC / CC Cat |
| **Mercantil** | **Empresaris** entre si (o acte de comerç) | Empresa, societats, concurs, títols | Codi de comerç, Llei concursal |
| **Laboral** | **Empresari ↔ treballador** | Contracte de treball, conveni, acomiadament | ET, Estatut autònom |

**Pregunta que ho decideix:**
- Particulars sense empresa → **civil**.
- Empresaris / acte de comerç → **mercantil**.
- **Treballador** (subordinació + alienitat) → **laboral**.

**Trampa:** el **nom del contracte no decideix**. Un "mercantil" amb horari, ordres i mitjans de l'empresa és **laboral** → **fals autònom** → **frau de llei** (la norma de cobertura no s'aplica).

**Regla:** **civil = particulars · mercantil = empreses · laboral = treballador.** Si dubtes, mira la **relació real**, no l'etiqueta.

## T4 — Output d'IA: qui respon?

**No hi ha un punt únic: es respon per actes.**

| Acte | Qui el fa | Dret | Responsable |
|---|---|---|---|
| **Entrenar** (còpies al dataset) | Proveïdor | Reproducció | Proveïdor → cal **TDM** (art. 3/4) o llicència |
| **Generar / servir** | Proveïdor (+ usuari amb el prompt) | Reproducció si regurgita | Proveïdor pel servei; usuari si el prompt és "dona'm el capítol" |
| **Publicar / vendre / adaptar** | Usuari | Reproducció + comunicació pública, o transformació | **Usuari** |

- **"Ho ha generat la IA" no et protegeix**: la IA no renta llicències.
- **Recepció privada** normalment no és explotació; **publicar** sí.
- Si l'output **aprofita expressió protegida**, generar-lo ja pot ser il·lícit **amb independència de l'ús posterior** → proveïdor i usuari poden respondre **alhora**, per actes diferents.
- **RGPD**: tu ets responsable si decideixes finalitat i mitjans (art. 4.7); el proveïdor és responsable del **seu** tractament i encarregat només amb contracte (art. 28).
- **Termes del servei**: reparteixen entre les parts, però no enfront de tercers ni contra normes imperatives (art. 1255 CC).

**Frase:** *"El proveïdor respon d'entrenar i servir; l'usuari, de publicar i adaptar. Poden ser tots dos."*

## T2 — Contracte: es pot pactar tot... fins que toca una tanca

**La norma (art. 1255 CC):**

> "Los contratantes pueden establecer los pactos, cláusulas y condiciones que tengan por conveniente, siempre que no sean contrarios a las leyes, a la moral ni al orden público."

**Les 3 tanques:**

| Tanca | Què vol dir | Exemple que la creua |
|---|---|---|
| **Llei imperativa** | No es pot pactar el contrari | Renunciar a les vacances (art. 38 ET) |
| **Moral** | El que la societat no accepta | Contracte per fer una cosa il·lícita |
| **Ordre públic** | Interessos generals i drets fonamentals | Renunciar a la llibertat personal |

**Conseqüència:** **nul·litat de ple dret** (art. 6.3 CC). No té efectes des de l'inici i **no es convalida signant**.

**El que se m'oblida: imperativa vs dispositiva**

- **Imperativa** = no es pot pactar el contrari. Senyals: *"serà nul"*, *"irrenunciable"*, *"mínim"*, *"no es podrà"*, *"d'ordre públic"*.
- **Dispositiva** = supletòria; el contracte la pot substituir. Senyals: *"llevat pacte en contrari"*, *"si no s'ha pactat"*.
- **Test:** *"Puc pactar el contrari?"* → **NO** = imperativa · **SÍ** = dispositiva.

**Exemples (per no oblidar-ho):**

| Pacte | Vàlid? | Per què |
|---|---|---|
| "Et venç la meva casa per 200.000 €" | ✅ | Llibertat de pacte. |
| "Et llogo el pis només els caps de setmana" | ✅ | Cap tanca. |
| "Renuncio a les vacances" | ❌ | Imperativa (art. 38 ET). |
| "Renuncio a la indemnització per acomiadament" | ❌ | Imperativa (art. 56 ET). |
| "Pactem un sou per sota del SMI" | ❌ | Imperativa (art. 27 ET). |
| "Et venç una casa que no és meva" | ✅ | L'objecte no exigeix ser propietari (classe3) — però quedaràs obligat a complir. |
| "Renuncio a la meva llibertat personal" | ❌ | Ordre públic / dret fonamental. |
| "Accepto que em canviïn les condicions sense avisar" | ❌ | Abusiva si ets consumidor (TRLGDCU). |

**Les 3 trampes:**

1. **"Ho diu el contracte"** → no n'hi ha prou. Signar **no convalida** una clàusula nul·la.
2. **"L'ordre públic no està definit"** → cert, però **no el defineixis**: cita l'art. 1255 i segueix.
3. **"Dues empreses = igualtat"** → no. Pot haver-hi **adhesió** igualment (art. 2.3 LCGC).

**Adhesió: el límit de facto.** L'art. 1255 parteix de la igualtat, però als contractes d'adhesió una part predisposa les clàusules. No és il·lícit per definició; el problema és la **pèrdua de negociació i de transparència**.

**Frase per a l'examen:**
> "L'art. 1255 CC permet pactar el que vulguin les parts, però amb tres límits: **llei imperativa, moral i ordre públic**. Si es creuen → **nul·litat de ple dret** (art. 6.3 CC), que no es convalida signant."

**Mnemotècnia:** *"Llibertat amb tres tanques: Llei, Moral, Ordre públic."*

### Si no es pacta res, la llei té un "per defecte"

**Normes dispositives o supletòries**: s'apliquen **si el contracte calla**. Si les parts pacten el contrari, guanya el pacte.

| Si no es pacta... | S'aplica... |
|---|---|
| Qui paga l'escriptura d'una compravenda | El **venedor** (art. 1455 CC) |
| Termini de pagament entre empreses | **30 dies** (Llei 3/2004, morositat) |
| Règim econòmic del matrimoni a Catalunya | **Separació de béns** (CCCat) |
| Administració i majories d'una societat | **LSC / Codi de comerç** |

> **Test:** *"Puc pactar el contrari?"* → **SÍ** = dispositiva · **NO** = imperativa.

### Contractes en 30 segons

**Elements (art. 1261 CC):** consentiment · objecte · causa → sense un, **no hi ha contracte**.

**Clàusules — 3 categories:**
- **Nul·la** → contra norma imperativa (**art. 6.3 CC**). No es convalida signant.
- **No incorporada** → il·legible, ambigua o incomprensible (**art. 7 LCGC**). No és nul·la: **no hi és**.
- **Abusiva** → consumidor (**art. 82 TRLGDCU**). Nul·la.

**Exemples per recordar:**
- "Renuncio a les vacances" → **nul·la** (art. 38 ET).
- "50 pàgines en lletra 4" → **no incorporada** (art. 7 LCGC).
- "Comissió lliure" → **abusiva** (art. 82 TRLGDCU).

## Fora de protecció de dades (però del temari)

- **T4 — PI**: penjar imatges/textos/fonts a una web → **reproducció + comunicació pública alhora**; cal llicència o excepció per a **cada dret**. Scraping → **robots.txt obliga**.
- **T2 — subscripció**: contractació electrònica de consum → informació precontractual, termes i condicions, **desistiment**.
- Detall complet: [[Punts-Clau-Disseny-Legal]].

## No m'ho oblidis (one-liners)

- Compartir no és una base legal: la base és el **consentiment explícit informat**.
- **Instagram ≠ LLM**: públic vs privat; el "fet públic" no val per a un xat.
- **On-device** = no surt del dispositiu; si surt, tractes.
- **Ets responsable del que envies** a Google (o a qualsevol API).
- **Cada tractament, el seu consentiment**: no en paquet.
- **Exactitud**: no has de perseguir l'actualització; l'afectat t'ho ha de notificar.
- **Sensibles**: prohibit per defecte; només amb supòsit taxat.
- **Art. 1255**: llibertat de pacte amb **3 tanques** — llei imperativa, moral, ordre públic → **nul·litat de ple dret**.
- **Signar no convalida** una clàusula nul·la.
- **Imperativa vs dispositiva**: *"puc pactar el contrari?"* → no = imperativa.
- **Si el contracte calla**, la llei té un **per defecte** (dispositiva); si la norma és **imperativa**, el pacte no val.
- **Civil = particulars · Mercantil = empreses · Laboral = treballador.** El nom del contracte no decideix.
- **Output d'IA**: el proveïdor respon d'**entrenar/servir**; l'usuari, de **publicar/adaptar**. Poden ser tots dos.



# Vicios 
dol - t enganya a proposit per convencret (el motor del cotxe esta bé (pero no) ) 
violencia - 
intimidacio - amenacen per tal 
# Rols
Responsble - qui pilla les dades (un banc )
encarregat - qui gestiona les dades i tractametn 
delegat - algu que es suposa que revisa (nomes per publics o si es mira de manera sistematica moltissimes dades) 


Si el encarregat tracta dades de manera ilegal i el responsable no ho sabia pq no se li va dir, els dos son culpables 

**Relacionat:** [[T3-Proteccio-de-Dades]] · [[T2-Obligacions-i-Contractes]] · [[Resum-Dades-Sensibles]] · [[Punts-Clau-Disseny-Legal]] · [[_Index_LG]]
