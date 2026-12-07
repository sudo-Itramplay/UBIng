---
assignatura: PIS
tags:
  - tipus/parcial
  - assignatura/PIS
---

# ESTUDI FINAL - REACTIVE

#### Programació Reactiva amb RxJava
- ¿Quin és el problema principal que intenta resoldre la programació reactiva en el context de l'asincronia? — La programació reactiva busca resoldre el problema de la complexitat que sorgeix amb el maneig de l'asincronia, especialment quan hi ha múltiples escoltadors i crides niuades a callbacks, que dificulten la comprensió i mantenibilitat del codi.
- ¿En què es basa l'enfocament de la programació reactiva? — = L'enfocament es basa en l'ús d'observables per encapsular operacions asíncrones. Quan es produeix un esdeveniment, l'observable emet una notificació. Aquesta notificació arriba als components subscriptors (observadors). Els observadors es registren a l'observable per rebre i processar les emissions. Durant la transmissió, es poden aplicar transformacions encadenades.
- ¿Què és un Observable en RxJava? — Un Observable és una font de dades o esdeveniments que pot emetre ítems de manera asíncrona. Pensa-hi com un flux d'informació al qual et pots subscriure per rebre les seves emissions al llarg del temps. Quan un Observable emet un valor, aquest es propaga als seus suscriptors.
- ¿Què és un Observer (o Subscriber) en RxJava? — Un Observer és el component que consumeix les emissions d'un Observable. S'hi subscriu per rebre les notificacions quan l'Observable emet un element, un error o completa el flux.
- ¿Quines són les tres notificacions que pot rebre un Observer? — = onNext(T value): Es crida cada vegada que l'Observable emet un nou valor. onError(Throwable error): Es crida si l'Observable troba un error i no pot continuar emetent. onComplete(): Es crida quan l'Observable ha acabat d'emetre tots els seus valors i no n'emetrà més.
- ¿Quina és la funció de l'operador map en RxJava? — L'operador map transforma cada element emès per un Observable aplicant una funció a cadascun d'ells i retorna un nou Observable amb els elements transformats. És útil per canviar el tipus de dades o el format dels elements que passen pel flux. Exemple: Si tens un Observable<Integer> i vols obtenir un Observable<String> on cada enter sigui la seva representació en text, utilitzaries map.
- ¿Quina és la diferència entre la programació síncrona i asíncrona mostrada en l'exemple AddToCartUseCase? — La versió síncrona realitza les operacions (clientRepo.getById, productRepo.getById) de manera bloquejant, és a dir, el fil d'execució espera que cada operació finalitzi abans de continuar. La versió asíncrona (amb escoltadors o RxJava) permet que aquestes operacions s'executin en segon pla sense bloquejar el fil principal, responent mitjançant callbacks o emissions reactives quan el resultat està disponible. El problema de la versió síncrona és que els repositoris en una aplicació real solen ser asíncrons.
- ¿Per què no podem utilitzar la implementació síncrona d'un UseCase si els repositoris són asíncrons? — No es pot utilitzar una implementació síncrona d'un UseCase (AddToCartUseCase de la diapositiva 2 del PDF "Asincronia i Programacio Reactiva") si els repositoris (ClientRepository, ProductRepository) són asíncrons perquè les crides getById d'aquests repositoris retornaran void o el resultat a través d'un callback en el futur, no de forma immediata. Això faria que el codi síncron intentés operar amb un valor no existent o null, provocant errors.
- ¿Quina és la principal avantatge d'utilitzar RxJava per gestionar operacions asíncrones en comparació amb els callbacks niuats? — La principal avantatge és la millora de la llegibilitat i mantenibilitat del codi. RxJava permet gestionar els fluxos de dades de manera més declarativa i encadenada, evitant el que es coneix com a "callback hell" o "pyramid of doom", on múltiples callbacks niuats fan que el codi sigui difícil de seguir i depurar.
- ¿Com es transforma un Observable<Client> en un Observable<Boolean> en el context de verificar l'existència d'un client? — Per transformar un Observable<Client> en un Observable<Boolean> que indiqui si el client existeix, s'utilitza l'operador map. Si el client emès per l'Observable no és null, es retorna true; altrament, es retorna false. Observable<Client> .map(client -> client != null); // Retorna Observable<Boolean>
- ¿Què fa l'operador concatMap en RxJava? — L'operador concatMap és similar a flatMap, però manté l'ordre de les emissions. Per a cada element emès per l'Observable font, concatMap el transforma en un nou Observable i concatena les emissions d'aquests Observables resultants seqüencialment. És a dir, espera que l'Observable generat per l'element anterior es completi abans de subscriure's i emetre els elements del següent Observable.
- Considera el següent codi:
  - public Observable<Boolean> execute(
    ClientId clientId, String enteredPassword
) {
    return usernameNotEmpty(clientId) // Observable<Boolean>
        .concatMap(__ -> passwordNotEmpty(enteredPassword)) // Observable<Boolean>
        .concatMap(__ -> clientRepository.getClientById(clientId)) // Observable<Client>
        .concatMap(client ->
            passwordMatch(client.getPassword(), enteredPassword)
        ); // Observable<Boolean>
}
    - **Q:** Per què s'utilitza concatMap en lloc de map o flatMap en la implementació de execute per verificar un login? — S'utilitza concatMap per garantir que les operacions s'executin en un ordre seqüencial i que cada pas depengui del resultat de l'anterior.
      1. usernameNotEmpty(clientId): Primer es verifica que el nom d'usuari no estigui buit.
      2. passwordNotEmpty(enteredPassword): Després, i només si l'anterior ha tingut èxit, es verifica que la contrasenya no estigui buida.
      3. clientRepository.getClientById(clientId): A continuació, i només si les dues verificacions anteriors han passat, es busca el client al repositori.
      4. passwordMatch(...): Finalment, i només quan s'ha obtingut el client, es verifica si la contrasenya coincideix.
    - Si s'utilitzés flatMap, les emissions podrien intercalar-se o executar-se en paral·lel, la qual cosa no seria desitjable per a un flux de lògica de negoci com aquest, on cada pas és una precondició per al següent. map tampoc serviria perquè map transformaria el valor, però no podria retornar un nou Observable de manera asíncrona com concatMap o flatMap.
