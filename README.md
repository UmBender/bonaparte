# bonaparte

Laboratório de dados sobre como programadores competitivos escrevem e
resolvem problemas, com dados do Codeforces de 2010 a 2022-03. Os
resultados viram relatórios (`docs/reports/`) e produtos versionados
(`products/`), consumidos pelo popis e pelo lubu.

```sh
uv sync --frozen
make check          # gates: mypy, ruff, notebooks, pytest
make lab            # JupyterLab em notebooks/
uv run bonaparte --version
```

Regras do projeto: `AGENTS.md`. Base de conhecimento: `docs/Home.md`.

Dados: o corpus vem de [`open-r1/codeforces-submissions`](https://huggingface.co/datasets/open-r1/codeforces-submissions)
(ODC-By 4.0) e da API oficial do Codeforces. Os dados crus nunca entram no
git.
