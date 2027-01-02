# DSA Lesson 07 — Binary Trees and Maximum Depth

## Workbook alignment

- **Day:** 27
- **Block:** C — DSA (today's mandatory core task)
- **Prerequisites:** Python functions (Day 7), simple nodes and references (Day 23), and basic recursion introduced here.
- **Mandatory core task:** Implement the DSA Problem Bank Day 27: Maximum Depth of Binary Tree using recursive DFS with empty-tree depth `0`; test empty, single-node, balanced and skewed trees.
- **Optional today:** Optional `awk`/`sed` marks report using the synthetic Day 27 fixture; daily DSA tree-traversal practice; missing-file/awk-row checks. The workbook says the `awk`/`sed` report is optional. These are reinforcement only and are not a second deliverable.

## Learning objectives

By the end of this lesson, I can:

- explain the parts of a binary tree node: `value`, `left` and `right`;
- explain what an empty tree is and why its depth is `0`;
- apply recursive depth-first search to compute depth;
- express depth as `1 + max(left_depth, right_depth)`;
- test empty, single-node, balanced and skewed trees;
- explain the base case and why the recursion stops.

## New words

| Word | Plain-language meaning |
|---|---|
| Binary tree | A tree where each node has at most two children: a left child and a right child. |
| Node | A container holding a value and up to two references: `left` and `right`. |
| Root | The top node of the tree; it is where traversal starts. |
| Leaf | A node with no children (`left` and `right` are both `None`). |
| Depth | The number of nodes on the longest path from the root to a leaf. |
| Empty tree | A tree with no nodes; represented by `None`. Its depth is `0`. |
| Recursion | A function calling itself on smaller versions of the same problem. |
| Base case | The simplest case where the function returns an answer without recursing. |
| DFS | Depth-first search: explore down one branch before another. |

## Mental model: finding the tallest branch

The **maximum depth** is the number of nodes on the longest path from the root to a leaf. Count nodes, not edges:

- Empty tree → `0` nodes on any path.
- Single node → `1`.
- A root with one child → `2`.
- A root with both left and right children (balanced height) → more than `2`, because you follow one branch.

For each node:

1. Find the depth of its left subtree.
2. Find the depth of its right subtree.
3. The depth of this subtree is `1` (for the node itself) + whichever subtree is deeper.

That is recursion: each subtree is a smaller tree with the same question.

## A simple tree node

Keep the node simple:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
```

- `TreeNode(5)` is a leaf: both `left` and `right` are `None`.
- `TreeNode(5, left_child, right_child)` creates a node with children.
- No type hints, dataclasses, advanced frameworks or extra classes are needed.

## Base case: empty tree

```python
def max_depth(root):
    if root is None:
        return 0
    ...
```

If the tree is empty, its depth is `0`. This is the **base case**. Every recursive call eventually reaches `None` because each call moves down one level toward missing children, so recursion stops.

## Recursive depth

After the base case:

```python
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    return 1 + max(left_depth, right_depth)
```

Read this as:

- Find the left subtree's depth.
- Find the right subtree's depth.
- Add `1` for the current node and take the larger subtree depth.

Example: the balanced tree:

```text
        4
      /   \
     2     6
    / \   / \
   1   3 5   7
```

Each leaf has depth `1`. Nodes `2` and `6` have depth `1 + max(1, 1) = 2`. The root has depth `1 + max(2, 2) = 3`.

Skewed example (a chain of four nodes):

```text
1
 \
  2
   \
    3
     \
      4
```

Depth is `4`: `1 + max(0, 1 + max(0, 1 + max(0, 1))) = 4`.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. What is the depth of an empty tree? Why?
2. What is the depth of a single node?
3. For the balanced seven-node tree above, trace the calls from the root to one leaf and back.
4. Which line is the base case? Why is it needed?
5. Why do we use `max(...)` and not `min(...)`?

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Returning `1` for an empty tree | Empty tree depth is `0`. | `if root is None: return 0`. |
| Counting edges instead of nodes | Single node would be `0` instead of `1`. | Count nodes: add `1` for each current node. |
| Using `min` instead of `max` | Finds the shortest path, not the deepest. | Use `max(left_depth, right_depth)`. |
| Forgetting the recursive calls | Depth is always `1` or the function never advances. | Call `max_depth` on `root.left` and `root.right`. |
| Assuming a tree always exists | Attribute error when `root` is `None`. | Check the base case first. |
| Over-engineering | Type hints, dataclasses or frameworks hide the core recursion. | Keep a simple node and function. |

## Check your understanding

1. What does a `TreeNode` store?
2. What does `max_depth(None)` return?
3. In your own words, how does recursion find the depth?
4. How would you test a skewed tree?
5. Why is the balanced tree's depth `3`?

## Mandatory core task

Complete the [Day 27 lab](../../../labs/dsa/day-27-maximum-depth-binary-tree.md). This is today's DSA milestone.

**Deliverable:** `~/engineering/day27/max_depth.py` with a simple tree node and recursive `max_depth(root)`, plus saved results for empty (`0`), single-node (`1`), balanced and skewed trees, and a short explanation of the base case and recursive maximum.

**Boundary:** The optional `awk`/`sed` marks report is optional reinforcement and does not replace the DSA milestone. Keep the mandatory implementation beginner-readable, with no type hints, dataclasses, advanced frameworks or unnecessary abstractions.

## Reflection

- What can I now do?
- Can I trace the recursion by hand for a small tree?
- What evidence shows that all four required tree shapes work?
