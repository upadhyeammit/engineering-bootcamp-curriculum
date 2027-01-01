# Lesson 02 — Variables, Input, Output, and Conversion

## Workbook alignment

- **Day:** 1 supporting explanation for the calculator task.
- **Mandatory core task:** The four-operation calculator is defined in [Lesson 01](01-running-python-and-values.md).
- **Status of this lesson's exercise:** Optional reinforcement. It is not a second required Day 1 deliverable.

## Learning objectives

Read text entered by a user, store it, convert it to a suitable type, and display a result.

## 1. Displaying information

`print()` displays information:

```python
name = "Asha"
days = 5
print("Name:", name)
print("Days:", days)
```

You can print several values by separating them with commas.

## 2. Getting input

`input()` displays a prompt and waits for the user:

```python
name = input("What is your name? ")
print("Hello,", name)
```

Important: `input()` returns text, even if the user types digits.

```python
age_text = input("How old are you? ")
print(type(age_text))
```

Predict the type before running this.

## 3. Converting values

Use `int()` for suitable whole-number text and `float()` for suitable decimal text.

```python
age_text = input("How old are you? ")
age = int(age_text)
print("Next year you will be", age + 1)
```

Invalid numeric text causes a conversion error. We will handle such errors in a later lesson; for now enter a valid number.

## 4. How the calculator uses these ideas

The Day 1 mandatory calculator follows this pattern:

```python
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
```

The first call to `input()` collects text. `float()` converts that text into a number. The converted values can then be used in arithmetic expressions. Continue with the four arithmetic operations in Lesson 01.

## Optional practice — Weekly study calculator

Only after completing and explaining the mandatory Day 1 calculator, you may create `weekly_study.py`:

- Ask for the learner's name.
- Ask how many hours they studied each day.
- Ask how many days they studied.
- Convert numeric input to suitable types.
- Calculate and display the weekly total.
- Include the learner's name in the result.

Test two different sets of inputs. This is extra practice, not a required second deliverable.

## Common mistakes

- Adding a number to text returned by `input()` without converting it.
- Forgetting quotes around text.
- Using `int()` when the input may contain a decimal.
- Spelling a variable name differently in another line.

## Explain

1. Why does `input()` return a string?
2. Why does `"8" + "2"` differ from `8 + 2`?
3. When would you use `float()` instead of `int()`?

## Completion evidence

Use this lesson to support the Day 1 calculator. The required deliverable and acceptance checks are in Lesson 01 and the workbook. The weekly study calculator is optional.
