---
assignatura: PIS
tags:
  - tipus/teoria
  - assignatura/PIS
---

# Reactiva

- Codi Síncron
  - S'executi abans que el asíncron
    - Si s'executa dsps no en depen
- Codí asíncron
  - La seva execució depen d'un esdevenimnet extern
  - No és immediat
  - no bloqueja la app
- RxJava permet  treballar amb — fluxos de dades de manera reactiva (rebo dada i faig cosa) i declarativa (el programa com una seqüència de passos, sense les branques dels escoltadors).
- Propietats reactiva
  - Les dades que estiguin fetes amb reactiva són mutables en el temps, i permeten ser alterats
  - Fem declaracions implicites mitjançant el Observer
- **Q:** Els observers ==No poden retornar== Observables de variables primitives
  - Els observers han de treballar amb les versions Boxed de les dades primitives
## Mètodes
  ### Bàsics
    #### create
      - Crea l'emisor del observable
      - El que interactua amb db
      - void Observable<X> methodReturningObservable(...) {
return Observable.create(emitter -> {...}); 
    //Emitter es crea i defineix aquí, si en comptes d'emiter volem             posar e, se puede
}
    #### just
      - Operador de creació d'observable
      - En comptes de fer un cast, fes just() per retornar l'observable
      - X x = new X(...);
Observable.just(x); // Observable<X>
    #### error
      - creació d'observable d'error
      - equivalent a que create faci l'emissió
    ### just i error per a mètodes
      - public Observable<Boolean> execute(
ClientId clientId, String enteredPassword
) {
return usernameNotEmpty(clientId) // Observable<Boolean>
.concatMap(__ -> passwordNotEmpty(enteredPassword) ) 
,//→ Observable<Boolean>
.concatMap(__ -> clientRepository.getClientById(clientId))
,→ // Observable<Client>
.concatMap(client ->
passwordMatch(client.getPassword(), enteredPassword)
) // Observable<Boolean>
...
}
      - public Observable<Boolean> userNotEmpty(String username) {
if (username.isEmpty())
return Observable.error(new Throwable("Username is
,→ empty"));
else
return Observable.just(true);
}
    #### Defer
      - Per fer ifs síncrons amb mètodes asíncrons
      - S'esperarà a rebre el que toqui abans d'executar-se
      - public Observable<Boolean> passwordsMatch(String
,→ clientPassword, String enteredPassword) {
return Observable.defer(() -> {
if (clientPassword.equals(enteredPassword))
return Observable.just(true);
else
return Observable.error(new Throwable("Passwords do not
,→ match"));
}
});
}
  ### Recepció
    - **Q:** suscribe
      - Permet rebre les dades (‒>execute
      - methodReturningObservable(...) // Observable<X>
.subscribe(
    x -> process(x), // onNext
    throwable -> handleError(throwable), // onError:
     -> doOnComplete() // onComplete
);

suscribe(proces, throw, complete) //Super escurçat
    #### onErrorReturn
      - Permet llençar excepcions, o gestionar-les, en cas d'error.
      - Permet fer una última emissió "fallback"
      - methodReturningObservable(...) 
// Observable<X>
.onErrorReturn(throwable -> {});
 // Observable<X>
    #### onErrorResumeNext
      - Permet retornar un observable amb el que recuperar-nos del error
      - Ex. Perdem connexió un moment i volem seguir amb la recepció
      - methodReturningObservable(...) // Observable<X>
.onErrorResumeNext(
throwable -> methodReturningAnotherObservable(...)
); //Observable<x>
  ### Transformadors(Ho fa el que "rep" de db)
    #### concatMap
      - Retorna objectes de classes diferent a la rebuda
      - public Observable<Stock> execute(ClientId clientId) {
return 
clientRepo.getById(clientId) // Observable<Client>
          .concatMap(
                client -> stockRepo.getById(client.getLargestStockId())
            ); // Observable<Stock>
}
//Rebem Client->Stock
    #### map
      - Retorna derivats de la classe que rebem
      - public Observable<StockPrice> execute(ClientId clientId) {
return clientRepo.getById(clientId) // Observable<Client>
                 .concatMap(
                    client -> stockRepo.getById(client.getLargestStockId())
                ) // Observable<Stock>
                 .map(stock -> stock.getPrice());
                 // Observable<StockPrice>
}

//Rebem Stock->StockId
    #### zipWith
      - Permet rebre tuples d'observables per unir dues rebudes i enviarles com una
      - methodReturningObservable(...) // Observable<X>
        .zipWith(
            methodReturningAnotherObservable(...), 
                ); 
                // ->(x,y).apliquemMetodePels2() //Retorna Observable<Z>
