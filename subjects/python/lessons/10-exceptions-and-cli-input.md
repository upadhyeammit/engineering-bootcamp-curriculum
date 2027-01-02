# Lesson 10 — Exceptions and Command-Line Input

## Workbook alignment

- **Day:** 10
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Functions and return values (Day 7); command-line habits; modules and imports (Day 9); conditions (Day 2); strings (Days 1–5).
- **Mandatory core task:** Build `safe_division.py` to parse two command-line inputs and handle `ValueError` and `ZeroDivisionError` separately.
- **Optional today:** `validate_age.py`, blank-name validation, custom exceptions and other extra examples. They are not required for daily completion.
- **Deferred:** A custom exception class such as `InvalidRecordError` needs classes, which are taught on Day 11. Treat that example as “explore later” after Day 11.

## Learning objectives

By the end of this lesson, I can:

- explain what an exception is and read the important part of a traceback;
- use `try` and `except` for expected errors;
- catch `ValueError` and `ZeroDivisionError` with separate handlers;
- explain what `else` and `finally` do in a `try` statement;
- read command-line arguments with `sys.argv`;
- exit a CLI program with a success or failure status;
- avoid catching every possible error with a broad `except Exception`.

## New words

| Word | Plain-language meaning |
|---|---|
| Exception | Python's report that something went wrong while running code. |
| Traceback | The printed list showing where an error happened. |
| `try` | A block of code Python attempts to run. |
| `except` | A block that runs when a particular error occurs in the `try` block. |
| `raise` | Deliberately start an exception. |
| `ValueError` | An error raised when a value has the right type but an unsuitable value, such as `float("ten")`. |
| `ZeroDivisionError` | An error raised when dividing by zero. |
| `sys.argv` | A list of command-line arguments passed to a Python script. |
| Exit status | A number returned to the shell: `0` usually means success; nonzero means failure. |
| Broad exception handler | `except Exception` or bare `except`, which catches too many unrelated errors. |

## Why exceptions matter

Some errors are mistakes in the program; others are expected problems in the input. For example:

- a user types `ten` when the program expects a number;
- a user asks to divide by zero;
- a file is missing.

If the program does not handle an expected problem, Python prints a traceback and stops. On Day 6 you deliberately deferred missing-file handling. Today you learn how to respond to expected errors cleanly.

## 1. An error is an object with a type

Run this in the Python interpreter:

```python
number = float("ten")
```

Python reports:

```text
ValueError: could not convert string to float: 'ten'
```

The last line tells you the exception type and message. The `ValueError` type tells you that the value was unsuitable. Read the last line first, then look upward for the line in your code that caused it.

Another example:

```python
result = 10 / 0
```

```text
ZeroDivisionError: division by zero
```

## 2. `try` and `except`

Use `try` around code that might raise an expected error. Use a matching `except` block to respond.

```python
text = "ten"

try:
    number = float(text)
except ValueError:
    print("That text is not a number.")
```

When `float("ten")` raises `ValueError`, Python jumps to the matching `except` block and prints the message. When `float("10")` succeeds, the `except` block is skipped.

Now try a valid value:

```python
text = "10"

try:
    number = float(text)
except ValueError:
    print("That text is not a number.")

print("Number is", number)
```

Expected output:

```text
Number is 10.0
```

Only catch the error you expect at that point. Do not catch every possible error.

## 3. Catch two different errors separately

The two required errors today are different:

- invalid number text causes `ValueError`;
- dividing by zero causes `ZeroDivisionError`.

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")
```

Use separate blocks so the learner receives a useful message:

```python
try:
    second = float("0")
    result = 10 / second
