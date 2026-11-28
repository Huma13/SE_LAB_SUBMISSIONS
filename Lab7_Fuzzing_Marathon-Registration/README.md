# Lab 7: Fuzzing for Input Validation Bugs (Marathon Registration)

**Student:** Huma | **SRN:** PES2UG24AM066 | **Section:** 5A-AIML

## About

`marathon_registration_parser.py` reads marathon registration details typed in by a user: bib names, finish times and split times. The original module assumed every input was well formed. This lab uses property-based fuzzing with Hypothesis to find the inputs that break it, then hardens the code.

## Files

| File | Description |
|------|-------------|
| `marathon_registration_parser.py` | The fixed module: all three functions handle any input without crashing |
| `test_marathon_registration_parser.py` | Hypothesis fuzz tests plus correctness and edge-case tests |
| `PES2UG24AM066_Huma_LAB7.pdf` | Screenshots SS1 to SS4 and reflection answers |

## How to run

```bash
pip install hypothesis pytest
python marathon_registration_parser.py
pytest test_marathon_registration_parser.py
```

## Bugs found by fuzzing

| Function | Input that crashed it | Error | Fix |
|----------|----------------------|-------|-----|
| `format_bib_name` | `None` (or any non-string) | `AttributeError` | Return `None` if the input is not a string or is blank |
| `parse_finish_time` | `""`, `"3:45"` (wrong number of parts) | `ValueError` (unpack) | Require exactly three `:`-separated parts |
| `parse_finish_time` | `None`, `"a:b:c"` | `AttributeError`, `ValueError` | Type check, then accept only ASCII digits |
| `parse_finish_time` | `"1:99:99"` (accepted but meaningless) | no crash, wrong result | Reject minutes or seconds of 60 or more |
| `average_split` | `""` (no splits) | `ZeroDivisionError` | Return `None` when there are no splits |
| `average_split` | `"25 abc 24"`, `":"` | `ValueError` | Validate every token before converting |
| `average_split` | `None` | `AttributeError` | Type check |

Invalid input now returns `None`, and `main()` prints a friendly message instead of a traceback.

## Tests

| Test | What it checks |
|------|----------------|
| `test_format_bib_name_no_crash`, `test_parse_finish_time_no_crash`, `test_average_split_no_crash` | Random text or `None` never raises (the lab's template tests, completed) |
| `test_non_string_inputs_do_not_crash` | Integers, floats, booleans, bytes and lists never raise |
| `test_format_bib_name_valid_names`, `test_parse_finish_time_valid_times`, `test_average_split_valid_splits` | Correct results for well-formed input |
| `test_known_bad_inputs_return_none`, `test_known_good_examples` | Specific edge cases and examples |

## Results

| Run | Outcome |
|-----|---------|
| `pytest` on the buggy module | 5 failed, 4 passed |
| `pytest` on the fixed module | **9 passed** |
