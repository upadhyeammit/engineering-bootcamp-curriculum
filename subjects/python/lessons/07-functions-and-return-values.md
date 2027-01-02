# Lesson 07 — Functions and Return Values

## Workbook alignment

- **Day:** 7
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Values, variables, `input()` and `float()` (Day 1); conditions (Day 2); loops (Day 3); lists and dictionaries (Day 5); reading and running `.py` files (Days 1–6).
- **Mandatory core task:** Create `math_utils.py` containing `add`, `subtract`, `multiply`, `safe_divide` and `average`; import and call those functions from `run_math.py`.
- **Optional today:** Extra function experiments and the daily DSA/secondary-lab work. They are not extra completion requirements.
- **Scope note on errors:** Today you will see how a function can refuse an invalid request with `raise ValueError(...)`. You do not need to catch errors yet; catching and friendly handling are taught on Day 10.

## Learning objectives

By the end of this lesson, I can:

- define a function with a clear name and parameters;
- call a function and use its return value;
- explain the difference between `return` and `print`;
- keep user input out of reusable utility functions;
- write small functions that each do one job;
- explain why an empty list has no average and how a function reports that problem.

## New words

| Word | Plain-language meaning |
|---|---|
| Function | A named block of code that performs one job and can be called again. |
| Define | Write a function using `def`. |
| Call | Run a function by writing its name with parentheses. |
| Parameter | A name inside the function definition that receives a value. |
| Argument | The actual value you pass when you call the function. |
| Return value | The result a function sends back with `return`. |
| Utility function | A small reusable function that does a focused job and does not depend on the terminal prompts. |
| `None` | A special Python value meaning “no result” or “nothing here”. |

## Why functions?

Imagine writing the same arithmetic calculation five times in a program. If the rule changes, you must find and change all five copies. A function lets you write the rule once, give it a clear name, and reuse it.

Functions also make programs easier to test. You can check `add(8, 2)` directly instead of running a whole interactive program first.

## Mental model

Think of a function as a small machine:

```text
inputs → function does one job → result returned
```

The function definition describes the machine. Calling the function starts it. `return` sends the result back to the caller.

## 1. Defining and calling a function

```python
def double(number):
    return number * 2

result = double(5)
print(result)
```

Before running it, predict the output: `10`.

The word `def` starts a definition. `number` is a parameter. `5` is the argument. `return number * 2` sends `10` back. The assignment `result = double(5)` stores that returned value.

## 2. `return` is not `print`

This distinction is important.

```python
def add_and_print(a, b):
    print(a + b)

def add_and_return(a, b):
    return a + b

first = add_and_print(2, 3)
second = add_and_return(2, 3)

print("first is", first)
print("second is", second)
```

Predict before running. The program prints:

```text
5
first is None
second is 5
```

`add_and_print` displays `5` but does not send a value back, so `first` receives `None`. `add_and_return` sends `5` back, so `second` can be stored and used later.

**Rule:** If another part of the program needs the result, use `return`; do not only print it.

## 3. One function, one clear job

A utility function should have a descriptive name and a small responsibility.

```python
def square(number):
    return number * number

def is_positive(number):
    return number > 0
```

`square` calculates a result. `is_positive` returns a Boolean. Each name tells the reader what the function does.

Avoid putting `input()` inside a reusable utility function. A utility function should receive its values as arguments so it can be tested and reused easily.

```python
# Reusable and testable
def add(a, b):
    return a + b

# Harder to reuse and test
def add_from_keyboard():
    a = float(input("First: "))
    b = float(input("Second: "))
    return a + b
```

The workbook requires the utility functions in `math_utils.py` to take arguments and not call `input()`.

## 4. A function can make a decision

Functions can use conditions that you learned on Day 2.

```python
def check_positive(number):
    if number <= 0:
        raise ValueError("number must be positive")
    return number
```

`raise ValueError(...)` stops the function and reports that the request is invalid. On Day 10 you will learn how to catch this kind of error and show a friendly message. For now, recognise that the function refuses an invalid input instead of returning a misleading result.

## 5. A simple pattern for `safe_divide`

Dividing by zero is not defined. A “safe” division function should check the denominator before dividing.

```python
def safe_divide(a, b):
    if b == 0:
        return None
    return a / b
```

This returns `None` when division is not possible. The first lesson’s calculator avoided zero divisors because conditions and helper functions had not been introduced yet. Now you can handle the case deliberately inside a function.

## Predict

Predict the output of each call before running the code:

```python
def describe_score(score):
    if score >= 75:
        return "B or above"
    return "below B"

print(describe_score(80))
print(describe_score(60))
```

Expected output:

```text
B or above
below B
```

Now predict what happens if `b` is `0`:

```python
def safe_divide(a, b):
    if b == 0:
        return None
    return a / b

print(safe_divide(8, 2))
print(safe_divide(8, 0))
```

Expected output:

```text
4.0
None
```

## Guided practice

Create a scratch file `scratch_functions.py` in a temporary practice folder. This is practice, not a required submission.

