---
id: T08
title: Estudo - velocidade de implementação
status: todo
wave: 3
branch: task/T08-speed-study
depends_on: [T04, T05]
adrs: []
feature:
report: "[[Estudo 2 - Como os mais rápidos implementam]]"
product:
tags: [task]
---

# T08 Estudo - velocidade de implementação

## Goal

Medir quanto tempo os programadores levam para implementar e o que os
mais rápidos fazem de diferente. Entram:

- o intervalo entre ACs consecutivos do mesmo autor;
- os caracteres e teclas digitados por minuto nos problemas fáceis;
- o tamanho do código sem o prelúdio;
- a densidade de macros;
- o estilo de E/S;
- as submissões erradas antes do AC.

Tudo por faixa de rating do autor e do problema.

## Spec

Rascunho.

- **AC-1** — `solve_intervals(submissions)`: para cada (contest, autor),
  ordena os ACs e calcula o intervalo desde o AC anterior, ou desde o
  início da prova no primeiro. Propriedades: a soma dos intervalos é o
  instante do último AC; os intervalos nunca são negativos.
- **AC-2** — As tentativas erradas antes do AC entram como contagem e como
  o tempo perdido entre a primeira submissão e o AC.
- **AC-3** — Traços de estilo por solução, sem o prelúdio:
  - macros usadas;
  - uso de `auto`, lambdas e `bits/stdc++`;
  - E/S (`cin` com `sync_with_stdio`, `scanf`, leitura rápida própria);
  - tamanho em linhas, caracteres e teclas.
- **AC-4** — Ranking de velocidade dos autores com 2400 ou mais, pela
  mediana do intervalo em problemas até 1400, com um mínimo de M
  soluções por autor.
- **AC-5** — O relatório *Estudo 2 - Como os mais rápidos implementam*, com
  o notebook `notebooks/20_velocidade.py`. Ele mostra, pelo menos:
  - o intervalo por faixa;
  - as teclas por minuto por faixa;
  - o estilo dos 50 mais rápidos contra a mediana da faixa.

  A seção *Ameaças à validade* deixa claro que tempo de solução não é
  tempo de digitação.

## Out of scope

- Abordagens (T09).
- Estudos de caso individuais (T11).

## Files owned

- `src/bonaparte/studies/speed/`
- `tests/studies/speed/`
- `notebooks/20_velocidade.py`
- `docs/reports/Estudo 2 - Como os mais rápidos implementam.md`, `docs/reports/assets/estudo-2-*`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** M (código) + relatório com o dono.
- **Bloquear se:** o corpus v1 não existir. Nesse caso, entregar o código
  testado e deixar o relatório para depois.

## Log
