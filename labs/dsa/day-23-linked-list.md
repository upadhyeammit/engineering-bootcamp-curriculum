# Day 23 Lab — Build and Print a Linked List

## Purpose

Build and print a linked list using a simple `Node(value, next)` structure, traverse from the head, and explain head, next and end-of-list. This is the one mandatory core task for Day 23 (DSA milestone).

## Workbook alignment

- **Day:** 23
- **One mandatory core task:** Implement the DSA Problem Bank Day 23 task: build and print a linked list with a simple `Node(value, next)` structure, with tests for zero, one and three nodes.
- **Read first:** [DSA Lesson 06 — Linked Lists](../../subjects/dsa/lessons/06-linked-lists.md)
- **Optional today:** Daily DSA Reverse Linked List; read-only Fedora system inspection; mentor-approved DNF read-only history/list practice. The workbook makes Fedora/DNF inspection optional. They are not additional required deliverables.
- **Workbook note:** The workbook row's learn-first and lab ideas mention DNF/package/system inspection, but the mandatory core task and DSA bank mark Day 23 as the linked-list milestone. Keep the mandatory task to the linked list.

## Starting state

You have completed Days 1–22, including Python functions and simple Python objects/classes, and Day 21's safe-terminal habits.

## Safety boundary

- Python-only work in `~/engineering/day23/` using synthetic values.
- Optional Fedora/DNF reinforcement, if chosen, stays read-only by default (`dnf info`, `dnf list installed`, `dnf history`), adds no third-party repositories and runs no system-wide update.
- Package install/remove is not part of the mandatory task and requires mentor approval.
- Keep the mandatory implementation beginner-readable: no type hints, dataclasses, unnecessary abstractions or advanced class design.

## Exact instructions

### 1. Create the project folder

```bash
mkdir -p ~/engineering/day23
cd ~/engineering/day23
```

### 2. Write `linked_list.py`

Create `linked_list.py` containing:

- a simple `Node` structure with a value and a `next` reference, for example:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

- a way to build a list from a few values and keep a reference to the head;
- a `print_list(head)` function that traverses from `head` until `current` is `None` and prints each value;
- tests/demonstrations for **zero**, **one** and **three** nodes in an `if __name__ == "__main__":` block.

For the empty case, `head = None`. For one node, `head = Node(10)`. For three nodes, connect `Node(10)`, `Node(20)` and `Node(30)` with `next` references.

A simple build helper is optional; if you write one, keep it short and clear. Do not add type hints, dataclasses, generic containers or advanced class design.

### 3. Run and verify

```bash
python3 linked_list.py
```

Expected behaviour:

- **Zero nodes:** completes without error and prints no node values.
- **One node:** prints that single value once.
- **Three nodes:** prints all three values in connection order and stops at `None`.

### 4. Explain

Be ready to explain in your own words:

- what `head` is;
- what `next` does;
- how the loop knows the list has ended;
- why an empty list is handled correctly.

## Evidence to submit

Save in `~/engineering/day23/evidence.txt` or your journey notes:

- `linked_list.py`;
- saved terminal output (or clear records) for zero, one and three nodes;
- a short explanation of head, next and the end-of-list condition.

## Acceptance criteria

- [ ] Zero-node case completes without error and prints no node values.
- [ ] One-node case prints that single value once.
- [ ] Three-node case prints all three values in connection order and stops at `None`.
- [ ] The learner explains head, next and end-of-list.
- [ ] The implementation uses a simple `Node(value, next)` structure and is beginner-readable, with no type hints, dataclasses, unnecessary abstractions or advanced class design.
- [ ] No optional Fedora/DNF activity is required for completion.

## Optional practice (not required)

- Complete the daily DSA Reverse Linked List practice.
- Read Fedora release, kernel, CPU, memory and disk information read-only.
- Explore read-only DNF history/list commands (`dnf history`, `dnf list installed`).
- Only if `tree` is absent and the learner wants it, a mentor-approved, reversible `tree` install/remove may be done with the learner performing the install; package-version and transaction-ID notes are optional.

## Mentor checkpoint

Ask the learner to draw the node references before coding, predict traversal output for zero/one/three nodes, point to the end-of-list condition in their code, and check that the implementation remains simple with no type hints or advanced abstractions.
