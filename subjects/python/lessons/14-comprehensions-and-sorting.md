# Lesson 14 — Comprehensions and Sorting Records

## Workbook alignment

- **Day:** 14
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Lists and dictionaries (Day 5); loops (Day 3); functions and return values (Day 7); conditions (Day 2); string methods (Day 4).
- **Mandatory core task:** Create `scores.py` using a fixed eight-record list of dictionaries and produce the top three students sorted by score descending, then name ascending.
- **Scope note from the workbook:** Top-three ordering and tie-break checks are core. Passed-student filtering, unique departments and the name-to-score mapping are optional extensions. They are not extra completion requirements and are not required for Gate G3.
- **Optional today:** The daily DSA Valid Anagram practice, the Fedora DNF package-lab, and the optional comprehension outputs above. They are reinforcement only.
- **Weekly consolidation:** Day 14 is a weekly consolidation day. Use part of the evidence block to review earlier topics from memory. This is a review routine, not a second coding deliverable.

## Learning objectives

By the end of this lesson, I can:

- create simple list, set and dictionary comprehensions;
- explain when a normal loop is more readable than a comprehension;
- define a named sorting-key function for a list of dictionaries;
- sort by score descending and then name ascending;
- explain why sorting the full list before slicing gives deterministic ties at third place;
- explain why `sorted()` leaves the original list unchanged.

## New words

| Word | Plain-language meaning |
|---|---|
| Comprehension | A compact way to build a list, set or dictionary from an iterable. |
| Iterable | Something Python can loop over, such as a list or a dictionary's items. |
| Sort key | A value or tuple that Python compares to decide the order of records. |
| Tuple | An ordered group of values, written with commas, such as `(-96, "Aarav")`. |
| Tie-break | A second rule used when the first comparison is equal. |
| Descending | From largest to smallest. Higher scores come first. |
| Ascending | From smallest to largest. Names A–Z come first. |
| Deterministic | The same input always produces the same output order. |
| Stable sort | A sort that keeps the original order of items that compare equal. |

## Why sorting records matters

A list of dictionaries is how Python often represents rows of data: one dictionary per student, with named fields.

```python
student = {"name": "Aarav", "score": 96, "department": "Computer"}
```

A leaderboard needs a clear order. If two students have the same score, the order must still be predictable. “Highest score first” alone is not enough to decide which student is third when several students share third place. A second rule — name ascending — makes the result deterministic.

## 1. List comprehensions

A list comprehension builds a list by describing each item.

```python
scores = [55, 82, 67, 91]

passed = [score for score in scores if score >= 60]
squares = [number * number for number in range(1, 5)]

print(passed)
print(squares)
```

Expected output:

```text
[82, 67, 91]
[1, 4, 9, 16]
```

Read `[score for score in scores if score >= 60]` as:

> “Give me each `score` in `scores`, but only when `score >= 60`.”

The same work with a normal loop:

```python
passed = []
for score in scores:
    if score >= 60:
        passed.append(score)
```

Both are correct. A comprehension is shorter; a loop can be clearer when there are many steps. Prefer the readable version.

## 2. Set comprehensions

A set stores unique values. A set comprehension uses curly braces:

```python
departments = ["Computer", "IT", "Computer", "Electronics"]
unique_departments = {department for department in departments}

print(unique_departments)
```

Expected output (set order is not guaranteed):

```text
{'Computer', 'IT', 'Electronics'}
```

Set comprehensions remove duplicates. They are useful for the optional unique-departments extension, not for the mandatory top-three task.

## 3. Dictionary comprehensions

A dictionary comprehension builds key/value pairs:

```python
names = ["Asha", "Ravi"]
lengths = {name: len(name) for name in names}

print(lengths)
```

Expected output:

```text
{'Asha': 4, 'Ravi': 4}
```

If the same key is produced twice, the later value replaces the earlier one. That matters if names repeat. The name-to-score mapping is an optional extension today.

