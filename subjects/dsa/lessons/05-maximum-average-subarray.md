# DSA Lesson 05 — Maximum Average Subarray I

## Workbook alignment

- **Day:** 18
- **Block:** C — DSA (today's mandatory core task)
- **Prerequisites:** Lists, indexing and slicing (Day 5); loops and `range` (Day 3); conditions (Day 2); functions and return values (Day 7); basic arithmetic and division (Day 1).
- **Mandatory core task:** Implement the DSA Problem Bank Day 18: Maximum Average Subarray I. Calculate the first window sum, then slide by adding the next value and subtracting the value leaving the window.
- **Supporting Block A lesson:** [Python Lesson 18 — Ruff and PEP 8 Preview](../../python/lessons/18-ruff-and-pep8-preview.md) is optional supporting material. It is not a second mandatory task. The workbook scope note says compileall and Ruff checks are optional Python engineering reinforcement and are not required for Gate G3.
- **Optional today:** Daily DSA practice beyond this milestone, Ruff/compileall exploration, the Fedora Bash decisions/loops lab and extra sliding-window examples are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain what a contiguous subarray of fixed length means;
- calculate the sum and average of each window by hand;
- explain the fixed-size sliding-window approach;
- update a window sum in `O(1)` time by subtracting the outgoing value and adding the incoming value;
- implement `find_max_average(nums, k)` using a fixed-size sliding window;
- test the standard example, `k=1`, `k=n` and an all-negative list;
- explain `O(n)` time and `O(1)` extra space.

## New words

| Word | Plain-language meaning |
|---|---|
| Subarray | A consecutive slice of a list. |
| Contiguous | Next to each other with no gaps. |
| Fixed-size window | A subarray whose length stays the same while it moves. |
| Sliding window | Moving that fixed-size window one position to the right at a time. |
| Window sum | The sum of the values currently inside the window. |
| Outgoing value | The value that leaves the window on a move. |
| Incoming value | The value that enters the window on a move. |
| Maximum | The largest value in a set. |

## The problem

Given a list of integers `nums` and an integer `k`, find the **maximum average** of any contiguous subarray whose length is exactly `k`.

Rules:

- A subarray must be a consecutive slice of `nums`; do not skip elements.
- Its length must be exactly `k`.
- `k` is between `1` and the length of `nums` (`1 <= k <= len(nums)`).
- Values may be positive, zero or negative.
- Return the maximum average as a number. Python's `/` produces a float.

Example:

```python
nums = [1, 12, -5, -6, 50, 3]
k = 4
```

The length-4 windows are:

| Start index | Window | Sum | Average |
|---:|---|---:|---:|
| 0 | `[1, 12, -5, -6]` | `2` | `2 / 4 = 0.5` |
| 1 | `[12, -5, -6, 50]` | `51` | `51 / 4 = 12.75` |
| 2 | `[-5, -6, 50, 3]` | `42` | `42 / 4 = 10.5` |

The maximum average is **`12.75`**.

Notice that every window has the same length `k`, so they all divide by the same `k`. Therefore:

> The window with the largest **sum** also has the largest **average**.

We can find the maximum sum first and divide by `k` once at the end. That avoids dividing on every step.

## 1. Start with the direct approach

The straightforward approach calculates each window from scratch:

```python
def find_max_average_direct(nums, k):
    best_sum = sum(nums[:k])
    for start in range(1, len(nums) - k + 1):
        window_sum = sum(nums[start:start + k])
        if window_sum > best_sum:
            best_sum = window_sum
    return best_sum / k
```

This is correct and easy to understand, but it repeats work. For `k = 4`, the window starting at index 1 shares three values with the window starting at index 0: `12`, `-5` and `-6`. The direct approach adds those shared values again.

For `n` numbers, there can be about `n` windows and each sum costs up to `k` additions. That grows roughly like `n × k`, which we write as `O(nk)` time. For large lists and large `k`, that is much slower than necessary.

## 2. The fixed-size sliding window idea

Instead of rebuilding each window, move it one position to the right and update only what changed:

1. Start with the first `k` values and calculate their sum.
2. Store that sum as both the current window sum and the best (maximum) sum so far.
3. For each new position `right` from `k` to the end of the list:
   - the value at `nums[right]` enters the window;
   - the value at `nums[right - k]` leaves the window;
   - update the window sum by adding the incoming value and subtracting the outgoing value;
   - if the new window sum is larger than the best sum, update the best sum.
4. After all windows have been considered, return the best sum divided by `k`.

Why is the leaving index `right - k`? The window of length `k` ending at index `right` covers indices:

```text
right - k + 1  ...  right
```

The index just before that window is `right - k`. That is the value that drops out when the window moves right.

### Trace the standard example

`nums = [1, 12, -5, -6, 50, 3]`, `k = 4`

First window:

```text
window_sum = 1 + 12 + (-5) + (-6) = 2
best_sum = 2
```

| Move | `right` | Incoming `nums[right]` | Outgoing `nums[right - k]` | New window sum | Best sum |
|---:|---:|---:|---:|---:|---:|
| Initial | — | — | — | `2` | `2` |
| 1 | 4 | `50` | `1` | `2 + 50 - 1 = 51` | `51` |
| 2 | 5 | `3` | `12` | `51 + 3 - 12 = 42` | `51` |

Final answer: `best_sum / k = 51 / 4 = 12.75`.

## 3. Edge cases

### `k = 1`

Each window is one value. The loop starts at index 1 and swaps the previous value out and the current value in. The maximum average is the maximum single value.

Example: `nums = [5, 1, 3, 2]`, `k = 1` → windows `[5]`, `[1]`, `[3]`, `[2]` → maximum sum `5` → answer `5.0`.

### `k = len(nums)` (`k = n`)

There is only one window: the entire list. The loop `range(k, len(nums))` is empty because `k == len(nums)`. The answer is the sum of all values divided by `k`.

Example: `nums = [1, 2, 3]`, `k = 3` → sum `6` → answer `6 / 3 = 2.0`.

### All-negative list

When every value is negative, every window sum is negative. The maximum average is the **least negative** average (the one closest to zero).

Example: `nums = [-5, -2, -8, -1]`, `k = 2`:

| Window | Sum | Average |
|---|---:|---:|
| `[-5, -2]` | `-7` | `-3.5` |
| `[-2, -8]` | `-10` | `-5.0` |
| `[-8, -1]` | `-9` | `-4.5` |

Maximum average: `-3.5`.

Do **not** initialise `best_sum = 0`. If all sums are negative, `0` would incorrectly stay as the maximum. Initialise `best_sum` to the first window sum.

### Zero values

Zero is a valid number in the list. A window sum can be `0`; compare sums normally and do not use truthiness checks.

## 4. Algorithm steps

1. `window_sum = sum(nums[:k])`
2. `best_sum = window_sum`
3. For `right` in `range(k, len(nums))`:
   - `window_sum = window_sum + nums[right] - nums[right - k]`
   - if `window_sum > best_sum`: `best_sum = window_sum`
4. Return `best_sum / k`.

Check that you can answer:

- When is the loop body skipped?
- What does `nums[right - k]` represent?
- Why is it safe to compare sums instead of averages?
- Why must `best_sum` start at the first window sum?

## 5. Complexity

- Calculating the first window sum touches `k` values: `O(k)`.
- Each of the remaining `n - k` moves does a fixed amount of work (two arithmetic operations and a comparison): `O(1)` per move, `O(n)` total.
- Total time: `O(k) + O(n - k) = O(n)`.
- Extra space: only a few variables (`window_sum`, `best_sum`, `right`) are needed, so the algorithm uses **`O(1)` extra space**. We do not copy the windows.

The direct approach was `O(nk)` because it re-added overlapping values. Sliding window avoids that repeated work.

## Predict before running

1. For `nums = [1, 12, -5, -6, 50, 3]`, `k = 4`, what are the first window sum and the final answer?
2. For `nums = [-5, -2, -8, -1]`, `k = 2`, what is the answer? What would wrong code returning `0` produce?
3. For `nums = [1, 2, 3]`, `k = 3`, how many times does the loop run?
4. For `nums = [5, 1, 3, 2]`, `k = 1`, what is the answer? What is the outgoing value on the first move?
5. If `k = 2` and `right = 3`, which indices are inside the window and which index leaves?

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Write out all length-2 windows for `[-5, -2, -8, -1]` and their sums by hand.
2. Trace the sliding window table for `[1, 12, -5, -6, 50, 3]` with `k = 4` without looking at the table above.
3. Rewrite the direct approach in words. Point to the repeated additions that sliding window removes.
4. Explain why `best_sum` cannot start at `0` for all-negative input.
5. Write the algorithm in plain English before writing Python code.

## Mandatory core task — Maximum Average Subarray I

Complete the [Day 18 Maximum Average Subarray I lab](../../../labs/dsa/day-18-maximum-average-subarray.md).

**Deliverable:** `max_average.py` containing `find_max_average(nums, k)` using a fixed-size sliding window, plus recorded test outputs and a short complexity explanation.

**Required tests:**

| Input | Expected result |
|---|---:|
| `nums = [1, 12, -5, -6, 50, 3]`, `k = 4` | `12.75` |
| `nums = [5, 1, 3, 2]`, `k = 1` | `5.0` |
| `nums = [1, 2, 3]`, `k = 3` | `2.0` |
| `nums = [-5, -2, -8, -1]`, `k = 2` | `-3.5` |

**Acceptance criteria:**

- [ ] The implementation uses a fixed-size sliding window.
- [ ] It does not recalculate every length-`k` sum from scratch.
- [ ] All four required tests return the expected values.
- [ ] `k = 1` and `k = len(nums)` work without special-case code.
- [ ] An all-negative input returns the least negative average.
- [ ] The learner can explain what enters and leaves the window on each move.
- [ ] The learner can state `O(n)` time and `O(1)` extra space.

**Definition of done:** all required tests pass and the learner can explain the window update and complexity without reading code.

## Good to know

- The window is fixed-size: its length is always `k`. Variable-size sliding windows are a later pattern.
- We compare sums rather than averages because every window has the same length `k`; dividing each sum by the same positive number preserves order. Dividing once at the end is simpler and avoids an extra division per move.
- Python's `/` returns a float, so even `5 / 1` gives `5.0`.
- If values included floats, avoid repeated floating-point addition errors by computing the first window and updates carefully; today's inputs are integers.

## Optional practice

Only after the core task works and you can explain it:

- Write the direct `find_max_average_direct` function from the lesson and compare its results with the sliding-window version on small inputs. Count how many additions each performs for `k = 4`.
- Try another all-negative list, such as `[-3, -1, -2]` with `k = 2` (expected `-1.5`).
- Try `nums = [0, 0, 0]`, `k = 2` (expected `0.0`).
- If you want to explore optional Python engineering practice, read the Ruff/PEP 8 preview and run `python -m compileall .` or Ruff on your own project. These are not part of today's mandatory task or Gate G3.

## Explore later

- Variable-size sliding window problems.
- Prefix sums for range-sum queries.
- Other fixed-window problems such as Maximum Average Subarray II or finding averages of all windows of size `k`.

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Initialising `best_sum = 0` | All-negative input returns `0` instead of a negative average. | Start `best_sum` at the first window sum. |
| Using `nums[right - 1]` as the outgoing value | Removes the wrong element; the window size or sum becomes wrong. | The outgoing value is `nums[right - k]`. |
| Rebuilding the window inside the loop | Falls back to `O(nk)` time. | Update `window_sum` by adding the incoming value and subtracting the outgoing value. |
| Forgetting to update `best_sum` | Returns the first window's average only. | Compare each new `window_sum` with `best_sum` and update when larger. |
| Dividing every window by `k` when comparing | Extra divisions, though the order is the same. | Compare sums and divide once at the end. |
| Using integer division `//` at the end | Returns a truncated integer instead of a float average. | Use `/`. |
| Looping with `range(k, len(nums) + 1)` and indexing `nums[right]` | Goes out of range on the last iteration. | Use `range(k, len(nums))`. |
| Assuming positive numbers only | Fails on all-negative input. | Test a list where every value is negative. |
| Special-casing `k == len(nums)` | Adds unnecessary branches; the main loop already handles it. | Verify the loop does not run when `right` range is empty. |

## Check your understanding

1. What does “contiguous subarray of length `k`” mean?
2. Why can we compare window sums instead of window averages?
3. What is the outgoing index when the window ends at `right`?
4. What happens in the loop when `k == len(nums)`?
5. Why does `best_sum` have to start at the first window sum?
6. What is the time complexity, and why is it better than the direct approach?
7. Why is the extra space `O(1)`?
8. What result should `[-5, -2, -8, -1]`, `k = 2` produce?

## Evidence and reflection

Save in your individual journey repository:

- `max_average.py`;
- terminal output showing all required test results;
- a hand trace of the window sum for the standard example;
- a short explanation of why the window update is `O(1)` and why total time is `O(n)` with `O(1)` extra space.

Reflection:

- What can I now do?
- What is still unclear?
- What evidence shows that I can explain the sliding-window update independently?
