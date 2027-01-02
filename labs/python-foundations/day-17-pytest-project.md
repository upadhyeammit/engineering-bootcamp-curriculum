# Day 17 Lab — Calculator Project with pytest

## Purpose

Set up a small Python project with its own active virtual environment, implement and test a calculator module, run at least ten collected pytest cases from the project root, and observe a deliberate failure before restoring a passing suite. This is the one mandatory core task for Day 17.

## Workbook alignment

- **Day:** 17
- **One mandatory core task:** Set up a tested Python project: create and activate a project virtual environment, install pytest inside it, create `calculator.py`, write a pytest suite with at least ten test cases including parametrised cases, and record pytest in `requirements.txt`.
- **Read first:** [Lesson 17 — Unit Testing with pytest](../../subjects/python/lessons/17-unit-testing-with-pytest.md)
- **Supporting preview:** [Lesson 16 — Virtual Environments Preview](../../subjects/python/lessons/16-virtual-environments-preview.md) (optional reading)
- **Optional today:** The daily DSA Binary Search practice, the Fedora Bash variables/input lab, extra tests or project polish. They are not additional required deliverables.

## Starting state

You have completed Days 1–16 and can:

- create functions with parameters and return values;
- run a Python file from a project folder;
- use `python3 -m venv` and activate an environment (previewed on Day 16);
- use lists, strings, conditions, exceptions and modules.

Create a project folder:

```bash
mkdir -p ~/engineering/day17
cd ~/engineering/day17
pwd
```

## Required project structure

```text
~/engineering/day17/calculator-project/
├── calculator.py
├── tests/
│   └── test_calculator.py
├── README.md
├── requirements.txt
└── .gitignore
```

The virtual environment `.venv/` will also exist inside `calculator-project/`, but it must be ignored by Git and not treated as a source file.

## Exact instructions

### 1. Create and activate the virtual environment

From `~/engineering/day17/calculator-project` (create the folder first):

```bash
mkdir -p ~/engineering/day17/calculator-project
cd ~/engineering/day17/calculator-project
python3 -m venv .venv
source .venv/bin/activate
```

Your prompt should show `(.venv)` or similar. Verify which interpreter is being used:

```bash
which python
python --version
```

`which python` should point inside `~/engineering/day17/calculator-project/.venv/`. Do not use `sudo` to install packages.

### 2. Install pytest and record the dependency

Inside the active environment:

```bash
python -m pip install pytest
python -m pip freeze > requirements.txt
cat requirements.txt
```

Confirm that `pytest` appears in `requirements.txt`. Other packages installed as dependencies of pytest may also appear; that is normal.

If you need to install again later from `requirements.txt`, use:

```bash
python -m pip install -r requirements.txt
```

### 3. Create `.gitignore`

Create `.gitignore` in the project root containing:

```text
.venv/
__pycache__/
.pytest_cache/
```

Confirm that `.venv/` will not be tracked by Git. If you are using Git inside this project, check `git status` and ensure `.venv/` is not listed as a file to add.

### 4. Implement `calculator.py`

Create `calculator.py` in the project root with these six functions. Each must return a value and must not print.

| Function | Required behaviour |
|---|---|
| `add(a, b)` | Return the sum `a + b`. |
| `subtract(a, b)` | Return `a - b`. |
| `multiply(a, b)` | Return `a * b`. |
| `divide(a, b)` | Return normal division `a / b`. If `b` is zero, Python must raise `ZeroDivisionError`. Do not catch it, return `0` or return a string. |
| `is_even(number)` | Return `True` when `number` is even and `False` when it is odd. Use `%`. |
| `normalize_name(name)` | Remove outer whitespace and collapse internal runs of spaces to a single space. Example: `"  Asha   Rao  "` → `"Asha Rao"`. |

Hints:

- `divide(10, 2)` returns `5.0`. Normal `/` in Python raises `ZeroDivisionError` when dividing by zero, which matches the requirement. Do not catch it.
- For `is_even`, check `number % 2 == 0`.
- For `normalize_name`, `name.strip()` removes outer whitespace and `.split()` splits on whitespace; `" ".join(...)` joins words with one space. `name.strip().split()` is enough for normal names. Test what happens with `"Asha   Rao"` and `" Asha Rao "`.

