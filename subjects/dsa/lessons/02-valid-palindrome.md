# DSA Lesson 02 — Valid Palindrome with Two Pointers

## Workbook alignment

- **Day:** 8
- **Block:** C — DSA (today's mandatory core task)
- **Prerequisites:** Strings and string methods (Day 4); indexing and lists (Day 5); `while` loops (Day 3); functions and return values (Day 7).
- **Mandatory core task:** Implement the DSA Problem Bank Day 8: valid palindrome (basic). Normalise the text by keeping alphanumeric characters and converting to lowercase, then compare from both ends using two pointers.
- **Supporting Block A lesson:** [Python Lesson 08 — Function Arguments and Scope](../../python/lessons/08-function-arguments-and-scope.md) is scheduled today. It is supporting Python learning, not a second mandatory task.
- **Optional today:** The `ticket_price.py` Python exercise, other main-lab examples, the Fedora file-path lab and the optional exercises at the end of this lesson are reinforcement only.
- **Scope boundary:** No regular expressions, no built-in reversal trick as the final solution, and no advanced algorithms. The required approach is normalisation plus two pointers.

## Learning objectives

By the end of this lesson, I can:

- explain what a palindrome is;
- explain why normalisation is needed before comparing characters;
- keep only alphanumeric characters and convert text to lowercase;
- use two pointer indices to compare a string from both ends;
- explain the pointer movement and stopping condition;
- test empty, mixed-case and punctuation-heavy inputs.

## New words

| Word | Plain-language meaning |
|---|---|
| Palindrome | A text that reads the same forwards and backwards after normalisation. |
| Normalise | Change input into a consistent, simpler form before comparing it. |
| Alphanumeric | A letter or a digit. |
| Pointer | A number used as an index into a string or list. |
| Two pointers | Two indices that move inward from opposite ends of a string. |
| Stopping condition | The rule that tells a loop when to stop. |
| Edge case | A small or unusual input that can reveal a bug, such as empty text. |

## The problem

Given a string `text`, decide whether it is a valid palindrome.

For this task, a valid palindrome:

1. ignores letter case;
2. ignores characters that are not letters or digits;
3. reads the same from left to right as from right to left.

Examples:

| Input | Normalised text | Result |
|---|---|---|
| `"level"` | `"level"` | `True` |
| `"A man, a plan, a canal: Panama"` | `"amanaplanacanalpanama"` | `True` |
| `""` | `""` | `True` |
| `"race a car"` | `"raceacar"` | `False` |
| `" "` | `""` | `True` |

An empty string is a palindrome by convention. If normalisation removes every character, there is nothing left to contradict the palindrome property.

## Mental model

Imagine two readers standing at opposite ends of a line of letters. They compare the leftmost and rightmost letters:

- if the letters differ, the text is not a palindrome;
- if they match, both readers move one step inward;
- when they meet or cross, every pair has matched, so the text is a palindrome.

Normalisation happens first so the readers compare only meaningful letters and digits, all in the same case.

## 1. Normalise the text

`lower()` makes every letter lowercase. `isalnum()` returns `True` for letters and digits and `False` for spaces and punctuation.

```python
def keep_alphanumeric(text):
    result = ""
    for character in text.lower():
        if character.isalnum():
            result = result + character
    return result

print(keep_alphanumeric("A man, a plan, a canal: Panama"))
print(keep_alphanumeric("Hello, World!"))
print(keep_alphanumeric(""))
```

Predict the output:

```text
amanaplanacanalpanama
helloworld

```

The last line is a blank line because the empty string contains no alphanumeric characters.

Why normalise first? Comparing `"A"` with `"a"` directly would fail because Python treats uppercase and lowercase as different characters. Comparing `"a"` with `","` would also be meaningless for a palindrome check. Normalisation removes those distractions.

## 2. Two pointers on a simple word

Let us trace `"level"` before writing code.

| Step | Left index | Left character | Right index | Right character | Match? | Next action |
|---|---:|---|---:|---|---|---|
| Start | 0 | `l` | 4 | `l` | Yes | Move both inward |
| 1 | 1 | `e` | 3 | `e` | Yes | Move both inward |
| 2 | 2 | `v` | 2 | `v` | The pointers meet | Stop, return `True` |

For `"abc"`:

| Step | Left index | Left character | Right index | Right character | Match? | Result |
|---|---:|---|---:|---|---|---|
| Start | 0 | `a` | 2 | `c` | No | Return `False` |

The pointer movement is:

```text
left = left + 1
right = right - 1
```

If left and right cross, the loop stops and the text is a palindrome.

## 3. The algorithm

For a normalised string `cleaned`:

1. Set `left = 0`.
2. Set `right = len(cleaned) - 1`.
3. While `left < right`:
   - compare `cleaned[left]` with `cleaned[right]`;
   - if they differ, return `False`;
   - otherwise move `left` one step right and `right` one step left.
4. Return `True`.

Why `len(cleaned) - 1`? Python positions start at `0`. For `"level"`, the last index is `4`, which is `5 - 1`.

Why `left < right`? When `left == right`, both pointers are on the middle character. One character is always equal to itself, so there is nothing left to compare. When `left > right`, the pointers have crossed. Both situations mean all pairs matched.

For the empty string, `left = 0` and `right = -1`, so `left < right` is false immediately and the function returns `True`.

## Predict

Predict the result and the pointer movement for each input:

```python
is_palindrome("madam")
is_palindrome("abba")
is_palindrome("abca")
is_palindrome("0P")
```

Expected results:

| Input | Normalised | Expected result |
|---|---|---|
| `"madam"` | `"madam"` | `True` |
| `"abba"` | `"abba"` | `True` |
| `"abca"` | `"abca"` | `False` |
| `"0P"` | `"0p"` | `False` |

Digits count as alphanumeric, so `"0"` and `"p"` remain in the normalised text and do not match.

## Guided practice

This is practice, not a second required submission.

1. On paper, trace the two-pointer process for `"level"` and `"A man, a plan, a canal: Panama"` after normalisation.
2. Write a small helper function that keeps only alphanumeric characters and lowercases them.
3. Test your helper on `"No, it isn't!"` and predict the result. Expected: `"noitisnt"`.
4. Write the loop skeleton for `is_palindrome` and fill in one pointer-movement line at a time.
5. Before running, predict what happens for `""`. Does the loop run at all? Why is the result still `True`?

## Mandatory core task — Valid palindrome

Create `valid_palindrome.py` in your Day 8 project folder.

Required behaviour:

- define a normalisation step that keeps only alphanumeric characters and converts them to lowercase;
- define an `is_palindrome(text)` function that uses two pointers on the normalised text;
- return `True` or `False`;
- add a small demonstration for the required test inputs.

### Acceptance checks

| Input | Expected result |
|---|---|
| `"level"` | `True` |
| `"A man, a plan, a canal: Panama"` | `True` |
| `""` | `True` |
| `"race a car"` | `False` |
| `" "` | `True` |

Be ready to explain:

- why normalisation happens before comparison;
- how `left` and `right` move;
- why `left < right` is the stopping condition;
- why an empty string returns `True`.

The full step-by-step lab is [Day 8 — Valid Palindrome](../../../labs/dsa/day-08-valid-palindrome.md).

## Time and space complexity

Let `n` be the number of characters in the input text.

- **Normalisation:** visits each character once, so it takes `O(n)` time.
- **Two-pointer comparison:** compares characters inward, also `O(n)` time.
- **Total time:** `O(n)`.
- **Extra space:** the normalised string can be as long as the original, so this version uses `O(n)` extra space.

A more advanced version could skip non-alphanumeric characters with the two pointers directly and avoid building a second string, using `O(1)` extra space. That is optional exploration, not required today. Correctness first.

## Debugging guidance

| Problem | Likely cause | What to check |
|---|---|---|
| Uppercase and lowercase inputs are treated differently | The text was not converted with `.lower()` before comparing. | Print the normalised text and check that all letters are lowercase. |
| Punctuation causes a false result | Space and punctuation were not removed. | Check that only `isalnum()` characters are kept. |
| The loop never stops | One or both pointers are not moving. | Confirm `left` increases by 1 and `right` decreases by 1 on every successful comparison. |
| `IndexError` | A pointer went outside the string. | Check initial `right = len(cleaned) - 1` and that updates happen only inside the loop after a match. |
| Empty input gives `False` | The function returns `False` before checking the loop. | Start with the assumption `True`; return `False` only when two compared characters differ. |
| Comparing with `cleaned[: : -1]` passes tests but breaks the task | That reverses the string instead of using two pointers. | Use the two-pointer approach required by the task. |

When debugging, add temporary prints to show the cleaned text and both pointers:

```python
print("cleaned:", cleaned)
print("left:", left, "right:", right)
```

Remove or simplify the debug prints once the function works.

## Common mistakes

- Forgetting to normalise case.
- Forgetting to remove punctuation and spaces.
- Comparing characters before normalising.
- Initialising `right` to `len(cleaned)` instead of `len(cleaned) - 1`.
- Forgetting to move a pointer, causing an infinite loop.
- Returning `False` for an empty string without thinking about the loop condition.
- Returning `True` too early, before checking all pairs.
- Using the reverse-slicing trick instead of the required two pointers.

## Expected evidence

Save in your individual journey repository:

- `valid_palindrome.py`;
- terminal output showing the required test results;
- a short trace of the pointers for `"level"` or another example;
- a two-sentence explanation of the stopping condition.

## Completion criteria

- [ ] The normalisation keeps only alphanumeric characters and lowercases text.
- [ ] `is_palindrome` compares from both ends using two pointers.
- [ ] The function passes all required tests.
- [ ] The function handles empty input without crashing.
- [ ] I can explain the pointer movement and stopping condition aloud.
- [ ] I can state the time and extra-space cost at a beginner level.

## Optional practice

Only after the core task works and you can explain it:

- Add `"No 'x' in 'Nixon'"` as a test. Normalised: `"noxinnixon"`. Expected: `True`.
- Count how many character comparisons a palindrome check makes on the same input.
- Explore how to avoid creating the normalised string by skipping non-alphanumeric characters directly with the pointers. Label this as an extra experiment.

## Good to know

- `isalnum()` returns `True` for letters and digits, including some non-English characters. The tests in this programme are deliberately simple.
- Returning `[]` or `None` is not relevant here because a palindrome check always has a yes/no answer.
- Two pointers are also useful for other problems, such as checking whether a list is sorted or finding a pair with a target sum.

## Explore later

- In-place two-pointer palindrome checking with `O(1)` extra space.
- Palindrome checks on numbers or linked lists.
- Manacher's algorithm and other advanced string techniques.

## Check your understanding

1. What is a palindrome?
2. Why do we normalise text before checking it?
3. Which characters survive normalisation in `"A man, a plan, a canal: Panama"`?
4. How do `left` and `right` change after a matching pair?
5. When does `is_palindrome("")` stop, and what does it return?
6. Why is the loop condition `left < right` instead of `left <= right`?
7. What is the time complexity of the approach? What extra space does it use?
