---
id: T10
title: Estudo - quem evoluiu rápido
status: todo
wave: 3
branch: task/T10-risers-study
depends_on: [T03, T04, T05]
adrs: ["[[ADR-0003 Third-party code and handles - what may be published]]"]
feature:
report: "[[Estudo 4 - O que muda em quem sobe rápido]]"
product:
tags: [task]
---

# T10 Estudo - quem evoluiu rápido

## Goal

Encontrar os usuários que subiram muito de rating em pouco tempo e
comparar o código e as escolhas deles antes e depois do salto: tópicos
resolvidos, velocidade, estilo, tentativas erradas e faixa dos
problemas. O estudo publica só agregados e pseudônimos (ADR-0003).

## Spec

Rascunho.

- **AC-1** — Um detector de salto sobre o histórico de `user.rating`
  (T03), com parâmetros: subida mínima (padrão +400), janela máxima
  (padrão 6 meses) e número mínimo de contests (padrão 10). Propriedades:
  - aumentar a subida mínima nunca acrescenta usuários;
  - o resultado não depende da ordem do histórico.
- **AC-2** — Um filtro de smurf: tira quem estreia com performance já
  alta (parâmetro) ou tem histórico curto demais antes do salto.
- **AC-3** — Um grupo de controle: usuários do mesmo rating inicial e da
  mesma época que **não** saltaram, sorteados com o `Rng` (T01).
- **AC-4** — Métricas antes e depois do salto, sobre o corpus v1 (T04 e
  T05), para os que saltaram e para o controle.
- **AC-5** — Pseudônimos estáveis (`riser-0007`), derivados de um hash
  com sal local que nunca vai para o git. Nenhum handle aparece em
  produto nem em relatório.
- **AC-6** — O relatório *Estudo 4 - O que muda em quem sobe rápido*, com
  o notebook `notebooks/40_evolucao.py`. A seção *Ameaças à validade*
  trata de regressão à média, viés de sobrevivência e causalidade.

## Out of scope

- Recomendações individuais (isso é papel do lubu, que pode usar os
  agregados).

## Files owned

- `src/bonaparte/studies/risers/`, `tests/studies/risers/`
- `src/bonaparte/sources/codeforces.py`, só se faltar algo do
  `user.rating` (registrar no *Log*)
- `notebooks/40_evolucao.py`, `docs/reports/Estudo 4 - O que muda em quem sobe rápido.md`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** L.
- **Bloquear se:** os limiares de salto e de smurf precisarem do dono e o
  plano não os tiver respondido.

## Log
