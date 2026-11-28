"""
Lab 6 - Code (line) coverage tests for marathon_registration.py
Run:
    coverage run -m pytest CodeCoverageTest_marathon_registration.py
    coverage report -m
"""
import pytest
from marathon_registration import entry_fee, start_wave, finisher_status


# ---------- Starter examples ----------
def test_10k_standard():
    assert entry_fee("10k", 30, False, False) == 800


def test_first_timer_wave():
    assert start_wave(None, "full") == "D"


# ---------- entry_fee: every line ----------
def test_entry_fee_unknown_race_raises():
    with pytest.raises(ValueError, match="unknown race"):
        entry_fee("ultra", 30, False, False)


def test_entry_fee_too_young_raises():
    with pytest.raises(ValueError, match="too young"):
        entry_fee("5k", 10, False, False)


def test_entry_fee_underage_for_long_distance_raises():
    with pytest.raises(ValueError, match="too young for this distance"):
        entry_fee("half", 16, False, False)


def test_entry_fee_all_discounts_and_tshirt():
    # full = 1800 -> early bird 1350 -> senior 675 -> + t-shirt 300
    assert entry_fee("full", 70, True, True) == 975


# ---------- start_wave: every line ----------
def test_start_wave_full_fast_is_a():
    assert start_wave(150, "full") == "A"


def test_start_wave_non_full_mid_is_b():
    assert start_wave(100, "10k") == "B"


def test_start_wave_slow_is_c():
    assert start_wave(300, "full") == "C"


# ---------- finisher_status: every line ----------
def test_finisher_status_disqualified():
    assert finisher_status(100, "full", 1) == "DSQ"


def test_finisher_status_full_finisher():
    assert finisher_status(300, "full", 0) == "finisher"


def test_finisher_status_half_dnf():
    assert finisher_status(200, "half", 0) == "DNF"


def test_finisher_status_short_race_finisher():
    assert finisher_status(60, "5k", 0) == "finisher"
