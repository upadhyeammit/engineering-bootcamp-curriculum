# Gate G2 — Functions, Modules and OOP

**When:** Day 12  
**Workbook gate:** G2 — Functions, modules and OOP  
**Evidence:** Source files, tests and oral explanation  
**Rule:** This gate checks the mandatory core outcomes of Days 7–12 only. Optional exercises and secondary labs must not be required.

## Purpose

Use this gate to review whether the learner can:

- use functions and modules;
- handle common exceptions;
- implement and explain a simple class with methods, inheritance/overriding and composition;
- connect the selected core tasks from Days 7–12 into a coherent body of evidence.

This is an evidence review and oral explanation, not a new coding assignment. Use the artifacts the learner already completed for the daily core tasks. Do not ask for a second implementation of a task or require optional work.

## Workbook pass criteria

> Can use functions and modules, handle common exceptions, and implement and explain a simple class with methods and composition/inheritance examples.

## Mandatory evidence to inspect

| Day | Core evidence | Required file or artifact |
|---:|---|---|
| 7 | Functions and reusable module | `math_utils.py`, `run_math.py` |
| 8 | Valid palindrome | `valid_palindrome.py` |
| 9 | Small package and imports | `texttools/__init__.py`, `normalize.py`, `counts.py`, `app.py` |
| 10 | Safe division CLI | `safe_division.py` |
| 11 | Two Sum hash-map milestone | `two_sum.py` |
| 12 | OOP notification example | `notifications.py` |
| 12 | Oral explanation | Learner explains their own code and choices |

The learner's artifacts may be in their individual journey repository or shown from the Day 7–12 project folders. Record outcomes in the learner's private journey repository, not in this shared curriculum repository.

## Explicitly not required

Do **not** require any of the following for this gate:

- `ticket_price.py` or the Day 8 extra function-argument examples;
- `bank_account.py` or the Day 11 optional class exercise;
- `FakeNotifier` or any extra notifier class;
- daily DSA problems that were not milestone core tasks;
- Fedora navigation, search, permissions or process labs;
- pytest, Ruff or a virtual environment (introduced later);
- every example or extension inside a lesson.

The workbook's mandatory DSA milestones for this block are the Day 8 palindrome and Day 11 Two Sum. They are included because the workbook's G2 mandatory evidence names them.

## Suggested gate process

Allow a calm, individual conversation. Estimate 30–45 minutes; this is an assessment checkpoint, not a race. Both learners should be assessed separately.

### 1. Evidence check

Ask the learner to show the required files and their saved terminal outputs. Confirm that the files run and are the learner's own work.

If a required file is missing, record the gap and continue with the remaining checks. Do not silently mark the gate passed.

### 2. Day 7 — Functions and a reusable module

Ask the learner to run:

```bash
cd ~/engineering/day07
python3 run_math.py
```

Check:

- `add`, `subtract`, `multiply`, `safe_divide` and `average` behave as specified;
- `math_utils.py` does not call `input()`;
- the learner can explain the difference between `return` and `print`;
- the learner can explain what `safe_divide(8, 0)` returns;
- the learner can explain what `average([])` does and why.

Ask one question from:

- “Why are these functions easier to test than code that reads `input()`?”
- “What happens if a function only prints and does not return?”
- “What does `None` mean in your `safe_divide` result?”

### 3. Day 8 — Valid palindrome

Ask the learner to run or demonstrate `valid_palindrome.py` with the required inputs.

Check:

- `"level"` → `True`;
- `"A man, a plan, a canal: Panama"` → `True`;
- `""` → `True`;
- normalisation lowers case and keeps only alphanumeric characters;
- the solution uses two pointers, not only reversal.

Ask the learner to explain:

- why normalisation happens before comparison;
- how `left` and `right` move;
- why the loop stops when `left < right` is no longer true;
- why the empty string returns `True`.

Optional adaptation question, answered orally, not coded:

- “What would your function return for `"race a car"`? Explain why.”

### 4. Day 9 — Package and imports

From `~/engineering/day09`, ask the learner to run:

