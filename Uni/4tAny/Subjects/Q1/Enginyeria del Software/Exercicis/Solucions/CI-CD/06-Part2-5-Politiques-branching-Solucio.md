---
id: SOL-06-Part2-5-Politiques-branching
aliases: [Solució — 2.5 — Tres polítiques de branching]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — 2.5 — Tres polítiques de branching

> [!info] Solució de [[06-Part2-5-Politiques-branching]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

| Política | Avantatge | Inconvenient |
|---|---|---|
| **A. GitFlow** | Estructura granular per a **releases planificades** i versions mantingudes; els hotfix queden aïllats. | Moltes **branques llargues** → merges complexos i lents; poc compatible amb CI. |
| **B. GitHub Flow** | **Simple**: branca curta → PR → checks → merge a `main`; fàcil de revisar. | Exigeix que `main` **sempre sigui desplegable**; poc control de versions múltiples. |
| **C. Trunk-based** | Integració **molt freqüent** (< 1 dia): merges petits i **feedback màxim**. | Necessita **tests forts**, **feature flags** i disciplina estricta. |

**Tria per a ReservaBCN (equip de 4, desplegament continu):** **GitHub Flow** és el més raonable per començar: simple, amb PR i checks, i `main` sempre desplegable. **Trunk-based** seria l'ideal si l'equip tingués CI madur i feature flags; **GitFlow** sobra per a un equip petit amb releases contínues.

> [!tip] No hi ha una única resposta correcta: el que compta és **justificar amb criteris** (mida de l'equip, freqüència de release, maduresa dels tests, tolerància al risc).

---

[[06-Part2-5-Politiques-branching]] · [[Exercicis/_Index|Índex d'exercicis]]
