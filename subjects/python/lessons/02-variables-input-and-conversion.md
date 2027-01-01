# Lesson 02 — Variables, Input, Output, and Conversion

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
Invalid numeric text causes a conversion error. We will handle such errors in a later lesson; for now enter a whole number.

## 4. Build a calculator
```python
hours_text = input("Hours studied today: ")
hours = float(hours_text)
days_text = input("Number of study days: ")
days = int(days_text)
total_hours = hours * days
print("Total study hours:", total_hours)
```
Trace the type held by each variable after each line.

## Independent exercise
Create `weekly_study.py`:
- Ask for the learner's name.
- Ask how many hours they studied each day.
- Ask how many days they studied.
- Convert numeric input to suitable types.
- Calculate and display the weekly total.
- Include the learner's name in the result.

Test two different sets of inputs.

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
- [ ] I can collect input.
- [ ] I can explain why input is initially text.
- [ ] I can convert numeric text to an integer or float.
- [ ] I built and tested the weekly study calculator.