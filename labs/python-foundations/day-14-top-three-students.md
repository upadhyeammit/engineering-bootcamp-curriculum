# Day 14 Lab — Top Three Students

## Purpose

Use a fixed list of student dictionaries, a named sort-key function and slicing to produce the top three students sorted by score descending and then name ascending. This is the one mandatory core task for Day 14.

## Workbook alignment

- **Day:** 14
- **One mandatory core task:** Create `scores.py` using a fixed eight-record list of dictionaries and produce the top three students sorted by score descending and name ascending.
- **Read first:** [Lesson 14 — Comprehensions and Sorting Records](../../subjects/python/lessons/14-comprehensions-and-sorting.md)
- **Fixture reference:** [student_records.json](../data/day14/student_records.json)
- **Scope note:** Top-three ordering and tie-break checks are mandatory. Passed-student filtering, unique departments and name-to-score mapping are optional extensions only.
- **Weekly consolidation:** Day 14 is a weekly consolidation day. Use part of the evidence block to review and explain earlier topics from memory. It does not add another coding deliverable.
- **Optional today:** The optional comprehension outputs below, the daily DSA Valid Anagram practice, the Fedora DNF package lab, and extra sorting experiments. They are not completion requirements.

## Starting state

You have completed Days 1–13 and can:

- use lists, dictionaries, loops and conditions;
- write functions with parameters and return values;
- use list, set and dictionary comprehensions from Lesson 14;
- write and run a `.py` file from a project folder.

Create a project folder:

```bash
mkdir -p ~/engineering/day14
cd ~/engineering/day14
pwd
```

## Required files

```text
day14/
└── scores.py
```

The fixture [student_records.json](../data/day14/student_records.json) is a canonical reference copy of the eight records. For the workbook core task, type the same records into `scores.py` as a **fixed Python list of dictionaries**. Do not load the JSON file for the core task; reading JSON was practised on Day 6, and the workbook specifically asks for a fixed list of dictionaries.

The eight records are:

| Name | Score | Department |
|---|---:|---|
| Riya | 91 | Computer |
| Aarav | 96 | Computer |
| Mira | 91 | IT |
| Kabir | 45 | Electronics |
| Anaya | 96 | IT |
| Dev | 84 | Computer |
| Isha | 91 | IT |
| Neel | 0 | Electronics |

They include score ties at `96` and `91`, a failing score (`45`), a score of `0`, and three departments.

## Exact instructions

### 1. Define the fixed records

In `scores.py`, create a list named `students` containing eight dictionaries. Each dictionary must have keys `"name"`, `"score"` and `"department"`. Use the records from the table or JSON fixture exactly.

### 2. Define the named sorting key

Write a named function:

```python
def student_sort_key(student):
    ...
```

It must return a tuple that sorts by **score descending**, then **name ascending**.

You need the negative score as the first comparison value, for example `(-student["score"], student["name"])`. Write a short note in your file or notes explaining why the score is negated.

### 3. Define `top_three(records)`

Write:

```python
def top_three(records):
    ...
```

It must:

1. sort a copy of the records with `sorted(records, key=student_sort_key)`;
2. return the first three records using slicing `[:3]`.

Do not modify the `records` list. Do not use `records.sort()`. Sorting the full list before slicing ensures the third-place tie is decided by the name rule, not by the order of the input.

### 4. Add a demonstration

Add an `if __name__ == "__main__":` block that prints the top three in a deterministic numbered format:

```text
1. Aarav: 96
2. Anaya: 96
3. Isha: 91
```

Check the order yourself:

1. All records are sorted by score descending: `Aarav 96`, `Anaya 96`, then the three students with `91`.
2. The `96` tie is resolved by name: `Aarav` before `Anaya`.
3. The `91` tie at the third-place cutoff is resolved by name: `Isha` before `Mira` and `Riya`, so `Isha` is third.

### 5. Run and verify

From `~/engineering/day14`:

```bash
python3 scores.py
```

Expected output is the three lines shown above. Check that the names, scores and order match exactly.

### 6. Edge-case checks

Run these checks from the terminal or in a temporary scratch section. Record the results in your notes. Do not add extra required outputs to the final demonstration; these checks confirm correctness.

**Empty input:**

```python
print(top_three([]))
```

Expected: `[]`.

**Fewer than three records:**

```python
print(top_three(students[:2]))
```

The first two records in the fixture are Riya (91) and Aarav (96). Expected names after sorting: `['Aarav', 'Riya']`. Check that both records are returned in sorted order.

**Equal scores:**

