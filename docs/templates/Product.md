---
title: <product-name>
task: "[[Txx <Task title>]]"
version: 1
path: products/<product-name>/v1/
schema: products/<product-name>/v1/schema.json
consumers: []          # popis, lubu
report: "[[<Report note>]]"
adrs: []
tags: [product]
---

# <product-name> v1

## O que é

Uma ou duas frases: o que o arquivo contém e quem o lê.

## Formato

Arquivos, campos e unidades. O `schema.json` é a fonte da verdade; esta
tabela é o resumo.

| Campo | Tipo | Significado |
|-------|------|-------------|
| … | … | … |

## Como é gerado

`bonaparte <comando> …`, a partir de `<corpus>`, com `seed=<n>`. O
`manifest.json` grava a versão do código, do corpus e a seed.

## Garantias

Invariantes que os testes verificam (ex.: frequências positivas e
ordenadas, nenhum trecho com mais de N tokens, sem código inteiro de
terceiros).

## Compatibilidade

Uma versão publicada nunca muda. Mudança de formato é `v2`, ao lado da
`v1`, até os consumidores migrarem.
