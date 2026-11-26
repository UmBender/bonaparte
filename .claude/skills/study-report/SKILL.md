---
name: study-report
description: Turn an analysis in the bonaparte repo (a jupytext notebook plus tested code in src/bonaparte/studies) into a reproducible report note in docs/reports — question, short answer, data, method, results with figures, threats to validity, and what becomes a product for popis or a topic for lubu. Use when asked to write, update or publish a study report, or at the docs step of a study task (T07–T11).
argument-hint: <task-id or report title, e.g. T07>
---

# study-report

Writes or updates the report for `$ARGUMENTS`. A report is the research
output of bonaparte: someone who reads only the report must understand the
question, trust the method and be able to reproduce every number.

Read first:

- `AGENTS.md`, sections *Regras deste projeto* and *Notebooks*;
- the task note (`docs/tasks/$ARGUMENTS *.md`), when there is one, and the
  report named in its `report:` field;
- `docs/templates/Report.md`;
- ADR-0003, for what may be quoted or published.

## Rules

1. **Every number is reproducible.** It comes from a notebook in
   `notebooks/` that imports tested code from `src/bonaparte/`, run on a
   named corpus version with a recorded seed. The report frontmatter
   names `notebook`, `corpus` and `seed`.
2. **No numbers that exist only in a notebook cell.** If the computation
   that produces a published number is not in `src/bonaparte/`, move it
   there with tests first. Use `implement-task` or a regression test, as
   the case requires.
3. **Figures** are saved by the notebook as SVG in
   `docs/reports/assets/<study>-<n>.svg` and embedded with
   `![[<file>.svg]]`. Each figure gets one sentence that says what it
   shows. Use the default matplotlib style with readable labels, and
   always put units on the axes.
4. **Threats to validity are mandatory.** At least cover:
   - sample bias (which contests, which period, which languages);
   - proxies, for example solve time ≠ typing time;
   - correlation is not causation;
   - for the risers study, smurfs and regression to the mean.
5. **Third-party data (ADR-0003):**
   - code snippets are short and linked to the submission;
   - risers appear only as pseudonyms;
   - no full solution of anyone appears.
6. **Language.** The report is in Portuguese, short and direct. Numbers
   use the Brazilian format (`12.591.518`, `98,8%`).
7. **What becomes product or topic.** End with concrete pointers:
   - for popis, which product and version, and which feature uses it;
   - for lubu, which taxonomy ids.

## Procedure

1. **Run the notebook from scratch** with
   `uv run jupytext --set-kernel python3 --to ipynb --execute notebooks/<NN_slug>.py`
   and check that it finishes without errors and writes the figures.
2. **Fill the report** from `docs/templates/Report.md`:
   - **question and short answer**: the main number goes in the short
     answer;
   - **data**: corpus version, window, filters, sample size and how to
     reproduce;
   - **method**: every choice that changes the result (bands, thresholds,
     normalization, seed);
   - **results**: tables and figures;
   - **threats to validity**;
   - **what becomes product or topic**;
   - **open questions**.
3. **Set the status.** Use `status: draft` until the owner reads it, then
   `published`. A report that a newer one replaces gets
   `status: superseded` and `superseded_by`. It is never deleted.
4. **Link it.** Put the report in `docs/Home.md` (under *Ponto de
   partida* or a *Relatórios* section) and in the task note.
5. **Commit** in the docs step of the task:
   `docs(<ID>): write <study> report`, with `Refs:` to the task note.
