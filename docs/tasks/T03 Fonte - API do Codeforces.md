---
id: T03
title: Fonte - API do Codeforces
status: todo
wave: 1
branch: task/T03-codeforces-api-source
depends_on: [T01]
adrs: ["[[ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API]]"]
feature:
report: "[[P0 Sondagem dos dados]]"
product:
tags: [task]
---

# T03 Fonte - API do Codeforces

## Goal

Ter um cliente da API oficial do Codeforces que respeita o limite de 1
chamada a cada 2 s, guarda em cache imutável o que já buscou e reduz as
respostas grandes ao que o corpus precisa. Um `contest.status` chega a
65 MB, e o corpus só usa id, autor, tempo, veredito e problema.

## Spec

Rascunho.

- **AC-1** — Os endpoints são `contest.list`, `contest.status`,
  `contest.ratingChanges`, `problemset.problems` e `user.rating`, cada um
  com um tipo de retorno validado. Uma resposta `FAILED` vira um erro
  tipado com o `comment` da API.
- **AC-2** — O limite de chamadas é injetável: um relógio e um `sleep`
  falsos nos testes. Duas chamadas seguidas nunca saem com menos de 2 s
  entre si.
- **AC-3** — O cache fica em `raw/cf/<endpoint>/<chave>.json.zst` (ou
  `.json.gz` se não houver zstd na biblioteca padrão; decidir na spec).
  Um contest terminado nunca é buscado de novo, e `--refresh` força a
  busca.
- **AC-4** — Redução do `contest.status`: guardar só `id`, `handle` (ou a
  lista de membros), `participantType`, `relativeTimeSeconds`, `verdict`,
  `problem.index`, `problem.rating` e `programmingLanguage`. Propriedade:
  reduzir duas vezes dá o mesmo resultado que reduzir uma.
- **AC-5** — `bonaparte fetch api [--contests 1000-1100] [--until 2022-03-31]`
  busca os contests da janela em ordem, de forma retomável, e mostra
  quanto falta.
- **AC-6** — O User-Agent é genérico (`bonaparte-research`), sem dados do
  dono.

## Out of scope

- Raspagem de páginas: proibida (ADR-0002).
- A junção com o dataset (T04).

## Files owned

- `src/bonaparte/sources/codeforces.py`, `src/bonaparte/sources/http.py`
  (transporte comum com a T02)
- `src/bonaparte/cli.py`
- `tests/sources/`, `tests/fixtures/cf/` (respostas reduzidas, com handles
  fictícios: ADR-0003)

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** M.
- **Bloquear se:** um teste precisar de rede. A busca real dos cerca de
  1.700 contests (cerca de 2 h) é uma checagem manual do dono.

## Log
