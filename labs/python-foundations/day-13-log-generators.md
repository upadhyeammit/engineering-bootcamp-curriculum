# Day 13 Lab — Log Line Generators

## Purpose

Practise writing generator functions that read a log file lazily, skip blank lines and filter lines containing uppercase `ERROR`. This is the one mandatory core task for Day 13.

## Workbook alignment

- **Day:** 13
- **One mandatory core task:** Create `log_lines.py` with generator `read_lines(path)` yielding non-empty lines and generator `error_lines(path)` yielding lines containing `ERROR`, using the supplied eight-line sample log.
- **Read first:** [Lesson 13 — Generators](../../subjects/python/lessons/13-generators.md)
- **Fixture:** [sample.log](../data/day13/sample.log) (eight lines, including one blank line)
- **Optional today:** The daily DSA Best Time to Buy and Sell Stock practice, the Fedora system-information and disk-space lab, and extra generator experiments. They are not additional required deliverables.

## Starting state

You have completed Days 1–12 and can:

- open and read a text file with `with open(...)`;
- write functions with parameters and return values;
- use loops, conditions and lists;
- create modules and run a `.py` file from a project folder.

From the root of your cloned curriculum repository (the folder containing `labs/`), create the project folder and copy the fixture:

```bash
mkdir -p ~/engineering/day13
cp labs/data/day13/sample.log ~/engineering/day13/sample.log
cd ~/engineering/day13
pwd
```

Keep the original fixture in the curriculum repository unchanged. Your folder should now look like:

```text
day13/
├── log_lines.py
└── sample.log
```

## Required file

```text
day13/
├── log_lines.py
└── sample.log
```

## Exact instructions

### 1. Write `read_lines(path)`

In `log_lines.py`, define:

```python
def read_lines(path):
    ...
```

It must:

1. Open the file in UTF-8 text mode inside a `with` statement.
2. Loop over the file object one line at a time.
3. Skip empty lines and lines containing only spaces or tabs.
4. Remove the newline terminator from each yielded line, but preserve other characters and spaces on the line.
5. `yield` the line instead of returning a list.

Do **not** use `.readlines()`, `.read()`, or build a list of all lines inside the function.

### 2. Write `error_lines(path)`

Define:

```python
def error_lines(path):
    ...
```

It must loop over `read_lines(path)` and `yield` only the lines containing the exact uppercase substring `ERROR`. It must not match lowercase `error` or mixed-case `Error`.

### 3. Add a small demonstration

Add an `if __name__ == "__main__":` block that prints each yielded line from `read_lines("sample.log")` and from `error_lines("sample.log")` with clear labels.

For example:

```python
if __name__ == "__main__":
    print("read_lines:")
    for line in read_lines("sample.log"):
        print(repr(line))

    print("error_lines:")
    for line in error_lines("sample.log"):
        print(line)
```

Using `repr(line)` helps you see leading/trailing spaces and confirm the newline has been removed.

### 4. Run and verify against the fixture

From `~/engineering/day13`:

```bash
python3 log_lines.py
```

Expected output for `sample.log`:

```text
read_lines:
'INFO service started'
'ERROR database connection failed'
'WARNING retry scheduled'
'INFO request accepted'
'error token not matched by uppercase filter'
'ERROR timeout while contacting upstream'
'INFO service stopped'
error_lines:
ERROR database connection failed
ERROR timeout while contacting upstream
```

Count the yielded values:

- `sample.log` has 8 lines total.
- Line 4 is blank, so `read_lines` yields **7** non-empty lines.
- `error_lines` yields **2** uppercase `ERROR` lines.
- The lowercase `error` line is not in the `error_lines` result.

## Required validation checks

Run these checks from `~/engineering/day13` after the main demonstration works. Save the commands and results in your notes or journey repository.

### Check 1: compare `list(read_lines(...))` with direct iteration

```bash
python3 -c 'from log_lines import read_lines; items = list(read_lines("sample.log")); print(len(items)); print(items)'
```

Expected: length `7`, matching the seven lines shown above (without `\n` at the end).

This check is only a validation shortcut for a small file. The `read_lines` implementation itself must still be lazy and must not build a list.

### Check 2: generator is consumed once

```bash
python3 -c 'from log_lines import read_lines; lines = read_lines("sample.log"); print(len(list(lines))); print(len(list(lines)))'
```

Expected:

```text
7
0
```

The first `list(...)` consumes the generator. The second sees the exhausted generator.

### Check 3: blank-only and whitespace-only file

Create a small test file, for example `blank_only.log`, containing only blank lines and spaces, then run:

```bash
python3 -c 'from log_lines import read_lines; print(list(read_lines("blank_only.log")))'
```

Expected output:

```text
[]
```

### Check 4: preserve non-newline whitespace

Create `spaced.log` with one line containing leading and trailing spaces, then check:

```bash
python3 -c 'from log_lines import read_lines; print(repr(list(read_lines("spaced.log"))[0]))'
```

The leading and trailing spaces should still appear inside the quoted string; only the newline terminator is gone.

