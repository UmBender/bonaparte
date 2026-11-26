---
id: T02
title: Fonte - dataset open-r1
status: todo
wave: 1
branch: task/T02-hf-dataset-source
depends_on: [T01]
adrs: ["[[ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API]]"]
feature:
report: "[[P0 Sondagem dos dados]]"
product:
tags: [task]
---

# T02 Fonte - dataset open-r1

## Goal

Baixar `open-r1/codeforces-submissions` (configuração `default`, 36
partições Parquet) para `BONAPARTE_DATA/raw/hf/`. O download é retomável,
verificado e repetível: rodar de novo não baixa nada que já esteja
íntegro. É a versão testada do `data/p0/scripts/meta.py`.

## Spec

Rascunho.

- **AC-1** — Um `DatasetSource` (interface) lista as partições pela API de
  metadados do Hugging Face: nome, tamanho e `sha256` do LFS. Os testes
  usam uma resposta gravada em `tests/fixtures/hf/`.
- **AC-2** — Cada partição é baixada inteira para um arquivo temporário,
  conferida pelo `sha256` e movida para o lugar de forma atômica. Uma
  partição que já existe com o hash certo é pulada. Uma com hash errado é
  baixada de novo.
- **AC-3** — Uma falha de rede ou um HTTP 429 entra em espera crescente,
  até N tentativas. Depois disso o comando falha com uma mensagem que diz
  qual partição faltou. Testado com um transporte falso.
- **AC-4** — `bonaparte fetch dataset [--partitions 0-3] [--dry-run]`.
  Imprime o progresso e grava `raw/hf/manifest.json` (T01) com o hash de
  cada partição.
- **AC-5** — Um `HF_TOKEN` opcional, lido do ambiente, é enviado como
  `Authorization`. Ele nunca aparece em log nem em manifesto.

## Out of scope

- Leitura parcial remota (`httpfs`): o limite anônimo do Hugging Face
  (ADR-0002) a impede.
- A junção com a API (T04).

## Files owned

- `src/bonaparte/sources/hf.py`, `src/bonaparte/sources/http.py`
  (transporte comum com a T03; quem chegar primeiro cria)
- `src/bonaparte/cli.py`
- `tests/sources/`, `tests/fixtures/hf/`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** M.
- **Bloquear se:** os testes precisarem de rede (nunca: use transporte
  falso). O download real de 5,5 GB **não** roda no batch. Ele é uma
  checagem manual do dono.
- **Dependência nova:** nenhuma. Usar `urllib.request` da biblioteca
  padrão, a menos que a spec registre outra escolha num ADR.

## Log
