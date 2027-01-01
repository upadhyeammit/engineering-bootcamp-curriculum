# Lesson 04 — Loops and Repetition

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

## 3. Trace the loop
```python
total = 0
for number in range(1, 4):
    total = total + number
    print("number:", number, "total:", total)
print("Final total:", total)
```
Make a table on paper with columns `number` and `total`. Record the values after each iteration. This is called tracing.

## 4. A while loop
A `while` loop repeats while its condition is true:
```python
count = 1
while count <= 3:
    print(count)
    count = count + 1
```
The variable changes each time, so eventually the condition becomes false.

A loop can run forever if its condition never becomes false. Before running a while loop, identify which statement changes the condition.

## 5. break and continue
- `break` exits the loop immediately.
- `continue` skips the rest of the current iteration and moves to the next one.

Do not use these until you can explain the normal loop flow. Try this small example:
```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

## Guided practice
1. Print numbers 1 through 10.
2. Print even numbers from 2 through 20.
3. Calculate the sum of numbers from 1 through 10.
4. Trace the value of `total` after every iteration.
5. Write a while loop that counts down from 5 to 1.

## Independent exercise
Create `weekly_minutes.py`. Ask how many days the learner studied. Then, for each day, ask how many minutes they studied. Add the minutes and print the total after all days. Use a loop rather than writing repeated input statements. Assume the user enters valid whole numbers for this exercise.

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
4. What is the value of `total` after each iteration in the tracing example?

## Completion evidence
- [ ] I can write a for loop using range.
- [ ] I can trace a running total.
- [ ] I can write a while loop that finishes.
- [ ] I completed the independent exercise using a loop.