```python
tied = [
    {"name": "Mira", "score": 90, "department": "IT"},
    {"name": "Aarav", "score": 90, "department": "Computer"},
    {"name": "Dev", "score": 90, "department": "Computer"},
]
print([student["name"] for student in top_three(tied)])
```

Expected: `['Aarav', 'Dev', 'Mira']`.

**Score `0`:**

```python
zero_scores = [
    {"name": "Asha", "score": 0, "department": "IT"},
    {"name": "Ravi", "score": 5, "department": "IT"},
    {"name": "Neel", "score": -1, "department": "IT"},
]
print([student["name"] for student in top_three(zero_scores)])
```

Expected: `['Ravi', 'Asha', 'Neel']`. `Asha` with score `0` is treated as a normal score, not skipped.

**Original list unchanged:**

Print the names of `students` before and after calling `top_three(students)`. The order must be identical because `sorted()` returns a new list.

## Expected behaviour summary

| Case | Expected |
|---|---|
| Supplied eight records | `Aarav: 96`, `Anaya: 96`, `Isha: 91` |
| Tie at highest score | Name ascending decides |
| Tie at third-place cutoff | Name ascending decides before slicing |
| Empty input | `[]` |
| Fewer than three records | All records, sorted |
| Score `0` | Included and ordered normally |
| Original list after call | Unchanged |

## Acceptance criteria

- [ ] `scores.py` uses a fixed eight-record list of dictionaries.
- [ ] A named `student_sort_key(student)` function applies both criteria.
- [ ] `top_three(records)` returns at most three records.
- [ ] Output is deterministic for ties, including at the third-place cutoff.
- [ ] Empty input returns `[]`, and fewer than three records returns all of them.
- [ ] Score `0` is handled correctly.
- [ ] The original list is not modified.
- [ ] The learner can explain why score is negated, why names break ties, and why `sorted()` is used instead of `.sort()`.
- [ ] Optional passed/unique-department/mapping work is clearly separated and not required.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| Lowest scores appear first | Score was not negated. | Return `(-student["score"], student["name"])`. |
| Ties appear in input order | Key returns only score. | Include name as the second tuple item. |
| Names in a tie sort Z–A | `reverse=True` was used on the whole sort. | Remove `reverse=True`; negate only the score. |
| Wrong third student for the fixture | Sliced before sorting, or key used the wrong tie-break. | Sort all records first, then take `[:3]`. |
| `None` returned or print output appears inside `top_three` | Function prints instead of returning. | `return` the sliced list. |
| Source list order changes after call | `.sort()` was used on the source list. | Use `sorted(records, key=...)`. |
| Score `0` missing | Truthiness check dropped zero. | Treat `0` as a valid score. |
| `NameError` for `student_sort_key` | Key function defined after use or not defined. | Define the key function before `top_three`; check spelling. |
| `SyntaxError` on dictionary list | Missing comma or quote. | Copy the eight records carefully and run `python3 scores.py`. |

## Evidence to submit

Save in your individual journey repository:

- `scores.py`;
- terminal output showing the three ranked students;
- output of the empty, fewer-than-three, tie, score-`0` and source-unchanged checks;
- the short explanation of the two sort criteria and why `sorted()` is used;
- weekly consolidation note: one or two earlier ideas you explained from memory today.

## Definition of done

The top-three result is deterministic and correct for the supplied records and edge cases. The learner can explain the named sorting key and why slicing happens after sorting.

## Optional extensions — not part of the core task

Only after the core task works and you can explain it. The workbook scope note explicitly marks these as optional; they are not required for day completion or Gate G3.

- **Passed-student filtering:** use a list comprehension to collect students with score at least `60`. For the supplied fixture there are six.
- **Unique departments:** use a set comprehension to list unique departments. The supplied fixture has `Computer`, `IT` and `Electronics`. Display order of a set is not guaranteed; use `sorted(...)` if you want deterministic output.
- **Name-to-score mapping:** use a dictionary comprehension to map each name to its score.
- **Daily DSA:** solve Valid Anagram with character-count dictionaries. This is scheduled practice, not a second submission requirement.

## Mentor notes

See [Mentor notes — Days 13–18](../mentor-notes/days-13-18.md#day-14) for expected sorted order, hint ladder and the optional-scope reminder.

- Require the learner to state the sort key in words before writing code.
- Use the `91`-score tie at third place to check deterministic behaviour.
- Do not silently turn passed-student filtering, unique departments or name-to-score mapping into required work.
- Remind the learner that Day 14 is a weekly consolidation day; the review is not another coding task.
