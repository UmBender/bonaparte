---
id: T01
title: Núcleo determinístico e diretório de dados
status: review
wave: 0
branch: task/T01-deterministic-core
depends_on: []
adrs: ["[[ADR-T01-1 Run manifest format]]", "[[ADR-0001 Python with uv, DuckDB, Parquet and jupytext notebooks]]", "[[ADR-0002 Corpus - Codeforces until 2022-03 from the open dataset and the official API]]"]
feature:
report:
product:
tags: [task]
---

# T01 Núcleo determinístico e diretório de dados

## Goal

Criar as únicas fontes de tempo, aleatoriedade e caminhos de dados do
projeto, todas injetáveis:

- `Clock`;
- `Rng` com seed;
- `DataDir`, que resolve `BONAPARTE_DATA`;
- um helper de manifesto, que grava versão do código, seed, data e
  entradas com hash.

Todo módulo seguinte (fontes, corpus, estudos, produtos) recebe essas
peças e nunca lê o mundo real por conta própria.

## Spec

Os testes citados ficam em `tests/core/` e `tests/test_cli.py`.

- **AC-1** — `Clock` é um `Protocol` com `now() -> datetime`, sempre com
  fuso e em UTC.
  - `SystemClock` lê o relógio real; `src/bonaparte/core/clock.py` é o
    único arquivo que faz isso (`tests/test_purity.py`).
  - `FixedClock(at)` devolve sempre o mesmo instante. `ManualClock(start)`
    avança com `advance(delta)` e recusa delta negativo.
  - Um `datetime` sem fuso é recusado (`ValueError`); um com outro fuso é
    convertido para UTC.

  Testes: `test_system_clock_given_now_returns_aware_utc_between_reads`,
  `test_fixed_clock_given_repeated_calls_returns_same_instant`,
  `test_fixed_clock_given_offset_timezone_converts_to_utc`,
  `test_fixed_clock_given_naive_datetime_raises`,
  `test_manual_clock_given_advance_moves_now_forward`,
  `test_manual_clock_given_negative_delta_raises`,
  `test_manual_clock_given_naive_start_raises`; propriedade
  `test_manual_clock_given_nonnegative_advances_never_goes_back`.
- **AC-2** — `Rng(seed)` encapsula `random.Random`, expõe `seed` e tem
  `randint`, `choice`, `sample`, `shuffle` (no lugar) e `fork(label)`.
  - O `fork` deriva a seed filha de `sha256(seed, label)`, estável entre
    processos e versões do Python (não usa `hash()`), e não consome o
    estado do pai.
  - `rng.py` é o outro único arquivo com aleatoriedade real.

  Testes: `test_rng_given_seed_exposes_it`,
  `test_rng_given_known_seed_matches_recorded_draws`,
  `test_rng_fork_given_known_seed_and_label_matches_recorded_seed`,
  `test_rng_fork_given_different_labels_gives_different_streams`,
  `test_rng_shuffle_given_list_permutes_in_place`,
  `test_rng_sample_given_k_returns_distinct_members`,
  `test_rng_choice_given_sequence_returns_a_member`; propriedades
  `test_rng_given_same_seed_gives_same_sequence`,
  `test_rng_fork_given_same_seed_and_label_gives_same_sequence`,
  `test_rng_fork_given_parent_draws_is_unaffected`,
  `test_rng_fork_given_fork_does_not_advance_parent`.
- **AC-3** — `DataDir.resolve(explicit, env, home)` resolve a raiz dos
  dados nesta ordem:
  1. o argumento explícito;
  2. `BONAPARTE_DATA`, se não for vazia;
  3. `$XDG_DATA_HOME/bonaparte`, se for absoluto (regra do XDG);
  4. `~/.local/share/bonaparte`.

  `env` e `home` são injetáveis; por padrão valem `os.environ` e
  `Path.home()`. `layout()` lista as pastas sem criá-las
  (`raw/hf`, `raw/cf`, `corpus`, `cache`). `raw_hf()`, `raw_cf()`,
  `corpus(version)` e `cache()` criam a pasta sob demanda e a devolvem.
  A versão do corpus segue `v<N>`, com N ≥ 1; outra coisa é `ValueError`
  (evita sair da raiz com `..`).

  Testes: `test_data_dir_given_explicit_path_wins_over_env`,
  `test_data_dir_given_env_var_wins_over_xdg`,
  `test_data_dir_given_empty_env_var_falls_back_to_xdg`,
  `test_data_dir_given_xdg_data_home_uses_bonaparte_under_it`,
  `test_data_dir_given_relative_xdg_falls_back_to_home`,
  `test_data_dir_given_nothing_uses_home_local_share`,
  `test_data_dir_given_defaults_reads_process_env`,
  `test_data_dir_layout_given_fresh_root_creates_nothing`,
  `test_data_dir_given_accessors_creates_folders_on_demand`,
  `test_data_dir_corpus_given_invalid_version_raises`; propriedade
  `test_data_dir_corpus_given_version_accepts_only_v_n`.