### 5. Write `tests/test_calculator.py`

Create the `tests` folder and `tests/test_calculator.py`. Use only basic test functions, `assert`, `pytest.mark.parametrize` and `pytest.raises`.

Start with:

```python
import pytest

from calculator import (
    add,
    divide,
    is_even,
    multiply,
    normalize_name,
    subtract,
)
```

Write tests covering all six functions:

- `add`: positive values, negative values and zero.
- `subtract`: positive result and zero or negative result.
- `multiply`: positive, negative and zero.
- `divide`: normal division and a case with a negative or zero numerator.
- `divide`: `divide(10, 0)` must raise `ZeroDivisionError` using `with pytest.raises(ZeroDivisionError):`.
- `is_even`: an even number, an odd number and `0`.
- `normalize_name`: leading/trailing spaces, repeated internal spaces and an already clean name.

Use `@pytest.mark.parametrize(...)` for at least one group of cases. Remember that each row in a parametrised test is collected as a separate test case.

**Minimum requirement:** `python -m pytest --collect-only -q` must report at least **10 collected cases**, and all collected cases must pass at completion.

### 6. Run the tests from the project root

Make sure the virtual environment is active and you are in `~/engineering/day17/calculator-project` (the folder containing `calculator.py` and `tests/`):

```bash
cd ~/engineering/day17/calculator-project
source .venv/bin/activate
python -m pytest --collect-only -q
python -m pytest -v
```

Use `python -m pytest` so the active environment's interpreter is used and the project root is on the import path. Do not run the commands from inside `tests/`; `from calculator import ...` expects the project root to be the working directory.

Expected collection output should show at least 10 test IDs. Expected final result should show all collected cases passing, for example:

```text
12 passed in 0.03s
```

The exact time will differ.

### 7. Demonstrate and diagnose a deliberate failure

After the suite passes:

1. Temporarily introduce **one** bug in `calculator.py`, for example change `add` to return `a - b`.
2. Run `python -m pytest -v`.
3. Read the failure: note which test failed, which assertion line, and what expected and actual values were shown.
4. Restore the correct implementation.
5. Rerun `python -m pytest -v` and capture the final passing summary.
6. Write a short note (two or three sentences) describing the deliberate failure and how you restored the code.

Do not change the test expectation to match the bug. Restore the implementation.

### 8. Write `README.md`

Create `README.md` in the project root with:

- a one-sentence project description;
- setup commands for creating/activating the environment and installing dependencies;
- the test command to run from the project root;
- an optional note showing the final passing test count.

Suggested structure:

```markdown
# Calculator Project

A small Python calculator module tested with pytest.

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

## Run tests

    python -m pytest -v
```

Commands should be clear enough that another person can follow them from the project root.

### 9. Final verification checklist

Run these commands in the active environment from `~/engineering/day17/calculator-project` and save the outputs:

```bash
pwd
which python
python -m pip show pytest
cat requirements.txt
python -m pytest --collect-only -q
python -m pytest -v
```

Confirm:

- working directory is the project root;
- `which python` points into `.venv`;
- pytest is installed in this environment;
- requirements file contains pytest;
- at least 10 cases are collected;
- all collected cases pass;
- `.gitignore` contains `.venv/`;
- README has setup and test commands.

## Expected behaviour summary

| Check | Expected |
|---|---|
| `divide(10, 2)` | `5.0` |
| `divide(10, 0)` | raises `ZeroDivisionError` |
| `is_even(4)` / `is_even(5)` / `is_even(0)` | `True` / `False` / `True` |
| `normalize_name("  Asha   Rao  ")` | `"Asha Rao"` |
| `--collect-only -q` | at least 10 collected cases |
| `python -m pytest -v` from project root | all collected cases pass |
| `requirements.txt` | contains `pytest` |
| `.gitignore` | contains `.venv/` |

## Acceptance criteria

