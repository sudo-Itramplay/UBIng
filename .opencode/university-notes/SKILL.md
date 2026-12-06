---
name: university-notes
description: "Obsidian vault + university notes: read/search/create/edit notes, PDF→apunts, fusion, cleanup."
version: 1.0.0
platforms: [linux]
metadata:
  hermes:
    tags: [Obsidian, Notes, Markdown, Vault, University, Apunts]
    category: note-taking
---

# University Notes — Obsidian Vault + Apunts UB

Unified skill for all note-taking: Obsidian vault operations, university note generation from PDFs, and vault maintenance.

## Vault path

The vault is at `/home/itram/Uni/UBIng` (repo git públic: no commitejar mai sense demanar-ho).

File tools do not expand shell variables. Resolve the vault path first and pass a concrete absolute path. Vault paths may contain spaces — prefer file tools over shell commands.

## Read a note

Use `read_file` with the resolved absolute path. Prefer over `cat` (provides line numbers and pagination).

## List notes

Use `search_files` with `target: "files"` and the resolved vault path. Prefer over `find` or `ls`.

- All markdown notes: `pattern: "*.md"` under the vault path.
- Subfolder: search under that subfolder's absolute path.

## Search

Use `search_files` for both filename and content searches.

- Filenames: `search_files` with `target: "files"` and a filename `pattern`.
- Contents: `search_files` with `target: "content"`, the content regex as `pattern`, and `file_glob: "*.md"`.

## Create a note

Use `write_file` with the resolved absolute path and the full markdown content. Avoid shell heredocs or `echo`.

## Append / edit a note

- `patch` for anchored append (after a heading, before a trailing block).
- `read_file` + `write_file` when rewriting the whole note is clearer.
- Quan l'usuari demani "afegeix-ho a la nota de X": **llegir abans la secció objectiu** per agafar-ne el nivell de titular real (`###` dins una secció `##`, `####` per a un bloc nou dins una secció ja existenta) i l'estil local, i inserir **dins** d'aquella secció amb `patch` — no al final del fitxer, ni en una secció nova inventada si ja hi ha una d'específica.
- Si la nota té secció **FITXA** final de repàs, el concepte nou hi ha d'entrar també com a fila: és la part que es repassa abans de l'examen, i una fila que explica el concepte a la secció però no a la FITXA queda invisible al repàs ràpid.

## Wikilinks

Obsidian links notes with `[[Note Name]]` syntax. Use these to link related content.

---

## Apunts Universitat (4t Curs — UB)

Flux: l'usuari passa PDFs de diapositives + (opcionalment) els seus apunts de classe; jo genero apunts base del PDF i després fusionem.

**Regla d'or: no es perd cap informació.** Tot el que l'usuari hagi apuntat a classe ha d'aparèixer a la nota final, 100%.

**Filosofia de resum:** no copiar el PowerPoint textualment. Anar al significat directe — què cal saber per respondre a l'examen si una cosa és allò o no, sense coses extres. El vocabulari ha de ser **clar i directe**, no rimbombant ni acadèmic de manual.

**Execució:** el torn que escriu la nota és **un sol `write_file` complet**. No anunciar "escric la nota" en un torn i escriure'n el següent — per a l'usuari això és inacció i hi respon amb enfado. Recollir tot el context (llegir notes veïnes, extreure el PDF, renderitzar i verificar les figures) en torns previs, i deixar el torn final només per a l'escriptura.

### On va cada nota

