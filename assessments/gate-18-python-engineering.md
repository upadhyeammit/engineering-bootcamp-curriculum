# Gate G3 — Python Engineering Foundations

**When:** Day 18  
**Workbook gate:** G3 — Python engineering  
**Evidence:** Repo, requirements, test output and README  
**Rule:** This gate checks the mandatory core outcomes of Days 1–18 only. Optional exercises, optional supporting lessons, secondary labs and non-milestone daily DSA practice must not be required.

## Purpose

Use this gate to review whether the learner can:

- use Python foundations, files/CSV, functions, modules, exceptions and simple OOP from Days 1–12;
- write generators that read a file lazily and explain exhaustion and missing-file behaviour;
- sort records deterministically with a named key function;
- debug defects with `pdb` and use basic INFO/WARNING/ERROR logging appropriately;
- implement the mandatory DSA milestones through Day 18, including stacks and fixed-size sliding windows;
- set up a project virtual environment, maintain requirements and README documentation, and write a passing pytest suite with at least ten collected cases;
- connect these core tasks into one coherent body of evidence.

This is an evidence review and oral explanation, not a new coding assignment. Use the artifacts the learner already completed for the daily core tasks. Do not ask for a second implementation of a task or require optional work.

## Workbook pass criteria

> Python engineering checkpoint: project virtual environment works; debugging/logging is demonstrated; pytest suite has at least 10 passing cases. Explain how Ruff can help maintain code quality, but do not make the optional Ruff exercise a gate condition.

## Mandatory evidence to inspect

The workbook describes cumulative Days 1–18 core evidence: Python foundations, CSV reading, functions/modules, Day 10 exception handling, Day 14 collections/sorting, the mandatory DSA milestones including Two Sum, Valid Parentheses and Maximum Average Subarray I, the Day 12 OOP notification example, debugging/logging, and the Day 17 tested project with a working virtual environment, pytest suite and `requirements.txt`. The pytest task requires at least 10 collected passing cases.

| Evidence area | Workbook days | Artifacts to inspect |
|---|---|---|
| Python foundations and CSV | 1, 2, 3, 5, 6 | Two-number calculator files; grade calculator; multiplication table; dictionary phonebook; `csv_report.py` with `students.csv` (five rows, total 380, average 76.0) |
| Functions, modules and exceptions | 7, 9, 10 | `math_utils.py` and `run_math.py`; `texttools` package with `normalize.py`, `counts.py`, `app.py`; `safe_division.py` with separate `ValueError` and `ZeroDivisionError` handling |
| OOP | 12 | `notifications.py` with base `Notifier`, `EmailNotifier`, `ConsoleNotifier`, and `AlertService` using composition |
| Generators | 13 | `log_lines.py` with `read_lines(path)` and `error_lines(path)`; supplied `sample.log`; terminal output and explanation |
| Comprehensions and sorting | 14 | `scores.py` with fixed eight-record list, named sort key and `top_three(records)`; fixture and edge-case outputs |
| Debugging and logging | 15 | Fixed `buggy_debug.py` with no temporary breakpoints; completed `logging_demo.py`; debugging notes and terminal outputs |
| Mandatory DSA milestones | 4, 8, 11, 16, 18 | `valid_palindrome.py`, `two_sum.py`, `valid_parentheses.py`, `max_average.py` (and Day 4 vowel counter), with tests/traces and explanations |
| Project environment and pytest | 17 | `calculator-project/` with active `.venv/`, `calculator.py`, `tests/test_calculator.py`, `requirements.txt`, `README.md`, `.gitignore`; collected and passing pytest output |

The learner's artifacts may be in their individual journey repository or shown from the Day 1–18 project folders. Record outcomes in the learner's private journey repository, not in this shared curriculum repository.

## Explicitly not required

Do **not** require any of the following for this gate:

