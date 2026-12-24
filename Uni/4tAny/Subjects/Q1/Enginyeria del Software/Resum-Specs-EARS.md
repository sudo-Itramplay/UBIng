---
id: Resum-Specs-EARS
aliases: [Resum Specs, EARS, De story a spec]
tags:
  - assignatura/ES
  - tipus/teoria
---

# EARS — apunt curt

**Idea:** un requisit = **una frase**, amb **SHALL**, i una paraula clau al davant que diu **quan** s'aplica.

| Paraula | Patró | Exemple |
|---|---|---|
| *(cap)* | **Ubiquitous** | The API SHALL log every cancellation. |
| **WHEN** (quan) | **Event-driven** | WHEN a diner cancels, the API SHALL set status = CANCELLED. |
| **IF** (si → error) | **Unwanted behaviour** | IF the start is less than 2 h away, THEN the API SHALL return 409. |
| **WHILE** (mentre) | **State-driven** | WHILE a reservation is CANCELLED, the API SHALL reject any change. |
| **WHERE** (si està activat) | **Optional feature** | WHERE waiting lists are enabled, the API SHALL offer the table. |

**3 regles:** verb **SHALL** · **1 comportament per requisit** (cada error, el seu) · prohibides les paraules vagues (*ràpid, fàcil, intuïtiu*).

**Checklist:** Unambiguous · Testable · Complete · Consistent · Scoped (*diu què NO es fa*) · Traceable (ID + test).

**Exemple:** `REQ-01 WHEN … DELETE /reservations/{id} … SHALL set status=CANCELLED` · `REQ-02 IF < 2 h, THEN SHALL return 409` · **Out of scope:** refunds · **Verify:** `pytest tests/test_cancel.py`.

> [!tip] Trampa: **WHEN** = esdeveniment normal · **IF** = error · **permisos** → IF … THEN 403.

---

[[09-UserStoriesSpecs]] · [[resums/_Index_ES|Índex resums]] · [[Registre-Examen]]
