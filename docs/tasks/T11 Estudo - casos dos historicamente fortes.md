---
id: T11
title: Estudo - casos dos historicamente fortes
status: todo
wave: 4
branch: task/T11-strong-cases
depends_on: [T07, T08]
adrs: ["[[ADR-0003 Third-party code and handles - what may be published]]"]
feature:
report: "[[Estudo 5 - Como os melhores programam]]"
product:
tags: [task]
---

# T11 Estudo - casos dos historicamente fortes

## Goal

Montar estudos de caso de cerca de 10 programadores historicamente
fortes, escolhidos pelo ranking de rating e de velocidade (T08). Cada
caso mostra o mesmo autor do problema fácil ao difícil, contra a média da
faixa:

- o prelúdio;
- os idiomas favoritos;
- a velocidade por faixa de problema;
- como a solução muda com a dificuldade.

## Spec

Rascunho.

- **AC-1** — Critério de seleção reproduzível: o top N por rating máximo
  até 2022-03 e o top N por velocidade (T08), com um mínimo de soluções
  em cada faixa de problema.
- **AC-2** — Perfil por autor: o prelúdio (T05), os idiomas mais
  característicos contra a faixa (T07) e os intervalos por faixa de
  problema (T08).
- **AC-3** — Trechos citados no relatório são curtos (ADR-0003), com o
  link da submissão.
- **AC-4** — O relatório *Estudo 5 - Como os melhores programam*, com o
  notebook `notebooks/50_casos.py`, mais uma seção "o que dá para
  copiar" que liga cada achado a um treino no popis ou a um tópico no
  lubu.

## Out of scope

- Qualquer ranking público de pessoas além do que o próprio Codeforces já
  mostra.

## Files owned

- `src/bonaparte/studies/cases/`, `tests/studies/cases/`
- `notebooks/50_casos.py`, `docs/reports/Estudo 5 - Como os melhores programam.md`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** M.
- **Bloquear se:** T07 e T08 não tiverem produzido os relatórios reais.

## Log
