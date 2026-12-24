---
id: Resum-Politiques-Branching
aliases: [Branching policies, Polítiques de branching]
tags:
  - assignatura/ES
  - tipus/teoria
---

# Resum: Polítiques de branching

| Política | ✅ Avantatges | ❌ Inconvenients | Quan usar-la |
|---|---|---|---|
| **GitFlow** (`develop`, `feature/*`, `release/*`, `hotfix/*`) | Estructura per a **releases planificades** i versions múltiples; hotfix aïllat | **Branques llargues** → merges complexos; lent per a CI | Releases setmanals/versionades, equips grans |
| **GitHub Flow** (`main` + branques d'1–2 dies amb PR) | **Simple**; PR + checks; `main` sempre desplegable | Exigeix **disciplina** i `main` sempre verd; poc per a versions múltiples | Equip petit/mitjà, desplegament continu |
| **Trunk-based** (tothom a `main` diverses vegades al dia, amb flags) | Integració **molt freqüent**; merges petits; **feedback màxim** | Necessita **tests forts**, **feature flags** i disciplina | CI madur, desplegament continu |

> **Tria ReservaBCN (4 persones):** **GitHub Flow** per començar; **trunk-based** quan hi hagi tests i flags madurs.

> **Criteris:** mida de l'equip · freqüència de release · maduresa dels tests · tolerància al risc.

## Per què falla GitFlow (i què és «flag debt»)

> [!note] **GitFlow no és dolent per si mateix.** El problema és la **durada** de les branques: GitFlow amb branques de poques hores i healthy branch funciona. El que és anti-CI és **feature branching amb branques de setmanes**.

- **Causa d'arrel:** les **branques viuen massa** (2-3 setmanes) → s'integra **tard** → **conflictes** i releases que no s'estabilitzen.
- **Ordre de recomanació:** primer **GitHub Flow** (simple, `main` + PRs curts); **trunk-based** només quan els **tests i els flags ja són madurs** — trunk-based és **més exigent**, no és el primer pas.
- **Feature flags:** **no formen part de GitFlow**. Són una tècnica de **desplegament** que s'usa quan s'integra sovint (CI/trunk-based): allà no hi ha branca on amagar la feina a mitges, i per això s'amaga amb un **flag apagat**. A GitFlow/feature branching s'amaga a la **branca** i **no cal cap flag**.
- **Feature flag / branca òrfena:** una feature amagada darrere un **flag** o una branca **sense amo ni ID** de story. Ningú recorda què fa ni si es pot esborrar → **flag debt**. Cal **owner + data de caducitat** i esborrar el flag quan la feature arriba al 100%.
- **Traçabilitat:** cada branca/flag ha de penjar d'una **story amb ID**; si no en penja, no se sap què fa → no es pot netejar amb seguretat.

> [!warning] «A `develop` només hi va el que ja funciona» **no** és CI: CI integra **feina parcial** a la mainline, amagada amb **flags**. La mainline sempre verda es diu **healthy branch** (build + tests a cada commit).

## Com es fa una US amb trunk-based (resum)

US: «Vull enviar diners a un amic».

1. **Refinar** → acceptance criteria.
2. **Trossejar** en slices petits (BD, API, UI, validacions...).
3. **Cada slice** = branca de poques hores → PR → CI → **merge a `main`**.
4. Cada merge es desplega **amb el flag APAGAT**.
5. Quan tots els slices són a `main`, **encens el flag**: interns → 5% → 100%.
6. Si falla: **apagues el flag** o reverteixes.

| Feature branching | Trunk-based |
|---|---|
| Branca de **2 setmanes** | Branques de **poques hores** |
| **1 merge gran** al final | **Molts merges petits** cada dia |
| Feature amagada a la **branca** | Feature amagada amb **flag** |

> **Clau:** no acabes la US amb un merge gegant, sinó amb **molts merges petits** i un **flag** que s'encén al final.

---

[[Branching i mainline]] · [[Preparació Activitat CI-CD]] · [[Resum-CI-CD]] · [[_Index_ES]]
