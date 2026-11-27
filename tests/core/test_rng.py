from bonaparte.core.rng import Rng


def test_rng_given_seed_exposes_it() -> None:
    assert Rng(7).seed == 7


def test_rng_given_known_seed_matches_recorded_draws() -> None:
    rng = Rng(42)
    assert [rng.randint(1, 100) for _ in range(5)] == [82, 15, 4, 95, 36]


def test_rng_fork_given_known_seed_and_label_matches_recorded_seed() -> None:
    # sha256(b"42/sample"), first 8 bytes big-endian: stable across processes.
    assert Rng(42).fork("sample").seed == 11810490005246886786


def test_rng_fork_given_different_labels_gives_different_streams() -> None:
    rng = Rng(42)
    a, b = rng.fork("a"), rng.fork("b")
    assert a.seed != b.seed
    assert [a.randint(0, 10**9) for _ in range(5)] != [b.randint(0, 10**9) for _ in range(5)]


def test_rng_shuffle_given_list_permutes_in_place() -> None:
    items = list(range(50))
    Rng(1).shuffle(items)
    assert sorted(items) == list(range(50))
    assert items != list(range(50))


def test_rng_sample_given_k_returns_distinct_members() -> None:
    population = list(range(100))
    picked = Rng(3).sample(population, 10)
    assert len(picked) == 10
    assert len(set(picked)) == 10
    assert set(picked) <= set(population)


def test_rng_choice_given_sequence_returns_a_member() -> None:
    assert Rng(5).choice(["a", "b", "c"]) in {"a", "b", "c"}
