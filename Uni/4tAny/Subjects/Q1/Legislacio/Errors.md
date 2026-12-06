---
id: Errors
aliases:
  - Errors
  - Errors casos pràctics
tags:
  - tipus/teoria
  - assignatura/LG
assignatura: LG
data: 2026-11-28
---

# Errors — repàs

Errors comesos als casos pràctics, per no repetir-los a l'examen.

## Cas ReceptesCat

### ❌ Error de fons — Part 3 (output d'IA)

- **"El responsable és el proveïdor de la IA"** → **FALS**. Qui **publica** l'output és **responsable**; el proveïdor pot tenir la seva part, però l'app no s'amaga darrere seu.
- **"La imatge forma part de la marca del llibre"** → **FALS**. La foto és **dret d'autor** (fotògraf o editorial). La **marca** protegeix **signes** (títol, logo, col·lecció), no imatges.
- El que sí: si l'output és **pràcticament idèntic** → **reproducció** (i **transformació** si es modifica); **"generat per IA" no és "lliure de drets"**.

### ⚠️ Error de branca — Part 2 (corregit després)

- Vaig dir que ignorar el `robots.txt` **"vulnera la protecció de dades"** → **NO**: és **propietat intel·lectual** (reserva de drets → cau l'excepció de **TDM**). El RGPD només entra si hi ha **dades personals**.

### ✅ Encertat

- **Part 1**: la GPL **autoritza amb condicions** (avisos, indicar canvis, copyleft, codi font); no complir-les → infracció. Les obligacions s'activen en **distribuir**.
- **Part 2 (conclusió)**: el `Disallow` s'ha de respectar; **"és públic" no és permís** de reutilització.
- **Part 3 (conclusió)**: cal mirar **com d'idèntica** és la imatge i si hi ha **expressió original** protegida.

## Pregunta de comprovació — i si no hi hagués `robots.txt`?

> La protecció **no depèn del registre**: les obres estan protegides des de la creació. Sense `Disallow`, **no hi ha reserva de drets llegible per màquina** i, per tant, l'**excepció de TDM pot cobrir** l'acte de mineria (si l'accés és lícit). Però **no cobreix la reexplotació**: publicar les receptes segueix sent **comunicació pública** sense autorització.
>
> Matís: el **text** de la recepta pot ser obra (expressió original); la **llista d'ingredients** sola probablement no (és idea/mètode). I la **base de dades** pot tenir **dret sui generis** per la inversió.

## Cas Dojo Tarraco (T3 — protecció de dades)

### ❌ Error de fons — sobreafirmar defectes

- **DPO** → **no és defecte**: un club de judo no hi està obligat (**art. 37**: només autoritat pública, observació habitual a gran escala o dades sensibles a gran escala). Treure-ho de l'anàlisi.
- **"Destinataris vagues"** → **feble**: l'**art. 13.1.e** permet **categories** de destinataris. El defecte real és *"supervisió de la **teràpia**"* en un club de judo → **plantilla copiada** (art. 5.1.a), no que falti un nom.
- **"Recollida" vs "tractament"** a la casella → **massa fi**, no ho afirmis com a defecte.
- **Menors** → el formulari **sí** que demana el tutor i la signatura admet "representant". El que falta és la **regla dels 14 anys** (art. 8 RGPD + art. 7 LOPDGDD), no tot el règim.
- **Bloc LSSI** → la casella és **sota** el bloc, així que es pot llegir que el cobreix. No afirmis "no consentit"; el clar és que **no hi ha casella separada** (art. 21 LSSI + art. 6.2 LOPDGDD).
- **"La frase següent"** → *"no es cediran a altres tercers"* és **la mateixa cel·la**, no la següent.

### ⚠️ Error de concepte — retirada ≠ supressió

- La **retirada** és **un supòsit** de supressió (**art. 17.1.b**), però **no és el mateix dret**:
  - **Retirada** (art. 7.3): treu la **base**, efecte *ex nunc*.
  - **Supressió** (art. 17): **esborra**.
  - **17.1.b** exigeix *"i no hi hagi cap altre fonament"*. Al Dojo n'hi ha (contracte 6.1.b + obligació legal 6.1.c) → **retirar no esborra res**.
- L'**art. 13.2.c** és un deure d'informació **autònom**: no es dedueix de la llista de drets.
- L'**art. 7.3** exigeix que retirar sigui **tan fàcil com donar**.
- **"Altres drets reconeguts"** no és informar: no diu **quins** drets (art. 12.1 + 13.2.b/c).

### ⚠️ Error de concepte — obligatorietat ≠ art. 13.2.e

- **Principi d'obligatorietat** (T3 §7.4, diapo 36): una **norma amb rang de llei** imposa el tractament → base **art. 6.1.c**. És una **base**.
- **Art. 13.2.e**: **deure d'informar** si les dades són exigència legal/contractual/necessàries, si estàs obligat i **què passa si no**. És **transparència**, no una base.
- **No usar consentiment per a dades necessàries** → **art. 7.4** + **art. 6.3 LOPDGDD**. O necessari (**6.1.b**/6.1.c) o opcional (**6.1.a**), no les dues coses.

### ✅ Encertat — els defectes que sí que hi són

- **13.1.a** — sense **dades de contacte** del responsable (només el nom comercial).
- **13.2.a** — sense **termini de conservació**.
- **13.2.b** — només **3 de 6** drets (falten oposició, limitació, portabilitat).
- **13.2.c** — sense **retirada del consentiment**.
- **13.2.d** — sense **reclamació a l'AEPD**.
- **13.2.e** — sense **obligatorietat ni conseqüències**.
- **13.1.c + 4.11** — **tres bases** barrejades, sense assignar a cada finalitat.
- **5.1.a** — *"vostè consent"* per a tot vs. taula amb contracte i obligació legal → **contradicció**.
- **7.4 + 6.3 LOPDGDD** — consentiment com a condició per inscriure's en allò que ja cobreix el contracte.
- **5.1.c** — compte bancari *"si escau"* sense justificar (minimització).

### Regla per no repetir-ho

> Abans d'afirmar un defecte, separa **tres coses**: (1) **què diu literalment el formulari**, (2) **què diu l'apunt** (és material d'estudi, no el text analitzat), (3) **què és interpretació meva**. Un defecte només val si el pots assenyalar al formulari.
>
> I no confonguis les parelles: **retirada ≠ supressió** · **obligatorietat (6.1.c) ≠ 13.2.e** · **"altres drets" ≠ informar dels drets**.

## Regla per no repetir l'error

> **Propietat intel·lectual** = obres, fotos, codi, bases de dades → **dret d'autor**, TDM, llicències.
> **Protecció de dades** = persones físiques identificades o identificables → **RGPD**.
> **Marca** = signes que distingeixen productes (títol, logo) → **propietat industrial**.
> Abans de citar un article, pregunta't: **quin dret s'està tocant?**

**Relacionat:** [[T3-Proteccio-de-Dades]] · [[T4-Propietat-Intellectual]] · [[Notes]] · [[Punts-Clau-Disseny-Legal]] · [[_Index_LG]]
