# Lesson 15 — Debugging and Logging

## Workbook alignment

- **Day:** 15
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Functions and return values (Day 7); conditions (Day 2); loops (Day 3); lists and dictionaries (Day 5); reading tracebacks and handling exceptions (Day 10); files (Day 6).
- **Mandatory core task:** Fix the supplied `buggy_debug.py` using `pdb`, and add useful logging to the second script `logging_demo.py`: INFO for processing start/completion, WARNING for skipped rows and ERROR for an unreadable file.
- **Optional today:** The daily DSA Two Sum II practice, the Fedora service/log inspection lab and extra debugging or logging experiments. They are reinforcement only.
- **Scope boundary:** Use `breakpoint()` and basic `logging` only. No advanced logging configuration (handlers, log rotation, multiple loggers) and no external logging libraries.

## Learning objectives

By the end of this lesson, I can:

- reproduce a defect before changing code;
- distinguish a symptom from a root cause;
- use `breakpoint()` and basic `pdb` commands to inspect a running program;
- fix one defect at a time and retest it;
- use the `logging` module with an appropriate severity level for operational events;
- choose between INFO, WARNING and ERROR for a given situation.

## New words

| Word | Plain-language meaning |
|---|---|
| Defect / bug | A mistake in code that makes it behave incorrectly. |
| Symptom | What you observe going wrong, such as a wrong number or a traceback. |
| Root cause | The actual line or logic error that produces the symptom. |
| Breakpoint | A temporary place where execution pauses so you can inspect values. |
| `pdb` | Python's built-in debugger. |
| Step | Run one line of code at a time in the debugger. |
| Logging | Recording what a program is doing while it runs, with a severity level. |
| Log level | A label showing how important a message is, such as INFO, WARNING or ERROR. |
| Severity | How serious or unexpected an event is. |

## Why debugging and logging matter

A traceback tells you where Python stopped, but it does not always reveal the logic mistake that caused the problem. A function may run without an error and still return the wrong answer. To find that kind of defect, you need to inspect values while the program runs.

Separately, real programs need a record of what happened: when processing started, which rows were skipped and whether a file could be read. `print()` is for output meant for the user. Logging is for operational messages that help you understand the program's behaviour later.

## 1. A repeatable debugging loop

Use the same steps every time:

1. **Reproduce** the problem with a small, known input.
2. **Record** the input, expected result and actual result.
3. **Locate** the smallest function or line where behaviour differs.
4. **Inspect** values and control flow using the debugger.
5. **Change one thing** and rerun the same case.
6. **Test a nearby boundary case** to check the fix.

Do not change several lines at once. If the result changes, you will not know which edit fixed the problem — or which edit introduced a new one.

A useful starting question is: “What did I expect, what did I get, and where is the first place those two stories differ?”

## 2. Using `breakpoint()` and `pdb`

### Pausing the program

Add a temporary call where you want to inspect state:

```python
def total_price(prices):
    total = 0
    breakpoint()
    for price in prices:
        total = total + price
    return total
```

When Python reaches `breakpoint()`, it opens the interactive `pdb` prompt in the terminal. The program pauses at that line.

### Useful `pdb` commands

| Command | Meaning |
|---|---|
| `n` (next) | Run the current line and pause at the next line in the same function. |
| `s` (step) | Step into a function call on the current line. |
| `c` (continue) | Continue running until the next breakpoint or the program ends. |
| `p expression` | Print the value of an expression, for example `p total` or `p len(prices)`. |
| `l` (list) | Show nearby source code with line numbers. |
| `q` (quit) | Stop debugging and exit the program. |

Example session idea: inside `total_price([100, 200])`, ask `p prices`, then `n` past the loop line, then `p total` after each pass. You can see the total change with each iteration instead of guessing.

You can also start debugging from the terminal before the script runs:

```bash
python3 -m pdb buggy_debug.py
```

Then use the same commands. Use `n` to move line by line, `s` to step into a function, and `p` to inspect variables.

### Common beginner observations

- If the program stops before printing anything, you may still be inside a function paused at a breakpoint.
- If `p some_name` gives `NameError`, that variable does not exist at the current point in execution yet.
- If you want to finish the current function and return to the caller, `r` (return) can help; you will meet it as you practise.
- **Remove or disable temporary `breakpoint()` calls after debugging.** Leaving one in a finished program makes it pause unexpectedly for the next person.
- If you run non-interactively and cannot type debugger commands, use a non-interactive test or remove the breakpoint before running the script normally.

