# Day 18 Lab — Maximum Average Subarray I

## Purpose

Implement Maximum Average Subarray I using a fixed-size sliding window, test the standard example and edge cases, and explain the `O(n)` time and `O(1)` extra-space complexity. This is the one mandatory core task for Day 18.

## Workbook alignment

- **Day:** 18
- **One mandatory core task:** Implement the DSA Problem Bank Day 18: Maximum Average Subarray I. Calculate the first window sum, then slide by adding the next value and subtracting the value leaving the window.
- **Read first:** [DSA Lesson 05 — Maximum Average Subarray I](../../subjects/dsa/lessons/05-maximum-average-subarray.md)
- **Supporting Block A lesson:** [Python Lesson 18 — Ruff and PEP 8 Preview](../../subjects/python/lessons/18-ruff-and-pep8-preview.md) is optional supporting material, not a second required deliverable.
- **Scope note:** Maximum Average Subarray I is the mandatory DSA task. The workbook says `compileall` and Ruff checks are optional Python engineering reinforcement and are not required for Day 18 completion or Gate G3.
- **Optional today:** Daily DSA practice beyond this milestone, Ruff/compileall exploration, the Fedora Bash decisions/loops lab and extra sliding-window examples.

## Starting state

You have completed Days 1–17 and can:

- use lists, indexing and loops;
- write functions that return values;
- use conditions and basic arithmetic;
- run a Python file from a project folder.

Create a project folder:

```bash
mkdir -p ~/engineering/day18
cd ~/engineering/day18
pwd
```

## Required files

```text
day18/
└── max_average.py
```

## Exact instructions

### 1. Restate the problem

Given a list of integers `nums` and an integer `k`, return the maximum average of any contiguous subarray of length exactly `k`.

- `1 <= k <= len(nums)`.
- Values may be positive, zero or negative.
- Subarrays must be consecutive; do not skip elements.
- Return a number (a float is expected because averages can be fractional).

### 2. Calculate the first example by hand

For `nums = [1, 12, -5, -6, 50, 3]` and `k = 4`:

1. First window: `[1, 12, -5, -6]`, sum = `2`, average = `0.5`.
2. Second window: `[12, -5, -6, 50]`, sum = `51`, average = `12.75`.
3. Third window: `[-5, -6, 50, 3]`, sum = `42`, average = `10.5`.

Maximum average = **`12.75`**.

Notice that every window length is `k = 4`, so comparing sums gives the same winning window as comparing averages. Divide the maximum sum by `k` once at the end.

### 3. Implement `find_max_average(nums, k)`

In `max_average.py`, define:

```python
def find_max_average(nums, k):
    ...
```

Requirements:

- Use a **fixed-size sliding window**.
- Calculate the sum of the first `k` values once and store it as the best sum.
- For each next position, update the window sum by adding the incoming value and subtracting the outgoing value. Do not recalculate every length-`k` sum from scratch.
- Keep track of the maximum window sum.
- Return the maximum sum divided by `k`.

Check your formula carefully:

- When the window ends at index `right`, the index entering is `right`;
- the index leaving is `right - k`.

### 4. Add a small demonstration

Add an `if __name__ == "__main__":` block that calls `find_max_average` on the required cases and prints clear labels, for example:

```python
if __name__ == "__main__":
    print(find_max_average([1, 12, -5, -6, 50, 3], 4))
    print(find_max_average([5, 1, 3, 2], 1))
    print(find_max_average([1, 2, 3], 3))
    print(find_max_average([-5, -2, -8, -1], 2))
```

Expected output:

```text
12.75
5.0
2.0
-3.5
```

### 5. Run and verify

From `~/engineering/day18`:

```bash
python3 max_average.py
```

Check each output against the required test table. Also test the boundary and negative cases below.

## Required test cases

