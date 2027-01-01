# Lesson 03 — Comparisons, Boolean Logic, and Conditions

## Learning objectives
Compare values, understand Boolean results, combine conditions, and choose which block of code runs.

## 1. Comparisons
A comparison evaluates to `True` or `False`.
```python
print(5 > 3)
print(5 < 3)
print(5 == 5)
print(5 != 5)
print(5 >= 5)
print(4 <= 2)
```

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Do not confuse `=` (assignment) with `==` (comparison).

## 2. Boolean logic
Use `and`, `or`, and `not`:
```python
age = 20
has_id = True
print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)
```
Predict each result. Explain the difference between `and` and `or`.

## 3. Making a decision
```python
temperature = 28
if temperature > 30:
    print("It is hot")
else:
    print("It is not above 30")
```
Indentation shows which statements belong to a block. Use consistent indentation, normally four spaces.

## 4. Multiple possibilities
```python
score = 72
if score >= 80:
    print("Excellent")
elif score >= 60:
    print("Good")
elif score >= 40:
    print("Needs more practice")
else:
    print("Review the fundamentals")
```
Python checks conditions from top to bottom and runs the first matching block. Order matters.

## Guided modification
Change the score to 39, 40, 59, 60, 79, and 80. Record the message for each value.

## Independent exercise
Create `eligibility_check.py`:
- Ask for the user's age and convert it to an integer.
- If age is 18 or above, print that the person meets the age condition; otherwise say they do not.
- Extend it to ask whether the person has an ID (simple `yes` or `no` text answer) and require both conditions.

## Common mistakes
- Writing `=` instead of `==` in a comparison.
- Incorrect indentation.
- Reversing the order of `elif` conditions.
- Using `or` when both conditions must be true.

## Explain
1. What values can a Boolean expression produce?
2. What is the difference between `and` and `or`?
3. Why does the order of `elif` conditions matter?
4. What does indentation tell Python?

## Completion evidence
- [ ] I can use comparison operators.
- [ ] I can explain `and`, `or`, and `not`.
- [ ] I can write an `if/elif/else` block.
- [ ] I tested boundary values in my independent program.