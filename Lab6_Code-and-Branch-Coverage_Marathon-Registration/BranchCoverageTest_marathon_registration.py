"""
Lab 6 - Branch coverage tests for marathon_registration.py
Every decision is exercised both True and False, including the boundary values.
Run:
    coverage run --branch -m pytest BranchCoverageTest_marathon_registration.py
    coverage report -m
"""
import pytest
from marathon_registration import entry_fee, start_wave, finisher_status


# ---------- entry_fee: validation branches ----------
def test_unknown_race_raises():
    with pytest.raises(ValueError, match="unknown race"):
        entry_fee("ultra", 30, False, False)


@pytest.mark.parametrize("age", [0, 11])
def test_under_12_raises(age):
    with pytest.raises(ValueError, match="^too young$"):
        entry_fee("5k", age, False, False)


def test_age_12_allowed_for_short_race():
    assert entry_fee("5k", 12, False, False) == 500


@pytest.mark.parametrize("race", ["half", "full"])
def test_under_18_long_distance_raises(race):
    with pytest.raises(ValueError, match="too young for this distance"):
        entry_fee(race, 17, False, False)


@pytest.mark.parametrize("race, expected", [("half", 1200), ("full", 1800)])
def test_age_18_allowed_for_long_distance(race, expected):
    assert entry_fee(race, 18, False, False) == expected


@pytest.mark.parametrize("race", ["5k", "10k"])
def test_teenager_allowed_in_short_races(race):
    # race in ("half", "full") is False, so the age < 18 check is skipped
    assert entry_fee(race, 15, False, False) == {"5k": 500, "10k": 800}[race]


# ---------- entry_fee: pricing branches ----------
@pytest.mark.parametrize(
    "race, base", [("5k", 500), ("10k", 800), ("half", 1200), ("full", 1800)]
)
def test_base_fee_for_every_race(race, base):
    assert entry_fee(race, 30, False, False) == base


@pytest.mark.parametrize(
    "race, expected", [("5k", 375), ("10k", 600), ("half", 900), ("full", 1350)]
)
def test_early_bird_discount_true(race, expected):
    assert entry_fee(race, 30, True, False) == expected


def test_early_bird_false_means_no_discount():
    assert entry_fee("10k", 30, False, False) == 800


def test_age_64_gets_no_senior_discount():
    assert entry_fee("10k", 64, False, False) == 800


def test_age_65_gets_senior_discount():
    assert entry_fee("10k", 65, False, False) == 400


def test_senior_discount_uses_integer_division():
    # 500 -> early bird 375 -> senior 375 // 2 = 187
    assert entry_fee("5k", 65, True, False) == 187


def test_tshirt_true_adds_300():
    assert entry_fee("10k", 30, False, True) == 1100


def test_tshirt_false_adds_nothing():
    assert entry_fee("10k", 30, False, False) == 800


def test_all_options_together():
    # full 1800 -> early 1350 -> senior 675 -> + t-shirt 300
    assert entry_fee("full", 70, True, True) == 975


# ---------- start_wave ----------
@pytest.mark.parametrize("race", ["5k", "10k", "half", "full"])
def test_no_best_time_is_wave_d(race):
    assert start_wave(None, race) == "D"


@pytest.mark.parametrize(
    "best, expected",
    [
        (150, "A"),   # well inside the A limit
        (180, "A"),   # 180 * 4 == 240 * 3  -> boundary, still A
        (181, "B"),   # just over the A limit
        (240, "B"),   # boundary of B (<= cutoff)
        (241, "C"),   # just over the cutoff
    ],
)
def test_start_wave_full_marathon(best, expected):
    assert start_wave(best, "full") == expected


@pytest.mark.parametrize(
    "best, expected",
    [
        (60, "A"),
        (90, "A"),    # 90 * 4 == 120 * 3 -> boundary, still A
        (91, "B"),
        (120, "B"),   # boundary of B
        (121, "C"),
    ],
)
@pytest.mark.parametrize("race", ["5k", "10k", "half"])
def test_start_wave_non_full_races(race, best, expected):
    assert start_wave(best, race) == expected


# ---------- finisher_status ----------
@pytest.mark.parametrize("race", ["5k", "10k", "half", "full"])
def test_any_missed_checkpoint_is_dsq(race):
    assert finisher_status(10, race, 1) == "DSQ"


def test_dsq_takes_priority_over_time_limit():
    assert finisher_status(1000, "full", 3) == "DSQ"


@pytest.mark.parametrize(
    "race, limit",
    [("full", 360), ("half", 180), ("5k", 90), ("10k", 90)],
)
def test_finisher_at_limit(race, limit):
    assert finisher_status(limit, race, 0) == "finisher"


@pytest.mark.parametrize(
    "race, limit",
    [("full", 360), ("half", 180), ("5k", 90), ("10k", 90)],
)
def test_dnf_just_over_limit(race, limit):
    assert finisher_status(limit + 1, race, 0) == "DNF"