| Input | Expected result | Purpose |
|---|---:|---|
| `nums = [1, 12, -5, -6, 50, 3]`, `k = 4` | `12.75` | Standard example from the workbook |
| `nums = [5, 1, 3, 2]`, `k = 1` | `5.0` | Window size one |
| `nums = [1, 2, 3]`, `k = 3` | `2.0` | Window covers the whole list (`k = n`) |
| `nums = [-5, -2, -8, -1]`, `k = 2` | `-3.5` | All-negative values; best sum must start negative |

Additional check if useful:

- `nums = [-3, -1, -2]`, `k = 2` → `-1.5`.

## What to explain

Be ready to explain in your own words:

1. Why each move of the window takes `O(1)` time: one subtraction and one addition.
2. Why the total time is `O(n)`: the first window costs `O(k)`, and the remaining `n - k` moves each cost `O(1)`.
3. Why the extra space is `O(1)`: only a few variables are stored; no copied windows.
4. Why `best_sum` must start at the first window sum, not `0`.
5. What happens when `k == len(nums)` and why no special case is needed.
6. Why sliding window is faster than recalculating every window from scratch (`O(n)` versus `O(nk)`).

## Acceptance criteria

- [ ] `find_max_average(nums, k)` uses a fixed-size sliding window.
- [ ] The implementation calculates the first window sum once and then updates by subtracting the leaving value and adding the entering value.
- [ ] The standard example returns `12.75`.
- [ ] `k = 1` returns `5.0` for `[5, 1, 3, 2]`.
- [ ] `k = n` returns `2.0` for `[1, 2, 3]`.
- [ ] The all-negative case returns `-3.5`.
- [ ] The learner can explain why the window update avoids recalculating each window from scratch.
- [ ] The learner can state `O(n)` time and `O(1)` extra space.
- [ ] Ruff/compileall are not required for completion.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| All-negative input returns `0` | `best_sum` initialised to `0`. | Start `best_sum` at the sum of the first window. |
| Results wrong after the first move | Subtracting `nums[right - 1]` instead of `nums[right - k]`. | The leaving index is `right - k`. |
| `IndexError` on the last move | Loop runs to `len(nums)` inclusive. | Use `range(k, len(nums))`. |
| Only first window considered | `best_sum` never updated. | Compare each new `window_sum` and update if larger. |
| Slow code recalculates every window | Direct nested summing used instead of updating the sum. | Update `window_sum` by adding the entering value and subtracting the leaving one. |
| `k = len(nums)` crashes | Special-case loop range wrong or extra indexing. | `range(k, len(nums))` is empty when `k == len(nums)`, so result is first window sum / k. |
| Answer is rounded/truncated integer | Integer division `//` used. | Use `/`. |
| Handles positive input but fails negatives | `best_sum` or comparison assumes positive values. | Test all-negative input and start from first window sum. |

## Evidence to submit

Save in your individual journey repository:

- `max_average.py`;
- terminal output showing all required test results;
- hand trace of the window sums for `[1, 12, -5, -6, 50, 3]` with `k = 4`;
- a short explanation of the window update, why the time is `O(n)` and why extra space is `O(1)`.

## Definition of done

All required tests pass, the implementation uses a fixed-size sliding window rather than recalculating every window, and the learner can explain the update and complexity independently.

## Optional practice

After the core task works and you can explain it:

- Write the direct approach that recalculates each window sum and compare the number of additions it performs for `k = 4`.
- Test `nums = [0, 0, 0]`, `k = 2` → `0.0`.
- Test `nums = [-3, -1, -2]`, `k = 2` → `-1.5`.
- If curious, read the optional Ruff/PEP 8 preview and run `python -m compileall .` or Ruff on your own project. Do not treat this as required for Day 18 or Gate G3.

## Mentor notes

See [Mentor notes — Days 13–18](../mentor-notes/days-13-18.md#day-18) for expected outputs, sliding-window hint ladder, common misconceptions and gate boundary.

- Check the first window sum and the outgoing/incoming indices by hand.
- Include `k = 1`, `k = n` and an all-negative case.
- Require the learner to state `O(n)` time and `O(1)` extra space; do not require Ruff or compileall for completion.
