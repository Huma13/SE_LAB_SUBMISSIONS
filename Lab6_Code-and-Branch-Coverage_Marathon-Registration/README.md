# Lab 6: Code and Branch Coverage Analysis (Marathon Registration)

**Student:** Huma | **SRN:** PES2UG24AM066 | **Section:** 5A-AIML

## About

`marathon_registration.py` works out race entry fees (by distance, age, early-bird booking and T-shirt), assigns runners to a start wave, and decides each runner's finishing status. The lab measures how much of this module the tests exercise, first by line coverage and then by branch coverage.

## Files

| File | Description |
|------|-------------|
| `marathon_registration.py` | The module under test (unchanged) |
| `CodeCoverageTest_marathon_registration.py` | Tests written to reach full line coverage |
| `BranchCoverageTest_marathon_registration.py` | Tests written so every decision is taken both True and False, with boundary values |
| `screenshots/` | Terminal output for the code-coverage and branch-coverage runs |

## How to run

```bash
pip install coverage pytest

# Code (line) coverage
coverage run -m pytest CodeCoverageTest_marathon_registration.py
coverage report -m --include="marathon_registration.py"

# Branch coverage
coverage run --branch -m pytest BranchCoverageTest_marathon_registration.py
coverage report -m --include="marathon_registration.py"
```

## Results

| Run | Tests | Statements | Branches | Coverage |
|-----|-------|-----------|----------|----------|
| Code coverage (`coverage run`) | 13 passed | 38, 0 missed | n/a | **100%** |
| Branch coverage (`coverage run --branch`) | 62 passed | 38, 0 missed | 28, 0 missed | **100%** |

## What the tests cover

- **`entry_fee`**: the unknown-race, under-12 and under-18 (half/full) errors; every base fee; early-bird on and off; the senior discount at ages 64 and 65; integer division on the senior discount; T-shirt on and off; and all options combined.
- **`start_wave`**: no best time (wave D); wave A, B and C for the full marathon and for the shorter races, with the exact boundary values (180/181 and 240/241 minutes for the full, 90/91 and 120/121 for the others).
- **`finisher_status`**: a missed checkpoint (DSQ) takes priority over the time; finisher at exactly the time limit and DNF one minute over, for each race.