## 4. Sorting with a named key function

Start with a small list of records:

```python
students = [
    {"name": "Mira", "score": 88},
    {"name": "Aarav", "score": 88},
    {"name": "Dev", "score": 91},
]
```

We want highest score first, then name A–Z for equal scores.

### Step 1: define the key function

A sort key is a value Python compares for each record. To reverse the score order without reversing the name order, return the **negative score** as the first item of a tuple:

```python
def student_sort_key(student):
    return (-student["score"], student["name"])
```

Why the negative score? Python sorts tuples from smaller to larger:

- `(-91, "Dev")` is smaller than `(-88, "Aarav")`, so Dev comes first.
- If both scores are 88, the tuples are `(-88, "Aarav")` and `(-88, "Mira")`.
- The first elements are equal, so Python compares the names: `"Aarav"` comes before `"Mira"`.

A tuple comparison checks the first item first; only if they are equal does it check the second item. That is exactly the two-level tie-break we need.

> Avoid lambda deep dives today. A named function makes the sorting rule easy to read, reuse and explain. Lambda expressions can be explored later.

### Step 2: use `sorted()` with the key

```python
ranked = sorted(students, key=student_sort_key)
print(ranked)
```

Expected order:

```text
Dev (91), Aarav (88), Mira (88)
```

`student_sort_key` is called once for each student. Python sorts the records using the tuples those calls return.

### `sorted()` versus `.sort()`

- `sorted(students, key=student_sort_key)` returns a **new** sorted list. The original `students` list keeps its original order.
- `students.sort(key=student_sort_key)` changes the existing list in place.

For today's task, use `sorted()` so you do not modify the original records while producing the ranking.

## 5. Taking the top three and tie-breaking

Sort the whole list first, then slice:

```python
top_three = ranked[:3]
```

Slicing `[:3]` means “the first three items”. It is safe for edge cases:

- If there are fewer than three records, you get all of them.
- If there are no records, `[]` is still returned.
- If a tie occurs at third place, the name tie-breaker has already been applied to the full list before slicing.

Do **not** slice before sorting and do not sort only part of the list. That would make third place depend on the input order instead of the tie-break rule.

## 6. Edge cases

| Input | Expected behaviour |
|---|---|
| Two students share a score at the top | The names decide their order. |
| Several students tie for third place | The name tie-breaker decides who is third. |
| Score is `0` | Zero is a valid numeric score; do not drop it because it is falsy. |
| Empty list | Return `[]`. |
| One or two records | Return all records in sorted order. |
| Original list order | Must remain unchanged after calling `top_three(students)`. |

## Predict before running

Given:

```python
records = [
    {"name": "Riya", "score": 91},
    {"name": "Aarav", "score": 96},
    {"name": "Mira", "score": 91},
    {"name": "Anaya", "score": 96},
    {"name": "Isha", "score": 91},
]
```

1. Write the tuples returned by `student_sort_key` for each record.
2. Write the full sorted order.
3. Write the top three names.
4. If the input list were reversed, would the top-three result change? Why or why not?
5. Change Mira's score to `96`. Who is third now?

Check your answers by hand before running code.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Rewrite `[score for score in scores if score >= 60]` as a normal `for` loop. Which do you find easier to explain?
2. Add a third sort rule to `student_sort_key`, such as department ascending, after score and name. Predict the effect.
3. Sort two students with score `0` and `-1`. Confirm `0` is not treated as “no score”.
4. Show that `sorted()` does not change the original list by printing `students` before and after.
5. Explain in one sentence why the score in `student_sort_key` is negative.

## Mandatory core task

Create `scores.py` in your Day 14 project folder.

**Required behaviour:**

- Define a fixed list of eight student dictionaries using the records in [student_records.json](../../../labs/data/day14/student_records.json). Each record has `name`, `score` and `department`.
- Define a named `student_sort_key(student)` function.
- Define `top_three(records)` that returns at most three records sorted by score descending, then name ascending.
- Do not modify the original list.
- Print the top three in a deterministic form from the demonstration block.

