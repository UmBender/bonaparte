---
title: Linhas de pesquisa
task:
date: 2026-11-26
status: decided
tags: [proposal]
---

# Linhas de pesquisa

O dono decidiu, em 2026-11-26, criar o bonaparte com quatro linhas de
pesquisa. Os resultados delas alimentam o popis (digitação) e o lubu
(tópicos de estudo e relatórios). Esta nota guarda o desenho de cada
linha. As tasks de base ([[Home]]) são o primeiro corte.

## Quem conta como "os melhores" e "os mais rápidos"

- **Por rating**, usando o rating do autor **na data do contest**
  (`contest.ratingChanges`, `oldRating`). As faixas são:
  - menos de 1600;
  - 1600–1899;
  - 1900–2399;
  - 2400–2999;
  - 3000 ou mais.
- **Faixas de problema:** 800–1200, 1300–1700, 1800–2200, 2300–2700 e
  2800 ou mais.
- **Por velocidade**, entre os autores com 2400 ou mais: a mediana do
  intervalo entre ACs consecutivos em problemas de rating até 1400. Num
  problema fácil, quem já é forte pensa pouco, então o tempo é quase só
  leitura e digitação.

## 1. Implementação ([[T07 Estudo - palavras, orações e idiomas]], [[T08 Estudo - velocidade de implementação]])

- **Unidades:**
  - **palavras**: tokens crus;
  - **orações**: linhas normalizadas, com os identificadores trocados por
    variáveis, como `for (int $i = 0; $i < $n; $i++)`;
  - **idiomas**: n-gramas de 2 a 12 tokens e blocos curtos que se repetem
    entre autores.
- **Sem o template.** As linhas do prelúdio de cada autor saem da contagem
  (T05), porque a frequência deve medir o que se **digita durante a
  prova**.
- **Ordenação** por frequência × teclas, por faixa de autor e de problema.
- **Velocidade:**
  - intervalo entre ACs;
  - caracteres digitados por minuto nos problemas fáceis;
  - tamanho do código;
  - densidade de macros;
  - estilo de E/S;
  - submissões erradas antes do AC.
- **Para o popis:**
  - o dicionário "CP" no Texto;
  - frases com pesos medidos no Código e na Rajada;
  - o relatório "seu estilo contra o do topo".

## 2. Solução ([[T09 Estudo - abordagens por problema]])

- **Pergunta:** dado um problema com milhares de ACs, que abordagens
  aparecem e qual se sobressai, por faixa de rating e por velocidade?
- **Dificuldade:** as tags do Codeforces são do **problema**, não da
  solução. A abordagem tem de ser inferida do código.
- **Método proposto:**
  1. traços estáticos baratos para todo o corpus: estruturas usadas, laços
     de busca binária, recursão, `priority_queue`, DSU, segment tree,
     tamanho e complexidade aparente;
  2. agrupamento das soluções de cada problema por esses traços;
  3. uma amostra de cada grupo rotulada por agente (`claude -p`/`agy -p`)
     com os ids da taxonomia do lubu, validada por amostragem manual.
- **Para o lubu:** tópicos e relatórios como "nos problemas de DP em árvore
  com rating 2000, o topo usa rerooting em 70% dos ACs".

## 3. Evolução ([[T10 Estudo - quem evoluiu rápido]])

- **Pergunta:** quem sobe de rating depressa muda o quê?
- **Método:**
  1. `user.rating` dá o histórico;
  2. definir o salto, por exemplo pelo menos +400 em até 6 meses e pelo
     menos 10 contests;
  3. comparar as janelas antes e depois do salto: tópicos resolvidos,
     velocidade, estilo, abordagens e taxa de erro.
- **Cuidados:**
  - **smurfs**: uma conta nova de alguém já forte parece um salto. É
    preciso filtrar pela performance nos primeiros contests;
  - **regressão à média**: quem caiu antes sobe depois;
  - **causalidade**: o estudo descreve o que mudou, não por que mudou;
  - **ADR-0003**: só agregados e pseudônimos.

## 4. Os melhores ([[T11 Estudo - casos dos historicamente fortes]])

- **Método:** para cerca de 10 autores do ranking de velocidade e de
  rating, mostrar:
  - o prelúdio;
  - os idiomas favoritos;
  - a velocidade por faixa de problema;
  - soluções normalizadas, do fácil ao difícil.

  Tudo contra a média da faixa.
- **Cuidado (ADR-0003):** os estudos de caso só podem citar trechos
  curtos, com o link da submissão.

## Fora de escopo, por enquanto

- Corpus depois de 2022-03 (ADR-0002).
- AtCoder e CodeNet como corpus de comparação (pode entrar por ADR).
- Medir digitação real (não há registro de teclas no corpus).