- **AC-4** — `Manifest` (dataclass imutável) guarda `package_version`,
  `git_commit`, `seed`, `created_at` (do `Clock`), `params` (JSON livre) e
  `inputs` (`InputFile(path, sha256)`), conforme o
  [[ADR-T01-1 Run manifest format]].
  - `build_manifest(clock, seed, params, inputs, base)` faz o hash das
    entradas, grava os caminhos relativos a `base` em POSIX e ordenados, e
    recusa entrada fora de `base`.
  - `git_commit(directory)` devolve o commit de `HEAD`, ou `"unknown"`
    fora de um repositório ou sem `git` instalado.
  - `write_manifest` grava de forma atômica (temporário na mesma pasta e
    `os.replace`): se falhar, o arquivo antigo fica intacto e não sobra
    temporário. `read_manifest` recusa um `format` desconhecido.

  Testes: `test_build_manifest_given_inputs_records_sorted_relative_sha256`,
  `test_build_manifest_given_input_outside_base_raises`,
  `test_build_manifest_given_clock_records_its_instant`,
  `test_git_commit_given_repository_returns_head_sha`,
  `test_git_commit_given_plain_directory_returns_unknown`,
  `test_git_commit_given_missing_git_returns_unknown`,
  `test_write_manifest_given_path_writes_sorted_json_with_format`,
  `test_write_manifest_given_failure_keeps_old_file_and_no_temp`,
  `test_write_manifest_given_replace_failure_removes_temp`,
  `test_read_manifest_given_unknown_format_raises`; propriedade
  `test_manifest_given_write_then_read_returns_same_manifest`.
- **AC-5** — `bonaparte paths [--data-dir DIR]` imprime a raiz resolvida e
  as subpastas de `layout()`, uma por linha (`nome  caminho`), sem criar
  nada.

  Testes: `test_cli_paths_given_data_dir_flag_prints_layout`,
  `test_cli_paths_given_env_var_prints_layout_in_subprocess`.

## Out of scope

- Download, cache HTTP, limite de chamadas (T02, T03).

## Files owned

- `src/bonaparte/core/` (`clock.py`, `rng.py`, `paths.py`, `manifest.py`)
- `src/bonaparte/cli.py`
- `tests/core/`, `tests/test_cli.py`
- `docs/decisions/ADR-T01-1 Run manifest format.md`

## Subtasks (one commit each)

- [x] spec — `docs(T01): specify deterministic core acceptance criteria`
- [x] tests — `test(T01): add failing tests for clock, rng, paths and manifest`
- [x] models — `feat(T01): add core interfaces`
- [x] behaviour — `feat(T01): implement clock, rng, data dir and manifest`
- [x] quality — `chore(T01): pass lint, format and coverage ratchet`
- [x] docs — `docs(T01): record deterministic core log`

## Notas para o batch

- **Tamanho:** S.
- **Bloquear se:** nada previsto.
- **Fatia menor aceitável:** AC-1 a AC-3, com o manifesto numa task
  seguinte.

## Log

### 2026-11-26 — implementação

- Branch `task/T01-deterministic-core`, um commit por passo do fluxo.
- **ADR novo:** [[ADR-T01-1 Run manifest format]] (JSON ordenado com
  `format: 1`, entradas relativas a uma base, commit via `git rev-parse`,
  gravação atômica).
- **Desvios do rascunho:**
  - `DataDir.resolve` recebe `env` e `home` injetáveis, para os testes
    não lerem o ambiente real. `BONAPARTE_DATA` vazia conta como ausente e
    `XDG_DATA_HOME` relativo é ignorado, como manda o XDG.
  - `layout()` lista as pastas sem criá-las; só os acessores criam. Assim
    `bonaparte paths` não escreve nada no disco.
  - A versão do corpus é validada (`v<N>`, N ≥ 1), para `corpus("..")`
    não sair da raiz.
  - Os caminhos das entradas no manifesto são relativos a `base`, para não
    vazar o `$HOME` do dono num manifesto versionado (ADR-0003).
  - `bonaparte paths` ganhou `--data-dir`, que é o "argumento explícito"
    do AC-3 no CLI.
- **Testes fora do rascunho:** `test_rng_choice_given_sequence_returns_a_member`
  (entrou com os testes vermelhos) e
  `test_write_manifest_given_replace_failure_removes_temp` (entrou no
  passo de qualidade, quando a cobertura apontou a limpeza do temporário
  sem teste). Os dois estão citados no Spec.
- **Correções no Spec:** "`random.py`" virou "`rng.py`" no AC-2.
- **Gates no último commit:** `make check` verde (59 testes);
  `make coverage` 100% (`fail_under = 100`, sem mudança); `make fuzz`:
  verde (59 testes, 20 mil exemplos, 3 min 24 s).

