# Day 11 Lab — Two Sum

## Purpose

Solve Two Sum in two stages: first with a straightforward brute-force pair search, then with a dictionary that remembers previously seen values and their indices.

## Workbook alignment

- **Day:** 11
- **One mandatory core task:** Implement the DSA Problem Bank Day 11: Two Sum. First describe the straightforward pair-search approach, then implement the dictionary-based approach that stores previously seen values.
- **Read first:** [DSA Lesson 03 — Two Sum](../../subjects/dsa/lessons/03-two-sum.md)
- **Supporting Block A lesson:** [Python Lesson 11 — Classes and Objects](../../subjects/python/lessons/11-classes-and-objects.md) is scheduled supporting Python learning. It is not a second required deliverable.
- **Optional today:** The `bank_account.py` Python exercise, the Fedora permissions lab and extra practice. They are reinforcement only.

## Starting state

You have completed Days 1–10 and can:

- use lists, indexing and dictionaries;
- write functions with parameters and return values;
- use loops and conditions;
- create and run a `.py` file from a project folder.

Create a project folder:

```bash
mkdir -p ~/engineering/day11
cd ~/engineering/day11
pwd
```

## Required files

```text
day11/
└── two_sum.py
```

## Exact instructions

### 1. Restate the problem

Given a list of integers `numbers` and an integer `target`, return the indices of two different positions whose values add up to `target`.

Return:

- `[i, j]` for the first valid pair, with the earlier index first;
- `[]` if no pair exists.

Do not use the same index twice. Two equal values at different positions are allowed.

### 2. Implement the brute-force version first

In `two_sum.py`, write `two_sum_brute_force(numbers, target)`:

1. Use an outer loop for index `i`.
2. Use an inner loop for index `j` starting at `i + 1`.
3. If `numbers[i] + numbers[j]` equals `target`, return `[i, j]`.
4. Return `[]` after all pairs have been checked.

Do not skip this step. The comparison between brute force and the dictionary approach is part of the learning objective.

### 3. Trace an example by hand

Before writing the dictionary version, trace `[3, 3]` with target `6` on paper or in your notes:

- What is `seen` before index 0?
- What is the needed value at index 0?
- What is stored after index 0?
- What happens at index 1?

Write the trace in your notes; it will help you avoid the common self-pair bug.

### 4. Implement the dictionary version

Write `two_sum(numbers, target)`:

1. Create an empty dictionary named `seen` before the loop.
2. Loop with `for i in range(len(numbers)):` so you have each index.
3. Calculate `needed = target - numbers[i]`.
4. If `needed in seen`, return `[seen[needed], i]`.
5. Otherwise store `seen[numbers[i]] = i`.
6. After the loop, return `[]`.

Required order: check `needed` before storing the current value.

### 5. Add a small demonstration

Add an `if __name__ == "__main__":` block that calls both functions on the required cases and prints clear labels:

```text
Brute force [2,7,11,15], target 9: [0, 1]
Dictionary [2,7,11,15], target 9: [0, 1]
Dictionary [3,3], target 6: [0, 1]
```

You may also demonstrate the no-solution case returning `[]`.

### 6. Run and verify

From `~/engineering/day11`:

```bash
python3 two_sum.py
```

Check the required cases and at least one no-solution case.

## Expected behaviour

| Input | Expected result |
|---|---|
| `[2, 7, 11, 15]`, target `9` | `[0, 1]` |
| `[3, 3]`, target `6` | `[0, 1]` |
| `[3, 2, 4]`, target `6` | `[1, 2]` |
| `[1, 2]`, target `5` | `[]` |
| `[]`, target `0` | `[]` |

## Acceptance criteria

- [ ] `two_sum_brute_force` is implemented.
- [ ] `two_sum` is implemented using a dictionary of previously seen values.
- [ ] The brute-force approach is explained before the dictionary approach.
- [ ] Both required tests return `[0, 1]`.
- [ ] The no-solution case returns `[]`.
- [ ] The learner can explain why `[3, 3]` works and why the current value is stored after the check.

## Suggested test cases

Required:

1. `[2, 7, 11, 15]`, target `9` → `[0, 1]`
2. `[3, 3]`, target `6` → `[0, 1]`

Extra checks:

3. `[3, 2, 4]`, target `6` → `[1, 2]`
4. `[1, 2]`, target `5` → `[]`
5. `[]`, target `0` → `[]`

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `[3, 3]` target `6` fails or returns `[0, 0]` | Current value stored before checking, or same index reused. | Check `needed in seen` before storing `seen[numbers[i]] = i`. |
| `NameError` for `seen` | Dictionary created inside the loop or not created. | Put `seen = {}` before the loop. |
| `TypeError` or wrong indexing | Loop iterates only over values. | Use `for i in range(len(numbers)):` when indices are needed. |
| Returns values instead of indices | `return [numbers[i], numbers[j]]`. | Return index positions, not the numbers themselves. |
| Crash on no solution | No `return []` after the loop. | Add final `return []`. |
| Only one function exists | Skipped the brute-force version. | Implement and briefly explain brute force first. |
| Wrong answer on negative numbers | Arithmetic or dictionary key error. | Test `[-1, 2, 3]` with target `2`; expected `[0, 2]`? Check carefully — `-1 + 2 = 1`, `-1 + 3 = 2`, so expected `[0, 2]`. Write the trace. |

## Evidence to submit

Save in your individual journey repository:

- `two_sum.py`;
- terminal output showing required tests and a no-solution test;
- a written or drawn trace of `[3, 3]` with target `6`;
- a short explanation of brute force versus dictionary lookup, including time and space complexity.

## Definition of done

Both solutions work on the required cases, the dictionary version uses previously seen values correctly, and the learner can explain the approach, the self-pair trap, and the complexity difference.

## Optional practice

After the core task works and you can explain it:

- Rewrite the dictionary function using `enumerate`.
- Count how many pair comparisons the brute-force version makes on `[2, 7, 11, 15]` with target `9`.
- Explain what changes if the list is sorted; do not replace today's dictionary solution with a two-pointer solution.

## Mentor notes

See [Mentor notes — Days 7–12](../mentor-notes/days-07-12.md#day-11) for the trace table, hint ladder and expected observations.

- Ask the learner to explain the brute-force approach in words before showing the dictionary idea.
- Ask “What is stored in `seen`?” and “When do you store the current value?”
- The optional `bank_account.py` exercise must not be required for day completion.
- The class lesson prepares Day 12, but today's only mandatory artifact is Two Sum.
