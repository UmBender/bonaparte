---
id: ADR-0005
title: Versioned data products for popis and lubu
status: accepted
kind: decision
date: 2026-11-26
task:
builds_on: [ADR-0001, ADR-0003]
amends: []
supersedes: []
reverts: []
superseded_by:
reverted_by:
tags: [adr]
---

# ADR-0005 Versioned data products for popis and lubu

## Context

Os resultados do bonaparte servem a dois projetos:

- o **popis**, com dicionários, frases e idiomas para treinar digitação;
- o **lubu**, com padrões de solução, tópicos de estudo e relatórios
  ligados à taxonomia dele (`lubu/data/taxonomy.yaml`).

Os três projetos evoluem em ritmos diferentes, e nenhum deve quebrar
quando outro muda.

## Decision

- **A integração é por arquivos, nunca por import de código.** Cada produto
  vive em `products/<nome>/v<N>/`, versionado no git, com três peças:
  - os dados, em JSON se forem pequenos ou Parquet se forem grandes;
  - `schema.json` (JSON Schema), a fonte da verdade do formato;
  - `manifest.json`, com a versão do produto, a versão do corpus, a seed,
    o commit do código, a data de geração e a atribuição ODC-By.
- **Uma versão publicada é imutável.** Mudar o formato é publicar `v<N+1>`
  ao lado, até os consumidores migrarem. Uma correção de dados sem mudança
  de formato regenera a mesma versão, e o manifesto registra o novo commit.
- **Os consumidores copiam o arquivo e validam com testes deles**, como o
  popis já faz com os JSON gerados. O bonaparte não escreve nos
  repositórios do popis nem do lubu.
- **A taxonomia comum é a do lubu.** Produtos sobre abordagens e tópicos
  usam os ids de `lubu/data/taxonomy.yaml` (lista append-only). O
  bonaparte só lê esse arquivo, e a versão usada vai no manifesto.
- Cada produto tem uma nota em `docs/architecture/products/`, a partir de
  `docs/templates/Product.md`.

## Alternatives considered

- **Pacote Python importado pelo lubu e pelo popis**: esses dois são
  TypeScript, e o acoplamento seria grande.
- **Banco compartilhado**: os três projetos precisariam rodar na mesma
  máquina com o mesmo esquema. Arquivos versionados são mais simples e
  auditáveis.

## Consequences

- Uma mudança de formato custa uma versão nova e uma migração em cada
  consumidor, de forma explícita.
- Os testes do bonaparte validam cada produto contra o próprio
  `schema.json` e contra os limites do ADR-0003.

## Rollback plan

Trocar o mecanismo de integração é um ADR novo que substitui este. Os
diretórios `products/` continuam legíveis.
