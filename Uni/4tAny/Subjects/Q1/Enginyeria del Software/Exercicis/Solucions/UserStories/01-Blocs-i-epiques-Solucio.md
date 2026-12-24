---
id: SOL-01-Blocs-i-epiques
aliases: [Solució — User Stories — Blocs, històries i èpiques]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — User Stories — Blocs, històries i èpiques

> [!info] Solució de [[01-Blocs-i-epiques]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

### 1. Mapa
- **P3** refina **EP-11 Insígnies i recompenses** i **EP-15 Administració**.
- El bloc **Social** és **P5**: US-13, US-15, US-16.
- Cada persona té històries del seu bloc i, a més, refina èpiques que poden tocar el seu àmbit (P2 Estalvi refina EP-12 Reptes; P3 refina EP-11/EP-15; P5 refina EP-09/EP-13; P6 refina EP-06).

### 2. Exemple de dues user stories (EP-12 Reptes i ratxes)
- *As a **user**, I want **to see a weekly streak of my savings**, so that **I stay motivated to save every week**.*
  - **AC**: es mostra el nombre de setmanes consecutives; si falla una setmana, el comptador torna a 0; el càlcul és correcte per a canvis de zona horària.
- *As a **user**, I want **to earn a badge when I reach a savings streak**, so that **I feel rewarded for my consistency**.*
  - **AC**: el badge s'atorga exactament una vegada; es veu al perfil; no es duplica si recarregues la pàgina.

### 3. Dependències (exemples)
- US-15 (sol·licitar diners) depèn de US-13 (cercar usuari) i del perfil/saldo.
- US-14 (enviar diners) depèn de US-12 (IBAN) i del saldo.
- US-23/US-24 (XP/nivells) depenen de les accions que donen XP (estalvi, moviments...).
- US-21 (aportació periòdica) depèn de la guardiola (US-17) i del compte (US-12).

### 4. INVEST
- Si una story barreja **registre + verificació + login**, no és **Small** → dividir-la.
- Si no pots escriure **acceptance criteria**, no és **Testable** → reescriure o fer recerca.
- Si depèn d'una altra story per tenir valor, no és **Independent** → repensar el tall.

---

[[01-Blocs-i-epiques]] · [[Exercicis/_Index|Índex d'exercicis]]
