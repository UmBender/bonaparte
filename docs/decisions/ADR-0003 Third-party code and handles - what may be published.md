---
id: ADR-0003
title: Third-party code and handles - what may be published
status: accepted
kind: decision
date: 2026-11-26
task:
builds_on: [ADR-0002]
amends: []
supersedes: []
reverts: []
superseded_by:
reverted_by:
tags: [adr]
---

# ADR-0003 Third-party code and handles - what may be published

## Context

O corpus inteiro é código de outras pessoas. Os handles do Codeforces
são públicos, e o dataset é aberto (ODC-By), mas os produtos do
bonaparte vão parar em lugares diferentes:

- o popis é um site público (GitHub Pages);
- o lubu é local;
- os relatórios ficam no vault, que vai para o git.

Analisar indivíduos, como quem evoluiu rápido, exige cuidado extra.

## Decision

- **Código cru de terceiros nunca entra no git**: nem em `products/`, nem
  em `tests/fixtures/`, nem em relatórios. Ele fica só nos dados locais
  (`BONAPARTE_DATA`).
- **Produtos** (ADR-0005) levam só agregados:
  - frequências;
  - idiomas normalizados e curtos, de no máximo uma linha ou um bloco
    pequeno, que já aparecem em vários autores diferentes;
  - estatísticas.

  Nunca levam uma solução inteira. Todo produto traz a atribuição do
  dataset (ODC-By) no manifesto.
- **Relatórios** podem citar handles de programadores historicamente fortes
  em estudos de caso, porque as soluções e os ratings deles são públicos e
  conhecidos. Trechos de código citados são curtos, com o link da
  submissão.
- **Estudos de evolução** (quem subiu rápido) publicam só agregados e
  padrões, nunca uma lista nomeada de "quem evoluiu". Um caso individual
  só aparece com o handle trocado por um pseudônimo estável
  (`riser-0007`).
- **Fixtures de teste** usam código escrito para o teste ou trechos
  mínimos alterados, e handles fictícios.
- **Nenhum dado pessoal além do público**: handle, rating, submissões e
  país, quando a API dá. Nada de cruzar com outras redes.

## Alternatives considered

- **Publicar os trechos reais mais frequentes com o autor citado**: é útil
  para o treino de digitação, mas um idioma frequente já é, por
  definição, de muitos autores. O trecho normalizado basta, sem expor o
  código de uma pessoa.
- **Anonimizar todos os handles, até os estudos de caso**: perderia o valor
  de estudar como programam os melhores, que são figuras públicas do
  esporte.

## Consequences

- A geração de produtos precisa de testes que garantam esses limites:
  tamanho máximo de um idioma, número mínimo de autores distintos e
  ausência de solução inteira.
- Os relatórios de evolução são mais abstratos do que os de estilo.

## Rollback plan

Afrouxar uma regra é um ADR novo que emenda este. Antes de afrouxar,
apaga-se qualquer produto já publicado que a regra nova deixe de fora.
