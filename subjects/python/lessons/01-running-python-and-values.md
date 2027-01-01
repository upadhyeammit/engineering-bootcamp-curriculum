# Lesson 01 — Running Python, Values, Types, and Expressions

## Learning objectives
By the end, you can start Python interactively, run a Python file, recognise common value types, use variables and expressions, and explain a simple error.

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

## 6. A small program
Create `lesson01.py`:
```python
student_name = "Asha"
hours_per_day = 2
days = 5
total_hours = hours_per_day * days

print("Student:", student_name)
print("Total study hours:", total_hours)
```
Run it with `python3 lesson01.py`. Change the values and predict the output before running again.

## 7. Common errors
- **SyntaxError:** Python cannot understand the structure. Check quotes, brackets, and spelling.
- **NameError:** a name was used before it was defined, or spelling differs.
- **TypeError:** an operation was used with an unsuitable type.

Read the error and explain what Python could not do; do not just change the line until it works.

## Guided practice
1. Start the interpreter and print your name.
2. Inspect the types of your name and a number.
3. Calculate the minutes in 3 hours.
4. Create a variable for days in a week and use it in a multiplication.
5. Save and run the small program above.

## Independent exercise
Create `study_calculator.py`. Store the number of study days and hours studied per day in variables. Calculate and print total study hours. Change the inputs without changing the calculation line.

## Check your understanding
1. What is the difference between a value and a variable?
2. What type is `"42"`? What type is `42`?
3. What do `//` and `%` do?
4. Why is `type()` useful?
5. What is the difference between interactive Python and a `.py` file?

## Completion evidence
- [ ] I can start and exit the interpreter.
- [ ] I can run a Python file from the terminal.
- [ ] I can identify the four types introduced here.
- [ ] I can use variables and arithmetic expressions.
- [ ] I can explain and fix one simple error.
- [ ] I completed the independent exercise without copying.