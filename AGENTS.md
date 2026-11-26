# bonaparte — laboratório de dados de programação competitiva

Estudo de **como programadores competitivos escrevem e resolvem
problemas**, sobre o Codeforces de 2010 a 2022-03, antes do código gerado
por IA. Há quatro linhas de pesquisa:

- implementação;
- abordagens de solução;
- quem evoluiu rápido;
- os historicamente fortes.

Os resultados viram **relatórios** no vault e **produtos versionados**
que o popis (treino de digitação) e o lubu (tutor e plano de estudos)
consomem.

Stack (ADR-0001): Python ≥ 3.13 com uv, DuckDB e Parquet, notebooks pela
jupytext (matplotlib e altair), e mypy strict, ruff, pytest, hypothesis e
pytest-socket nos gates.

## Onde as coisas ficam

- `docs/`: vault do Obsidian. Comece por `docs/Home.md`.
  - `docs/tasks/`: uma nota por task (`T<n> <Título>.md`). A nota é a fonte
    da verdade do status.
  - `docs/decisions/`: ADRs, append-only (ver *Decisões*).
  - `docs/architecture/`: pipeline, modelo de dados e uma nota por produto
    (`architecture/products/`).
  - `docs/reports/`: **os resultados da pesquisa**, um relatório por
    estudo, com as figuras em `docs/reports/assets/`.
  - `docs/proposals/`: perguntas abertas para o dono decidir.
  - `docs/templates/`: modelos de Task, ADR, Report, Product, Feature,
    Proposal e Tutorial.
- `src/bonaparte/core/`: relógio (`clock.py`), RNG com seed (`rng.py`),
  caminhos de dados e manifestos. **Só aqui** entram o relógio real e a
  aleatoriedade real.
- `src/bonaparte/sources/`: **toda a rede**, ou seja, o dataset do Hugging
  Face e a API do Codeforces, atrás de interfaces que os testes trocam por
  fixtures.
- `src/bonaparte/corpus/`: junção, janela, filtros, versões do corpus.
- `src/bonaparte/code/`: tokenizador e normalização de C++, prelúdio.
- `src/bonaparte/studies/<linha>/`: o código testado de cada estudo.
- `src/bonaparte/products/`: escrita e validação de produtos.
- `src/bonaparte/cli.py`: o comando `bonaparte`.
- `notebooks/NN_slug.py`: notebooks jupytext, em formato *percent*.
- `products/<nome>/v<N>/`: produtos versionados (dados, `schema.json`,
  `manifest.json`).
- `tests/`: espelha `src/bonaparte/` (`tests/code/test_tokenize.py`…), mais
  os testes globais (pureza, rede, testes pulados, CLI) e
  `tests/fixtures/`.
- `tests/regressions/`: um arquivo por bug corrigido.
- `scripts/`: utilitários dos gates (por exemplo `check_notebooks.py`).
- `data/` (ignorado pelo git): dados locais no desenvolvimento. O padrão é
  `BONAPARTE_DATA`, ou `~/.local/share/bonaparte`. `data/p0/` guarda a
  sondagem P0.

## Comandos

| Comando | O que faz |
|---------|-----------|
| `uv sync --frozen` | instala o ambiente travado (`uv.lock`) |
| `make check` | os gates: mypy, ruff check, ruff format --check, notebooks, pytest |
| `make coverage` | pytest com cobertura; falha abaixo de `fail_under` |
| `make fuzz` | hypothesis com 20 mil exemplos e seed nova |
| `make format` | formata e corrige o que o ruff corrige sozinho |
| `make lab` | abre o JupyterLab em `notebooks/` |
| `uv run bonaparte --help` | o CLI |

## Skills de agente

- **`implement-task`** (`/implement-task T01`): implementa uma task de
  `docs/tasks/` seguindo o fluxo abaixo, com um commit por passo.
- **`study-report`** (`/study-report T07`): transforma uma análise
  (notebook mais código testado) num relatório reproduzível em
  `docs/reports/`.
- **`batch-tasks`**: roda várias tasks sem ninguém no teclado, por exemplo
  à noite.
  1. `/batch-tasks plan T01 T05 …`, com o dono presente: resolve as
     decisões, aprova os comandos e grava `.batch/` (ignorado pelo git).
  2. No terminal: `.claude/skills/batch-tasks/batch.sh check` e
     `tmux new -d -s bonaparte-batch '.claude/skills/batch-tasks/batch.sh run'`.
  3. De manhã: `batch.sh report` e `/batch-tasks triage`. As tasks param em
     `review`; o merge é feito depois, como sempre.