- Day 14 optional passed-student filtering, unique departments or name-to-score mapping;
- Day 16 optional virtual-environment/pytest preview checks or `.venv` creation (the required project environment evidence is Day 17);
- Day 18 optional Ruff exercise, `compileall` checks or formatting work. Only ask the learner to explain how Ruff can help maintain code quality;
- daily DSA problems that were not mandatory milestone core tasks; extra practice problems; Days 23+ problem bank items;
- optional supporting lessons or earlier optional exercises such as `ticket_price.py`, `bank_account.py`, `FakeNotifier`, `validate_age.py`, extra generator experiments, or extra logging/debugging variations;
- Linux/Fedora labs for Days 13–18 (system information/disk, DNF history, service/log inspection, Bash hello/variables/decisions/loops);
- Linux `grep`/`find`, permissions or process skills: the workbook says not to require these at Day 18 because they are taught after this gate;
- advanced logging configuration, advanced pytest fixtures, mocking, coverage tools or type-checking tools;
- every example or extension inside a lesson;
- a new coding task created just for the gate.

The mandatory DSA milestones included by Day 18 are Days 4, 8, 11, 16 and 18. The workbook highlights Two Sum, Valid Parentheses and the Day 18 sliding-window task in the cumulative G3 evidence; earlier reviewed milestone artifacts may be spot-checked rather than re-taught. Do not require the daily DSA problem if it was not a milestone.

## Suggested gate process

Allow a calm, individual conversation. Estimate 45–60 minutes; this is an assessment checkpoint, not a race. Both learners should be assessed separately. Gather artifacts before the conversation so the meeting is spent demonstrating and explaining, not searching folders.

### 1. Evidence check and environment

Ask the learner to show their project files and saved terminal outputs. Confirm that the work is their own and can be run. If a required artifact is missing, record the gap and continue with the remaining checks. Do not silently mark the gate passed.

For the Day 17 project, inspect from the project root:

```bash
cd ~/engineering/day17/calculator-project
source .venv/bin/activate
which python
python -m pytest --collect-only -q
python -m pytest -v
```

Check the active virtual environment, collected count (at least 10), all passing at completion, `requirements.txt` containing pytest, `.gitignore` ignoring `.venv/`, and README setup/test commands.

### 2. Python foundations and CSV (Days 1–6)

Review the existing core artifacts from the learner's repository or project folders. Spot-check representative behaviour rather than redoing all tasks:

- Day 1–3 calculator, grade and multiplication-table programs produce correct output from valid inputs;
- Day 5 phonebook supports add, find and update;
- Day 6 `csv_report.py` reads the five-row `students.csv` and prints average `76.0`.

Ask the learner to explain one choice from an earlier task, such as why `float()` is needed for input or how a dictionary stores a phonebook entry.

### 3. Functions, modules and exceptions (Days 7, 9, 10)

Ask the learner to show or run:

- `math_utils.py` / `run_math.py`: functions return values rather than printing; `safe_divide(8, 0)` returns `None`; `average([])` raises `ValueError`;
- `texttools` package: `app.py` imports and uses both modules;
- `safe_division.py`:

```bash
python3 safe_division.py 10 2
echo $?
python3 safe_division.py ten 2
echo $?
python3 safe_division.py 10 0
echo $?
```

Check that valid input exits `0`, while invalid number and zero divisor produce separate friendly messages and nonzero statuses without a traceback. Ask why `ValueError` and `ZeroDivisionError` are handled separately.

### 4. OOP notification example (Day 12)

Ask the learner to run:

```bash
cd ~/engineering/day12
python3 notifications.py
```

Check `EmailNotifier` and `ConsoleNotifier` inherit from `Notifier` and override `send`; `AlertService` receives a notifier and calls `send`; no real email/network is used. Ask them to explain inheritance, overriding and composition in their own words. Do not require `FakeNotifier`.

### 5. Generators (Day 13)

From the learner's Day 13 project folder, ask them to run their `log_lines.py` on the supplied `sample.log` and show:

- `read_lines` yields **7** non-empty lines with newline removed and other whitespace preserved;
- `error_lines` yields **2** uppercase `ERROR` lines and not the lowercase `error` line;
- the same generator yields no values on a second full iteration;
- iterating `read_lines("missing.log")` raises `FileNotFoundError` on iteration, not when the generator object is created;
- the implementation does not call `.readlines()` or build a list of all lines inside the generator.

Ask:

- “Why is the file not opened when `read_lines(path)` is called?”
- “Why does a generator not restart after it is exhausted?”
- “Why must the missing-file error not be hidden inside the generator?”

Do not require optional extra generator variations.

### 6. Comprehensions and sorting (Day 14)

