---
id: Resum-Estrategies-Desplegament
aliases: [Deployment Strategies, Estratègies de desplegament]
tags:
  - assignatura/ES
  - tipus/teoria
---

# Resum: Estratègies de desplegament

> Quatre estratègies, i cadascuna respon una **pregunta diferent**. No són alternatives excloents: es poden combinar.

## 1. Taula resum

| Estratègia | Idea en 1 frase | Què canvia | Pregunta que respon | Rollback | Analogia |
|---|---|---|---|---|---|
| **Blue/green** | Dos entorns idèntics; canvies el tràfic d'un a l'altre | **L'entorn sencer** | Com canvio de versió sense aturar el servei? | **Instantani**: tornes el tràfic | Dues aules: prepares la nova i hi mous tots els alumnes |
| **Canary** | La versió nova rep un **% petit** d'usuaris; si va bé, amplies | **% d'usuaris/tràfic** | Com limito l'impacte si falla? | **Atures el rollout** | Provar el plat nou amb pocs clients |
| **A/B testing** | Dues versions conviuen per **comparar** quina funciona millor | **La versió que veu cada grup** | Quina versió converteix més? | No aplica: tries la guanyadora | Dues portades de botiga per veure quina atrau més |
| **Feature flags** | Actives/desactives una funcionalitat **en runtime** | **L'interruptor d'una feature** | Com amago/encenc una feature sense redeploy? | **Desactives el flag** | L'interruptor de la llum |

> **Mnemònic:** **Blue/green = entorns · Canary = usuaris · A/B = versions · Flags = interruptor.**

---

## 2. Blue/green

Tens **dos entorns idèntics** de producció:

- **Blue**: la versió que està live.
- **Green**: la versió nova, preparada però sense tràfic.

```
                 ┌──────────────┐
   usuaris ────► │ Router / LB  │
                 └──────┬───────┘
                        │ 100%
                 ┌──────▼───────┐        ┌──────────────┐
                 │   BLUE v1    │        │  GREEN v2    │
                 │   (live)     │        │  (idle)      │
                 └──────────────┘        └──────────────┘
```

1. Desplegues la v2 a **green** (sense tràfic).
2. La proves allà.
3. Canvies el router perquè el **100%** vagi a green.
4. Si falla, tornes el tràfic a **blue** → **rollback en segons**.

- ✅ Zero downtime i rollback instantani.
- ❌ Necessites **el doble d'infraestructura**.
- ⚠️ Si blue i green comparteixen BD i canvia l'esquema, una de les dues pot trencar.

---

## 3. Canary

La versió nova rep un **subconjunt petit** d'usuaris o de tràfic (per exemple, el **5%**).

```
                 ┌── 95% ──► v1 (estable)
   usuaris ──────┤
                 └──  5% ──► v2 (canari)
```

1. La v2 rep només el **5%**.
2. Mires **mètriques tècniques**: errors, latència, crashes.
3. Si va bé: **5% → 25% → 50% → 100%**.
4. Si va malament: **atures el rollout** i tornes a la v1 per a aquell subconjunt.

- ✅ El risc afecta **pocs usuaris**.
- ❌ Necessites **routing per percentatge** i **monitoratge**.
- 💡 Ve de les mines: el canari detecta el gas abans que els miners.

---

## 4. A/B testing

Dues versions conviuen **a propòsit** per comparar quina funciona millor en una **mètrica de negoci**.

```
                 ┌── 50% ──► A (versió antiga)
   usuaris ──────┤
                 └── 50% ──► B (versió nova)
```

- Es mesuren **conversions, reserves, clics, ingressos**...
- Cal **mostra suficient** i significació estadística.
- Al final es **tria la guanyadora**; l'altra es retira.
- ✅ Decisions basades en dades.
- ❌ No serveix per desplegar de forma segura; és per **decidir**.

---

## 5. Feature flags

La funcionalitat **ja és al codi desplegat**, però està **apagada** darrere un interruptor.

```
codi desplegat ──► [ FLAG ON/OFF ] ──► feature visible / no visible
```

- S'activa per a **alguns usuaris o tots**, **sense redeploy**.
- ✅ Perfecte per a features a mitges o per fer **progressive delivery**.
- ❌ Cal netejar els flags quan ja no calen.

---

## 6. Canary vs A/B (el dubte)

El **mecanisme** és semblant (redirigir un subconjunt), però **l'objectiu** i **les mètriques** són diferents:

| | **Canary** | **A/B testing** |
|---|---|---|
| **Objectiu** | Desplegar **sense risc** | **Decidir** quina versió és millor |
| **Pregunta** | «Trenca res?» | «Quina converteix més?» |
| **Mètriques** | **Tècniques**: errors, latència | **De negoci**: conversions, reserves |
| **Variants** | **Nova vs vella** | **Dues o més variants** dissenyades |
| **Assignació** | **% de tràfic** (pot variar) | **Usuari fix** (*sticky*) |
| **Durada** | Curta (fins confiança) | Llarga (fins significació) |
| **Final** | La nova substitueix la vella al 100% | Tries la guanyadora |

> **Canary** = «és segur?» · **A/B** = «és millor?»

---

## 7. No confondre

- **Blue/green vs Canary**: blue/green és **tot o res** (canvies d'entorn); canary és **gradual** (pocs usuaris primer).
- **Canary vs A/B**: canary mira **errors**; A/B mira **conversions**.
- **Feature flags no és desplegament**: és un **interruptor**; el codi ja és a producció.
- **Blue/green i canary** tenen el mateix problema amb la **BD**: dues versions conviuen i l'esquema ha de ser compatible.

---

## 8. El problema de la BD

Tant blue/green com canary fan conviure **dues versions** alhora, i sovint **comparteixen la mateixa base de dades**:

- Si la v2 **canvia el nom d'una columna**, la v1 encara espera l'antic i la v2 el nou → **una de les dues trenca**.
- Solució: **migració compatible cap enrere** (*expand/contract*):
  1. Afegeixes la columna nova.
  2. Escrius/llegeixes a les dues.
  3. Migres les dades.
  4. Elimines l'antiga quan ja ningú la fa servir.

---

## 9. Exemple ReservaBCN (exercici 2.4)

| Necessitat | Estratègia |
|---|---|
| Publicar la v2.0 sense aturar el servei i poder tornar enrere en segons | **Blue/green** |
| Provar el nou proveïdor de pagaments amb el **5% dels restaurants** | **Canary** |
| Saber si la **pantalla nova** en completa més que l'antiga | **A/B** |
| Activar **Bizum només als 3 restaurants pilot**, sense desplegar res | **Feature flags** |

---

## 10. Frases d'examen

- **Blue/green** = dos **entorns**, un live.
- **Canary** = **subconjunt d'usuaris**, rollout gradual.
- **A/B** = **dues versions** per mesurar reacció del mercat.
- **Flags** = **switch runtime**, sense redeploy.
- **Canary** pregunta *«trenca?»*; **A/B** pregunta *«quina és millor?»*.
- **Blue/green i canary** necessiten **migracions de BD compatibles**.

> [!note] Extra (fora del temari)
> Si sents **rolling deployment**, és una altra estratègia: es van substituint instàncies **una a una** fins a completar el desplegament. No surt al temari, però no la confonguis amb blue/green (que canvia d'entorn sencer).

---

[[05-CI_CD]] · [[Estratègies de desplegament]] · [[CD]] · [[Resum-CI-CD]] · [[_Index_ES]]