- [ ] `calculator-project/` has `calculator.py`, `tests/test_calculator.py`, `README.md`, `requirements.txt`, `.gitignore` and a local `.venv/`.
- [ ] The virtual environment is active when running commands; `which python` points inside `.venv/`.
- [ ] `pytest` is installed inside the environment and recorded in `requirements.txt`.
- [ ] `.venv/` is ignored in `.gitignore` and not committed.
- [ ] All six functions (`add`, `subtract`, `multiply`, `divide`, `is_even`, `normalize_name`) are implemented and tested.
- [ ] `divide(a, 0)` raises `ZeroDivisionError` and is tested with `pytest.raises`.
- [ ] Tests include normal, negative, zero and boundary cases and at least one `pytest.mark.parametrize` group.
- [ ] At least 10 test cases are collected by pytest.
- [ ] `python -m pytest -v` from the active environment and project root shows all cases passing at completion.
- [ ] A deliberate failure was observed and diagnosed, and the correct implementation was restored.
- [ ] `README.md` contains working setup and test instructions from the project root.
- [ ] The learner can explain what the test summary means and why `python -m pytest` is used.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `No module named pytest` | Environment not active or pytest installed elsewhere. | `source .venv/bin/activate`; `python -m pip show pytest`. |
| `ModuleNotFoundError: No module named 'calculator'` | Commands run from `tests/` or another folder, or using bare `pytest` outside the project root. | `cd` to `~/engineering/day17/calculator-project` and use `python -m pytest`. |
| Fewer than 10 collected cases | Too few test functions/parametrised rows. | Add cases for all six functions and additional parametrised rows. |
| Test function not collected | Name does not start with `test_`. | Rename the function. |
| Parametrize collection error | Argument names in `@pytest.mark.parametrize` do not match function parameters. | Align both names exactly. |
| `assert` never checks anything | Test function has no assertion or only prints. | Add an explicit `assert`. |
| Division-by-zero test errors instead of passing | Call not wrapped in `pytest.raises`. | Use `with pytest.raises(ZeroDivisionError): divide(10, 0)`. |
| Failure left in final run | Deliberate bug not restored. | Restore `calculator.py` and rerun the full suite. |
| `requirements.txt` missing `pytest` | File not created or created before installing pytest. | Run `python -m pip freeze > requirements.txt`; verify with `grep pytest requirements.txt` or `cat`. |
| `.venv` appears in Git status | `.gitignore` missing `.venv/` or file not in project root. | Add `.venv/` to `.gitignore` in the project root. |
| `normalize_name` leaves multiple spaces | Only `.strip()` used. | Split words and join with single spaces. |

## Evidence to submit

Save in your individual journey repository:

- project files: `calculator.py`, `tests/test_calculator.py`, `README.md`, `requirements.txt`, `.gitignore` (do **not** copy `.venv/`);
- terminal output showing active environment (`which python`), pytest version/info, collected case list or count, and final passing summary;
- a short note about the deliberate failure you introduced, the failing test output you read, and how you restored the implementation;
- `README.md` setup and test commands.

## Definition of done

The project runs from its root in an active virtual environment, pytest collects at least ten cases, all pass at completion, division by zero is tested as an expected exception, and the learner can explain the environment, test coverage, deliberate failure evidence and README instructions.

## Optional practice

After the core task works and you can explain it:

- Add a `square(number)` function and parametrised tests; keep the required functions and final passing state.
- Test `normalize_name("")` returning `""`.
- Try `python -m pytest -q` for shorter output.
- Complete the daily DSA Binary Search practice and Fedora Bash variables lab if time permits.

Do not add type checkers, mocking or advanced fixtures today.

## Mentor notes

See [Mentor notes — Days 13–18](../mentor-notes/days-13-18.md#day-17) for expected project layout, hint ladder, common setup issues and validation boundary.

- Check the import works from the project root, not only from an interactive shell with a modified path.
- Count collected cases from `python -m pytest --collect-only -q`, including parametrised rows.
- Require division-by-zero to be tested with `pytest.raises`, not caught and swallowed in `divide`.
- Ask the learner to describe the deliberate failure they observed and how they restored the code.
- Do not require Ruff, type checking or advanced fixtures for this task.