```bash
python3 app.py
```

Then run the import check:

```bash
python3 -c 'from texttools.normalize import clean_text; print(clean_text(" Hi "))'
```

Check:

- the package contains `__init__.py`, `normalize.py` and `counts.py`;
- `app.py` imports and uses both functions from the package;
- `clean_text(" Hi ")` prints `Hi`;
- the package folder is named `texttools`, as required.

Ask the learner to explain:

- the difference between a module and a package;
- why `__init__.py` is present;
- what happens when `app.py` is run from the wrong folder;
- what `if __name__ == "__main__":` does.

### 5. Day 10 — Exceptions and CLI handling

From `~/engineering/day10`, ask the learner to run the four required cases and explain the results and exit statuses:

```bash
python3 safe_division.py 10 2
echo $?
python3 safe_division.py ten 2
echo $?
python3 safe_division.py 10 0
echo $?
```

Check:

- valid input prints a result and exits `0`;
- nonnumeric input shows the `ValueError` message and exits nonzero;
- zero divisor shows the `ZeroDivisionError` message and exits nonzero;
- `ValueError` and `ZeroDivisionError` are caught separately;
- no broad `except Exception` or bare `except` is used.

Ask the learner to explain:

- what `sys.argv` contains;
- why its items must be converted to `float`;
- why separate handlers are better than one generic message;
- one place where `try`/`except` helps in a real program.

### 6. Day 11 — Two Sum

Ask the learner to show or run `two_sum.py`.

Check:

- the brute-force function is present and the learner can explain it first;
- the dictionary function returns the correct indices;
- `[2, 7, 11, 15]`, target `9` → `[0, 1]`;
- `[3, 3]`, target `6` → `[0, 1]`;
- a no-solution case returns `[]`.

Ask the learner to explain:

- what `seen` stores;
- why the current value is stored after checking for `needed`;
- why `[3, 3]` works;
- why the brute-force version is slower as the list grows;
- why the dictionary uses extra memory.

### 7. Day 12 — OOP notification example

From `~/engineering/day12`, ask the learner to run:

```bash
python3 notifications.py
```

Check:

- `EmailNotifier` and `ConsoleNotifier` inherit from `Notifier`;
- both override `send`;
- `AlertService` receives a notifier and calls `send`;
- no real email or network connection is used;
- the learner can explain inheritance, overriding and composition in their own words.

Ask:

- “Which line proves `ConsoleNotifier` inherits from `Notifier`?”
- “Which method is overridden?”
- “Why is `AlertService` a composition relationship rather than inheritance?”
- “If we added another notifier, would `AlertService` need to change? Why or why not?”

Do not require the learner to write `FakeNotifier` at the gate. It is optional practice.

## Mastery record

Use the programme mastery scale. Record a level for each required area; do not average away a gap.

| Area | 0 — Not started | 1 — Guided | 2 — Independent | 3 — Explain and adapt |
|---|---|---|---|---|
| Functions and return values (Day 7) | | | | |
| Module/package imports (Day 9) | | | | |
| Palindrome and two pointers (Day 8) | | | | |
| Exceptions and CLI handling (Day 10) | | | | |
| Two Sum and dictionary lookup (Day 11) | | | | |
| Classes, inheritance and composition (Day 12) | | | | |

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

- **Proceed:** the learner demonstrates at least independent performance on the required outcomes and can explain the work.
- **Proceed with revision:** one or more specific gaps are identified and scheduled for review without blocking the next day.
- **Pause and reinforce:** a prerequisite is not yet secure enough for the next block; agree a focused review plan before moving on.

Record:

- learner;
- date and mentor;
- evidence inspected;
- strongest area;
- gap or misconception;
- next action and review date;
- decision.

Example record:

```text
Learner:
Date:
Evidence inspected:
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
- Do not claim Day 12 Gate G2 passed until the learner has been assessed individually.
- If a gap is found, link it to the relevant lesson and provide a small practice task rather than a full solution.
- After the gate, update the learner's individual progress and revision queue; update shared curriculum status only for material defects discovered here.
