---
id: SOL-10-Part5-Pipeline-GitHub-Actions
aliases: [Solució — Part 5 — Dissenya el pipeline (per a casa)]
tags:
  - assignatura/ES
  - tipus/practica
---

# Solució — Part 5 — Dissenya el pipeline (per a casa)

> [!info] Solució de [[10-Part5-Pipeline-GitHub-Actions]]
> Basada en les **notes i els PDFs del curs**. On hi ha diverses respostes vàlides, està indicat; no és una opinió personal.

### 1. Pipeline (5–6 passos)

1. **Push / PR** → es dispara el workflow.
2. **Checkout** del codi.
3. **Lint** (estil i errors estàtics).
4. **Build** + **tests** (unitaris, integració, estàtics, rendiment) — si un step falla, el job s'atura i **no** continua.
5. **Artefacte versionat**: imatge Docker amb tag **`github.sha`** (immutable → rollback trivial).
6. **Staging** (provar l'artefacte en un entorn realista) → **producció** (amb aprovació si és Delivery).

### 2. Workflow (esquelet)

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]

jobs:
  build-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Lint
        run: npm run lint
      - name: Build
        run: npm run build
      - name: Tests
        run: npm test
      - name: Artefacte versionat
        run: docker build -t ghcr.io/org/app:${{ github.sha }} .

  deploy:
    needs: build-test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy a producció
        run: echo "desplegar l'artefacte versionat"
```

> [!tip] Claus: `on` = events · `jobs` = tasques en runners · `steps` = passos dins un job · `needs` = seqüència · `github.sha` = versió immutable.

---

[[10-Part5-Pipeline-GitHub-Actions]] · [[Exercicis/_Index|Índex d'exercicis]]
