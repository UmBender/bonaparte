---
id: Txx
title: <Title>
status: todo
wave: 0
branch: task/Txx-<slug>
depends_on: []
adrs: []
feature: "[[<Feature note>]]"
report: "[[<Report note>]]"
product: "[[<Product note>]]"
tags: [task]
---

# Txx <Title>

## Goal

One paragraph: what exists after this task that did not before.

## Spec

Acceptance criteria. Each one names the test(s) that prove it.

- **AC-1** — <behaviour>. *Test:* `tests/<module>/test_<file>.py` › `test_<subject>_given_<condition>_<result>`
- **AC-2** — …

## Out of scope

- …

## Files owned

- `src/bonaparte/…`
- `tests/…`

## Subtasks (one commit each)

- [ ] spec — `docs(Txx): …`
- [ ] tests — `test(Txx): …`
- [ ] models — `feat(Txx): …`
- [ ] behaviour — `feat(Txx): …`
- [ ] quality — `chore(Txx): …`
- [ ] docs — `docs(Txx): …`

## Notas para o batch

- **Tamanho:** S, M ou L, e onde está o grosso do trabalho.
- **Bloquear se:** o que exige o dono (decisão, credencial, checagem manual).
- **Fatia menor aceitável:** o que pode parar em `review` se o resto travar.

## Log

Surprises, deviations, bugs (cause and regression test), skipped steps
and why, and the `UNATTENDED CHOICE:` lines of batch runs.