1. Write a function called `triple(number)` that returns `number * 3`.
2. Call it with `4` and print the result. Expected: `12`.
3. Write a function called `is_even(number)` that returns `True` when a number is even and `False` otherwise. Hint: use `%`.
4. Call `is_even(10)` and `is_even(7)`. Expected: `True`, then `False`.
5. Modify `triple` so it prints the result instead of returning it. Call it and print the returned value. You should see the printed number and then `None`.

## Importing a function from another file

A Python file is also called a **module** when another file imports it. Keep the two files in the same folder:

```python
# tools.py
def double(number):
    return number * 2
```

```python
# use_tools.py
import tools

print(tools.double(5))
```

Run `python3 use_tools.py` from the folder containing both files. Expected output: `10`.

The `import tools` line makes the functions in `tools.py` available through the name `tools`. You will learn more about imports and packages on Day 9.

## Mandatory core task — Math utility module

Create a project folder for Day 7 and build:

- `math_utils.py` containing `add`, `subtract`, `multiply`, `safe_divide` and `average`;
- `run_math.py` that imports `math_utils`, calls the functions and prints the results.

The utility functions must take their inputs as arguments and must not call `input()`.

### Required behaviour

- `add(a, b)` returns `a + b`.
- `subtract(a, b)` returns `a - b`.
- `multiply(a, b)` returns `a * b`.
- `safe_divide(a, b)` returns `a / b`, or `None` when `b` is zero.
- `average(numbers)` returns the arithmetic mean of a non-empty list of numbers.
- `average([])` raises `ValueError` with a clear message because there is no number to divide by.

Choose and document one empty-average policy in your notes: return `None` or raise `ValueError`. The workbook requires the `ValueError` option to be implemented. In this programme, use `ValueError` for `average([])`.

### Suggested checks

| Check | Expected result |
|---|---|
| `add(8, 2)` | `10` |
| `subtract(8, 2)` | `6` |
| `multiply(8, 2)` | `16` |
| `add(1.5, 2.5)` | `4.0` |
| `safe_divide(8, 2)` | `4.0` |
| `safe_divide(8, 0)` | `None` |
| `average([1, 2, 3, 4])` | `2.5` |
| `average([1.5, 2.5])` | `2.0` |
| `average([])` | raises `ValueError` |

The full step-by-step lab is [Day 7 — Math Utility Module](../../../labs/python-foundations/day-07-functions.md).

## Debugging guidance

Read the last line of the error first, then trace back to the line in your file.

| Symptom | Likely cause | What to check |
|---|---|---|
| `NameError: name 'add' is not defined` | You called a function without importing its module, or misspelled it. | Check `import math_utils` and the spelling. |
| `ModuleNotFoundError: No module named 'math_utils'` | You ran `run_math.py` from the wrong folder or the file is missing. | Run `pwd` and `ls` in the terminal. Both files should be in the current folder. |
| `TypeError: add() missing 1 required positional argument` | You passed too few arguments. | Compare the call with the definition. |
| A function prints the answer but the stored value is `None` | You used `print` instead of `return`. | Use `return` when the caller needs the result. |
| The average uses the wrong count | You divided by the wrong number or updated the count incorrectly. | Print the total and the count before dividing. |
| `ValueError: ...` from `average([])` | You tested the empty list. | This is expected. The function refuses to average no numbers. You will catch errors on Day 10. |

## Common mistakes

- Putting `input()` inside `math_utils.py` instead of passing arguments.
- Using `print` when the caller needs a returned value.
- Forgetting to call a function: writing `math_utils.add` instead of `math_utils.add(8, 2)`.
- Dividing by zero without checking `b == 0`.
- Resetting the running total inside a loop.
- Dividing an empty-list total by zero.
- Returning a hard-coded answer for one test instead of calculating.

## Expected evidence

Save in your individual journey repository:

- `math_utils.py`
- `run_math.py`
- a short note explaining the difference between `return` and `print`, what `safe_divide(8, 0)` returns, and what `average([])` does

## Completion criteria

- [ ] `math_utils.py` defines all five required functions.
- [ ] Utility functions do not call `input()`.
- [ ] `run_math.py` imports the module and calls the functions.
- [ ] Normal values, floats and zero division are tested.
- [ ] `average([])` produces the documented `ValueError`.
- [ ] I can explain what `return` does and why it differs from `print`.
- [ ] I can explain why each function takes arguments instead of asking for input.

## Optional practice

Only after the core task works and you can explain it:

- Add `is_even(number)` or `square(number)` to a scratch file.
- Write a function that returns the largest value in a list.
- Experiment with `print` versus `return` in a small test file.

## Good to know

- A function with no `return` statement returns `None`.
- `return` stops the function immediately.
- A clear function name and a small job make debugging easier.

## Explore later

- Default arguments and keyword arguments are introduced on Day 8.
- Modules, packages and `__name__ == "__main__"` are introduced on Day 9.
- Catching and handling exceptions is introduced on Day 10.

## Check your understanding

1. What is the difference between a parameter and an argument?
2. Why does `add_and_print` store `None` in a variable while `add_and_return` stores the result?
3. Why should reusable utility functions take arguments instead of using `input()`?
4. What does `safe_divide(8, 0)` return, and why is that useful?
5. Why does `average([])` raise `ValueError`?
6. How do you run `run_math.py` from the terminal?