### Check 5: lowercase `error` is not matched

The supplied fixture already includes:

```text
error token not matched by uppercase filter
```

Confirm this line is not printed by `error_lines`. Optionally create a file containing only that lowercase line and check that `error_lines` yields no lines.

### Check 6: missing-file behaviour

The generator should not catch or hide a missing file. Test in two steps:

```bash
python3 -c 'from log_lines import read_lines; g = read_lines("missing.log"); print("Generator created"); next(g)'
```

Expected:

- `Generator created` prints first.
- Then `next(g)` raises `FileNotFoundError`.

Also check that a `for` loop over `error_lines("missing.log")` raises `FileNotFoundError` when iteration begins.

**Caller-side handling check:** in a small test or note, catch the error in the caller and show a short message, for example:

```python
try:
    for line in read_lines("missing.log"):
        print(line)
except FileNotFoundError:
    print("Log file not found")
```

Do not put this catch inside `read_lines` or `error_lines`. Record the fact that the generator reports the missing file and leaves the decision to the caller.

## Expected behaviour summary

| Case | Expected |
|---|---|
| `read_lines("sample.log")` | 7 lines, blank line skipped, no trailing newline |
| `error_lines("sample.log")` | `ERROR database connection failed` and `ERROR timeout while contacting upstream` |
| Lowercase `error` line | Not matched by `error_lines` |
| Blank-only file | Yields nothing |
| Non-empty line with spaces | Spaces preserved except the newline |
| Same generator iterated twice | Second iteration yields nothing |
| Missing file | `FileNotFoundError` raised when iteration begins |
| Illegal shortcut in implementation | `.readlines()`, `.read()`, or collecting all lines into a list |

## Acceptance criteria

- [ ] `read_lines` and `error_lines` are generator functions using `yield`.
- [ ] `read_lines` opens UTF-8 text with `with` and iterates line by line.
- [ ] Empty and whitespace-only lines are skipped.
- [ ] Only the newline terminator is removed from yielded non-empty lines.
- [ ] `error_lines` matches uppercase `ERROR` only and yields lines containing it.
- [ ] The implementation does not load the whole file into a list.
- [ ] A generator is exhausted after one full iteration.
- [ ] A missing file raises `FileNotFoundError` when iteration begins and is not hidden inside the generators.
- [ ] The learner can explain lazy execution, exhaustion and missing-file timing.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `read_lines(...)` returns `None` or a single value | `return` is used instead of `yield`, or only one `yield` exists. | Yield inside the loop and ensure no early `return` stops it. |
| Blank line still appears | Emptiness was not checked. | Use `if not line.strip(): continue` or `if line.strip(): yield ...`. |
| Leading spaces disappeared from a message | `line.strip()` was yielded instead of `line.rstrip("\n")`. | Test with `.strip()` but yield the line with only `\n` removed. |
| Whole file loaded into memory | `.read()` or `.readlines()` is used inside the function. | Loop over the open file object and yield one line at a time. |
| Lowercase `error` line is matched | `.lower()` was used or `"error"` string typed. | Compare with uppercase `"ERROR"`. |
| Only lines starting with `ERROR` match | `startswith("ERROR")` is used. | Use `"ERROR" in line`. |
| Second loop yields nothing | You reused the same generator instead of calling `read_lines` again. | Create a new generator for a fresh pass. |
| `FileNotFoundError` appears before any iteration code | `open` is outside the generator function, or the function is not a generator. | Open the file inside the generator function and `yield` lines. The body runs only when iteration starts. |
| `ModuleNotFoundError` | Running from another folder or file not named `log_lines.py`. | `cd ~/engineering/day13`; check `pwd` and `ls`. |

## Evidence to submit

Save in your individual journey repository:

- `log_lines.py`;
- terminal output from `python3 log_lines.py`;
- output from the validation checks: 7 lines, consumed-once count `7` then `0`, missing-file `FileNotFoundError`;
- a short explanation of lazy execution, generator exhaustion and when the missing-file error occurs.

## Definition of done

Both generator functions work on the supplied fixture and validation cases. The learner can explain in their own words why the file is not loaded all at once, why a generator cannot be iterated twice, and why the missing-file error appears on iteration.

## Optional practice

After the core task works and you can explain it:

- Write a separate optional generator that yields lines containing `error` in any letter case.
- Create a synthetic log file with many lines and count them without building a list.
- Write a second optional generator that yields lines containing `error` in any letter case, without changing the required `error_lines` behaviour.

Do not treat the daily DSA problem or the Fedora system lab as additional required deliverables.

## Mentor notes

See [Mentor notes — Days 13–18](../mentor-notes/days-13-18.md#day-13) for the expected fixture counts, hint ladder, misconceptions and validation boundary.

- The workbook deliverable filename is `log_lines.py`; do not require `day13_generators.py`.
- Ask the learner to predict when the file opens before running the missing-file check.
- Do not accept `.readlines()` or a list built inside `read_lines` as the generator implementation.
