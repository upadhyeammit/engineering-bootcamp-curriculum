# Lesson 03 — Comparisons, Boolean Logic, and Conditions

## Workbook alignment

- **Day:** 2
- **Mandatory core task:** Build a grade calculator for one mark from 0–100 using the workbook's documented grade bands.
- **Optional practice:** The age/ID eligibility example and additional condition experiments are reinforcement, not extra deliverables.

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
if score < 0 or score > 100:
    print("Mark must be between 0 and 100")
elif score >= 90:
    print("Grade A")
elif score >= 75:
    print("Grade B")
elif score >= 60:
    print("Grade C")
elif score >= 40:
    print("Grade D")
else:
    print("Grade F")
```

Python checks conditions from top to bottom and runs the first matching block. Order matters. Use these exact workbook grade bands: 90–100 = A, 75–89 = B, 60–74 = C, 40–59 = D, and below 40 = F. Reject marks below 0 or above 100.

## Mandatory core task — Grade calculator

Create `grade_calculator.py`.

1. Ask for one mark and convert it to an integer.
2. Use an `if/elif/else` structure to select the grade.
3. Print the grade clearly.
4. Use the grade bands specified in the workbook. Do not invent or change the boundaries.

### Acceptance checks

Test marks at the boundaries: -1, 0, 39, 40, 59, 60, 74, 75, 89, 90, 100 and 101. The values -1 and 101 must be rejected. The valid values must map as follows: 0 and 39 → F; 40 and 59 → D; 60 and 74 → C; 75 and 89 → B; 90 and 100 → A. Be prepared to explain why the order of the conditions matters.

## Optional practice — Eligibility check

Create `eligibility_check.py` if you want more practice:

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
- [ ] I completed and tested the mandatory grade calculator against all boundary inputs.