**Expected result for the supplied eight records:**

```text
1. Aarav: 96
2. Anaya: 96
3. Isha: 91
```

**Acceptance criteria:**

- [ ] `scores.py` contains the fixed eight-record list of dictionaries.
- [ ] A named sorting-key function expresses both score descending and name ascending.
- [ ] Ties are resolved before slicing, including at the third-place cutoff.
- [ ] Empty input returns `[]`; fewer than three records returns all records.
- [ ] Score `0` is handled like any other numeric score.
- [ ] The original list is not changed by `top_three`.
- [ ] The learner can explain the two criteria and why `sorted()` was used.

**Definition of done:** the [Day 14 lab](../../../labs/python-foundations/day-14-top-three-students.md) checks pass and you can explain the sorting key without reading code.

## Good to know

- Sets have no guaranteed display order. If you need a sorted list of unique departments, wrap the set in `sorted(...)`.
- Python's sort is stable. If two records compare equal under the key, their original relative order is kept. Our key includes both score and name, so ties are fully decided.
- `-student["score"]` works because scores are numbers. If a field can be `None`, compare only after validating the data; input validation is outside today's core task.

## Optional practice — not part of the mandatory task

Only after the core top-three task works and you can explain it. These extensions appear in the draft workbook acceptance wording but are explicitly optional under the workbook scope note. Do not treat them as Gate G3 requirements.

- **Passed students:** build a list of students with score at least `60` using a list comprehension. With the supplied fixture, six students pass.
- **Unique departments:** build a set of departments using a set comprehension: `Computer`, `IT`, `Electronics`.
- **Name-to-score mapping:** build a dictionary mapping each name to that student's score using a dictionary comprehension.
- **DSA practice:** solve Valid Anagram using character-count dictionaries. This is scheduled daily practice, not a second core deliverable.

## Explore later

- Lambda functions as short inline sort keys.
- Sorting by multiple passes using Python's stable sort.
- `operator.itemgetter` and `operator.attrgetter` for larger programs.
- Sorting objects with custom comparison methods. That belongs with later object-oriented work.

## Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Sorting by score ascending | Lowest score appears first. | Negate the score in the key tuple. |
| Reversing the whole sort with `reverse=True` | Names within a tie also run Z–A. | Use `(-score, name)` so only score order is reversed. |
| Using only score in the key | Ties keep input order, so third place depends on how records were typed. | Add the name as the second tuple item. |
| Taking `records[:3]` before sorting | Third place is arbitrary. | Sort the full list first, then slice. |
| Using `students.sort()` and also expecting the original unchanged | `.sort()` modifies the original list. | Use `sorted(students, key=student_sort_key)`. |
| Filtering out score `0` with `if student["score"]` | Zero is falsy, so valid records disappear. | Compare explicitly, for example `score >= 0`, only if such a rule is required. |
| Returning only one value from the key | Only one criterion is applied, so ties depend on the original order. | Return a tuple with the score rule first and the name rule second. |
| Making the optional filtering, department set and mapping mandatory | The task grows beyond the one mandatory core deliverable. | Keep them clearly optional; top-three sorting is the core task. |

## Check your understanding

1. What is the difference between `sorted(records, key=...)` and `records.sort(key=...)`?
2. Why is the score negated in `student_sort_key`?
3. What does Python compare when the first tuple items are equal?
4. Why must we sort before slicing `[:3]`?
5. What does `top_three([])` return?
6. How does the code handle a student with score `0`?
7. Which optional outputs must not be required for Gate G3?
8. When is a normal loop easier to read than a comprehension?

## Reflection

- What can I now do?
- What is still unclear?
- What evidence shows that I can explain the two-level sort key and deterministic tie-breaking independently?
