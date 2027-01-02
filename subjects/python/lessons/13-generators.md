# Lesson 13 — Generators

## Workbook alignment

- **Day:** 13
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Files and `with` (Day 6); functions and `return` (Day 7); loops (Day 3); lists (Day 5); reading tracebacks and exceptions (Day 10).
- **Mandatory core task:** Create `log_lines.py` with generator `read_lines(path)` yielding non-empty lines and generator `error_lines(path)` yielding lines containing uppercase `ERROR`, using the supplied eight-line `sample.log`.
- **Optional today:** The daily DSA Best Time to Buy and Sell Stock practice, the Fedora system-information and disk-space lab, and extra generator experiments. They are reinforcement only and are not extra completion requirements.

## Learning objectives

By the end of this lesson, I can:

- explain the difference between returning a list and yielding values one at a time;
- write a generator function using `yield`;
- read a text file one line at a time without building a list of all lines;
- filter non-empty lines and lines containing uppercase `ERROR`;
- explain lazy execution, exhaustion and missing-file behaviour.

## New words

| Word | Plain-language meaning |
|---|---|
| Iterable | Something Python can loop over, such as a list, string or file. |
| Iterator | An object that gives the next item one at a time when asked. |
| Generator | A function that produces a sequence of values lazily using `yield`. |
| `yield` | Pause a generator and hand back one value; continue from the same place on the next request. |
| Lazy execution | Work happens only when the next value is actually needed. |
| Exhausted | A generator has no values left to give. |
| `StopIteration` | The signal Python uses when an iterator or generator is exhausted. |
| `FileNotFoundError` | The exception raised when a file path does not exist. |

## Why generators matter

Suppose a log file has one million lines. Building a list of every line keeps the whole file in memory:

```python
lines = open("big.log").readlines()   # all lines stored in memory at once
```

Many programs only need to look at one line at a time. A generator reads a little, hands back one line, and waits until the caller asks for the next line. That keeps memory use small and lets the caller stop early.

A generator is also useful when we want to pass a file through several steps, such as “read every non-empty line, then keep only the error lines”.

## Mental model: a generator is a paused function

A normal function runs until `return` and gives back one result. A generator function contains `yield`; calling it does **not** run its body immediately. It creates a generator object. The body starts when iteration begins (`for` or `next()`).

```python
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in count_up_to(3):
    print(value)
```

Expected output:

```text
1
2
3
```

Each time `yield number` runs, the function pauses and remembers `number`. On the next request it resumes at `number += 1`.

Compare with a list:

```python
def count_list(limit):
    numbers = []
    number = 1
    while number <= limit:
        numbers.append(number)
        number += 1
    return numbers
```

`count_list(3)` builds the whole list before returning it. `count_up_to(3)` gives numbers one at a time. The values are the same; when the work happens and how much memory is used are different.

## 1. Iteration, `next()` and exhaustion

A generator is an iterator. You can consume it with a `for` loop or with `next()`.

```python
numbers = count_up_to(2)
print(next(numbers))
print(next(numbers))
```

Expected output:

```text
1
2
```

If you call `next(numbers)` again, Python raises `StopIteration`. A `for` loop stops cleanly by catching that signal for you.

> A generator can be consumed **once**. After it is exhausted, another loop over the same generator object produces nothing. Call `count_up_to(2)` again to create a fresh generator.

Predict:

```python
numbers = count_up_to(2)
print(list(numbers))
print(list(numbers))
```

Expected output:

```text
[1, 2]
[]
```

The first `list()` consumes the generator. The second finds it already exhausted.

## 2. Reading a file lazily

A file object is already iterable: looping over it gives one line at a time. That is a natural fit for a generator. Here is a general example that yields every line with its newline removed:

```python
def read_all_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")
```

What each piece does:

- `with open(path, encoding="utf-8") as file:` opens the file and guarantees it is closed when the `with` block ends.
- `for line in file:` takes one line at a time. It does not call `.read()` or `.readlines()`.
- `yield line.rstrip("\n")` removes only the newline terminator at the end. Other spaces and tabs on the line are preserved.

Your `read_lines(path)` task adds one filter to this pattern: skip empty lines and lines that contain only spaces or tabs. You can test for emptiness with `line.strip()`:

```python
line = "  padded  \n"
print(repr(line.strip()))        # 'padded' — all outer spaces removed
print(repr(line.rstrip("\n")))   # '  padded  ' — spaces kept
```

Why not `yield line.strip()`? Because that would remove leading and trailing spaces that may be part of the log message. We test with `.strip()`, but preserve the original line content apart from the newline.

> `read_lines` must not build a list of all lines. `list(read_lines(path))` is fine as a small validation step to inspect the values, but the generator function itself should not call `.readlines()` or collect every line.

## 3. Filtering with a second generator

Generators can be layered on top of other generators. This general helper receives lines from any iterable and yields only lines containing a marker:

```python
def lines_containing(lines, marker):
    for line in lines:
        if marker in line:
            yield line
```

Using it with the earlier example would look like:

```python
for line in lines_containing(read_all_lines("notes.txt"), "TODO"):
    print(line)
```

Your `error_lines(path)` will follow the same idea, but it takes a path and connects to `read_lines(path)` directly. It must search for the exact uppercase substring `"ERROR"`. That check is case-sensitive: it will not match `Error` or `error`, which matches the task requirement.

Because `error_lines` loops over `read_lines(path)` and yields inside that loop, it still reads one line at a time. The file is opened when iteration begins.

## 4. Missing-file behaviour

