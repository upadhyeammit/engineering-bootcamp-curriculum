# Lesson 17 — Unit Testing with pytest

## Workbook alignment

- **Day:** 17
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Functions and return values (Day 7); string methods and lists (Days 4–5); modules and imports (Day 9); exceptions (Day 10); virtual-environment preview (Day 16); using a terminal project folder.
- **Mandatory core task:** Set up a small tested Python project: create and activate a project virtual environment, install `pytest` inside it, create `calculator.py`, write a `pytest` suite with at least ten collected test cases (including parametrised cases), and record `pytest` in `requirements.txt`.
- **Optional today:** The daily DSA Binary Search practice, the Fedora Bash variables/input lab, and any extra project polish. They are reinforcement only.
- **Scope boundary:** Use only basic tests, `assert`, `pytest.mark.parametrize` and `pytest.raises`. No advanced fixtures, mocks, plugins or type-checking tools today. Ruff is not part of this task.

## Learning objectives

By the end of this lesson, I can:

- explain what a unit test checks;
- create and activate a project virtual environment;
- write test functions using `assert`;
- test expected exceptions with `pytest.raises`;
- use `pytest.mark.parametrize` to create multiple test cases from one function;
- run `python -m pytest` from the project root and read the result summary;
- understand the difference between the number of test functions and the number of collected test cases;
- recognise a failing test report and restore code to a passing state.

## New words

| Word | Plain-language meaning |
|---|---|
| Unit test | A small automated check of one focused piece of behaviour. |
| Test case | One input/expected-result check collected and run by pytest. |
| Assertion / `assert` | A statement that says what must be true; if it is false, the test fails. |
| `pytest` | A tool that finds and runs Python test functions. |
| Test discovery | Pytest's search for files and functions with the expected names. |
| Collect | List the test cases that pytest found before running them. |
| Parametrise | Give one test function several rows of input and expected values, each treated as a separate test case. |
| `pytest.raises` | A context manager that checks that the expected exception is raised. |
| Virtual environment | A project-local folder of Python packages. |

## Why automated tests matter

When you change code, you want to know quickly whether you broke existing behaviour. Checking by hand works for one or two inputs, but it is easy to forget a case — especially zero, negative numbers or errors.

A test records the expected behaviour in code. Running the suite repeats every check in a second. A failing test tells you which behaviour changed and shows the expected and actual values.

Tests are not a replacement for understanding. A test can pass while the behaviour is still wrong if the test checks the wrong thing. That is why you write explicit examples and edge cases and explain what each check proves.

## 1. Project structure

Create this structure:

```text
calculator-project/
├── calculator.py
├── tests/
│   └── test_calculator.py
├── README.md
├── requirements.txt
└── .gitignore
```

- `calculator.py` is the code being tested.
- `tests/test_calculator.py` contains the tests.
- `README.md` explains how to set up and run the project.
- `requirements.txt` records the project dependency (`pytest`).
- `.gitignore` keeps `.venv/` and Python cache files out of Git.

You will create all of these files in the lab. Use `calculator-project/` inside your Day 17 folder so the path is predictable.

## 2. Virtual environment and dependency

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m pip freeze > requirements.txt
```

Check the environment is active: the prompt usually shows `(.venv)`. Run `which python`; it should point inside your project folder's `.venv`.

> The project's `requirements.txt` must include `pytest`. If you use `pip freeze`, the file will also list packages that pytest depends on. That is normal.

Do not run `sudo` for project packages and do not commit `.venv/`.

## 3. What to implement in `calculator.py`

Implement six small, focused functions. Keep each one short and return a value instead of printing it.

| Function | Contract | Example |
|---|---|---|
| `add(a, b)` | Return the sum `a + b`. | `add(2, 3)` → `5` |
| `subtract(a, b)` | Return `a - b`. | `subtract(7, 2)` → `5` |
| `multiply(a, b)` | Return `a * b`. | `multiply(4, 3)` → `12` |
| `divide(a, b)` | Return the normal division result `a / b`. Dividing by zero raises `ZeroDivisionError`. | `divide(10, 2)` → `5.0`; `divide(10, 0)` raises `ZeroDivisionError` |
| `is_even(number)` | Return `True` when `number` is even and `False` otherwise. Use `%`. | `is_even(4)` → `True`; `is_even(5)` → `False` |
| `normalize_name(name)` | Remove leading/trailing spaces and collapse internal runs of spaces to one space, then return the result. | `normalize_name("  Asha   Rao  ")` → `"Asha Rao"` |

Hints:

- For `divide`, normal `/` in Python raises `ZeroDivisionError` when `b` is zero. Do **not** catch it and return `0` or a string.
- For `is_even`, `number % 2 == 0` returns a Boolean.
- For `normalize_name`, `name.strip().split()` gives a list of words with outer spaces removed and repeated spaces collapsed. Then `" ".join(...)` rebuilds a single-spaced string.
- Do not print inside these functions. Printing makes them harder to test and reuse.

## 4. Writing tests

### Basic test function

A test function's name begins with `test_`. Put normal Python code inside and use `assert` to check the result.

```python
from calculator import add


