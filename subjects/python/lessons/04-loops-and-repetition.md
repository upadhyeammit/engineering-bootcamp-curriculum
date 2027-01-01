# Lesson 04 — Loops and Repetition

## Workbook alignment

- **Day:** 3
- **Mandatory core task:** Build a multiplication-table program for a number from 1 through 10.
- **Optional practice:** Running-total tracing, countdowns, and the weekly-minutes exercise are useful reinforcement, not additional completion requirements.

## Learning objectives

Use `for` and `while` loops to repeat instructions, understand how a loop progresses, and avoid a loop that never ends.

## 1. Why loops?

A loop repeats a block of code. Without a loop, printing the numbers 1 to 5 would require five separate print statements. A loop lets us describe the repetition once.

## 2. A for loop

```python
for number in range(1, 6):
    print(number)
```

`range(1, 6)` produces 1, 2, 3, 4, 5. The stop value (6) is not included. The indented line is the loop body and runs once for each value.

Predict the output before running. Then change the range to `range(3, 8)`.

## 3. Mandatory core task — Multiplication table

Create `multiplication_table.py`.

1. Ask the user for a number and convert it to an integer.
2. Use a `for` loop to generate its multiplication table from 1 through 10.
3. Print each multiplication expression and its result.

### Acceptance criteria

- The program accepts a number from 1 through 10.
- It prints exactly ten multiplication results, for multipliers 1 through 10.
- Every result is correct.
- The student can explain how `range()` controls the number of repetitions.

## 4. Trace a running total — optional practice

```python
total = 0
for number in range(1, 4):
    total = total + number
    print("number:", number, "total:", total)
print("Final total:", total)
```

Make a table on paper with columns `number` and `total`. Record the values after each iteration. This is called tracing.

## 5. A while loop

A `while` loop repeats while its condition is true:

```python
count = 1
while count <= 3:
    print(count)
    count = count + 1
```

The variable changes each time, so eventually the condition becomes false.

A loop can run forever if its condition never becomes false. Before running a while loop, identify which statement changes the condition.

## 6. break and continue

- `break` exits the loop immediately.
- `continue` skips the rest of the current iteration and moves to the next one.

Do not use these until you can explain the normal loop flow. Try this small example:

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

## Optional practice

1. Print numbers 1 through 10.
2. Print even numbers from 2 through 20.
3. Calculate the sum of numbers from 1 through 10.
4. Trace the value of `total` after every iteration.
5. Write a while loop that counts down from 5 to 1.
6. Create `weekly_minutes.py`: ask how many days the learner studied, collect minutes for each day using a loop, and print the total. Assume valid whole-number input.

## Common mistakes

- Forgetting that the stop value in `range(start, stop)` is excluded.
- Indenting the loop body incorrectly.
- Forgetting to update the condition variable in a while loop.
- Updating the total in the wrong place.
- Accidentally creating an infinite loop.

## Explain

1. What makes a for loop stop?
2. What must change in a while loop so it can finish?
3. Why does the example use `range(1, 6)` to print 1 through 5?
4. How does the multiplication-table loop produce ten results?

## Completion evidence

- [ ] I can write a for loop using range.
- [ ] I can explain the loop body and the stop value.
- [ ] I completed and tested the mandatory multiplication table.
- [ ] I can trace a running total and explain a while loop (practice/revision).
