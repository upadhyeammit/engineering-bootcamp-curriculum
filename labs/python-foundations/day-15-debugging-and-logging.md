# Day 15 Lab — Debugging and Logging

## Purpose

Reproduce and fix three independent defects using `pdb`, then add useful INFO, WARNING and ERROR logging to a separate script. This is the one mandatory core task for Day 15.

## Workbook alignment

- **Day:** 15
- **One mandatory core task:** Debug the supplied buggy script with `pdb`, and add useful logging to the second script: INFO for start/completion, WARNING for a skipped row, and ERROR for a failed file read.
- **Read first:** [Lesson 15 — Debugging and Logging](../../subjects/python/lessons/15-debugging-and-logging.md)
- **Fixtures:**
  - [buggy_debug.py](../data/day15/buggy_debug.py)
  - [logging_demo.py](../data/day15/logging_demo.py)
  - [rows_good.csv](../data/day15/rows_good.csv)
  - [rows_with_bad_row.csv](../data/day15/rows_with_bad_row.csv)
- **Optional today:** The daily DSA Two Sum II practice, the Fedora service/log inspection lab, and extra debugging or logging experiments. They are not additional required deliverables.

## Starting state

You have completed Days 1–14 and can:

- write and call functions with parameters and return values;
- read a Python traceback;
- catch expected exceptions such as `OSError` (Day 10);
- run scripts from a project folder;
- work with lists, dictionaries and generators.

From the root of your cloned curriculum repository (the folder containing `labs/`), create the project folder and copy all four fixtures:

```bash
mkdir -p ~/engineering/day15
cp labs/data/day15/buggy_debug.py ~/engineering/day15/
cp labs/data/day15/logging_demo.py ~/engineering/day15/
cp labs/data/day15/rows_good.csv ~/engineering/day15/
cp labs/data/day15/rows_with_bad_row.csv ~/engineering/day15/
cd ~/engineering/day15
pwd
```

Keep the original fixtures in the curriculum repository unchanged. Edit only your copies.

Your folder should look like:

```text
day15/
├── buggy_debug.py
├── logging_demo.py
├── rows_good.csv
└── rows_with_bad_row.csv
```

## Part A — Debug and fix `buggy_debug.py`

The script contains three independent defects. The defects are in separate functions, so each can be reproduced, debugged and fixed on its own. Do not change all three at once.

| Function | Defect type to look for |
|---|---|
| `average_score(scores)` | Off-by-one boundary |
| `highest_score(records)` | Wrong variable reference |
| `percentage(part, whole)` | Division by zero |

### 1. Reproduce first

Run the unmodified copy:

```bash
python3 buggy_debug.py
```

Record:

- the printed output you see;
- any traceback and its exception type;
- what each function should have returned.

Expected correct behaviour:

| Call | Expected result |
|---|---|
| `average_score([60, 70, 80])` | `70.0` |
| `highest_score([{"name": "Asha", "score": 80}, {"name": "Ravi", "score": 90}])` | `"Ravi"` |
| `percentage(2, 5)` | `40.0` |

Do not edit anything until you have recorded the observed failures.

### 2. Use `pdb` to inspect each function

For each defect separately:

1. Add a temporary `breakpoint()` in the relevant function where you want to pause. Good places are just before a loop or just before the return line.
2. Run the script or call the function with the small input from the table.
3. Use `n`, `s`, `p`, `l`, `c` and `q` to inspect values. For example:
   - inspect the loop range and index in `average_score`;
   - inspect the variables used for the best score and best name in `highest_score`;
   - inspect `part` and `whole` in `percentage`.
4. Write down the exact value that is wrong and the line that causes it.
5. Remove the temporary `breakpoint()` or leave it disabled while not debugging.

Suggested debugger commands:

```text
p scores
p index
p record
p best_name
p best_score
p part
p whole
```

If you see output such as `90` where you expected `"Ravi"`, you have found a clue about a wrong variable. Do not guess: check the relevant line in the source with `l` and step through the assignment.