Ask the learner to run `scores.py` from their Day 14 folder and show the top three:

```text
1. Aarav: 96
2. Anaya: 96
3. Isha: 91
```

Check:

- the fixed eight records are used;
- a named `student_sort_key(student)` expresses score descending and name ascending;
- ties are resolved before slicing, including the third-place tie at `91`;
- `top_three([])` returns `[]`; fewer than three records returns all records;
- score `0` is handled normally;
- the original list remains unchanged because `sorted()` is used.

Ask the learner to explain why the score is negated and why the name is the secondary tuple item. Do **not** require passed-student filtering, unique departments or name-to-score mapping.

### 7. Debugging and logging (Day 15)

Ask the learner to show the corrected `buggy_debug.py` and run it:

```text
Average: 70.0
Highest: Ravi
Percentage: 40.0
```

Check that temporary `breakpoint()` calls are removed. Ask the learner to explain each defect and how `pdb` helped:

1. off-by-one boundary in the average loop;
2. wrong variable reference when storing the highest student's name;
3. division by zero in the percentage denominator.

Ask which debugger commands they used and what values they inspected.

Then ask them to run `logging_demo.py` in three scenarios:

- `python3 logging_demo.py rows_good.csv` → INFO started and completed;
- `python3 logging_demo.py rows_with_bad_row.csv` → INFO started, WARNING for skipped malformed row at line 2, INFO completed;
- `python3 logging_demo.py missing.csv` → INFO started, ERROR naming the unreadable/missing path, clean return with no traceback.

Ask why the skipped row is WARNING rather than ERROR, and why a missing file is ERROR. Exact error wording may vary slightly if it clearly names the file and uses the right levels; the WARNING should identify the line number.

Do not require a new debugging exercise or advanced logging configuration at the gate.

### 8. Mandatory DSA milestones (Days 4, 8, 11, 16, 18)

Use the learner's existing milestone files. Two milestone artifacts are central to this block; the earlier ones may be spot-checked if not already reviewed in Gate G2.

**Day 16 — Valid Parentheses:** run `valid_parentheses.py` or call `is_valid_parentheses` on:

| Input | Expected |
|---|---|
| `""` | `True` |
| `"()"` | `True` |
| `"()[]{}"` | `True` |
| `"([])"` | `True` |
| `"([)]"` | `False` |
| `"(]"` | `False` |
| `"((("` | `False` |
| `")"` | `False` |

Check that a Python list is used as a stack with `append` and `pop`, not bracket counting. Ask the learner to trace the stack for `"([])"` and `"([)]"`, and explain why the most recent opening bracket is matched first. Ask for `O(n)` time and `O(n)` worst-case auxiliary space. Do not require venv/pytest checks for Day 16.

**Day 18 — Maximum Average Subarray I:** run `max_average.py` or call `find_max_average` on:

| Input | Expected |
|---|---:|
| `[1, 12, -5, -6, 50, 3]`, `k = 4` | `12.75` |
| `[5, 1, 3, 2]`, `k = 1` | `5.0` |
| `[1, 2, 3]`, `k = 3` | `2.0` |
| `[-5, -2, -8, -1]`, `k = 2` | `-3.5` |

Check that the implementation uses a fixed-size sliding window: first window sum, then subtracting the outgoing value and adding the incoming value, not recalculating each window. Ask the learner to explain the leaving index (`right - k`), why `best_sum` must start at the first window sum, and why time is `O(n)` with `O(1)` extra space. Do not require Ruff or `compileall`.

Spot-check earlier milestones if needed:

- Day 4 vowel counter: case-insensitive counting, empty input returns `0`;
- Day 8 valid palindrome: normalisation and two pointers, `"level"` → `True`, `""` → `True`;
- Day 11 Two Sum: brute force explained before dictionary solution; `[2, 7, 11, 15]`, target `9` → `[0, 1]`; `[3, 3]`, target `6` → `[0, 1]`; no solution → `[]`.

Do not require non-milestone DSA practice problems (Best Time to Buy and Sell Stock, Valid Anagram, Two Sum II, Binary Search).

### 9. Day 17 tested project with pytest

This is a central gate check. From the project root in the active virtual environment, verify:

