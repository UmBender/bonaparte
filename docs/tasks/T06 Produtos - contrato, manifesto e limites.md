---
id: T06
title: Produtos - contrato, manifesto e limites
status: todo
wave: 1
branch: task/T06-product-contract
depends_on: [T01]
adrs: ["[[ADR-0003 Third-party code and handles - what may be published]]", "[[ADR-0005 Versioned data products for popis and lubu]]"]
feature:
report:
product:
tags: [task]
---

# T06 Produtos - contrato, manifesto e limites

## Goal

Ter uma única forma de publicar um produto em `products/<nome>/v<N>/`: os
dados, o `schema.json` e o `manifest.json`. Junto, testes que valham para
**todo** produto do repositório: ele bate com o próprio schema, uma
versão publicada não foi alterada sem regenerar o manifesto, e os limites
do ADR-0003 são respeitados.

## Spec

Rascunho.

- **AC-1** — `publish(product_name, version, rows, schema, manifest_params)`
  escreve os três arquivos de forma atômica. Ele recusa escrever numa
  versão existente quando o schema mudou: aí é preciso `v<N+1>`.
- **AC-2** — Um teste global percorre `products/*/v*/` e valida os dados
  contra o `schema.json` com um validador mínimo próprio (tipos, campos
  obrigatórios, enums, faixas), sem dependência nova. Se a spec decidir
  por `jsonschema`, isso exige um ADR.
- **AC-3** — Os limites do ADR-0003 são verificados para todo produto que
  declare campos de código: nenhum trecho passa de N tokens ou L linhas
  (parâmetros do manifesto), e todo trecho tem `min_authors ≥ K`.
- **AC-4** — Todo manifesto tem a atribuição ODC-By do dataset, a versão do
  corpus, a seed e o commit.
- **AC-5** — `docs/templates/Product.md` passa a ser exigido: um teste
  confere que todo `products/<nome>/` tem a nota
  `docs/architecture/products/<nome>.md`.

## Out of scope

- Os produtos em si (T07, T09).

## Files owned

- `src/bonaparte/products/`
- `tests/products/`, `tests/test_products_contract.py`
- `docs/architecture/products/`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** S a M.
- **Bloquear se:** a validação exigir `jsonschema` e o dono não tiver
  instalado (instalar é decisão do dono).

## Log