### 3. Fix one defect at a time

For each defect:

1. Make one small correction.
2. Rerun the original failing input and confirm the expected value.
3. Rerun one nearby boundary case.
4. Continue to the next defect.

Useful boundary checks:

| Function | Original failing case | Boundary check |
|---|---|---|
| `average_score` | `average_score([60, 70, 80])` → `70.0` | `average_score([5])` → `5.0` |
| `highest_score` | `highest_score([Asha 80, Ravi 90])` → `"Ravi"` | `highest_score([Asha 80, Ravi 70])` → `"Asha"` |
| `percentage` | `percentage(2, 5)` → `40.0` | `percentage(0, 5)` → `0.0` |

Do not replace the functions with completely different algorithms unless you can explain why the original structure was wrong. The task is to find and fix the stated defects.

### 4. Verify the final script

After all three fixes, remove all temporary `breakpoint()` calls and run:

```bash
python3 buggy_debug.py
```

Expected output:

```text
Average: 70.0
Highest: Ravi
Percentage: 40.0
```

Record the final output.

### 5. Record the debugging evidence

For each of the three defects, write a short note with:

- the input you used;
- the observed behaviour before the fix;
- what the debugger showed;
- the root cause in your own words;
- the correction you made;
- the boundary case result.

You can keep these notes in your journey repository or in a `debug_notes.md` in your Day 15 folder. The notes are evidence of understanding; they are not a second coding task.

## Part B — Add logging to `logging_demo.py`

The starter script already has:

- `import logging`;
- a simple `logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")`;
- an INFO message for processing start and completion;
- a loop over a CSV-like input file;
- checks for blank lines, rows without exactly two comma-separated parts, and non-integer scores;
- a `try`/`except OSError` around opening the file.

Your job is to fill in the `TODO` comments with appropriate logging calls. Use only basic `logging` calls. Do not add advanced handlers or multiple loggers.

### Required log messages

| Situation | Level | Suggested message format |
|---|---|---|
| Processing begins | `INFO` | `Processing started` |
| A row is malformed or blank and is skipped | `WARNING` | `Skipped malformed row at line <line_number>` |
| Processing completes successfully | `INFO` | `Processing completed` |
| Input file is missing or cannot be opened | `ERROR` | `Could not read input file: <path>` |

Use the `line_number` provided by `enumerate` so the warning identifies the bad row. In the `OSError` handler, log the ERROR message and return cleanly. Do not catch every exception and do not hide the file problem silently.

Existing `logging.info(...)` lines for start and completion are already in the starter. Keep them. Add the WARNING calls in each skip branch and the ERROR call in the file-error branch.

### Test the three scenarios

From `~/engineering/day15`:

**1. Valid input**

```bash
python3 logging_demo.py rows_good.csv
```

Expected output:

```text
INFO:Processing started
INFO:Processing completed
```

**2. One intentionally bad row**

```bash
python3 logging_demo.py rows_with_bad_row.csv
```

The bad row is line 2: `Ravi,not-a-number`. Expected output:

```text
INFO:Processing started
WARNING:Skipped malformed row at line 2
INFO:Processing completed
```

**3. Missing input file**

```bash
python3 logging_demo.py missing.csv
```

Expected output:

```text
INFO:Processing started
ERROR:Could not read input file: missing.csv
```

No Python traceback should appear, and the program should exit cleanly. The exact wording of your ERROR message may be similar as long as it names the file, uses the ERROR level and returns cleanly. For the warning, include the line number.

### Explain your severity choices

Write two or three sentences:

- Why is a skipped malformed row a WARNING instead of an ERROR?
- Why is a missing input file an ERROR?
- Why is processing start/completion INFO?

## Expected behaviour summary