def test_add_positive_numbers():
    assert add(2, 3) == 5
```

If `add(2, 3)` returns `5`, the assertion passes. If it returns anything else, pytest fails the test and shows the expected and actual values.

`assert` is a Python keyword, not a special pytest function. Pytest discovers functions whose names start with `test_` in files whose names match `test_*.py` or `*_test.py`.

### Testing an exception

```python
import pytest
from calculator import divide


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

The test passes only if `divide(10, 0)` raises `ZeroDivisionError` inside the `with` block. If no exception is raised, or a different exception is raised, the test fails.

### Parametrised tests

A parametrised test runs one function with several rows of inputs. Each row becomes a separate collected test case.

```python
import pytest
from calculator import multiply


@pytest.mark.parametrize(
    "left,right,expected",
    [
        (2, 3, 6),
        (-2, 3, -6),
        (0, 9, 0),
    ],
)
def test_multiply(left, right, expected):
    assert multiply(left, right) == expected
```

The three rows count as three collected test cases even though there is one `def test_multiply`. That is why the gate counts **collected cases**, not just test functions.

### Planning test coverage

Your suite must cover all six functions and include normal cases, negative numbers, zero, a boundary case and the error case:

- `add`: positive numbers, negative numbers, zero.
- `subtract`: normal subtraction and a case producing a negative result or zero.
- `multiply`: positive, negative and zero.
- `divide`: normal division, a negative result or zero numerator, and division by zero with `pytest.raises`.
- `is_even`: an even number, an odd number and `0`.
- `normalize_name`: outer spaces, repeated internal spaces and a name with no extra spaces.

At least **10 collected test cases** are required. A parametrised test with three rows counts as three cases. The final suite must have zero failures.

## 5. Running tests from the project root

Activate the virtual environment, make sure you are in `calculator-project/` (where `calculator.py` and `tests/` are), and run:

```bash
python -m pytest --collect-only -q
python -m pytest -v
```

Use `python -m pytest`, not a bare `pytest` command. Running `python -m pytest` uses the active environment's Python and puts the project root on the import path, so `from calculator import add` works from the project root. Running tests from inside `tests/` may break that import.

`--collect-only -q` lists the collected test IDs without running them. Count the cases. `-v` shows each case and its PASSED/FAILED result, then a summary line such as:

```text
12 passed in 0.03s
```

### Reading a failure

When a test fails, pytest prints:

- the test function name and the parametrised case ID;
- the line with the failing assertion;
- the expected and actual values;
- a short summary of how many tests passed and failed.

Read the **first** failing assertion before changing code. Decide whether the test expectation or the implementation is wrong. Do not change the test just to make it pass if the implementation is the problem.

## 6. Deliberate failure and restore

Your lab requires this workflow:

1. Run the suite and confirm all tests pass.
2. Temporarily introduce **one** bug in `calculator.py`, for example make `add` subtract instead of adding.
3. Run `python -m pytest -v` and read the failing output.
4. Fix `calculator.py` back to the correct implementation. Do not “fix” the test to match the bug.
5. Rerun the suite and capture the final all-passing summary.
6. Write one or two sentences describing what failed and how you restored it.

Do not leave the project in a failing state.

## 7. `.gitignore` and `README.md`

Create a minimal `.gitignore`:

```text
.venv/
__pycache__/
.pytest_cache/
```

Create a short `README.md` with:

- a one-sentence description of the calculator project;
- the commands to create/activate the environment and install requirements;
- the command to run the tests from the project root;
- an optional example output line showing the passing test count.

