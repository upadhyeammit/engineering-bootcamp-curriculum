# Lesson 08 — Function Arguments and Scope

## Workbook alignment

- **Day:** 8
- **Block:** A — Learn and explain (supporting Python concept)
- **Prerequisites:** Functions, parameters, arguments and return values (Day 7).
- **Today's mandatory core task:** DSA Day 8 — valid palindrome. See [DSA Lesson 02](../../dsa/lessons/02-valid-palindrome.md) and the [Day 8 lab](../../../labs/dsa/day-08-valid-palindrome.md).
- **Status of this lesson:** This lesson supports the scheduled Python Block A learning and prepares Day 12. It does **not** add a second mandatory deliverable today.
- **Optional main-lab exercise:** `ticket_price.py` is optional practice. Complete it only after the palindrome core task works and you can explain it.

## Learning objectives

By the end of this lesson, I can:

- pass arguments by position and by keyword;
- use default parameter values;
- request keyword-only arguments with `*`;
- explain local and global variables at a beginner level;
- read and predict `TypeError` messages caused by incorrect arguments.

## New words

| Word | Plain-language meaning |
|---|---|
| Positional argument | An argument matched to a parameter by its order in the call. |
| Keyword argument | An argument written as `name=value`, matched by parameter name. |
| Default value | A value used when the caller does not provide an argument. |
| Keyword-only argument | A parameter after `*` that must be passed by keyword. |
| Scope | The part of a program where a name is available. |
| Local variable | A name created inside a function; it belongs to that function call. |
| Global variable | A name created outside functions at the top level of the file. |

## 1. Positional arguments

With positional arguments, order matters.

```python
def introduce(first_name, last_name):
    print("First:", first_name)
    print("Last:", last_name)

introduce("Asha", "Patil")
```

Predict the output:

```text
First: Asha
Last: Patil
```

Now predict `introduce("Patil", "Asha")`. The words swap because the arguments are matched by position.

## 2. Keyword arguments

You can pass values by parameter name. This makes the call easier to read and removes dependence on order.

```python
def introduce(first_name, last_name):
    print("First:", first_name)
    print("Last:", last_name)

introduce(last_name="Patil", first_name="Asha")
```

The output is the same as before, even though the arguments are written in a different order.

A call cannot supply the same parameter twice:

```python
introduce("Asha", first_name="Asha")
```

This raises `TypeError` because `first_name` is supplied twice.

## 3. Default values

A parameter can have a default value. The caller may leave that argument out.

```python
def greet(name, greeting="Hello"):
    return greeting + ", " + name

print(greet("Asha"))
print(greet("Ravi", "Hi"))
print(greet(name="Meera"))
print(greet(greeting="Welcome", name="Kabir"))
```

Predict the output before running:

```text
Hello, Asha
Hi, Ravi
Hello, Meera
Welcome, Kabir
```

Rules for beginners:

- Parameters with defaults must come after parameters without defaults.
- A default is used only when the caller does not provide that argument.
- The default is evaluated when the function is defined. Keep defaults simple, such as numbers, strings, `None` or tuples.

This is valid:

```python
def greet(name, greeting="Hello"):
    return greeting + ", " + name
```

This is not valid because a non-default parameter follows a default parameter:

```python
def greet(name="Asha", greeting):
    return greeting + ", " + name
```

## 4. Keyword-only arguments

A `*` in the parameter list means that the parameters after it must be passed by keyword.

```python
def order_item(item, *, quantity=1):
    return item + " x " + str(quantity)

print(order_item("notebook"))
print(order_item("pen", quantity=3))
```

Predict the output:

```text
notebook x 1
pen x 3
```

Now predict:

```python
order_item("pen", 3)
```

This raises `TypeError` because `quantity` is keyword-only. It must be called as `order_item("pen", quantity=3)`.

`*` here is not `*args`. Today we are learning the keyword-only marker only. Do not add `*args` or `**kwargs` unless a task specifically needs them.

## 5. Local and global scope

A variable created inside a function is local. It exists only while that function is running.

```python
message = "outside"

def show_message():
    message = "inside"
    print(message)

show_message()
print(message)
```

Predict the output:

```text
inside
outside
```

The `message` inside the function is a different local name from the top-level `message`. Changing the local one does not change the global one.

A function can read a global name:

```python
course = "Engineering Bootcamp"

def show_course():
    print(course)

show_course()
```

This prints `Engineering Bootcamp`. For now, prefer passing values as arguments instead of relying on global variables. It makes functions easier to test and reuse.

## 6. Predict

Read the code and write the result before running it.

```python
def describe(name, level="beginner", *, active=True):
    print(name, level, active)

describe("Asha")
describe("Ravi", "intermediate")
describe("Meera", level="advanced", active=False)
```

