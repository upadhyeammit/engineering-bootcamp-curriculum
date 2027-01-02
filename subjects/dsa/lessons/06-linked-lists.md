# DSA Lesson 06 — Linked Lists

## Workbook alignment

- **Day:** 23
- **Block:** C — DSA (today's mandatory core task)
- **Prerequisites:** Days 1–12 Python basics, especially variables, functions and simple classes or objects. No previous linked-list knowledge is assumed.
- **Mandatory core task:** Build and print a linked list with a simple `Node(value, next)` structure, traverse from `head`, and explain head, next and end-of-list.
- **Optional today:** Daily DSA Reverse Linked List; read-only Fedora system inspection; mentor-approved DNF read-only history/list practice. The workbook makes Fedora/DNF inspection optional. These are reinforcement only and are not a second deliverable.

## Learning objectives

By the end of this lesson, I can:

- explain what a node is and how a linked list connects nodes with references;
- create a simple `Node(value, next)` class or structure;
- build a short linked list and keep a reference to its head;
- traverse a linked list from `head` until `next` is `None`;
- print node values in order;
- explain `head`, `next` and how a list ends.

## New words

| Word | Plain-language meaning |
|---|---|
| Node | A small container holding one value and a reference to the next node. |
| Linked list | A chain of nodes where each node points to the next. |
| `head` | The first node in the list; it is where traversal starts. |
| `next` | The reference from one node to the following node. |
| `None` | The Python value meaning “nothing here”; the last node's `next` is `None`. |
| Traverse | Visit nodes one by one by following `next` references. |
| Empty list | A list with no nodes; the `head` is `None`. |

## Mental model: a treasure hunt of boxes

Imagine a row of boxes. Each box contains:

1. a **value**, such as a number or name;
2. a **clue** telling you where the next box is.

The first box is called the **head**. You read its value, follow its clue to the next box, read that value, and so on. The final box's clue says “nothing — stop”. In Python, “nothing” is `None`.

Unlike a Python list, nodes are not stored next to each other in one block. Each node only needs to know about the next node. That is why the order comes from the `next` links.

## A simple Node

Keep the node simple:

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
```

- `Node(10)` creates a node whose `value` is `10` and whose `next` is `None`.
- There are no type hints, dataclasses or extra methods yet. You only need to store a value and a reference.

The planned API can be as simple as `Node(value, next)` where `next` defaults to `None`:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

Both forms are fine as long as the structure is simple and you can explain it. The workbook task focuses on building, traversing and printing; keep the code short and readable.

## Building a list

Build a chain by setting `next` links:

```python
node3 = Node(30)
node2 = Node(20)
node1 = Node(10)

node1.next = node2
node2.next = node3

head = node1
```

The chain looks like:

```text
head -> [10 | next] -> [20 | next] -> [30 | None]
```

Read the diagram left to right: starting at `head`, each node's `next` tells you the following node, and the last node's `next` is `None`.

## Printing a list by traversal

Start at `head` and follow `next` until you reach `None`:

```python
current = head
while current is not None:
    print(current.value)
    current = current.next
```

Expected output:

```text
10
20
30
```

Check the loop carefully:

- Before the loop, `current` starts at `head`.
- The loop condition checks `current is not None`.
- Inside the loop, print the current node's value.
- Move `current` to `current.next`.
- When `current` becomes `None`, the loop stops.

For an empty list, `head` is `None`, so the loop body never runs and nothing is printed. That is the correct result.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Draw the nodes and arrows for a list containing `1`, `2`, `3`.
2. What is the `next` value of the last node?
3. If `head = None`, how many times does the `while` loop run?
4. What happens if you forget to update `current = current.next` inside the loop? (Predict before trying.)
5. Why is a node called a “building block” for a linked list?

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Forgetting to connect nodes with `next` | Traversal stops after the first node. | Set `node1.next = node2`, etc., and draw the chain to check. |
| Checking `while current:` with an arbitrary value | A node with value `0` is truthy as an object, but explicit `is not None` is clearer and safer. | Use `while current is not None:`. |
| Forgetting `current = current.next` | Infinite loop printing the head forever. | Update `current` at the end of every loop iteration. |
| Returning/printing `current` instead of `current.value` | Output shows an object representation, not the value. | Print `current.value`. |
| Crashing on an empty list | Assuming `head` always exists. | Handle `head = None`; the loop naturally prints nothing. |
| Over-engineering the node | Extra abstractions hide the core idea. | Keep `Node(value, next)` simple; no type hints or advanced class design. |

## Check your understanding

1. What does a node store?
2. What does `head` point to?
3. How do you know you have reached the end of the list?
4. What should happen when you traverse an empty list?
5. In your own words, how is a linked list different from a Python list?

## Mandatory core task

Complete the [Day 23 lab](../../../labs/dsa/day-23-linked-list.md). This is today's DSA milestone.

**Deliverable:** `~/engineering/day23/linked_list.py` using a simple `Node(value, next)` structure, with build/print/traverse logic, saved results for zero, one and three nodes, and a short explanation of head, next and end-of-list.

**Boundary:** Fedora system/DNF inspection is optional reinforcement, not a second mandatory task. Keep the mandatory implementation beginner-readable, with no type hints, dataclasses, unnecessary abstractions or advanced class design.

## Reflection

- What can I now do?
- Can I explain the chain of references without reading the code?
- What evidence shows that my traversal handles zero, one and three nodes?
