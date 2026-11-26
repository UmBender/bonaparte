"""Only src/bonaparte/core/clock.py and core/rng.py may read real time or randomness."""

import re

from source_scan import SRC, code_lines, python_files

ALLOWED = {SRC / "core" / "clock.py", SRC / "core" / "rng.py"}
FORBIDDEN = re.compile(
    r"\bimport random\b|\bfrom random import\b|\brandom\.\w+\("
    r"|\btime\.(time|time_ns|perf_counter|perf_counter_ns|monotonic)\("
    r"|\bdatetime\.(now|utcnow|today)\(|\bdate\.today\("
    r"|\bnp\.random\b|\bnumpy\.random\b|\bsecrets\.|\bos\.urandom\("
)


def test_purity_given_src_outside_core_finds_no_real_clock_or_randomness() -> None:
    offenders = [
        f"{path.relative_to(SRC.parent.parent)}:{number}: {line.strip()}"
        for path in python_files(SRC)
        if path not in ALLOWED
        for number, line in code_lines(path)
        if FORBIDDEN.search(line)
    ]
    assert offenders == []


def test_purity_pattern_given_known_offenders_matches_each() -> None:
    samples = [
        "import random",
        "x = random.randint(1, 2)",
        "t = time.time()",
        "now = datetime.now()",
        "rng = np.random.default_rng(1)",
    ]
    assert all(FORBIDDEN.search(s) for s in samples)