## 3. Symptom versus root cause

Consider a function that should print the numbers `1` to `3`:

```python
def show_numbers(limit):
    for number in range(1, limit):
        print(number)
```

Calling `show_numbers(3)` prints `1` and `2`. The **symptom** is “3 is missing”. The **root cause** is `range(1, limit)`, which stops before `limit`.

Changing the symptom (for example, manually printing `3` afterwards) does not fix the pattern for `show_numbers(4)`. The fix must correct the range boundary so it works for any valid `limit`. This is an example of an **off-by-one** mistake: a boundary is one position too low or too high.

Other common causes you will meet in the lab:

- using the wrong variable when storing or comparing a value;
- dividing by a value that becomes zero;
- looping one item too few or too many times.

A debugger helps you see the variable values at the exact moment the logic goes wrong.

## 4. Logging with the `logging` module

Python's standard-library `logging` module records messages with a severity level.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(message)s",
)

logging.info("Processing started")
logging.warning("Skipped malformed row at line 2")
logging.error("Could not read input file: missing.csv")
```

Expected output on the terminal (logging writes to standard error by default):

```text
INFO:Processing started
WARNING:Skipped malformed row at line 2
ERROR:Could not read input file: missing.csv
```

`logging.basicConfig(...)` sets up the simplest possible output once at the start of a script. `level=logging.INFO` means INFO and more severe levels are shown; DEBUG is hidden. `format=...` prints the level name and message.

### Choosing a level

| Level | Use it for | Day 15 examples |
|---|---|---|
| `DEBUG` | Detailed developer diagnostics, usually hidden in normal runs | Not required today |
| `INFO` | Normal progress that is useful to know | Processing started; processing completed |
| `WARNING` | Something unexpected happened but the program can continue, often by skipping a bad item | A malformed row was skipped |
| `ERROR` | An operation failed and the program cannot complete that task | The input file was missing or unreadable |

Use `logging.info("Processing started")` at the start and `logging.info("Processing completed")` at the end of a successful run. Use `logging.warning(...)` when a bad row is skipped and processing continues. Use `logging.error(...)` when the file itself cannot be read.

### Formatting values in log messages

The logging module supports lazy formatting with `%s`:

```python
line_number = 2
logging.warning("Skipped malformed row at line %s", line_number)
```

This avoids building the string unless the message is actually emitted. For small beginner scripts, a normal formatted string also works, but the `%s` style is common in logging examples. Be consistent.

### Do not log secrets

Logs may be read by many people or kept for a long time. Never log passwords, tokens or unnecessary personal data. In this course all fixtures are synthetic.

## 5. Debugging and logging together

- Debugging is mostly a **development activity**: you pause the program and inspect it to find a defect.
- Logging is a **runtime record**: the program keeps running and writes useful events.
- A log message can help you reproduce a problem; the debugger helps you inspect the exact state behind it.
- Do not use `except Exception: pass` to “hide” an error. If an input file cannot be read, catch only the expected error (`OSError` for file problems) and log an ERROR message before returning.

## Predict before running

1. Suppose a loop is written `for index in range(0, len(items) - 1)`. For a list of three items, which indices run? Which index is skipped?
2. If a function stores a student's `name` in a variable but later compares that variable with a numeric score, what error or wrong result might appear?
3. If an expression divides by `whole - whole`, what exception occurs? Why might the debugger or your reading of the line matter more than the exception name alone?
4. For each situation, choose the log level:
   - “Processing started”;
   - “Row 2 has no score column; skipping it and continuing”;
   - “Could not open `rows.csv`; stopping”.
5. Which is more serious: a WARNING that is handled or an ERROR that stops a task? Why?

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Run a small loop with a temporary `breakpoint()` and use `p`, `n` and `c`. Write down the value of the loop variable at two points.
2. Create a tiny script that logs one INFO, one WARNING and one ERROR message. Run it and confirm the level names appear.
3. Explain in one sentence the difference between a symptom and a root cause using the `show_numbers` example.
4. Copy `buggy_debug.py` to a scratch folder and run it once. Write down the observed output and the exception type **before** trying any fix.
5. For the scratch copy, add a breakpoint inside one function and find the value that looks wrong. Fix only that function, rerun the original failing input and one nearby case, then repeat for the next function.

## Mandatory core task

Complete the [Day 15 Debugging and Logging lab](../../../labs/python-foundations/day-15-debugging-and-logging.md).

**Deliverables:**

- a corrected copy of `buggy_debug.py` in your Day 15 project folder with all three defects fixed;
- a completed copy of `logging_demo.py` that logs the required INFO, WARNING and ERROR messages;
- recorded evidence for each defect: input, observed result, root cause, correction and retested boundary case;
- terminal output showing the logging script run normally, with a bad row, and with a missing/unreadable file.

**Acceptance criteria:**

- [ ] Each of the three independent defects is reproduced, explained and fixed.
- [ ] Each fix is checked with the original failing input and one relevant boundary case.
- [ ] `pdb` is used to inspect live values for each defect, and temporary breakpoints are removed or disabled afterwards.
- [ ] `logging_demo.py` uses INFO for processing start and completion.
- [ ] Malformed rows are skipped with a WARNING that includes the line number.
- [ ] A missing or unreadable input file produces an ERROR message and a clean return without crashing.
- [ ] The learner can explain why each severity level was chosen.

**Definition of done:** the corrected scripts produce the expected outputs for all lab cases and the learner can describe how the debugger revealed each root cause.

## Good to know

- `breakpoint()` uses `pdb` by default. You do not need to install a separate debugger.
- `logging.exception(...)` can be used inside an `except` block to log an ERROR with traceback information. Today's lab asks for a clear ERROR message; keep it simple.
- Log messages usually go to standard error. If you redirect them to a file with the shell (`2>`) or configure logging differently, that is optional and not required today.
- The traceback line where Python stopped is not always the line containing the logic mistake. It is often where bad data finally caused a failure.

## Optional practice

Only after the core task works and you can explain it:

- Add a DEBUG message to `logging_demo.py` and show that it is hidden because the level is INFO.
- Debug another small function of your own with one off-by-one or wrong-variable defect.
- Read the Fedora service/log lab in the workbook and compare system logs with Python logging levels. Keep it optional.

## Explore later

- Logging to files, rotating logs and configuring multiple handlers.
- Using loggers with names for larger applications.
- Static analysis and linters.
- Writing automated tests for bugs you fix (introduced on Day 17).

## Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Changing code before reproducing the problem | You cannot tell which change fixed or hid the defect. | Run the small failing case first and record expected versus actual. |
| Changing multiple defects at once | A new mistake may be hidden inside the batch of edits. | Fix one defect, rerun its test, then move to the next. |
| Leaving `breakpoint()` in the finished file | The program pauses unexpectedly when someone runs it. | Remove temporary breakpoints after debugging. |
| Typing normal Python at the `pdb` prompt | `pdb` treats the line as a debugger command. | Use `p value` or `n`; use the `p` command to print. |
| Logging “started” as WARNING or ERROR | The severity is misleading. | Normal progress is INFO. |
| Logging a skipped bad row as ERROR | The program handled the row and continued; ERROR suggests the task failed. | Use WARNING for a recoverable skipped row. |
| Catching an unreadable file without logging | The user sees no reason why work stopped. | Log an ERROR with the path, then return cleanly. |
| Catching every exception and continuing | Real programming mistakes are hidden. | Catch only the expected file error (`OSError`) and let bugs surface. |
| Logging secrets or personal data | Sensitive information leaks into output or files. | Log only what is needed; use synthetic data in exercises. |

## Check your understanding

1. What is the difference between a symptom and a root cause?
2. What does `breakpoint()` do, and which command continues execution?
3. Which `pdb` command prints the value of a variable?
4. How does an off-by-one defect show up in a loop?
5. Why is a skipped malformed row a WARNING instead of an ERROR?
6. Which level should be used for “Processing completed”?
7. Why should you avoid `except Exception: pass` around a file read?
8. Why must temporary breakpoints be removed before finishing?

## Reflection

- What can I now do?
- What is still unclear?
- What evidence shows that I located a defect with the debugger rather than guessing?