Expected output:

```text
Asha beginner True
Ravi intermediate True
Meera advanced False
```

Which call would raise `TypeError`?

```python
describe("Kabir", "beginner", False)
```

Because `active` is keyword-only, `False` must be written as `active=False`.

## Guided practice

This is a short practice activity, not a required submission.

1. Write a function `show_book(title, author="Unknown")` that prints both values.
2. Call it with one argument and then with two arguments.
3. Call it using keyword arguments in the opposite order.
4. Change the parameter list to `def show_book(author="Unknown", title):` and read the syntax error. Explain why Python rejects it.
5. Predict and then test what happens when a keyword name is misspelt.

## Optional main-lab exercise — Ticket price calculator

Only after the Day 8 palindrome core task is complete and explained, you may create `ticket_price.py` as optional practice.

Include a function with this shape:

```python
def calculate_total(base, quantity, discount_percent=0, *, tax_percent=18):
    ...
```

Requirements:

- `base` is the price of one ticket.
- `quantity` is the number of tickets.
- `discount_percent` is optional and defaults to `0`.
- `tax_percent` is keyword-only and defaults to `18`.
- Reject a quantity of zero or less.
- Reject discount or tax percentages outside `0–100`.
- Return the final total.

Use clear `if` checks and `raise ValueError("clear message")` for invalid values. Catching errors is taught on Day 10, so these checks are only an optional preview for now.

Suggested optional checks:

| Call | Expected result |
|---|---|
| `calculate_total(100, 2)` | `236.0` |
| `calculate_total(100, 2, 10)` | `212.4` |
| `calculate_total(100, 2, 10, tax_percent=5)` | `189.0` |
| `calculate_total(100, 0)` | raises `ValueError` |
| `calculate_total(100, 2, -5)` | raises `ValueError` |
| `calculate_total(100, 2, tax_percent=18)` | `236.0` |
| `calculate_total(100, 2, 10, 5)` | raises `TypeError` because `tax_percent` is keyword-only |

This exercise is optional. It does not replace the palindrome core task.

## Debugging guidance

| Error | Likely cause | What to check |
|---|---|---|
| `TypeError: ... missing ... required positional argument` | The caller supplied too few arguments. | Compare the call with the parameter list. |
| `TypeError: ... got an unexpected keyword argument` | The keyword name is misspelt or does not exist. | Check spelling and parameter names. |
| `TypeError: ... got multiple values for argument` | The same parameter was supplied positionally and by keyword. | Supply it only once. |
| `TypeError: ... takes ... positional arguments but ... were given` | Too many arguments, or a keyword-only parameter was passed by position. | Check for `*` in the definition. |
| `TypeError: non-default argument follows default argument` | A parameter without a default comes after one with a default. | Put required parameters first. |
| `NameError` inside a function | A local variable was used before assignment or a global name is misspelt. | Check spelling and where the variable is created. |

When you see a `TypeError`, read the function name and the parameter it mentions. Python is usually telling you exactly which call does not match the definition.

## Common mistakes

- Forgetting that positional arguments are matched by order.
- Using a keyword name that differs from the parameter name.
- Putting a required parameter after a default parameter.
- Forgetting the `*` when calling a keyword-only parameter.
- Expecting a local variable to be available outside its function.
- Using a global variable when passing an argument would be clearer.

## Expected evidence

There is no separate required artifact for this supporting lesson. Evidence for Day 8 is the valid-palindrome core task.

If you complete the optional `ticket_price.py` exercise, keep it clearly labelled as optional in your journey repository.

## Completion criteria

- [ ] I can pass arguments positionally and by keyword.
- [ ] I can explain what a default value does.
- [ ] I can explain what `*` changes in a parameter list.
- [ ] I can explain the difference between a local and a global variable.
- [ ] I can read a simple `TypeError` and explain what the call did wrong.
- [ ] Day 8's mandatory palindrome core task is complete.

## Optional practice

- Write a function with a default argument and call it with and without that argument.
- Predict the error when a keyword-only argument is supplied positionally.
- Refactor a small Day 7 function so it accepts its value as an argument instead of using a global variable.

## Explore later

- `*args` and `**kwargs` for variable numbers of arguments.
- Returning multiple values from a function.
- Decorators and `@property`.

## Check your understanding

1. What is the difference between a positional argument and a keyword argument?
2. When does Python use a default parameter value?
3. Why must required parameters come before parameters with defaults?
4. What does `*` mean in `def order_item(item, *, quantity=1):`?
5. Why is `message` inside `show_message` different from `message` outside it?
6. Why should a reusable function take arguments instead of using a global variable?
