---
title: Pipeline de dados
tags: [architecture]
---

# Pipeline de dados

```
   Hugging Face                     API do Codeforces
 open-r1/codeforces-submissions     contest.list · contest.status
 (36 Parquet, ~5,5 GB, ODC-By)      contest.ratingChanges · problemset.problems · user.rating
          │  T02                              │  T03
          ▼                                   ▼
 BONAPARTE_DATA/raw/hf/             BONAPARTE_DATA/raw/cf/   (cache imutável, 1 chamada a cada 2 s)
          └──────────────┬────────────────────┘
                         ▼  T04: junção por submission_id, janela ≤ 2022-03-31, filtros
              BONAPARTE_DATA/corpus/v1/
                submissions.parquet   (id, contest, problem, handle, team?, participant_type,
                                       old_rating, problem_rating, rel_s, lang, verdict, chars)
                sources.parquet       (id → código; só local)
                manifest.json         (janela, filtros, hashes, commit)
                         │
          ┌──────────────┼────────────────────┬─────────────────────┐
          ▼  T05         ▼  T07               ▼  T08                ▼  T09 / T10 / T11
   code/: tokens,   studies/idioms      studies/speed        studies/approaches, risers, cases
   normalização,         │                    │                     │
   prelúdio              ▼                    ▼                     ▼
                   products/typing-idioms/v1   docs/reports/…        products/approaches/v1 …
                   (popis)                                           (lubu)
```

## Onde fica cada coisa

| Camada | Local | No git? |
|--------|-------|---------|
| Dados crus (dataset, API) | `BONAPARTE_DATA/raw/` | não |
| Corpus unido e versionado | `BONAPARTE_DATA/corpus/v<N>/` | não, só o manifesto aparece nos relatórios |
| Código de análise | `src/bonaparte/` | sim |
| Exploração | `notebooks/NN_slug.py` | sim, sem saídas |
| Relatórios | `docs/reports/` e `docs/reports/assets/` | sim |
| Produtos | `products/<nome>/v<N>/` | sim, só agregados (ADR-0003) |

`BONAPARTE_DATA` vale, por padrão, `~/.local/share/bonaparte`. No
desenvolvimento pode apontar para `data/`, que é ignorado pelo git (T01).

## Contrato com os consumidores

- O **popis** copia `products/typing-idioms/v<N>/` para os dicionários de
  digitação e valida com testes dele.
- O **lubu** lê os produtos de abordagens e de tópicos pelos ids da
  taxonomia dele (`lubu/data/taxonomy.yaml`).
- Ver [[ADR-0005 Versioned data products for popis and lubu]].