except ValueError:
    print("Both inputs must be numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
```

Here the invalid-number case and the zero-divisor case produce different messages. That makes debugging and user feedback clearer.

Do **not** write:

```python
except Exception:
    print("Something went wrong")
```

That catches almost everything, hides mistakes such as spelling errors and makes the program harder to debug. The workbook explicitly asks you to avoid broad exception handling.

## 4. `else` and `finally`

A `try` statement can have four parts:

- `try` — run this code and watch for specified errors;
- `except` — run this if that error happens;
- `else` — run this only if no exception happened;
- `finally` — always run this at the end, whether an exception happened or not.

```python
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Finished this calculation.")
```

Expected output:

```text
Result: 5.0
Finished this calculation.
```

Now change `2` to `0` and predict:

```text
Cannot divide by zero.
Finished this calculation.
```

The `finally` block is useful for cleanup later. For today's core task, separate `except` blocks and clear messages are the main requirements.

## 5. `raise`: report an invalid value deliberately

A function can refuse an invalid input by raising an exception.

```python
def check_age(age):
    if age < 0 or age > 120:
        raise ValueError("age must be between 0 and 120")
    return age
```

You saw a small preview of `raise ValueError` on Day 7. Today you learn that this is an exception and that callers can catch it.

Optional exercise: write `validate_age.py` that asks for an age and raises `ValueError` outside `0–120`. This is optional, not a second required task.

## 6. Command-line arguments with `sys.argv`

`sys` is a Python standard-library module. `sys.argv` is a list of the values typed after the script name.

Create `show_args.py`:

```python
import sys

print("Program name:", sys.argv[0])
print("All arguments:", sys.argv)
print("Number of arguments after script:", len(sys.argv) - 1)
```

Run it from the terminal:

```bash
python3 show_args.py 10 2
```

Expected output:

```text
Program name: show_args.py
All arguments: ['show_args.py', '10', '2']
Number of arguments after script: 2
```

Every item in `sys.argv` is a string, even `"10"` and `"2"`. Convert them with `float()` when you need numbers.

Check the number of arguments before reading them:

```python
if len(sys.argv) != 3:
    print("Usage: python3 safe_division.py FIRST SECOND")
    sys.exit(1)
```

Here `len(sys.argv) != 3` means the script name plus two values were not supplied. `sys.exit(1)` stops the program and reports failure to the shell.

## 7. Exit statuses

On Linux, a program reports success or failure with an exit status.

- `0` means success.
- A nonzero value means failure.

In the terminal, `$?` shows the status of the previous command:

```bash
python3 safe_division.py 10 2
echo $?
```

If the program succeeds, `echo $?` prints `0`. If it handles an error and exits with `1`, `echo $?` prints `1`.

`sys.exit(0)` is success. `sys.exit(1)` is a general failure. The core task asks invalid data to produce a clear message and a nonzero exit.

## 8. Predict

Predict the output and the exit status before running.

```python
import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: need two numbers")
        return 1

    try:
        first = float(sys.argv[1])
        second = float(sys.argv[2])
    except ValueError:
        print("Error: both inputs must be numbers.")
        return 1

    try:
        result = first / second
    except ZeroDivisionError:
        print("Error: cannot divide by zero.")
        return 1

    print("Result:", result)
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

Run:

```bash
python3 safe_division.py 10 2
echo $?
```

Expected:

```text
Result: 5.0
0
```

Run:

```bash
python3 safe_division.py ten 2
echo $?
```

Expected:

```text
Error: both inputs must be numbers.
1
```

Run:

```bash
python3 safe_division.py 10 0
echo $?
```

Expected:

```text
Error: cannot divide by zero.
1
```

This example shows the complete structure for the mandatory task. Use the lab to write it yourself step by step and understand each part rather than copying it without explanation.

## Guided practice

This is practice, not a second deliverable.

1. In a scratch file, write a `try` block around `float("hello")` with an `except ValueError` that prints a short message.
2. Change the text to `"3.5"` and check that the success path runs.
3. Write a `try` block around `10 / 0` with an `except ZeroDivisionError` that prints a different message.
4. Add an `else` block and a `finally` block to one of the examples and predict the output.
5. Run `python3 show_args.py 4 5` and explain why both arguments are strings.

## Mandatory core task — Safe division CLI

Create `safe_division.py` in a Day 10 project folder.

Required behaviour:

1. Import `sys`.
2. Read two command-line inputs: `sys.argv[1]` and `sys.argv[2]`.
3. Convert both inputs to floats.
4. Handle `ValueError` for nonnumeric input with a clear message.
5. Handle `ZeroDivisionError` separately with a different clear message.
6. Print the result when the calculation succeeds.
7. Exit with a nonzero status when invalid input or division by zero is handled.
8. Do not use a broad `except Exception` or bare `except`.

Recommended messages and behaviour:

| Command | Expected message | Exit status |
|---|---|---:|
| `python3 safe_division.py 10 2` | `Result: 5.0` | `0` |
| `python3 safe_division.py 7.5 2.5` | `Result: 3.0` | `0` |
| `python3 safe_division.py ten 2` | `Error: both inputs must be numbers.` | `1` |
| `python3 safe_division.py 10 0` | `Error: cannot divide by zero.` | `1` |

An argument-count check is good practice and shown in the lesson, but the required acceptance checks are the four cases above. If you add the argument-count check, use a helpful usage message and exit with `1`.

Full step-by-step instructions are in [Day 10 — Safe Division](../../../labs/python-foundations/day-10-safe-division.md).

## Debugging guidance

| Symptom | Likely cause | What to check |
|---|---|---|
| Traceback shows `IndexError: list index out of range` | You forgot to pass two arguments or the script index check is missing. | Run the script with exactly two values after the filename. |
| `ValueError` traceback is not caught | The conversion is outside the `try` block or the wrong exception is caught. | Put `float(...)` inside `try` and catch `ValueError`. |
| `ZeroDivisionError` traceback is not caught | The division is outside the `try` block or only `ValueError` is caught. | Catch `ZeroDivisionError` separately around the division. |
| The program prints an error but `echo $?` shows `0` | The program prints a message but finishes normally. | Return a nonzero status and call `sys.exit(...)`. |
| `NameError: name 'sys' is not defined` | `import sys` is missing. | Add `import sys` at the top. |
| Wrong number format | `sys.argv` values are strings. | Convert with `float()` before dividing. |
| `SyntaxError` near `except` | `try` and `except` blocks are misaligned or indentation is inconsistent. | Review indentation and the colon after each header. |

When reading a traceback, look at the **last line** first:

```text
ZeroDivisionError: float division by zero
```

That tells you the error type. The lines above show the sequence of calls that led to it.

## Common mistakes

- Reading `sys.argv[0]` instead of `sys.argv[1]` and `sys.argv[2]`.
- Forgetting that every `sys.argv` item is a string.
- Putting only `float()` in the `try` and forgetting that division can fail too.
- Catching all exceptions with `except Exception` or `except:`.
- Printing a friendly error but exiting with status `0`.
- Using `input()` instead of command-line arguments; the task specifically asks for command-line inputs.
- Catching `ValueError` and `ZeroDivisionError` with one message, so the learner cannot tell which problem occurred.
- Using `sys.exit()` inside the helper functions instead of at the program entry point.

## Expected evidence

Save in your individual journey repository:

- `safe_division.py`;
- a terminal capture showing the four required tests and their exit statuses;
- a short note explaining the difference between `ValueError` and `ZeroDivisionError` and why the handlers are separate.

## Completion criteria

- [ ] `safe_division.py` reads two command-line arguments.
- [ ] Both inputs are converted to floats.
- [ ] Nonnumeric input is caught as `ValueError` with a clear message.
- [ ] Division by zero is caught as `ZeroDivisionError` with a different clear message.
- [ ] Valid input prints the result and exits with status `0`.
- [ ] Invalid input exits with a nonzero status.
- [ ] I did not use a broad `except Exception`.
- [ ] I can explain why `sys.argv` values are strings and how to check an exit status.

## Optional practice

Only after the core task works:

- Add the argument-count check if you did not already include it.
- Write `validate_age.py` and raise `ValueError` for ages below `0` or above `120`.
- Revisit `csv_report.py` from Day 6 and catch `FileNotFoundError` with a friendly message. This is optional reinforcement and is not required for Day 10 completion.
- Write a small function that raises `ValueError` for a blank name, without catching it yet.

## Explore later

- Creating custom exception classes such as `InvalidRecordError` requires classes, introduced on Day 11.
- Reading command-line options with `argparse` comes later in the programme.
- Logging errors to a file instead of printing messages comes later.

## Check your understanding

1. What is an exception?
2. Which exception does `float("ten")` raise?
3. Which exception does `10 / 0` raise?
4. Why should the two handlers be separate?
5. What is the difference between `except ValueError` and `except Exception`?
6. What does `sys.argv[0]` contain?
7. Why is `sys.argv[1]` not already a number?
8. What does exit status `0` mean? What does `1` mean?
