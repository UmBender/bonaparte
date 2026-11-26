---
tags: [moc]
---

# bonaparte — Home

**bonaparte** é um laboratório de dados sobre **como programadores
competitivos escrevem e resolvem problemas**. Ele estuda o Codeforces de
2010 a março de 2022, antes do código gerado por IA, e responde quatro
perguntas:

1. **Implementação:** que palavras, linhas e idiomas se digitam de
   verdade, e como os mais rápidos escrevem, do problema fácil ao difícil.
2. **Solução:** num mesmo problema, que abordagens aparecem e qual se
   sobressai por faixa de rating e por velocidade.
3. **Evolução:** o que muda no código e nas escolhas de quem sobe de
   rating em pouco tempo.
4. **Os melhores:** estudos de caso dos programadores historicamente
   fortes.

Os resultados viram **produtos versionados**, consumidos por dois
projetos:

- o **popis**, com treino de digitação;
- o **lubu**, com tópicos de estudo, relatórios e plano.

Esse mecanismo é o [[ADR-0005 Versioned data products for popis and lubu]].

## Mapa

| Área | Entrada |
|------|---------|
| O que construir | `tasks/` |
| Por que é assim | `decisions/` |
| Como é construído | `architecture/` |
| O que descobrimos | `reports/` |
| Perguntas abertas para o dono | `proposals/` |
| Modelos de nota | `templates/` |

## Decisões de fundação

- [[ADR-0001 Python with uv, DuckDB, Parquet and jupytext notebooks]]
- [[ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API]]
- [[ADR-0003 Third-party code and handles - what may be published]]
- [[ADR-0004 Process - vault, SDD+TDD, notebooks, regressions and batches]]
- [[ADR-0005 Versioned data products for popis and lubu]]

## Ponto de partida

- [[P0 Sondagem dos dados]]: a sondagem que provou que o corpus é viável.
- [[Linhas de pesquisa]]: as perguntas, os métodos e os cuidados de cada
  linha.
- [[Pipeline de dados]]: das fontes ao corpus, aos estudos e aos
  produtos.

## Tasks de base

| Onda | Tasks |
|------|-------|
| 0: fundação | [[T01 Núcleo determinístico e diretório de dados]], [[T05 Código C++ - tokens, normalização e prelúdio]] |
| 1: fontes e contrato | [[T02 Fonte - dataset open-r1]], [[T03 Fonte - API do Codeforces]], [[T06 Produtos - contrato, manifesto e limites]] |
| 2: corpus | [[T04 Corpus v1 - junção, janela e cobertura]] |
| 3: estudos | [[T07 Estudo - palavras, orações e idiomas]], [[T08 Estudo - velocidade de implementação]], [[T10 Estudo - quem evoluiu rápido]] |
| 4: estudos que dependem de outros | [[T09 Estudo - abordagens por problema]], [[T11 Estudo - casos dos historicamente fortes]] |

## Módulos (`src/bonaparte/`)

| Módulo | Papel |
|--------|-------|
| `core/` | relógio, RNG com seed e caminhos de dados: as únicas fontes de tempo e aleatoriedade |
| `sources/` | rede: dataset do Hugging Face e API do Codeforces, com cache e limite de chamadas |
| `corpus/` | junção, janela, filtros, manifesto do corpus |
| `code/` | tokenizador e normalização de C++, separação do prelúdio |
| `studies/` | uma subpasta por linha de pesquisa |
| `products/` | escrita e validação dos produtos versionados |
| `cli.py` | o comando `bonaparte` |

## Convenções do vault

- Links são wikilinks do Obsidian (`[[Nota]]`). Toda nota tem frontmatter
  YAML.
- Decisões são **append-only**: uma decisão revista ganha um ADR novo que
  emenda, substitui ou reverte a anterior.
- A nota da task é a fonte da verdade do status dela.
- Notas em português. Código, identificadores e commits em inglês.