| Script or case | Expected |
|---|---|
| Fixed `buggy_debug.py` | `Average: 70.0`, `Highest: Ravi`, `Percentage: 40.0` |
| `logging_demo.py rows_good.csv` | INFO start, INFO completed |
| `logging_demo.py rows_with_bad_row.csv` | INFO start, WARNING line 2, INFO completed |
| `logging_demo.py missing.csv` | INFO start, ERROR path, clean return |
| Temporary `breakpoint()` calls | Removed from final scripts |

## Acceptance criteria

- [ ] All three defects are reproduced before being fixed.
- [ ] `pdb` is used to inspect the relevant variables for each defect.
- [ ] The supplied script is fixed independently for off-by-one, wrong-variable and division-by-zero defects.
- [ ] Original failing input and one boundary case pass for each function.
- [ ] Final `buggy_debug.py` has no temporary breakpoints and produces the expected output.
- [ ] `logging_demo.py` logs INFO start and completion, WARNING for skipped bad rows with line number, and ERROR for an unreadable file.
- [ ] All three logging scenarios have been run and observed.
- [ ] The learner can explain the root cause of each defect and each severity choice.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `average_score([60, 70, 80])` returns `43.333333333333336` instead of `70.0` | Loop stops one item early. | Check the range boundary with `p index` and `p len(scores)`. |
| `average_score` crashes on empty list | Division by zero for empty input; outside the required cases. | Do not test empty input as a required case unless you add a clear rule; keep the original task scope. |
| `highest_score` returns a number instead of a name | Wrong variable assigned when a new highest score is found. | Check both variables after the `if` with `p best_name` and `p best_score`. |
| `percentage(2, 5)` raises `ZeroDivisionError` | Denominator evaluates to zero. | Inspect `whole` and the division line; the denominator should use the real whole value. |
| Program pauses at `(Pdb)` when running normally | A temporary `breakpoint()` is still present. | Remove all `breakpoint()` calls from final scripts. |
| `NameError` at the `pdb` prompt | Variable is not defined yet at that paused line. | Step forward with `n` or choose a later breakpoint. |
| No `WARNING` line for bad row | Warning branch still has TODO `continue` only. | Add `logging.warning(...)` before `continue`. |
| Bad row warning lacks line number | `line_number` not included. | Use `"Skipped malformed row at line %s", line_number`. |
| Missing file prints traceback | `OSError` branch still raises or `open` is outside `try`. | Keep the read inside `try`, catch `OSError`, log ERROR and return. |
| Validation output missing | Logging uses correct levels but the learner did not run scenarios. | Run all three commands and save terminal output. |

## Evidence to submit

Save in your individual journey repository:

- fixed `buggy_debug.py` (no temporary breakpoints);
- completed `logging_demo.py`;
- terminal output for the three logging scenarios;
- debugging notes for the three defects: input, observed behaviour, debugger observation, root cause, correction and boundary test;
- brief explanation of severity choices.

## Definition of done

All three defects are fixed and explained, the corrected script produces the expected output, and the logging script shows the required INFO, WARNING and ERROR messages in the right situations. The learner can describe what `pdb` revealed and why each log level was chosen.

## Optional practice

After the core task works and you can explain it:

- Add a DEBUG message to `logging_demo.py` and confirm it is hidden at INFO level.
- Use `pdb` to step through one of your earlier programs and inspect a loop variable.
- Try logging a malformed row in a file you create with two bad rows and verify both line numbers appear.
- Read the optional Fedora service/log lab if you want to compare system logs with Python logging. Do not change services.

Do not make extra logging configuration or the daily DSA Two Sum II problem a completion requirement.

## Mentor notes

See [Mentor notes — Days 13–18](../mentor-notes/days-13-18.md#day-15) for expected values, root-cause reference, hint ladder and safety boundaries.

- Ask for reproduction and observed values before offering any hint.
- Require live `pdb` inspection; do not accept a guess as evidence.
- Keep the three defects independent: fix and test one at a time.
- Check that the learner can distinguish an exception traceback from an application log message.
