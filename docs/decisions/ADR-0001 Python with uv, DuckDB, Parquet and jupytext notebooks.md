---
id: ADR-0001
title: Python with uv, DuckDB, Parquet and jupytext notebooks
status: accepted
kind: decision
date: 2026-11-26
task:
builds_on: []
amends: []
supersedes: []
reverts: []
superseded_by:
reverted_by:
tags: [adr]
---

# ADR-0001 Python with uv, DuckDB, Parquet and jupytext notebooks

## Context

O bonaparte analisa 12,6 milhões de submissões do Codeforces (cerca de 5,5 GB de
código em Parquet), cruzadas com a API oficial. O trabalho é em lote,
exploratório e cheio de gráficos, e o resultado alimenta outros dois
projetos (popis em TypeScript e lubu em TypeScript). A sondagem P0 já foi
feita com Python e DuckDB lendo o Parquet direto, sem carregar tudo em
memória.

O dono quer dois modos de trabalho: código testado para o que vira
produto, e notebooks para explorar e visualizar.

## Decision

- **Python ≥ 3.13**, ambiente e dependências por **uv** (`pyproject.toml` +
  `uv.lock`, `uv sync --frozen`). O pacote fica em `src/bonaparte/`, com o
  comando `bonaparte` (argparse).
- **DuckDB** é o motor de consulta, e **Parquet** o formato de dados
  intermediário e local. Usamos **pyarrow** só onde o DuckDB não basta.
- **Notebooks pela jupytext**: cada notebook é `notebooks/NN_slug.py`
  em formato *percent*, que é o arquivo versionado, pareado com um
  `.ipynb` local e ignorado pelo git, onde ficam as saídas. Eles abrem
  no JupyterLab (`make lab`) ou no VS Code. Os gráficos usam
  **matplotlib**, para figuras estáticas de relatório, e **altair**, para
  exploração interativa.
- **Gates**: mypy `--strict`, ruff (lint e formato, inclusive nos
  notebooks), pytest com **hypothesis** para propriedades, pytest-cov com
  limiar que só sobe, e pytest-socket para impedir rede nos testes. O
  comando único é `make check`.

## Alternatives considered

- **TypeScript com DuckDB pelo binding de Node**: manteria um ecossistema só
  com popis e lubu, mas os notebooks e as bibliotecas de análise e de
  gráfico são muito mais maduros em Python.
- **pandas como motor**: carrega tudo em memória, e o corpus não cabe com
  folga. O DuckDB faz o mesmo em SQL, direto sobre o Parquet.
- **Polars**: é uma boa alternativa, mas o DuckDB já resolveu a P0 e
  conversa melhor com SQL ad hoc nos notebooks. Polars pode entrar depois,
  por ADR.
- **`.ipynb` versionado com nbstripout**: os diffs ficam ruins e as saídas
  vazam. O `.py` *percent* é legível, passa no lint e dá diff limpo.

## Consequences

- Os notebooks não guardam saídas no git. Um resultado que importa vira
  relatório em `docs/reports/`, com as figuras em `docs/reports/assets/`.
- Uma dependência nova exige um ADR, como no popis e no lubu.
- A integração com popis e lubu é por arquivos (ADR-0005), nunca por import
  de código.

## Rollback plan

Trocar de motor ou de linguagem é um ADR novo que substitui este. Os
produtos versionados (ADR-0005) continuam válidos, porque não dependem da
linguagem que os gerou.
