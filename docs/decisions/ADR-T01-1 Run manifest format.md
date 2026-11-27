---
id: ADR-T01-1
title: Run manifest format
status: accepted
kind: decision
date: 2026-11-26
task: T01
builds_on: [ADR-0002, ADR-0003, ADR-0005]
amends: []
supersedes: []
reverts: []
superseded_by:
reverted_by:
tags: [adr]
---

# ADR-T01-1 Run manifest format

## Context

Todo corpus, produto e número de relatório precisa dizer de onde veio:
versão do código, seed, data e as entradas exatas. Os manifestos de
produto vão para o git (ADR-0005), então não podem levar caminhos da
máquina do dono, como `/home/<usuário>/...` (ADR-0003). E um manifesto
lido pela metade, depois de um processo interrompido, é pior que
nenhum.

## Decision

- O manifesto é um JSON com chaves ordenadas, indentação de 2 e quebra
  de linha final, com os campos `format` (hoje `1`), `package_version`,
  `git_commit`, `seed`, `created_at` (ISO 8601 em UTC, vindo do `Clock`),
  `params` (JSON livre) e `inputs`.
- `inputs` é uma lista de `{path, sha256}`, com `path` **relativo** a uma
  base escolhida por quem grava (em geral a raiz de dados), em POSIX e
  ordenado. Entrada fora da base é erro.
- `git_commit` vem de `git rev-parse HEAD` num subprocesso; fora de um
  repositório, ou sem `git`, vale `"unknown"`. Uma árvore suja não é
  marcada nesta versão.
- A gravação é atômica: temporário na mesma pasta e `os.replace`.
- `read_manifest` recusa um `format` que não conhece. Mudar campos é
  subir `format` e manter a leitura das versões anteriores.

## Alternatives considered

- **Caminhos absolutos** — vazam o `$HOME` do dono e quebram a
  comparação entre máquinas.
- **Ler `.git/HEAD` à mão** — não cobre `packed-refs` nem worktrees sem
  reimplementar o git.
- **TOML ou YAML** — exigiria dependência nova para gravar; JSON é da
  biblioteca padrão e é o formato que o popis e o lubu já leem.

## Consequences

- Dois manifestos da mesma execução com o mesmo relógio são idênticos
  byte a byte, o que facilita o diff em revisão.
- Quem grava escolhe a base; os produtos (T06) devem usar a raiz de
  dados ou a pasta do produto.
- Uma árvore suja produz um commit que não descreve o código de verdade;
  se isso importar, um ADR novo acrescenta um campo `dirty`.

## Rollback plan

Reverter `src/bonaparte/core/manifest.py`. Como nenhum produto foi
publicado com este formato ainda, não há leitura legada a manter.
