---
id: ADR-0004
title: Process - vault, SDD+TDD, notebooks, regressions and batches
status: accepted
kind: decision
date: 2026-11-26
task:
builds_on: [ADR-0001]
amends: []
supersedes: []
reverts: []
superseded_by:
reverted_by:
tags: [adr]
---

# ADR-0004 Process - vault, SDD+TDD, notebooks, regressions and batches

## Context

O bonaparte vai ser escrito em boa parte por agentes, inclusive à noite,
como o popis e o lubu. Ele tem uma parte que os outros não têm: a
análise exploratória em notebooks, onde o código é rascunho por natureza.
Sem uma fronteira clara, o rascunho vira a base de um produto sem teste
nenhum.

## Decision

- **Vault do Obsidian em `docs/`**, como no popis e no lubu, com:
  - tasks;
  - decisões;
  - arquitetura;
  - propostas;
  - templates;
  - **relatórios** (`docs/reports/`), que são a saída de pesquisa.

  A nota da task é a fonte da verdade do status.
- **SDD + TDD em 7 passos**, um commit cada (branch, spec, testes vermelhos,
  modelos, comportamento, qualidade, docs), com os status
  `todo → ready → in-progress → review → done` (ou `rolled-back`).
- **A fronteira entre notebook e código:**
  - notebook é para explorar e visualizar. Pode ser rascunho e não tem
    teste;
  - **produtos, corpus e números de relatório publicado nunca dependem de
    código que só existe num notebook**. A lógica migra para
    `src/bonaparte/` com testes, e o notebook passa a importá-la;
  - um relatório publicado aponta o notebook, o corpus e a seed que o
    reproduzem.
- **Relatório** (`docs/templates/Report.md`): pergunta, resposta curta,
  dados, método, resultados, **ameaças à validade** e o que vira produto
  ou tópico.
- **ADRs append-only**: `ADR-NNNN` para a fundação, `ADR-<task>-<n>`
  dentro de uma task.
- **Testes de regressão** para todo bug, em
  `tests/regressions/test_<ID>_<slug>.py`, commitados vermelhos antes da
  correção e nunca apagados nem afrouxados.
- **Quality gates**:
  - `make check`: tipos, lint, formato, notebooks, testes;
  - `make coverage`, com limiar que só sobe;
  - `make fuzz`, com hypothesis e 20 mil exemplos.
  - Testes garantem pureza, ausência de rede e ausência de testes
    pulados.
- **Commits** Conventional, com o id da task como escopo e `Refs:` da nota;
  só do git user configurado, sem menção a IA; `--no-ff` na `main`, que
  nunca é reescrita.
- **Skills de agente** em `.claude/skills/`:
  - `implement-task`;
  - `batch-tasks`;
  - `study-report`, para transformar uma análise em relatório
    reproduzível.

## Alternatives considered

- **Notebooks testados por execução no `check`**: exigiria o corpus real
  (gigabytes, fora do git) em todo `check`. Em vez disso, a lógica sai do
  notebook para o pacote.
- **Relatórios em HTML gerado pelos notebooks**: ficariam fora do vault e
  sem links com tasks e ADRs.

## Consequences

- Toda task custa uma nota e sete commits, mesmo pequena.
- Uma análise boa demais para ficar no notebook gera uma task de migração.
- O batch noturno só funciona com o plano feito antes, com o dono, e com
  todas as dependências já instaladas (`uv sync --frozen`).

## Rollback plan

Afrouxar o processo é um ADR novo que emenda este e atualiza `AGENTS.md`
e as skills no mesmo commit.
