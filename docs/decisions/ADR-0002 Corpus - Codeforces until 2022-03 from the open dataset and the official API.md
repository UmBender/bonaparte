---
id: ADR-0002
title: Corpus - Codeforces until 2022-03 from the open dataset and the official API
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

# ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API

## Context

A sondagem P0 ([[P0 Sondagem dos dados]]) mostrou o seguinte:

- **O dataset.** O `open-r1/codeforces-submissions` (Hugging Face, ODC-By
  4.0) tem 12,6 milhões de submissões com código, de 1.882 contests. Ele
  não traz o autor.
- **A junção.** 100% dos ids casam com `contest.status` da API oficial,
  que dá:
  - o handle;
  - o tipo de participante;
  - o `relativeTimeSeconds`;
  - o rating do problema.

  O `contest.ratingChanges` dá o rating do autor na data do contest.
- **A cobertura.** Até 2022-03, o dataset tem cerca de 99% dos ACs de
  participantes oficiais. De 2022-04 em diante, quase nada.
- **O código mais recente.** As páginas de submissão do Codeforces são
  protegidas contra robôs, e os termos do site parecem proibir a
  raspagem.

O dono prefere o corte de 2022: ele fica antes do ChatGPT (2022-11) e da
onda de código gerado por IA e de trapaça nos contests.

## Decision

- **Janela do corpus:** submissões com `creationTimeSeconds` até
  **2022-03-31 23:59:59 UTC**. O corte é **deliberado**: o corpus mostra
  como humanos programavam antes da IA generativa.
- **Fontes:** só o dataset aberto, para o código, e a **API oficial do
  Codeforces**, para autor, tempo e rating. Nada de raspar páginas.
- **Toda rede passa por `src/bonaparte/sources/`**, com:
  - limite de 1 chamada a cada 2 s na API do Codeforces;
  - download de arquivos inteiros do Hugging Face (sem leitura parcial
    anônima, que tem limite de requisições);
  - retomada depois de falha;
  - cache imutável em disco.
- **Dados locais fora do git**, em `BONAPARTE_DATA` (padrão
  `~/.local/share/bonaparte`, ou `data/` dentro do repositório durante o
  desenvolvimento). O dataset cru, as respostas da API e o corpus unido
  ficam lá.
- **Versão do corpus:** cada corpus gerado tem um nome (`corpus-v1`, …) e um
  manifesto com:
  - a janela;
  - os filtros;
  - o hash das entradas;
  - a versão do código.

  Relatórios e produtos citam essa versão.

## Alternatives considered

- **Completar 2022–2026 raspando o Codeforces**: contraria os termos e a
  proteção do site, e traz o período com código de IA.
- **Project CodeNet (AtCoder e AIZU, Apache 2.0)**: vai só até cerca de
  2020, e o tipo de problema é outro. Pode entrar depois, por ADR, como
  corpus de comparação.
- **Ler o Parquet remoto pelo `httpfs` do DuckDB**: esbarrou no limite de
  3.000 requisições a cada 5 min para acesso anônimo.

## Consequences

- O estilo do C++20 e os idiomas recentes ficam de fora. Os relatórios
  dizem isso.
- Juntar o corpus inteiro custa cerca de 2 h de API e uns 50 GB de download
  descartável. Por isso tudo é retomável e cacheado.
- O ODC-By exige atribuição em todo produto e relatório publicado.

## Rollback plan

Mudar a janela ou acrescentar uma fonte é um ADR novo que emenda este e gera
um corpus com versão nova. Os corpus antigos continuam reproduzíveis pelo
manifesto.
