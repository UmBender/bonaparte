---
title: <Report title>
task: "[[Txx <Task title>]]"
notebook: notebooks/NN_slug.py
products: []
corpus: "<corpus version, e.g. corpus-v1 (2010-04 → 2022-03-31)>"
seed: 0
date: YYYY-MM-DD
status: draft          # draft | published | superseded
superseded_by:
tags: [report]
---

# <Report title>

> **Pergunta.** A pergunta que este relatório responde, em uma frase.
> **Resposta curta.** A conclusão em uma ou duas frases, com o número principal.

## Dados

- Corpus, janela, filtros (participantes oficiais, C++, ACs…) e tamanho da amostra.
- Como reproduzir: `notebooks/NN_slug.py` com `seed=<n>`, sobre `<corpus>`.

## Método

O que foi medido e como. Toda escolha que muda o resultado (faixas,
cortes, normalização) fica escrita aqui.

## Resultados

Tabelas e figuras (`assets/<slug>-<n>.svg`), cada uma com uma frase do
que ela mostra.

## Ameaças à validade

O que pode enganar: viés de amostra, sobrevivência, correlação sem causa,
proxies (tempo de solução ≠ tempo de digitação), smurfs.

## O que vira produto ou tópico

- Para o popis: …
- Para o lubu: … (ids da taxonomia)

## Perguntas abertas

- …
