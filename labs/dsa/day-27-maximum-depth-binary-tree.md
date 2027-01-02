# Day 27 Lab — Maximum Depth of Binary Tree

## Purpose

Implement Maximum Depth of Binary Tree using recursive depth-first search with empty-tree depth `0`, and test empty, single-node, balanced and skewed trees. This is the one mandatory core task for Day 27 (DSA milestone).

## Workbook alignment

- **Day:** 27
- **One mandatory core task:** Implement DSA Problem Bank Day 27: Maximum Depth of Binary Tree using recursive DFS with empty-tree depth `0`, with tests for empty, single-node, balanced and skewed trees.
- **Read first:** [DSA Lesson 07 — Binary Trees and Maximum Depth](../../subjects/dsa/lessons/07-binary-trees-and-maximum-depth.md)
- **Optional today:** Optional `awk`/`sed` marks report using the synthetic Day 27 fixture; daily DSA tree-traversal practice; missing-file/awk-row checks. The workbook says the `awk`/`sed` report is optional. They are not additional required deliverables.
- **Workbook note:** The workbook row's learn-first content mentions `awk`/`sed`, but the mandatory task is the DSA milestone. The `awk`/`sed` report is optional reinforcement and does not replace the DSA task.

## Starting state

You have completed Days 1–26, including Day 23 nodes/references and Python functions.

## Safety boundary

- Python-only work in `~/engineering/day27/` with synthetic nodes.
- Optional `awk`/`sed` reinforcement uses only the synthetic optional marks fixture `labs/data/day27/marks.txt` and states its simple-CSV limitation; no `sudo`, no system changes and no real data.
- Keep the mandatory implementation beginner-readable: no type hints, dataclasses, advanced frameworks or unnecessary abstractions.

## Exact instructions

### 1. Create the project folder

```bash
mkdir -p ~/engineering/day27
cd ~/engineering/day27
```

### 2. Write `max_depth.py`

Create `max_depth.py` containing:

- a simple binary tree node structure, for example:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
```

- a recursive function:

```python
def max_depth(root):
    ...
```

Requirements:

- If `root is None`, return `0` (empty-tree base case).
- Otherwise recursively compute the left and right subtree depths and return `1 + max(left_depth, right_depth)`.
- Use recursive DFS only; no advanced frameworks or unnecessary abstractions.

### 3. Build the four required test trees

In `if __name__ == "__main__":`, build and test:

1. **Empty tree:** `root = None` → expected `0`.
2. **Single node:** `TreeNode(1)` → expected `1`.
3. **Balanced tree** with seven nodes:
   ```text
           4
         /   \
        2     6
       / \   / \
      1   3 5   7
   ```
   Expected depth `3`.
4. **Skewed tree** with four nodes in a chain:
   ```text
   TreeNode(1, right=TreeNode(2, right=TreeNode(3, right=TreeNode(4))))
   ```
   Expected depth `4`.

Print each result with clear labels.

### 4. Run and verify

```bash
python3 max_depth.py
```

Expected results: empty `0`, single `1`, balanced `3`, skewed `4`.

### 5. Explain

Be ready to explain:

- the base case and why an empty tree returns `0` rather than `1`;
- how `1 + max(left_depth, right_depth)` finds the deepest path;
- why recursion terminates for every tree.

## Evidence to submit

Save in `~/engineering/day27/evidence.txt` or your journey notes:

- `max_depth.py`;
- saved terminal output for empty, single-node, balanced and skewed trees;
- a short explanation of the base case, recursive maximum calculation and depth for each shape.

## Acceptance criteria

- [ ] Returns `0` for an empty tree.
- [ ] Returns `1` for a single-node tree.
- [ ] Returns correct depth for the balanced tree (for example the fixed seven-node tree has depth `3`).
- [ ] Returns correct depth for a skewed tree (for example four nodes in a chain have depth `4`).
- [ ] The learner explains the base case and how `1 + max(...)` computes height.
- [ ] The implementation is beginner-readable, with no type hints, dataclasses, advanced frameworks or unnecessary abstractions.
- [ ] No optional `awk`/`sed` task is required for completion.

## Optional practice (not required)

- Use `awk` or `sed` with the synthetic `labs/data/day27/marks.txt` fixture to produce a simple marks report. This fixture has six simple comma-separated `roll,name,marks` rows; state clearly that this is not a full CSV parser.
- Practise tree traversals (for example preorder) on the same trees.
- Show how a missing `awk` input file is reported; do not use real data.

## Mentor checkpoint

Ask the learner to trace empty, single-node, balanced and skewed trees by hand before running code. Ask them to point to the base case and explain why the empty tree returns `0` rather than `1`. Check the four test results and the simple implementation style. Confirm the optional `awk`/`sed` work is not treated as required.
