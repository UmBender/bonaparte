---
id: T01
title: Núcleo determinístico e diretório de dados
status: ready
wave: 0
branch: task/T01-deterministic-core
depends_on: []
adrs: ["[[ADR-0001 Python with uv, DuckDB, Parquet and jupytext notebooks]]", "[[ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API]]"]
feature:
report:
product:
tags: [task]
---

# T01 Núcleo determinístico e diretório de dados

## Goal

Criar as únicas fontes de tempo, aleatoriedade e caminhos de dados do
projeto, todas injetáveis:

- `Clock`;
- `Rng` com seed;
- `DataDir`, que resolve `BONAPARTE_DATA`;
- um helper de manifesto, que grava versão do código, seed, data e
  entradas com hash.

Todo módulo seguinte (fontes, corpus, estudos, produtos) recebe essas
peças e nunca lê o mundo real por conta própria.

## Spec

Rascunho. O passo de spec fecha os nomes dos testes.

- **AC-1** — `Clock` tem `now()` (UTC, `datetime` com fuso). `SystemClock`
  lê o relógio real, e `FixedClock`/`ManualClock` servem aos testes.
  `src/bonaparte/core/clock.py` é o único arquivo que lê o relógio real
  (`tests/test_purity.py` já verifica isso).
- **AC-2** — `Rng(seed)` encapsula `random.Random`, com `randint`,
  `choice`, `sample`, `shuffle` e `fork(label)`. O `fork` deriva um
  sub-gerador determinístico por rótulo, para as amostragens
  independentes não se afetarem. Propriedade: a mesma seed e o mesmo
  rótulo produzem a mesma sequência.
- **AC-3** — `DataDir` resolve a raiz dos dados nesta ordem:
  1. o argumento explícito;
  2. a variável `BONAPARTE_DATA`;
  3. `$XDG_DATA_HOME/bonaparte`;
  4. `~/.local/share/bonaparte`.

  Expõe `raw/hf`, `raw/cf`, `corpus/<versão>` e `cache`, e cria as pastas
  sob demanda.
- **AC-4** — `Manifest` grava em JSON, de forma atômica (arquivo temporário
  e `rename`):
  - a versão do pacote;
  - o commit do git, ou `"unknown"` fora de um repositório;
  - a seed;
  - a data, vinda do `Clock`;
  - parâmetros livres;
  - a lista de entradas com `sha256`.

  Propriedade: gravar e ler devolve o mesmo manifesto.
- **AC-5** — `bonaparte paths` imprime a raiz de dados resolvida e as
  subpastas.

## Out of scope

- Download, cache HTTP, limite de chamadas (T02, T03).

## Files owned

- `src/bonaparte/core/` (`clock.py`, `rng.py`, `paths.py`, `manifest.py`)
- `src/bonaparte/cli.py`
- `tests/core/`, `tests/test_cli.py`

## Subtasks (one commit each)

- [ ] spec — `docs(T01): specify deterministic core acceptance criteria`
- [ ] tests — `test(T01): add failing tests for clock, rng, paths and manifest`
- [ ] models — `feat(T01): add core interfaces`
- [ ] behaviour — `feat(T01): implement clock, rng, data dir and manifest`
- [ ] quality — `chore(T01): pass lint, format and coverage ratchet`
- [ ] docs — `docs(T01): record deterministic core log`

## Notas para o batch

- **Tamanho:** S.
- **Bloquear se:** nada previsto.
- **Fatia menor aceitável:** AC-1 a AC-3, com o manifesto numa task
  seguinte.

## Log
