---
id: T09
title: Estudo - abordagens por problema
status: todo
wave: 4
branch: task/T09-approaches-study
depends_on: [T04, T05, T06]
adrs: ["[[ADR-0005 Versioned data products for popis and lubu]]"]
feature:
report: "[[Estudo 3 - Que abordagens vencem]]"
product: "[[approaches]]"
tags: [task]
---

# T09 Estudo - abordagens por problema

## Goal

Para cada problema com ACs suficientes, descobrir **que abordagens
aparecem** e qual se sobressai por faixa de rating e por velocidade. O
resultado é publicado com os ids da taxonomia do lubu
(`lubu/data/taxonomy.yaml`), para virar tópicos de estudo e relatórios
lá.

## Decisões abertas (resolver com o dono antes do spec)

Esta task precisa de uma proposta curta em `docs/proposals/` antes do
spec.

1. **Traços estáticos.** Quais traços contam como evidência de cada
   abordagem? Por exemplo: uma struct com `find` e `unite` indica DSU; um
   laço `while (l < r)` com `mid` indica busca binária; `priority_queue`
   com `dist` indica Dijkstra.
2. **Agente.** Quanto custa rotular por agente uma amostra de cada grupo,
   e com que modelo? Usar o runner do lubu (`claude -p`/`agy -p`) ou um
   próprio?
3. **Validação.** Quantos rótulos o dono confere à mão para medir a
   precisão?
4. **Taxonomia.** Ler `lubu/data/taxonomy.yaml` de uma cópia versionada
   aqui ou do caminho do repositório do lubu?

## Spec

Rascunho, a fechar depois das decisões.

- **AC-1** — Extração de traços estáticos por solução, testada com
  soluções escritas para o teste.
- **AC-2** — Agrupamento das soluções de cada problema pelos traços,
  determinístico com seed.
- **AC-3** — Rótulos por agente numa amostra, com o JSON validado e
  guardado com o modelo, a versão do prompt e a data.
- **AC-4** — Produto `products/approaches/v1/` com, para cada problema, as
  abordagens (ids da taxonomia), a fração por faixa de autor e o tempo
  mediano.
- **AC-5** — O relatório *Estudo 3 - Que abordagens vencem*.

## Out of scope

- Classificar todo o corpus por agente: inviável em custo.

## Files owned

- `src/bonaparte/studies/approaches/`, `tests/studies/approaches/`
- `products/approaches/`, `docs/architecture/products/approaches.md`
- `notebooks/30_abordagens.py`, `docs/reports/Estudo 3 - Que abordagens vencem.md`

## Notas para o batch

- **Tamanho:** L.
- **Bloquear se:** as decisões abertas não estiverem resolvidas. Esta task
  não entra em batch antes da proposta.

## Log