## Idioma

- Código, identificadores, nomes de teste e mensagens de commit: inglês.
- Notas do vault (`docs/`), inclusive relatórios, e o markdown dos
  notebooks: português.

## Regras deste projeto

- **Núcleo determinístico.** Junção, filtros, contagens, amostragens e
  produtos são funções testadas **sem rede**. Tempo e aleatoriedade são
  injetados (`Clock`, `Rng`). Toda amostragem tem seed, e a seed vai no
  manifesto.
- **Rede só em `src/bonaparte/sources/`**, com:
  - 1 chamada a cada 2 s na API do Codeforces;
  - downloads inteiros e retomáveis do Hugging Face;
  - cache imutável;
  - User-Agent genérico, sem dados do dono.

  Nada de raspar páginas (ADR-0002).
- **Janela do corpus: até 2022-03-31.** O corte é deliberado, antes da IA
  generativa (ADR-0002). Uma mudança de janela é um ADR novo e uma versão
  nova do corpus.
- **Código de terceiros nunca entra no git** (ADR-0003): nem em
  `products/`, nem em fixtures, nem em relatórios, a não ser trechos
  curtos citados com link. Produtos levam só agregados e idiomas curtos
  vistos em pelo menos K autores. Os estudos de evolução usam só
  pseudônimos.
- **Notebook explora, `src/` sustenta** (ADR-0004). Um produto, um corpus
  ou um número de relatório publicado nunca depende de código que só
  existe num notebook. A lógica migra para `src/bonaparte/` com testes, e
  o notebook passa a importá-la.
- **Integração por arquivos** (ADR-0005). O bonaparte não importa código
  nem escreve nos repositórios do popis e do lubu. Ele publica
  `products/<nome>/v<N>/`, imutável depois de publicado. Abordagens e
  tópicos usam os ids de `lubu/data/taxonomy.yaml`.
- **Segredos** (por exemplo `HF_TOKEN`) só por variável de ambiente.
  Nunca em git, fixture, log ou manifesto.

## Notebooks

- Um notebook é `notebooks/NN_slug.py` em formato *percent* da jupytext,
  pareado com um `.ipynb` local que guarda as saídas e é ignorado pelo
  git (`jupytext.toml`). Crie com `uv run jupytext --to py:percent` ou
  abra o `.py` no JupyterLab (`make lab`).
- A numeração segue a linha de pesquisa:
  - `00`: sondagens;
  - `10`: implementação;
  - `20`: velocidade;
  - `30`: abordagens;
  - `40`: evolução;
  - `50`: casos.
- O gate `scripts/check_notebooks.py` verifica três coisas: o nome, o
  cabeçalho jupytext e que nenhum `.ipynb` está versionado. O ruff
  também passa nos notebooks.
- Para executar sem abrir o Jupyter:
  `uv run jupytext --set-kernel python3 --to ipynb --execute notebooks/NN_slug.py`.
- Figuras de relatório são salvas em `docs/reports/assets/` como SVG, com
  nome `<estudo>-<n>.svg`.

## Fluxo de uma task (SDD + TDD)

O spec é escrito antes do código, e os testes são escritos e commitados
**antes** do código que os faz passar.

Status: `todo` → `ready` → `in-progress` → `review` → `done`
(ou `rolled-back`). Uma task fica `ready` quando todas as `depends_on`
estão `done`.

Cada passo é um commit:

1. **Branch**: `git switch -c task/<ID>-<slug> main`.
2. **Spec** (`docs`): cada critério `AC-n` da nota nomeia o(s) teste(s) que
   o provam. Decisões novas de arquitetura viram ADRs. O status vai para
   `in-progress`.
3. **Testes** (`test`): um ou mais testes para cada `AC-n`. Rode-os e
   confirme que falham **pelo motivo certo** (comportamento ausente, não
   erro de digitação). Este commit é vermelho de propósito.
4. **Modelos** (`feat`): tipos, dataclasses, protocolos e assinaturas. Os
   corpos podem lançar `NotImplementedError("todo")`. O mypy passa; os
   testes de comportamento ainda falham.
5. **Comportamento** (`feat`): implemente até todos os testes passarem.
6. **Qualidade** (`refactor`/`chore`): `make check` e `make coverage`
   verdes. Refatore sem mudar comportamento e remova todo `todo` deixado
   no passo 4.
