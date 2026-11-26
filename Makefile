# Quality gates and notebook helpers (AGENTS.md › Quality gates).
# Every target runs through uv, so the locked environment is always used.

UV ?= uv
RUN := $(UV) run --frozen

.PHONY: check typecheck lint format format-check test coverage fuzz notebooks-check lab sync fmt

check: typecheck lint format-check notebooks-check test

typecheck:
	$(RUN) mypy

lint:
	$(RUN) ruff check .

format-check:
	$(RUN) ruff format --check .

format fmt:
	$(RUN) ruff format .
	$(RUN) ruff check --fix .

notebooks-check:
	$(RUN) python scripts/check_notebooks.py

test:
	$(RUN) pytest

coverage:
	$(RUN) pytest --cov --cov-report=term-missing

fuzz:
	HYPOTHESIS_PROFILE=fuzz $(RUN) pytest

lab:
	$(RUN) jupyter lab notebooks/

sync:
	$(UV) sync --frozen