For example, the README setup and test section should make these steps clear:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
```

## Predict before running

1. A test function has no `assert`, only prints a value. Does it pass or fail? Why is that dangerous?
2. A parametrised test has four input rows. How many cases does pytest collect?
3. A test expects `divide(10, 2) == 5`. `5.0 == 5` is `True` in Python. Does the test pass? Why might you still write `5.0`?
4. What does `with pytest.raises(ZeroDivisionError): divide(10, 0)` do if `divide` returns `0.0` instead of raising?
5. If you run `pytest` from the wrong folder and Python cannot import `calculator`, what error type appears?

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Write one basic test for `add(0, 0)` and one for `add(-2, 3)`.
2. Turn the `is_even` tests into a parametrised test with at least three rows.
3. Predict the collected case count before running `--collect-only -q`.
4. Deliberately break `is_even` in a scratch copy, run pytest and read the failure. Restore it.
5. Explain in plain English what the summary line `12 passed` means.

## Mandatory core task

Complete the [Day 17 Calculator Project with pytest lab](../../../labs/python-foundations/day-17-pytest-project.md).

**Deliverable:** `calculator-project/` containing `calculator.py`, `tests/test_calculator.py`, `.venv/` (local only, not committed), `requirements.txt`, `.gitignore`, `README.md`, plus captured terminal output.

**Acceptance criteria:**

- [ ] A project virtual environment exists and is activated when running tests.
- [ ] `pytest` is installed inside the environment and recorded in `requirements.txt`.
- [ ] `.venv/` is listed in `.gitignore`.
- [ ] `calculator.py` defines `add`, `subtract`, `multiply`, `divide`, `is_even` and `normalize_name` with the specified contracts.
- [ ] `divide(a, 0)` raises `ZeroDivisionError`.
- [ ] The suite uses `assert`, `pytest.mark.parametrize` and `pytest.raises`.
- [ ] `python -m pytest --collect-only -q` shows at least **10** collected cases.
- [ ] `python -m pytest -v` run from the active environment and project root shows all cases passing.
- [ ] The learner demonstrates a deliberately introduced failure and the restored passing run.
- [ ] `README.md` contains working setup and test instructions from the project root.

**Definition of done:** the project runs from its root in an active virtual environment, collects and passes at least ten cases, and the learner can explain the tests, one diagnosed failure and the environment workflow.

## Good to know

- Pytest is a third-party package, so it is installed inside the virtual environment rather than relying on system Python.
- A test that checks normal behaviour is often called a happy-path test. Tests for zero, negatives and errors are edge or error cases.
- `python -m pytest` is slightly different from the `pytest` command: it explicitly uses the Python interpreter you selected.
- Test output progress characters include dots for passed tests and `F` for failed tests.

## Optional practice

Only after the core project passes and you can explain it:

- Add a `square(number)` function and tests for it. Update the count; do not skip the required functions.
- Write a test for `normalize_name("")` returning `""`.
- Try running the suite with `-q` instead of `-v`.
- The daily DSA Binary Search practice and Fedora Bash variables lab are optional reinforcement.

## Explore later

- Pytest fixtures for shared setup.
- Coverage measurement.
- Mocking external services.
- Continuous integration that runs pytest automatically.
- Ruff and code formatting on Day 18.

## Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Installing pytest with system Python | Tests may run outside the project environment, so the dependency is not recorded properly. | Activate `.venv` and use `python -m pip install pytest`. |
| Running `python -m pytest` from inside `tests/` | `from calculator import ...` may fail with `ModuleNotFoundError`. | `cd` to the project root first. |
| Test function name does not start with `test_` | Pytest does not collect it. | Rename to `test_something`. |
| Parametrised arguments do not match the string names | Collection fails with an argument mismatch error. | Match the names in `@pytest.mark.parametrize("left,right,expected", ...)` to the function parameters. |
| A test has no `assert` | It may pass without checking anything. | Add an explicit assertion or `pytest.raises`. |
| Testing division by zero by calling `divide(10, 0)` directly | The test errors with an uncaught `ZeroDivisionError` instead of checking it. | Wrap the call in `with pytest.raises(ZeroDivisionError):`. |
| Only one test function with one case | Fewer than 10 collected cases; behaviour coverage is too narrow. | Add cases and parametrised rows for all functions. |
| Changing the test to match a wrong implementation | The test passes but the program is still wrong. | Fix the implementation, or explain why the expected behaviour changed. |
| Leaving the deliberate bug in place | The final suite fails. | Restore the implementation and capture the passing summary. |
| `requirements.txt` is missing pytest | Gate evidence is incomplete. | Run `python -m pip freeze > requirements.txt` or add pytest and verify the file. |
| `.venv/` is not ignored | The environment folder is huge and may be committed. | Add `.venv/` to `.gitignore`. |
| Running `pytest` after deactivating the environment | Pytest is unavailable or uses the wrong Python. | Activate `.venv` again. |

## Check your understanding

1. What is the difference between a test function and a collected test case?
2. How does pytest discover tests?
3. Why does `divide(a, 0)` raise `ZeroDivisionError`, and how do you test it?
4. What do `add`, `subtract`, `multiply`, `divide`, `is_even` and `normalize_name` each return?
5. Why should tests run from the project root?
6. How can you see how many cases pytest collected without running them?
7. What does a failing assertion show you?
8. Why does the project need `.gitignore` and `requirements.txt`?

## Reflection

- What can I now do?
- What is still unclear?
- What evidence shows that I can set up and test a Python project independently?