7. **Docs** (`docs`): marque os subtasks e preencha o *Log* da nota. O
   status vai para `review`, e os ADRs são atualizados. Uma task de
   estudo também entrega o relatório (skill `study-report`).

Pule um passo só se ele não produzir nada (por exemplo, uma task sem
modelos novos) e diga o porquê no *Log* da nota.

Depois do review, o merge na `main` é `git merge --no-ff`, seguido de um
commit `docs: integrate <ID>` que põe o status em `done`.

Regras:

- `main` está sempre verde. Commits vermelhos só existem em branches de task
  (passos 3–4).
- Precisou de algo fora do spec? Pare e corrija a nota da task antes.
- Ao terminar, informe a branch, os commits (`git log --oneline main..`), o
  resultado de `make check` e `make coverage` e qualquer desvio do spec.

## Testes

### Camadas

| Camada | Ferramenta | Onde | Para quê |
|--------|------------|------|----------|
| Unitário | pytest | `tests/<módulo>/test_*.py` | funções puras: tokenizador, normalização, faixas, intervalos, contagens |
| Propriedade | hypothesis | `tests/<módulo>/test_*_prop.py` | invariantes sobre muitas entradas (ida e volta, idempotência, monotonicidade, determinismo por seed) |
| Integração | pytest + DuckDB | `tests/<módulo>/test_*.py` | Parquet sintético escrito no teste, DuckDB em memória, fontes com transporte falso |
| CLI | pytest + `subprocess` | `tests/test_cli*.py` | o comando `bonaparte` de verdade, em pasta temporária, com `BONAPARTE_DATA` apontando para ela |
| Produto | pytest | `tests/test_products_contract.py` | todo produto bate com o schema e respeita o ADR-0003 |
| Regressão | pytest | `tests/regressions/` | um arquivo por bug corrigido, para sempre |

### Regras para escrever testes

- Nome no formato `test_<sujeito>_given_<condição>_<resultado>`, por
  exemplo `test_prelude_given_shared_header_excludes_it_from_typed_part`.
  Estrutura Arrange–Act–Assert.
- **Determinismo.** Toda aleatoriedade vem do `Rng` com seed, e todo tempo
  vem do `Clock` injetado. O hypothesis roda com o perfil `ci`
  (`derandomize=True`) no `check` e na `coverage`. Um teste que passa às
  vezes é um bug: corrija a causa, não tente de novo.
- **Pureza verificada.** `tests/test_purity.py` falha se `random`,
  `time.time`, `datetime.now`, `np.random` ou semelhantes aparecerem em
  `src/bonaparte/` fora de `core/clock.py` e `core/rng.py`.
- **Nada de rede nos testes.** O pytest-socket bloqueia sockets em todo
  teste. `tests/test_network.py` falha se um módulo fora de `sources/`
  importar rede, ou se um teste citar uma URL real. Respostas gravadas
  ficam em `tests/fixtures/`, reduzidas, com handles fictícios e sem
  código de terceiros.
- **Nada do mundo real nos testes.** Nunca ler `BONAPARTE_DATA`, `data/`,
  `$HOME` ou o corpus real. Use `tmp_path` e dados sintéticos.
- **Propriedades.** Todo parser, normalização, cálculo de faixa ou
  amostragem tem um teste de propriedade.
- Teste pelo comportamento público, não por detalhes internos.
- **Nunca enfraqueça um teste para ele passar.** Isso inclui trocar o
  valor esperado, afrouxar uma asserção, apagar um caso, marcar como
  `skip` ou `xfail` ou reduzir `max_examples`. Se o teste estiver errado,
  explique no *Log* da task e corrija em commit próprio, antes da mudança
  de código.
- `skip`, `skipif`, `xfail` e `importorskip` nunca são commitados:
  `tests/test_focused.py` falha com eles. Avisos viram erro
  (`filterwarnings = ["error"]`).

### Testes de regressão

Todo bug corrigido ganha um teste de regressão escrito **antes** da
correção. Isso vale para bugs achados num notebook, por um teste de
propriedade, em revisão ou durante outra task. Um bug sem task ganha uma
nota nova em `docs/tasks/` (para ter um `<ID>`) e a branch `fix/<slug>`.

1. **Reproduza.** Anote o comando, a seed, a versão do corpus e o dado
   de entrada.
