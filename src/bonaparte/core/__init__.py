"""Deterministic core: the only place that may read the real clock or real randomness.

`clock.py` and `rng.py` (task T01) are the single sources of time and randomness;
everything else receives them injected (AGENTS.md > Regras deste projeto).
"""
