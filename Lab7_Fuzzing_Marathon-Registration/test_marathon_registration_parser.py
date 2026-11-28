"""
Lab 7 - Fuzz tests (Hypothesis) for marathon_registration_parser.py

Property under test: none of the three functions may ever crash, whatever
they are fed (random Unicode text, empty strings, None, ...).

Run:
    pytest test_marathon_registration_parser.py
"""
from hypothesis import given, strategies as st
from marathon_registration_parser import format_bib_name, parse_finish_time, average_split


# ---------- 1. "No crash" properties (fuzzing with random text and None) ----------
@given(st.text() | st.none())
def test_format_bib_name_no_crash(s):
    try:
        format_bib_name(s)
    except Exception as e:
        assert False, f"format_bib_name crashed with: {e!r} on input {s!r}"


@given(st.text() | st.none())
def test_parse_finish_time_no_crash(s):
    try:
        parse_finish_time(s)
    except Exception as e:
        assert False, f"parse_finish_time crashed with: {e!r} on input {s!r}"


@given(st.text() | st.none())
def test_average_split_no_crash(s):
    try:
        average_split(s)
    except Exception as e:
        assert False, f"average_split crashed with: {e!r} on input {s!r}"


# ---------- 2. Extra properties: wrong types must not crash either ----------
@given(st.one_of(st.integers(), st.floats(), st.booleans(), st.binary(),
                 st.lists(st.integers())))
def test_non_string_inputs_do_not_crash(x):
    for func in (format_bib_name, parse_finish_time, average_split):
        try:
            func(x)
        except Exception as e:
            assert False, f"{func.__name__} crashed with: {e!r} on input {x!r}"


# ---------- 3. Correctness on well-formed input ----------
@given(st.text(min_size=1).filter(lambda t: t.strip() != ""))
def test_format_bib_name_valid_names(name):
    result = format_bib_name(name)
    assert isinstance(result, str)
    assert len(result) <= 12


@given(st.integers(0, 99), st.integers(0, 59), st.integers(0, 59))
def test_parse_finish_time_valid_times(h, m, s):
    assert parse_finish_time(f"{h}:{m:02d}:{s:02d}") == h * 3600 + m * 60 + s


@given(st.lists(st.integers(1, 600), min_size=1, max_size=20))
def test_average_split_valid_splits(splits):
    text = " ".join(str(x) for x in splits)
    assert average_split(text) == sum(splits) / len(splits)


# ---------- 4. Known edge cases found while fuzzing ----------
def test_known_bad_inputs_return_none():
    assert format_bib_name(None) is None
    assert format_bib_name("   ") is None
    assert parse_finish_time("") is None
    assert parse_finish_time("3:45") is None
    assert parse_finish_time("a:b:c") is None
    assert parse_finish_time("1:99:99") is None
    assert average_split("") is None
    assert average_split("25 abc 24") is None
    assert average_split("25 -3 24") is None


def test_known_good_examples():
    assert format_bib_name("  huma wahid and friends ") == "HUMA WAHID A"
    assert parse_finish_time("3:45:10") == 13510
    assert average_split("25 26 24") == 25