2. **Reduza ao mínimo.**
   - Falha de propriedade: use o exemplo reduzido que o hypothesis
     imprime.
   - Bug em tokenizador, normalização ou junção: guarde o **caso literal**
     (um trecho de código escrito para o teste, uma linha de API
     fictícia), não só a seed.
3. **Escreva o teste.** Crie `tests/regressions/test_<ID>_<slug>.py`. O
   arquivo começa com uma docstring que descreve o bug em uma frase e diz
   o que deveria acontecer. Os dados ficam inline.
4. **Confirme que falha** pelo motivo do bug e commite vermelho:
   `test(<ID>): add regression test for <bug>`.
5. **Corrija** no passo de comportamento: `fix(<ID>): <correção>`.
6. **Registre** no *Log* da task: o bug, a causa e o nome do teste.

Testes de regressão **nunca são apagados nem afrouxados**.

### Quality gates

`make check` é o comando único. Ele roda, em ordem:

| Gate | Comando | Precisa |
|------|---------|---------|
| Tipos | `mypy` (strict, `src`, `tests`, `scripts`) | zero erros |
| Lint | `ruff check .` | zero erros, notebooks incluídos |
| Formato | `ruff format --check .` | sem diff |
| Notebooks | `python scripts/check_notebooks.py` | nomes, cabeçalho jupytext, nenhum `.ipynb` versionado |
| Testes | `pytest` | tudo passa, sem rede, sem skip/xfail, avisos são erro |

Fora do `check`:

- `make coverage`: `fail_under` em `[tool.coverage.report]`. A cobertura
  só sobe: quando subir, atualize o limiar; baixar exige um ADR.
- `make fuzz`: o hypothesis com o perfil `fuzz` (20 mil exemplos, seed
  nova). Para reproduzir uma falha, use o `@reproduce_failure` que ele
  imprime.

### Definition of Done

- [ ] Todo `AC-n` tem pelo menos um teste passando.
- [ ] Todo bug corrigido tem um teste em `tests/regressions/`, commitado
      vermelho antes da correção.
- [ ] Todo parser, normalização ou cálculo novo tem seu teste de
      propriedade.
- [ ] Nenhum teste usa rede, dados reais ou um agente real.
- [ ] `make check` verde no último commit da branch.
- [ ] `make coverage` verde, e a cobertura não caiu.
- [ ] Decisões novas de arquitetura registradas como ADRs.
- [ ] Task de estudo: relatório com pergunta, método, ameaças à validade e
      como reproduzir.
- [ ] Um commit por passo, seguindo *Commits*.
- [ ] Nota da task com status `review` e *Log* preenchido.

## Commits

Conventional Commits, com o id da task como escopo e um commit por passo do
fluxo:

```
<type>(<ID>): <resumo no imperativo, até 72 caracteres>

<opcional: o quê e por quê, quebrado em 72>

Refs: docs/tasks/<ID> <Título>.md
```

- Tipos: `docs` (spec, docs, relatórios), `test` (testes, regressão),
  `feat` (modelos, comportamento), `fix` (correção de bug),
  `refactor`/`chore` (qualidade), `revert` (rollback).
- Branches: `task/<ID>-<slug>` e `fix/<slug>`. Integre na `main` com
  `git merge --no-ff`.
- **Autoria: os commits são só do usuário (o git user configurado).** Nunca
  adicione `Co-Authored-By`, "Generated with" ou qualquer menção a IA ou
  agente em commits, branches, PRs ou docs. Não use `--author` nem trailers.
- Nunca reescreva o histórico da `main`: sem force-push e sem squash.

## Decisões

Decisões de arquitetura são ADRs em `docs/decisions/`, feitos a partir de
`docs/templates/ADR.md`. O conjunto é um log **append-only**:

- Um ADR `accepted` nunca tem *Context*, *Decision* ou *Consequences*
  reescritos. Só mudam o `status` e os campos `superseded_by`/`reverted_by`.
- Mudar uma decisão é escrever um ADR novo com `amends`, `supersedes` ou
  `reverts` apontando para o antigo. Um rollback é um ADR `kind: rollback`
  junto com um commit `revert(...)`.
- Ids: `ADR-NNNN` para as decisões de fundação, `ADR-<task>-<n>` para as
  que nascem dentro de uma task.
- Status: `proposed` → `accepted` → (`superseded` | `reverted`).
- Uma dependência nova (pacote Python) exige um ADR, e instalar
  (`uv add`) é decisão do dono.
