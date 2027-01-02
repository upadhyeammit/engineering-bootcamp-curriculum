# Day 7 Lab — Math Utility Module

## Purpose

Practise writing reusable functions with parameters and return values, then import and call them from a separate program.

## Workbook alignment

- **Day:** 7
- **One mandatory core task:** Create `math_utils.py` with `add`, `subtract`, `multiply`, `safe_divide` and `average`; import and call the functions from `run_math.py`.
- **Read first:** [Lesson 07 — Functions and Return Values](../../subjects/python/lessons/07-functions-and-return-values.md)
- **Optional today:** Extra function exercises, the daily DSA problem and the Fedora lab. They are not additional required deliverables.
- **Weekly consolidation:** Day 7 uses the weekly-consolidation routine in the evidence block. It does not add another coding task.

## Starting state

You have completed Days 1–6 and can:

- create and run `.py` files from the terminal;
- use variables, `input()`, `float()`, conditions, loops and lists;
- read simple error messages.

Create a new project folder:

```bash
mkdir -p ~/engineering/day07
cd ~/engineering/day07
pwd
```

You should be inside `~/engineering/day07`.

## Required files

Create these two files in `~/engineering/day07`:

```text
day07/
├── math_utils.py
└── run_math.py
```

## Exact instructions

### 1. Create `math_utils.py`

Add these functions, one at a time:

1. `add(a, b)` — returns `a + b`.
2. `subtract(a, b)` — returns `a - b`.
3. `multiply(a, b)` — returns `a * b`.
4. `safe_divide(a, b)` — returns `a / b`, but returns `None` when `b == 0`.
5. `average(numbers)` — returns the arithmetic mean of a non-empty list of numbers.
   - `average([])` must raise `ValueError` with a clear message. Returning `None` is not accepted for this task.
   - Add an `if` check at the start of `average`; if the list is empty, raise `ValueError` with a clear message.
   - Otherwise calculate the total with a loop, divide by the number of items, and return the result.

Requirements:

- Each function must take its values as arguments.
- Do not call `input()` inside `math_utils.py`.
- Use `return` so the caller receives a value.

### 2. Create `run_math.py`

Create `run_math.py` beside `math_utils.py`.

1. Import `math_utils`.
2. Call `add`, `subtract`, `multiply` and `safe_divide` with `8` and `2`.
3. Call `safe_divide(8, 0)` to show the safe zero-division result.
4. Call `average` with `[1, 2, 3, 4]`.
5. Call `average` with a list containing floats such as `[1.5, 2.5]`.
6. Print a clear label before each result.

Do not call `average([])` inside `run_math.py` yet; test that case separately in step 4 so the output is easy to read.

### 3. Run the demonstration

```bash
python3 run_math.py
```

Compare your output with the expected results below.

### 4. Check the empty-list behaviour separately

Run:

```bash
python3 -c "import math_utils; math_utils.average([])"
```

You should see a `ValueError` message. This is expected. It shows that `average` refuses to divide by zero when there are no numbers. You will learn how to catch and handle exceptions on Day 10.

### 5. Check floating-point results

Call `add(1.5, 2.5)` and `safe_divide(7.5, 2.5)`. Confirm that floats work as well as integers.

## Expected behaviour

Your `run_math.py` output should include results equivalent to:

```text
Add: 10
Subtract: 6
Multiply: 16
Safe divide: 4.0
Safe divide by zero: None
Average: 2.5
Average float: 2.0
```

The labels can be your own wording, but the values and order should reflect the calls you made.

## Acceptance criteria

- [ ] `math_utils.py` exists and defines all five required functions.
- [ ] Each function returns its result; it does not only print it.
- [ ] Utility functions do not call `input()`.
- [ ] `safe_divide(8, 0)` returns `None`.
- [ ] `average([1, 2, 3, 4])` returns `2.5`.
- [ ] `average([])` raises `ValueError`.
- [ ] `run_math.py` imports `math_utils` and calls the functions.
- [ ] The program runs from `~/engineering/day07` with `python3 run_math.py`.

## Suggested test cases

| Function call | Expected result |
|---|---|
| `add(8, 2)` | `10` |
| `subtract(8, 2)` | `6` |
| `multiply(8, 2)` | `16` |
| `add(1.5, 2.5)` | `4.0` |
| `safe_divide(8, 2)` | `4.0` |
| `safe_divide(7.5, 2.5)` | `3.0` |
| `safe_divide(8, 0)` | `None` |
| `average([1, 2, 3, 4])` | `2.5` |
| `average([1.5, 2.5])` | `2.0` |
| `average([])` | raises `ValueError` |

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'math_utils'` | Running from the wrong folder, or file saved in another folder. | Run `cd ~/engineering/day07`, then `pwd` and `ls`. |
| `NameError` for a function name | Typo or function was not defined. | Check spelling and indentation in `math_utils.py`. |
| Results print but cannot be stored | `print` used instead of `return` in a utility function. | Replace the display line with `return`. |
| `Safe divide by zero: 0` or a traceback | Missing zero check or dividing anyway. | Check `if b == 0:` before `return a / b`. |
| `average([])` gives a division-by-zero error instead of `ValueError` | Empty check missing or division happens before the check. | Check `len(numbers) == 0` first and `raise ValueError(...)`. |
| `run_math.py` asks for input | An `input()` call was placed in a utility function. | Move input prompts out of utility functions; this task uses fixed test values. |
| Floats display as `10.0` instead of `10` | Python prints `10.0` for a float result; this is expected. | Compare values, not exact text, where appropriate. |

## Evidence to submit

Save in your individual journey repository:

- `math_utils.py`;
- `run_math.py`;
- a terminal output capture of `python3 run_math.py`;
- a screenshot or copied output showing the expected `ValueError` for `average([])`;
- a short reflection explaining:
  - what `return` does compared with `print`;
  - why utility functions take arguments and do not call `input()`;
  - what `safe_divide(8, 0)` returns;
  - why `average([])` raises `ValueError`.

Day 7 also includes the weekly consolidation/reflection routine in your journey repository. Complete the normal weekly review, but do not treat it as another coding task or additional deliverable.

## Definition of done

The learner has created both files, run the demonstration, verified the edge cases, can explain `return` versus `print`, and can explain why utility functions should be reusable and independent of terminal input.

## Optional practice

After the core task works and you can explain it:

- Add a `square(number)` or `is_even(number)` function in a scratch file.
- Write a function that returns the maximum number from a list.
- Experiment with changing `safe_divide` to explain a different zero-division policy in your notes.

## Mentor notes

See [Mentor notes — Days 7–12](../mentor-notes/days-07-12.md#day-7) for hints, expected observations and common misconceptions.

- Do not provide a completed `math_utils.py` to a learner who has not attempted the task.
- Ask the learner to explain the difference between returning and printing before giving hints.
- The `ValueError` for `average([])` is intentionally introduced before Day 10 exception handling. Explain that raising and catching are different skills.
