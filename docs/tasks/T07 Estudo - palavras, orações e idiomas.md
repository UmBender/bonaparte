---
id: T07
title: Estudo - palavras, orações e idiomas
status: todo
wave: 3
branch: task/T07-idioms-study
depends_on: [T04, T05, T06]
adrs: ["[[ADR-0003 Third-party code and handles - what may be published]]", "[[ADR-0005 Versioned data products for popis and lubu]]"]
feature:
report: "[[Estudo 1 - O que se digita em CP]]"
product: "[[typing-idioms]]"
tags: [task]
---

# T07 Estudo - palavras, orações e idiomas

## Goal

Medir o que se **digita de verdade** em programação competitiva: palavras,
linhas normalizadas ("orações") e idiomas curtos. A medida é por faixa de
rating do autor e do problema, e conta só a parte digitada na prova,
sem o prelúdio (T05). O estudo publica o produto `typing-idioms/v1` para
o popis e o relatório *Estudo 1 - O que se digita em CP*.

## Spec

Rascunho.

- **AC-1** — Contagem por (unidade, faixa do autor, faixa do problema):
  - palavras: tokens crus;
  - orações: linhas normalizadas;
  - idiomas: n-gramas de 2 a 12 tokens normalizados e blocos de até 4
    linhas.

  Para cada unidade, contar ocorrências, autores distintos e soluções
  distintas.
- **AC-2** — A ordenação é por `frequência × teclas`. Toda unidade
  publicada aparece em pelo menos K autores distintos (ADR-0003, valor
  na spec).
- **AC-3** — A amostragem por faixa é equilibrada e usa o `Rng` com seed
  (T01). A mesma seed sobre o mesmo corpus dá o mesmo produto, e um teste
  de propriedade verifica isso num corpus sintético.
- **AC-4** — Produto `products/typing-idioms/v1/` (T06), com
  `words.json`, `phrases.json` e `idioms.json`. Cada item tem a forma, a
  contagem de teclas e a frequência por faixa. Nas orações, os nomes
  concretos mais comuns de cada variável vão como pesos de sorteio.
- **AC-5** — O relatório (`docs/templates/Report.md`) com o notebook
  `notebooks/10_idiomas.py` responde a três perguntas, com tabelas e
  figuras:
  - o que todo mundo digita em qualquer nível;
  - o que só aparece nos problemas difíceis;
  - o que o topo escreve diferente da média.

## Out of scope

- Mudanças no popis (P5 e P6 da proposta de lá consomem este produto).
- Velocidade (T08).

## Files owned

- `src/bonaparte/studies/idioms/`
- `src/bonaparte/cli.py`
- `tests/studies/idioms/`
- `products/typing-idioms/`, `docs/architecture/products/typing-idioms.md`
- `notebooks/10_idiomas.py`
- `docs/reports/Estudo 1 - O que se digita em CP.md`, `docs/reports/assets/estudo-1-*`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** L, porque o relatório roda sobre o corpus real.
- **Bloquear se:** o corpus v1 não existir em `BONAPARTE_DATA`. O batch só
  roda a parte testável (contagem, produto sobre um corpus sintético). O
  relatório real é feito com o dono.
- **Fatia menor aceitável:** o código e o produto gerado de um corpus
  sintético, com o relatório numa task seguinte.

## Log