- `.venv/` exists and activation puts it first in the prompt; `which python` points inside `.venv/`;
- `python -m pytest --collect-only -q` shows at least **10 collected cases**, including the parametrised rows;
- `python -m pytest -v` shows all collected cases passing at completion;
- tests use `assert`, at least one `pytest.mark.parametrize` group, and `pytest.raises(ZeroDivisionError)` for division by zero;
- `calculator.py` defines `add`, `subtract`, `multiply`, `divide`, `is_even` and `normalize_name` with the documented behaviour;
- `requirements.txt` contains pytest; `.gitignore` ignores `.venv/`;
- `README.md` contains working setup and test instructions from the project root;
- the learner can describe the deliberate failure they observed, the failing test output and how they restored the implementation.

Ask:

- “What is the difference between one test function and ten collected cases?”
- “Why do we run `python -m pytest` from the project root?”
- “Why does `divide(10, 0)` raise instead of returning a value?”
- “How does `requirements.txt` help another person set up the project?”

Do not require advanced fixtures, mocks, coverage tools, type checking or Ruff completion.

### 10. Ruff explanation (no exercise required)

Ask the learner to explain in plain language how Ruff can help maintain code quality: it checks style and common issues early and keeps formatting consistent. Ask for one distinction between a style issue and a correctness bug.

You do **not** need to see a Ruff installation, a Ruff run, or a lint-clean project. If the learner chose to explore Ruff as optional practice, acknowledge it as extra evidence, not as a requirement. Do not require `python -m compileall .` either.

## Mastery record

Use the programme mastery scale. Record a level for each required area; do not average away a gap.

| Area | 0 — Not started | 1 — Guided | 2 — Independent | 3 — Explain and adapt |
|---|---|---|---|---|
| Python foundations and CSV (Days 1–6) | | | | |
| Functions, modules and exceptions (Days 7, 9, 10) | | | | |
| OOP notification example (Day 12) | | | | |
| Mandatory DSA milestones (Days 4, 8, 11, 16, 18) | | | | |
| Generators (Day 13) | | | | |
| Comprehensions and sorting (Day 14) | | | | |
| Debugging and logging (Day 15) | | | | |
| Project environment and pytest (Day 17) | | | | |
| Explanation and independent execution | | | | |

Use the assessment dimensions when discussing a borderline outcome:

| Dimension | Weight | What to look for |
|---|---:|---|
| Conceptual understanding | 25% | Explains the idea and why it is used. |
| Practical implementation | 30% | Produces a working artifact. |
| Debugging and problem solving | 20% | Reads errors, tests hypotheses and fixes defects. |
| Explanation and communication | 15% | Describes choices and results clearly. |
| Independent execution | 10% | Makes progress without continuous prompting. |

## Gate decision

Record one decision using the programme framework:

- **Proceed:** the learner demonstrates at least independent performance on the required outcomes, including the tested project with a working virtual environment, debugging/logging and at least 10 passing pytest cases, and can explain the work.
- **Proceed with revision:** one or more specific gaps are identified and scheduled for review without blocking the next day.
- **Pause and reinforce:** a prerequisite is not yet secure enough for the next block; agree a focused review plan before moving on.

A high aggregate does not override a missing mandatory core task, a broken project virtual environment, fewer than 10 passing pytest cases, or an inability to explain the submitted work.

Record:

- learner;
- date and mentor;
- evidence inspected;
- collected pytest count and final result;
- environment check result (`which python`, requirements, README);
- debugging/logging demonstration summary;
- strongest area;
- gap or misconception;
- next action and review date;
- decision.

Example record:

```text
Learner:
Date:
Evidence inspected:
Pytest collected / passed:
Environment and requirements:
Debugging/logging evidence:
Mastery summary:
Strength:
Gap:
Next action:
Review date:
Decision:
```

## Follow-up rules

- Record learner-specific results only in that learner's private journey repository.
- Do not record private learner notes in this shared curriculum repository.
- Do not claim Gate G3 passed until each learner has been assessed individually.
- If a gap is found, link it to the relevant lesson and provide a small practice task rather than a full solution.
- After the gate, update the learner's individual progress and revision queue; update shared curriculum status only for material defects discovered here.
- Do not modify the workbook to match this assessment page; record any wording discrepancy separately.
