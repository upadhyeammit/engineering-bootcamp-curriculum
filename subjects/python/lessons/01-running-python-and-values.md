# Lesson 01 — Running Python, Values, Types, and Expressions

## Workbook alignment

- **Day:** 1
- **Subject block:** Python — learn and main lab
- **Prerequisites:** None
- **Mandatory core task:** Build a two-number, four-operation calculator.
- **Optional today:** Personal profile, temperature converter, rectangle and circle calculations, Fedora desktop tour, and the DSA loop trace. These are useful practice, not completion requirements.

## Learning objectives

By the end, you can start Python interactively, run a Python file, recognise common value types, use variables and arithmetic expressions, read numeric input, convert text input to numbers, and explain a simple error.

## 1. What is Python?

Python is a programming language. A program is a set of instructions a computer follows. The Python interpreter runs those instructions. You can use it interactively or ask it to run a file.

## 2. Start the interpreter

Open a terminal and enter:

```bash
python3
```

You should see a `>>>` prompt. Try:

```python
print("Hello, Python")
```

Leave the interpreter with `exit()`. If Python is unavailable, ask the mentor to check the installation rather than changing system settings.

## 3. Values and types

A value is data used by a program.

| Example | Type | Meaning |
|---|---|---|
| `42` | `int` | Whole number |
| `3.5` | `float` | Number with a fractional part |
| `"hello"` | `str` | Text |
| `True` | `bool` | True/false value |

Inspect values with `type(42)`, `type(3.5)`, `type("hello")`, and `type(True)`.

## 4. Expressions and operators

An expression is code Python evaluates to produce a value.

```python
10 + 5
10 - 5
10 * 5
10 / 5
10 // 3
10 % 3
2 ** 3
```

| Operator | Meaning |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division; result is a float |
| `//` | Floor division |
| `%` | Remainder |
| `**` | Power |

Predict each result before running it. Explain the difference between `/`, `//`, and `%`.

## 5. Variables

A variable is a name that refers to a value.

```python
student_name = "Asha"
completed_days = 3
daily_hours = 2.5

print(student_name)
print(completed_days)
print(daily_hours)
```

The equals sign assigns the value on the right to the name on the left. It does not mean mathematical equality. Prefer descriptive names such as `completed_days` over `x`.

## 6. Input and conversion

The `input()` function reads what a person types. Its result is text (`str`), even when the person types digits.

```python
first_text = input("Enter the first number: ")
first_number = float(first_text)
```

Use `float()` when a number may contain a decimal point. Use `int()` for whole numbers. For now, assume the person enters a valid number; handling invalid input comes later.

## 7. Mandatory core task — Four-operation calculator

Create a folder named `~/engineering/day01` and save a file named `calculator.py` inside it.

The program must:

1. Ask the user for two numbers.
2. Convert both inputs to `float`.
3. Print their sum, difference, and product.
4. Print their quotient.

Start with this structure and complete the missing expressions yourself:

```python
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

print("Sum:", ...)
print("Difference:", ...)
print("Product:", ...)
print("Quotient:", ...)
```

Run it from the terminal:

```bash
cd ~/engineering/day01
python3 calculator.py
```

### Acceptance criteria

- The program asks for two values.
- Both values are converted to numbers before arithmetic.
- All four results are printed.
- The results are correct for the test pairs below.
- The student can explain what each line does.

### Test cases

| First number | Second number | Expected sum | Expected difference | Expected product | Expected quotient |
|---:|---:|---:|---:|---:|---:|
| 8 | 2 | 10 | 6 | 16 | 4 |
| -3 | 2.5 | -0.5 | -5.5 | -7.5 | -1.2 |
| 0 | 5 | 5 | -5 | 0 | 0 |

**Important:** Use a non-zero second number in today's tests. Do not add division-by-zero handling or `if` statements yet; those belong to the next lesson.

## 8. Good to know

- `input()` returns text. Convert it before doing numeric arithmetic.
- A variable name should describe the value it refers to.
- Division with `/` produces a floating-point result.

## Optional practice

If the mandatory calculator is complete and you can explain it, try one or more:

- Print a short personal profile.
- Convert Celsius to Fahrenheit.
- Calculate a rectangle's area and perimeter.
- Calculate a circle's area using `3.14159` for π.

The Day 1 DSA loop trace and Fedora desktop tour are also optional practice. The loop implementation is better attempted after the loop lesson.

## Common errors

- **SyntaxError:** Python cannot understand the structure. Check quotes, brackets, and spelling.
- **NameError:** a name was used before it was defined, or spelling differs.
- **TypeError:** an operation was used with an unsuitable type.
- **ValueError:** a value such as non-numeric text was passed to `float()`.

Read the error and explain what Python could not do; do not just change the line until it works.

## Check your understanding

1. What is the difference between a value and a variable?
2. What type is `"42"`? What type is `42`?
3. What do `//` and `%` do?
4. Why does `input()` need conversion before numeric arithmetic?
5. What is the difference between interactive Python and a `.py` file?

## Completion evidence

- [ ] I can start and exit the interpreter.
- [ ] I can run a Python file from the terminal.
- [ ] I can identify the types introduced here.
- [ ] I can use variables and arithmetic expressions.
- [ ] I can read numeric input and convert it.
- [ ] I completed and tested the mandatory calculator independently.
- [ ] I can explain the calculator without reading a copied solution.
