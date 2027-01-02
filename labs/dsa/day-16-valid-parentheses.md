# Day 16 Lab — Valid Parentheses

## Purpose

Implement Valid Parentheses with a Python list as a stack, covering unmatched closing brackets, mismatched bracket types and unclosed opening brackets. This is the one mandatory core task for Day 16.

## Workbook alignment

- **Day:** 16
- **One mandatory core task:** Implement the DSA Problem Bank Day 16: Valid Parentheses using a list as a stack. Push opening brackets and match each closing bracket with the most recent opening bracket.
- **Read first:** [DSA Lesson 04 — Valid Parentheses](../../subjects/dsa/lessons/04-valid-parentheses.md)
- **Supporting Block A lesson:** [Python Lesson 16 — Virtual Environments Preview](../../subjects/python/lessons/16-virtual-environments-preview.md) is optional supporting material, not a second required deliverable.
- **Scope note:** Valid Parentheses is the mandatory DSA task. The workbook says pytest environment/version checks are optional reinforcement and belong with the Day 17 testing task. Do not make `.venv`/pytest setup part of Day 16 completion.
- **Optional today:** Daily DSA practice beyond this milestone, the optional venv preview, the Fedora Bash hello-script lab and extra bracket examples.

## Starting state

You have completed Days 1–15 and can:

- loop over characters in a string;
- use conditions and functions that return `True` or `False`;
- use lists and their `append` and `pop` methods;
- write and run a `.py` file from a project folder.

Create a project folder:

```bash
mkdir -p ~/engineering/day16
cd ~/engineering/day16
pwd
```

## Required files

```text
day16/
└── valid_parentheses.py
```

## Exact instructions

### 1. Restate the problem

Given a string `text` containing only `(`, `)`, `[`, `]`, `{` and `}`, decide whether the brackets are valid.

A string is valid when:

- every opening bracket is closed by the matching type;
- brackets close in the correct order (the most recent opening closes first);
- no opening brackets remain at the end.

An empty string is valid.

### 2. Predict and trace before coding

On paper, draw the stack after every character for:

1. `"([])"` — expected `True`;
2. `"([)]"` — expected `False`.

For `"([)]"`, stop at the first character where the rule fails and explain why.

### 3. Implement `is_valid_parentheses(text)`

In `valid_parentheses.py`, define:

```python
def is_valid_parentheses(text):
    ...
```

Use a Python list as a stack:

- push opening brackets with `stack.append(character)`;
- for a closing bracket, return `False` if the stack is empty;
- otherwise remove the top with `stack.pop()` and check it matches the closing bracket;
- return `False` if any top does not match;
- after the loop, return `True` only if the stack is empty.

Do **not** solve the problem by counting bracket types alone. Counts cannot detect wrong ordering such as `"([)]"`.

A dictionary that maps each closing bracket to its matching opening bracket can make the comparison clear:

```python
matching_open = {")": "(", "]": "[", "}": "{"}
```

You may use this mapping or clear `if`/`elif` checks. Keep the code simple and readable.

### 4. Add a small demonstration

Add an `if __name__ == "__main__":` block that prints the result for the required test inputs with labels, for example:

```python
if __name__ == "__main__":
    tests = ["", "()", "([)]", "(((", "()[]{}", "(]", ")"]
    for text in tests:
        print(repr(text), "->", is_valid_parentheses(text))
```

Expected output:

```text
'' -> True
'()' -> True
'([)]' -> False
'(((' -> False
'()[]{}' -> True
'(]' -> False
')' -> False
```

### 5. Run and verify

From `~/engineering/day16`:

```bash
python3 valid_parentheses.py
```

Check that all results match the table below. Test any extra cases you like as additional checks, but the required cases must pass.

## Required test cases

| Input | Expected result | What it checks |
|---|---|---|
| `""` | `True` | Empty input |
| `"()"` | `True` | Simple valid pair |
| `"()[]{}"` | `True` | Multiple valid pairs |
| `"([])"` | `True` | Nested valid pairs |
| `"([)]"` | `False` | Mismatched bracket types in wrong order |
| `"(]"` | `False` | Mismatched pair |
| `"((("` | `False` | Unclosed opening brackets |
| `")"` | `False` | Unmatched closing bracket |

## What to explain

Be ready to explain in your own words:

1. Why a stack (last-in, first-out) is the right data structure for nested brackets.
2. Why the most recent opening bracket must be matched first.
3. Why bracket counts alone are not enough, using `"([)]"` as an example.
4. Why an empty stack is checked before `pop()` when a closing bracket appears.
5. Why the stack must be empty after the final character.
6. Why the time complexity is `O(n)` and the worst-case auxiliary space is `O(n)`.

You should be able to state that each character is processed once, and the stack can hold up to `n` opening brackets in the worst case such as `"((("`.

## Acceptance criteria

- [ ] `is_valid_parentheses` is implemented in `valid_parentheses.py` using a list as a stack.
- [ ] All required test cases return the expected results.
- [ ] The solution handles unmatched closing brackets (`")"`), mismatched types (`"([)]"`, `"(]"`) and unclosed openings (`"((("`).
- [ ] The learner can trace the stack for a valid and an invalid example.
- [ ] The learner can explain why counts alone are insufficient.
- [ ] The learner can state `O(n)` time and `O(n)` worst-case auxiliary space.
- [ ] Optional venv/pytest checks are not required for Day 16.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `([)]` returns `True` | Counting brackets or using the wrong stack order. | Use a list stack; the closing `)` must compare with the top `[`, which fails. |
| `")"` raises `IndexError` | `pop()` called on an empty stack. | If the stack is empty when a closing bracket appears, return `False`. |
| `"((("` returns `True` | Final empty-stack check missing. | After the loop return `len(stack) == 0` or `not stack`. |
| `"(]"` returns `True` | Popped top not compared with expected opening bracket. | Map closing brackets to opening brackets and compare. |
| `"()"` returns `False` | Comparing closing bracket directly with opening bracket without mapping. | Map `")"` to `"("` before comparing. |
| `""` raises an error or returns `False` | Loop or special case mishandled. | The loop should run zero times; return `True` for an empty stack. |
| Uses `pop(0)` | Removes the oldest opening bracket instead of the most recent. | Use `stack.pop()` to remove from the end. |
| `ModuleNotFoundError` or wrong file run | Running from another folder or wrong filename. | `cd ~/engineering/day16`; check `pwd` and `ls`. |

## Evidence to submit

Save in your individual journey repository:

- `valid_parentheses.py`;
- terminal output showing the required test results;
- hand traces for `"([])"` and `"([)]"` showing the stack after each character;
- a short explanation of why the stack approach is correct and its time/space complexity.

## Definition of done

All required tests pass, the code uses a list stack rather than counts, and the learner can explain and trace the approach independently without reading a copied solution.

## Optional practice

After the core task works and you can explain it:

- Test longer nested examples such as `"{[()]}"` and `"{[(])}"`.
- Explain what changes if the input may contain non-bracket characters.
- Explore the daily DSA problem set for extra practice if time permits.
- Try the optional virtual-environment preview, but remember it is not part of Day 16 completion.

## Mentor notes

See [Mentor notes — Days 13–18](../mentor-notes/days-13-18.md#day-16) for expected results, stack trace reference, hint ladder and scope boundary.

- Require the learner to trace `"([])"` and `"([)]"` by hand before accepting code.
- Check unmatched closing, mismatched types and unclosed openings separately.
- Do not add venv or pytest environment checks to Day 16 completion; those belong with Day 17.