It is important to know **when** the file is opened.

```python
lines = read_all_lines("missing.log")
print("Generator object created")
```

This succeeds: creating the generator object does not execute the function body. The file is opened only when the first value is requested:

```python
next(lines)
```

That raises `FileNotFoundError`. A `for` loop over a generator function that opens the file inside its body raises the same error on its first iteration.

`FileNotFoundError` is a kind of `OSError`. Do not catch and hide it inside `read_lines` or `error_lines`. The generator should report that the input could not be read. If a caller wants to show a friendly message, the caller can catch `FileNotFoundError` around the iteration.

On Day 15 you will use logging for operational events; today a clear exception is enough.

## 5. Predict before running

Use the supplied [sample.log](../../../labs/data/day13/sample.log). It has eight lines, including one blank line.

Predict:

1. How many values does `read_lines("sample.log")` yield?
2. How many values does `error_lines("sample.log")` yield?
3. Does the lowercase `error` line appear in `error_lines(...)`?
4. What happens if you iterate over the same generator object a second time?
5. If `path` does not exist, does the error happen when `read_lines(path)` is called or when iteration starts?

Write your answers before checking in the lab.

## 6. Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Using `return` instead of `yield` | The function returns one value (often `None`) instead of producing a sequence. | Use `yield` inside the generator. |
| Using `return line` inside the loop | Iteration stops after the first line. | Use `yield line`; a generator can yield many times. |
| Using `.readlines()` or a list comprehension over the file inside the function | The whole file is loaded into memory, defeating lazy reading. | Loop over the file object and `yield` one line at a time. |
| Yielding `line.strip()` | Leading or trailing spaces that belong to the message are lost. | Test emptiness with `line.strip()` but yield `line.rstrip("\n")`. |
| Using `line.startswith("ERROR")` | Lines where `ERROR` appears later in the message are missed. | Use `"ERROR" in line` as required. |
| Using `line.lower()` in `error_lines` | Lowercase `error` lines are matched too, changing the requirement. | Keep the filter case-sensitive; an insensitive filter can be an optional extra. |
| Catching `FileNotFoundError` and returning nothing | The caller cannot tell the file was missing. | Let the exception reach the caller; handle it in the caller only if needed. |
| Expected the second loop over a generator to work again | A generator is exhausted after one full pass. | Create a new generator by calling the function again. |

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Type the `count_up_to` example and call `next()` one value at a time until `StopIteration`. What is the state of the generator after that error?
2. Write a temporary file with two blank lines and three non-empty lines. Iterate `read_lines` over it and count the yielded lines.
3. Change one character of the filter to `"error"` and predict which lines change. Then restore `"ERROR"`.
4. Create a generator with `read_lines("does-not-exist.log")` without iterating. Print “created”. Then enter a `for` loop. Where exactly does the error appear?

## Mandatory core task

Create `log_lines.py` with:

- `read_lines(path)`: a generator that opens a UTF-8 text file, skips empty/whitespace-only lines, removes the newline terminator, preserves other characters on non-empty lines, and yields one line at a time;
- `error_lines(path)`: a generator that yields lines from `read_lines(path)` containing uppercase `ERROR`.

**Deliverable:** `log_lines.py` in your Day 13 project folder, plus the required test output and explanation.

**Acceptance criteria:**

- [ ] `read_lines` and `error_lines` are generator functions using `yield`.
- [ ] Blank and whitespace-only lines are skipped.
- [ ] The newline terminator is removed; other whitespace in a non-empty line is preserved.
- [ ] `read_lines` yields 7 lines from the supplied 8-line `sample.log`.
- [ ] `error_lines` yields the 2 uppercase `ERROR` lines and does not yield the lowercase `error` line.
- [ ] A generator object yields no values on a second full iteration.
- [ ] Iterating over a missing path raises `FileNotFoundError`; the generator does not hide it.
- [ ] The learner can explain lazy execution, exhaustion and when the file is opened.

**Definition of done:** the functions behave as specified on the supplied fixture and the validation cases in the [Day 13 lab](../../../labs/python-foundations/day-13-log-generators.md), and you can explain the result in your own words.

## Good to know

- `list(read_lines(path))` is a quick way to inspect a small generator's values in the Python interpreter. It consumes the generator and stores all values, so do not use it as the implementation of the generator.
- Closing a generator early with `generator.close()` exits the `with` block and closes the file.
- A `for` loop automatically stops on `StopIteration`; you only see the exception directly when you call `next()` one too many times.

## Optional practice

Only after the core task is complete and explained:

- Write a separate optional function that yields lines containing `error` in any case. Do not change the required behaviour of `error_lines`.
- Count how many non-empty lines are in a larger synthetic log file and confirm that the generator does not build a list.
- Pass the lines from `read_lines` through another filter, such as lines containing a word of your choice.

## Explore later

- Generator expressions such as `(line for line in file if line.strip())`.
- The `yield from` statement for delegating to another generator.
- Reading large files in fixed-size chunks instead of line by line.

## Check your understanding

1. What does `yield` do that `return` does not?
2. When does the body of a generator function start running?
3. Why does a second loop over the same generator produce no values?
4. Which line removes the newline but keeps spaces in the log message?
5. Why does `error_lines` not match `error token not matched by uppercase filter`?
6. Why is the missing-file exception raised on the first iteration rather than when `read_lines(path)` is called?
7. How does `read_lines` avoid loading the entire file into memory?

## Reflection

- What can I now do?
- What is still unclear?
- What evidence shows that I can explain generator laziness and exhaustion independently?
