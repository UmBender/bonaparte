"""Hypothesis profiles (AGENTS.md > Quality gates).

- `ci` (default, used by `make check` and `make coverage`): fixed seed, 200 examples.
- `fuzz` (`make fuzz`): 20 000 examples and a new seed each run. To replay a
  failure, run the test again with the `@reproduce_failure` line Hypothesis prints.
"""

import os

from hypothesis import HealthCheck, settings

settings.register_profile("ci", max_examples=200, derandomize=True, deadline=None)
settings.register_profile(
    "fuzz",
    max_examples=20_000,
    derandomize=False,
    deadline=None,
    suppress_health_check=[HealthCheck.too_slow],
)
settings.load_profile(os.environ.get("HYPOTHESIS_PROFILE", "ci"))
