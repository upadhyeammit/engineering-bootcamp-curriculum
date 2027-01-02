# DSA Lesson 04 — Valid Parentheses

## Workbook alignment

- **Day:** 16
- **Block:** C — DSA (today's mandatory core task)
- **Prerequisites:** Strings and character loops (Days 1–4); conditions (Day 2); lists and `append`/`pop` (Day 5); functions and return values (Day 7).
- **Mandatory core task:** Implement the DSA Problem Bank Day 16: Valid Parentheses using a Python list as a stack. Push opening brackets and match each closing bracket with the most recent opening bracket.
- **Supporting Block A lesson:** [Python Lesson 16 — Virtual Environments Preview](../../python/lessons/16-virtual-environments-preview.md) is optional supporting material. It is not a second mandatory task. The workbook scope note says pytest environment and version checks are optional reinforcement and belong with the Day 17 testing task.
- **Optional today:** Daily DSA practice beyond this milestone, the optional venv preview, the Fedora Bash hello-script lab and extra bracket examples are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain what a stack is and why it is last-in, first-out;
- use a Python list's `append` and `pop` methods as a stack;
- trace the stack while scanning a bracket string;
- implement `is_valid_parentheses(text)` using a stack;
- handle unmatched closing brackets, mismatched bracket types and unclosed opening brackets;
- explain why the approach takes `O(n)` time and `O(n)` auxiliary space in the worst case.

## New words

| Word | Plain-language meaning |
|---|---|
| Stack | A last-in, first-out collection: the most recently added item is removed first. |
| LIFO | “Last in, first out.” |
| Push | Add an item to the top of a stack; in Python, `stack.append(item)`. |
| Pop | Remove and return the most recently added item; in Python, `stack.pop()`. |
| Top | The item most recently added and still on the stack. |
| Opening bracket | One of `(`, `[` or `{`. |
| Closing bracket | One of `)`, `]` or `}`. |
| Nested | A bracket pair placed inside another pair, such as `([])`. |
| Mismatched | A closing bracket that does not match the most recent opening bracket, such as `(]` or `([)]`. |

## The problem

You are given a string `text` containing only the characters:

```text
( ) [ ] { }
```

Decide whether the brackets are valid.

A string is valid when:

1. Every opening bracket has a closing bracket of the **same type**.
2. Brackets close in the **correct order**: the most recent opening bracket must be closed first.
3. Nothing is left open at the end.

An empty string is valid because there is no unmatched bracket.

### Examples

| Input | Result | Reason |
|---|---|---|
| `""` | `True` | No brackets, so nothing is unmatched. |
| `"()"` | `True` | One correctly matched pair. |
| `"()[]{}"` | `True` | Three separate matched pairs. |
| `"([])"` | `True` | Nested brackets close in reverse order. |
| `"([)]"` | `False` | `)` tries to close while `[` is the most recent opening bracket. |
| `"(]"` | `False` | The types do not match. |
| `"((("` | `False` | Three opening brackets are never closed. |
| `")"` | `False` | A closing bracket with no opening bracket before it. |

## Why counting brackets is not enough

A tempting idea is to count opening and closing brackets. For `"([)]"`, there are two opening brackets and two closing brackets — the counts match! Yet the string is invalid because the types are closed in the wrong order.

Even matching each type separately is not enough if order is ignored. You need to remember the **order** in which openings happened so you can check the most recent one first.

## Mental model: a stack of plates

Think of a stack of plates. When you add a plate, you put it on top. When you take a plate, you must take the top one; you cannot pull one from the middle.

Brackets behave the same way:

- An opening bracket goes on top of the stack.
- A closing bracket must match the bracket on top, and that top bracket is then removed.

For valid bracket text, the most recently opened bracket is always the next one that must close.

### Python list as a stack

A Python list already supports both operations at the end of the list:

```python
stack = []
stack.append("(")     # push
stack.append("[")     # push
print(stack)
print(stack.pop())    # pop the most recent item
print(stack)
```

Expected output:

```text
['(', '[']
[
['(']
```

Use the **end** of the list with `append` and `pop()`. Avoid `pop(0)` or `insert(0, ...)` for a stack: those work at the front and make the operation slower as the list grows.

## 1. Trace by hand

### Valid example: `"([])"`

| Character | Action | Stack after action |
|---|---|---|
| `(` | Opening; push | `['(']` |
| `[` | Opening; push | `['(', '[']` |
| `]` | Closing; top is `[`; match and pop | `['(']` |
| `)` | Closing; top is `(`; match and pop | `[]` |
| End | Stack is empty | Valid → `True` |

### Invalid example: `"([)]"`

| Character | Action | Stack after action |
|---|---|---|
| `(` | Opening; push | `['(']` |
| `[` | Opening; push | `['(', '[']` |
| `)` | Closing; top is `[` not `(` | Mismatch → `False` |

Stopping as soon as a mismatch is found is correct: one wrong match is enough to make the whole string invalid.

### Invalid example: `"((("`

| Character | Action | Stack after action |
|---|---|---|
| `(` | Push | `['(']` |
| `(` | Push | `['(', '(']` |
| `(` | Push | `['(', '(', '(']` |
| End | Stack is not empty | Invalid → `False` |

### Invalid example: `")"`

At the first character, the stack is empty. There is no opening bracket for `)`, so the answer is immediately `False`.

## 2. Algorithm steps

Use a list named `stack` and a dictionary that maps each closing bracket to its matching opening bracket. A dictionary literal can be written on one line:

```python
matching_open = {")": "(", "]": "[", "}": "{"}
```

Steps:

1. Create an empty stack.
2. Loop through each character in `text`.
3. If the character is an opening bracket, push it onto the stack.
4. Otherwise, it is a closing bracket:
   - if the stack is empty, return `False`;
   - remove the top item with `stack.pop()`;
   - look up the opening bracket that matches the current closing character;
   - if the removed top does not equal that expected opening bracket, return `False`.
5. After the loop, return `True` only if the stack is empty. If any opening brackets remain, return `False`.

Why check the stack is empty before popping? Calling `stack.pop()` on an empty list raises `IndexError`. An unmatched closing bracket is invalid input, not a program crash, so we return `False` instead.

Why check leftover openings? Strings such as `"((("` or `"(()"` never trigger a mismatched closing bracket, but they finish with items still on the stack.

## 3. Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Counting brackets only | Accepts `"([)]"` because the counts match. | Track order with a stack. |
| Forgetting the empty-stack check before `pop()` | `IndexError` on input such as `")"`. | If the stack is empty when a closing bracket appears, return `False`. |
| Forgetting the final empty-stack check | Accepts `"((("` and `"(()"`. | After the loop, require `len(stack) == 0`. |
| Popping without comparing the type | Accepts `"(]"`. | Compare the popped top with the expected opening bracket. |
| Comparing a closing bracket directly with an opening bracket | `")"` never equals `"("`, so valid input fails. | Map each closing bracket to its matching opening bracket first. |
| Using `pop(0)` like a queue | Removes the oldest opening instead of the most recent one. | Use `stack.pop()` to remove from the end. |
| Returning `True` as soon as the string ends without checking leftovers | `"((("` gets the wrong answer. | Return `True` only when the stack is empty. |
| Treating the empty string as invalid | Empty input is valid by definition. | The loop runs zero times and the empty stack returns `True`. |

## 4. Predict before running

For each input, predict the final stack and result before testing:

1. `""`
2. `"()"`
3. `"([)]"`
4. `"((("`
5. `"()[]{}"`
6. `"(]"`

Write the stack after each character for `"([])"` and `"([)]"`. Explain where each trace stops or finishes.

## 5. Complexity

Let `n` be the number of characters in `text`.

- Each character is examined once.
- Each opening bracket is pushed at most once; each closing bracket causes at most one pop.
- Therefore the **time complexity is `O(n)`**.
- In the worst case, every character is an opening bracket, so the stack can hold up to `n` characters. Therefore the **auxiliary space complexity is `O(n)`**.
- The matching dictionary has only three fixed entries, so it uses constant extra space.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Draw the stack after every character of `"([])"` and `"[({})]"`.
2. Draw the stack until the result is known for `"([)]"`, `"(]"`, `")"` and `"((("`.
3. Write the algorithm steps in plain English without copying code.
4. Which Python list method pushes? Which method pops? Why not `pop(0)`?
5. What are the two conditions that must both hold after scanning all characters for the string to be valid?

## Mandatory core task — Valid Parentheses

Complete the [Day 16 Valid Parentheses lab](../../../labs/dsa/day-16-valid-parentheses.md).

**Deliverable:** `valid_parentheses.py` containing `is_valid_parentheses(text)`, using a list as a stack, plus recorded test outputs and a short trace/explanation.

**Acceptance criteria:**

- [ ] `""` returns `True`.
- [ ] `"()"` returns `True`.
- [ ] `"([)]"` returns `False`.
- [ ] `"((("` returns `False`.
- [ ] Additional checks `"()[]{}"`, `"(]"`, `")"` and `"([])"` return the expected results.
- [ ] The implementation uses a Python list as a stack, not counts alone.
- [ ] The learner can explain why the most recent opening bracket must be matched first.
- [ ] The learner can state `O(n)` time and `O(n)` worst-case auxiliary space.

**Definition of done:** all required cases pass and the learner can trace the stack for both a valid and an invalid example without reading code.

## Good to know

- A stack is called a LIFO data structure: last in, first out.
- Some languages provide a separate stack type. In Python, using a list with `append` and `pop()` is the standard simple way to implement one.
- The matching dictionary approach can be written with explicit `if`/`elif` blocks too. The dictionary keeps the pairs in one readable place.
- The problem assumes input contains only bracket characters. Handling other characters would need an extra decision and is outside today's task.

## Optional practice

Only after the core task works and you can explain it:

- Try longer nested examples such as `"{[()]}"` and `"{[(])}"`.
- Write a version using a list of expected closing brackets instead of a mapping; compare readability.
- Practise the daily DSA problem for Day 16 if you had not already completed the milestone version; do not submit it as an extra requirement.
- Try the optional virtual-environment preview if you are curious about Day 17 preparation.

## Explore later

- Using a stack to evaluate postfix expressions.
- Using a stack for undo history or browser back navigation.
- Validating brackets in files with mixed content, where non-bracket characters are ignored or rejected by a stated rule.

## Check your understanding

1. What does LIFO mean? Give one everyday example.
2. Which list methods implement push and pop for a stack?
3. Why is counting brackets alone not sufficient?
4. What should happen when a closing bracket appears and the stack is empty?
5. Why must the stack be empty at the end?
6. How does the algorithm detect `"([)]"`?
7. What are the time and auxiliary-space complexities? Why?
8. Why does `"((("` fail even though no closing bracket is mismatched?

## Evidence and reflection

Save in your individual journey repository:

- `valid_parentheses.py`;
- terminal output or notes showing the required test results;
- a hand trace for `"([])"` and `"([)]"`;
- a short explanation of the stack rule and complexity.

Reflection:

- What can I now do?
- What is still unclear?
- What evidence shows that I can explain the stack approach independently?