- public Observable<Boolean> passwordsMatch(String clientPassword, String enteredPassword) {
    return Observable.defer(() -> {
        if (clientPassword.equals(enteredPassword))
            return Observable.just(true);
        else
            return Observable.error(new Throwable("Passwords do not match"));
    });
}
  - ¿Què fa l'operador defer en RxJava i per què és important en el context de l'exemple passwordsMatch? — L'operador defer permet embolcallar codi síncron de manera que no s'executi quan es defineix la cadena de l'Observable, sinó quan es produeixen emissions (és a dir, quan un Observer s'hi subscriu). En l'exemple passwordsMatch, sense defer, la comparació de contrasenyes (clientPassword.equals(enteredPassword)) s'executaria immediatament quan es construeix l'Observable, abans que clientPassword hagués estat obtingut de manera asíncrona del repositori. defer assegura que la lògica interna només s'executi just abans que l'Observable comenci a emetre, garantint que les dades necessàries ja estiguin disponibles.
- ¿Per què s'inicialitza CheckIfClientExistsUseCase i s'injecta clientRepository al seu constructor a l'AppContainer? — S'inicialitza CheckIfClientExistsUseCase a l'AppContainer i s'injecta clientRepository al seu constructor seguint el ==patró d'Injecció de Dependències==. Això permet que el UseCase tingui accés al repositori necessari per realitzar la seva lògica (comprovar si un client existeix) sense crear la dependència directament, ==facilitant les proves (mocking) i la modularitat del codi==.
- ¿Com es fa ús de CheckIfClientExistsUseCase dins de SignUpUseCaseImpl segons la pràctica? — Dins de SignUpUseCaseImpl, es modifica el mètode execute per substituir un Observable.fromCallable(...) per la invocació del mètode execute del CheckIfClientExistsUseCase. A continuació, s'afegeix una instrucció map per transformar el booleà que emet CheckIfClientExistsUseCase en un Client (si el client existeix) o un error (si no existeix), per tal de continuar amb la lògica de registre d'usuari.
