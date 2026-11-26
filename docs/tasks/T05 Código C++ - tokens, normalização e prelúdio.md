---
id: T05
title: Código C++ - tokens, normalização e prelúdio
status: ready
wave: 0
branch: task/T05-cpp-code-model
depends_on: []
adrs: []
feature:
report: "[[P0 Sondagem dos dados]]"
product:
tags: [task]
---

# T05 Código C++ - tokens, normalização e prelúdio

## Goal

Transformar uma solução C++ em sequências comparáveis:

- **tokens**: palavra-chave, identificador, número, string, operador e
  diretiva;
- **linhas normalizadas** ("orações"), com os identificadores trocados
  por variáveis tipadas;
- o **prelúdio** de cada autor (o template colado) separado do que foi
  digitado na prova.

É a base dos estudos T07, T08 e T11. A mesma ideia já existe em
TypeScript no popis (`src/typing/mine/`), mas aqui é feita para milhões
de arquivos.

## Spec

Rascunho.

- **AC-1** — O tokenizador de C++ cobre:
  - comentários `//` e `/* */`;
  - strings e chars, inclusive raw strings `R"(...)"`;
  - diretivas `#define`, `#include` e `#ifdef`;
  - operadores com mais de um caractere (`<<=`, `->`, `::`, `...`);
  - números com sufixo (`1e9`, `1LL`, `0x3f`).

  Propriedade: concatenar os tokens com o espaço original devolve o texto
  sem os comentários.
- **AC-2** — A normalização troca cada identificador local por `$1`,
  `$2`… na ordem de aparição dentro da linha ou do bloco. Palavras-chave,
  nomes da STL (`vector`, `push_back`, `max`…) e macros conhecidas ficam
  como estão. Os números pequenos (0–10, `MOD`, `1e9+7`) ficam, e o resto
  vira `$N`. Propriedade: renomear as variáveis de uma linha não muda a
  forma normalizada.
- **AC-3** — O prelúdio de um autor é o bloco contíguo do topo do arquivo
  cujas linhas aparecem em pelo menos 50% das submissões dele (o limiar
  é parâmetro). Linhas genéricas (`{`, `}`, `int main() {`,
  `return 0;`) não definem o prelúdio sozinhas. Teste com autores
  sintéticos e templates conhecidos.
- **AC-4** — `typed_part(source, prelude)` devolve o código digitado e a
  contagem de caracteres e de teclas, em que o auto-indent não conta.
- **AC-5** — Desempenho: tokenizar 10 mil arquivos sintéticos de 2 KB em
  menos de 10 s numa máquina comum. É um teste marcado, fora do `check`
  se for lento; decidir na spec.

## Out of scope

- Python e Java (podem vir depois, num módulo irmão).
- Análise semântica ou parse completo de C++.

## Files owned

- `src/bonaparte/code/`
- `tests/code/`

## Subtasks (one commit each)

- [ ] spec · [ ] tests · [ ] models · [ ] behaviour · [ ] quality · [ ] docs

## Notas para o batch

- **Tamanho:** M.
- **Bloquear se:** nada previsto. Fixtures de código são escritas para o
  teste (ADR-0003).
- **Fatia menor aceitável:** AC-1 e AC-2, com o prelúdio numa task
  seguinte.

## Log
