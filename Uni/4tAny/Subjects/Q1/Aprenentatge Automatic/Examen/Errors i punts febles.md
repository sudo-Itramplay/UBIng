---
data: 2026-12-29
assignatura: AA
tags:
  - tipus/parcial
  - assignatura/AA
---

# Errors i punts febles

Registre cronològic dels errors comesos als mini-quizzes i dels conceptes que cal repassar.

---

## Dia 1 — 2026-12-29 (ML1 + ML2)

### Mini-quiz

- [x] **Regressió vs classificació** (Q1) — ✅ Correcte: target continu, no categories.
- [ ] **Mètrica per a regressió** (Q1) — ❌ No contestat / no clar: RMSE i MAE. → repassar [[Mètriques]] i ML2 D14.
- [x] **Correlació 0 ≠ independència** (Q2) — ✅ Correcte. Matís: Spearman capta relacions monòtones (no només lineals).
- [x] **Per què no mirar el test** (Q3) — ✅ Correcte: evitar sobreescollir hiperparàmetres i sobreestimar el rendiment.
- [ ] **Min-Max vs Z-score** (Q4) — ❌ **No ho sabia**. → repassar preprocessament (D36-37).
- [ ] **No Free Lunch** (Q5) — 🟡 Matís: no vol dir que tota elecció valgui igual; el rendiment depèn de les assumpcions i les dades. → [[No Free Lunch]].
- [x] **Overfitting amb train=0,01 i test=0,45** (Q6) — ✅ Correcte. Cal repassar les estratègies per arreglar-lo → [[Estratègies per evitar l'overfitting]].

### Blocs que fallen

- [ ] **Preprocessament (ML2 D34-39)** — 🟡 Fluix. Repassar: neteja, escalat (min-max, z-score, clipping, log), discretització (width vs quantils), codificació (ordinal, one-hot, embeddings), reducció.
- [ ] **Mètriques (regressió i classificació)** — 🟡 No clares. Repassar: MAE, MSE, RMSE, R², RSE; accuracy, precision, recall, specificity, F1, ROC/AUC.
- [ ] **Estratègies anti-overfitting** — ⚠️ **Prioritat alta**. Veure nota dedicada.

---

## Temes a repassar (resum per a futures consultes)

| Tema | Tipus de problema | Estat |
|---|---|---|
| Escalat de dades (min-max vs z-score vs clipping vs log) | Concepte + quan usar | Pendent |
| Bucketing (ample igual vs quantils) | Concepte | Pendent |
| Codificació categòrica (ordinal vs one-hot vs embeddings) | Concepte | Pendent |
| Mètriques de regressió (MAE, RMSE, R², RSE) | Fórmula + interpretació | Pendent — guia creada a [[Mètriques]] |
| Mètriques de classificació (matriu confusió, F1, AUC) | Fórmula + interpretació | Pendent — guia creada a [[Mètriques]] |
| ROC/AUC i lectura de matriu de confusió | Gràfic Mermaid + interpretació | Pendent — a [[Mètriques]] |
| No Free Lunch | Concepte curt | Matís fet |
| Estratègies per evitar overfitting | Llistat + per model | **Prioritari** |

---

## Enllaços
- [[Examen AA — Registre]]
- [[ML2 — Fonaments — Fitxa ràpida]]
- [[_Index_AA]]
