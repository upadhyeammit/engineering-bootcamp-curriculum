# Day 8 Lab — Valid Palindrome

## Purpose

Practise normalising input and comparing characters from both ends with two pointers. This is the one mandatory core task for Day 8.

## Workbook alignment

- **Day:** 8
- **One mandatory core task:** Implement the DSA Problem Bank Day 8: valid palindrome (basic). Keep only alphanumeric characters, convert to lowercase, then compare from both ends using two pointers.
- **Read first:** [DSA Lesson 02 — Valid Palindrome](../../subjects/dsa/lessons/02-valid-palindrome.md)
- **Supporting Block A lesson:** [Python Lesson 08 — Function Arguments and Scope](../../subjects/python/lessons/08-function-arguments-and-scope.md) is scheduled supporting Python learning. It is not a second required deliverable.
- **Optional today:** The `ticket_price.py` Python exercise, the Fedora path lab and the extra practice below. They are reinforcement only.

## Starting state

You have completed Days 1–7 and can:

- write functions that return values;
- use strings, loops, conditions, lists and indexing;
- run a `.py` file from its project folder.

Create a project folder:

```bash
mkdir -p ~/engineering/day08
cd ~/engineering/day08
pwd
```

## Required files

```text
day08/
└── valid_palindrome.py
```

## Exact instructions

### 1. Normalise the text

In `valid_palindrome.py`, write a helper function that:

1. takes a text string;
2. converts each character to lowercase;
3. keeps only characters for which `character.isalnum()` is `True`;
4. builds and returns the cleaned string.

Test your helper with these examples before moving on:

| Call | Expected result |
|---|---|
| normalise `"level"` | `"level"` |
| normalise `"A man, a plan, a canal: Panama"` | `"amanaplanacanalpanama"` |
| normalise `"Hello, World!"` | `"helloworld"` |
| normalise `""` | `""` |

### 2. Write the two-pointer function

Write `is_palindrome(text)`:

1. Call your normalisation helper to get `cleaned`.
2. Set `left = 0`.
3. Set `right = len(cleaned) - 1`.
4. While `left < right`:
   - if `cleaned[left] != cleaned[right]`, return `False`;
   - otherwise move `left` one step right and `right` one step left.
5. After the loop, return `True`.

Do not use `text[::-1]` or the `reversed()` function as your final solution. The task requires two pointers.

### 3. Add a small demonstration

At the bottom of your file, call `is_palindrome` and print the result for each required input:

```python
print("level:", is_palindrome("level"))
print("sentence:", is_palindrome("A man, a plan, a canal: Panama"))
print("empty:", is_palindrome(""))
```

You do not need an `if __name__ == "__main__":` block today. That pattern is introduced on Day 9. Keeping these three print lines clearly below your function definitions is enough for this single-file program.

Expected output:

```text
level: True
sentence: True
empty: True
```

### 4. Run and verify

From `~/engineering/day08`:

```bash
python3 valid_palindrome.py
```

Then test the extra cases in the table below. You may add temporary print lines or use a short Python command. Remove temporary debug lines from the final file or keep them only in a separate scratch file.

## Expected behaviour

| Input | Normalised | Expected result |
|---|---|---|
| `"level"` | `"level"` | `True` |
| `"A man, a plan, a canal: Panama"` | `"amanaplanacanalpanama"` | `True` |
| `""` | `""` | `True` |
| `"race a car"` | `"raceacar"` | `False` |
| `" "` | `""` | `True` |
| `"0P"` | `"0p"` | `False` |

## Acceptance criteria

- [ ] Normalisation removes punctuation and spaces and converts letters to lowercase.
- [ ] Digits are kept because they are alphanumeric.
- [ ] `is_palindrome` compares characters using left and right pointers.
- [ ] Required inputs return the expected results.
- [ ] Empty input returns `True` without crashing.
- [ ] The learner can explain pointer movement and the stopping condition.

## Suggested test cases

Required by the workbook:

1. `"level"` → `True`
2. `"A man, a plan, a canal: Panama"` → `True`
3. `""` → `True`

Additional checks that use the same task skill:

4. `"race a car"` → `False`
5. `" "` → `True`
6. `"0P"` → `False`

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `"A man, a plan, a canal: Panama"` returns `False` | Punctuation or uppercase was not normalised. | Print the normalised string; it should contain only lowercase letters and digits. |
| Loop runs forever | `left` or `right` not updated correctly. | Check both updates inside the loop after a matching pair. |
| `IndexError` | `right` starts at `len(cleaned)` or pointer moves outside the range. | Start at `len(cleaned) - 1`; update only inside the loop. |
| Empty string crashes | Direct indexing without checking the loop condition. | The `while left < right` condition should prevent entering the loop. |
| Wrong result for `"0P"` | Digits accidentally removed. | Keep every character where `.isalnum()` is `True`. |
| Final solution uses `text[::-1]` | Requirement misunderstood. | Rewrite with two pointer indices and explain each move. |
| `ModuleNotFoundError` or wrong file run | Running from another folder. | `cd ~/engineering/day08`; check with `pwd` and `ls`. |

## Evidence to submit

Save in your individual journey repository:

- `valid_palindrome.py`;
- terminal output showing the required tests;
- a short pointer trace for `"level"`;
- a short explanation of why normalisation happens first and why the loop stops at `left < right`.

## Definition of done

The program passes all required tests, handles empty input, uses two pointers on normalised text, and the learner can explain the approach and stopping condition without reading a copied solution.

## Optional practice

After the core task works and you can explain it:

- Test `"No 'x' in 'Nixon'"` → `True`.
- Try building the normalised string without using a helper function and compare readability.
- Explore an in-place two-pointer version that skips punctuation without creating a new string. Label it as an extra experiment.

## Mentor notes

See [Mentor notes — Days 7–12](../mentor-notes/days-07-12.md#day-8) for pointer traces, hints and common misconceptions.

- Ask the learner to trace the pointers on paper before writing the loop.
- Ask why `" "` becomes an empty normalised string and why that returns `True`.
- Do not turn the optional `ticket_price.py` exercise into a second submission requirement.
