---
name: implement-task
description: Implement one task from docs/tasks (e.g. "T05") in the bonaparte repo following the SDD+TDD workflow of AGENTS.md — task branch, spec → failing tests → models → behaviour → quality → docs, one atomic commit per step, all quality gates green. Use whenever asked to implement, continue or finish a task by id.
argument-hint: <task-id, e.g. T05>
---

# implement-task

Implements task `$ARGUMENTS` end to end. The source of truth for the process
is `AGENTS.md` and the Obsidian vault in `docs/`. Read before starting:

- `AGENTS.md` — workflow, project rules, notebooks, tests, regression tests,
  gates, commits, decisions
- `docs/tasks/$ARGUMENTS *.md` — the task note (spec, files owned, subtasks)
- `docs/decisions/` — ADRs the task builds on (listed in its `adrs`)
- `docs/architecture/Pipeline de dados.md` — where the task sits in the
  pipeline
- `src/bonaparte/cli.py` — how a `bonaparte` subcommand is registered
  (`build_parser`)

## Hard rules

1. **Authorship**: commits are by the configured git user only. Never add
   `Co-Authored-By`, "Generated with", or any mention of an AI/agent to a
   commit message, branch name, PR or doc. Never pass `--author` or trailers.
2. **Tests before code**: the `test` commit comes before any commit that adds
   the code under test, and the new tests fail for the right reason.
3. **Never weaken a test** (AGENTS.md): no changed expectations, loosened
   assertions, deleted cases, `skip`/`xfail`, lower `max_examples`. A test
   that is wrong is fixed in its own `test(...)` commit with the reason.
4. **Files owned**: touch only files listed in the task note plus its own
   docs (task note, new ADRs, report). Needing another file means the plan
   is wrong: add it to *Files owned* with the reason in the *Log*, or stop
   and report.
5. **Never rewrite an accepted ADR.** New decisions → new
   `docs/decisions/ADR-$ARGUMENTS-<n> <Title>.md` from `docs/templates/ADR.md`.
6. **Deterministic core, no network in tests**: time and randomness come
   from `bonaparte.core` (`Clock`, `Rng`), injected; every sampling takes a
   seed that goes in the manifest. Network code lives only in
   `src/bonaparte/sources/`. Tests use synthetic data written in
   `tmp_path`, in-memory DuckDB and fake transports; never read
   `BONAPARTE_DATA`, `data/`, `$HOME` or the real corpus in a test, never
   call a real agent from a test.
7. **Third-party code** (ADR-0003) never enters git — not in `products/`,
   `tests/fixtures/` or reports beyond short quoted snippets with a link.
   Fixtures use code written for the test and fictitious handles.
   **Secrets** (`HF_TOKEN`) only from environment variables.
8. **Notebook explores, `src/` sustains** (ADR-0004): a product, corpus or
   published report number never depends on code that exists only in a
   notebook.
9. **No new dependency** without an ADR (and installing with `uv add` is
   the owner's call: ask, or block in a batch).
10. A pipe hides a gate's exit code: never trust the status of
    `make check | tail`. Run the gate without a pipe when you need its
    status, or judge it by the output (`passed`, no `error:`, no `FAIL`,
    no `Coverage failure`). Use one simple command per call (no `;`, `&&`).

## Procedure

0. **Preflight** — every `depends_on` task has `status: done`; the working
   tree is clean; `make check` is green on `main`; `uv sync --frozen` done.
1. **Branch** — `git switch -c task/$ARGUMENTS-<slug> main` (skip if already
   on it or in a dedicated worktree).
2. **Spec** (`docs`) — each `AC-n` names its test(s); new ADRs; set
   `status: in-progress`; fill *Files owned* and *Subtasks*.
   Commit `docs($ARGUMENTS): specify <topic> acceptance criteria`.
3. **Tests** (`test`) — unit and integration tests under
   `tests/<module>/test_*.py`; hypothesis properties in
   `tests/<module>/test_*_prop.py` for every parser, normalization, band or
   sampling (round trips, idempotence, monotonicity, same seed → same
   output); CLI tests that run `python -m bonaparte` with `BONAPARTE_DATA`
   pointing at `tmp_path`. Run `uv run --frozen pytest tests/<module>` and
   confirm they fail for the right reason.
   Commit `test($ARGUMENTS): add failing tests for <topic>`.
   **Bug fixes** follow AGENTS.md → *Testes de regressão*:
   `tests/regressions/test_<ID>_<slug>.py`, red before the fix, never deleted.
4. **Models** (`feat`) — dataclasses, protocols, type aliases, signatures,
   command registration; bodies raise `NotImplementedError("todo")`.
   `make typecheck` passes. Commit `feat($ARGUMENTS): add <types>`.
5. **Behaviour** (`feat`) — implement until `uv run --frozen pytest` is green.
   Commit `feat($ARGUMENTS): implement <behaviour>`.
6. **Quality** (`chore`/`refactor`) — `make check`, `make coverage` (raise
   `fail_under` in `pyproject.toml` when coverage rose, never lower it),
   `make fuzz`. Remove every `todo`.
   Commit `chore($ARGUMENTS): pass lint, format and coverage ratchet`
   (skip when nothing changed and say so in the *Log*).
7. **Docs** (`docs`) — tick the subtasks, fill the *Log* (deviations, why,
   gate results), set `status: review`. A study task also writes or updates
   its report with the `study-report` skill.
   Commit `docs($ARGUMENTS): record <topic> log`.
8. **Report** — branch, `git log --oneline main..`, gate results, deviations
   from the spec or *Files owned*, new ADRs and reports.

## Commit message template

```
<type>(<ID>): <imperative summary ≤ 72 chars>

<what and why, wrapped at 72>

Refs: docs/tasks/<ID> <Title>.md
```

Use `git commit -F -` with a heredoc.
