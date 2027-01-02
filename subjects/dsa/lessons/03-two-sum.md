# DSA Lesson 03 — Two Sum with a Dictionary

## Workbook alignment

- **Day:** 11
- **Block:** C — DSA (today's mandatory core task)
- **Prerequisites:** Lists and indexing (Day 5); dictionaries and `in` membership (Day 5); loops (Day 3); functions and return values (Day 7).
- **Mandatory core task:** Implement the DSA Problem Bank Day 11: Two Sum. First describe the straightforward pair-search approach, then implement the dictionary-based approach that stores previously seen values.
- **Supporting Block A lesson:** [Python Lesson 11 — Classes and Objects](../../python/lessons/11-classes-and-objects.md) is scheduled today. It is supporting Python learning, not a second mandatory task.
- **Optional today:** The `bank_account.py` Python exercise, the Fedora permissions lab and extra practice problems are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- restate the Two Sum problem in my own words;
- describe a brute-force pair search using nested loops;
- explain why a dictionary can find a needed value faster;
- trace the dictionary approach by hand;
- implement the dictionary approach and return the correct indices;
- explain time and space complexity at a beginner level.

## New words

| Word | Plain-language meaning |
|---|---|
| Pair | Two different positions in the list. |
| Brute force | Trying every possible pair directly, without a clever shortcut. |
| Complement / needed value | The value that must be added to the current value to reach the target. |
| Dictionary lookup | Checking whether a key exists and retrieving its value. |
| Nested loop | A loop inside another loop. |
| Hash map | A general name for a key/value structure; in Python this is a dictionary. |
| Time complexity | How the running time grows as input size grows. |
| Space complexity | How much extra memory the approach needs as input size grows. |

## The problem

You are given a list of integers called `numbers` and an integer called `target`.

Find two **different indices** `i` and `j` such that:

```text
numbers[i] + numbers[j] == target
```

Return the pair of indices as a list: `[i, j]`.

Rules for this task:

- each input position may be used once;
- the two indices must be different, but the two values may be equal;
- return the first valid pair you find;
- if no pair exists, return an empty list `[]`;
- the indices should be returned in the order you found them, with the earlier index first.

Example:

```text
numbers = [2, 7, 11, 15], target = 9
2 + 7 = 9
indices are 0 and 1
return [0, 1]
```

The same value can appear twice:

```text
numbers = [3, 3], target = 6
3 + 3 = 6
indices are 0 and 1
return [0, 1]
```

These are two different positions even though the values are equal.

## 1. Start with brute force

The simplest idea is to try every pair:

1. Pick the first index `i`.
2. Pick a later index `j`.
3. Add `numbers[i] + numbers[j]`.
4. If the sum equals the target, return `[i, j]`.
5. If every pair has been checked and none worked, return `[]`.

```python
def two_sum_brute_force(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i, j]
    return []

print(two_sum_brute_force([2, 7, 11, 15], 9))
print(two_sum_brute_force([3, 3], 6))
```

Expected output:

```text
[0, 1]
[0, 1]
```

Why `j = i + 1`? It prevents comparing an element with itself and avoids checking the same pair twice. For example, for the first element at index `0`, later pairs are `(0, 1)`, `(0, 2)`, `(0, 3)`.

## 2. Why brute force is slow for large lists

With `n` numbers:

- `i` can take about `n` positions;
- `j` can take about `n` positions;
- the number of pairs grows roughly like `n × n`, or `n²`.

For 10 numbers, that is at most about 45 pairs. For 1,000 numbers, it is about 500,000 pairs. This is called `O(n²)` time.

It uses only a few extra variables, so its extra space is `O(1)`.

Brute force is correct, and it is a useful first solution. Now we look for a faster way.

## 3. The dictionary idea

For each number, we can ask:

> “What other value do I need to reach the target?”

That needed value is:

```text
needed = target - current_number
```

If we have already seen `needed`, we have found our pair. If not, we store the current number and its index in a dictionary so a later value can find it.

The dictionary maps:

```text
number seen earlier → its index
```

For `numbers = [2, 7, 11, 15]` and `target = 9`:

| Index | Current number | Needed value | Seen dictionary before check | Found? | After step |
|---:|---:|---:|---|---|---|
| 0 | 2 | 7 | `{}` | No | `{2: 0}` |
| 1 | 7 | 2 | `{2: 0}` | Yes, 2 is at index 0 | Return `[0, 1]` |

For `numbers = [3, 3]` and `target = 6`:

| Index | Current number | Needed value | Seen dictionary before check | Found? | After step |
|---:|---:|---:|---|---|---|
| 0 | 3 | 3 | `{}` | No | `{3: 0}` |
| 1 | 3 | 3 | `{3: 0}` | Yes, 3 is at index 0 | Return `[0, 1]` |

Notice the order:

1. calculate `needed`;
2. check whether `needed` is in `seen`;
3. only after that, store the current number and index.

If you store the current value first, `[3, 3]` might incorrectly pair index `0` with itself.

## 4. Algorithm steps

1. Create an empty dictionary named `seen`.
2. Loop through the list using its indices.
3. For each index `i`:
   - calculate `needed = target - numbers[i]`;
   - if `needed` is in `seen`, return `[seen[needed], i]`;
   - otherwise store `seen[numbers[i]] = i`.
4. After the loop, return `[]` because no pair was found.

The loop must use `range(len(numbers))` so you have both the value and its index. A `for number in numbers:` loop alone loses the index unless you find it another way.

## 5. Predict

Given `numbers = [3, 2, 4]` and `target = 6`, trace the dictionary table.

| Index | Current number | Needed value | Seen before check | Found? | After step |
|---:|---:|---:|---|---|---|
| 0 | 3 | 3 | `{}` | No | `{3: 0}` |
| 1 | 2 | 4 | `{3: 0}` | No | `{3: 0, 2: 1}` |
| 2 | 4 | 2 | `{3: 0, 2: 1}` | Yes, 2 is at index 1 | Return `[1, 2]` |

Predict the result for:

```python
two_sum([1, 2], 5)
```

There is no pair that sums to 5, so the expected result is `[]`.

Now predict the result for:

```python
two_sum([3, 3], 6)
```

Expected: `[0, 1]`.

## Guided practice

This is practice, not a required submission.

1. On paper, trace the brute-force approach for `[2, 7, 11, 15]` with target `9`. Which pairs are checked before `(0, 1)` succeeds?
2. On paper, trace the dictionary approach for `[2, 7, 11, 15]` with target `9`.
3. Predict the dictionary contents after the first two iterations for `[3, 2, 4]` with target `6`.
4. Explain in one sentence why the dictionary check must happen before storing the current value.
5. Write the dictionary algorithm in plain English without copying code.

## Mandatory core task — Two Sum

Create `two_sum.py` in your Day 11 project folder.

Required behaviour:

- define `two_sum_brute_force(numbers, target)`;
- define `two_sum(numbers, target)` using a dictionary of previously seen values;
- return `[i, j]` for the first valid pair;
- return `[]` if no pair exists;
- add a small demonstration for the required test inputs.

### Required acceptance checks

| Input | Expected result |
|---|---|
| `numbers = [2, 7, 11, 15]`, `target = 9` | `[0, 1]` |
| `numbers = [3, 3]`, `target = 6` | `[0, 1]` |

### Useful additional checks

| Input | Expected result |
|---|---|
| `numbers = [3, 2, 4]`, `target = 6` | `[1, 2]` |
| `numbers = [1, 2]`, `target = 5` | `[]` |
| `numbers = []`, `target = 0` | `[]` |

You must be able to:

- explain the brute-force pair search before showing the dictionary version;
- explain what `seen` stores;
- explain why `[3, 3]` works;
- explain the dictionary lookup and return value.

The full lab is [Day 11 — Two Sum](../../../labs/dsa/day-11-two-sum.md).

## Time and space complexity

### Brute force

- Time: `O(n²)` because of the nested loops.
- Extra space: `O(1)` because only a few index variables are needed.

### Dictionary approach

- Time: `O(n)` on average because each list item is visited once and a dictionary lookup is usually a constant-time operation.
- Extra space: `O(n)` because the `seen` dictionary may store every number and index.

The dictionary uses extra memory to avoid comparing every pair. That trade-off is the main idea of this problem.

## Debugging guidance

| Problem | Likely cause | What to check |
|---|---|---|
| `[3, 3]` returns `[0, 0]` or fails | The current value was stored before checking for the needed value, or the same index was reused. | Check `needed in seen` before storing `seen[numbers[i]] = i`. |
| `NameError` for `seen` | The dictionary was created inside the loop or not created. | Create `seen = {}` before the loop. |
| `TypeError` from `numbers[i]` | The loop is iterating over values when indices are expected, or `numbers` is not a list-like value. | Use `for i in range(len(numbers)):` when you need the index. |
| Returning values instead of indices | Return statement uses `numbers[i]` instead of the indices. | Return `[i, j]`, not the list values. |
| No-solution case crashes | Missing final return after the loop. | Add `return []` at the end. |
| Dictionary lookup is wrong | Key/value order is reversed. | Use `seen[number] = index`; then `seen[needed]` returns the earlier index. |
| Infinite or repeated loop issue | A `return` is missing, or you are editing the list while iterating. | Return immediately when a pair is found; do not modify the input list. |

If a test fails, print the loop state temporarily:

```python
print("i:", i, "needed:", needed, "seen:", seen)
```

Unexpected print ordering is usually a clue about where the `return` happens.

## Common mistakes

- Using the same index twice.
- Storing the current value before checking for a match.
- Returning the values instead of the indices.
- Using `for number in numbers` when the index is required.
- Forgetting the `return []` after the loop.
- Describing the dictionary approach without ever writing the brute-force version first.
- Assuming a pair always exists.

## Expected evidence

Save in your individual journey repository:

- `two_sum.py` with both approaches;
- terminal output showing the required tests and at least one no-solution test;
- a hand-drawn or written trace of `[3, 3]` with target `6`;
- a short explanation of brute force versus dictionary lookup and the time/space trade-off.

## Completion criteria

- [ ] The brute-force function works and has been explained first.
- [ ] The dictionary function stores previously seen values and returns indices.
- [ ] `[2, 7, 11, 15]`, target `9` returns `[0, 1]`.
- [ ] `[3, 3]`, target `6` returns `[0, 1]`.
- [ ] A no-solution input returns `[]`.
- [ ] I can explain why the dictionary check happens before storing the current value.
- [ ] I can explain `O(n²)` versus `O(n)` at a beginner level.

## Optional practice

Only after the core task works and you can explain it:

- Compare how many pairs the brute-force version checks on `[2, 7, 11, 15]` with target `9`.
- Rewrite the dictionary version using `enumerate`.
- Try the same problem with a sorted list and two pointers. Notice that this changes the original index order and returns indices in a different way.

## Good to know

- Python dictionaries give average-time lookup; worst-case details are beyond this lesson.
- A set would answer “have I seen this value?” but it would not remember the index. We need the index, so a dictionary is the right choice.
- “Two pointers” and “dictionary/hash map” are two different approaches to pair problems. Today we use a dictionary.

## Explore later

- Two-pointer solutions for sorted arrays.
- Duplicate-pair variations and three-sum problems.
- Hashing concepts in more depth.

## Check your understanding

1. What does the brute-force approach check?
2. Why is brute force `O(n²)`?
3. What does the `seen` dictionary store?
4. What value is needed for a current number?
5. Why must the check happen before storing the current number?
6. Why does `[3, 3]` with target `6` work?
7. What is the average time complexity of the dictionary approach?
8. What extra space does the dictionary use, and why is it a trade-off?