- A `Uni/4tAny/Subjects/<Q>/<Assignatura>/` del vault.
- Les carpetes no duen accents (seguretat en paths); el contingut, sempre en català correcte.
- **Primer mirar l'estructura que l'assignatura ja té** (fitxers d'índex `_MOC.md` o `_Index_*.md`, `Intro.md`; carpetes `Atomiques/`, `Classes/`, `Qüestions/`, `T<n>/`, `PDFs/`) i **reutilitzar-la`, en lloc d'imposar-ne una de nova. La secció de l'índex pot no existir encara: crear-la.
- Les qüestions d'avaluació van a `Qüestions/`: un fitxer per test/qüestionari, amb la pregunta en **l'original** (castellà) i l'anàlisi en català. Si l'assignatura té **tests d'unitat amb calendari**, el fitxer porta una taula de calendari (test · setmana · què cobreix · estat) treta del PDF de planificació de l'assignatura, perquè així es veu d'un cop d'ull quin toca i què preparar.
- Cada nota nova: afegir-la a l'índex de l'assignatura (secció Teoria / Laboratori / Parcials / Examen), i organitzar per subcarpetes `T<n>/` si l'assignatura és gran.
- Abans de crear una nota, comprovar si ja existeix (via l'índex) i fusionar en lloc de duplicar.

### Què entra i què no (del PDF)

**Entra:** definicions clares (què és, per què); taules i classificacions; procediments i fórmules amb significat; exemples si el professor els marca; casos límit i condicions (on cauen els exàmens).

**No entra (marcat com a omissible):** repeticions; digressions sense contingut evaluable; explicacions de manual que no aporten significat; redundàncies del tipus "com hem vist".

Si dubtes: millor entrar-hi que no (regla de no pèrdua), marcant-ho com a secundari.

**No inventar mai** contingut que no és al PDF; el que falta va a `## Dubtes / a revisar`.

### Coherència: figures vs text, i conflictes entre PDFs

- Quan la mateixa dada apareix tant a una figura com al text que l'acompanya, **comprovar que coincideixen**: els PPT tenen errates (xifres de pas desactualitzades, terminologia mal escrita).
- Davant d'una discrepància: fer servir el valor de la **figura** (font primària), escriure la nota amb el valor correcte i apuntar l'errata a `## Dubtes / a revisar` amb el número de diapositiva. Callar-la deixa l'usuari sense poder-ho confirmar a classe.
- El mateix per dades que **canvien entre PDFs** d'un mateix tema (dates, autors, xifres): resoldre a favor del PDF més recent i deixar el conflicte escrit a Dubtes.
- Un problema d'examen transcrit **no es resol ni s'omple**: si una subqüestió depèn d'un paràmetre que l'enunciat no dóna, deixar-ho indicat a Dubtes com a dependent de l'enunciat.

### Extreure el text del PDF abans de redactar

1. `pdftotext -layout "<pdf>" "<scratch>/<nom>.txt"` — manté columnes i taules. `pdfinfo "<pdf>"` per saber el nombre de pàgines.
2. Els `` del text extret són **canvis de pàgina**: comptar-los per mapar cada secció al seu número de diapositiva i escriure les línies `**Referència: Diapositives X-Y**`.
3. Netejar els artefactes habituals abans de redactar:
   - **Lligadures caigudes** als PDFs fets amb Keynote/Quartz: `speci c`→`specific`, `De nition`→`Definition`, `rst`→`first`, `nished`→`finished`. Sospitar de paraules amb una vocal sola a mig mot on hi ha d'haver `fi`/`fl`.
   - **Línies duplicades** per caixes de text superposades a la diapositiva: són artefacte, no repeticions del professor — deduplicar.
4. Si **tot** el PDF surt buit (PDF escanejat), anar a l'skill `ocr-and-documents`.
5. Si **només algunes pàgines** surten buides dins d'un PDF amb text: no és un escanejat, són **diapositives que són tot imatge**. `pdftotext` se les salta i acostumen a ser justament les figures clau i els **problemes d'examen** — redactar sense elles perd contingut evaluable.
   - Detectar-les programàticament: separar el text per `\f` i mirar quines pàgines queden per sota d'un llindar de caràcteres. No cal revisar-les a ull.
   - Renderitzar-les: `pdftoppm -r 130 -png -f <ini> -l <fi> "<pdf>" <scratch>/<prefix>` → `s-06.png` ... `s-44.png`.
   - A cada PNG buit, `vision_analyze` demanant **transcripció literal** del text i de les **xifres** de la figura (noms de bloc, i-nodes, entrades de taula): han d'entrar a la nota tal com són, no aproximades.
   - Les figures que contenen un **problema d'examen** es transcriuen completes (enunciat + codi + preguntes), mai en resum.

### Fusió amb els apunts de classe de l'usuari

1. **100% de l'apunt de l'usuari ha d'aparèixer a la nota final**, però reformulat, ben formatat i ben explicat — sense perdre cap detall.
2. Si l'usuari conta alguna cosa que el PDF no té: integrar-la com a contingut principal, intacta en essència.
3. Si el PDF i l'usuari diuen el mateix: una única secció integrada; en cas de paraules diferents, preferir la de l'usuari.
4. Si l'apunt de l'usuari és confús: ampliar-ho i reorganitzar-ho sense treure contingut; si la interpretació és dubtosa, marcar a `## Dubtes / a revisar`.
5. Fotos: les posa l'usuari a Obsidian (`![[Pasted image ...]]`). No esborrar-les ni moure-les mai.
6. Imatges que l'usuari **envia per xat** (diagrama, piràmide, esquema...): copiar el fitxer del document rebut a `Images/` del vault amb un **nom descriptiu** (ex. `Piramide Requisits.png`, sense convertir-lo en "Pasted image ..."), i incrustar-lo a la nota amb `![[Nom.png]]`. La convenció del vault és que les imatges viuen a `Images/`, i així el link funciona des de qualsevol nota.

### Unitat de treball: un resum per PDF

- Flux **poc a poc, un PDF a la vegada**: esperar a que l'usuari verifiqui que l'apunt està bé (o passi el PDF següent) abans de començar el següent. No fer T tot d'una.
- Mantenir l'estat del flux en un fitxer de progrés (a l'scratch o al vault): quins PDFs ja tenen resum, quins falten, què pendent. Així un compact de context mai fa perdre per on anàvem. Quan l'usuari passi el següent PDF **sense veredicte explícit** sobre l'anterior, això compta com a verificació: marcar l'anterior com a VERIFICAT al fitxer de progrés.
- Cada PDF de diapositives dona **un resum** (una nota). Si l'assignatura és gran, dins la subcarpeta `T<n>/`.
- A part del resum per PDF, crear **notes atòmiques** per als conceptes **difícils o molt recurrents**: una nota per concepte amb la seva descripció/explanació.
- Aquestes notes atòmiques s'han de poder **mirar de manera dinàmica amb Obsidian**: enllaçades des del resum i des del `_MOC` amb wikilinks, i resoltes per nom perquè funcionin els backlinks i les incrustacions (`![[Nota concepte]]`) — perquè quan apareguin en un altre tema es pugui veure la descripció al moment.

### Estil de les notes

- Llenguatge **clar i directe**, res de paraules de manual innecessàries.
- **Molt de callouts d'Obsidian** (`> [!note]`, `> [!warning]`, `> [!info]`, `> [!tip]`, etc.) per ressaltar conceptes clau, condicions, errors freqüents, trucs d'examen.
- **Enunciats d'examen i blocs de codi: text original, no traduït.** Exercicis de parcials i fragments de codi citats es transcriuen tal com els va escriure el professor (castellà/anglès), dins un callout `> [!quote]`; tota l'anàlisi al voltant (comentaris, pistes, índexs), en català. Traduir-los fa perdre els identificadors i les paraules exactes que es repeteixen a l'examen.
- Apunts atòmics: una nota per concepte, enllaçada des del MOC, amb wikilinks a notes del curs anterior on toqui.
- Negreta per a la paraula-clau, no per a frases senceres.
- Taules per a classificacions i exemples paral·lels. Quan les categories d'una classificació es confonen fàcilment (una pot semblar molt a una altra), la taula ha de portar **definició + pregunta discriminadora + exemple** per categoria, més un callout `> [!warning]` amb els parells que es confonen ("on es confonen els N"): una llista d'exemples sola no ensenya a distingir-los.
- **Excepció a les taules**: llistes de **principis** o llistes que el PDF presenta en bullets (ex. INVEST, tips) → en **bullets amb sub-línies**, no en taula. Demanat expressament per l'usuari.
- Resum final per tema (estil FITXA): taula de repàs que complementa els apunts, no els substitueix.
- Template d'entrada dels apunts de classe: `Templates/Apunt-Classe.md` del vault.

### Estil d'escriptura de l'usuari (informes/laboratori)

Quan l'usuari escriu informes o reports (sovint en anglès per assignatures tècniques):

- **Narrativa cronològica**: "At first we... → This was done by... → After investigating...".
- **Veu col·laborativa**: usa "we" sempre, mai "I".
- **Insercions parentètiques**: context dins la frase, no frase separada.
- **Llistes numerades + dos punts**: per a explicacions estructurades.
- **To directe però informal dins l'acadèmic**.
- **Connexions temporals com a organitzador**: "At first", "After", "As".
- **Autocrítica visible**: acknowledge mistakes obertament.
- **No sobreexplica**: diu el que cal i passa al següent.

#### Variants en català (informes de laboratori SO)

Quan l'usuari escriu informes de laboratori en català (ex. Docker, SO):

- **Connecta el nou amb allò ja vist**: referir-se a cursos anteriors per ancorar conceptes ("recordar SO1 on vam aprendre que `$` a bash significa fer servir el valor que retorna").
- **Compara amb eines del sistema**: remarcar quan una eina reutilitza comandes conegudes de Linux ("ps -a i rm són comandes que ja existeixen a Linux i que docker reutilitza").
- **Frase guia abans de l'evidència**: introdir la figura amb què farem la pasada següent ("Per tant podem començar eliminant...", "Podem veure que..."), i les imatges fan de prova.
- **Inclou captions reals** a les figures LaTeX; si l'usuari deixa "Enter Caption", omplir-lo en lloc de deixar-ho.

---

### Verificació abans de donar per acabada la nota

1. **Wikilinks i ancoratges**: `python3 <skill_dir>/scripts/verify-wikilinks.py --vault <vault> <nota.md>` (script d'aquest skill; admet vàries notes d'una vegada). Comprova que cada `[[Nota]]` cau sobre un fitxer real i que cada `[[#capçalera]]` existeix com a títol. Obsidian normalitza l'ancoratge traient-ne el formatatge inline, així que un `[[#Títol amb *cursiva*]]` trencarà si l'espaiat o els asteriscos no coincideixen.
2. **Índex de l'assignatura**: la nota hi ha d'aparèixer — una nota sense enllaç entrant és invisible a Obsidian.
3. Seccions `## Dubtes / a revisar` i `## Enllaços relacionats` presents, encara que buides.

---

## Pregunta de concepte del curs a mig sessió

Quan l'usuari demana d'entendre algo del curs en lloc de "fes-me els apunts":

1. **Primer buscar el concepte al vault** (`search_files` de contingut amb `file_glob: "*.md"`) i resoldre la resposta amb la seva pròpia nota, citant-la com `path:line`. Així el vocabulari encaixa amb el que ja té escrit i veu on viu la informació.
2. **Verificar els detalls fins contra la font autoritària** (pàgina man, RFC, documentació oficial) abans d'afirmar-los: un detall equivocat en un tema d'examen surt car. Si la cerca textual no retorna res, **canvia de mètode** (obrir directament la URL al navegador) en comptes de re-consultar amb variants de la mateixa cerca.
3. Resposta directa en català, **taula** quan hi hagi categories que es confonen, sense ple ni repassa del que ja s'ha dit.
4. Si demana "explica-m'ho millor" o diu que **no ho ha entès**: no re-explicar amb altres paraules al **mateix nivell d'abstracció** — baixar-ne un. El patró que funciona:
   1. **La regla en una frase** primer, encara que sigui incompleta ("permís efectiu = el que diu l'entrada, però com a molt el que deixa la màscara").
   2. **Una sola analogia** concreta (el sostre de despesa), sense estendre-la a més dominis.
   3. **Fer créixer l'estat des d'un punt conegut** de l'usuari, nomant el moment exacte en què es trenca: la llista de 3 entrades que ja existia → la 4a entrada fa que `ls -l` no pugui mostrar res → per això inventen la 5a (la màscara). Sense aquesta narració, la màscara sembla un concepte nou i gratuït.
   4. **Regla de 3-4 línies** numerada per a l'examen, i **tanchar amb una pregunta** perquè ell la resolgui i confirmi que ha quedat. El veredicte d'entesa ve d'aquí, no del fet que hagi deixat de queixar-se.
5. Acabar **oferint** d'afegir-ho a la nota que toqui; no editar-la sense demanar-ho.

---

## Vault Cleanup — organitzar apunts i eliminar duplicats

Treball SEMPRE dins del vault concret.

### Procediment

1. **Mapeja l'estructura abans de tocar res** — `find` de carpetes amb comptador de fitxers per directori. No moguis res fins tenir el quadre complet.
2. **Duplicats exactes per hash** (md5), no per nom: dues còpies byte-a-byte amb noms diferents no surten amb `ls`. Deduplica mantenint la còpia a la carpeta temàtica canònica.
3. **Fitxers buits (0 bytes)**: comprova abans els enllaços entrants `[[Nom]]` — si el nom no té cap enllaç entrant, esborra'l; si en té, pregunta.
4. **Carpeta amb nom duplicat / variant (accents, singular-plural)**: fusiona al nom canònic movent els fitxers primer i verificant col·lisions un a un.
5. **Backups i artefactes de treball (graphify-out.bak, __pycache__)**: elimina'ls.
6. **Verifica amb `git status --short`** després: revisa que els esborrats són exactament els previstos. Amb path names amb accents/català, fer servir `git -c core.quotepath=false`.

### Regles de l'usuari

- Cada apunt va DIRECTAMENT a la seva carpeta temàtica; mai a carpetes temporals ni a l'arrel.
- Només poden ser soltes a l'arrel d'una secció: l'índex (_MOC) i resums generals (fitxes de repàs, referències transversals).
- Scripts i eines van a una carpeta pròpia (ex.: `Oracle/`), no tirats a l'arrel.
- Si un fitxer té contingut semblant però no idèntic a un altre, NO fusionar automàticament: mostrar ambdós coses i preguntar.

### Pitfalls

- **Obsidian resol wiki-links pel NOM de fitxer, no per ruta**: abans d'esborrar/moure, grep de `[[Nom]]` per detectar enllaços entrants.
- **Comprova col·lisions de nom a la carpeta DESTÍ abans de `mv`** — un `mv` sobre un fitxer existent el sobreescriu sense avisar.
- **Si un script referencia una carpeta moguda**, haurà de canviar el relative depth — prova'l amb dry-run després.
- **Fitxers amb el mateix contingut però noms matisats**: dedup per md5 primer i després per grup de nom.
- **No facis neteja a sac si l'usuari no hi és**: segueix la regla de preguntar quan el contingut no és idèntic o la destinació no és clara.
