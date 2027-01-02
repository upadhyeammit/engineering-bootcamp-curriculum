# Day 10 Lab — Safe Division CLI

## Purpose

Build a small command-line program that converts two inputs to numbers, divides them, and handles invalid input and division by zero with separate, friendly error messages and nonzero exit statuses.

## Workbook alignment

- **Day:** 10
- **One mandatory core task:** Build `safe_division.py` to parse two command-line inputs and handle `ValueError` and `ZeroDivisionError` separately.
- **Read first:** [Lesson 10 — Exceptions and Command-Line Input](../../subjects/python/lessons/10-exceptions-and-cli-input.md)
- **Optional today:** `validate_age.py`, blank-name validation, the daily DSA problem and the Fedora log-search lab. They are not extra required deliverables.
- **Explore later:** A custom exception class such as `InvalidRecordError` needs classes from Day 11. Do not make it part of today's core task.

## Starting state

You have completed Days 7–9 and can:

- create functions and return values;
- import modules and run a file from a project folder;
- explain what a module and package are.

Create a project folder:

```bash
mkdir -p ~/engineering/day10
cd ~/engineering/day10
pwd
```

## Required files

```text
day10/
└── safe_division.py
```

## Exact instructions

### 1. Create the file skeleton

Create `safe_division.py` with:

- `import sys`;
- a `main()` function;
- an `if __name__ == "__main__":` block that calls `sys.exit(main())`.

You will fill in the missing steps below. Do not copy a finished program from another source; type each part and run it as you go.

### 2. Read two command-line inputs

Inside `main()`:

1. Check that exactly two values were supplied after the script name. If not, print a short usage message and return `1`.
2. Convert `sys.argv[1]` and `sys.argv[2]` to `float`.
3. Put the conversion inside `try` with `except ValueError`.
4. In the `except ValueError` block, print:

   ```text
   Error: both inputs must be numbers.
   ```

   and return `1`.

Remember that `sys.argv` values are strings, and `sys.argv[0]` is the script name.

### 3. Divide safely

After both numbers are converted successfully:

1. Put `result = first / second` inside a `try`.
2. Catch `ZeroDivisionError` separately.
3. Print:

   ```text
   Error: cannot divide by zero.
   ```

   and return `1`.

### 4. Print the result and return success

If division succeeds:

```text
Result: <value>
```

For example, `10 / 2` displays `Result: 5.0`.

Return `0` so `sys.exit(main())` reports success.

### 5. Run the required tests

From `~/engineering/day10`, run each command and check the message and exit status.

```bash
python3 safe_division.py 10 2
echo $?
```

Expected:

```text
Result: 5.0
0
```

```bash
python3 safe_division.py 7.5 2.5
echo $?
```

Expected:

```text
Result: 3.0
0
```

```bash
python3 safe_division.py ten 2
echo $?
```

Expected:

```text
Error: both inputs must be numbers.
1
```

```bash
python3 safe_division.py 10 0
echo $?
```

Expected:

```text
Error: cannot divide by zero.
1
```

Here `echo $?` prints the exit status of the previous command. It is a shell command, not Python code.

### 6. Check that you did not use a broad handler

Search your file for `except`. You should see only specific handlers such as:

```python
except ValueError:
```

and

```python
except ZeroDivisionError:
```

Do not use `except Exception:` or bare `except:`.

### 7. Optional argument-count check

If you add an argument-count check, run:

```bash
python3 safe_division.py 10
echo $?
```

Expected: a short usage message and exit status `1`. This is good practice, but the four required tests above are the acceptance checks.

## Expected behaviour

- Valid numbers print `Result: ...` and exit with status `0`.
- Nonnumeric text prints `Error: both inputs must be numbers.` and exits with status `1`.
- A zero divisor prints `Error: cannot divide by zero.` and exits with status `1`.
- No traceback is shown for the three handled error cases.

## Acceptance criteria

- [ ] `safe_division.py` reads exactly two inputs from `sys.argv`.
- [ ] Inputs are converted with `float`.
- [ ] `ValueError` is handled separately from `ZeroDivisionError`.
- [ ] Each error has a clear, different message.
- [ ] Valid input prints a result and exits with `0`.
- [ ] Invalid input exits with a nonzero status.
- [ ] No bare `except:` or `except Exception:` is used.
- [ ] The learner can explain what `sys.argv` contains and why its items are strings.

## Suggested test cases

| Command | Expected message | Exit status |
|---|---|---:|
| `python3 safe_division.py 10 2` | `Result: 5.0` | `0` |
| `python3 safe_division.py 7.5 2.5` | `Result: 3.0` | `0` |
| `python3 safe_division.py ten 2` | `Error: both inputs must be numbers.` | `1` |
| `python3 safe_division.py 10 0` | `Error: cannot divide by zero.` | `1` |
| `python3 safe_division.py 10` | usage message (optional check) | `1` |
| `python3 safe_division.py 3 8` | `Result: 0.375` | `0` |

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `IndexError: list index out of range` | Fewer than two values were supplied, or arguments were read before checking. | Pass two values and check `len(sys.argv)`; add an argument-count check. |
| `NameError: name 'sys' is not defined` | `import sys` is missing. | Add `import sys` at the top. |
| `ValueError` traceback appears | `float(...)` is outside the `try` or the wrong exception is caught. | Put conversion inside `try` and catch `ValueError`. |
| `ZeroDivisionError` traceback appears | Division is outside the `try` or `ZeroDivisionError` is not caught. | Put division inside `try` and catch `ZeroDivisionError`. |
| Both error cases print the same message | One general handler is used for both errors. | Add two separate `except` blocks with different messages. |
| Program prints an error but `echo $?` prints `0` | It prints but returns normally. | Return a nonzero code and wrap `main()` in `sys.exit(...)`. |
| `except Exception:` appears | The learner used a broad catch. | Replace it with specific exception types. |
| File not found | Wrong working directory. | `cd ~/engineering/day10`; check with `pwd` and `ls`. |

## Evidence to submit

Save in your individual journey repository:

- `safe_division.py`;
- terminal output showing the four required tests and `echo $?` results;
- a short explanation of the difference between `ValueError` and `ZeroDivisionError`;
- a short explanation of why the handlers are separate and why broad `except Exception` is avoided.

## Definition of done

The program handles valid numbers, invalid text and a zero divisor as specified, returns the correct exit statuses, and the learner can explain `sys.argv`, `try`/`except`, and why specific exceptions are caught.

## Optional practice

After the core task works and you can explain it:

- Write `validate_age.py` using `raise ValueError` for ages outside `0–120`.
- Revisit Day 6’s CSV report and catch `FileNotFoundError` with a friendly message. Keep this optional; it is not a second required Day 10 artifact.
- Add a `finally` message that prints after each calculation.
- Try passing a decimal number and confirm the result.

Do not make a custom exception class part of today's required work. That needs Day 11 classes.

## Mentor notes

See [Mentor notes — Days 7–12](../mentor-notes/days-07-12.md#day-10) for hints, expected outputs and common misconceptions.

- Make the learner run the command and `echo $?` themselves.
- If they use one handler for both errors, ask them to explain which problem the user would see.
- Explain that `ValueError` comes from `float(...)` and `ZeroDivisionError` comes from `/`.
- Do not require the custom exception class; defer it until after Day 11.
