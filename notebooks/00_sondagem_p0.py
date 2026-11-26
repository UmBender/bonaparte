# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
# ---

# %% [markdown]
# # 00 — Sondagem dos dados (P0)
#
# Reproduz os números da P0 (`docs/reports/P0 Sondagem dos dados.md`) a partir
# dos arquivos já baixados em `data/p0/` (ignorado pelo git):
#
# - `meta/m00..m35.parquet`: metadados das 36 partições de
#   `open-r1/codeforces-submissions` (sem o código);
# - `part0.parquet`: a partição 0 inteira, com o código;
# - `api/`: respostas gravadas da API do Codeforces (`contest.status`,
#   `contest.ratingChanges`, `contest.list`).
#
# Exploratório: nenhum produto depende deste notebook. O que for reutilizado
# migra para `src/bonaparte/` com testes (ADR-0004).

# %%
import json
from datetime import UTC, datetime
from pathlib import Path

import duckdb
import matplotlib.pyplot as plt

P0 = Path("..") / "data" / "p0"
db = duckdb.connect()
_ = db.execute(f"create view meta as select * from '{P0}/meta/*.parquet'")

# %% [markdown]
# ## Tamanho e composição

# %%
db.sql(
    """select count(*) submissions, count(distinct contest) contests,
              count(distinct contest::varchar || problem_index) problems,
              avg((verdict = 'OK')::int) accepted_share,
              avg((lang like '%++%')::int) cpp_share
       from meta"""
)

# %% [markdown]
# ## Cobertura no tempo: o corte de 2022-03

# %%
contests = {c["id"]: c for c in json.loads((P0 / "api" / "contests.json").read_text())["result"]}
per_contest = db.sql("select contest, count(*) n from meta group by 1").fetchall()
points = sorted(
    (contests[c]["startTimeSeconds"], n)
    for c, n in per_contest
    if c in contests and contests[c].get("startTimeSeconds")
)
fig, ax = plt.subplots(figsize=(10, 3))
ax.scatter([datetime.fromtimestamp(t, tz=UTC) for t, _ in points], [n for _, n in points], s=4)
ax.set_yscale("log")
ax.set_ylabel("submissões no dataset por contest")
ax.axvline(datetime(2022, 4, 1, tzinfo=UTC), color="gray", ls="--")
ax.set_title("Cobertura do dataset por contest (linha: 2022-04-01)")
fig.tight_layout()

# %% [markdown]
# ## Junção com a API num contest (1043)

# %%
status = json.loads((P0 / "api" / "status-1043.json").read_text())["result"]
api_ids = {str(s["id"]) for s in status}
dataset_ids = {
    r[0]
    for r in db.sql(
        f"select submission_id from '{P0}/part0.parquet' where contestId = '1043'"
    ).fetchall()
}
{"dataset": len(dataset_ids), "matched": len(dataset_ids & api_ids)}
