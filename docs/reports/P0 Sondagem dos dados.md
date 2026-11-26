---
title: P0 Sondagem dos dados
task:
notebook: notebooks/00_sondagem_p0.py
products: []
corpus: "open-r1/codeforces-submissions (metadados das 36 partições) + API do Codeforces, 2026-11-26"
seed: 0
date: 2026-11-26
status: published
superseded_by:
tags: [report]
---

# P0 Sondagem dos dados

> **Pergunta.** Dá para estudar, com dados públicos e sem raspagem, como
> os melhores programadores do Codeforces escrevem código, do problema
> fácil ao difícil?
> **Resposta curta.** Dá, para o período de 2010 a março de 2022: o
> dataset aberto tem cerca de 99% dos ACs de participantes oficiais
> nesse período, e a API oficial dá autor, rating e tempo para 100% dos
> ids. Depois de 2022-03 o dataset quase não tem dados.

A sondagem nasceu como a ideia P0 da proposta *Estudo dos programadores
mais rápidos* do popis, que deu origem a este projeto.

## Dados

- **Dataset:** `open-r1/codeforces-submissions` (Hugging Face, ODC-By 4.0),
  36 partições Parquet, cerca de 5,5 GB. Baixei uma partição por vez e
  guardei só os metadados (`data/p0/meta/`). A partição 0 ficou inteira,
  com o código (`data/p0/part0.parquet`).
- **API:** respostas gravadas em `data/p0/api/`:
  - `contest.status` de 14 contests;
  - `contest.ratingChanges` de 8 contests;
  - `contest.list`.
- **Como reproduzir:** rodar `notebooks/00_sondagem_p0.py` sobre
  `data/p0/`. Os scripts originais estão em `data/p0/scripts/`.

## Método

1. Ler o esquema do dataset.
2. Casar os ids da partição 0 com `contest.status` e
   `contest.ratingChanges` em 8 contests rated de 2011 a 2019, com Div. 1,
   Div. 2 e rounds combinados.
3. Comparar a contagem do dataset com a da API em seis Div. 2, um por ano,
   de 2020 a 2025.
4. Estimar o tempo por problema e o efeito do template em 5 autores com
   rating de 3000 ou mais.

## Resultados

- **Tamanho e composição:**
  - 12.591.518 submissões, de 1.882 contests e 11.494 problemas;
  - 91% aceitas e 83% em C++;
  - as versões mais comuns são C++17 (GCC 7) com 3,3 milhões, C++14 com
    2,9 milhões e C++11 com 2,0 milhões;
  - C++20 tem só 161 mil.
- **O esquema não traz o autor.** Os campos são `submission_id`,
  `source`, `contestId`, `problem_index`, `programmingLanguage`,
  `verdict`, `testset`, `passedTestCount`, `timeConsumedMillis`,
  `memoryConsumedBytes`, `creationTimeSeconds` e `problem_id`.
- **A junção resolve.** 100% dos ids casaram com `contest.status`, que
  traz:
  - o handle;
  - o tipo de participante;
  - o `relativeTimeSeconds`;
  - o rating do problema.

  Em contests rated, `contest.ratingChanges` traz o `oldRating`, que é o
  rating do autor na data do contest. Contests unrated vêm vazios, como o
  1017.
- **Cobertura até 2022-03: quase completa.**
  - Nos 8 contests, 49.993 de 50.575 ACs em C++ de participantes oficiais
    estão no dataset (98,8%).
  - No contest 1372 (2020) são 27.721 no dataset contra 28.067 na API.
  - No contest 1542 (2021) são 19.777 contra 21.165.
- **Depois de 2022-03: quase nada.**
  - A mediana cai de cerca de 20 mil linhas por contest (2022-03) para
    cerca de 240 (2022-04).
  - No contest 1834 (2023) há 18 linhas contra 21.313 ACs, e no 2124
    (2025) não há nenhuma.
- **Volume do topo.** ACs em C++ no dataset, só nos 8 contests:

  | Autor | 800+ | 1300+ | 1800+ | 2300+ | 2800+ |
  |-------|-----:|------:|------:|------:|------:|
  | 3000+ | 47 | 31 | 39 | 19 | 11 |
  | 2400–2999 | 555 | 397 | 439 | 162 | 47 |
  | 1900–2399 | 4.267 | 3.072 | 2.872 | 277 | 32 |
  | 1600–1899 | 8.675 | 3.285 | 1.584 | 39 | 1 |
  | < 1600 | 20.623 | 2.816 | 696 | 7 | 0 |

  Os cerca de 1.700 contests até 2022-03 devem render dezenas de milhares
  de soluções de autores com 2400 ou mais. O que vale é a ordem de
  grandeza, não o número exato.
- **Tempo por problema.** Para autores com 2400 ou mais, em problemas de
  até 1400, o intervalo desde o AC anterior do mesmo autor tem mediana
  de:
  - 215 s no primeiro AC;
  - 261 s nos seguintes.

  As soluções têm cerca de 840 caracteres, com o template incluído.
- **Template.** Mediana de caracteres por solução, cortando as linhas que
  aparecem em mais da metade das submissões do autor:

  | Autor | Com template | Digitado |
  |-------|-------------:|---------:|
  | Um_nik | 1.213 | 592 |
  | Radewoosh | 1.939 | 447 |
  | Swistakk | 3.287 | 511 |
  | Benq | 2.425 | 1.277 |
  | ksun48 | 566 | 438 |

## Ameaças à validade

- **Tempo de solução não é tempo de digitação.** Ele soma leitura,
  raciocínio, digitação e depuração. Em problemas fáceis, para autores
  fortes, é a melhor aproximação disponível, mas é um teto.
- **A amostra de junção é pequena** (8 contests, todos da partição 0). A
  T04 refaz a medida para o corpus inteiro.
- **O corte do prelúdio só por frequência** também pega linhas genéricas
  (`{`, `}`, `int n;`, `return 0;`). É preciso combinar com a posição no
  arquivo (T05).
- **O período termina em 2022-03.** O corte é deliberado (ADR-0002): ele
  fica antes do ChatGPT e do código de IA nos contests. Mas os idiomas
  de C++20 ficam de fora.

## O que vira produto ou tópico

- O desenho do corpus (ADR-0002), as fontes (T02 e T03) e a junção (T04).
- O método do prelúdio (T05) e do intervalo entre ACs (T08).

## Perguntas abertas

- Que fração dos ACs vem de equipes (mais de um membro)? Elas ficam fora
  dos estudos individuais.
- O dataset de 2022-04 em diante, com cerca de 240 linhas por contest, é
  uma amostra de quê?
