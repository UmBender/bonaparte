---
id: T04
title: Corpus v1 - junção, janela e cobertura
status: todo
wave: 2
branch: task/T04-corpus-v1
depends_on: [T02, T03]
adrs: ["[[ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API]]", "[[ADR-0003 Third-party code and handles - what may be published]]"]
feature:
report: "[[P0 Sondagem dos dados]]"
product:
tags: [task]
---

# T04 Corpus v1 - junção, janela e cobertura

## Goal

Construir o `corpus-v1` em `BONAPARTE_DATA/corpus/v1/`. Ele junta o
dataset (código) com a API (autor, rating na data e tempo), aplica a
janela até 2022-03-31 e os filtros, e gera um relatório de cobertura que
refaz a P0 no corpus inteiro.

## Spec

Rascunho.

- **AC-1** — Esquema de `submissions.parquet`:
  - `submission_id`, `contest_id`, `problem_index`, `problem_rating`;
  - `handle`, `team_size`, `participant_type`;
  - `old_rating`, nulo em contest unrated;
  - `rel_s`, `created_at`, `lang`, `lang_family` (cpp, py, java, outro);
  - `verdict`, `chars`.

  O código vai num arquivo separado, `sources.parquet`
  (`submission_id → source`), que é só local.
- **AC-2** — A janela corta `created_at` em 2022-03-31 23:59:59 UTC. O
  corpus fica só com submissões do dataset que casaram com a API. As que
  não casaram são contadas no relatório, nunca descartadas em silêncio.
- **AC-3** — `rating_band` e `problem_band` vêm das faixas da
  [[Linhas de pesquisa]], numa função pura com teste de propriedade
  (monotônica, sem buracos nem sobreposição).
- **AC-4** — O `manifest.json` (T01) registra:
  - a janela;
  - os filtros;
  - o hash das partições e do cache da API usados;
  - as contagens.
- **AC-5** — `bonaparte corpus build` e `bonaparte corpus report`. O report
  imprime e grava em `corpus/v1/coverage.json`:
  - a cobertura por ano;
  - a cobertura por faixa de autor × faixa de problema;
  - a taxa de casamento;
  - a fração de equipes.
- **AC-6** — Testes com um mini-dataset sintético (Parquet escrito no
  teste) e respostas de API fictícias. Nenhum arquivo real.

## Out of scope

- Tokenização e prelúdio (T05).
- Qualquer estudo.

## Files owned

- `src/bonaparte/corpus/`
- `src/bonaparte/cli.py`
- `tests/corpus/`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** M.
- **Bloquear se:** o desenho do esquema exigir decisão do dono, por
  exemplo incluir ou não Python e Java no v1. O padrão recomendado é
  incluir todas as linguagens no corpus e filtrar C++ nos estudos.
- **Checagem manual:** rodar o build real e conferir o coverage contra a
  P0.

## Log
